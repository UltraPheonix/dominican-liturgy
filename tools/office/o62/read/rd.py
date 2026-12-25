"""rd.py: one opening of the Breviary of 1962 from its two machine readings (A with accents, one file to a page; B without them, one to an opening),
word by word against the word list (lex.py). python3 rd.py prior 483 [0|1]   words in doubt stand as «word~A~B»"""
import re, pickle, difflib, math, sys, os, functools, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lex import fold, i62
F, B2 = pickle.load(open('/tmp/w62/lex.pkl', 'rb'))
for w in 'die ant invit magnif bened conf mart virg eccl doct episc ep mm ss abb iii ii iv vi vii viii ix cap ps ianuarii februarii martii aprilis maii iunii iulii augusti septembris octobris novembris decembris op brev lectio oratio nocturno matutinum laudes vesperas vesperæ pretiosa evangelium capitulum hymnus psalmus psalmi antiphona antiphonæ communi classis memoria feria tertiam sextam nonam primam horas completorium'.split(): F.setdefault(fold(w), {}); F[fold(w)] = dict(F[fold(w)]); F[fold(w)][w] = max(F[fold(w)].get(w, 0), 60)
N = {k: sum(c.values()) for k, c in F.items()}
IX = {}
for k in F:
    for q in {(k[:2], len(k)), ('.' + k[-3:], len(k))}: IX.setdefault(q, []).append(k)
CH = {('c', 'e'): .25, ('e', 'c'): .25, ('l', 'i'): .3, ('i', 'l'): .3, ('n', 'u'): .4, ('u', 'n'): .4, ('o', 'e'): .5, ('t', 'r'): .5, ('r', 't'): .5, ('f', 's'): .5, ('g', 'q'): .5, ('v', 'y'): .3, ('h', 'b'): .4, ('b', 'h'): .4, ('0', 'o'): .1, ('1', 'i'): .1, ('5', 's'): .2, ('6', 'o'): .1, ('8', 's'): .5, ('q', 'g'): .5}
def norm(t):   # a raw word: marks that stand for ae
    t = fold(i62(t)); t = re.sub(r'(?<=[a-z])[&@«€]', '~', t); t = re.sub(r'[&@«€]', 'e', t); return re.sub(r'[^a-z0-9~]', '', re.sub(r';e|:e|s\'e|aie|zi$|x(?=$|m$|que$|s$)|[wz]', '~', t))
@functools.lru_cache(200000)
def dist(a, b):
    """how far the raw a is from the word b (~ is a badly read æ)"""
    n, m = len(a), len(b); T = [[9.] * (m + 1) for _ in range(n + 1)]; T[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            c = T[i][j]
            if c >= 9: continue
            if i < n and j < m:
                d = c + (0 if a[i] == b[j] else CH.get((a[i], b[j]), 1) if a[i] != '~' else 1); T[i + 1][j + 1] = min(T[i + 1][j + 1], d)
            if i < n:
                T[i + 1][j] = min(T[i + 1][j], c + 1)
                if j + 1 < m and b[j:j + 2] in ('ae', 'oe'): T[i + 1][j + 2] = min(T[i + 1][j + 2], c + (.1 if a[i] == '~' else .3 if a[i] in 'eacg' else 1))
                if a[i] == '~' and j < m: T[i + 1][j + 1] = min(T[i + 1][j + 1], c + (.15 if b[j] in 'zxw' else .9))
                if j + 1 < m and a[i] == 'm' and b[j:j + 2] in ('rn', 'in', 'ni'): T[i + 1][j + 2] = min(T[i + 1][j + 2], c + .5)
            if j < m: T[i][j + 1] = min(T[i][j + 1], c + 1)
            if i + 1 < n and j < m and a[i:i + 2] == 'rn' and b[j] == 'm': T[i + 2][j + 1] = min(T[i + 2][j + 1], c + .4)
    return T[n][m]
from rapidfuzz import process, distance
# words of the list that are only a misreading of a very common one (c for e, l for i …) are left out
for w in [w for w in N if N[w] < 9 and len(w) > 1]:
    for a, b in (('c', 'e'), ('l', 'i'), ('e', 'c'), ('u', 'n'), ('n', 'u'), ('t', 'r')):
        if a in w and any(N.get(w[:k] + b + w[k + 1:], 0) >= 400 for k in range(len(w)) if w[k] == a): N.pop(w, None); break
for w in ('ci', 'cam', 'ct', 'cet', 'cs', 'co', 'cx', 'dc', 'nc', 'sc', 'tc', 'mc', 'ln', 'lta', 'lam', 'lpse', 'lesu', 'lesum', 'lesus', 'loannes', 'loannis', 'loannem', 'lacob', 'ld'): N.pop(w, None)
BYL = {}
for w in N: BYL.setdefault(len(w), []).append(w)
@functools.lru_cache(200000)
def near(a):
    L = len(a); lim = 1.0 if L <= 4 else 1.6 if L <= 7 else 2.2; out = {}; q = a.replace('~', 'ae'); C = set()
    for d in range(-1, 3):
        for w, x, _ in process.extract(q, BYL.get(len(q) + d, ()), scorer=distance.Levenshtein.distance, score_cutoff=1 if L < 5 else 2 if L < 8 else 3, limit=150 if L < 6 else 30): C.add(w)
    if '~' in a:
        z = a.replace('~', 'z')
        for w, x, _ in process.extract(z, BYL.get(len(z), ()), scorer=distance.Levenshtein.distance, score_cutoff=1, limit=4): C.add(w)
    for w in C:
        x = dist(a, w)
        if x <= lim: out[w] = x
    return tuple(out.items())
def accent(k, raw):
    """the accented form of the word k: as the page was read if the list has it, else the usual one"""
    c = F[k]; r = i62(raw).lower().translate(str.maketrans('üöëïäàèìòùâêîôû', 'úóëïááéíóúáéíóú')); return r if r in c else max(c, key=c.get)
ACC = set('áéíóúǽýœ́')
@functools.lru_cache(100000)
def wild(b, form):
    """the reading without accents against the accented word: an accented vowel may be read as anything"""
    a = [('?' if c in 'áéíóúý' else '~' if c in 'æœǽ' else fold(c)) for c in unicodedata.normalize('NFC', form.lower()) if fold(c)]; n, m = len(b), len(a); T = [[9.] * (m + 1) for _ in range(n + 1)]; T[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            c = T[i][j]
            if c >= 9: continue
            if i < n and j < m: T[i + 1][j + 1] = min(T[i + 1][j + 1], c + (0 if a[j] in '?~' or a[j] == b[i] else CH.get((b[i], a[j]), 1)))
            if i < n: T[i + 1][j] = min(T[i + 1][j], c + (.2 if j and a[j - 1] in '?~' else 1))
            if j < m: T[i][j + 1] = min(T[i][j + 1], c + 1)
    return T[n][m]
def words(t): return [(m.start(), m.end(), m[0]) for m in re.finditer(r"[^\W_]+(?:[&;:@'][^\W_]+)?|[&]", t)]
def read(v, p):
    A = [open('/tmp/o62/%s_%03d_%d.txt' % (v, p, s), encoding='utf-8', errors='ignore').read() for s in (0, 1)]; B = open('/tmp/o62/%s-%03d.pgm.txt' % (v, p), encoding='utf-8', errors='ignore').read()
    hy = lambda t: re.sub(r'(?<=[^\W\d_]|[&@])[-­¬=~]\s*\n[\s|]*(?=[a-záéíóúæœǽüöä])', '¦', t)
    T = [hy(a) for a in A]; b = [norm(x[2].replace('¦', '')) for x in WB(hy(B))]; out = []
    toks = [[(s, e, w) for s, e, w in WB(t)] for t in T]; fa = [norm(w[2].replace('¦', '')) for t in toks for w in t]; pair = [None] * len(fa)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, fa, b, autojunk=False).get_opcodes():
        if op == 'equal':
            for k in range(i2 - i1): pair[i1 + k] = b[j1 + k]
        elif op == 'replace':
            for i in range(i1, i2):
                c = [(dist(fa[i], b[j]) / max(1, len(fa[i])) + .05 * abs((i - i1) - (j - j1)), j) for j in range(j1, j2) if abs((i - i1) - (j - j1)) < 5]
                if c and min(c)[0] < .6: pair[i] = b[min(c)[1]]
    k = 0
    for s, t in enumerate(T):
        ch, best = [], []
        for q, (a, e, w) in enumerate(toks[s]):
            na, nb = fa[k], pair[k]; k += 1; raw = w.replace('¦', '')
            if raw.isdigit() or not na: ch.append((raw, None)); continue
            if na in N and N[na] >= 4 and (len(na) > 2 or N[na] > 60):
                fm = accent(na, raw)
                if nb is None and len(na) > 3 or nb == na or (nb and wild(nb, fm) <= .16 * len(na) + .15): ch.append((raw, [(99, na)], na, na)); continue
            if nb == na and len(na) > 3 and N.get(na, 0) < 4 and '~' not in na and not any(d <= .3 and N[w2] > 60 for w2, d in near(na)): ch.append((raw, [(99, na)], na, na)); F.setdefault(na, {i62(raw).lower(): 1}); N.setdefault(na, 1); continue
            C = {}
            for x in {na, nb} - {None, ''}:
                for c, d in near(x): C[c] = 1
                if x in N: C[x] = 1
            sc = []
            for c in C:
                d = dist(na, c) + (dist(nb, c) if nb else dist(na, c)); sc.append((math.log(N[c] + 1) * .45 - 3.2 * d, c))
            sc.sort(reverse=True); ch.append((raw, sc[:6], na, nb))
        # neighbours
        pick = [c[1][0][1] if c[1] else None for c in ch]
        for it in range(2):
            for q, c in enumerate(ch):
                if not c[1]: continue
                pv, nx = pick[q - 1] if q else None, pick[q + 1] if q + 1 < len(ch) else None
                S = sorted(((x + .9 * math.log(1 + B2.get((pv, w), 0)) + .9 * math.log(1 + B2.get((w, nx), 0)), w) for x, w in c[1]), reverse=True); ch[q] = (c[0], S) + c[2:]; pick[q] = S[0][1]
        r, at = '', 0
        for (a, e, w), c in zip(toks[s], ch):
            r += t[at:a]; at = e
            if c[1] is None or len(c) < 3: r += c[0]; continue
            raw = c[0]; S = c[1]
            if not S: r += '«?%s~%s»' % (raw, c[3] or ''); continue
            k1 = S[0][1]; d = dist(c[2], k1) + (dist(c[3], k1) if c[3] else .8); form = accent(k1, raw)
            if raw[:1].isupper(): form = form[:1].upper() + form[1:]
            if raw.isupper() and len(raw) > 1: form = form.upper()
            sure = (c[2] == k1 and (not c[3] or wild(c[3], form) <= .16 * len(k1) + .15)) or d < 1.0 and (len(S) < 2 or S[0][0] - S[1][0] > 1.2 or (c[2] == k1 and c[3] == k1)) or (c[2] == k1 == c[3])
            r += form if sure else '«%s~%s~%s»' % (form, raw, c[3] or '')
        out.append((r + t[at:]).replace('¦', ''))
    return out
def WB(t): return [(m.start(), m.end(), m[0]) for m in re.finditer(r"[^\W_](?:[^\W_]|¦|[&@]|[;:'](?=[^\W\d_]{1,3}\b))*", t)]
if __name__ == '__main__':
    r = read(sys.argv[1], int(sys.argv[2])); h = sys.argv[3] if len(sys.argv) > 3 else None
    for i, t in enumerate(r):
        if h is None or int(h) == i: print(re.sub(r'\n{2,}', '\n', t))
