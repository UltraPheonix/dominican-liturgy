"""Rubric audit probe (ONE Chrome page; run ONLY as: flock /tmp/browser.lock python3 probe.py CAL FORM DATE [DATE...] [-- JSEXPR]).
Prints per date a JSON summary of the Mass page: key, title, rubric line, pills, orations (label + incipit), readings,
section list; JSEXPR (optional) is evaluated as an arrow-function body `(P,S)=>...` and added as 'x'."""
import sys, json, os
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/check')
import year_check as Y
from playwright.sync_api import sync_playwright
args = sys.argv[1:]; js = None
if '--' in args: i = args.index('--'); js = ' '.join(args[i+1:]); args = args[:i]
cal, form, dates = args[0], args[1], args[2:]
SUM = r"""(js) => { const T = e => (e ? e.textContent : '').replace(/\s+/g,' ').trim(); const P = ProprOP, S = P.state();
 const m = document.querySelector('#mass'), h = document.querySelector('#mhead');
 const o = {key: S.key, title: T(h && h.querySelector('h1')), rubline: T(h && h.querySelector('.rubric-line')), pills: T(document.querySelector('#pills')),
  alts: T(document.querySelector('#dayAlts')).slice(0, 600),
  or: [...m.querySelectorAll('section.oratio')].map(s => (s.dataset.k||'') + ': ' + T(s).replace(/^(Collect|Secret|Postcommunion|Oratio|Secreta|Postcommunio)\S*/,'').replace(/Orémus\.\s*(℣\. Flectámus génua\. ℟\. Leváte\.)?/,'$1').slice(0,110)),
  rd: [...m.querySelectorAll('section.reading')].map(s => T(s.querySelector('.ref'))),
  secs: [...m.querySelectorAll('section')].map(s => (s.dataset.part||'?') + ':' + T(s.querySelector('.part-head h2, h2, h3')).slice(0,30))};
 if (js) { try { o.x = (new Function('P','S', js))(P, S); } catch (e) { o.x = 'ERR ' + e; } }
 return o; }"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=Y.CHROME, args=['--no-sandbox'])
    ctx = b.new_context(); errs = []
    pg = Y.setup_page(ctx, form, cal, dates[0], errs)
    for d in dates:
        try:
            Y.goto_date(pg, d); r = pg.evaluate(SUM, js)
        except Exception as e:
            r = {'err': str(e)[:300]}
        r['date'] = d; print(json.dumps(r, ensure_ascii=False)); sys.stdout.flush()
    if errs: print(json.dumps({'errs': errs[:10]}))
    b.close()
