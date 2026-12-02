# usage: python3 shots.py OUTDIR [days] ; screenshots of the Passion fold of each day, phone (webkit) and desktop (chromium)
import sys, os
from playwright.sync_api import sync_playwright
from PIL import Image
out = sys.argv[1]; days = sys.argv[2].split(',') if len(sys.argv) > 2 else ['Quad6', 'Quad6t', 'Quad6w', 'Quad6f']
per = int(os.environ.get('PER', '3'))
OPEN = """() => { const d = Array.from(document.querySelectorAll('details.hw-fold')).find(x => /Pássio|Passio/.test(x.querySelector('summary').textContent)); if (!d) return null; d.open = true; d.scrollIntoView(); return d.getBoundingClientRect().top + window.scrollY; }"""
with sync_playwright() as p:
    for bname, ctxargs in (('webkit', dict(p.devices['iPhone 13'])), ('chromium', {'viewport': {'width': 1280, 'height': 900}})):
        b = getattr(p, bname).launch()
        for day in days:
            ctx = b.new_context(service_workers='block', **ctxargs)
            pg = ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
            pg.goto('http://localhost:8765/holyweek.html#' + day); pg.wait_for_selector('details.hw-fold', timeout=30000); pg.wait_for_timeout(2000)
            top = pg.evaluate(OPEN)
            if top is None: print(day, 'no Passion fold'); continue
            pg.wait_for_timeout(500)
            bottom = pg.evaluate("() => { const d = Array.from(document.querySelectorAll('details.hw-fold')).find(x => x.open && /Pássio|Passio/.test(x.querySelector('summary').textContent)); const r = d.getBoundingClientRect(); return r.bottom + window.scrollY; }")
            vh = ctxargs['viewport']['height']; y = top - 60; shots = []
            k = 0
            while y < bottom:
                pg.evaluate(f'window.scrollTo(0,{y})'); pg.wait_for_timeout(900)
                f = f'/tmp/pq/_tmp_{k}.png'
                try: pg.screenshot(path=f, timeout=60000)
                except Exception: pg.wait_for_timeout(3000); pg.screenshot(path=f, timeout=90000)
                shots.append(f); y += vh - 40; k += 1
                bottom = pg.evaluate("() => { const d = Array.from(document.querySelectorAll('details.hw-fold')).find(x => x.open && /Pássio|Passio/.test(x.querySelector('summary').textContent)); const r = d.getBoundingClientRect(); return r.bottom + window.scrollY; }")
            # montage: PER screens side by side
            ims = [Image.open(f) for f in shots]
            n = 0
            for i in range(0, len(ims), per):
                grp = ims[i:i + per]; w = sum(im.width for im in grp) + 10 * (len(grp) - 1); h = max(im.height for im in grp)
                M = Image.new('RGB', (w, h), 'gray'); x = 0
                for im in grp: M.paste(im, (x, 0)); x += im.width + 10
                if bname == 'webkit': M = M.resize((M.width // 2, M.height // 2))
                else: M = M.resize((int(M.width / 1.6), int(M.height / 1.6)))
                M.save(f'{out}/{day}_{bname}_{n:02d}.png'); n += 1
            for f in shots: os.remove(f)
            print(day, bname, 'screens', len(shots), 'images', n, 'errors', errs[:3])
            ctx.close()
        b.close()
