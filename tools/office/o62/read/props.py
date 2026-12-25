"""props.py: pieces of the book made ready for the Office: words in doubt settled by the same passage in the site's checked Offices (1954, 1909) or the November text, whose English goes with it."""
import sys, os, re, json, glob, pickle, collections, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import day, fit
from day import nf, W, ROOT, CL
from rd import i62, N
def ref():
    f = '/tmp/w62/ref.pkl'
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    R = {}
    for name, base in (('54', ROOT + '/data/office'), ('09', ROOT + '/data/office1909'), ('no', '/tmp/w62/data/office')):
        C = json.load(open(base + '/common.json')); C = C.get('b', C); seen = set(); L = []
        for g in sorted(glob.glob(base + '/202*/*.json')):
            D = json.load(open(g)); B = D.get('b') or {}
            for h, rows in D['h'].items():
                for r in rows:
                    if r[0] in seen or len(r) < 2: continue
                    seen.add(r[0]); a = (B.get(r[0]) or C.get(r[0]) or ''); e = (B.get(r[1]) or C.get(r[1]) or ''); A, E = a.split('\n'), e.split('\n')
                    if a.startswith('<h>Martyrolog'): continue
                    if len(A) != len(E): E = [''] * len(A)
                    for x, y in zip(A, E):
                        rw, rwe = x, y
                        if x[:1] == '§' or not x.strip() or re.match(r'^(⟦\w*⟧)*<[rnh]>[^<]*</[rnh]>$', x) or '⟨' in x: continue
                        if nf(re.sub('<[^>]*>', '', x)) == nf(re.sub('<[^>]*>', '', y or '')) and len(x) > 12: y = rwe = ''
                        c = lambda t: re.sub(r'\s+', ' ', re.sub(r'<[rnh]>[^<]*</[rnh]>|<br>|<[^>]*>|⟦\w*⟧', ' ', re.sub(r'<[ch]>(\w)</[ch]>', r'\1', t))).strip() if 1 else re.sub(r'\s+', ' ', re.sub(r'<[rnh]>[^<]*</[rnh]>|<br>|<[^>]*>|⟦\w*⟧', ' ', t)).strip(); x = re.sub(r'\s*(Tu autem,? Dómine,? miserére nostri\.?|D[eé]o grátias\.?|[IJ]ube,? (domne|Dómine),? benedícere\.?|Glória Patri.*|Sicut erat in.*)\s*$', '', c(x)); y = re.sub(r'\s*(But (do )?thou, O Lord, have mercy (up)?on us\.?|Thanks be to God\.?)\s*$', '', c(y)); x.strip(' .') and L.append((i62(x), y, i62(rw), rwe))
                    L.append(('', '', '', ''))
        w, wl = [], []
        for i, (x, y, _, _) in enumerate(L):
            for q in W.findall(x): w.append(nf(q)); wl.append(i)
        ix = collections.defaultdict(list)
        for i in range(len(w) - 1): ix[(w[i][:6], w[i + 1][:6])].append(i)
        R[name] = (L, w, wl, dict(ix))
    # the Vulgate with the Douay-Rheims beside it, verse by verse (bible/ of the repository)
    L, w, wl = [], [], []
    for g in sorted(glob.glob(ROOT + '/bible/la/*.txt')):
        E_ = {}
        for l in open(g.replace('/la/', '/en/'), encoding='utf-8'): q = l.rstrip('\n').split('\t'); len(q) > 2 and E_.setdefault((q[0], q[1]), q[2])
        for l in open(g, encoding='utf-8'):
            q = l.rstrip('\n').split('\t')
            if len(q) > 2: L.append((i62(q[2]).strip(), E_.get((q[0], q[1]), ''), i62(q[2]).strip(), E_.get((q[0], q[1]), '')))
        L.append(('', '', '', ''))
    for i, (x, y, _, _) in enumerate(L):
        for q in W.findall(x): w.append(nf(q)); wl.append(i)
    ix = collections.defaultdict(list)
    for i in range(len(w) - 1): ix[(w[i][:6], w[i + 1][:6])].append(i)
    R['vg'] = (L, w, wl, dict(ix)); pickle.dump(R, open(f, 'wb')); return R
RF = ref()
def passage(G):
    """the same passage in the checked Offices: (likeness, Latin, English, source, whole lines?)"""
    best = be = None
    for name in ('54', '09', 'no', 'vg'):
        L, w, wl, ix = RF[name]; c = collections.Counter()
        for k in range(len(G) - 1):
            X = ix.get((G[k][:6], G[k + 1][:6]), ())
            if len(X) > 150: continue
            for i in X: c[(i - k) // 6] += 1
        for q, _ in c.most_common(5):
            a = max(0, q * 6 - 8); seg = w[a:a + int(len(G) * 1.2) + 30]; M = [b for b in difflib.SequenceMatcher(None, seg, G, autojunk=False).get_matching_blocks() if b.size]
            if not M: continue
            m = sum(b.size for b in M); lo = a + min((b for b in M if b.size > 1 or len(M) < 3), key=lambda b: b.a, default=M[0]).a
            B = max((b for b in M if b.size > 1 or len(M) < 3), key=lambda b: b.a, default=M[-1]); hi = a + B.a + B.size - 1
            l0, l1 = wl[lo], wl[min(hi, len(wl) - 1)]; ln = [x for x in L[l0:l1 + 1] if x[0]]; sc = m / len(G) + {'54': .03, '09': .02, 'no': 0, 'vg': -.03}[name] - .25 * max(0, sum(len(W.findall(x[0])) for x in ln) - len(G)) / len(G)
            wd = [q for x in ln for q in x[0].split(' ') if q]; ns = [nf(q) for q in wd]; pre = next((i for i in range(lo, -1, -1) if wl[i] < l0), -1) + 1; cut0 = lo - pre; h0 = next((b.b for b in sorted(M, key=lambda b: b.a) if a + b.a == lo), 0); cut0 = max(0, cut0 - min(h0, 3)); tail = len(G) - (max(M, key=lambda b: b.a).b + max(M, key=lambda b: b.a).size)
            k = c0 = 0
            while c0 < len(wd) and k < cut0: k += 1 if ns[c0] else 0; c0 += 1
            k = 0; c1 = c0; tot = hi - lo + 1 + min(lo - pre, min(h0, 3)) + min(tail, 3)
            while c1 < len(wd) and k < tot: k += 1 if ns[c1] else 0; c1 += 1
            cand = (sc, ' '.join(wd[c0:c1]), ' '.join(x[1] for x in ln).strip(), name, m / len(G), len(ln), ln)
            if cand[2] and (be is None or sc > be[0]): be = cand
            if best is None or sc > best[0]: best = (sc, ' '.join(wd[c0:c1]), ' '.join(x[1] for x in ln), name, m / len(G), len(ln), ln)
    if best and not best[2].strip() and be and be[4] >= .85: best = best[:2] + (be[2],) + best[3:6] + ([(x[0], '', x[2], '') for x in best[6][:-1]] + [(best[6][-1][0], be[2], best[6][-1][2], be[2])],)
    return best
def ready(tk, tx):
    """(Latin, English, notes) of a piece: tk its words, tx its text (for the stars)"""
    T = [t for t in tk if t['w'] not in '*-—']
    for t in T: t['f'] = nf(t.get('v') or t['w']); t['pg'] = t.get('page') or 1; t.setdefault('A', None); t.setdefault('B', None)
    G = [t['f'] for t in T if t['f']]; p = passage(G) if len(G) > 2 else None
    if p is None or p[4] < .55: return CL(tx), '', ['NO SOURCE'], p
    X = fit.Fit(T); r = X.fit(p[1])
    if r is None: return CL(tx), p[2], ['NO FIT'], p
    n0 = len(W.findall(p[1])); no = r[2] + (['%d words here, %d there' % (len(G), n0)] if abs(n0 - len(G)) > max(3, .06 * len(G)) else []); return r[0], p[2], no, p
HYA = []
def hymn(tk, tx):
    """a hymn strophe by strophe, by the strophes of the checked Offices"""
    T = [t for t in tk if t['w'] not in '*-—']
    for t in T: t['f'] = nf(t.get('v') or t['w']); t['pg'] = t.get('page') or 1; t.setdefault('A', None); t.setdefault('B', None)
    G = [t['f'] for t in T if t['f']]; p = passage(G) if len(G) > 2 else None
    if p is None or p[4] < .5: return None, ['NO SOURCE']
    out, no = [], []; X = fit.Fit(T)
    for la, en, ra, re_ in p[6]:
        r = X.fit(la)
        if r is None: no.append('NO FIT ' + la[:40]); out.append([ra, re_]); continue
        z = fit.rebuild(ra, r[0]); out.append([z or r[0], re_]); no += r[2]
    HYA[:] = [' '.join(re.sub('<[^>]*>', ' ', a) for a, _ in out), T]
    left = len(G) - sum(len(W.findall(re.sub('<[^>]*>', ' ', a))) for a, _ in out)
    if abs(left) > 3: no.append('%d words not used' % left)
    return out, no
if __name__ == '__main__':
    v, rng, name, d = sys.argv[1:5]; kinds = sys.argv[5:]
    for n, pg, P in day.sections(v, rng):
        if day.fold(name) not in day.fold(n): continue
        for k, a, t, g, q in day.lacks(P, d):
            if k in ('rub', 'hora', 'noct', 'psi', 'ps', 'title') or kinds and k not in kinds: continue
            tk = next(x[4] for x in P if x[2] == t and x[0] == k); la, en, no, p = ready(tk, t)
            print('@%s %s [%s %.2f]\n  %s\n  EN(%s) %s\n  !! %s' % (k, a, g, q, la, p and p[3], en[:300], ' ; '.join(no)))
