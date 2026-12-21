# dumps the finished page's Latin (rubrics in full, everything open) for each rite and edition; also checks every choice
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); er=[]
    c=b.new_context(viewport={'width':1200,'height':900},service_workers='block')
    c.add_init_script('localStorage.setItem("ritesLang","la@tap");localStorage.setItem("rites",JSON.stringify({era:"old",rub:"full",sw:{}}))')
    pg=c.new_page(); pg.on('pageerror',lambda e:er.append(str(e)))
    for r in ('penance','anointing'):
        for era in ('old','new'):
            pg.goto('http://127.0.0.1:8796/rites.html'); pg.goto('http://127.0.0.1:8796/rites.html#'+r); pg.wait_for_timeout(900)
            i=0 if era=='old' else 1; pg.evaluate('document.querySelectorAll(".rt-eds button")[%d].click()'%i); pg.wait_for_timeout(300)
            pg.evaluate('document.querySelectorAll("#rites details").forEach(d=>d.open=true)'); pg.wait_for_timeout(200)
            t=pg.evaluate('''()=>[...document.querySelectorAll('#rtText .rt-l,#rtText .rt-psalm .rt-pair,#rtText .rt-psalm h4,#rtText .rt-t2')].map(e=>e.innerText.replace(/\\n+/g,' / ')).join('\\n')''')
            open('/tmp/qc/out/rites/page_%s_%s.txt'%(r,era),'w').write(t); print(r,era,len(t),t.count('undefined'),t.count('{'),t.count('[['),t.count('*'))
    print('errors',er); b.close()
