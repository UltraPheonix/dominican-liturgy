import asyncio
from playwright.async_api import async_playwright
import os
PORT = os.environ.get("PORT", "8768")
FIXED = os.environ.get("SWEEP_WAIT") == "fixed"           # the old fixed wait of 3 s a case (for comparison)
DUMP = {} if os.environ.get("SWEEP_DUMP") else None       # every case's result, written to that file (for comparison)
DEPS = set()                                               # every file of the site the Mass page asked for: tools/check/mass_deps.txt
KEYS = ['Adv1','Dec25_3','Epi','Quad1w','Quad4w','Pasc0','Pent0','CorpusChristi','Pent3','S0804','S1004','S1102','C114s','C82s']
FORMS = ['low','sung','solemn','conv']
CASES = [(k,f,rub,x) for k in KEYS for f in FORMS for rub in ['', 'full'] for x in ([''] if not rub else ['', '&sac=tab&prel=bp', '&sac=exp&prel=pope&serv=one'])]
# both calendars (1960 is the default since 29 Nov. 2026): every other case in 1939
CASES = [(k, f, rub, x + ('&cal=1939' if i % 2 else '')) for i, (k, f, rub, x) in enumerate(CASES)]
JS = """()=>{const rs=[...document.querySelectorAll('#mass .o-rub')].map(e=>(e.querySelector('summary')||e).textContent.trim());
 const dup=rs.filter((t,i)=>rs.indexOf(t)!==i);
 const heads=[...document.querySelectorAll('#mass .part-head h2')].map(e=>e.textContent);
 const empty=[...document.querySelectorAll('#mass section.ordo')].filter(s=>!s.querySelector('.o-line,.o-rub,.chant,.reading,.tone')).length;
 return {n:rs.length, dup:[...new Set(dup)], empty, hasCanon:heads.includes('Canon Missæ'), last:heads.slice(-2)}}"""
async def worker(b, q, out, patience=3.0):
    pg = await b.new_page(viewport={'width': 1000, 'height': 1000})
    errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
    reqs = []; pg.on('request', lambda rq: reqs.append(rq.url.split('://', 1)[-1].split('/', 1)[-1].split('?')[0].split('#')[0]) if ('localhost:%s' % PORT) in rq.url else None)
    loop = asyncio.get_event_loop()
    while q:
        k, f, rub, x = q.pop()
        n0 = len(errs)
        await pg.goto('http://localhost:%s/index.html' % PORT + '?n=%d#%s&ordo=%s&rub=%s%s' % (len(q), k, f, rub, x), wait_until='domcontentloaded', timeout=120000)
        if FIXED:
            await pg.wait_for_timeout(3000); r = await pg.evaluate(JS)
        else:
            # speed (11 Dec 2026): instead of a fixed 3 s, wait until the page has settled: nothing fetched for half a second
            # (networkidle), then the same result read twice 300 ms apart with the Canon there; never longer than the old 3 s
            # after the page is read, so a slow case is judged exactly as before
            t0 = loop.time()
            try: await pg.wait_for_load_state('networkidle', timeout=3000)
            except Exception: pass
            r = await pg.evaluate(JS)
            while loop.time() - t0 < patience:
                await pg.wait_for_timeout(300)
                r2 = await pg.evaluate(JS)
                if r2 == r and r['hasCanon']: break
                r = r2
        if DUMP is not None: DUMP[(k, f, rub, x)] = r
        for u in reqs: DEPS.add(u)
        reqs.clear()
        if [d for d in r['dup'] if not d.startswith(('Tabernacle','Exposition'))] or r['empty'] or not r['hasCanon'] or len(errs) > n0 or r['n'] == 0:
            out.append((k, f, rub, x, r, errs[n0:]))
async def m():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        q = list(CASES); out = []
        await asyncio.gather(*[worker(b, q, out) for _ in range(3)])
        # a second look (22 Dec 2026): on a loaded machine a page may need more than 3 s, and was then judged half drawn (6 of 224 flagged, none of them real).
        # What was flagged is loaded once more, one at a time and with up to 15 s; the judgement is the same, and what is still wrong stays flagged
        if out:
            first = [o[:4] for o in out]; print('second look:', len(first)); out = []; await worker(b, list(first), out, 15.0)
        for o in sorted(out, key=str): print(o)
        if DUMP is not None:
            import json; json.dump({'|'.join(c): DUMP[c] for c in DUMP}, open(os.environ['SWEEP_DUMP'], 'w'), sort_keys=True, ensure_ascii=False)
        # the files the sweep exercises: tools/push_files.sh runs the sweep only when a pushed file is among them
        if not out and os.environ.get("SWEEP_DEPS"):
            open(os.environ['SWEEP_DEPS'], 'w').write('\n'.join(sorted(d or 'index.html' for d in DEPS)) + '\n')
        print('cases', len(CASES), 'flagged', len(out)); await b.close()
asyncio.run(m())
