"""ONE Chrome page (run only under flock /tmp/browser.lock). Usage: probe2.py CAL 'FORM&opts' SECS DATE... ; prints the
directions (o-rub) and spoken lines of the given ORDO sections (comma list) for each date, Full rubrics."""
import sys, json
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/check')
import year_check as Y
from playwright.sync_api import sync_playwright
cal, form, secs, dates = sys.argv[1], sys.argv[2], sys.argv[3].split(','), sys.argv[4:]
JS = r"""(secs) => { const P = ProprOP, S = P.state(), T = e => e.textContent.replace(/\s+/g,' ').trim(); const o = {key: S.key, rub: S.rub, ordo: S.ordo};
 for (const k of secs) { const el = P.ordoLinesOf(k); o[k] = el ? el.lines.map(l => l.r ? 'R: ' + l.r.slice(0, 150) : l.la ? 'L: ' + l.la.slice(0, 60) : l.g ? 'G: ' + l.g : '?') : null; }
 return o; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=Y.CHROME, args=['--no-sandbox'])
    ctx = b.new_context(); errs = []
    pg = Y.setup_page(ctx, form + '&rub=full', cal, dates[0], errs)
    for d in dates:
        try:
            dd, _, key = d.partition('@'); Y.goto_date(pg, dd)
            if key: pg.evaluate("(k) => ProprOP.showMass(k)", key); pg.wait_for_timeout(1500)
            r = pg.evaluate(JS, secs)
        except Exception as e:
            r = {'err': str(e)[:300]}
        r['date'] = d; print(json.dumps(r, ensure_ascii=False, indent=0)); sys.stdout.flush()
    if errs: print(json.dumps({'errs': errs[:10]}))
    b.close()
