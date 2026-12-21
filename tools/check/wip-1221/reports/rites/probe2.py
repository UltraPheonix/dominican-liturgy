from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,service_workers='block'); pg=c.new_page()
    pg.goto('http://127.0.0.1:8796/rites.html#anointing'); pg.wait_for_timeout(1500)
    print(json.dumps(pg.evaluate('''()=>[...document.querySelectorAll('.content,.content > *,.inner > *')].map(e=>[e.tagName,e.className,e.id,Math.round(e.getBoundingClientRect().top),Math.round(e.getBoundingClientRect().height),getComputedStyle(e).display,getComputedStyle(e).position,e.textContent.slice(0,60)])'''),indent=0))
    b.close()
