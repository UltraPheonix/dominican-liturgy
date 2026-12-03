"""Final Mass check over a whole year, in the 1939 or the 1960 calendar (headless Chrome, ONE browser, pages reused).

usage (serve the repo first: cd /home/claude/dominican-liturgy && python3 -m http.server 8765):
  python3 tools/check/year_check.py mass 1939 [START END]   # every day; default 2027-01-01 2027-12-31
  python3 tools/check/year_check.py mass 1960 [START END]
  python3 tools/check/year_check.py book 1939               # one booklet per month (choir/priest/cong in turn)
  python3 tools/check/year_check.py book 1960
  python3 tools/check/year_check.py spot                    # Kyriale "mix parts" spot checks (p. 160*)
Output: tools/check/out/year2027_<cal>.jsonl (one JSON line per day), book2027_<cal>.jsonl, spot2027.json.
  python3 tools/check/year_check.py report                  # = python3 tools/check/year_report.py
Resumable: days already in the .jsonl are skipped. tools/check/year_report.py turns them into a raw findings list
(tools/check/out/year2027_findings.md), from which year2027_report.md was written by hand.

Per day two pages are used, both reused for the whole run: one in the "Sung Mass" form (the chants: every .chant box must
draw, incl. the Ordinary chosen, the oration/reading/Preface tones), one in the "Low Mass" form (all texts: orations, readings, Order of Mass with the last Gospel).
The date is changed through the page's own date field (no reload). PORT env var: default 8765.
"""
import json, os, sys, time, datetime
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'tools', 'check', 'out')
PORT = os.environ.get('PORT', '8765')
BASE = 'http://localhost:%s/' % PORT
CHROME = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None

# --- in-page: what the page computes (state, rank, Kyriale, last Gospel for each form) --------------------------------
COMPUTED = r"""() => {
  const P = window.ProprOP, S = P.state(), d = S.date, k = S.key, out = {key: k || '', iso: d ? P.iso(d) : ''};
  try {
    const r = P.massesOf(d), day = r.day || {}, o = day.office || {}, t = day.temporal || {};
    out.win = r.win || ''; out.lack = r.lack ? (r.lack.key || r.lack.title || '?') : '';
    out.alts = (r.alts || []).map(m => m.key + (m.label ? ' [' + m.label + ']' : ''));
    out.missing = (r.missing || []).map(m => (m.key || '') + ' ' + (m.title || '') + (m.label ? ' [' + m.label + ']' : ''));
    out.office = {key: o.key || '', rank: o.rank || '', kind: o.kind || '', cls: o.cls || '', pv: o.pv || ''};
    out.temporal = {key: t.key || '', kind: t.kind || '', rogation: !!t.rogation};
    out.commems = (day.commems || []).map(c => (c.key || '') + ':' + (c.kind || ''));
  } catch (e) { out.err_masses = String(e); }
  if (!k) return out;
  try {
    const R = P.rubricsOf(k, d);
    out.rub = {gloria: !!R.gloria, credo: !!R.credo, dismiss: R.dismiss || '', requiem: !!R.requiem};
    out.preface = P.prefaceOf(k, d) || ''; out.color = P.massColor(k, d) || '';
    out.isTemporal = !!P.isTemporal(k); out.isMarian = !!P.isMarian(k);
  } catch (e) { out.err_rub = String(e); }
  try {
    out.autoKyriale = P.autoKyriale(k, d); out.paschalKyrie = !!P.paschalKyrie(k, d);
    const oi = P.ordinaryIds(), nm = id => id == null ? null : ((P.D.chants[id] || {}).i || String(id));
    out.ord = {}; for (const p of ['as', 'ky', 'gl', 'cr', 'sa', 'ag', 'it']) if (oi[p] != null) out.ord[p] = nm(oi[p]);
    out.ord.num = oi.num || ''; out.ord.pk = !!oi.pk;
  } catch (e) { out.err_kyr = String(e); }
  try {
    const keep = S.ordo; out.lastGospel = {};
    for (const f of ['low', 'sung', 'conv']) {
      S.ordo = f; const g = P.lastGospelOf39(k, d);
      out.lastGospel[f] = g ? {key: g.key, ref: (g.g || {}).ref || '', r: g.r} : null;
    }
    S.ordo = keep;
  } catch (e) { out.err_lg = String(e); }
  return out;
}"""

# --- in-page: what the page shows -------------------------------------------------------------------------------------
SHOWN = r"""(form) => {
  const T = e => (e ? (e.textContent || '') : '').replace(/\s+/g, ' ').trim();
  const strip = (e, sel) => { if (!e) return ''; const c = e.cloneNode(true); c.querySelectorAll(sel).forEach(x => x.remove()); return T(c); };
  const main = document.querySelector('#mass'), head = document.querySelector('#mhead');
  const out = {title: T(head && head.querySelector('.mass-head h1')) || T(main && main.querySelector('.mass-head h1')),
    title_en: T(head && head.querySelector('.mass-head .en')), rubline: T(head && head.querySelector('.rubric-line')),
    pills: T(document.querySelector('#pills')), dayAlts: T(document.querySelector('#dayAlts')),
    lackCard: !!(main && main.querySelector('.lack-card')), hints: [...(head ? head.querySelectorAll('.o-hint') : [])].map(T),
    empty: [], noEn: [], badText: [], sections: []};
  if (!main) return out;
  const label = s => { const h = s.querySelector('.part-head h2, h3, h2'); return (s.dataset.part || '?') + (s.dataset.k ? '.' + s.dataset.k : '') + ':' + T(h).slice(0, 30); };
  // every section: is anything in it?
  main.querySelectorAll('section').forEach(s => {
    const body = s.cloneNode(true); body.querySelectorAll('.part-head, .print-only, textarea, .tr-src').forEach(x => x.remove());
    const txt = T(body), hasChant = !!s.querySelector('.chant'), lab = label(s);
    out.sections.push(lab + (s.querySelector('.part-head .incipit') ? ' = ' + T(s.querySelector('.part-head .incipit')) : ''));
    if (!txt && !hasChant) out.empty.push(lab + ' (empty section)');
    s.querySelectorAll('.empty, .error').forEach(e => out.empty.push(lab + ': ' + T(e).slice(0, 140)));
    if (/not available yet|not yet typeset|not been transcribed/i.test(txt)) out.empty.push(lab + ': ' + (txt.match(/[^.]*(not available yet|not yet typeset|not been transcribed)[^.]*/i) || [''])[0].slice(0, 160));
    // chants: English under the chant
    if (s.classList.contains('m-pair')) {
      const tr = s.querySelector('.m-tr');
      if (s.querySelector('.c-missing')) out.noEn.push(lab + ': chant English missing (c-missing)');
      else if (tr && !strip(tr, '.tr-src, .r, .c-missing').replace(/[℣℟.\s]|Ant\./g, '')) out.noEn.push(lab + ': chant English empty');
    }
  });
  // Latin / English pairs
  main.querySelectorAll('.r-cols').forEach(rc => {
    const la = rc.querySelector('p.la'), en = rc.querySelector('p.en-text');
    const lt = strip(la, '.o-mark, .r-title'), et = strip(en, '.tr-src, .o-mark, .r-title');
    const s = rc.closest('section'), lab = s ? label(s) : '?';
    if (lt.replace(/[℣℟.\s]|Amen/g, '').length > 3 && !et) out.noEn.push(lab + ': no English for "' + lt.slice(0, 60) + '"');
    if (rc.closest('.reading') && lt.length > 150 && et.length < lt.length * 0.3) out.noEn.push(lab + ': English much shorter (' + et.length + ' vs ' + lt.length + ')');
    if (rc.closest('.reading') && et.length > 150 && lt.length < et.length * 0.3 && !rc.closest('.pf-sung')) out.noEn.push(lab + ': Latin much shorter (' + lt.length + ' vs ' + et.length + ')');
  });
  // conclusions: doubled, stray, bad pointing
  const LA = [...main.querySelectorAll('p.la, .said p, .r-cols p.la')], EN = [...main.querySelectorAll('p.en-text, .m-tr')];
  const seen = new Set();
  LA.forEach(p => {
    if (seen.has(p)) return; seen.add(p);
    const t = strip(p, '.o-mark'), s = p.closest('section'), lab = s ? label(s) : '?';
    const nPer = (t.match(/\bPer (?:eú[mn]dem |eúndem )?(?:Dóminum|Christum)\b/g) || []).length;
    const nQui = (t.match(/\b[Qq]ui (?:tecum|vivis|vivit)\b/g) || []).length;
    const nOmn = (t.match(/per ómnia sǽcula/gi) || []).length;
    if (nPer > 1 || nOmn > 1 || (nQui > 1 && !/Qui tecum vivit et regnat.*Qui vivis/.test(t) && nQui > nPer + 1))
      out.badText.push(lab + ': doubled conclusion? "…' + t.slice(-170) + '"');
    if (/:\s*,|,\s*:|;\s*,|,\s*;|:\s*:|,\s*,/.test(t)) out.badText.push(lab + ': stray punctuation "…' + (t.match(/.{0,40}(?::\s*,|,\s*:|;\s*,|,\s*;|:\s*:|,\s*,).{0,20}/) || [t.slice(-60)])[0] + '"');
    if (/\bN\.\.\.|\bN\. ?N\.(?! et)|\(N\)/.test(t) && !/Canon|Pater|Ordo/i.test(lab)) out.badText.push(lab + ': name placeholder "…' + (t.match(/.{0,50}(N\.\.\.|N\. ?N\.|\(N\)).{0,20}/) || [''])[0] + '"');
    if (/\bPer (?:Dóminum|eú[mn]dem)(?: nostrum)?\.?\s*$/.test(t)) out.badText.push(lab + ': unexpanded conclusion "…' + t.slice(-80) + '"');
  });
  EN.forEach(p => {
    const t = strip(p, '.tr-src'), s = p.closest('section'), lab = s ? label(s) : '?';
    if (/\bPer Dóminum|\bPer eú[mn]dem|Deus:,/.test(t)) out.badText.push(lab + ': Latin conclusion in the English "…' + (t.match(/.{0,50}(Per Dóminum|Per eú[mn]dem|Deus:,).{0,20}/) || [''])[0] + '"');
    const nT = (t.match(/\bThrough (?:our Lord|the same (?:Lord|Jesus|Christ)|Jesus Christ|Christ our Lord)\b/gi) || []).length, nW = (t.match(/\b(?:who|Who) (?:liveth|livest|lives|live) and reign/g) || []).length;
    if ((nT > 1 || nW > 1) && !/^ordo/.test(lab)) out.badText.push(lab + ': doubled English conclusion? "…' + t.slice(-150) + '"');
  });
  // the end of Mass: what the last Gospel line says
  const fin = [...main.querySelectorAll('section')].filter(s => /Finis Miss/.test(T(s.querySelector('.part-head h2'))))[0];
  if (fin) {
    const lines = [...fin.querySelectorAll('.o-rub, p.la, .reading h3, .ref')].map(T).filter(x => /Evang|In princípio|\d+:/.test(x));
    out.lastGospelShown = lines.slice(0, 6).map(x => x.slice(0, 200));
  }
  // readings and orations present
  out.readings = [...main.querySelectorAll('section.reading')].map(s => T(s.querySelector('.ref')));
  out.orations = [...main.querySelectorAll('section.oratio')].map(s => s.dataset.k || '?');
  return out;
}"""

CHANTS = r"""() => { const cs = [...document.querySelectorAll('#mass .chant')];
  return {n: cs.length, empty: cs.filter(c => !c.querySelector('svg') && !c.querySelector('.error, .empty') && c.offsetParent !== null).length}; }"""
CHANT_EMPTY = r"""() => [...document.querySelectorAll('#mass .chant')].filter(c => !c.querySelector('svg') && !c.querySelector('.error, .empty') && c.offsetParent !== null).map(c => { const s = c.closest('section'); return (s ? (s.dataset.part || '?') + ':' + ((s.querySelector('.part-head .incipit, .part-head h2, h3') || {}).textContent || '').trim().slice(0, 40) : '?'); })"""
SCROLL_EMPTY = r"""async () => { const cs = [...document.querySelectorAll('#mass .chant')].filter(c => !c.querySelector('svg') && !c.querySelector('.error, .empty') && c.offsetParent !== null);
  for (const c of cs) { c.scrollIntoView({block: 'center'}); await new Promise(r => setTimeout(r, 250)); } window.scrollTo(0, 0); return cs.length; }"""


def setup_page(ctx, form, cal, d0, errs):
    pg = ctx.new_page()
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console.' + m.type + ': ' + m.text[:300]) if m.type == 'error' else None)
    pg.on('response', lambda r: errs.append('http %d: %s' % (r.status, r.url.replace(BASE, ''))) if r.status >= 400 else None)
    pg.goto(BASE + 'index.html#Adv1&d=%s&cal=%s%s' % (d0, cal, '&ordo=' + form if form else ''), wait_until='load', timeout=120000)
    pg.wait_for_function("() => window.ProprOP && ProprOP.state().key", timeout=60000)
    pg.wait_for_timeout(1500)
    return pg


def goto_date(pg, iso):
    pg.evaluate("(v) => { const i = document.querySelector('#date'); i.value = v; i.dispatchEvent(new Event('change')); }", iso)
    pg.wait_for_function("(v) => { const S = ProprOP.state(); return S.date && ProprOP.iso(S.date) === v && (document.querySelector('#mhead h1') || document.querySelector('#mass .lack-card') || document.querySelector('#mass h1')); }", arg=iso, timeout=60000)
    pg.wait_for_timeout(400)


def wait_chants(pg, limit=40):
    t0 = time.time(); last = None; stable = 0
    while time.time() - t0 < limit:
        c = pg.evaluate(CHANTS)
        if c['empty'] == 0: return c, []
        if c == last: stable += 1
        else: stable = 0
        last = c
        if stable >= 10: break
        pg.wait_for_timeout(400)
    pg.evaluate(SCROLL_EMPTY); pg.wait_for_timeout(2000)
    return pg.evaluate(CHANTS), pg.evaluate(CHANT_EMPTY)


def run_mass(cal, a, b):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, 'year2027_%s.jsonl' % cal)
    done = set()
    if os.path.exists(path):
        for l in open(path):
            try: done.add(json.loads(l)['date'])
            except Exception: pass
    d = a
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox']) if CHROME else p.chromium.launch()
        ctx = br.new_context(service_workers='block', viewport={'width': 1000, 'height': 1200})
        e_low, e_pro = [], []
        low = setup_page(ctx, 'low', cal, a.isoformat(), e_low)
        pro = setup_page(ctx, 'sung', cal, a.isoformat(), e_pro)
        n = 0
        while d <= b:
            iso = d.isoformat()
            if iso in done: d += datetime.timedelta(days=1); continue
            t0 = time.time(); rec = {'date': iso, 'cal': cal}
            del e_low[:]; del e_pro[:]
            try:
                goto_date(low, iso)
                rec['computed'] = low.evaluate(COMPUTED)
                rec['low'] = low.evaluate(SHOWN, 'low')
                rec['errors_low'] = list(e_low)
                goto_date(pro, iso)
                c, empties = wait_chants(pro)
                rec['pro'] = pro.evaluate(SHOWN, '')
                rec['pro']['chants'] = c; rec['pro']['chant_empty'] = empties
                rec['errors_pro'] = list(e_pro)
            except Exception as ex:
                rec['fatal'] = str(ex)[:400]
                rec['errors_low'] = list(e_low); rec['errors_pro'] = list(e_pro)
                # start the pages again after a failure
                try: low.close(); pro.close()
                except Exception: pass
                e_low, e_pro = [], []
                low = setup_page(ctx, 'low', cal, iso, e_low); pro = setup_page(ctx, 'sung', cal, iso, e_pro)
            rec['secs'] = round(time.time() - t0, 1)
            with open(path, 'a') as f: f.write(json.dumps(rec, ensure_ascii=False) + '\n')
            sys.stderr.write('%s %s %s %.1fs\n' % (cal, iso, (rec.get('computed') or {}).get('key', '?'), rec['secs']))
            n += 1
            # a fresh pair of pages now and then keeps memory down on a 2-CPU machine
            if n % 60 == 0:
                low.close(); pro.close(); e_low, e_pro = [], []
                low = setup_page(ctx, 'low', cal, iso, e_low); pro = setup_page(ctx, 'sung', cal, iso, e_pro)
            d += datetime.timedelta(days=1)
        br.close()


BOOK = r"""() => { const T = e => (e ? (e.textContent || '') : '').replace(/\s+/g, ' ').trim();
  const book = document.querySelector('#book') || document.body, chants = [...book.querySelectorAll('.b-chant, .chant')];
  const txt = [...book.querySelectorAll('.b-head, p, .b-text, .b-col > div:not(.b-chant)')].map(T).join(' ');
  const pages = [...book.querySelectorAll('.b-page')];
  return {ready: document.body.classList.contains('b-ready'), status: T(document.querySelector('#bStatus')), title: document.title,
    pages: pages.length, emptyPages: pages.filter(p => !p.classList.contains('cover') && !T(p.querySelector('.b-col')) && !p.querySelector('.b-col svg')).length,
    chants: chants.length, chantsEmpty: chants.filter(c => !c.querySelector('svg')).map(c => { let h = c; while (h && !(h.classList && h.classList.contains('b-head'))) h = h.previousElementSibling; return T(h).slice(0, 50); }).slice(0, 10),
    errors: [...book.querySelectorAll('.error, .empty')].map(T).slice(0, 5),
    bad: (txt.match(/[^.]{0,60}(not available yet|not yet typeset|could not be drawn|\bundefined\b|\bNaN\b|\[object)[^.]{0,40}/g) || []).slice(0, 8),
    heads: [...book.querySelectorAll('.b-head, h1, h2')].map(T).filter(Boolean).slice(0, 80), len: txt.length}; }"""


def run_book(cal):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, 'book2027_%s.jsonl' % cal)
    done = set()
    if os.path.exists(path):
        for l in open(path):
            try: done.add(json.loads(l)['date'])
            except Exception: pass
    kinds = ['choir', 'priest', 'cong']
    days = []
    # one day per month: the first Sunday (choir booklets are for sung Masses), the kind rotating month by month
    for m in range(1, 13):
        d = datetime.date(2027, m, 1)
        while d.weekday() != 6: d += datetime.timedelta(days=1)
        days.append((d, kinds[(m - 1) % 3]))
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox']) if CHROME else p.chromium.launch()
        ctx = br.new_context(service_workers='block', viewport={'width': 1000, 'height': 1200})
        # the Mass key of each day, from the Mass page
        errs = []; mp = setup_page(ctx, '', cal, '2027-01-01', errs)
        pg = ctx.new_page(); be = []
        pg.on('pageerror', lambda e: be.append('pageerror: ' + str(e)[:300]))
        pg.on('console', lambda m: be.append('console.' + m.type + ': ' + m.text[:300]) if m.type == 'error' else None)
        pg.on('response', lambda r: be.append('http %d: %s' % (r.status, r.url.replace(BASE, ''))) if r.status >= 400 else None)
        for d, kind in days:
            iso = d.isoformat()
            if iso in done: continue
            goto_date(mp, iso); key = mp.evaluate("ProprOP.state().key") or 'day'
            del be[:]; t0 = time.time()
            url = BASE + 'booklet.html?b=%s#%s&d=%s&ordo=sung&cal=%s' % (kind, key, iso, cal)
            rec = {'date': iso, 'cal': cal, 'kind': kind, 'key': key, 'url': url.replace(BASE, '')}
            try:
                pg.goto(url, wait_until='load', timeout=120000)
                # paged.js lays the booklet out after the chants are drawn: wait until the page count stops changing
                # the booklet sets body.b-ready when every page is laid out
                try: pg.wait_for_function("() => document.body.classList.contains('b-ready')", timeout=180000)
                except Exception: pass
                pg.wait_for_timeout(1500)
                rec.update(pg.evaluate(BOOK))
            except Exception as ex:
                rec['fatal'] = str(ex)[:300]
            rec['errors'] = list(be); rec['secs'] = round(time.time() - t0, 1)
            with open(path, 'a') as f: f.write(json.dumps(rec, ensure_ascii=False) + '\n')
            sys.stderr.write('book %s %s %s %s pages=%s ready=%s %.0fs\n' % (cal, iso, kind, key, rec.get('pages'), rec.get('ready'), rec['secs']))
        br.close()


def run_spot():
    """p. 160*: Options may mix the Ordinary's parts freely, except on ferias (Joseph, 2 Dec. 2026, night)."""
    cases = [('1939', '2027-01-18', 'feria per annum'), ('1939', '2027-02-02', 'Purification'), ('1939', '2027-03-10', 'Lent feria'),
             ('1939', '2027-05-04', 'Paschal feast'), ('1939', '2027-08-04', 'St Dominic'), ('1960', '2027-01-18', 'feria'),
             ('1960', '2027-02-02', 'Purification'), ('1960', '2027-08-04', 'feast'), ('1960', '2027-07-06', 'IV class feria')]
    res = []
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=CHROME, args=['--no-sandbox']) if CHROME else p.chromium.launch()
        ctx = br.new_context(service_workers='block', viewport={'width': 1000, 'height': 1200})
        errs = []; mp = setup_page(ctx, '', '1939', '2027-01-01', errs)
        for cal, iso, what in cases:
            mp.goto(BASE + 'index.html?x=%s%s#Adv1&d=%s&cal=%s' % (cal, iso, iso, cal), wait_until='load')
            mp.wait_for_function("() => window.ProprOP && ProprOP.state().key", timeout=60000); mp.wait_for_timeout(800)
            goto_date(mp, iso); key = mp.evaluate("ProprOP.state().key")
            base = mp.evaluate(COMPUTED)
            mp.goto(BASE + 'index.html?y=%s%s#%s&d=%s&cal=%s&kyp=ky.XIII,sa.IX' % (cal, iso, key, iso, cal), wait_until='load')
            mp.wait_for_function("() => window.ProprOP && ProprOP.state().key", timeout=60000); mp.wait_for_timeout(1500)
            mix = mp.evaluate(COMPUTED)
            res.append({'cal': cal, 'date': iso, 'what': what, 'key': key, 'num': base.get('ord', {}).get('num'), 'before': base.get('ord'), 'kyp=ky.XIII,sa.IX': mix.get('ord'), 'errors': list(errs)})
            del errs[:]
        br.close()
    os.makedirs(OUT, exist_ok=True)
    json.dump(res, open(os.path.join(OUT, 'spot2027.json'), 'w'), ensure_ascii=False, indent=1)
    for r in res: print(json.dumps(r, ensure_ascii=False))


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'mass':
        cal = sys.argv[2]
        a = datetime.date.fromisoformat(sys.argv[3]) if len(sys.argv) > 3 else datetime.date(2027, 1, 1)
        b = datetime.date.fromisoformat(sys.argv[4]) if len(sys.argv) > 4 else datetime.date(2027, 12, 31)
        run_mass(cal, a, b)
    elif cmd == 'book': run_book(sys.argv[2])
    elif cmd == 'spot': run_spot()
    elif cmd == 'report':
        import year_report; year_report.main()
