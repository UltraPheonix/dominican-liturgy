import sys, json, time
from playwright.sync_api import sync_playwright
JS = open('/home/claude/dominican-liturgy/tools/check/overlap_check.js').read()
BASE = 'http://localhost:8765/'
URLS = sys.argv[2].split(',') if len(sys.argv) > 2 else ['holyweek.html', 'holyweek.html#Quad6f', 'index.html#Adv1', 'index.html#Pasc0', 'index.html#Pent', 'index.html#Epi2']
mode = sys.argv[1] if len(sys.argv) > 1 else 'plain'
BEFORE = mode.startswith('before')
mode = mode.replace('before-', '')
def scroll_all(pg):
    h = pg.evaluate("document.body.scrollHeight"); y = 0
    while y < h:
        y += 500; pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(120 if mode != 'slowscroll' else 40)
        h = pg.evaluate("document.body.scrollHeight")
    pg.wait_for_timeout(2500)
with sync_playwright() as p:
    for bname in (sys.argv[3].split(',') if len(sys.argv) > 3 else ['chromium', 'webkit']):
        bt = getattr(p, bname)
        b = bt.launch()
        ctxargs = dict(p.devices['iPhone 13']) if bname == 'webkit' else {'viewport': {'width': 390, 'height': 844}, 'device_scale_factor': 3, 'is_mobile': True, 'has_touch': True}
        if mode == 'dark': ctxargs['color_scheme'] = 'dark'
        ctx = b.new_context(service_workers='block', **ctxargs)
        if BEFORE:
            def rev(route):
                r = route.fetch(); t = r.text().replace('> 1e6)', '> Infinity)').replace('if (d) svg', 'if (false) svg')
                route.fulfill(response=r, body=t)
            ctx.route('**/min/app.js*', rev); ctx.route('**/min/chant.js*', rev)
        if mode in ('slowfont', 'all'):
            def slow(route):
                time.sleep(1.5); route.continue_()
            ctx.route('**/fonts/**', slow)
        tot = {'chants': 0, 'lines': 0, 'overlaps': 0, 'outside': 0, 'dupes': 0, 'unfit': 0}
        for u in URLS:
            pg = ctx.new_page(); pg.goto(BASE + u); pg.wait_for_timeout(3000)
            if mode in ('resize', 'all'):
                for w, hgt in ((375, 812), (844, 390), (390, 844)):
                    pg.set_viewport_size({'width': w, 'height': hgt}); pg.wait_for_timeout(700)
            scroll_all(pg)
            if mode in ('resize2', 'all'):
                for w, hgt in ((375, 812), (390, 844)):
                    pg.set_viewport_size({'width': w, 'height': hgt}); pg.wait_for_timeout(1500)
                scroll_all(pg)
            r = pg.evaluate(JS)
            for k in tot: tot[k] += r[k] if isinstance(r[k], int) else len(r[k])
            if r['overlaps'] or r['outside'] or r['dupes']: print(bname, u, json.dumps({k: r[k] for k in ('overlaps', 'outside', 'dupes')})[:400])
            pg.close()
        print(('BEFORE ' if BEFORE else 'AFTER ') + mode, bname, tot)
        b.close()
