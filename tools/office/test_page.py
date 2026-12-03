"""Browser test of the 1954 Office page: every Hour of a spread of days at 390x844 and 1300x900, no console errors, the Hour
drawn (not the error message), no 'N.' / DO references / empty sections in the text. Run under the shared lock:
    flock /tmp/browser.lock python3 tools/office/test_page.py [--days 2026-11-02,...] [--chant] [--rite 1954|1909]
Server: bash /tmp/srv.sh (port 8765)."""
import argparse, re, sys
from playwright.sync_api import sync_playwright

DAYS = ['2026-11-02', '2026-12-06', '2027-01-13', '2027-02-10', '2027-02-17', '2027-03-25', '2027-03-27', '2027-03-30',
        '2027-04-05', '2027-04-25', '2027-04-30', '2027-07-06', '2027-07-10', '2027-10-03']
HOURS = ['Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Completorium']
ap = argparse.ArgumentParser(); ap.add_argument('--days'); ap.add_argument('--chant', action='store_true'); ap.add_argument('--rite', default='1954')
ap.add_argument('--hours'); ap.add_argument('--sizes', default='390x844,1300x900')
a = ap.parse_args()
days = a.days.split(',') if a.days else DAYS
hours = a.hours.split(',') if a.hours else HOURS
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'])
    for size in a.sizes.split(','):
        w, h = map(int, size.split('x'))
        ctx = b.new_context(viewport={'width': w, 'height': h})
        ctx.add_init_script("localStorage.setItem('officeRite','%s');localStorage.setItem('officeChant','%s');" % (a.rite, '1' if a.chant else '0'))
        pg = ctx.new_page(); errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        for d in days:
            for hr in hours:
                errs.clear()
                pg.goto('http://localhost:8765/office.html#%s&d=%s' % (hr, d))
                try: pg.wait_for_function("document.querySelector('#office .o-sec') || /could not be loaded|outside that range/.test(document.querySelector('#office').textContent)", timeout=15000)
                except Exception: errs.append('timeout')
                if a.chant: pg.wait_for_timeout(800)
                txt = pg.inner_text('#office')
                prob = []
                if 'could not be loaded' in txt: prob.append('not loaded')
                if re.search(r'is missing!|Sancti/|Tempora/|Commune/|\$\w', txt): prob.append('DO ref')
                if re.search(r'beát[ae] N\.|\bN\. (Confess|Mart|Virg)', txt): prob.append('N.')
                ne = pg.evaluate("Array.from(document.querySelectorAll('#office .o-sec')).filter(s=>!s.textContent.trim() && !s.querySelector('svg,.chant')).length")
                if ne: prob.append('%d empty sections' % ne)
                if errs or prob:
                    bad += 1; print('FAIL', size, d, hr, prob, errs[:3])
        print(size, 'done'); ctx.close()
    b.close()
print('failures:', bad)
sys.exit(1 if bad else 0)
