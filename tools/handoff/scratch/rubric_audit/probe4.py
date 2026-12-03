import sys, json
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/check')
import year_check as Y
from playwright.sync_api import sync_playwright
cal, form, items = sys.argv[1], sys.argv[2], sys.argv[3:]
JS = r"""() => { const T = e => (e ? e.textContent : '').replace(/\s+/g,' ').trim(); const S = ProprOP.state(), h = document.querySelector('#mhead');
 return {key: S.key, rub: T(h && h.querySelector('.rubric-line')), secs: [...document.querySelectorAll('#mass section')].map(s => (s.dataset.part||'?') + ':' + T(s.querySelector('.part-head h2, h2, h3')).slice(0,25)).filter(x => !/^ordo/.test(x))}; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=Y.CHROME, args=['--no-sandbox']); ctx = b.new_context(); errs = []
    pg = Y.setup_page(ctx, form, cal, items[0].split('@')[0], errs)
    for it in items:
        d, _, k = it.partition('@'); Y.goto_date(pg, d)
        if k: pg.evaluate("(k) => ProprOP.showMass(k)", k); pg.wait_for_timeout(1500)
        r = pg.evaluate(JS); r['it'] = it; print(json.dumps(r, ensure_ascii=False))
    print(json.dumps({'errs': errs[:5]})); b.close()
