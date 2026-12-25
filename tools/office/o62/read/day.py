"""day.py: the book cut by days. sections(volume, range) -> [(name of the day, first page, pieces)];
python3 day.py VOLUME RANGE            names and pages of the sections
python3 day.py VOLUME RANGE NAME DATE  what the book prints for that day and the Office of the date has not"""
import sys, re, os, json, pickle, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book, rd
from rd import fold, i62
W = re.compile(r"[^\W\d_]+"); nf = lambda w: re.sub('[^a-z]', '', fold(i62(w))); ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')); B = ROOT + '/data/office1962'
CL = lambda t: re.sub(r'«([^~»]*)~[^»]*»', r'\1', t)
def pieces(v, rng):
    f = '/tmp/w62/pc_%s_%s.pkl' % (v, rng)
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    P = []
    for p, s in book.rng(rng):   # page after page, so that every piece knows its page; a piece that runs on is joined
        g = '/tmp/w62/hf_%s_%03d_%d.pkl' % (v, p, s)
        if os.path.exists(g): T = pickle.load(open(g, 'rb'))
        else: T = book.half(v, p, s); pickle.dump(T, open(g, 'wb'))
        if T:
            qa, qb = T[0].get('A') or [], T[0].get('B') or []
            for t in T: t['A'], t['B'] = qa, qb
        if T: T[0]['page'] = '%s_%03d_%d' % (v[0], p, s); P.append(T)
    A = []
    for T in P:
        if A and re.search(r'[-­¬=~]$', A[-1].get('post') or '') and T[0]['w'][:1].islower():
            z, y = A[-1], T[0]; w, ok = book.vote([z['w'] + y['w'], None, None], None, None); z['v'], z['ok'], z['raw'], z['p'] = w, ok, z['w'] + y['w'], y.get('p', ''); pg = y.get('page'); T = T[1:]
            if T: T[0]['page'] = pg
        elif A: T[0]['nl'] = T[0].get('nl')
        A += T
    out = book.pieces(A, True); pickle.dump(out, open(f, 'wb')); return out
def sections(v, rng):
    S = []; cur = ['?', None, []]
    for k, n, t, pg, tk in pieces(v, rng):
        if k == 'day': S.append(cur); cur = [CL(n), pg, []]; continue
        cur[1] = cur[1] or pg; cur[2].append((k, n, t, pg, tk))
    S.append(cur); return [s for s in S if s[2]]
def office(d):
    C = json.load(open(B + '/common.json')); D = json.load(open('%s/%s/%s.json' % (B, d[:4], d[5:]))); PS = {}; return {h: [nf(w) for w in W.findall(re.sub('<[^>]*>', ' ', '\n'.join(D['b'].get(r[0]) or C.get(r[0]) or '' for r in R)))] for h, R in D['h'].items()}, D['t'][0]
def has(ws, O):
    """how much of the piece stands, in its order, in the Office"""
    G = [nf(w) for w in ws]; G = [g for g in G if g]; best = 0
    if not G: return 1
    IX = {}
    for i, w in enumerate(O): IX.setdefault(w, []).append(i)
    import collections
    c = collections.Counter()
    for k, g in enumerate(G):
        X = IX.get(g, ())
        if len(X) < 60:
            for i in X: c[(i - k) // 6] += 1
    for q, _ in c.most_common(4):
        a = max(0, q * 6 - 8); seg = O[a:a + int(len(G) * 1.15) + 24]; m = sum(b.size for b in difflib.SequenceMatcher(None, seg, G, autojunk=False).get_matching_blocks()); best = max(best, m / len(G))
    return best
def lacks(P, d, lim=.86):
    O, t = office(d); A = [w for h in O.values() for w in h + ['|'] * 3]; out = []
    for k, n, tx, pg, tk in P:
        if k in ('rub', 'hora', 'noct', 'psi', 'ps', 'title'): out.append((k, n, tx, pg, 1)); continue
        c = CL(tx); x = re.split(r' – | ℣\. | ℟\. ', c) if k in ('resp',) else [c]; ws = W.findall(re.sub(' – .*', '', c) if k == 'resp' else c)
        if len(ws) < 3: continue
        q = has(ws, A)
        if q < lim: out.append((k, n, tx, pg, q))
    return out
if __name__ == '__main__':
    S = sections(sys.argv[1], sys.argv[2])
    if len(sys.argv) < 4:
        for n, pg, P in S: print(pg, n, len(P), ' '.join(k for k, *_ in P)[:120])
    else:
        for n, pg, P in S:
            if fold(sys.argv[3]) not in fold(n): continue
            print('##', n, pg)
            for k, a, t, g, q in lacks(P, sys.argv[4]): print('   @%s %s | %s' % (k, a, CL(t)[:600]) + ('' if q == 1 else '   [%.2f %s]' % (q, g)))
