import json
from playwright.sync_api import sync_playwright
src=open('/tmp/wt-qc/tools/check/year_check.py').read()
BOOK=src.split('BOOK = r"""')[1].split('"""')[0]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=br.new_context(timezone_id='Europe/Lisbon').new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.on('console',lambda m:errs.append(m.text[:200]) if m.type=='error' else None)
    for cal in ('1960','1939'):
        pg.goto('http://localhost:8794/booklet.html?b=priest#Quad6h&d=2027-03-25&ordo=sung&cal='+cal,wait_until='load')
        try: pg.wait_for_function("()=>document.body.classList.contains('b-ready')",timeout=100000)
        except Exception as e: print('timeout')
        pg.wait_for_timeout(1000); r=pg.evaluate(BOOK); r.pop('heads',None); print(cal,r['ready'],r['pages'],r['chants'],r['status'],r['bad'],errs[:3],flush=True)
