import re
from playwright.sync_api import sync_playwright
cases=[('S1228','2027-01-04','1939'),('C39s','2027-04-28','1960'),('Dec25_3','2026-12-29','1960'),('S1228','2026-12-28','1960'),('Pasc6s','2027-05-15','1960'),('Pasc6s','2027-05-15','1939')]
old=[('C39s','2027-04-28','1960'),('Dec25_3','2026-12-29','1960'),('S1228','2027-01-04','1939'),('S1228','2026-12-28','1960'),('Pent2','2027-06-01','1960'),('Pasc6s','2027-05-15','1960'),('Pasc6s','2027-05-15','1939')]
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=br.new_context(timezone_id='Europe/Lisbon'); pg=ctx.new_page()
    for k,d,cal in cases:
        pg.close(); pg=ctx.new_page()
        pg.goto('http://localhost:8794/index.html#%s&d=%s&ordo=low&cal=%s'%(k,d,cal)); pg.wait_for_timeout(5000)
        t=pg.evaluate("()=>document.querySelector('#mass').innerText")
        print('=====',k,d,cal,len(t))
        for pat in (r'.{0,30}\bN\. (Confess|Mart|Virg)\S*.{0,30}',r'.{0,40}Cum natus.{0,60}',r'.{0,40}Allel[uú]ia.{0,40}',r'.{0,30}Gl[oó]ria in excélsis.{0,20}',r'.{0,40}Sequ[eé]ntia.{0,40}'):
            m=re.findall(pat,t); print(pat[:20],len(m),[x.replace('\n',' ')[:110] for x in m[:2]])
