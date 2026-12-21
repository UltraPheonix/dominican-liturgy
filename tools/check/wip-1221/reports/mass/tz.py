import json
from playwright.sync_api import sync_playwright
cases=[('Europe/Lisbon','2026-12-31T23:30:00Z'),('Europe/Lisbon','2027-01-01T00:30:00Z'),('America/New_York','2027-01-01T04:30:00Z'),('America/New_York','2027-01-01T05:30:00Z'),('Pacific/Auckland','2026-12-31T10:30:00Z'),('Pacific/Auckland','2026-12-31T12:30:00Z'),('Europe/Lisbon','2028-02-28T23:30:00Z'),('Europe/Lisbon','2028-12-31T23:30:00Z'),('Europe/Lisbon','2030-05-01T10:00:00Z')]
JS="()=>({url:location.pathname,txt:(document.querySelector('main')||document.body).innerText.replace(/\\s+/g,' ').slice(0,260),inp:[...document.querySelectorAll('input[type=date]')].map(i=>i.value)})"
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for tz,t in cases:
        ctx=br.new_context(timezone_id=tz); pg=ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:100]))
        pg.clock.install(time=t)
        res=[]
        for page in ('today.html','ordo.html'):
            pg.goto('http://localhost:8794/'+page); pg.wait_for_timeout(2500)
            res.append(pg.evaluate(JS))
        print(tz,t,errs[:2])
        for r in res: print('   ',r['url'],r['inp'],r['txt'][:200])
        ctx.close()
