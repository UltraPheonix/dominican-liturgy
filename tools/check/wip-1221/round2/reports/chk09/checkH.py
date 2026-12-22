#!/usr/bin/env python3
"""Test H: the Hour under which a piece is printed (in its feast, Common or Season) must be the Hour in which the site says it.  python3 checkH.py BASE"""
import sys, re, collections, bisect, datetime, pickle, os; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from book import *; from place09 import S, ZN, key, na, pieces; from checkA import feast, commons, TP, ok as okzone; from season09 import info
from checkB import HR
def hours():
    """(v) -> offsets, hour labels, in the same letters as the index of place09"""
    O = {}
    for v, a, b in ((1, 86, 1578), (2, 82, 1368)):
        n0 = 0; off = []; lab = []; hour = None
        for n, L in pages(v, a, b):
            for x in L:
                if x.get('category') in ('Page-header', 'Page-footer', 'Picture'): continue
                raw = re.sub(r'-\n', '', x.get('text') or ''); t = re.sub(r'^[#\s*]+', '', raw); u = na(t).replace('\n', ' ').strip().upper()
                if len(u) < 90 and (na(t).replace('\n', ' ').isupper() or x.get('category') != 'Text'):
                    new = None
                    for rx, h in HR:
                        if re.search(rx, u): new = h; break
                    if re.match(r'(EADEM )?DIE [IVXL]+|COMMUNE|DOMINICA|FERIA|SABBATO', u) and not new: new = 'V1'
                    if new and new != 'O': hour = new
                off.append(n0); lab.append(hour); n0 += len(key(t))
        O[v] = (off, lab)
    return O
HL = hours()
def places(k):
    out = []
    for o in (0, 6, 13):
        w = k[o:o + 24]
        if len(w) < 12: break
        for v, (s, p, n) in S.items():
            i = s.find(w)
            while i >= 0:
                j = bisect.bisect_right(HL[v][0], i) - 1; out.append(((v, n[bisect.bisect_right(p, i) - 1]), HL[v][1][j])); i = s.find(w, i + 1)
        if out: break
    return out
CACHE = {}
FIT = {'Laudes': {'L'}, 'Tertia': {'T', 'L'}, 'Sexta': {'S', 'L'}, 'Nona': {'N', 'L'}, 'Prima': {'P', 'L'}, 'Vespera': {'V1', 'V2'}, 'Matutinum': {'M'}, 'Completorium': {'C'}}
def run(base, a='2026-12-22', b='2027-12-31'):
    L = loader(base); bad = collections.OrderedDict(); n = 0; T0 = {d: L(d)[0] for d in days(a, b)}
    for d in days(a, b):
        t, h = L(d); dd = datetime.date.fromisoformat(d); nx = str(dd + datetime.timedelta(1))
        for H in ('Laudes', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Matutinum'):
            ts = list(t) + (T0.get(nx) or [] if H == 'Vespera' else []); zs, cs = [], []
            for x in ts: z, tt = feast(x); zs += z; cs += commons(tt, TP(dd)) + commons(x)
            rx = info(dd)[0] + ('|' + info(dd + datetime.timedelta(1))[0] if H == 'Vespera' else '')
            first = True
            for place, kind, x in pieces(h.get(H, [])):
                if place or kind not in ('cap', 'hym', 'V', 'ant'): continue
                if kind == 'hym':
                    if not first: continue
                    first = False
                if kind == 'V' and (re.match('Glória P|Et ne nos|Jube|Benedicámus|Dóminus vob|Dómine exáudi|Deus in adj|Dómine lábia|Pretiósa', x) or len(key(x)) < 14): continue
                if kind == 'V' and H == 'Matutinum': continue
                k = key(x)
                if k not in CACHE: CACHE[k] = places(k)
                P = [(p, l) for p, l in CACHE[k] if okzone([p], zs, cs, rx) and not any(z == 'Psalt' for z in ZN.get(p, ()))]
                if not P: continue
                n += 1
                if not any(l in FIT[H] or l is None for p, l in P): bad.setdefault((t[0][:40], d), []).append((H[:4], kind, x[:34], sorted({(p[0], p[1], l) for p, l in P})[:3]))
    return bad, n
if __name__ == '__main__':
    bad, n = run(sys.argv[1]); print('pieces', n, 'under another Hour in the book', sum(map(len, bad.values())))
    c = collections.Counter((y[0], y[1], y[2], str(y[3])) for v in bad.values() for y in v)
    for k, m in c.most_common(int(sys.argv[2]) if len(sys.argv) > 2 else 60): print(m, *k)
