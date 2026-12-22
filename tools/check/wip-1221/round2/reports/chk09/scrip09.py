#!/usr/bin/env python3
"""The Scripture of the day at Matins, from the book: (week, feria) -> first words of the three lessons and page.  Rubr. gen. § IV, § VII, § X n. 5-6.
   python3 scrip09.py 2027-06-01 2027-12-31     prints the table;    --check BASE  compares the first Nocturn of the site"""
import sys, re, collections, datetime; sys.path.insert(0, '/tmp/chk09')
from book import *; from place09 import key; from season09 import info, sunday, month_sunday, R; from cal09 import easter, sun_on_or_after
from checkT import wd
D = datetime.date; T = datetime.timedelta
def table():
    """{(kind, n, weekday): [(text, v, page)]}"""
    O = collections.defaultdict(list); MN = {'AUGUSTI': 8, 'SEPTEMB': 9, 'OCTOBRI': 10, 'NOVEMBR': 11}
    for v, a, b in ((1, 248, 285), (1, 375, 440), (1, 594, 619), (2, 284, 408)):
        k = None; w = 0; on = False; noc = 0; ph = None
        for n, L in pages(v, a, b):
            for x in L:
                c = x.get('category'); raw = re.sub(r'-\n', '', x.get('text') or '').replace('\n', ' '); u = re.sub(r'^[#\s*]+', '', na(raw)).strip().upper().replace('J', 'I')
                if c in ('Page-footer', 'Picture', 'Caption'): continue
                u2 = re.sub(r'[^A-Z ]', ' ', u); u2 = re.sub(r'\s+', ' ', u2).strip()
                if len(u) < 110 and (raw.upper() == raw or c != 'Text' or c == 'Page-header'):
                    m = re.search(r'(DOM(?:INICA)?)\.? (?:VEL )?([IVX]+) (?:VEL [IVX]+ )?(ADVENTUS|POST OCT\w* (?:EPI|PAS|TRI)\w*|AUGUSTI|SEPTEMB\w*|OCTOBRIS|NOVEMBRIS)', u2)
                    if not m: m = re.search(r'(HEBD\w*) ([IVX]+) (ADVENTUS)', u2)
                    nk = None
                    if m:
                        t = m.group(3); n1 = R.index(m.group(2)) if m.group(2) in R else None
                        nk = ('adv', n1) if t == 'ADVENTUS' else ('epi', n1) if 'EPI' in t else ('pas', n1) if 'PAS' in t else ('tri', n1) if 'TRI' in t else (MN[t[:7]], n1)
                        if v == 2 and nk[0] == 'tri' and n1 and n1 > 9: nk = None
                    elif re.search(r'SEPTUAGESIM', u2): nk = ('sep', 1)
                    elif re.search(r'SEXAGESIM', u2): nk = ('sep', 2)
                    elif re.search(r'QUINQUAGESIM', u2): nk = ('sep', 3)
                    elif re.search(r'IN ALBIS|DOM IN OCT PASCHA', u2): nk = ('pas', 0)
                    if c == 'Page-header':
                        if k is None and nk: k = nk
                        if nk: ph = nk
                        continue
                    if nk and nk != k and re.search(r'DOMINICA|DOM\b', u2) and 'HEBD' not in u2: k = nk; w = 0; noc = 1
                    q = wd(u2)
                    if q == 1 and ph and ph[0] == k[0] and ph[1] and k[1] and ph[1] == k[1] + 1: k = ph
                    if q: w = q; noc = 1
                    if re.search(r'IN (II|SECUNDO) NOCT|IN (III|TERTIO) NOCT', u2): noc = 2
                    if re.search(r'IN (I|PRIMO) NOCT', u2): noc = 1
                    if re.search(r'LAUDES|VESPERAS|PRIMAM|NOCTURN', u2) and not re.search(r'IN I NOCT', u2) : on = False
                    if re.search(r'LECTIO', u2): on = True
                    continue
                if c == 'Page-header' or not k or noc != 1: continue
                if re.match(r'\W*LECTIO [IVX]+', u) and len(u) < 60: on = True; continue
                if on and re.match(r'[A-ZÆŒ]{2,}', raw.strip()) and len(raw) > 60: O[k[0], k[1], w].append((raw.strip()[:70], v, n)); on = False
    return O
def when(d):
    """the week whose Scripture is read"""
    y = d.year; E = easter(y); W = lambda n: E + T(n); su = sunday(d); w = (d - su).days; a1 = sun_on_or_after(D(y, 11, 27))
    if d >= a1: return ('adv', (su - a1).days // 7 + 1, w)
    ep = sun_on_or_after(D(y, 1, 14))
    if D(y, 1, 14) <= d < W(-63): return ('epi', max(1, (su - ep).days // 7 + 1), w)
    if W(-63) <= d < W(-46): return ('sep', (su - W(-63)).days // 7 + 1, w)
    if W(7) <= d < W(39): return ('pas', (su - W(7)).days // 7, w)
    if d < W(69): return None
    m, k = month_sunday(su)
    if m >= 8 and su >= D(y, 7, 28): return (m, k, w)
    return ('tri', (su - W(70)).days // 7 + 1 if su >= W(70) else 0, w)
if __name__ == '__main__':
    O = table()
    if '--check' in sys.argv:
        from load import loader, days
        L = loader(sys.argv[sys.argv.index('--check') + 1]); inv = {}
        for k, v in O.items():
            for i, (t, vv, n) in enumerate(v[:3]): inv[key(t)[2:24]] = (k, i, n)
        from collections import Counter
        C = Counter()
        for d in days('2026-12-22', '2027-12-31'):
            t, h = L(d); e = when(D.fromisoformat(d)); les = []
            for p in h['Matutinum']:
                m = re.match(r'<h>Lectio (\w+)', p)
                if m:
                    ls = [re.sub(r'<[^>]*>', '', l) for l in p.split('\n')[1:] if l.strip() and not re.match(r'(⟦\w+⟧)?<', l)]
                    les.append((m.group(1), key(''.join(ls))[:4000]))
            if not les or e is None: continue
            got = [inv.get(x[2:24]) for s, x in les[:3]]
            exp = [key(x[0])[2:24] for x in O.get(e, [])[:3]]
            if got[0] is None and exp:
                C['not of the Season'] += 1; continue
            if got[0]:
                if got[0][0] == e: C['right week and day'] += 1
                else: C['OTHER DAY'] += 1; print(d, t[0][:44], 'read:', got[0], 'due:', e)
        print(C)
    else:
        a, b = [D.fromisoformat(x) for x in sys.argv[1:3]] if len(sys.argv) > 2 else (D(2027, 1, 14), D(2027, 12, 31)); print(len(O), 'days in the table; not 3 lessons:', [(k, len(v)) for k, v in O.items() if len(v) != 3][:40])
        d = a
        while d <= b:
            e = when(d); v = O.get(e, []) if e else []; print(d, d.strftime('%a'), e, ' | '.join('%s @%d' % (x[0][:22], x[2]) for x in v[:3])); d += T(1)
