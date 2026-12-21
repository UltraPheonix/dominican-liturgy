from playwright.sync_api import sync_playwright
B="http://127.0.0.1:8795/"
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':390,'height':844})
    ctx.add_init_script("localStorage.setItem('seenNew','2026-12-13');localStorage.setItem('tourDone','1');localStorage.setItem('welDone','1')")
    pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    for h in ['tones','chants','','psalms','processions','prayers','rubrics']:
        pg.goto(B+'library.html'+('#'+h if h else ''));pg.wait_for_timeout(2000)
        info=pg.evaluate("""()=>({hash:location.hash,h1:(document.querySelector('h1')||{}).innerText,active:[...document.querySelectorAll('[aria-selected=true],.on,.active,.sel')].slice(0,4).map(e=>e.tagName+'.'+e.className+':'+e.innerText.trim().slice(0,20)),tabs:[...document.querySelectorAll('[role=tab],.lib-tab,.tabs a,.tabs button')].map(e=>e.innerText.trim().slice(0,15))})""")
        print(h,info)
        pg.screenshot(path=f'/tmp/qc/out/ui/s/lib_{h or "none"}.png')
    print(errs)
