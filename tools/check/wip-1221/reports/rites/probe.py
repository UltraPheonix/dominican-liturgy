from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,service_workers='block'); pg=c.new_page()
    for u in ('rites.html#anointing','library.html','settings.html'):
        pg.goto('http://127.0.0.1:8796/'+u); pg.wait_for_timeout(1500)
        print(u, json.dumps(pg.evaluate('''()=>{let o=[];for(const s of ['.top','.content','.content > .inner','main','.rt-bar','.rt-sh summary','.rt-back']){const e=document.querySelector(s);if(!e)continue;const c=getComputedStyle(e),r=e.getBoundingClientRect();o.push([s,Math.round(r.top),Math.round(r.height),c.paddingTop,c.marginTop,c.color])}return [document.body.className,o]}''')))
    b.close()
