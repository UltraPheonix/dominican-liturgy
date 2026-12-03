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
    await ctx.add_init_script("try { localStorage.setItem('calendar', '%s') } catch (e) {}" % cal)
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
                    const foot = [...document.querySelectorAll('#mass section')].find(s => /Ad pedem altaris/.test(s.innerText));
                    const fold = document.querySelector('#mass section.hw details.hw-fold');
                    return {foot: foot ? (/Confíteor Deo/.test(foot.innerText) ? 'confiteor' : '') + (/1965[)], p[.] 41/.test(foot.innerText) ? 'M65p41' : '') : null,
                            psalms: fold ? fold.querySelectorAll('.hw-l').length + 'ps/' + fold.querySelectorAll('.hw-t').length + 'v' : 0, secs: secs.length, src: secs[0] ? (secs[0].querySelector('.hw-src')||{}).innerText : '', chants: ch.length, drawn, err, before,
                            text: secs[0] ? secs[0].innerText.slice(0, 80) : ''}; }""")
                ok = r['secs'] == 1 and r['chants'] >= 10 and r['drawn'] == r['chants'] and not r['err'] and r['before'] and not errs
                # the seven psalms printed (7 headings, 118 verses + 7 Glória Patri); the foot of the altar: 1939 with the
                # Confession, 1960 without (Missale O.P. 1965, p. 41); none when the Order of Mass is not shown
                ok = ok and r['psalms'] == '7ps/125v' and r['foot'] == (None if not ordo else 'confiteor')   # both calendars (Joseph, RULINGS 3 Dec 17:07)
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
                await pg.goto('about:blank'); await pg.goto(BASE + '/' + url); await pg.wait_for_timeout(3500)
                await pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                for i in ids:
                    w = await pg.query_selector('.hw-chant[data-id="%s"]' % i)
                    if not w: print('BAD no chant', i, url); bad += 1; continue
                    await w.scroll_into_view_if_needed(); await pg.wait_for_timeout(2500)
                    t = (await w.evaluate("w => [...w.querySelectorAll('svg text')].map(x => x.textContent).join('')")).replace('-', '').replace('‐', '')
                    print('OK ' if 'PapanostroLeóne' in t and 'PapanostroN.' not in t else 'BAD', vw, cal, i, t[:0] or repr(t[t.find('Pa'):t.find('Pa') + 60]))
                    if 'PapanostroLeóne' not in t: bad += 1
                    if vw == 1300 and cal == '1939':
                        os.makedirs(OUT, exist_ok=True); await w.screenshot(path='%s/pope-%s.png' % (OUT, i))
            await pg.goto(BASE + '/processions.html#extraordinariae'); await pg.wait_for_timeout(15000)   # 71 chants are drawn one after another
            ts = await pg.evaluate("() => [...document.querySelectorAll('.pc-gabc')].map(b => [...b.querySelectorAll('svg text')].map(x => x.textContent).join(''))")
            import re as _re
            t = '|'.join(_re.sub(r'[\s\-‐\u00ad]', '', x) for x in ts)
            t = t[max(0, t.find('tuumLeónem') - 10):t.find('tuumLeónem') + 30] if 'tuumLeónem' in t else ''
            fill = await pg.evaluate("() => /fámulum tuum Leónem quem/.test(document.body.innerText) && /servant Leo, whom/.test(document.body.innerText)")
            print('OK ' if fill else 'BAD', vw, cal, 'processions text fill (Latin, English)')
            if not fill: bad += 1
            print('OK ' if 'tuumLeónem' in t else 'BAD', vw, cal, 'processions ex_papa', repr(t[t.find('fá'):t.find('fá') + 50]))
            if 'Leó' not in t: bad += 1
            if errs: bad += len(errs); print('ERRORS', vw, cal, errs[:5])
            await ctx.close()
    return bad

async def proc(b):
    """Corpus Christi on processions.html (the section #corpus, its 7 chants drawn) and the Mass page's link to it."""
    bad = 0
    for vw, vh in ((390, 844), (1300, 900)):
        for cal in ('1939', '1960'):
            ctx = await ctx_for(b, vw, vh, cal); pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
            pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
            pg.on('requestfailed', lambda q: errs.append('failed: ' + q.url) if not any(h in q.url for h in ABORTED) else None)
            await pg.goto(BASE + '/processions.html#corpus'); await pg.wait_for_timeout(4000)
            r = await pg.evaluate("""() => { const h = document.getElementById('corpus'); if (!h) return null; let n = h.nextElementSibling, g = 0, d = 0, t = 0;
                for (; n && !n.matches('h2.pr-ph'); n = n.nextElementSibling) { n.querySelectorAll('.pc-gabc').forEach(x => { g++; if (x.querySelector('svg')) d++; }); if (n.matches('.pr-pair')) t++; }
                return {chants: g, drawn: d, pairs: t, toc: !!document.querySelector('a[href="#corpus"]')}; }""")
            ok = r and r['chants'] == 11 and r['drawn'] == 11 and r['toc'] and not errs
            print('OK ' if ok else 'BAD', vw, cal, 'processions #corpus', r, errs[:4])
            if not ok: bad += 1
            if vw == 390 and cal == '1960':
                os.makedirs(OUT, exist_ok=True)
                el = await pg.query_selector('#corpus'); await el.scroll_into_view_if_needed(); await pg.wait_for_timeout(600)
                await pg.screenshot(path='%s/proc-corpus-390.png' % OUT)
            await pg.goto('about:blank'); await pg.goto(BASE + '/index.html#CorpusChristi&d=2027-05-27'); await pg.wait_for_timeout(3000)
            lk = await pg.evaluate("() => !!document.querySelector('a[href*=\"processions.html#corpus\"]')")
            print('OK ' if lk else 'BAD', vw, cal, 'Mass page link to the procession', errs[:3])
            if not lk: bad += 1
            await ctx.close()
    return bad

async def builder(b):
    """The booklet builder on a day of Holy Week: the choice "Holy Week rite" only when the Holy Week page's rite is 1959."""
    bad = 0
    for vw, vh in ((390, 844), (1300, 900)):
        for cal in ('1939', '1960'):
            for rite in ('', '1959'):
                ctx = await ctx_for(b, vw, vh, cal)
                if rite: await ctx.add_init_script("try { localStorage.setItem('hwRite', '1959') } catch (e) {}")
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
                pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
                await pg.goto(BASE + '/booklet.html#Quad6f&d=2027-03-26&ordo=solemn'); await pg.wait_for_timeout(5000)
                r = await pg.evaluate("""() => { const s = [...document.querySelectorAll('.bld-sec')].find(x => /Holy Week rite/.test(x.textContent));
                    const f = document.querySelector('.bld-frame iframe'); return {shown: !!(s && !s.hidden), on: s ? [...s.querySelectorAll('[aria-checked="true"]')].map(x => x.textContent).join() : '', src: f ? f.getAttribute('src') || '' : ''}; }""")
                ok = r['shown'] == bool(rite) and (not rite or ('hw=1959' in r['src'] and '1959' in r['on'])) and not errs
                print('OK ' if ok else 'BAD', vw, cal, 'hwRite=' + (rite or '-'), r, errs[:3])
                if not ok: bad += 1
                if rite and vw == 1300 and cal == '1960':
                    os.makedirs(OUT, exist_ok=True); await pg.screenshot(path='%s/builder-hw59.png' % OUT)
                await ctx.close()
    return bad

async def candle(b):
    """Candlemas: the prayers at the foot in both calendars (Joseph, RULINGS.md 3 Dec 2026 17:07; no M65 p. 382 rubric)."""
    bad = 0
    for vw, vh in ((390, 844), (1300, 900)):
        for cal in ('1939', '1960'):
            ctx = await ctx_for(b, vw, vh, cal); pg = await ctx.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
            pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
            await pg.goto(BASE + '/index.html#S0202&d=2027-02-02&ordo=solemn'); await pg.wait_for_timeout(3500)
            r = await pg.evaluate("""() => { const f = [...document.querySelectorAll('#mass section')].find(s => /Ad pedem altaris/.test(s.innerText));
                return f ? {conf: /Confíteor Deo/.test(f.innerText), p382: /1965[)], p[.] 382/.test(f.innerText), end: /Here ends what is left out/.test(f.innerText)} : null; }""")
            ok = r and r['conf'] and not r['p382'] and not errs   # both calendars: the 1939 foot (Joseph, RULINGS 3 Dec 17:07)
            print('OK ' if ok else 'BAD', vw, cal, 'Candlemas foot', r, errs[:3])
            if not ok: bad += 1
            await ctx.close()
    return bad

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        bad = 0
        if 'mass' in WHAT: bad += await mass(b)
        if 'pope' in WHAT: bad += await pope(b)
        if 'proc' in WHAT: bad += await proc(b)
        if 'builder' in WHAT: bad += await builder(b)
        if 'candle' in WHAT: bad += await candle(b)
        await b.close()
    print('problems:', bad)
asyncio.run(main())
