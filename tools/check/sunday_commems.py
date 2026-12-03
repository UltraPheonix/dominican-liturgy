"""The commemorations (key, rank, kind, pv) of every Sunday of 2027 in both calendars, as the page computes them
(ProprOP.massesOf(d).day.commems), for year_report.py's Kyriale rule on Sundays (M39 Kyriale II: "Dominicis, in quibus
Memoria Totius Duplicis vel Octavae solemnis et supra facta fuerit"). Run under the lock:
  flock /tmp/browser.lock python3 tools/check/sunday_commems.py  -> tools/check/out/sunday_commems2027.json
(Mass helper C, 3 Dec 2026)"""
import json, os, datetime
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = 'http://localhost:%s/' % os.environ.get('PORT', '8765')
out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for cal in ('1939', '1960'):
        ctx = b.new_context(); ctx.add_init_script("try { localStorage.setItem('calendar', '%s') } catch (e) {}" % cal)
        pg = ctx.new_page(); pg.goto(BASE + 'index.html'); pg.wait_for_function('() => !!(window.ProprOP && window.ProprOP.massesOf)', timeout=30000); pg.wait_for_timeout(1500)
        out[cal] = pg.evaluate("""() => { const r = {}; for (let d = new Date(2027, 0, 3); d.getFullYear() === 2027; d.setDate(d.getDate() + 7)) {
            const day = (ProprOP.massesOf(new Date(d)).day || {}); r[ProprOP.iso(new Date(d))] = (day.commems || []).map(c => ({key: c.key || '', rank: c.rank || '', kind: c.kind || '', pv: c.pv || 0})); } return r; }""")
        ctx.close()
    b.close()
json.dump(out, open(os.path.join(ROOT, 'tools/check/out/sunday_commems2027.json'), 'w'), indent=0)
print({k: len(v) for k, v in out.items()})
