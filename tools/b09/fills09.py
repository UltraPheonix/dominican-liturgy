#!/usr/bin/env python3
"""The hand fills of the finished 1909 days (gapsin09.py, whole pieces read by eye) by FEAST and piece, not by date, so that they follow a feast that moves
and a rebuild finds them again (fix/fills_r2.json):  python3 tools/b09/fills09.py --take LIVE BUILD   the gaps "in præparatione" of BUILD that LIVE has filled,
on the day of the same feast, into the file;   python3 tools/b09/fills09.py --put TREE [FROM TO]   the filed pieces into the gaps of a tree built and finished."""
import glob, hashlib, json, os, re, sys
import acc09
HERE = os.path.dirname(os.path.abspath(__file__)); FILE = os.environ.get('F9_FILLS') or os.path.join(HERE, 'fix', 'fills_r2.json'); GAP = 'præparatione'
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
name = lambda D: re.sub(r'\s*\(translatum\)', '', D['t'][0].split(' ~ ')[0])
def who(D, f, head): return f[-10:-5] if head == 'Martyrologium' else name(D)      # the Martyrology is of the day, whatever the feast
def load(b): return json.load(open(b + '/common.json', encoding='utf-8')), sorted(glob.glob(b + '/20??/*.json'))
def rows(D, C):
    """(hour, piece's heading, its number under that heading, row, Latin, English)"""
    for h, L in D['h'].items():
        head = ''; n = {}
        for r in L:
            la = (D.get('b') or {}).get(r[0]) or C.get(r[0], ''); en = ((D.get('b') or {}).get(r[1]) or C.get(r[1], '')) if len(r) > 1 and r[1] else ''
            m = re.search(r'<h>(.*?)</h>', la.split('\n')[0]); head = m.group(1) if m else head; n[head] = n.get(head, 0) + 1
            yield h, head, n[head], r, la, en
def between(A, i, V):
    """the lines of V that stand where A has its gap i: after the nearest line of words before it, before the nearest one after it"""
    a = next((k for k in range(i - 1, -1, -1) if A[k].strip()), None); b = next((k for k in range(i + 1, len(A)) if A[k].strip()), None)
    if a is not None and GAP in A[a] or b is not None and GAP in A[b]: return None
    lo = -1 if a is None else next((k for k, x in enumerate(V) if x == A[a]), None)
    if lo is None: return None
    hi = len(V) if b is None else next((k for k in range(lo + 1, len(V)) if V[k] == A[b]), None)
    if hi is None: return None
    lo += 1
    while lo < hi and not V[lo].strip(): lo += 1
    while hi > lo and not V[hi - 1].strip(): hi -= 1
    return (lo, hi) if hi > lo else None
def take(live, build):
    Cl, Fl = load(live); Cb, Fb = load(build); IDX = {}; F = json.load(open(FILE, encoding='utf-8')) if os.path.exists(FILE) else {}; n = 0; left = []
    for f in Fl:
        D = json.load(open(f, encoding='utf-8'))
        for h, head, k, r, la, en in rows(D, Cl):
            if GAP not in la: IDX.setdefault((who(D, f, head), h, head, k), (f[-15:-5].replace('/', '-'), la, en))
    for f in Fb:
        D = json.load(open(f, encoding='utf-8'))
        for h, head, k, r, la, en in rows(D, Cb):
            if GAP not in la: continue
            key = '%s|%s|%s|%d' % (who(D, f, head), h, head, k); q = IDX.get((who(D, f, head), h, head, k)); A = la.split('\n')
            if not q: left.append(f[-10:-5] + ' ' + key); continue
            V, E = q[1].split('\n'), q[2].split('\n'); G = [i for i, x in enumerate(A) if GAP in x]; got = {}
            for i in G:
                z = between(A, i, V)
                keep = [k for k in range(*z) if not re.search(r' ⟨\w+⟩</n>$', V[k])] if z else []      # not the lines of bearing (posture.py sets them)
                if keep and not any(GAP in V[k] for k in keep): got[str(G.index(i))] = [[V[k] for k in keep], [E[k] for k in keep] if len(E) == len(V) else None]
            if got: F[key] = {'day': q[0], 'gaps': got}; n += 1
            else: left.append(f[-10:-5] + ' ' + key)
    json.dump(F, open(FILE, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True); print('taken', n, 'filed', len(F), 'left', len(left)); print('\n'.join(left[:80]))
x_new = lambda A, la: '\n'.join(A) != la
def put(tree, a='0', b='9'):
    C, FS = load(tree); F = json.load(open(FILE, encoding='utf-8')); n = 0; R3 = os.path.join(HERE, 'fix', 'fills_r3.json')      # fills_r3.json: the pieces of 22 Dec 2026 (gaps09, read again by revgaps)
    if FILE.endswith('fills_r2.json') and os.path.exists(R3): F.update(json.load(open(R3, encoding='utf-8')))
    for f in FS:
        ds = f[-15:-5].replace('/', '-')
        if not a <= ds <= b: continue
        D = json.load(open(f, encoding='utf-8')); B = D.setdefault('b', {}); ch = False
        for h, head, k, r, la, en in list(rows(D, C)):
            q = F.get('%s|%s|%s|%d' % (who(D, f, head), h, head, k)) if GAP in la else None
            if not q or q.get('only', ds) != ds: continue      # 'only': a text that belongs to the day (Scripture of the feria, homily of the Sunday), not to the feast
            A, E = la.split('\n'), en.split('\n'); same = len(A) == len(E); G = [i for i, x in enumerate(A) if GAP in x]
            for j in reversed(range(len(G))):
                g = q['gaps'].get(str(j))
                if not g: continue
                A[G[j]:G[j] + 1] = [acc09.acc(x) for x in g[0]]
                if same: E[G[j]:G[j] + 1] = g[1] or ['English in preparation'] * len(g[0])
            if q.get('end') and x_new(A, la):      # 'end': the antiphon said again after its canticle
                A += q['end'][0]
                if same: E += q['end'][1]
            x, y = '\n'.join(A), '\n'.join(E) if same else en
            if x == la: continue
            r[:] = [hid(x), hid('en' + y)]; B[r[0]] = x; B[r[1]] = y; n += 1; ch = True
        if ch: json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('fills09: %d pieces' % n)
if __name__ == '__main__': take(*sys.argv[2:4]) if sys.argv[1] == '--take' else put(*sys.argv[2:])
