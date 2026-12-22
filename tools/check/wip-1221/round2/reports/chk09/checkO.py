#!/usr/bin/env python3
"""Test O: the pieces of Matins taken from one place of the book (feast, Common, Season) must follow each other as they are printed there; none twice, none skipped in the middle of a nine-lesson Office.  python3 checkO.py BASE"""
import sys, re, collections, bisect; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from place09 import S, ZN, key, pieces, na
def occp(w):
    out = []
    for v, (s, p, n) in S.items():
        i = s.find(w)
        while i >= 0: out.append((v, i, n[bisect.bisect_right(p, i) - 1])); i = s.find(w, i + 1)
    return out
C = {}
def pos(k):
    if k not in C:
        r = []
        for o in (0, 6, 13, 20):
            if len(k) >= o + 14: 
                r = occp(k[o:o + 24])
                if r: break
        C[k] = r
    return C[k]
def zoneof(v, pg):
    z = [x for x in ZN.get((v, pg), ()) if x != 'T'];
    return z
def seq(rows):
    """Matins: [(slot, text)] slots I1..I3 antiphons, VI versicle, R1..R9"""
    out = []; noc = 0; ai = 0
    for p in rows:
        m = re.search(r'<h>In (I+) Nocturno</h>', p)
        if m: noc = len(m.group(1)); ai = 0
        if re.search(r'<h>In unico', p): noc = 1; ai = 0
        m2 = re.search(r'<h>Responsorium (\w+)</h>', p); lec = '<h>Lectio' in p
        if m2:
            q = re.search(r'<r>℟\.</r>\s*(.*)', p)
            if q: out.append(('R' + m2.group(1), q.group(1)))
            continue
        if lec or not noc: continue
        for l in p.split('\n'):
            m = re.match(r'(?:⟦\w+⟧)?<r>Ant\.</r>\s*(.*)', l)
            if m and (not out or key(out[-1][1]) != key(m.group(1))): ai += 1; out.append(('A%d.%d' % (noc, ai), m.group(1)))
            m = re.match(r'(?:⟦\w+⟧)?<r>℣\.</r>\s*(.*)', l)
            if m and 'Et ne nos' not in l and 'Glória Patri' not in l and 'Jube' not in l: out.append(('V%d' % noc, m.group(1)))
    return out
def run(base, a='2026-12-22', b='2027-12-31'):
    L = loader(base); res = []; n = 0
    for d in days(a, b):
        t, h = L(d); q = seq(h['Matutinum'])
        cand = [pos(key(x)) for s, x in q]
        # greedy: runs in one zone
        Z = collections.Counter(z + '|%d' % v for c in cand for v, i, pg in c for z in set(zoneof(v, pg)))
        seen = {}
        for s, x in q:
            k = key(x)[:40]
            if k in seen and s[0] == seen[k][0] and s[0] in 'AR': res.append((d, t[0][:40], 'TWICE', s, seen[k], x[:50]))
            seen.setdefault(k, s)
        for z, c in Z.most_common(3):
            zn, v = z.rsplit('|', 1); v = int(v); last = None
            pp = []
            for (s, x), cd in zip(q, cand):
                w = [i for vv, i, pg in cd if vv == v and zn in zoneof(vv, pg)]
                if w: pp.append((s, x, w))
            if len(pp) < 5: continue
            n += len(pp); cur = -1
            for s, x, w in pp:
                nx = [i for i in w if i > cur]
                if nx: cur = min(nx)
                else: res.append((d, t[0][:40], 'ORDER', s, zn[:34] + ' v%d' % v, x[:50])); 
            break
    return res, n
if __name__ == '__main__':
    res, n = run(sys.argv[1]); print('pieces placed', n, 'faults', len(res)); g = collections.OrderedDict()
    for r in res: g.setdefault(r[1] + ' ' + r[0][2:], []).append(r[2:])
    for k, v in g.items(): print(k, len(v), v[:3])
