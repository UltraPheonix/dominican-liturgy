from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,service_workers='block'); pg=c.new_page()
    pg.goto('http://127.0.0.1:8796/rites.html#anointing'); pg.wait_for_timeout(1500)
    print(json.dumps(pg.evaluate('''()=>{const q=(s,p)=>{const c=getComputedStyle(document.querySelector(s),p);return [s,p,c.content,c.display,c.height,c.paddingTop,c.marginTop,c.position]};
      return ['.content','.content > .inner','main','.rt-bar'].flatMap(s=>[q(s,null),q(s,'::before'),q(s,'::after')])}''')))
    c2=b.new_context(viewport={'width':1300,'height':900},service_workers='block'); p2=c2.new_page(); p2.goto('http://127.0.0.1:8796/rites.html'); p2.wait_for_timeout(1500)
    print(json.dumps(p2.evaluate('''()=>[...document.querySelectorAll('.top .nav a')].map(a=>[a.textContent,getComputedStyle(a).order,a.className,a.getAttribute('style'),a.scrollWidth,a.clientWidth])''')))
    b.close()
