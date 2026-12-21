import time
from playwright.sync_api import sync_playwright
t=time.time()
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=br.new_context().new_page()
    pg.goto('http://localhost:8794/index.html'); pg.wait_for_timeout(3000)
    print(pg.evaluate("()=>[typeof PREFACES, typeof window.PREFACES, Object.keys(window).filter(k=>/PREF|loadScript/i.test(k))]"))
    print(time.time()-t)
    t=time.time()
    print(pg.evaluate("async()=>{const P=ProprOP;let n=0;for(let i=0;i<60;i++){const d=new Date(2027,0,1+i,12);P.massesOf(d);n++}return n}"), time.time()-t)
