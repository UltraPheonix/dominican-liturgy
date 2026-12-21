import sys, json
from playwright.sync_api import sync_playwright
cal=sys.argv[1]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=br.new_context(timezone_id='Europe/Lisbon'); pg=ctx.new_page()
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.add_init_script("try{localStorage.setItem('calendar','%s')}catch(e){}"%cal)
    pg.goto('http://localhost:8794/index.html'); pg.wait_for_timeout(4000)
    r=pg.evaluate("""()=>{const P=ProprOP;const d=new Date(2026,11,25,12);const o=P.ordoOf(d);const k=o.info.key;
      const S=P.state(); S.date=d;S.key=k;
      let parts=P.partsOf(k,d);
      return {o, keys:Object.keys(P.D), pk:Object.keys(parts), m:Object.keys(P.D.masses[k]), cal:P.cal60(), nm:Object.keys(P.D.masses).length, part:JSON.stringify(parts).slice(0,600), mk:JSON.stringify(P.D.masses[k]).slice(0,1500)}}""")
    print(json.dumps(r,indent=1)[:5000]); print(errs)
