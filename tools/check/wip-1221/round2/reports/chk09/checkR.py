#!/usr/bin/env python3
"""Test R: the number printed before each responsory of Matins (R. j. ... R. ix.) must be the number it has on the site, in the same place of the book.  python3 checkR.py BASE"""
import sys, re, collections; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from book import *; from place09 import key, ZN, na; from checkA import feast, commons, TP; from checkO import seq; from season09 import info
import datetime
PR = collections.defaultdict(set)       # first letters -> {(number, v, page)}
for v, a, b in ((1, 248, 1578), (2, 244, 1368)):
    for n, L in pages(v, a, b):
        for x in L:
            raw = re.sub(r'-\n', '', x.get('text') or '').replace('\n', ' ')
            for m in re.finditer(r'(?:^|[ .])R[v]?\. ([ivxj]{1,4})\. ([^—]{12,90})', raw): PR[key(m.group(2))[:16]].add((rom(m.group(1)), v, n)); PR[key(m.group(2))[6:22]].add((rom(m.group(1)), v, n))
def run(base, a='2026-12-22', b='2027-12-31'):
    L = loader(base); bad = collections.OrderedDict(); ok = 0; unk = 0
    for d in days(a, b):
        t, h = L(d); dd = datetime.date.fromisoformat(d); q = [(s, x) for s, x in seq(h['Matutinum']) if s[0] == 'R']; nine = len(q) >= 8
        zs, cs = [], []
        for x in t: z, tt = feast(x); zs += z; cs += commons(tt, TP(dd)) + commons(x)
        rx = info(dd)[0]
        for s, x in q:
            k = key(x); P = PR.get(k[:16], set()) | PR.get(k[6:22], set())
            if not P: unk += 1; continue
            A = {(r, v, n) for r, v, n in P if any(z in zs or z.startswith('C:') and any(c in z for c in cs) or z.startswith('T:') and re.search(rx, z[2:]) for z in ZN.get((v, n), ()))} or P
            r = rom(s[1:])
            if nine and r not in {p[0] for p in A}: bad.setdefault((t[0][:42], d), []).append((s, x[:30], sorted(A)[:4]))
            elif not nine and len(q) == 3 and not any((p[0] - 1) % 3 == r - 1 for p in A): bad.setdefault((t[0][:42], d), []).append((s, x[:30], sorted(A)[:4]))
            else: ok += 1
    return bad, ok, unk
if __name__ == '__main__':
    bad, ok, unk = run(sys.argv[1]); print('ok', ok, 'no number found in the book', unk, 'wrong number', sum(map(len, bad.values())))
    for k, v in bad.items(): print(*k, len(v), v[:5])
