#!/usr/bin/env python3
"""where in the 1909 Breviary does each piece of the site stand?  zones of the book (feast, Common, Season, Psalter), search by letters"""
import re, os, pickle, bisect, sys
from book import *
HERE = os.path.dirname(os.path.abspath(__file__)); PK = '/tmp/chk09/index.pkl'
def build():
    S = {}
    for v, a, b in ((1, 86, 1578), (2, 82, 1368)):
        buf = []; pos = []; n0 = 0
        for n, L in pages(v, a, b):
            pos.append((n0, n))
            for x in L:
                if x.get('category') in ('Page-header', 'Page-footer', 'Picture'): continue
                t = re.sub(r'-\n', '', x.get('text') or ''); t = re.sub(r'^[#\s*]+', '', t)
                k = key(t); buf.append(k); n0 += len(k)
        S[v] = (''.join(buf), [p[0] for p in pos], [p[1] for p in pos])
    pickle.dump(S, open(PK, 'wb')); return S
S = pickle.load(open(PK, 'rb')) if os.path.exists(PK) else build()
CA = {}
def occ(w):
    if w in CA: return CA[w]
    out = set()
    for v, (s, p, n) in S.items():
        i = s.find(w)
        while i >= 0: out.add((v, n[bisect.bisect_right(p, i) - 1])); i = s.find(w, i + 1)
    CA[w] = out; return out
def where(k, L=26):
    """pages on which the piece (letters k) begins; other windows if the first letters are misread"""
    if len(k) < 12: return None
    if len(k) <= L: return occ(k)
    for o in (0, 6, 13, 20, 27, 40, 60, 90):
        if o + L > len(k): break
        r = occ(k[o:o + L])
        if r: return r
    return set()
# ---- zones
def zones():
    Z = {}
    def rng(v, a, b, z):
        for n in range(a, b + 1): Z.setdefault((v, n), set()).add(z)
    for v, a, b in ((1, 771, 1311), (2, 478, 1116), (1, 1563, 1577)):
        H = heads(v, a, b)
        H.sort(key=lambda h: h[1])
        for i, h in enumerate(H):
            e = H[i + 1][1] if i + 1 < len(H) else b
            rng(v, h[1], e, 'F%02d-%02d' % (h[2], h[3]))
    for v, a, b, z in ((1, 997, 998, 'F02-14'), (1, 1025, 1028, 'F02-24'), (1, 1028, 1030, 'F02-25'), (1, 1030, 1032, 'F02-28'), (1, 1169, 1170, 'F04-12'), (1, 1175, 1176, 'F04-16'), (2, 801, 804, 'F08-24'), (2, 804, 806, 'F08-25'),
                       (2, 806, 807, 'F08-26'), (2, 875, 877, 'F09-18'), (2, 973, 977, 'F10-18'), (2, 973, 974, 'F10-17')): rng(v, a, b, z)      # headings the machine text has in another form
    # movable feasts (Festa mobilia, p. xx)
    for v, a, b, z in ((1, 667, 678, 'Olivet'), (1, 678, 692, 'Passio'), (1, 692, 700, 'TrCath'), (1, 700, 711, 'Lancea'), (1, 711, 723, 'Sindon'), (1, 723, 734, 'Vulnera'), (1, 734, 748, 'Sanguis'), (1, 748, 763, 'Compassio'), (1, 763, 770, 'PatrJos'),
                       (2, 449, 456, 'PatrJos'), (2, 457, 470, 'Cor'), (2, 470, 477, 'CorBMV'), (1, 356, 367, 'Inventio'), (1, 666, 667, 'Dedic')): rng(v, a, b, z)
    for v, a, b in ((1, 86, 247), (2, 82, 243)): rng(v, a, b, 'Psalt')
    # Season: from the page headers
    for v, a, b in ((1, 248, 666), (2, 244, 448)):
        last = None
        for n, L in pages(v, a, b):
            h = ' '.join(na(x.get('text') or '').replace('\n', ' ') for x in L if x.get('category') == 'Page-header'); h = re.sub(r'[^A-Za-z ]', '', h); h = re.sub(r'\s+', ' ', h).strip()
            h = h.replace('Ae', 'AE').replace('IX  ', 'IX '); h = re.sub(r'HEBDOM\w*|HEED|HERD|HERDOM\w*|HEEDOM\w*|HEBD', 'HEBD', h); last = h or last
            Z.setdefault((v, n), set()).add('T'); Z[v, n].add('T:' + (last or ''))
    for v, a, b in ((1, 1311, 1558), (2, 1116, 1366)):
        for n, L in pages(v, a, b):
            h = ' '.join(na(x.get('text') or '').replace('\n', ' ') for x in L if x.get('category') == 'Page-header'); h = re.sub(r'\s+', ' ', re.sub(r'[^A-Z ]', '', h.upper())).strip()
            Z.setdefault((v, n), set()).add('C:' + (h or 'x'))
    return Z
ZN = zones()
# ---- the site
FLAG = re.compile(r'^⟦(\w+)⟧')
def clean(l): return re.sub(r'<br>', ' ', re.sub(r'</?[a-z]+>', '', FLAG.sub('', l))).strip()
def pieces(rows):
    """[(place, kind, text)] of an Hour; place = '' for the Office itself, else the heading of the Memoria"""
    out = []; head = ''; mem = ''
    for row in rows:
        ls = [l for l in row.split('\n')]; i = 0; want = None
        for l in ls:
            if not l.strip() or re.match(r'(⟦\w+⟧)?<n>', l): 
                if 'in præparatione' in l: out.append((mem, 'GAP', clean(l)))
                continue
            m = re.match(r'(?:⟦\w+⟧)?<h>(.*?)</h>', l)
            if m:
                head = m.group(1); mem = head if re.match(r'(Ad )?Memori|Et fiat|.*[Mm]emoria', head) else ''; want = None; continue
            t = clean(l)
            m = re.match(r'(?:⟦\w+⟧)?<r>(.*?)</r>\s*(.*)', l)
            if m:
                r, x = m.group(1), clean(m.group(2))
                if r.startswith('Ant'): out.append((mem, 'ant', x))
                elif r == '℟.br.': out.append((mem, 'brev', x))
                elif r == '℣.': out.append((mem, 'V', x)); want = 'R'
                elif r == '℟.':
                    if head.startswith('Respons') and head != 'Responsorium breve': out.append((mem, 'R', x))
                elif r == 'Benedictio.': out.append((mem, 'ben', x))
                continue
            if l.startswith('§'): continue
            if re.match(r'(Glória Patri|Sicut erat|Tu autem|Amen|Orémus|Allelú|Et cum)', t): continue
            if head == 'Capitulum': out.append((mem, 'cap', t))
            elif head == 'Hymnus': out.append((mem, 'hym', t))
            elif head.startswith('Lectio'): out.append((mem, 'lec', t))
            elif head == 'Oratio' or mem: out.append((mem, 'or', t))
    seen = set(); o2 = []
    for p in out:
        if p in seen: continue
        seen.add(p); o2.append(p)
    return o2
