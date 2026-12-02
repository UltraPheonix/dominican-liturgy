import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    for h in ['Quad6', 'Quad6t', 'Quad6w', 'Quad6f']:
        pg = b.new_page(viewport={'width': 900, 'height': 1000})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: errs.append(m.text) if m.type in ('error', 'warning') else None)
        pg.goto('http://localhost:8765/holyweek.html#' + h)
        pg.wait_for_timeout(2500)
        H = pg.evaluate('document.body.scrollHeight'); y = 0
        while y < H:
            y += 900; pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(150); H = pg.evaluate('document.body.scrollHeight')
        pg.wait_for_timeout(4000)
        r = pg.evaluate("""() => ({svgs: document.querySelectorAll('svg').length,
          failed: Array.from(document.querySelectorAll('.o-msg')).filter(e => /could not be drawn/.test(e.textContent)).length,
          passio: (document.body.innerHTML.match(/op-passio-[a-z]+-\\d+/g) || []).length,
          text: /Passio|PASSIO|Jesus/.test(document.body.innerText)})""")
        print(h, r, 'errors:', errs[:3])
        pg.close()
    b.close()
