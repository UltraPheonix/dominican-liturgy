"""Superseded on 23 Dec 2026 by tools/check/proc_ui.js: a procession is drawn only when it is opened now, and this check waits for all of them.
Browser check of processions.html: every section's chants drawn (an svg in each .pc-gabc), no page or console errors,
390x844 and 1300x900, both calendars. Screenshots of chosen chants: SHOT=cc_sacris,cc_verbum (by the gabc's first words).
Run under the lock:  flock /tmp/browser.lock python3 tools/proc/check_page.py   (Mass helper C, 3 Dec 2026)"""
import asyncio, os, sys
from playwright.async_api import async_playwright
BASE = os.environ.get('SITE', 'http://localhost:8765'); OUT = '/tmp/mc/shots'; os.makedirs(OUT, exist_ok=True)
ABORTED = ('fonts.googleapis.com', 'fonts.gstatic.com', 'cloudflareinsights.com')
SHOT = [s for s in os.environ.get('SHOT', '').split(',') if s]
async def main():
    bad = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for vw, vh in ((390, 844), (1300, 900)):
            for cal in ('1939', '1960'):
                ctx = await b.new_context(viewport={'width': vw, 'height': vh})
                for u in ('**/fonts.googleapis.com/**', '**/fonts.gstatic.com/**', '**/cloudflareinsights.com/**'): await ctx.route(u, lambda r: r.abort())
                await ctx.add_init_script("try { localStorage.setItem('calendar', '%s') } catch (e) {}" % cal)
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
                pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
                pg.on('requestfailed', lambda q: errs.append('failed: ' + q.url) if not any(h in q.url for h in ABORTED) else None)
                await pg.goto(BASE + '/processions.html')
                for _ in range(60):   # every chant drawn (or 60 s)
                    await pg.wait_for_timeout(1000)
                    if await pg.evaluate("() => [...document.querySelectorAll('.pc-gabc')].every(x => x.querySelector('svg'))"): break
                r = await pg.evaluate("""() => { const out = {}; document.querySelectorAll('h2.pr-ph').forEach(h => { let n = h.nextElementSibling, g = 0, d = 0, w = 0;
                    for (; n && !n.matches('h2.pr-ph'); n = n.nextElementSibling) n.querySelectorAll('.pc-gabc').forEach(x => { g++; const s = x.querySelector('svg'); if (s) { d++; if (s.getBoundingClientRect().width > document.documentElement.clientWidth + 2) w++; } });
                    out[h.id] = [g, d, w]; }); return out; }""")
                nd = {k: v for k, v in r.items() if v[0] != v[1] or v[2]}
                ok = not nd and not errs
                print('OK ' if ok else 'BAD', vw, cal, 'sections', len(r), 'chants', sum(v[0] for v in r.values()), 'not drawn/too wide:', nd, errs[:4])
                bad += not ok
                if cal == '1939' and SHOT:
                    import re as _re
                    html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'processions.html'), encoding='utf8').read()
                    srcs = _re.findall(r'<div class="chant pc-gabc"[^>]*><script type="text/gabc">(.*?)</script>', html, _re.S)
                    els = await pg.query_selector_all('.pc-gabc')
                    for i, (el, src) in enumerate(zip(els, srcs)):
                        if any(s in src[:80] for s in SHOT):
                            await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(300)
                            await el.screenshot(path='%s/proc_%d_%02d.png' % (OUT, vw, i))
                await ctx.close()
        await b.close()
    print('problems:', bad)
asyncio.run(main())
