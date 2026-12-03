"""Mass helper D check: the Mass page (Communion of the faithful, the last Gospel's Deo gratias, no Laus tibi / Deo gratias
after the readings) and the people's booklet (postures, Communion). Run under the lock:
  flock /tmp/browser.lock python3 tools/handoff/scratch/massD_check.py [mass|book]"""
import asyncio, sys, os
from playwright.async_api import async_playwright
BASE = 'http://localhost:8765'
WHAT = sys.argv[1:] or ['mass', 'book']
ABORTED = ('fonts.googleapis.com', 'fonts.gstatic.com', 'cloudflareinsights.com')

async def ctx_for(b, vw, vh, cal, role='priest'):
    ctx = await b.new_context(viewport={'width': vw, 'height': vh})
    for u in ('**/fonts.googleapis.com/**', '**/fonts.gstatic.com/**', '**/cloudflareinsights.com/**'):
        await ctx.route(u, lambda r: r.abort())
    await ctx.add_init_script("try { localStorage.setItem('calendar', '%s'); localStorage.setItem('role', '%s') } catch (e) {}" % (cal, role))
    return ctx

def hook(pg, errs):
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)

MJS = """() => { const t = document.querySelector('#mass') ? document.querySelector('#mass').innerText : '';
  const i = t.indexOf('In princípio erat Verbum'), lg = i >= 0 ? t.slice(i, i + 1600) : '';
  const c = t.indexOf('Ecce Agnus Dei');
  return {len: t.length, laus: /Laus tibi/.test(t), lgDeo: /veritátis\\.?[\\s\\S]{0,40}Deo grátias/.test(lg), ecce: (t.match(/Ecce Agnus Dei/g)||[]).length,
    nonsum: (t.match(/non sum dignus/g)||[]).length, conf: (t.match(/Confíteor Deo/g)||[]).length,
    three: /three times/.test(t), sedBoth: /answer it in a low voice/.test(t)}; }"""

async def mass(b):
    bad = 0
    for vw, vh in ((390, 844), (1300, 900)):
        for cal in ('1939', '1960'):
            for role in ('priest', 'choir', 'pews', 'friar'):
                for f in ('low', 'sung', 'solemn', 'conv'):
                    if vw == 390 and f in ('sung',): continue
                    ctx = await ctx_for(b, vw, vh, cal, role); pg = await ctx.new_page(); errs = []; hook(pg, errs)
                    await pg.goto('%s/index.html#Pent3&ordo=%s' % (BASE, f)); await pg.wait_for_timeout(2200)
                    r = await pg.evaluate(MJS)
                    ok = not errs and not r['laus'] and r['len'] > 500
                    if role in ('priest',): ok = ok and r['lgDeo']
                    if f in ('solemn', 'conv'): ok = ok and r['sedBoth']
                    print('OK ' if ok else 'BAD', vw, cal, role, f, r, errs[:3])
                    if not ok: bad += 1
                    await ctx.close()
    print('mass bad', bad)

BJS = """() => { const t = document.body.innerText; const post = [...document.querySelectorAll('.b-post')].map(e => e.textContent);
  return {post, laus: /Laus tibi/.test(t), ecce: /Ecce Agnus Dei/.test(t), conf: (t.match(/Confíteor Deo/g)||[]).length, three: /three times/.test(t),
   note: /customary ones/.test(t), sedBoth: /answer it in a low voice/.test(t), err: [...document.querySelectorAll('.b-err')].map(e=>e.textContent)}; }"""

async def book(b):
    bad = 0
    for cal in ('1939', '1960'):
        for f in ('low', 'sung', 'conv'):
            ctx = await ctx_for(b, 1300, 900, cal); pg = await ctx.new_page(); errs = []; hook(pg, errs)
            await pg.goto('%s/booklet.html?b=cong#Pent3&ordo=%s' % (BASE, f))
            try: await pg.wait_for_selector('body.b-ready', timeout=90000)
            except Exception: errs.append('timeout')
            r = await pg.evaluate(BJS)
            ok = not errs and not r['laus'] and not r['err']
            print('OK ' if ok else 'BAD', cal, f, r, errs[:3])
            if not ok: bad += 1
            await ctx.close()
    print('book bad', bad)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        if 'mass' in WHAT: await mass(b)
        if 'book' in WHAT: await book(b)
        await b.close()
asyncio.run(main())
