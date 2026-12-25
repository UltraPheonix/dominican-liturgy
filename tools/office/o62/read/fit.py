"""fit.py VOLUME RANGE[,RANGE] DATE1 DATE2 [more: VOLUME RANGE …]: every Latin line of those days gets the words and the stops of the page of 1962.
Out: /tmp/w62/fit.json {line: [new line, page, note]}; prints what a reader must look at."""
import sys, re, json, os, collections, difflib, datetime, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book, rd
from decide import KEEP, FRAG, SEEN
from rd import fold, i62, N, F
from rapidfuzz import distance
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')); B = os.environ.get('O62', '/tmp/w62/draft')
nf = lambda w: re.sub('[^a-z]', '', fold(i62(w)))
at = lambda L, i: nf(L[i]) if L and i < len(L) else None
def tokens(v, rng):
    f = '/tmp/w62/tok_%s_%s.pkl' % (v, rng); deps = '/tmp/w62/c'
    if os.path.exists(f): return pickle.load(open(f, 'rb'))
    T = book.stream(v, rng); pg = None
    A = B = None
    for t in T:
        pg = t.get('page') or pg; t['pg'] = pg; A, B = t.pop('A', A), t.pop('B', B); t['A'], t['B'] = A, B; t['f'] = nf(t.get('v') or t['w'])
    pickle.dump(T, open(f, 'wb')); return T
W = re.compile(r"[^\W\d_]+")
def days(d1, d2):
    d = datetime.date.fromisoformat(d1)
    while d <= datetime.date.fromisoformat(d2): yield d.isoformat(); d += datetime.timedelta(1)
def lines(ds):
    C = json.load(open(B + '/common.json')); out = collections.OrderedDict()
    for d in ds:
        p = '%s/%s/%s.json' % (B, d[:4], d[5:])
        if not os.path.exists(p): continue
        D = json.load(open(p))
        for h, rows in D['h'].items():
            for r in rows:
                t = D['b'].get(r[0]) or C.get(r[0]) or ''
                if t.startswith('<h>Martyrolog'): continue
                L = t.split('\n'); i = 0
                while i < len(L):
                    l = L[i]; i += 1
                    if l[:1] == '§' or not l.strip() or re.match(r'^<h>[^<]*</h>$', l): continue
                    if re.match(r'^<r>℟(\.br)?\.</r>', l) and i < len(L) and L[i].startswith('* '):   # a responsory: its three parts together
                        U = [l, L[i]]; i += 1
                        if i < len(L) and L[i].startswith('<r>℣.</r>') and 'Glória Patri' not in L[i]: U.append(L[i]); i += 1
                        out.setdefault('\n'.join(U), (d, h)); continue
                    if out and ('* ' + re.sub(r'^<r>℟\.</r> ', '', l)) in '\n'.join(list(out)[-3:]): continue   # its repetition
                    out.setdefault(l, (d, h))
    return out
HEADT = re.compile(r'^((?:⟦\w*⟧|<[rn]>[^<]*</[rn]>\s*)*)(\* )?')
class Fit:
    def __init__(s, T):
        s.T = [t for t in T if t['w'] not in '*-—' and t['f']]; s.F = [t['f'] for t in s.T]; s.IX = collections.defaultdict(list)
        for i in range(len(s.F) - 1): s.IX[(s.F[i][:5], s.F[i + 1][:5])].append(i)
    def place(s, G, hint=None):
        c = collections.Counter()
        for k in range(len(G) - 1):
            X = s.IX.get((G[k][:5], G[k + 1][:5]), ())
            if len(X) > 200: continue
            for i in X: c[(i - k) // 4] += 1
        best = (0, 0, None); bs = 0
        for q, n in c.most_common(14 if hint is not None else 8):
            a = max(0, q * 4 - 6); seg = s.F[a:a + len(G) + 16]; sm = difflib.SequenceMatcher(None, seg, G, autojunk=False); m = sum(b.size for b in sm.get_matching_blocks())
            sc = m / len(G) + (.16 if hint is not None and -400 < a - hint < 2600 else 0)
            if sc > bs: best = (m, a, sm); bs = sc
        return best
    def fit(s, body, hint=None):
        ws = W.findall(body); G = [nf(w) for w in ws]
        ST = [re.match(r'[^\w]*?([.,:;?!])', body[m2.end():m2.end() + 3]) for m2 in W.finditer(body)]; ST = [x[1] if x else '' for x in ST]; WI = {}
        if len(G) < 3: return None
        m, a, sm = s.place(G, hint); s.last = a
        if m / len(G) < (.6 if len(G) > 24 else .74 if len(G) > 9 else .8): return None
        P = {}   # place of our word -> token of the book
        M = [b for b in sm.get_matching_blocks() if b.size]
        ops = sm.get_opcodes(); out = []; note = []
        first, last = M[0], M[-1]
        for op, i1, i2, j1, j2 in ops:
            if op == 'equal':
                for k in range(i2 - i1): out.append((s.T[a + i1 + k], ws[j1 + k]))
                continue
            head, tail = i2 <= first.a, i1 >= last.a + last.size; bk = [s.T[a + i] for i in range(i1, i2)]; our = ws[j1:j2]
            if head:   # before the first word that is the same: as many words of the book as ours has
                if not our: continue
                bk = bk[-len(our):] if len(bk) >= len(our) else bk
            if tail:
                if not our: continue
                bk = bk[:len(our) + 1] if len(bk) > len(our) else bk
                if len(bk) == len(our) + 1: bk = bk[:len(our)]
            # inside: pair what looks alike
            i = j = 0; X = [t['f'] for t in bk]; Y = [nf(w) for w in our]; sim = lambda x, y: distance.Levenshtein.normalized_similarity(x, y)
            while i < len(X) or j < len(Y):
                if i < len(X) and j < len(Y):
                    if sim(X[i], Y[j]) >= .5 or (len(X) - i == len(Y) - j and not bk[i].get('ok', 1)): out.append((bk[i], our[j])); i += 1; j += 1; continue
                    if j + 1 < len(Y) and sim(X[i], Y[j + 1]) >= .6: out.append((None, our[j])); j += 1; continue
                    if i + 1 < len(X) and sim(X[i + 1], Y[j]) >= .6: out.append((bk[i], None)); i += 1; continue
                    if head and not bk[i].get('ok', 1) or head and i == 0 and j == 0: out.append((bk[i], our[j])); i += 1; j += 1; continue
                    out.append((bk[i], None)); i += 1; continue
                if i < len(X): out.append((bk[i], None)); i += 1
                else: out.append((None, our[j])); j += 1
        # what only one side has: asked of the two other readings
        def gap(k0, k1, mark):
            x, y = (out[k0 - 1][0] if k0 else None), (out[k1][0] if k1 < len(out) else None)
            if not x or not y or x.get(mark) is None or y.get(mark) is None or x['A'] is not y['A']: return None
            L = x['A'] if mark == 'ia' else x['B']; return [nf(w) for w in L[x[mark] + 1:y[mark]]] if y[mark] > x[mark] else None
        k = 0; new = []
        while k < len(out):
            if out[k][0] is not None and out[k][1] is not None: new.append(out[k]); k += 1; continue
            e = k
            while e < len(out) and (out[e][0] is None or out[e][1] is None): e += 1
            grp = out[k:e]; our = [w for t, w in grp if t is None]; bk = [t for t, w in grp if w is None]; go = [nf(w) for w in our]; gb = [t['f'] for t in bk]; res = None
            for mk in ('ia', 'ib'):
                g = gap(k, e, mk)
                if g is None: continue
                lev = lambda a, b: distance.Levenshtein.normalized_similarity(''.join(a), ''.join(b)) if a or b else 1
                if our and lev(g, go) > .62: res = [(None, w, 1) for w in our]; break          # another reading has our words
                if not g and not gb: res = []; break                                               # two readings have nothing here
                if our and not go == gb and gb and lev(g, gb) > .8 and all(N.get(q, 0) >= 3 for q in gb): res = [(t, None, 1) for t in bk]; break   # two readings have other words
                if not our and not g: res = []; break                                               # a word of one reading only
                if not our and lev(g, gb) > .8: res = [(t, None, 1) for t in bk]; break
            new += res if res is not None else grp; k = e
        out = [(x[0], x[1], len(x) > 2) for x in new]
        txt = []; pg = None; plus = []
        wi = -1
        for k, (t, w, sure) in enumerate(out):
            if w is not None: wi += 1; os_ = ST[wi] if wi < len(ST) else ''
            if t is None and sure: txt.append([i62(w), os_]); continue
            if t is None:   # ours only
                if k < 2 and N.get(nf(w), 0) >= 3: txt.append([w, os_]); continue   # (the first word, a drop capital)
                txt.append([w, os_]); note.append('+' + w); plus.append(len(txt) - 1); continue
            pg = pg or t['pg']; x = t.get('v') or t['w']; good = N.get(t['f'], 0) >= 3
            if w is None:
                if t['red'] or not good or (len(t['f']) < 4 and not (t.get('ok', 1) and N.get(t['f'], 0) > 2000 and x.islower())) or x.isupper() and len(x) > 1: 
                    if good and len(t['f']) > 3 and not t['red']: note.append('(' + x + ')')
                    continue
                if not sure and (t.get('ia') is None and t.get('ib') is None or len(t['f']) < 3 and (t.get('ia') is None or t.get('ib') is None)): continue   # one reading's litter
                txt.append([x, t.get('p') or '']); note.append(('=' if sure else '-') + x); continue
            wf = nf(w)
            if t['f'] != wf and re.sub('[ao]e', 'a', t['f']) == re.sub('[ao]e', 'a', wf) and 'æ' in w.lower() + 'œ'[:0] or t['f'] != wf and ('œ' in w and t['f'].replace('ae', 'oe') == wf): v = i62(w)   # (æ is often read as a)
            elif t['f'] == wf: v = w if fold(w) == fold(x) and x.lower() != w.lower() and not re.search('[áéíóúýǽ]', x) else x; v = i62(v); v = (v[:1].upper() + v[1:]) if w[:1].isupper() else v
            elif k < 2 and (not t.get('ok', 1) or not good or distance.Levenshtein.normalized_similarity(t['f'], wf) < .8): v = i62(w); (good and len(t['f']) > 3 and not t['red'] and t['f'] != wf and note.append('(FIRST %s?%s)' % (x, w)))   # (a drop capital, or truly another word: to be looked at)
            elif not good or not t.get('ok', 1):
                v = i62(w); two = t.get('ia') is not None and t.get('ib') is not None and at(t['A'], t['ia']) == at(t['B'], t['ib']) == t['f']
                if N.get(wf, 0) < 3: note.append('%s?%s' % (x, w))
                elif two and len(t['f']) > 3 and not re.search('z|zc|x$', t['f']) and distance.Levenshtein.normalized_similarity(t['f'], wf) < .9: note.append('(TWO %s?%s)' % (x, w))   # (two readings agree on a word that is rare)
            elif 'raw' in t and not any(nf(q) == t['f'] for q in str(t['raw']).split('~')[1:]): v = i62(w); note.append('%s?%s' % (x, w))   # one reading alone does not change our word
            else: v = x; note.append('%s→%s' % (w, x))
            nxw = next((q[1] for q in out[k + 1:] if q[1]), None); p_ = t.get('p') or ''
            if not p_ and (v == i62(w) and not t.get('ok', 1) or os_ in '.?!' and os_ and (nxw is None or nxw[:1].isupper())): p_ = os_
            txt.append([v.replace('&', 'æ'), p_])
        return ' '.join(a + b for a, b in txt), pg, note, m / len(G), len(ws)
def rebuild(l, new):
    """our line with the words of the book: heads, star of the intonation and strophes stay where they were"""
    h = HEADT.match(l)[0]; body = l[len(h):]
    for sep in (' * ', '<br> ', ' † '):
        if sep in body:
            P = body.split(sep); Q = new.split(' '); out = []; k = 0
            for i, p in enumerate(P):
                g = [nf(w) for w in W.findall(p)]
                if i == len(P) - 1: out.append(' '.join(Q[k:])); break
                e = None   # the place in the new text where this part ends
                for r in range(len(g), 0, -1):
                    c = [j for j in range(k, min(len(Q), k + len(g) + 6)) if nf(Q[j]) == g[r - 1]]
                    if c: e = min(c, key=lambda j: abs(j - (k + r - 1))) + 1 + (len(g) - r); break
                if e is None or e > len(Q): return None
                out.append(' '.join(Q[k:e])); k = e
            return h + sep.join(out)
    return h + new
def frag(z):
    for a, b in FRAG: z = z.replace(a, b)
    return z
if __name__ == '__main__':
    v, rs, d1, d2 = sys.argv[1:5]; T = []
    A = sys.argv[1:3] + sys.argv[5:]
    for v, rs in zip(A[::2], A[1::2]):
        for r in rs.split(','): T += tokens(v, r)
    X = Fit(T); out = json.load(open('/tmp/w62/fit.json')) if os.path.exists('/tmp/w62/fit.json') else {}; miss = []; st = collections.Counter()
    hint = {}; SKIP = re.compile(r'exáudi oratiónem|Tu autem, Dómine|Deus, in adiut|Quóniam Deus magnus|Quóniam ipsíus est mare|Hódie, si vocem|Quadragínta annis|Dóminum nostrum Iesum Christum Fílium|Per Christum Dóm')
    def strip(l): h = HEADT.match(l)[0]; return h, re.sub(r'<br>|<[^>]*>|⟦\w*⟧|[*†]', ' ', l[len(h):])
    if any(re.search(k, '') for k in []): pass
    for l, (d, h) in lines(days(d1, d2)).items():
        if SKIP.search(l) and len(l) < 420 and '\n' not in l: continue
        if '\n' in l:   # a responsory
            U = l.split('\n'); S = [strip(x) for x in U]; body = ' '.join(x[1] for x in S); r = X.fit(body, hint.get(d))
            if r is None: miss.append((d, h, l)); continue
            new, pg, note, q, n = r; hint[d] = X.last if q > .8 else hint.get(d); Q = new.split(' '); k = 0; Z = []
            for i, x in enumerate(S):
                g = [nf(w) for w in W.findall(x[1])]
                if i == len(S) - 1: Z.append(' '.join(Q[k:])); break
                g2 = [nf(w) for w in W.findall(S[i + 1][1])]; e = None
                for z0 in range(min(3, len(g2))):   # where the next part begins
                    c = [j - z0 for j in range(max(k + 1, k + len(g) - 6), min(len(Q), k + len(g) + 7)) if nf(Q[j]) == g2[z0]]
                    if c: e = min(c, key=lambda j: abs(j - (k + len(g)))); break
                e = e or k + len(g); Z.append(' '.join(Q[k:e])); k = e
            for x, (h0, b), z in zip(U, S, Z):
                z = z.strip(); z = z[:1].upper() + z[1:] if h0.endswith('* ') and b.strip()[:1].isupper() else z
                z = frag(z)
                if h0 + z != x: out[x] = [h0 + z, pg, note]
                if h0.endswith('* '): out['<r>℟.</r> ' + b.strip()] = ['<r>℟.</r> ' + z, pg, note]
            st['ok' if not note else 'note'] += 1
            if note: print('%s %s %s %.2f ℟ %s | %s' % (d[5:], h[:4], pg, q, S[0][1][:46].strip(), ' ; '.join(note)[:420]))
            continue
        hd, body = strip(l); r = X.fit(body, hint.get(d))
        if r is None:
            if len(W.findall(body)) >= 3: miss.append((d, h, l))
            continue
        new, pg, note, q, n = r; hint[d] = X.last if q > .9 and n > 5 else hint.get(d); z = rebuild(l, new); st['ok' if not note else 'note'] += 1
        if z is None: print('CUT', d, h, l[:100], '|', new[:100]); continue
        z0 = z; z = frag(z); b0 = re.sub('<[^>]*>', '', body).strip()
        if any(re.search(k, b0) for k in KEEP): continue
        if z != z0 or any(re.search(k, b0) for k in SEEN): note = []
        if z != l: out[l] = [z, pg, note]
        if note: print('%s %s %s %.2f %s | %s' % (d[5:], h[:4], pg, q, l[len(hd):][:46], ' ; '.join(note)[:420]))
    json.dump(out, open('/tmp/w62/fit.json', 'w'), ensure_ascii=False); print(dict(st), 'nowhere in these pages:', len(miss)); json.dump(miss, open('/tmp/w62/miss.json', 'w'), ensure_ascii=False)
