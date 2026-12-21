from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':390,'height':844})
    ctx.add_init_script("localStorage.setItem('seenNew','2026-12-13');localStorage.setItem('tourDone','1');localStorage.setItem('welDone','1');localStorage.setItem('plcDone','1')")
    pg=ctx.new_page()
    for d in ['2026-12-18','2026-12-20']:
        pg.goto('http://127.0.0.1:8795/ordo.html#'+d);pg.wait_for_timeout(2500)
        print(d,pg.evaluate("()=>[...document.querySelectorAll('.od-day,.od-card,article,.od-d')].slice(0,9).map(e=>e.innerText.replace(/\\n+/g,' | ').slice(0,150)).join('\\n')"))
