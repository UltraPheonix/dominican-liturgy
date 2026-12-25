"""slots.py: a day of the book as slots, compared with the built Office.
python3 slots.py VOLUME RANGE NAME DATE [KEY]   prints every slot of the book that the Office of DATE lacks or has otherwise; with KEY (mmdd or date) the slots are kept in props62.json
slots: M.inv M.hym M.a1..9 M.v1..3 lec1..9 (parts [title, place, text]) res1..9 [R, star, V]; L.v0 L.a1..5; H.cap H.lr (little responsory [A, star, B]) H.v H.hym; L.ben V.mag; H.or; Q.ev"""
import sys, os, re, json, collections, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import day, props, fit
from day import CL, fold, nf, W, ROOT
from rd import i62
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'props62.json')
HO = [('i vesperas', 'V1'), ('ii vesperas', 'V'), ('h vesperas', 'V'), ('vesperas', 'V'), ('matutinum', 'M'), ('laudes', 'L'), ('pretiosa', 'Q'), ('primam', 'P'), ('tertiam', 'T'), ('sextam', 'S'), ('nonam', 'N'), ('horas', 'H'), ('completorium', 'C')]
sim = lambda a, b: difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
NUM = {x: i + 1 for i, x in enumerate('i ii iii iv v vi vii viii ix'.split())}
fw = lambda t: [nf(x) for x in W.findall(re.sub(r'<[^>]*>|⟦\w*⟧', ' ', t)) if nf(x)]
# ---- the versicles of the checked Offices and of November: [(words of both halves, V, R, English)]
def versicles():
    f = '/tmp/w62/vers.json'
    if os.path.exists(f): return json.load(open(f))
    T = collections.OrderedDict()
    for base in (ROOT + '/data/office', ROOT + '/data/office1909', '/tmp/w62/data/office'):
        C = json.load(open(base + '/common.json')); C = C.get('b', C); seen = set()
        import glob
        for g in sorted(glob.glob(base + '/202*/*.json')):
            D = json.load(open(g)); B = D.get('b') or {}
            for rows in D['h'].values():
                for r in rows:
                    if r[0] in seen or len(r) < 2: continue
                    seen.add(r[0]); A, E = (B.get(r[0]) or C.get(r[0]) or '').split('\n'), (B.get(r[1]) or C.get(r[1]) or '').split('\n')
                    if len(A) != len(E): continue
                    for k in range(len(A) - 1):
                        a, b = [re.match(r'^(?:⟦\w*⟧)?<r>([℣℟])(?:\.br)?\.</r> (.*)$', x) for x in (A[k], A[k + 1])]
                        if not a or not b or a[1] != '℣' or b[1] != '℟' or len(a[2]) > 110 or len(b[2]) > 110: continue
                        cl = lambda t: re.sub(r'^<r>[^<]*</r> |⟦\w*⟧| ⟨\w+⟩', '', t).replace(' * ', ' '); al = lambda t: re.sub(r'(,? alle[a-zú]+)+\.?$', '.', t)
                        x = [al(i62(cl(A[k]))), al(i62(cl(A[k + 1]))), al(cl(E[k])), al(cl(E[k + 1]))]; T.setdefault(' '.join(fw(x[0]) + ['|'] + fw(x[1])), x)
    L = [[k] + v for k, v in T.items() if 'gloriapatri' not in k.replace(' ', '') and not k.endswith('| alleluia')]; json.dump(L, open(f, 'w'), ensure_ascii=False); return L
VS = versicles()
def vers(ws, lim=.8):
    """the versicle whose words stand here"""
    ws = [w for w in ws if w and w not in ('alleluia',)]; s = ' '.join(ws); best = (0, None)
    if not 4 <= len(ws) <= 26: return None
    for v in VS:
        t = v[0].replace(' | ', ' ')
        if abs(len(t) - len(s)) > .35 * max(len(t), len(s)): continue
        q = sim(t, s)
        if q > best[0]: best = (q, v[1:])
    return best[1] if best[0] >= lim else None
# ---- the book
def seq(p):
    k, n, t, pg, tk = p; it = t.split(' ') if t else []; mk = lambda x: x in ('℣.', '℟.', '*', '–', '/', ''); nw = sum(not mk(x) for x in it); off = nw - len(tk); out = []; j = 0
    for x in it:
        if mk(x): x and out.append((x, None)); continue
        if off > 0: off -= 1; out.append(('w', {'w': CL(x), 'v': CL(x), 'ok': 0, 'red': True, 'x': 0, 'y': 0, 'post': ''})); continue
        if j < len(tk): out.append(('w', tk[j])); j += 1
    return out
def cut(q, *marks):
    """the stream cut at marks: [(mark, tokens)]"""
    out = [['', []]]
    for k, t in q:
        if k in marks: out.append([k, []])
        elif k == 'w': out[-1][1].append(t)
    return out
txt = lambda T: ' '.join((t.get('v') or t['w']) + (t.get('p') or '') for t in T)
fT = lambda T: [nf(t.get('v') or t['w']) for t in T if nf(t.get('v') or t['w'])]
AUD = []; CUR = ['']
def rdy(T, tag=''):
    la, en, no, p = props.ready([dict(t) for t in T], txt(T)); la = la.strip(' .,') + '.' if la and la.strip()[-1:] not in '?!.' else la.strip(); la = i62(la[:1].upper() + la[1:]); import audit
    keep = []
    for z in no:   # a word of the page against the source: a half word at the end of a line is no other reading
        for a, b in re.findall(r'(\w+)→(\w+)', z):
            x, y = nf(a), nf(b)
            if x != y and len(y) > 1 and (x.endswith(y) or x.startswith(y)) or {x, y} <= {'quae', 'qui', 'que', 'qua'} and x == 'quae':
                la = re.sub(r'(?<!\w)%s(?!\w)' % re.escape(b), a, la, count=1) if len(re.findall(r'(?<!\w)%s(?!\w)' % re.escape(b), la)) == 1 else la
                if a in la: continue
            tk = [t for t in T if nf(t.get('v') or t['w']) == y][:1]
            if tk: AUD.append((CUR[0], '{source: %s} [%s]' % (a, b), b, tk, b))
        keep.append(z)
    for x in audit.audit(la, T): AUD.append((CUR[0],) + x)
    return la, en, keep, p
def starat(la, n):
    q = la.split(' '); return ' '.join(q[:n] + ['*'] + q[n:]) if 0 < n < len(q) else la
CONC = [(r'(qui )?tecum( vivit.*)?$|qui tecum.*$', 'tecum'), (r'per eu[mn]dem.*$', 'eun'), (r'qui vivis.*$', 'vivis'), (r'per( dominum.*)?$', 'dom')]
def prayer(T):
    f = fT(T); s = ' '.join(f); kd = 'dom'; n = len(f)
    for pat, k in CONC:
        m = re.search(r'\b(' + pat + ')', s)
        if m and len(s) - m.start() < 75: kd = k; n = len(s[:m.start()].split()); break
    k = c = 0
    while c < len(T) and k < n: k += 1 if nf(T[c].get('v') or T[c]['w']) else 0; c += 1
    la, en, no, p = rdy(T[:c]); return [la.rstrip('.') + ('.' if kd in ('dom', 'eun') else ':'), re.sub(r'\s+', ' ', en), kd], no
def resp(p):
    C_ = cut(seq(p), '*', '℣.', '–'); a = C_[0][1]; b = C_[1][1] if len(C_) > 1 and C_[1][0] == '*' else []; v = next((x[1] for x in C_ if x[0] == '℣.'), []); G = []
    for i, x in enumerate(C_):
        if x[0] == '–' and any('gloria' == w for w in fT(x[1])): G = C_[i + 1][1] if i + 1 < len(C_) else []
    if not b and v:   # the star not read: the part repeated after the verse tells its place
        g = next((fT(x[1]) for x in C_ if x[0] == '–' and fT(x[1])), []); fa = fT(a); j = next((j for j in range(1, len(fa)) if fa[j:j + min(2, len(g))] == g[:2]), None)
        if j:
            c = k = 0
            while k < j: k += 1 if nf(a[c].get('v') or a[c]['w']) else 0; c += 1
            a, b = a[:c], a[c:]
    T = a + b + v
    if not T: return None, ['EMPTY']
    la, en, no, pp = rdy(T); Q = la.split(' '); n1, n2 = len(fT(a)), len(fT(a + b)); fq = [nf(x) for x in Q]
    def place(want, near):   # where a part begins in the settled text
        c = [j for j in range(max(1, near - 5), min(len(Q), near + 6)) if want and fq[j][:5] == want[0][:5]]; return min(c, key=lambda j: abs(j - near)) if c else near
    i1, i2 = place(fT(b), n1) if b else len(Q), place(fT(v), n2) if v else len(Q); up = lambda t: t[:1].upper() + t[1:]
    S = [' '.join(Q[:i1]), up(' '.join(Q[i1:i2])), up(' '.join(Q[i2:]))]; E = ['', '', '']
    if pp:
        cur = 0
        for x, y, rw, re_ in pp[6]:
            r0 = re.sub(r'⟦\w*⟧', '', rw); cur = 1 if r0.startswith('* ') else 2 if re.match('<r>℣', r0) else cur if not re.match('<r>℟', r0) or cur == 0 else 3
            if cur < 3: E[cur] = (E[cur] + ' ' + re.sub(r'^\* ', '', y)).strip()
        if ' * ' in E[0] and not E[1]: E[0], E[1] = E[0].split(' * ', 1)
    g = [w for w in fT(G)]; rep = None
    if g and fq[i1:i1 + len(g)][:2] != g[:2]:   # after the Gloria only the last part
        j = next((j for j in range(i1 + 1, i2) if g and j < len(fq) and fq[j][:4] == g[0][:4]), None); rep = up(' '.join(Q[j:i2])) if j else 'GLORIA? ' + ' '.join(g)
    if not all(E) or not b: no = no + ['ENGLISH PARTS']
    gl = any(x[0] == '–' and 'gloria' in fT(x[1]) for x in C_); return [S, E, rep, gl], no
def from_book(P):
    for p_ in P:
        g_ = p_[3]
        for t_ in p_[4]: g_ = t_.get('page') or g_; t_['page_'] = g_
    S, no = collections.OrderedDict(), []; ho = 'V1'; na = 0; nv = 0; nl = 0; ttl = []; L = None; mem = False; last = []; LX = False
    def put(k, v, n=(), pg=''):
        if k in S: k += '+'
        S[k] = v; n and no.append('%s (%s): %s' % (k, pg, ' ; '.join(n)[:360]))
    def tail(q, h, pg):   # versicles after the first text
        C_ = cut(q, '℣.', '℟.'); 
        if len(C_) < 2: return
        V_ = next((i for i, x in enumerate(C_) if x[0] == '℣.' or i), None); ws = fT(C_[-2][1]) + fT(C_[-1][1]) if len(C_) > 2 or C_[-1][0] == '℟.' else fT(C_[-1][1]); v = vers(ws); vput(h, v, ws, pg)
    def vput(h, v, ws, pg):
        nonlocal nv
        if h == 'M' and na in (3, 6, 9) or h == 'M' and nl == 0 and na: nv = max(1, (na + 2) // 3); k = 'M.v%d' % nv
        elif h == 'M' and nl: k = 'L.v0'
        elif h == 'L' and na == 0: k = 'L.v0'
        else: k = h + '.v'
        if v:
            al = sum(w.startswith('allel') for w in ws); ad = lambda t, a: t.rstrip('.') + a
            if al: v = [ad(v[0], ', allelúia.') if al > 1 else v[0], ad(v[1], ', allelúia.'), ad(v[2], ', alleluia.') if al > 1 else v[2], ad(v[3], ', alleluia.')]
            put(k, v, (), pg)
        elif len(ws) > 3: no.append('%s (%s): versicle not known: %s' % (k, pg, ' '.join(ws)))
    for i, p in enumerate(P):
        k, n, t, pg, tk = p; n = CL(n); q = seq(p); CUR[0] = '%s %s%s' % (ho, k, n[:6])
        if k == 'hora':
            f = fold(n).replace('ad ', '').strip(' .,'); ho = next((v for a, v in HO if f.startswith(a)), '?' + f)
            if ho == 'V1' and 'M.inv' in S or ho == 'V1' and 'L.ben' in S: ho = 'V'
            na = 0; mem = False; L = None; continue
        if k == 'noct': L = None; continue
        if k == 'mem': mem = True; L = None; no.append('[%s] MEMORY %s %s' % (ho, n, CL(t)[:300])); continue
        if mem: no.append('[%s] mem @%s %s %s' % (ho, k, n, CL(t)[:260])); continue
        if k == 'title': ttl.append(re.sub(r'\s+', ' ', CL(n)).strip()); continue
        if k in ('rub', 'psi', 'ps'):
            m = re.search(r'(?i)(^|\s)lectio\s*$', CL(t)) if k == 'rub' else None
            if m: LX = True; continue
            m = re.match(r'(?i)^lect\w*\W*(i{1,3}|iv|vi{0,3}|ix)?\b(.*)', n or CL(t))
            if m and k == 'rub': nl += 1; L = [[ttl and ttl.pop(0) or '', (m[2] or '').strip(' ,.'), []]]; put('lec%d' % nl, L); continue
            if L and k == 'rub' and re.search(r'(?i)\b(lib|cap|serm|tract|hom|in |de |comm|post|ante)', CL(t)) and len(CL(t)) < 90 and ttl: L.append([ttl.pop(0), CL(t), []]); continue
            if CL(t).strip() and len(W.findall(CL(t))) > 1: no.append('[%s] rubric: %s' % (ho, CL(t)[:260]))
            if re.search(r'(?i)ante laudes', CL(t)): L = None; ho = 'L'; na = 0
            continue
        if k in ('ant', 'antps') and ho in 'M L V':
            C_ = cut(q, '℣.', '℟.'); T = C_[0][1]
            j = next((j for j, t in enumerate(T) if j > 2 and re.fullmatch(r'[2-5]\W?', t.get('v') or t['w'])), None)
            if j and ho in 'LV' and len(fT(T[j:])) > 2: T, T2 = T[:j], T[j + 1:]
            else: T2 = None
            if len(fT(T)) < 2: continue
            if last and sim(last, fT(T)) > .8: tail(q, ho, pg); continue
            last = fT(T); la, en, nn, _ = rdy(T); na += 1; st = next((x for x in [len(fT(y[1])) for y in cut(q, '*')[:1]] if any(z[0] == '*' for z in q)), None)
            put('%s.a%d' % (ho, na), [la, en], nn, pg)
            if T2: la, en, nn, _ = rdy(T2); na += 1; last = fT(T2); put('%s.a%d' % (ho, na), [la, en], nn, pg)
            tail(q, ho, pg); continue
        if k == 'inv':
            s = len(fT(cut(q, '*')[0][1])); la, en, nn, _ = rdy([x[1] for x in q if x[0] == 'w']); put('M.inv', [starat(la, s), en], nn, pg); continue
        if k == 'lec':
            a, *b = n.split(' ', 1); m = re.search(r'(Cap\. ?\d+)', n); nl = NUM[a] if a in NUM and nl < NUM[a] <= nl + 3 else nl + 1; w0 = re.sub(r'.*Cap\. ?\d+', '', n).strip() if m else ' '.join(b); L = [[ttl.pop(0) if ttl else '', m[1] if m else '', [{'w': re.sub(r'\W', '', w0) or 'X', 'v': re.sub(r'\W', '', w0) or 'X', 'ok': 0, 'post': '', 'red': True, 'x': 0, 'y': 0}] if w0 else []]]
            for x in ttl: L.append([x, '', []])
            ttl = []; put('lec%d' % nl, L); L[-1 if len(L) == 1 else 0][2] += [x[1] for x in q if x[0] == 'w']; continue
        if k == 'resp':
            L = None; r, nn = resp(p); put('res%d' % max(nl, 1), r, nn, pg); continue
        if k == 'txt' and LX:
            T = [x[1] for x in q if x[0] == 'w']; LX = False; a = fold(T[0].get('v') or T[0]['w']).strip('.,') if T else ''
            if a in NUM and NUM[a] > nl: nl = NUM[a]; T = T[1:]
            else: nl += 1
            L = [[ttl.pop(0) if ttl else '', '', T]]; put('lec%d' % nl, L); continue
        if k == 'txt' and L is not None:
            if ttl: L.append([ttl.pop(0), '', []])
            L[-1][2] += [x[1] for x in q if x[0] == 'w']; continue
        if k == 'txt':
            ws = fT([x[1] for x in q if x[0] == 'w']); v = vers(ws)
            if v: vput(ho, v, ws, pg)
            elif any(x[0] == '℣.' or x[0] == '℟.' for x in q): tail(q, ho, pg)
            elif len(ws) > 5: no.append('[%s] text: %s' % (ho, CL(t)[:200]))
            continue
        if k == 'hym':
            h, nn = props.hymn([dict(x) for x in tk], t)
            if h: import audit; [AUD.append((CUR[0],) + x) for x in audit.audit(*props.HYA)]
            put(ho + '.hym', h, nn, pg); tail(q, ho, pg); continue
        if k in ('bened', 'magn'):
            T = cut(q, '℣.', '℟.')[0][1]; la, en, nn, _ = rdy(T) if len(fT(T)) > 1 else ('', '', ['EMPTY'], 0); put({'bened': 'L.ben', 'magn': ho + '.mag'}[k], [la, en], nn, pg); tail(q, ho, pg); continue
        if k == 'nunc': put('C.nunc', list(rdy(tk)[:2]), (), pg); continue
        if k == 'or':
            if len(tk) < 6: no.append('[%s] prayer: %s' % (ho, CL(t))); continue
            o, nn = prayer([x[1] for x in q if x[0] == 'w']); put(ho + '.or', o, nn, pg); continue
        if k in ('evang', 'capn') and ho in 'QP':
            if k == 'evang': EV = CL(t); continue
            la, en, nn, _ = rdy([x for x in tk]); put('Q.ev', [EV if 'EV' in dir() else '', re.sub(r'(Cap\. ?\d+).*', r'\1', n), la, en], nn, pg); continue
        if k == 'cap':
            m = re.search(r'((?:[1-4] )?[A-Z][a-zæ]+\W{1,2}\d+)\W*(.*)$', re.sub('Capitulum', '', n)); C_ = cut(q, '℟.', '℣.', '*', '–'); T = C_[0][1]
            if m and len(fT(T)) > 3:
                w0 = re.sub(r'\W', '', m[2]); T = ([{'w': w0, 'v': w0, 'ok': 0, 'post': '', 'red': True, 'x': 0, 'y': 0}] if w0 else []) + T; la, en, nn, _ = rdy(T); put(ho + '.cap', [m[1].replace(',', '.'), la, en], nn, pg)
            else: no.append('[%s] chapter: %s %s' % (ho, n, CL(t)[:60]))
            X = [x for x in C_[1:]]
            if len(X) > 2 and any(x[0] == '*' for x in X):
                a = fT(X[0][1]) if X[0][0] == '℟.' else fT(C_[0][1]); st = next(x for x in X if x[0] == '*'); b = next((x for x in X if x[0] == '℣.'), ['', []]); bw = []
                for w in fT(b[1]):
                    if w in ('alleluia', 'gloria'): break
                    bw.append(w)
                sw = fT(st[1]); al = sw[:1] and sw[0].startswith('allel') or sw[:1] == ['aileluia']; aw = a if al else a + [w for w in sw[:max(1, len(sw) - 1)]]
                v = vers(a + bw) or vers(a + sw + bw) or vers(a + sw[:-1] + bw) or vers(a + sw[:-2] + bw)
                if v: put(ho + '.lr', ['al' if al else len(a), v], (), pg)
                else: no.append('%s.lr (%s): not known: %s' % (ho, pg, ' '.join(a + ['*'] + sw + ['V'] + bw)))
            if len(X) > 1: tail(q, ho, pg)
            continue
        no.append('? %s %s %s' % (k, n, CL(t)[:120]))
    for k in [x for x in S if x.startswith('lec')]:
        Z = []
        for ti, pl, T in S[k]:
            CUR[0] = k
            la, en, nn, _ = rdy(T) if len(fT(T)) > 2 else (txt(T), '', ['SHORT'], 0); Z.append([ti, pl, la, en]); nn and no.append('%s: %s' % (k, ' ; '.join(nn)[:360]))
        S[k] = Z
    return S, no
# ---- the built Office
def from_rows(d, B=os.environ.get('O62', '/tmp/w62/draft')):
    C = json.load(open(B + '/common.json')); D = json.load(open('%s/%s/%s.json' % (B, d[:4], d[5:]))); g = lambda i: D['b'].get(i) or C.get(i) or ''; S = collections.OrderedDict(); K = {'Matutinum': 'M', 'Laudes': 'L', 'Prima': 'P', 'Tertia': 'T', 'Sexta': 'S', 'Nona': 'N', 'Vespera': 'V', 'Completorium': 'C'}
    un = lambda t: re.sub(r'\s+', ' ', re.sub(r'^(⟦\w*⟧)?<r>[^<]*</r>\s*|<br>|⟦\w*⟧|\* ', ' ', t)).strip()
    for h, rows in D['h'].items():
        q = K[h]; na = nl = nv = 0
        for r in rows:
            t = g(r[0]); L = t.split('\n'); k = (re.match(r'^<h>([^<]*)</h>', L[0]) or [0, ''])[1]; v = [un(x) for x in L if re.match(r'^<r>[℣℟]\.</r>', x)]
            if k == 'Invitatorium': S['M.inv'] = un(L[1])
            elif k == 'Hymnus': S[q + '.hym'] = ' '.join(un(x) for x in L[1:] if x != 'Amen.')
            elif k.startswith('Lectio ') and q == 'M':
                nl += 1; e = next((i for i, x in enumerate(L) if i and re.match(r'^<r>℟\.</r>', x) and not re.search('Amen|Deo grátias', x)), len(L)); X = [x for x in L[1:e] if not re.search('Iube|Benedictio|℟|Tu autem', x)]; S['lec%d' % nl] = ' '.join(un(x) for x in X if not x.startswith('<r>'))
                R_ = [x for x in L[e:] if x.strip()]; X = X[:next((i for i, x in enumerate(X) if 'Te Deum' in x), len(X))]; i = next((i for i, x in enumerate(R_) if 'Te Deum' in x), len(R_)); R_ = R_[:i]
                if len(R_) > 2:
                    S['res%d' % nl] = ' '.join(un(x) for x in R_[:3]); st = next((x for x in R_ if x.startswith('* ')), ''); gi = next((i for i, x in enumerate(R_) if 'Glória Patri' in x), None)
                    S['res%d#' % nl] = [fw(un(st))[:2], fw(un(R_[gi + 1]))[:2] if gi is not None and gi + 1 < len(R_) else None]
            elif k == 'Capitulum': S[q + '.cap'] = ' '.join(un(x) for x in L[1:] if not re.match('<r>[^<]*</r>$', x) and 'Deo grátias' not in x)
            elif k == 'Responsorium': S[q + ('.lr' if L[1].startswith('<r>℟.br') else '.resp')] = un(L[1]) + ' ' + un(L[3]) if len(L) > 3 else ''
            elif k.startswith('Versiculus ante'): S['L.v0'] = ' '.join(v)
            elif k == 'Versiculus': S[q + '.v'] = ' '.join(v)
            elif k in ('Canticum: Benedictus', 'Canticum: Magnificat'): S['L.ben' if 'Ben' in k else 'V.mag'] = un(next((x for x in L if x.startswith('<r>Ant.')), ''))
            elif k in ('Oratio', 'Preces') and q != 'P' and q != 'C' and 'Orémus.' in L: X = [i for i, x in enumerate(L) if x == 'Orémus.']; S[q + '.or'] = un(L[X[-1] + 1]) if X else ''
            elif k == 'Lectio de Evangelio': i = next(i for i, x in enumerate(L) if 'Tu autem' in x); S['Q.ev'] = un(L[i - 1])
            elif q == 'M' and v and not k and len(L) <= 3: nv += 1; S['M.v%d' % nv] = ' '.join(v)
            elif q in 'MLV' and (not k or k.startswith('In ') or k == 'Psalmi'):
                A = [x for x in L if x.startswith('<r>Ant.')]
                if A and not (na and S.get('%s.a%d' % (q, na)) == un(A[0])): na += 1; S['%s.a%d' % (q, na)] = un(A[0])
    return S
def flat(k, v):
    k = k.rstrip('+')
    if isinstance(v, str): return v
    if k.startswith('lec'): return ' '.join(x[2] for x in v)
    if k.startswith('res') or k.endswith('.resp'): return ' '.join(v[0])
    if k.endswith('.hym'): return ' '.join(x[0] for x in v or [])
    if k.endswith('.lr'): return ' '.join(v[1][:2])
    if re.search(r'\.v\d?$', k): return ' '.join(v[:2])
    return v[1] if k.endswith('.cap') else v[2] if k == 'Q.ev' else v[0]
def compare(S, B):
    out, mv = [], []; kd = lambda k: re.sub(r'\d+\+*$|\++$', '', k); na = lambda t: [x for x in t if x != 'alleluia']
    for k, v in S.items():
        if k.startswith('V1') or v is None or v[0] is None: continue
        a, b0 = fw(flat(k, v)), fw(B.get(k, '')); 
        if k.endswith('.lr'):
            if v[0] != 'al' or 'alleluia' in b0:
                if sim(na(a), na(b0)) > .9: continue
            out.append((k, 0, v, B.get(k, ''))); continue
        q = sim(na(a), na(b0))
        if k.startswith('res') and q >= .9 and k.rstrip('+') + '#' in B:   # the same words: does the star stand at the same place, and what is repeated after the Gloria?
            st, gl = B[k.rstrip('+') + '#']; g = fw(v[2] if isinstance(v[2], str) else (v[2] or [''])[0])[:2] or fw(v[0][1])[:2]
            if fw(v[0][1])[:2] != st or (g if v[3] else None) != gl: out.append((k + ' STAR/GLORIA', q, v, '%s | after the Gloria: %s' % (st, gl)))
            continue
        if re.search(r'\.v\d?\+*$', k) and q >= .9 and ('alleluia' in a) != ('alleluia' in b0): out.append((k, q, v, B.get(k, ''))); continue
        if q >= .93 or '.hym' in k and q > .7: continue
        o = max(((sim(na(a), na(fw(t))), z) for z, t in B.items() if kd(z) == kd(k)), default=(0, ''))
        if o[0] >= .9: mv.append('%s=%s' % (k, o[1])); continue
        out.append((k, q, v, B.get(k, '')))
    return out, mv
def find(vol, rng, name):
    if name == '.': return from_book([p for n, pg, P in day.sections(vol, rng) for p in P])   # the whole stretch of pages
    for n, pg, P in day.sections(vol, rng):
        if re.sub(r'\W', '', fold(name)) in re.sub(r'\W', '', fold(n)): return from_book(P)
    raise SystemExit('no such day: ' + name)
if __name__ == '__main__':
    vol, rng, name, d = sys.argv[1:5]; S, no = find(vol, rng, name); B = from_rows(d); X, mv = compare(S, B); short = lambda t, n=230: t if len(t) < n else t[:n - 70] + ' … ' + t[-60:]
    if len(sys.argv) > 6:   # KEY slot,slot:as,... : taken into props62.json
        J = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}; T = J.setdefault(sys.argv[5], {})
        w = sys.argv[6]
        if w[:1] == '*': T.clear(); no_ = w[1:].split('-'); w = ','.join(k for k, *_ in X if k not in no_)   # all that differ, but not these
        for z in w.split(','): a, _, b = z.replace(' STAR/GLORIA', '').partition(':'); T[b or a] = S[a]
        json.dump(J, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(sys.argv[5], 'kept', len(T)); sys.exit()
    print('##', name, d)
    for k, q, v, b in X: print('%s %.2f BOOK %s\n        OURS %s' % (k, q, short(json.dumps(v, ensure_ascii=False), 620), short(b)))
    print('moved:', ' '.join(mv)); print('ours only:', ' '.join(k for k in B if k not in S and '#' not in k and not re.match(r'^[CP]\.|.*\.hym$|[TSNV]\.(or|a\d)$', k))); print('\n'.join(x[:240] for x in no if '[?' in x or 'rubric' in x and len(x) < 200 or re.match(r'^[A-Z]\.|^res|^lec|.*(MEMORY|mem @or|chapter|\? )', x)))
