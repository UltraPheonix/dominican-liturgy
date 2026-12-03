"""D2 check (a) votive colours, (b) Maundy Thursday bells. flock /tmp/browser.lock python3 tools/handoff/scratch/massD2_ab.py"""
import asyncio
from playwright.async_api import async_playwright
B = 'http://localhost:8765'
async def page(b, url, cal, vw=1300, vh=900):
    ctx = await b.new_context(viewport={'width': vw, 'height': vh})
    for u in ('**/fonts.googleapis.com/**', '**/fonts.gstatic.com/**', '**/cloudflareinsights.com/**'): await ctx.route(u, lambda r: r.abort())
    await ctx.add_init_script("localStorage.setItem('calendar','%s');localStorage.setItem('role','priest')" % cal)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
    await pg.goto(B + url); await pg.wait_for_timeout(2500)
    return ctx, pg, errs
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        bad = 0
        for cal in ('1939', '1960'):
            for vw in (390, 1300):
                for k, want in (('C47pass', 'violet'), ('C104s', 'violet'), ('C93s', 'violet'), ('C89s', 'red')):
                    ctx, pg, errs = await page(b, '/index.html#%s&d=2027-01-19' % k, cal, vw, 844 if vw == 390 else 900)
                    c = await pg.evaluate("ProprOP.massColor ? ProprOP.massColor('%s', ProprOP.state().date) : ''" % k)
                    hd = await pg.evaluate("(document.querySelector('.color-label,.mcolor,[class*=colo]')||{}).textContent||''")
                    ok = c == want and not errs
                    print('OK ' if ok else 'BAD', cal, vw, k, c, repr(hd[:40]), errs[:2]); bad += not ok
                    await ctx.close()
            for hw in ('1939', '1959'):
                for vw in (390, 1300):
                    ctx, pg, errs = await page(b, '/holyweek.html#Quad6h&hw=%s&ordo=solemn' % hw, cal, vw, 844 if vw == 390 else 900)
                    t = await pg.evaluate("document.body.innerText")
                    ok = ('wooden clapper' in t or 'Tabella' in t) and not errs
                    print('OK ' if ok else 'BAD', cal, 'Quad6h', hw, vw, errs[:2]); bad += not ok
                    await ctx.close()
        print('bad', bad); await b.close()
asyncio.run(main())
