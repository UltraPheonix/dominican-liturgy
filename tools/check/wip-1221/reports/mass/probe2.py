import sys, json
from playwright.sync_api import sync_playwright
cal=sys.argv[1]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=br.new_context(timezone_id='Europe/Lisbon'); pg=ctx.new_page()
    pg.add_init_script("try{localStorage.setItem('calendar','%s')}catch(e){}"%cal)
    pg.goto('http://localhost:8794/index.html'); pg.wait_for_timeout(4000)
    r=pg.evaluate("""async ()=>{const P=ProprOP;const d=new Date(2026,11,25,12);const S=P.state();const k='Dec25_3';S.date=d;S.key=k;
      let parts=P.partsOf(k,d); const m=P.D.masses[k];
      let rs=null; try{rs=P.seasonalReadings(k,d)}catch(e){rs='err'+e}
      let m3=null; try{m3=P.m33Readings(k,m.readings)}catch(e){m3='err'+e}
      return {pk:Object.keys(parts), parts:JSON.stringify(parts).slice(0,900), mk:Object.keys(m), readings:JSON.stringify(m.readings).slice(0,400), rs:JSON.stringify(rs||'').slice(0,300), m3:JSON.stringify(m3).slice(0,500), pref:P.prefaceOf(k,d), R:P.rubricsOf(k,d), lg:JSON.stringify(P.lastGospelOf39(k,d)||'').slice(0,200), ord: typeof ORATIONS, keysw:Object.keys(window).filter(x=>/orat|ORAT|DOMIN|prefac|PREF|ORD/i.test(x))}}""")
    print(json.dumps(r,indent=1)[:5000])
