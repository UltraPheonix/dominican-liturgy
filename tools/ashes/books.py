"""The builder's booklets as PDFs, for the Ash Wednesday rite and the Pope's name in the Good Friday chant.
Run under the lock, the site on :8765:  flock /tmp/browser.lock python3 tools/ashes/books.py JOB [JOB ...]
JOB = cal:hash:book[:expect|expect...], e.g. 1939:5aw&d=2027-02-10&ordo=solemn:priest:Leóne. PDFs in /tmp/ash_books/.
With expectations, each must be in the booklet's text (a leading ! : must not be).
Each JOB opens booklet.html?b=<book>#<hash> (the same address as the builder's 'Print / PDF') with the calendar set."""
import asyncio, sys, os, re
from playwright.async_api import async_playwright
BASE = os.environ.get('SITE', 'http://localhost:8765')
OUT = '/tmp/ash_books'
ABORTED = ('fonts.googleapis.com', 'fonts.gstatic.com', 'cloudflareinsights.com')

async def one(b, cal, h, book):
    ctx = await b.new_context(viewport={'width': 1000, 'height': 900})
    for u in ABORTED: await ctx.route('**/%s/**' % u, lambda r: r.abort())
    await ctx.add_init_script("localStorage.setItem('calendar', '%s')" % cal + (";localStorage.setItem('hwRite', '1959')" if 'hw=1959' in h else ''))
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
    pg.on('requestfailed', lambda q: errs.append('failed: ' + q.url) if not any(x in q.url for x in ABORTED) else None)
    await pg.goto('%s/booklet.html?b=%s#%s' % (BASE, book, h))
    try: await pg.wait_for_selector('body.b-ready', timeout=150000)
    except Exception: errs.append('timeout: ' + str(await pg.evaluate("(document.getElementById('bStatus')||{}).textContent")))
    st = await pg.evaluate("(document.getElementById('bStatus')||{}).textContent")
    berr = await pg.evaluate("[...document.querySelectorAll('.b-err')].map(e => e.textContent)")
    txt = await pg.evaluate("document.body.innerText")
    name = '%s-%s-%s' % (re.sub(r'[^A-Za-z0-9]+', '_', h)[:40], cal, book)
    await pg.emulate_media(media='print')
    os.makedirs(OUT, exist_ok=True)
    pdf = '%s/%s.pdf' % (OUT, name)
    await pg.pdf(path=pdf, width='210mm', height='297mm', print_background=True, prefer_css_page_size=True)
    await ctx.close()
    return pdf, st, berr, errs, txt

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for job in sys.argv[1:]:
            cal, rest = job.split(':', 1); parts = rest.split(':'); h, book = parts[0], parts[1]
            exp = parts[2].split('|') if len(parts) > 2 and parts[2] else []
            pdf, st, berr, errs, txt = await one(b, cal, h, book)
            miss = [e for e in exp if (e[1:] in txt) if e.startswith('!')] + [e for e in exp if not e.startswith('!') and e not in txt]
            ok = not berr and not errs and not miss
            print('OK ' if ok else 'BAD', job[:90], '|', st, '| chant errors:', berr[:3], '| page errors:', errs[:4], '| missing/unwanted:', miss, '|', pdf)
        await b.close()
asyncio.run(main())
