"""Browser check of the Office page (run the site on :8765 first; run under `flock /tmp/browser.lock`):
    python3 tools/check/office_page.py [DATE ...]
For each date, both Offices (1954, 1909) and every Hour, at 390x844 and 1300x900: page errors, console errors, empty Hour,
Hours whose psalm lines are blank. Screenshots of the first date in /tmp/office_shots/. RITES=1909 checks one Office only.
CHANT=1: with the notes turned on (they are off when nobody has chosen them, so the plain check never draws a score): at 1300x900 every
visible score is scrolled to and must be drawn (24 Dec 2026)."""
import asyncio, sys, os
from playwright.async_api import async_playwright
BASE = os.environ.get('SITE', 'http://localhost:8765')
DATES = sys.argv[1:] or ['2026-12-03', '2027-02-15', '2027-04-17', '2027-07-21', '2027-08-08', '2026-11-16', '2026-12-06']
HOURS = ['Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Completorium']
CHANT = os.environ.get('CHANT') == '1'
async def main():
    os.makedirs('/tmp/office_shots', exist_ok=True); bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for vw, vh in (((1300, 900),) if CHANT else ((390, 844), (1300, 900))):
            for rite in os.environ.get('RITES', '1954,1909').split(','):
                ctx = await b.new_context(viewport={'width': vw, 'height': vh})
                await ctx.route('**/fonts.googleapis.com/**', lambda r: r.abort()); await ctx.route('**/fonts.gstatic.com/**', lambda r: r.abort())
                await ctx.route('**/cloudflareinsights.com/**', lambda r: r.abort())
                await ctx.add_init_script("localStorage.setItem('officeRite', '%s')" % rite)
                if CHANT: await ctx.add_init_script("localStorage.setItem('officeChant', '1')")
                pg = await ctx.new_page(); errs = []; scores = 0
                pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
                pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
                pg.on('requestfailed', lambda q: errs.append('failed: ' + q.url) if not any(x in q.url for x in ('fonts.g', 'cloudflareinsights')) else None)
                for i, d in enumerate(DATES):
                    for h in HOURS:
                        await pg.goto('%s/office.html#%s&d=%s' % (BASE, h, d)); await pg.wait_for_timeout(700)
                        r = await pg.evaluate("""() => { const m = document.querySelector('#office'); const t = m ? m.innerText : '';
                            const vs = [...document.querySelectorAll('#office .vs, #office .o-l.vs')]; const blank = vs.filter(x => !x.innerText.trim()).length;
                            return {len: t.length, blank, rite: (document.querySelector('#rite')||{}).value, title: (document.querySelector('#dayTitle')||{}).innerText}; }""")
                        if r['len'] < 200 or r['blank'] or r['rite'] != rite:
                            # 16 Dec 2026: the first page of a rite can take longer than 700 ms (the 1909 data loads cold);
                            # look again after 3 s before calling it a problem (a page that stays empty still fails)
                            await pg.wait_for_timeout(3000)
                            r = await pg.evaluate("""() => { const m = document.querySelector('#office'); const t = m ? m.innerText : '';
                                const vs = [...document.querySelectorAll('#office .vs, #office .o-l.vs')]; const blank = vs.filter(x => !x.innerText.trim()).length;
                                return {len: t.length, blank, rite: (document.querySelector('#rite')||{}).value, title: (document.querySelector('#dayTitle')||{}).innerText}; }""")
                        if r['len'] < 200 or r['blank'] or r['rite'] != rite:
                            bad += 1; print('PROBLEM', vw, rite, d, h, r)
                        if CHANT:
                            await pg.wait_for_timeout(1500)
                            n, left = await pg.evaluate("""async () => { const W = ms => new Promise(z => setTimeout(z, ms));
                                const C = () => [...document.querySelectorAll('#office .chant')].filter(x => x.offsetParent !== null); const open = () => C().filter(x => !x.querySelector('svg'));
                                for (let k = 0; k < 4 && (k === 0 || open().length); k++) for (const x of open()) { if (x.querySelector('svg')) continue; x.scrollIntoView({block: 'center'}); for (let j = 0; j < 20 && !x.querySelector('svg'); j++) await W(60); }
                                return [C().length, open().map(x => (x.dataset.id || x.className) + ' ' + x.innerText.slice(0, 40)).slice(0, 6)]; }""")
                            scores += n
                            if left: bad += 1; print('NOT DRAWN', rite, d, h, left)
                        if i == 0 and h in ('Laudes', 'Vespera'):
                            await pg.screenshot(path='/tmp/office_shots/%s-%d-%s-%s.png' % (rite, vw, d, h))
                if errs: bad += len(errs); print('ERRORS', vw, rite, errs[:5])
                print('done', vw, rite, len(DATES) * 8, 'pages', *(['scores', scores] if CHANT else []))
                await ctx.close()
        await b.close()
    print('problems:', bad)
asyncio.run(main())
