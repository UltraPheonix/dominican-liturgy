import sys,time
from playwright.sync_api import sync_playwright
ids=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':760,'height':900}); pg.goto('http://127.0.0.1:8793/h.html'); time.sleep(1)
    for i in ids:
        pg.evaluate("""async (i)=>{const o=document.getElementById('o');o.innerHTML='<div id=bx style="width:700px;background:#fff;padding:6px"></div>';
          const g=await (await fetch('data/chant/op/'+i+'.gabc')).text();OPChant.render(document.getElementById('bx'),g,{dropCap:false,keepTP:true});}""",i)
        time.sleep(2.5)
        pg.locator('#bx').screenshot(path='sc_%s.png'%i)
    b.close()
