"""book.py VOLUME A[_S]-B[_S]: the text of those pages of the Breviary of 1962, voted word by word from three machine readings (cols.py; A; B), with the red kept,
cut into its pieces: "@ant 1 …", "@lec i 8 …", "@resp i …", "@or …" (one piece to a line). Words in doubt: «word~C~A~B»."""
import re, json, os, sys, math, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rd
from rapidfuzz import distance
from rd import norm, near, dist, wild, accent, F, N, B2, i62, fold
PUN = '.,:;?!'
def split(w):
    m = re.match(r"^([^\w&@«*]*)(.*?)([^\w&@]*)$", w, re.S); return m[1], m[2], m[3]
def ctoks(v, p, s):
    f = '/tmp/w62/c/%s_%03d_%d.json' % (v, p, s)
    if not os.path.exists(f): return None
    L = json.load(open(f)); out = []; blk = 0; first = {}
    ys = [w[4] for l in L for w in l if len(w) > 1]; top = min(ys) if ys else 0
    for i, l in enumerate(L):
        if len(l[0]) == 1: blk += 1; continue
        if l[0][4] < 34 and (any(w[1] for w in l) or re.fullmatch(r'\W*\d+\W*', ' '.join(w[0] for w in l)) or len(l) < 3): continue   # the running head
        if l[0][4] > 752 and max(w[2] for w in l) < 60: continue
        T = []
        for w in l:
            if re.fullmatch(r'[|\\/_~`´^—–\'"!»«]+', w[0]) or (w[2] < 25 and len(re.sub(r'\W', '', w[0])) < 2 and not w[1]): continue
            a, c, z = split(w[0])
            if '*' in w[0] and not c.strip('*'): T.append(dict(w='*', pre='', post='', red=1, x=w[3], y=w[4], h=w[5], blk=blk)); continue
            if not c:
                if w[0] in ('-', '- ', '—') or w[1]: T.append(dict(w=w[0], pre='', post='', red=w[1], x=w[3], y=w[4], h=w[5], blk=blk))
                continue
            T.append(dict(w=c, pre=a, post=z, red=w[1], x=w[3], y=w[4], h=w[5], blk=blk))
        if T: T[0]['nl'] = 1; T[0]['top'] = blk not in first; first[blk] = 1; T[-1]['end'] = 1; out += T
    return out
def join(T):
    """the words cut at the end of a line made whole"""
    out = []; i = 0
    while i < len(T):
        t = T[i]
        if t.get('end') and re.search(r'[-­¬=~]$', t['post'] or '') and i + 1 < len(T) and t['w'] != '-':
            n = T[i + 1]
            if n['w'][:1].islower() or n['w'][:1] in '&éáíóúæœ' or not n['w'][:1].isalpha():
                m = dict(t); m['w'] = t['w'] + n['w']; m['post'] = n['post']; m['end'] = n.get('end'); out.append(m); i += 2
                while m.get('end') and re.search(r'[-­¬=~]$', m['post'] or '') and i < len(T) and T[i]['w'][:1].islower(): m['w'] += T[i]['w']; m['post'] = T[i]['post']; m['end'] = T[i].get('end'); i += 1
                continue
        out.append(t); i += 1
    return out
def rtoks(t):   # the words of a plain reading with what follows them
    t = re.sub(r'(?<=[^\W\d_]|[&@])[-­¬=~]\s*\n[\s|]*(?=[a-záéíóúæœǽüöä&])', '¦', t); W = rd.WB(t); out = []
    for q, (a, b, w) in enumerate(W): out.append((w.replace('¦', ''), t[b:W[q + 1][0]] if q + 1 < len(W) else t[b:]))
    return out
def pair(a, b):
    """for each word of a its place in b, or None"""
    P = [None] * len(a)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            for k in range(i2 - i1): P[i1 + k] = j1 + k
        elif op == 'replace':
            for i in range(i1, i2):
                c = [(distance.Levenshtein.distance(a[i], b[j]) / max(1, len(a[i]), len(b[j])) + .04 * abs((i - i1) - (j - j1)), j) for j in range(j1, min(j2, j1 + 40)) if abs((i - i1) - (j - j1)) < 6 and a[i] and b[j]]
                if c and min(c)[0] < .55: P[i] = min(c)[1]
    return P
def vote(raws, pv, nx):
    """the word that the readings give: (word, sure)"""
    ns = [norm(r) if r else None for r in raws]; ks = [n for n in ns if n]; cap = next((r for r in raws if r), '')
    if not ks: return cap, True
    if all(r.isdigit() for r in raws if r) or (raws[0] or '').isdigit(): return raws[0] or cap, True
    C = set()
    for n in set(ks):
        if n in N: C.add(n)
        C.update(w for w, d in near(n) if w in N)
    def cost(c):
        fm = max(F[c], key=F[c].get); d = 0
        for i, n in enumerate(ns):
            if n: d += min(dist(n, c), wild(n, fm) if i == 2 else 9)
        return d / len(ks)
    sc = sorted(((math.log(N[c] + 1) * .4 - 5.5 * cost(c) + .7 * math.log(1 + B2.get((pv, c), 0)) + .7 * math.log(1 + B2.get((c, nx), 0)), c) for c in C), reverse=True)
    agree = max(set(ks), key=ks.count); top = ks.count(agree)
    if top >= 2 and agree not in N and '~' not in agree and (not sc or cost(sc[0][1]) > .45): 
        r = next(r for r, n in zip([raws[1], raws[0], raws[2]], [ns[1], ns[0], ns[2]]) if n == agree); return i62(r), len(agree) > 3
    if not sc: return i62(cap), False
    c = sc[0][1]; form = None
    for r in (raws[1], raws[0]):
        if r and norm(r) == c and accent(c, r) == i62(r).lower(): form = accent(c, r); break
    form = form or accent(c, next((r for r in raws[:2] if r), cap)); ex = sum(1 for n in ks if n == c); k = cost(c); sure = (ex >= 2 or ex >= 1 and k < .5 or k < .3) and (len(sc) < 2 or sc[0][0] - sc[1][0] > .8 or ex >= 2)
    u = [r for r in raws[:2] if r]
    if any(r[:1].isupper() for r in u) : form = form[:1].upper() + form[1:]
    if any(len(r) > 1 and r.isupper() for r in u): form = form.upper()
    return form, sure
def half(v, p, s):
    T = ctoks(v, p, s)
    if T is None: return None
    T = join(T); fa = '/tmp/o62/%s_%03d_%d.txt' % (v, p, s); A = rtoks(open(fa, encoding='utf-8', errors='ignore').read()) if os.path.exists(fa) else []
    fb = '/tmp/o62/%s-%03d.pgm.txt' % (v, p); B = rtoks(open(fb, encoding='utf-8', errors='ignore').read()) if os.path.exists(fb) else []
    nc = [norm(t['w']) for t in T]; PA = pair(nc, [norm(a[0]) for a in A]); PB = pair(nc, [norm(b[0]) for b in B])
    for i, t in enumerate(T):
        if t['w'] in '*-—': continue
        a = A[PA[i]] if PA[i] is not None else None; b = B[PB[i]] if PB[i] is not None else None
        pv = nc[i - 1] if i else None; nx = nc[i + 1] if i + 1 < len(nc) else None
        w, ok = vote([t['w'], a and a[0], b and b[0]], pv, nx)
        t['ia'], t['ib'] = PA[i], PB[i]; t['raw'] = '~'.join([t['w'], a[0] if a else '', b[0] if b else '']); t['v'] = w; t['ok'] = ok
        ps = [next((c for c in (x or '')[:4] if c in PUN), '') for x in (t['post'], a and a[1].lstrip(' ') if a else None, b and b[1].lstrip(' ') if b else None)]
        t['p'] = max(set(ps), key=lambda q: (ps.count(q), q == ps[1])) if a else ps[0]
    if T: T[0]['A'], T[0]['B'] = [a[0] for a in A], [b[0] for b in B]
    return T
ROM = {'i': 'i', '1': 'i', 'l': 'i', 'ii': 'ii', 'il': 'ii', 'li': 'ii', 'iii': 'iii', 'ili': 'iii', 'iv': 'iv', 'v': 'v', 'vi': 'vi', 'vii': 'vii', 'vil': 'vii', 'viii': 'viii', 'ix': 'ix', 'ıx': 'ix'}
MES = r'(ianuarii|februarii|martii|aprilis|maii|iunii|iulii|augusti|septembris|octobris|novembris|decembris)'
DAY = re.compile(r'^(feria (secunda|tertia|quarta|quinta|sexta)\b|sabbat[ou]\W*$|sabbato (post|quat|infra|in|ante)|d[il]e \w{1,3} ' + MES + r'|dominica\b.{0,40}$|in vigilia|quatuor temporum)')
TIT = re.compile(r'^(de (libro|epistola|actibus|isaia|ieremia|ezechiele|daniele|osee|ioele|amos|abdia|iona|michaea|nahum|habacuc|sophonia|aggaeo|zacharia|malachia|parabolis|ecclesiaste|libris|threnis|lamentat|cantic|prophet|apocal|expositione|tractatu|sermone)|incipit (liber|epistola|prophet|ecclesiast|apocal|parab|actus)|sermo (sancti|beati|s\.)|homilia|ex (libro|epistola|comment|sermon|tractat|homilia|litteris|oration|act|expos|encyc|enarr)|lectio (sancti evangelii|isaiae|actuum|epistolae|libri)|in (libro|expos))')
def pieces(T, pages=False):
    """the stream of words cut at the red heads: [(kind, number or place, text, doubts)]"""
    out = []; cur = None; NAMES = set('iesu iesum iesus ioannes ioannis ioannem ioanni iacob iacobus iacobi iudaea iudaeae iudaei iudaeis iudaeorum ierusalem ioseph iosue israel deus dei deo deum dominus domini domino dominum domine christus christi christo christum'.split())
    def new(k, n=''): nonlocal cur; cur = [k, n, [], pgs[min(i, n0 - 1)] if n0 else None, []]; out.append(cur)
    i = 0; n = n0 = len(T); pgs = []; q0 = None
    for t in T: q0 = t.get('page') or q0; pgs.append(q0)
    tx = lambda t: (t.get('v') or t['w'])
    while i < n:
        t = T[i]
        if t.get('nl') and not t['red']:   # the names of the days and the titles of the lessons, each a line of its own
            j = i + 1
            while j < n and not T[j].get('nl'): j += 1
            ln = ' '.join(tx(q) for q in T[i:j]); fl = fold(ln)
            if DAY.match(fl) and j - i < 7: new('day', ln); i = j; continue
            if TIT.match(fl) and j - i < 8 and not (cur and cur[0] in ('title', 'lec') and not ''.join(cur[2]).strip() == '' and cur[0] == 'lec' and not fl.startswith(('homilia', 'sermo'))):
                k = j   # a title may run on to a second line
                while k < n and not T[k]['red'] and T[k].get('nl') and k - i < 12:
                    m = k + 1
                    while m < n and not T[m].get('nl'): m += 1
                    l2 = fold(' '.join(tx(q) for q in T[k:m]))
                    if m - k <= 4 and re.match(r'(presbyteri|episcopi|papae|abbatis|martyris|doctoris|et |ad |secundum|prophetae|venerabilis|eccles|chrysost|nazianz|de |in )', l2) and len(l2) < 30: ln += ' ' + ' '.join(tx(q) for q in T[k:m]); k = m
                    else: break
                new('title', ln); i = k; continue
        # heads in black capitals: AD LAUDES
        if t.get('nl') and re.fullmatch('A[DO]|Ad', t['w']) and i + 1 < n and re.fullmatch(r'(I{1,2}|H|II?)|[A-Z]{4,}', T[i + 1]['w']) and re.match('(I|II|H|MAT|LAU|PRE|PRI|TER|SEX|NON|VES|COM|HOR)', T[i + 1]['w'].upper()):
            j = i + 1; h = [t['w']]
            while j < n and not T[j].get('nl') and (T[j]['w'].isupper() or re.fullmatch('I|II|H', T[j]['w'])): h.append(tx(T[j])); j += 1
            new('hora', ' '.join(h)); i = j; continue
        if t.get('nl') and t['w'] in ('In', 'IN') and i + 1 < n and any('octurn' in T[k]['w'] for k in range(i + 1, min(n, i + 3))):
            j = i + 1; h = ['In']
            while j < n and not T[j].get('nl'): h.append(T[j]['w']); j += 1
            new('noct', ' '.join(h)); i = j; continue
        if t['red']:
            j = i; run = []
            while j < n and T[j]['red'] and not (run and T[j]['w'] == '*'): run.append(T[j]); j += 1; 
            if t['w'] == '*':
                if cur is None: new('?')
                cur[2].append(' *'); i += 1; continue
            s = ' '.join((r.get('v') or r['w']) + (r['post'] if r['w'] not in '*-' else '') for r in run).strip(); f = fold(s); w0 = t['w']; r1 = run[0]
            if len(re.sub(r'\W', '', w0)) <= 4 and re.match(r'^[A-Z«(]', w0) and (len(run) == 1 or fold(run[1]['w']).strip('.,') in ROM) and not re.match('Ant|Is|Cap|Ps|Et|In|De|Ad|Sap|Ier|Tit|Luc', w0):
                if len(run) > 1 and len(run) <= 3: new('resp', ROM[fold(run[1]['w']).strip('.,')])
                elif len(run) == 1 and j < n and fold(T[j]['w']).strip('.,') in ROM and (T[j]['post'][:1] in ('.', ',') or T[j]['w'].endswith('.')) and w0[:1] not in 'YV': new('resp', ROM[fold(T[j]['w']).strip('.,')]); j += 1
                else: cur is None and new('?'); cur[2].append(' ℣. ' if w0[:1] in 'YVX' or w0 in ('F.', 'V') else ' ℟. ')
                i = j if len(run) <= 3 else i + 1; continue
            hr = next((o[1] for o in reversed(out) if o[0] == 'hora'), '')
            m = re.fullmatch(r'\W*([1-9srliz])\W{0,2}', f)
            if m and re.search('LAUD|VESP', hr) and cur and cur[0] in ('ant', 'antps', 'rub', 'txt', 'psi', 'ps', 'hora') and (t.get('nl') or cur[0] != 'txt') : new('ant', {'s': '5', 'r': '1', 'l': '1', 'i': '1', 'z': '2'}.get(m[1], m[1])); i = j; continue
            m = re.match(r'^antiph?on[ae]*\W+([1rli])\W*$', f)
            if m: new('ant', '1'); i = j; continue
            m = re.match(r'^ant\W{0,2} ?(\w)?\W*$', f)
            if m: new('ant', (m[1] or '')); i = j; continue
            m = re.match(r'^(in[vu]it|ln[vu]it)', f)
            if m and len(run) < 3: new('inv'); i = j; continue
            m = re.match(r'^lect\w*\W*$', f)
            if m and j < n and fold(T[j]['w']).strip('.,') in ROM: new('lec', ROM[fold(T[j]['w']).strip('.,')]); i = j + 1; continue
            m = re.match(r'^cap\W+\d+', f)
            if m and cur and cur[0] == 'lec' and not ''.join(cur[2]).strip(): cur[1] += ' ' + s; i = j; continue
            m = re.match(r'^(hymnus|oratio)\W* (\S{1,4})$', f)
            if m: new('hym' if m[1] == 'hymnus' else 'or'); cur[2].append(' ' + (run[-1].get('v') or run[-1]['w'])); i = j; continue
            m = re.match(r'^lect\w* (\w+)\W*(.*)$', f)
            if m and len(run) < 7: new('lec', ROM.get(m[1], m[1]) + (' ' + s.split(' ', 2)[2] if m[2] else '')); i = j; continue
            for pat, k in ((r'^oratio\W*$', 'or'), (r'^hymnus\W*$', 'hym'), (r'^memoria', 'mem'), (r'^capitulum', 'cap'), (r'^evangelium', 'evang'), (r'^cap\W+\d+', 'capn'), (r'^super psalmos', 'antps'), (r'^ad magn', 'magn'), (r'^ad bened', 'bened'), (r'^ad nunc', 'nunc'), (r'^psalmus \d+', 'ps'), (r'^psalm\w+$', 'psi'), (r'^benedictio', 'benedictio')):
                if re.match(pat, f) and len(run) < 9: new(k, s if k in ('cap', 'capn', 'ps') else ''); break
            else: new('rub'); cur[2].append(s)
            if cur[0] == 'rub': new('txt')
            i = j; continue
        if cur is None: new('txt')
        if t['w'] in '-—': cur[2].append(' –'); i += 1; continue
        cur[4].append(t); w = tx(t); br = '/' if t.get('nl') and cur[0] == 'hym' else ''
        cur[2].append(br + ' ' + (w if t.get('ok', 1) else '«%s~%s»' % (w, t['raw'])) + (t.get('p') or '')); i += 1
    return [(k, a, re.sub(r'\s+', ' ', ''.join(x)).strip()) + ((g, tk) if pages else ()) for k, a, x, g, tk in out if a or ''.join(x).strip()]
def rng(a):
    x, y = a.split('-') if '-' in a else (a, a); f = lambda q, d: tuple(map(int, q.split('_'))) if '_' in q else (int(q), d); (p, s), (q, r) = f(x, 0), f(y, 1)
    while (p, s) <= (q, r): yield p, s; p, s = (p, 1) if s == 0 else (p + 1, 0)
def stream(v, a):
    T = []
    for p, s in rng(a):
        h = half(v, p, s)
        if h is None: print('no reading', v, p, s, file=sys.stderr); continue
        if h: h[0]['page'] = '%s_%03d_%d' % (v, p, s)
        if T and h and T[-1].get('w') and re.search(r'[-­¬=~]$', T[-1].get('post') or '') and h[0]['w'][:1].islower():
            z, y = T[-1], h[0]; w, ok = vote([z['w'] + y['w'], None, None], None, None); z['v'], z['ok'], z['raw'], z['p'] = w, ok, z['w'] + y['w'], y.get('p', ''); z['page'] = y.get('page'); h = h[1:]
        T += h
    return T
if __name__ == '__main__':
    v = sys.argv[1]
    for a in sys.argv[2:]:
        for k, n, t in pieces(stream(v, a)): print(('@%s %s| %s' % (k, n, t)))
