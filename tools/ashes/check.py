"""Browser check of the Ash Wednesday rite (tools/ashes/build.js) and the Pope's name in chant (js/names.js gabcPope).
Run the site on :8765 first and run under the lock:  flock /tmp/browser.lock python3 tools/ashes/check.py [what ...]
what: mass (default), pope, shots. Screenshots in /tmp/ash_shots/."""
import asyncio, sys, os
from playwright.async_api import async_playwright
BASE = os.environ.get('SITE', 'http://localhost:8765')
WHAT = sys.argv[1:] or ['mass']
OUT = '/tmp/ash_shots'
# requests aborted on purpose (fonts, analytics): their 'Failed to load resource' console lines are not page errors;
# any other failed request is reported
ABORTED = ('fonts.googleapis.com', 'fonts.gstatic.com', 'cloudflareinsights.com')

async def ctx_for(b, vw, vh, cal):
    ctx = await b.new_context(viewport={'width': vw, 'height': vh})
    for u in ('**/fonts.googleapis.com/**', '**/fonts.gstatic.com/**', '**/cloudflareinsights.com/**'):
        await ctx.route(u, lambda r: r.abort())
    await ctx.add_init_script("localStorage.setItem('calendar', '%s')" % cal)
    return ctx

async def scroll_all(pg):
    h = await pg.evaluate('document.body.scrollHeight')
    y = 0
    while y < h:
        await pg.evaluate('window.scrollTo(0, %d)' % y); await pg.wait_for_timeout(120); y += 700
        h = await pg.evaluate('document.body.scrollHeight')
    await pg.wait_for_timeout(1500)

async def mass(b):
    bad = 0
    for vw, vh in ((390, 844), (1300, 900)):
        for cal in ('1939', '1960'):
            for ordo in ('', '&ordo=solemn', '&ordo=low'):
                ctx = await ctx_for(b, vw, vh, cal); pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
                pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
                pg.on('requestfailed', lambda q: errs.append('failed: ' + q.url) if not any(h in q.url for h in ABORTED) else None)
                await pg.goto('%s/index.html#5aw&d=2027-02-10%s' % (BASE, ordo)); await pg.wait_for_timeout(2500)
                await scroll_all(pg)
                r = await pg.evaluate("""() => { const secs = [...document.querySelectorAll('#mass section.hw')];
                    const ch = [...document.querySelectorAll('#mass section.hw .hw-chant')];
                    const drawn = ch.filter(c => c.querySelector('svg')).length;
                    const err = [...document.querySelectorAll('#mass .error, #mass .b-err')].map(e => e.innerText);
                    const first = document.querySelector('#mass section.hw');
                    const intro = document.querySelector('#mass section[data-part="in"]');
                    const before = first && intro ? !!(first.compareDocumentPosition(intro) & Node.DOCUMENT_POSITION_FOLLOWING) : null;
                    return {secs: secs.length, src: secs[0] ? (secs[0].querySelector('.hw-src')||{}).innerText : '', chants: ch.length, drawn, err, before,
                            text: secs[0] ? secs[0].innerText.slice(0, 80) : ''}; }""")
                ok = r['secs'] == 1 and r['chants'] >= 10 and r['drawn'] == r['chants'] and not r['err'] and r['before'] and not errs
                print('OK ' if ok else 'BAD', vw, cal, ordo or '(propers)', r, errs[:4])
                if not ok: bad += 1
                if ordo == '&ordo=solemn':
                    os.makedirs(OUT, exist_ok=True)
                    el = await pg.query_selector('#mass section.hw')
                    if el:
                        await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(500)
                        await pg.screenshot(path='%s/mass-%s-%d-top.png' % (OUT, cal, vw))
                        await el.screenshot(path='%s/mass-%s-%d-rite.png' % (OUT, cal, vw))
                await ctx.close()
    return bad

async def pope(b):
    """Good Friday 1939 rite (holyweek.html and the Mass page), Holy Saturday Exsultet, the processions page."""
    bad = 0
    for vw, vh in ((390, 844), (1300, 900)):
        for cal in ('1939', '1960'):
            ctx = await ctx_for(b, vw, vh, cal); pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
            pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
            pg.on('requestfailed', lambda q: errs.append('failed: ' + q.url) if not any(h in q.url for h in ABORTED) else None)
            for url, ids in (('holyweek.html#Quad6f&d=2027-03-26&hw=1939', ['op-hw-quad6f-06']), ('holyweek.html#Quad6s&d=2027-03-27&hw=1939', ['op-exsultet-5'])):
                await pg.goto(BASE + '/' + url); await pg.wait_for_timeout(2500)
                for i in ids:
                    w = await pg.query_selector('.hw-chant[data-id="%s"]' % i)
                    if not w: print('BAD no chant', i, url); bad += 1; continue
                    await w.scroll_into_view_if_needed(); await pg.wait_for_timeout(2500)
                    t = await w.evaluate("w => [...w.querySelectorAll('svg text')].map(x => x.textContent).join('')")
                    has = 'Leóne' in t or 'Le' in t and 'ne' in t
                    print('OK ' if 'Leó' in t and 'N.' not in t else 'BAD', vw, cal, i, t[:0] or repr(t[t.find('Pa'):t.find('Pa') + 60]))
                    if 'Leó' not in t: bad += 1
                    if vw == 1300 and cal == '1939':
                        os.makedirs(OUT, exist_ok=True); await w.screenshot(path='%s/pope-%s.png' % (OUT, i))
            await pg.goto(BASE + '/processions.html#extraordinariae'); await pg.wait_for_timeout(3000)
            t = await pg.evaluate("() => [...document.querySelectorAll('.pc-gabc')].filter(b => /Pa\\(h\\)pa/.test(b.querySelector('script').textContent)).map(b => [...b.querySelectorAll('svg text')].map(x => x.textContent).join('')).join('|')")
            print('OK ' if 'Leónem' in t.replace('­', '') or 'Leó' in t else 'BAD', vw, cal, 'processions ex_papa', repr(t[t.find('fá'):t.find('fá') + 50]))
            if 'Leó' not in t: bad += 1
            if errs: bad += len(errs); print('ERRORS', vw, cal, errs[:5])
            await ctx.close()
    return bad

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        bad = 0
        if 'mass' in WHAT: bad += await mass(b)
        if 'pope' in WHAT: bad += await pope(b)
        await b.close()
    print('problems:', bad)
asyncio.run(main())
