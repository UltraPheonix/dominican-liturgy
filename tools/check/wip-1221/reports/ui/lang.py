from playwright.sync_api import sync_playwright
B="http://127.0.0.1:8795/"
JS="""()=>{const vis=e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.height>0&&s.display!='none'&&s.visibility!='hidden'};
const q=s=>[...document.querySelectorAll(s)];
return {html:document.documentElement.className,la:q('[lang=la]').filter(vis).length,en:q('[lang=en]').filter(vis).length,
 laSel:q('.la,.lat').filter(vis).length,enSel:q('.en').filter(vis).length,ls:q('.ls').filter(vis).length,
 on:q('button.on').map(b=>b.innerText.trim()).join('|'),sample:(document.querySelector('main')||document.body).innerText.slice(0,0)+[...document.querySelectorAll('.rb-body p, .rb p, article p, main p, .ls')].filter(vis).slice(2,6).map(e=>e.innerText.slice(0,70)).join(' // ').replace(/\\n/g,' / ')}}"""
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':390,'height':844})
    ctx.add_init_script("try{localStorage.setItem('seenNew','2026-12-13');localStorage.setItem('tourDone','1');localStorage.setItem('welDone','1');localStorage.setItem('plcDone','1')}catch(e){}")
    pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    for u in ['rubrics.html','breviary-rubrics.html','caeremoniale.html']:
        pg.goto(B+u);pg.wait_for_timeout(2500)
        print(u,'default',pg.evaluate(JS))
        for lab in ['English','Both','Latin']:
            btn=pg.locator('.pl-lang button[data-v=%s]'%{'English':'en','Both':'both','Latin':'la'}[lab]).first
            try:
                btn.click(timeout=3000);pg.wait_for_timeout(700)
                print(u,lab,pg.evaluate(JS))
                pg.screenshot(path=f'/tmp/qc/out/ui/s/lang_{u[:-5]}_{lab}.png')
            except Exception as e: print(u,lab,'ERR',str(e)[:100])
        pg.goto(B+u);pg.wait_for_timeout(1500);print(u,'reload',pg.evaluate("()=>[...document.querySelectorAll('button.on')].map(b=>b.innerText)"))
    print(errs)
