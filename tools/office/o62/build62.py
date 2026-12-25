#!/usr/bin/env python3
"""build62.py [OUT]: the Office of 1962 (data/office1962), a third Breviary beside 1909 and 1954 (Joseph, 25 Dec 2026: "implement the 1962 office as an option").
Frame: the Ordinary of the Breviarium juxta ritum O.P. of 1962, typed from its pages (ordo62.py), put together by its rubrics (nn. 145-240, pars prior pp. XIV-XLVI).
Proper parts: the text made in November 2026 with Divinum Officium's Dominican calendar of 1962 (git: bfc8d886:data/office), each line then
  (1) taken from the site's checked Offices of 1909 and 1924 where it is the same line letter for letter (accents, stops, English), and
  (2) corrected from the pages of 1962 (fixes62.json: line -> line, page).
Martyrology: the Martyrologium O.P. of 1925, as in the Office of 1954."""
import sys, os, re, json, glob, hashlib, unicodedata, collections, datetime, subprocess, tarfile, io
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..')); sys.path.insert(0, HERE)
import ordo62 as O
from calendar62 import CAL
from memoria62 import MEM, DROP, ENN
import titles62 as T62
import apply62 as A62
from ordo62 import V, R, DV, OREMUS, AMEN, BENED, FIDEL, FIDN, DG
OUT = sys.argv[1] if len(sys.argv) > 1 else os.environ.get('O62', '/tmp/w62/draft')   # the draft of the whole year; publish62.py takes the finished days to data/office1962
BASE = os.environ.get('BASE62', '/tmp/w62/data/office/')
if not os.path.isdir(BASE):
    tarfile.open(fileobj=io.BytesIO(subprocess.check_output(['git', '-C', ROOT, 'archive', 'bfc8d886', 'data/office']))).extractall('/tmp/w62')
FIX = json.load(open(os.path.join(HERE, 'fixes62.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'fixes62.json')) else {}
fold = lambda t: ''.join(c for c in unicodedata.normalize('NFD', t.lower().replace('æ', 'ae').replace('œ', 'oe').replace('ǽ', 'ae')) if not unicodedata.combining(c)).replace('j', 'i')
nz = lambda t: re.sub('[^a-z]', '', fold(re.sub(r'<[^>]*>|⟦\w*⟧', '', t)))
LEAD = re.compile(r'^((?:⟦\w*⟧|<[rn]>[^<]*</[rn]>\s*)*)')
body_ = lambda t: LEAD.sub('', t)
key = lambda t: nz(body_(t))      # the words of a line without the marks at its head
def easter(y):
    a = y % 19; b, c = divmod(y, 100); d, e = divmod(b, 4); f = (b + 8) // 25; g = (b - f + 1) // 3; h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451; n = h + l - 7 * m + 114; return datetime.date(y, n // 31, n % 31 + 1)
# ---- the checked lines of the site: Latin line -> (Latin, English)
def lines_of(base):
    W = os.path.join(ROOT, 'data', base); C = json.load(open(W + '/common.json', encoding='utf-8')); C = C.get('b', C); seen = set(); T = {}
    for f in sorted(glob.glob(W + '/202*/*.json')):
        D = json.load(open(f, encoding='utf-8')); B = D.get('b') or {}
        for rows in D['h'].values():
            for r in rows:
                if len(r) < 2 or (r[0], r[1]) in seen: continue
                seen.add((r[0], r[1])); la, en = B.get(r[0]) or C.get(r[0]) or '', B.get(r[1]) or C.get(r[1]) or ''; A, E = la.split('\n'), en.split('\n')
                if len(A) != len(E): E = [None] * len(A)
                for a, e in zip(A, E):
                    if a[:1] == '§' or len(key(a)) < 8 or '<h>' in a: continue
                    c = T.setdefault(key(a), collections.Counter()); c[(a, e)] += 1
    return {k: c.most_common(1)[0][0] for k, c in T.items()}
H54, H09 = lines_of('office'), lines_of('office1909')
# the titles of the lessons, which stand in red on the site's pages: words -> English
TITEN = {}
def titles_of(base):
    W = os.path.join(ROOT, 'data', base); C = json.load(open(W + '/common.json', encoding='utf-8')); C = C.get('b', C)
    for f in sorted(glob.glob(W + '/202*/*.json')):
        D = json.load(open(f, encoding='utf-8')); B = D.get('b') or {}
        for r in D['h'].get('Matutinum', []) + D['h'].get('Prima', []):
            A, E = (B.get(r[0]) or C.get(r[0]) or '').split('\n'), (B.get(r[1]) or C.get(r[1]) or '').split('\n') if len(r) > 1 else []
            if len(A) != len(E): continue
            for a, e in zip(A, E):
                a, e = [re.sub(r'<[^>]*>|⟦\w*⟧| ⟨\w+⟩', '', x).strip() for x in (a, e)]; a2, e2 = re.sub(r'[.,;]? *(Cap|Lib|Hom|Serm|Tract|Sermo \d|Homilía \d|Libro \d)[. ].*$', '', a), re.sub(r'[.,;]? *(\(?[Cc]hapters?|\(?[Bb]ook|\(?[Hh]omily \d|\(?[Ss]ermon \d|\(?[Tt]ract)\b.*$', '', e)
                if 12 < len(a2) < 130 and re.match(r'(De |Ex |In |Inc|L[eé]ctio|Hom|Serm|S[eé]rm|Sequ|Init|Ín|Tract|Exp)', a2) and e2 and nz(e2) != nz(a2): TITEN.setdefault(nz(i62(a2)), e2.strip(' .'))
HOUSE = dict(H09); HOUSE.update(H54)
clean = lambda t: re.sub(r'⟦\w*⟧| ⟨\w+⟩', '', t)
def en_of(la, dflt=None):
    x = HOUSE.get(key(la)); return clean(body_(x[1])) if x and x[1] else dflt
def hy(la, dfl=None):   # a hymn, strophe by strophe, with the site's English
    out = []
    for l in la.strip().split('\n'): out.append((l, en_of(l) or '' if l.strip() else ''))
    return out
TAGP = re.compile(r'(<[^>]*>)')
def i62(t):   # the spelling of the book: i for j
    t = ''.join(x if x.startswith('<') else x.replace('j', 'i').replace('J', 'I') for x in TAGP.split(t)); return re.sub(r'\b([Cc])œ([lĺ])', r'\1æ\2', t.replace('œ\u0301', 'œ').replace('Œ\u0301', 'Œ')).replace('cotídi', 'quotídi').replace('Cotídi', 'Quotídi')
stat = collections.Counter()
titles_of('office'); titles_of('office1909')
def title_en(a): return TITEN.get(nz(a))
def line(a, e):
    """one line of the November text: the site's checked line, then the page of 1962"""
    pre = re.match(r'^((?:<[rn]>[^<]*</[rn]>\s*)*(?:<[ch]>[^<]*</[ch]>)?)', a)[1]; k = key(a); x = HOUSE.get(k)
    f = FIX.get(k)
    if f: stat['fix'] += 1; h0, he0 = LEAD.match(a)[1], LEAD.match(e or '')[1]; w = HOUSE.get(key(f[0])); return h0 + (star(body_(a), f[0]) if '*' in a and '*' not in f[0] else f[0]), he0 + (f[1] if len(f) > 1 and f[1] else clean(body_(w[1])) if w and w[1] else body_(e or ''))
    if x and len(k) >= 12 and '<n>' not in a and x[1]:   # the same words in a checked Office: they are sure; the stops stay those of this text, the English is the site's
        stat['house'] += 1; h, he = LEAD.match(a)[1], LEAD.match(e or '')[1]; un = lambda t: re.sub(r'<[ch]>([^<]*)</[ch]>', r'\1', t)
        eb = un(clean(body_(x[1]))); return h + un(body_(a)), he + (star(body_(e or ''), eb) if '*' in body_(e or '') and '*' not in eb else eb if '*' in body_(e or '') else re.sub(r' ?\* ?', ' ', eb).strip())
    stat['own'] += 1; g = lambda t: re.sub(r'<[ch]>([^<]*)</[ch]>', r'\1', t or '')
    return NOTES.sub(' ', g(a)).strip(), NOTES.sub(' ', g(e)).strip()
def star(src, dst):
    """the star of src put into dst at the same letter (or taken out)"""
    if '*' not in src: return re.sub(r' ?\* ?', ' ', dst).replace('  ', ' ').strip()
    n = len(nz(src.split('*')[0])); k = 0
    for i, c in enumerate(dst):
        if k == n and c == ' ': return dst[:i] + ' *' + dst[i:]
        k += len(nz(c))
    return dst
def block(la, en):
    A, E = la.split('\n'), en.split('\n')
    if len(A) != len(E): stat['lines differ'] += 1; E = (E + [''] * len(A))[:len(A)] if len(E) < len(A) else E[:len(A) - 1] + [' '.join(E[len(A) - 1:])]
    out = []
    for a, e in zip(A, E):
        if a[:1] == '§' or not a.strip() or re.match(r'^<h>[^<]{2,}</h>$', a): out.append((a, e)); continue
        out.append(line(a, e))
    return out
HD = {'Psalmi': 'Psalms', 'Hymnus': 'Hymn', 'Capitulum': 'Chapter', 'Oratio': 'Prayer', 'Responsorium': 'Responsory', 'Versiculus': 'Versicle', 'Canticum: Benedictus': 'Canticle: Benedictus', 'Canticum: Magnificat': 'Canticle: Magnificat'}
def head(h, e=None): return ('<h>%s</h>' % h, '<h>%s</h>' % (e or HD.get(h, h)))
def split_heads(L, names):
    """a list of lines cut at its rubricated heads (<r>Hymnus</r>)"""
    return L
SHOW = {}
class Day:
    def __init__(s, d, D, C):
        s.d, s.D = d, D; s.g = lambda i: D['b'].get(i) or C.get(i) or ''; s.E = easter(d.year); s.fe = (d - s.E).days; s.wd = (d.weekday() + 1) % 7; s.md = d.month * 100 + d.day
        t = D['t'][0]; tv = D['tv'][0] if D.get('tv') else t; s.t, s.tv = t, tv
    @staticmethod
    def ferial(t): return bool(re.match(r'(Feria|Sabbato|In Vigilia|Vigilia|Die |Quattuor|Hebdomad)', t)) and not re.search(r'(?i)infra octavam (Nat|Pas|Pent)|octavæ', t.split('~')[0])
    @staticmethod
    def cls(t): m = re.search(r'~\s*(I|II|III|IV)\. classis', t); return {'I': 1, 'II': 2, 'III': 3, 'IV': 4}[m[1]] if m else 4
    def rows(s, h): return [(s.g(a), s.g(b)) for a, b in s.D['h'].get(h, []) if s.g(a)]
def laus(D, h): return -63 <= D.fe <= -4 or (D.fe == -64 and h == 'Completorium')
def find(rows, pat):
    for i, r in enumerate(rows):
        if re.search(pat, r[0]): return i
    return -1
def dsplit(L, *pats):
    """cut a list of (la, en) lines before the first line that matches each pattern; returns the pieces (None where not found)"""
    out, rest = [], L
    for p in pats:
        k = next((i for i, x in enumerate(rest) if re.search(p, x[0])), None)
        if k is None: out.append(None); continue
        out.append(rest[:k]); rest = rest[k:]
    out.append(rest); return out
trim = lambda L: L[next((i for i, x in enumerate(L) if x[0].strip()), 0):len(L) - next((i for i, x in enumerate(reversed(L)) if x[0].strip()), 0)] if L else L
def orat(D, h, L):
    """the prayer(s): the November block without its own Dominus vobiscum, with the book's (p. 555); the memories after it"""
    L = [x for x in L if not re.match(r'^<h>Oratio</h>|^<h>Prayer', x[0])]
    while L and re.search(r'exáudi oratiónem|clamor meus|Dóminus vobíscum|Et cum spíritu|^Orémus\.$|^Kýrie|[Pp]ater [Nn]oster|Et ne nos ind|Sed líbera nos|^\s*$', x0(L)): L = L[1:]
    return trim(L)
x0 = lambda L: L[0][0]
NOMEN = [(r'\bEpp\.', 'Episcoporum'), (r'\bConff\.', 'Confessorum'), (r'\bEp\.', 'Episcopi'), (r'\bConf\.', 'Confessoris'), (r'\bMm\.', 'Martyrum'), (r'\bMart\.', 'Martyris'), (r'\bEccl\. Doct\.', 'Ecclesiæ Doctoris'), (r'\bAbb\.', 'Abbatis'), (r'\bPresb\.', 'Presbyteri'), (r'\bVid\.', 'Viduæ'), (r'\bVirg\.', 'Virginis'), (r'\bsoc\.', 'Sociorum'), (r'\bAp\.', 'Apostoli'), (r'\bBapt\.', 'Baptistæ'), (r'D\. N\. I\. C\.', 'Domini nostri Iesu Christi'), (r'Ord\. Min\. Fund\.', 'Ordinis Minorum Fundatoris'), (r'Eccl\. univ\. Patr\.', 'Ecclesiæ universæ Patroni'), (r'\bApost\.', 'Apostolorum')]
def full(n):
    """a name of the calendar without its short forms"""
    for a, b in NOMEN: n = re.sub(a, b, n)
    return n.replace('O. P. et Sociorum Martyrum', 'O. P. et Sociorum Martyrum')
words = lambda t: set(w[:6] for w in re.findall('[a-z]{4,}', fold(t))) - set(w[:6] for w in 'mariae beatae confessoris episcopi martyris martyrum virginis papae doctoris ecclesiae virg mart presbyteri sancti sanctae commemoratio memoria sociorum abbatis regis virginum episcoporum commemoratio feria infra hebdomadam'.split())
CONC = re.compile(r'^(Per (eú[nm]dem )?(Dóminum|Christum)|Qui (tecum )?viv|Qui cum Patre)')
def memoriae(D, h, L):
    """the prayer of the day and the memories after it, each a row of its own: [[prayer], [memory], ...]"""
    P = [[]]
    for x in L:
        if re.match(r'^<r>(Commemoratio|Memoria)\b', x[0]): P.append([x]); continue
        P[-1].append(x)
    md = D.md; cal = CAL.get(md); ex = MEM.get(str(D.d), MEM.get('%04d' % md, {})); out = [[x for x in trim(P[0]) if x[0].strip() and x[0].strip() != 'Orémus.']]; got = []
    names = ([cal[1]] if cal else []) + (cal[2] if cal else [])
    for q in P[1:]:
        la = re.sub(r'</?r>', '', q[0][0]).replace('Commemoratio ', '').replace('Memoria ', ''); n = next((x for x in names if words(x) & words(la)), None); got.append((n or la, q))
    if h == 'Laudes' and cal and not D.t.startswith('Dominica') and Day.cls(D.t) >= 2:   # what the book has for the day and the text does not
        off = bool(words(cal[1]) & words(D.t)); want = ([] if off else [cal[1]]) + cal[2]
        for w in want:
            if w not in [g[0] for g in got] and w in ex: got.append((w, None))
        got = [g for g in got if g[0] not in DROP.get(str(D.d), ())]; got.sort(key=lambda g: want.index(g[0]) if g[0] in want else -1)
    got = [g for g in got if g[0] not in DROP.get(str(D.d), ()) and not any(x in g[0] for x in DROP.get(str(D.d), ()))]
    got = got[:1 if Day.cls(D.t if h != 'Vespera' else D.tv) == 2 else 2]
    for k, (n, q) in enumerate(got):
        T = [y for y in trim(q[1:]) if y[0].strip() and y[0].strip() != 'Orémus.'] if q else []; o = ex.get(n)
        if o: T = [(V0 + a, V0 + b) if 0 else (a, b) for a, b in o]
        end_ = next((i for i, y in enumerate(T) if CONC.match(y[0])), None)
        if end_ is not None: T = T[:end_ + 1]
        body = [y for y in T if not CONC.match(y[0]) and y[0] != AMEN[0]]; c = T[-1] if T and CONC.match(T[-1][0]) else None
        if not c: c = DOM
        if k < len(got) - 1: c = SHORT(c)
        i = next((i for i, y in enumerate(body) if not re.match(r'^<r>(Ant|℣|℟)', y[0])), len(body)); nm = full(n); en = ENN.get(n) or re.sub(r'</?r>|Commemoration of ', '', q[0][1]) if (ENN.get(n) or q) else nm
        out.append([('<h>Memoria %s</h>' % nm, '<h>Commemoration of %s</h>' % en)] + body[:i] + [OREMUS] + body[i:] + [c, AMEN]); USED.setdefault(n, []).append(str(D.d))
    return out
def SHORT(c):   # n. 233: the prayer between two others ends with the shorter clause
    a = c[0]
    if a.startswith('Per eú'): return ('Per eúndem Christum Dóminum nostrum.', 'Through the same Christ our Lord.')
    if a.startswith('Per '): return ('Per Christum Dóminum nostrum.', 'Through Christ our Lord.')
    if a.startswith('Qui tecum'): return ('Qui tecum vivit et regnat in sǽcula sæculórum.', 'Who with thee liveth and reigneth for ever and ever.')
    return ('Qui vivis et regnas in sǽcula sæculórum.', 'Who livest and reignest for ever and ever.')
DOM = ('Per Dóminum nostrum Iesum Christum, Fílium tuum: qui tecum vivit et regnat in unitáte Spíritus Sancti, Deus, per ómnia sǽcula sæculórum.', 'Through our Lord Jesus Christ, thy Son, who liveth and reigneth with thee in the unity of the Holy Ghost, God, world without end.')
USED = {}
PM = json.load(open(os.path.join(HERE, 'fit62.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'fit62.json')) else {}
LP = json.load(open(os.path.join(HERE, 'lap62.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'lap62.json')) else {}   # {the line as it was: as the page has it}: found by the fourth reading (read/lap*.py), each place looked at on the page
NFC = lambda t: __import__('unicodedata').normalize('NFC', t)
def POST(l):
    l = A62.hand62.LINES.get(l) or PM.get(l, l)
    for a, b in A62.hand62.WORDS:
        if a in l: l = l.replace(a, b)
    for a, b in A62.hand62.SPELL: l = re.sub(a, b, l)
    l = NFC(l).replace('\u00ad', ''); l = PM.get(l, l); return LP.get(l, l)
TDE_ = {nz(a): e for a, e in O.TDE}
def star_(a, e):
    """the star of the intonation in an antiphon's English: at the like place, after a stop or a word"""
    k = len(a.split(' * ')[0]) / len(a); W = [m.start() for m in re.finditer(' ', e)]; i = min(W, key=lambda x: abs(x - k * len(e))); return e[:i] + ' *' + e[i:]
def HEADS(a, e):
    """titles, places and names of memories in one way (titles62.py, hand62.PLACES62, hand62.MEMO)"""
    if nz(a) in TDE_: return a, TDE_[nz(a)]
    m = re.match(r'^(\* |<r>[℟℣]\.</r> )', a)   # the parts of a responsory: the English takes the sign of its Latin
    if m and e and not re.match(r'^(<r>[℟℣]\.br|<r>[A-Z])', e): return a, m[1] + re.sub(r'^(\*|<r>[℟℣]\.</r>|<r>\*</r>)\s*', '', e)
    q = A62.hand62.ENF.get(nz(a)[:40])
    if q: m = re.match(r'^(<r>[^<]*</r> |\* )?', a); return a, (m[0] or '') + (q if ' * ' not in a else star_(a, q))
    if a.startswith('<h>Memoria '): n = a[11:-4]; m = A62.hand62.MEMO.get(n); return ('<h>Memoria %s</h>' % m[0], '<h>Commemoration of %s</h>' % m[1]) if m else (a, e)
    if a.startswith('<r>') and a.endswith('</r>') and a.count('<r>') == 1:
        p = A62.hand62.PLACES62.get(a[3:-4]) or T62.ref(a)
        return ('<r>%s</r>' % p[0], '<r>%s</r>' % p[1]) if p and not p[0].startswith('<') else p or (a, e)
    if len(a) < 95 and a[:1] in 'DILSHE' and '<' not in a: t = T62.t_en(a); return (a, t) if t else (a, e)
    return a, e
def TT_(t):
    for a, b in A62.hand62.TITLES62: t = re.sub(a, b, t)
    return t
def PS_(t):   # the psalms: the words of 1954 (Vulgate) in the spelling of 1962; compared verse by verse with the pages by read/fitps.py
    for a, b in A62.hand62.SPELL: t = re.sub(a, b, t)
    return NFC(t).replace('Néphtali', 'Néphthali')
def POST_EN(l):
    for a, b in A62.hand62.WORDS_EN:
        if a in l: l = l.replace(a, b)
    return l.replace('\u00ad', '')
def fin(D, h, last=True): return DV + BENED + [FIDN] + FIDEL if last else DV + BENED
def concl(t, n): return t
NOTES = re.compile(r'\s*<n>\((?:[Ff]it reverentia[^<]*|bow head|genuflectitur|bow[^<]*|genuflect[^<]*)\)</n>\s*')
def psalm_rows(rows, i, j, first):
    out = []
    for k in range(i, j):
        L = block(*rows[k]); L = [x for x in L if not re.match(r'^<h>(Psalmi|Psalmi cum lectionibus)</h>', x[0])]; L = gloria(L)
        L = [x for x in L if not re.match(r'^<r>(Ad Nocturnum|Nocturnus I+)</r>$', x[0])]
        out.append(L)
    if out: out[0] = [first] + out[0]
    return out
def gloria(L):
    """the Gloria Patri of a psalm as two verses, as the site writes it"""
    out = []
    for a, e in L:
        if re.match(r'^(<r>℣\.</r> )?(<c>G</c>lória|Glória) Patri, et Fílio', a) and not re.search('Sicut erat', a): out.append(('Glória Patri, et Fílio, * et Spirítui Sancto.', 'Glory be to the Father, and to the Son, * and to the Holy Ghost.'))
        elif re.match(r'^(<r>℟\.</r> )?Sicut erat in princípio, et nunc, et semper, \*', a): out.append(('Sicut erat in princípio, et nunc, et semper, * et in sǽcula sæculórum. Amen.', 'As it was in the beginning, is now, and ever shall be, * world without end. Amen.'))
        else: out.append((a, e))
    return out
def cap(D, h, r):
    """chapter, responsory, hymn and versicle as rows of their own"""
    L = [x for x in block(*r) if not re.match(r'^<h>[^<]{2,}</h>$', x[0])]
    k = next((i for i, x in enumerate(L) if re.search(r'Deo grátias', x[0])), -1); c, rest = trim(L[:k + 1]), trim(L[k + 1:]); out = []
    if c: out.append([head('Capitulum')] + c)
    m = next((i for i, x in enumerate(rest) if re.match(r'^<r>Hymnus', x[0])), None)
    if m is not None:
        rs, hy_ = trim(rest[:m]), rest[m + 1:]; v = next((i for i, x in enumerate(hy_) if re.match(r'^<r>℣', x[0])), len(hy_))
        if rs: out.append([head('Responsorium')] + rs)
        out.append([head('Hymnus')] + hymn(trim(hy_[:v]))); vs = trim(hy_[v:])
        if vs: out.append([head('Versiculus')] + vs)
    elif rest:
        b = next((i for i, x in enumerate(rest) if not x[0].strip()), None)
        if b is None: out.append([head('Responsorium' if '℟.br' in rest[0][0] or len(rest) > 2 else 'Versiculus')] + rest)
        else: out.append([head('Responsorium')] + trim(rest[:b])); out.append([head('Versiculus')] + trim(rest[b:]))
    return out
def deus_row(D, h, extra=None): return [head('Incipit', 'Beginning')] + (extra or []) + O.deus(laus(D, h), h == 'Matutinum')
def typ(D, t):   # which Office the Hour is of: ferial, or a feast or Sunday (n. 224)
    return 'fer' if Day.ferial(t) and not (0 <= D.fe <= 6 or 49 <= D.fe <= 55) else 'fest'
def natal(D): return D.md >= 1225 or D.md <= 113
def pasch(D): return 0 <= D.fe <= 55
def preces(D, t, h):   # n. 240
    return typ(D, t) == 'fer' and not natal(D) and not pasch(D) and not (-3 <= D.fe <= -1) and D.md != 1224
def alleluia2(D, t):   # n. 229
    return natal(D) or (pasch(D) and D.fe >= 7) or (Day.cls(t) == 1 and not Day.ferial(t) and not (-63 <= D.fe <= -1) and not re.search(r'Dominica', t))
def hours(D):
    H = {}; tri = -3 <= D.fe <= -1; dead = D.t.startswith('In Commemoratione Omnium') or 'Defunctorum' in D.t; octp = 0 <= D.fe <= 6
    if tri or dead: return raw(D)
    # ---- Matins
    R_ = D.rows('Matutinum'); out = []
    out.append(deus_row(D, 'Matutinum', O.LABIA)); i = 1
    body = R_[1:]; j = find(body, r'Lectio 1</h>'); n9 = find(body, r'Lectio 9</h>') >= 0; hom = lambda k: bool(re.search(r'sancti Evangélii secúndum|Homilía', k))
    noc = 0; nl = 0; three = not n9; hm3 = three and hom(body[find(body, r'Lectio 3</h>')][0]) if three else False; hm1 = three and hom(body[j][0])
    for r in body:
        t = r[0]
        if re.match(r'^<r>Reliqua omittuntur|^<h>Conclusio', t): continue
        if re.match(r'^<h>Oratio', t):
            out.append([O.MATEND] + DV + [OREMUS] + orat(D, 'Matutinum', block(*r)) + fin(D, 'Matutinum')); continue
        if re.match(r'^<h>Invitatorium', t): out.append(invit(D, r)); continue
        if re.match(r'^<h>Hymnus', t): out.append([head('Hymnus')] + hymn(trim(block(*r)[1:]))); continue
        if re.match(r'^<r>Ant\.</r>', t) and not out[1:]: out.append(invit(D, r)); continue
        if re.match(r'^<n>.{0,4}<k>Pater Noster|^<n><k>Pater Noster', t): out.append(O.pater()); continue
        if re.match(r'^<r>℣\.</r> Iube|^<r>℣\.</r> Jube', t) or 'Lectio ' in t[:400] and '<h>Lectio' in t:
            nl += 1; out.append(lesson(D, r, nl, n9, hm1, hm3)); continue
        L = [x for x in block(*r) if not re.match(r'^<h>Psalmi', x[0])]
        if re.search(r'<r>(Ad Nocturnum|Nocturnus I+)</r>', t) or re.match(r'^<h>Psalmi cum', t):
            noc += 1; L = [x for x in L if not re.match(r'^<r>(Ad Nocturnum|Nocturnus I+)</r>$', x[0])]
            L = [head('In %s Nocturno' % ['I', 'II', 'III'][noc - 1], ['First', 'Second', 'Third'][noc - 1] + ' Nocturn') if n9 else head('In Nocturno', 'At the Nocturn')] + L
        out.append(gloria(trim(L)))
    H['Matutinum'] = out
    # ---- Lauds
    H['Laudes'] = lauds(D)
    H['Prima'] = prime(D)
    for h in ('Tertia', 'Sexta', 'Nona'): H[h] = little(D, h)
    H['Vespera'] = vespers(D)
    H['Completorium'] = compline(D)
    return H
P94 = [('Veníte, exsultémus Dómino, iubilémus Deo, salutári nostro: præoccupémus fáciem eius in confessióne, et in psalmis iubilémus ei.', 'Come let us praise the Lord with joy: let us joyfully sing to God our saviour. Let us come before his presence with thanksgiving; and make a joyful noise to him with psalms.'),
    ('Quóniam Deus magnus Dóminus, et Rex magnus super omnes deos: quóniam non repéllet Dóminus plebem suam: quia in manu eius sunt omnes fines terræ, et altitúdines móntium ipse cónspicit.', 'For the Lord is a great God, and a great King above all gods. For the Lord will not cast off his people: for in his hand are all the ends of the earth, and the heights of the mountains he beholdeth.'),
    ('Quóniam ipsíus est mare, et ipse fecit illud, et áridam fundavérunt manus eius: veníte, adorémus, et procidámus ante Deum: plorémus coram Dómino, qui fecit nos, quia ipse est Dóminus Deus noster; nos autem pópulus eius et oves páscuæ eius.', 'For the sea is his, and he made it: and his hands formed the dry land. Come let us adore and fall down: and weep before the Lord that made us: For he is the Lord our God: and we are the people of his pasture and the sheep of his hand.'),
    ('Hódie, si vocem eius audiéritis, nolíte obduráre corda vestra, sicut in exacerbatióne secúndum diem tentatiónis in desérto: ubi tentavérunt me patres vestri, probavérunt et vidérunt ópera mea.', 'Today if you shall hear his voice, harden not your hearts: As in the provocation, according to the day of temptation in the wilderness: where your fathers tempted me, they proved me, and saw my works.'),
    ('Quadragínta annis próximus fui generatióni huic, et dixi: Semper hi errant corde; ipsi vero non cognovérunt vias meas: quibus iurávi in ira mea: Si introíbunt in réquiem meam.', 'Forty years long was I near to this generation, and I said: These always err in heart; and they have not known my ways: unto whom I swore in my wrath that they shall not enter into my rest.'),
    ('Glória Patri et Fílio et Spirítui Sancto. Sicut erat in princípio et nunc et semper, et in sǽcula sæculórum. Amen.', 'Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, is now, and ever shall be, world without end. Amen.')]
def psalm94(full, half, pas):
    """the invitatory with Psalm 94 as the Ordinary has it (pp. 549-550), and its changes by the words of the invitatory (pp. 217, 273, 318, 569, 616)"""
    vs = list(P94); s = nz(full[0]); PRE = ('Præoccupémus fáciem eius in confessióne, et in psalmis iubilémus ei.', 'Let us come before his presence with thanksgiving; and make a joyful noise to him with psalms.')
    if s.startswith(nz('Veníte, exsultémus Dómino iubilémus Deo')): vs[0] = PRE
    elif s == nz('Veníte, exsultémus Dómino'): vs[0] = ('Iubilémus Deo, salutári nostro: ' + PRE[0][0].lower() + PRE[0][1:], 'Let us joyfully sing to God our saviour. ' + PRE[1])
    elif s.startswith(nz('Præoccupémus fáciem Dómini')): vs[0] = ('Veníte, exsultémus Dómino, iubilémus Deo, salutári nostro.', 'Come let us praise the Lord with joy, let us joyfully sing to God our saviour.')
    elif s.startswith(nz('Quóniam Deus magnus Dóminus')): vs[1] = (up_(P94[1][0].split('deos: ')[1]), 'For the Lord' + P94[1][1].split('For the Lord', 2)[2])
    elif s.startswith(nz('Hódie, si vocem Dómini')): vs[3] = (up_(P94[3][0].split('vestra, ')[1]), 'As in' + P94[3][1].split('As in')[1])
    if pas: vs = vs[:5]
    out = [head('Invitatorium', 'Invitatory'), ('<r>Ant.</r> ' + full[0], '<r>Ant.</r> ' + full[1])]; plain = tuple(x.replace(' * ', ' ') for x in full)
    for q, x in enumerate(vs):
        if 'áridam' in x[0]: out.append(('<n>In sequenti psalmi versu, ad verba: veníte, adorémus, et procidámus ante Deum, genuflectitur.</n>', '<n>In the next verse of the psalm, at the words: come, let us adore, and fall down before God, all genuflect.</n>'))
        out.append(('<r>℣.</r> ' + x[0], '<r>℣.</r> ' + x[1]))
        if pas and q == 4: break
        out.append(plain if q % 2 == 0 else half)
    if pas: out.append(('<n>Non dicitur Glória Patri, sed post ultimum versum bis ex integro repetitur invitatorium.</n>', '<n>The Glory be to the Father is not said, but after the last verse the whole invitatory is repeated twice.</n>')); out.append(plain)
    else: out.append(('<n>Denique repetitur integrum invitatorium.</n>', '<n>Lastly the whole invitatory is repeated.</n>'))
    out.append(plain); return out
up_ = lambda t: t[:1].upper() + t[1:]
def invit(D, r):
    L = block(*r); A = [x for x in L if re.match(r'^<r>Ant', x[0])]
    W = [x for x in A if '*' in x[0]] or A; a = W[0]; w = lambda t: re.sub(r'^<r>Ant\.</r>\s*', '', t)
    p = lambda t: w(t).split(' * ', 1)[1] if ' * ' in w(t) else w(t)
    full, half = (w(a[0]), w(a[1])), (p(a[0]), p(a[1])); half = tuple(h[:1].upper() + h[1:] for h in half)
    if half[1] == full[1]: k = [x for x in A if '*' not in x[0]]; half = (half[0], w(k[0][1]) if k else full[1])
    return psalm94(full, half, pastime(D))
def pastime(D): return -14 <= D.fe <= -4 and (Day.ferial(D.t) or D.wd == 0)
REF = re.compile(r'^<r>((?:\d )?[A-Z][a-z]+)\.? ?(\d+)[:,.][^<]*</r>$')
def scripture(L):
    """the verses of a lesson of Scripture as the book prints them: the chapter, then the text without the numbers of the verses"""
    out, i = [], 0
    while i < len(L):
        a, e = L[i]; m = REF.match(a)
        if m and i + 1 < len(L) and re.match(r'^<n>\d+</n>', L[i + 1][0]):
            tl, te, first = [], [], m[2]
            while i < len(L) and (REF.match(L[i][0]) or re.match(r'^<n>\d+</n>', L[i][0]) or (tl and L[i][0].strip() and not re.match(r'^<|^Homil|^Sermo|^Ex |^De ', L[i][0]))):
                if not REF.match(L[i][0]): tl.append(re.sub(r'^<n>\d+</n>\s*', '', L[i][0]).strip()); te.append(re.sub(r'^<n>\d+</n>\s*', '', L[i][1] or '').strip())
                i += 1
            out += [('<r>Cap. %s</r>' % first, '<r>Chapter %s</r>' % first), (re.sub(r'\s+', ' ', ' '.join(tl)), re.sub(r'\s+', ' ', ' '.join(te)))]; continue
        out.append((a, e)); i += 1
    return out
def lesson(D, r, n, n9, hm1, hm3):
    L = block(*r); k = next(i for i, x in enumerate(L) if '<h>Lectio' in x[0]); pre, L = L[:k], L[k + 1:]
    own = next((x for x in pre if 'Benedictio.' in x[0]), None)
    if n9: b = O.B['7h'] if n == 7 and any(re.search('Evangélii secúndum', x[0]) for x in L[:3]) else O.B[n]
    elif hm1 or hm3: b = (O.B[7] if not hm1 else O.B['7h']) if n == 1 else O.B[8] if n == 2 else O.B['7h'] if not hm1 else O.B[9]
    else: b = O.B[{1: 0, 4: 0, 2: 3, 5: 3, 3: 6, 6: 6, 0: 0}[D.wd] + n]
    if hm1: b = {1: O.B['7h'], 2: O.B[8], 3: O.B[9]}[n]
    if D.bmv or (n9 and own and D.md == 1225 and n >= 7): b = (re.sub(r'^<r>Benedictio\.</r>\s*', '', own[0]), re.sub(r'^<r>[^<]*</r>\s*', '', own[1])) if own else b
    if D.bmv:   # our Lady's own, pp. [23]-[29], [172]
        t = next((x for x in O.BV if own and fold(x[0])[:9] == fold(b[0])[:9]), None) or (O.BV[n - 1] if n9 else None)
        if t is None and n == 2: t = O.BV[7]
        if t: b = t
    if len(pre) == 0 or 'Iube' not in i62(pre[0][0]): B = []
    else: B = [O.IUBE, ('<r>Benedictio.</r> ' + b[0], '<r>Blessing.</r> ' + b[1]), AMEN]
    out = [head('Lectio %s' % ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix'][n - 1], 'Lesson %d' % n)] + B; txt, i = [], 0
    td = next((i for i, x in enumerate(L) if re.match(r'^<r>Te Deum', x[0])), None); T = L[td + 1:] if td is not None else []; L = L[:td] if td is not None else L
    S = scripture(trim(L)); c = next((x[0] for x in S if x[0].startswith('<r>Cap. ')), None)
    if n not in (1, 7) and c and c == getattr(D, 'capn', None): S = [x for x in S if x[0] != c]
    D.capn = c or getattr(D, 'capn', None); out += [x for x in S if 'Evaneglium Liber' not in x[0]]
    if n == 9 and D.md in (1225, 106): out += [('', '')] + GEN(D)
    if T: out += [head('Te Deum', 'Te Deum')] + trim(T)
    return out
def GEN(D):
    """the Gospel of the generations, Christmas and Epiphany: the site's checked text (Office of 1924)"""
    W = os.path.join(ROOT, 'data/office/'); f = sorted(glob.glob(W + '202*/%s.json' % ('12-25' if D.md == 1225 else '01-06')))[0]; J = json.load(open(f, encoding='utf-8')); C = json.load(open(W + 'common.json', encoding='utf-8')); g = lambda i: J['b'].get(i) or C.get(i) or ''
    for r in J['h']['Matutinum']:
        A, E = g(r[0]).split('\n'), g(r[1]).split('\n'); k = next((i for i, x in enumerate(A) if re.search(r'(Inítium|Sequéntia) sancti Evangélii', x)), None)
        if k is not None:
            tx = max(zip(A[k:], E[k:]), key=lambda x: len(x[0])); m = D.md == 1225
            return [('<r>Postea sequitur:</r>', '<r>Then follows:</r>')] + [(V + 'Dóminus vobíscum.', V + 'The Lord be with you.'), (R + 'Et cum spíritu tuo.', R + 'And with thy spirit.'),
                (('Inítium sancti Evangélii secúndum Matthǽum', 'The beginning of the holy Gospel according to Matthew') if m else ('Sequéntia sancti Evangélii secúndum Lucam', 'The continuation of the holy Gospel according to Luke')), (R + 'Glória tibi, Dómine.', R + 'Glory be to thee, O Lord.'),
                (('<r>Cap. 1</r>', '<r>Chapter 1</r>') if m else ('<r>Cap. 3</r>', '<r>Chapter 3</r>')), (clean(body_(i62(tx[0]))), clean(body_(tx[1])))]
    raise SystemExit('no Gospel of the generations')
def lauds(D):
    R_ = D.rows('Laudes'); out = []; f = block(*R_[0]); vs = [x for x in f if re.match(r'^<r>[℣℟]', x[0])]; k = next(i for i, x in enumerate(vs) if re.search(r'Deus.{0,4} in ad', x[0]))
    out.append([head('Versiculus ante Laudes', 'Versicle before Lauds')] + vs[:k]) if k else None
    out.append(deus_row(D, 'Laudes')); i = find(R_, '^<h>Psalmi'); j = find(R_, r'^<h>(Capitulum|Canticum: Benedictus|Versus)'); out += psalm_rows(R_, i, j, head('Psalmi'))
    return out + end(D, R_, j, 'Laudes', D.t)
def end(D, R_, j, h, t):
    out = []
    for r in R_[j:]:
        q = r[0]
        if re.match(r'^<h>(Capitulum|Versus)', q): out += cap(D, h, r) if q.startswith('<h>Capitulum') else [[head('Versiculus')] + trim(block(*r)[1:])]
        elif re.match(r'^<h>Canticum', q): L = block(*r); out.append([L[0]] + gloria(L[1:]))
        elif re.match(r'^<h>Oratio', q):
            Q = memoriae(D, h, orat(D, h, block(*r))); out.append(([] if not preces(D, t, h) else O.PRECES) + [head('Oratio')] + DV + [OREMUS] + Q[0]); out += Q[1:]; out.append([head('Conclusio', 'Conclusion')] + fin(D, h))
        elif re.match(r'^<h>Conclusio', q): continue
        else: out.append(block(*r))
    return out
def little(D, h):
    R_ = D.rows(h); out = [deus_row(D, h)]
    for r in R_[1:]:
        if re.match(r'^<h>Hymnus', r[0]): out.append([head('Hymnus')] + hymn(trim(block(*r)[1:])))
    i = find(R_, '^<h>Psalmi'); j = find(R_, r'^<h>(Capitulum|Versus)'); return out + psalm_rows(R_, i, j, head('Psalmi')) + end(D, R_, j, h, D.t)
def vespers(D):
    R_ = D.rows('Vespera'); i = find(R_, '^<h>Psalmi'); j = find(R_, r'^<h>(Capitulum|Canticum|Versus)'); return [deus_row(D, 'Vespera')] + psalm_rows(R_, i, j, head('Psalmi')) + end(D, R_, j, 'Vespera', D.tv)
def prime(D):
    R_ = D.rows('Prima'); out = [deus_row(D, 'Prima')]; ty = typ(D, D.t)
    for r in R_[1:]:
        if re.match(r'^<h>Hymnus', r[0]): out.append([head('Hymnus')] + hymn(trim(block(*r)[1:])))
    i = find(R_, '^<h>Psalmi'); j = find(R_, r'^<h>(Capitulum|Versus)'); out += psalm_rows(R_, i, j, head('Psalmi')); r = R_[j]
    if r[0].startswith('<h>Capitulum'):
        out.append([head('Capitulum')] + O.PRIMCAP[ty] + [DG]); L = block(*r); v = next((x for x in L if re.match(r'^<r>℣\.</r> Qui ', x[0])), (V + 'Qui sedes ad déxteram Patris.', V + 'Who sittest at the right hand of the Father.'))
        v = tuple(re.sub(r',? allelúia, allelúia\.?$|,? alleluia, alleluia\.?$|,? alle[a-zú]+\.?$', '.', x) for x in v)
        if not (-14 <= D.fe <= -4 and (ty == 'fer' or 'Dominica' in D.t)): out.append([head('Responsorium')] + O.iesu(v[0].replace(V, ''), v[1].replace(V, ''), alleluia2(D, D.t)))
        out.append([head('Versiculus')] + (O.al2(O.EXS) if pasch(D) else O.EXS))
    else: out.append([head('Versiculus')] + trim(block(*r)[1:]))
    out.append([head('Confiteor', 'I Confess')] + O.confiteor('Prima')); o = 'fer' if ty == 'fer' else 'fest'
    own = R_[find(R_, '^<h>Oratio')]; out.append([head('Oratio')] + DV + [OREMUS] + (trim(orat(D, 'Prima', block(*own))) if 0 <= D.fe <= 2 else O.PRIMOR[o]) + DV + BENED); return out + pretiosa(D, R_)
def pretiosa(D, R_):
    M = mart(D); out = [M] if M else []; q = R_[find(R_, r'^<h>Regula')]; L = [x for x in block(*q)]; ev = any(re.search(r'Divínum auxílium', x[0]) for x in L)
    out.append(O.SANCTA)
    if not evang(D): out.append([head('Lectio de Regula', 'Reading of the Rule'), O.IUBE, ('<r>Benedictio.</r> ' + O.BRE[0], '<r>Blessing.</r> ' + O.BRE[1]), AMEN, O.REGT, (O.REG[D.wd], en_of(O.REG[D.wd]) or next((x[1] for x in L if len(nz(x[0])) > 60), ''))] + O.TU)
    else:
        k = next(i for i, x in enumerate(L) if re.search(r'Amen', x[0])); m = next(i for i, x in enumerate(L) if re.search(r'Tu autem', x[0])); G = [(re.sub(r'^secúndum', 'Secúndum', a), e) for a, e in L[k + 1:m]]
        if not ev: stat['gospel missing at the Pretiosa'] += 1; print('no Gospel', D.d, D.t)
        out.append([head('Lectio de Evangelio', 'Reading of the Gospel'), O.IUBE, ('<r>Benedictio.</r> ' + O.BEV[0], '<r>Blessing.</r> ' + O.BEV[1]), AMEN] + G + O.TU)
    a = next(i for i, x in enumerate(L) if re.search(r'Psalmus 116', x[0])); ps = gloria([x for x in L[a:] if x[0].startswith('§') or 'Psalmus 116' in x[0]] + [('Glória Patri, et Fílio, * et Spirítui Sancto.', ''), ('Sicut erat in princípio, et nunc, et semper, * et in sǽcula sæculórum. Amen.', '')])
    out.append(O.PRETEND); out.append(ps); out.append(O.PRETEND2); return out
def evang(D):   # n. 225
    return typ(D, D.t) == 'fest' or 0 <= D.fe <= 6 or 49 <= D.fe <= 55 or (D.md >= 1225 or D.md == 101) or D.md == 1224 or D.fe in (-46, -3)
def compline(D):
    pt = pasch(D); tv = D.tv; ty = typ(D, tv); R_ = D.rows('Completorium'); out = [O.C1, O.C2 + O.confiteor('Completorium'), [head('Incipit', 'Beginning')] + O.CONV + O.deus(laus(D, 'Completorium'))]
    i = find(R_, '^<h>Psalmi'); j = find(R_, r'^<h>(Capitulum|Versus)'); pr = psalm_rows(R_, i, j, head('Psalmi')); na = NATC(D)
    if na: assert ['4', '90', '133'] == [re.search(r'\d+', x[0])[0] for L in pr for x in L if re.match('<r>Psalmus', x[0])], D.d; A62.ants(pr, na[0])
    out += pr; nd = R_[find(R_, r'^<h>Canticum: Nunc')]; L = block(*nd); bmv = bool(re.search(r'(?i)Mari[æa]e? ?(Virg|Sabb)|B\. ?M\. ?V|Mariæ', tv)) and not Day.ferial(tv)
    if 0 <= D.fe <= 5:
        out.append([head('Versiculus')] + trim(block(*R_[j])[1:]))
    else:
        out.append(O.CCAP); fest = ty == 'fest'
        q = 'al' if alleluia2(D, tv) or (pt and D.fe >= 6) else 'pace' if -43 <= D.fe <= -16 and (fest or 'Dominica' in tv) else 'pass' if -15 <= D.fe <= -4 and (not fest or 'Dominica' in tv) else ''
        out.append(O.manus(q)); hy_ = 'Christe' if -43 <= D.fe <= -4 else 'Iesu' if 6 <= D.fe <= 55 else 'Te'; out.append([head('Hymnus')] + chymn(D, hy_)); out.append([head('Versiculus')] + (O.al2(O.CV) if pt else O.CV))
    A = cant(D, L, bmv); out.append([head('Canticum: Nunc dimittis', 'Canticle: Nunc dimittis')] + A)
    out.append([head('Oratio')] + DV + [OREMUS] + (trim(orat(D, 'Completorium', block(*R_[find(R_, '^<h>Oratio')]))) if 0 <= D.fe <= 2 else [O.VIS, O.PERD, AMEN]) + DV + BENED); out.append([head('Benedictio', 'Blessing')] + O.CEND); out.append(O.salve(pt)); out.append(O.lumen(pt)); return out
def stro(la):
    """a strophe as the site writes it, one line with its verses, and the site's English"""
    x = HOUSE.get(nz(la.replace('/', ' '))); a = '<br> '.join(v.strip() for v in la.split('/')); return a, (clean(x[1]) if x and x[1] else '')
def hymn(L):
    """a hymn of the November text (a line to a verse) in strophes; the site's checked strophe where it is the same"""
    G, cur = [], []
    for a, e in L + [('', '')]:
        if a.strip(): cur.append((re.sub(r'<[ch]>([^<]*)</[ch]>', r'\1', a).strip(), re.sub(r'<[ch]>([^<]*)</[ch]>', r'\1', e).strip()))
        elif cur: G.append(cur); cur = []
    out = []; DX = lambda t: re.sub(r'almo Spíritu', 'Sancto Spíritu', re.sub(r'^Iesu, tibi sit glória', 'Glória tibi, Dómine', t))
    for g in G:
        if re.match(r'^Iesu, tibi sit glória', i62(g[0][0])): g[:] = [(DX(i62(a)).replace('Qui apparuísti géntibus', 'Qui apparuísti hódie'), e.replace('All honor, laud, and glory be, O Jesu', 'Glory to thee, O Lord')) for a, e in g]
    for k, g in enumerate(G):
        am = [x for x in g if re.match(r'^Amen\.?$', x[0])]; no = [x for x in g if x[0].startswith('<n>') and x[0].endswith('</n>')]; g = [x for x in g if x not in am and x not in no]; out += no
        if g:
            la = ' '.join(x[0] for x in g); f = FIX.get(nz(la)); x = HOUSE.get(nz(la))
            if f: stat['fix'] += 1; out.append((f[0], f[1] if len(f) > 1 and f[1] else (clean(x[1]) if x else '<br> '.join(v[1] for v in g))))
            elif x and '<br>' in x[0]: stat['house'] += 1; out.append(('<br> '.join(v[0] for v in g), clean(x[1]) if x[1] else '<br> '.join(v[1] for v in g)))
            else: stat['own'] += 1; out.append(('<br> '.join(v[0] for v in g), '<br> '.join(v[1] for v in g if v[1])))
        if am: out.append(('Amen.', 'Amen.'))
        if k < len(G) - 1: out.append(('', ''))
    return out
HY = {'Te': ['Te lucis ante términum/Rerum Creátor, póscimus/Ut sólita cleméntia/Sis præsul ad custódiam.', 'Procul recédant sómnia/Et nóctium phantásmata:/Hostémque nostrum cómprime,/Ne polluántur córpora.', 'Præsta, Pater omnípotens,/Per Iesum Christum Dóminum,/Qui tecum in perpétuum/Regnat cum Sancto Spíritu.'],
  'Christe': ['Christe, qui lux es et dies,/Noctis tenébras détegis,/Lucísque lumen créderis,/Lumen beátum prǽdicans.', 'Precámur, sancte Dómine,/Defénde nos in hac nocte:/Sit nobis in te réquies,/Quiétam noctem tríbue.', 'Ne gravis somnus írruat,/Nec hostis nos subrípiat,/Nec caro illi conséntiens/Nos tibi reos státuat.',
    'Oculi somnum cápiant,/Cor ad te semper vígilet:/Déxtera tua prótegat/Fámulos qui te díligunt.', 'Defénsor noster, áspice,/Insidiántes réprime,/Gubérna tuos fámulos,/Quos sánguine mercátus es.', 'Meménto nostri, Dómine,/In gravi isto córpore:/Qui es defénsor ánimæ,/Adésto nobis, Dómine.', 'Præsta, Pater omnípotens,/Per Iesum Christum Dóminum,/Qui tecum in perpétuum/Regnat cum Sancto Spíritu.'],
  'Iesu': ['Iesu, nostra redémptio,/Amor et desidérium,/Deus Creátor ómnium,/Homo in fine témporum:', 'Quæ te vicit cleméntia,/Ut ferres nostra crímina,/Crudélem mortem pátiens,/Ut nos a morte tólleres?', 'Inférni claustra pénetrans,/Tuos captívos rédimens,/Victor triúmpho nóbili/Ad dextram Patris résidens:', 'Ipsa te cogat píetas/Ut mala nostra súperes/Parcéndo, et voti cómpotes/Nos tuo vultu sáties.'],
  'pas': ['Quǽsumus, Auctor ómnium,/In hoc pascháli gáudio,/Ab omni mortis ímpetu/Tuum defénde pópulum.', 'Glória tibi, Dómine,/Qui surrexísti a mórtuis,/Cum Patre et Sancto Spíritu/In sempitérna sǽcula.'],
  'asc': ['Tu esto nostrum gáudium,/Qui es futúrus prǽmium:/Sit nostra in te glória/Per cuncta semper sǽcula.', 'Glória tibi, Dómine,/Qui scandis supra sídera,/Cum Patre et Sancto Spíritu/In sempitérna sǽcula.'],
  'pen': ['Dudum sacráta péctora/Tua replésti grátia:/Dimítte nunc peccámina,/Et da quiéta témpora.', 'Sit laus Patri cum Fílio,/Sancto simul Paráclito:/Nobísque mittat Fílius/Charísma Sancti Spíritus.']}
def chymn(D, k):
    S = HY[k] + ([] if k != 'Iesu' else HY['pas' if D.fe < 38 else 'asc' if D.fe < 48 else 'pen']); out = []
    for i, x in enumerate(S): y = stro(x); assert y[1], ('no English', x); out += [y, ('', '')]
    return out[:-1] + [('Amen.', 'Amen.')]
EVI = 'Evígila super nos, ætérne Salvátor, ne nos apprehéndat cállidus tentátor: quia tu factus es nobis sempitérnus adiútor.'
MED = ('Média vita in morte sumus: quem quǽrimus adiutórem nisi te, Dómine, qui pro peccátis nostris iuste irásceris? * Sancte Deus, sancte fortis, sancte et miséricors Salvátor, amáræ morti ne tradas nos.',
       'In the midst of life we are in death: of whom may we seek help but of thee, O Lord, who for our sins art justly angry? * Holy God, holy and strong, holy and merciful Saviour, deliver us not to bitter death.')
MEDV = [(V + 'Ne proícias nos in témpore senectútis; cum defécerit virtus nostra, ne derelínquas nos, Dómine.', V + 'Cast us not off in the time of old age; when our strength shall fail, forsake us not, O Lord.'), (R + 'Sancte Deus, sancte fortis, sancte et miséricors Salvátor, amáræ morti ne tradas nos.', R + 'Holy God, holy and strong, holy and merciful Saviour, deliver us not to bitter death.')]
NCA = [(('Natus est nobis * hódie Salvátor, qui est Christus Dóminus, in civitáte David.', 'Born unto us today * is the Saviour, who is Christ the Lord, in the city of David.'), 'Allelúia. Verbum caro factum est, allelúia: et habitávit in nobis, allelúia, allelúia.'),
       (('Lux de luce * apparuísti, Christe, cui Magi múnera ófferunt, allelúia, allelúia, allelúia.', 'O Christ, Thou Light of Light, * Thou art made manifest, and the wise men have presented unto thee gifts. Alleluia, Alleluia, Alleluia.'), 'Allelúia. Omnes de Saba vénient, allelúia: aurum et thus deferéntes, allelúia, allelúia.')]
def NATC(D):
    """Compline from Christmas to 13 January (pp. 78, 98, 107, 122): its two antiphons every day, on the feasts of the Saints as well, with the psalms of Sunday"""
    return NCA[0] if D.md >= 1225 or D.md <= 104 else NCA[1] if 105 <= D.md <= 113 else None
def cant(D, L, bmv):
    """the Nunc dimittis with its antiphon by the season (pp. 565-568); our Lady's feasts keep their own"""
    c = [x for x in L if x[0].startswith('§') or re.match(r'^<r>(Canticum|Luc)', x[0])] + [('Glória Patri, et Fílio, * et Spirítui Sancto.', 'Glory be to the Father, and to the Son, * and to the Holy Ghost.'), ('Sicut erat in princípio, et nunc, et semper, * et in sǽcula sæculórum. Amen.', 'As it was in the beginning, is now, and ever shall be, * world without end. Amen.')]
    A = [x for x in L if re.match(r'^<r>Ant', x[0])]; own = A[-1] if A else None; ant = lambda x: ('<r>Ant.</r> ' + x[0], '<r>Ant.</r> ' + x[1])
    E1 = lambda la: (la, en_of(la) or '')
    if NATC(D): x = NATC(D); a = E1(x[1]); a[1] or SHOW.setdefault('no English: ' + a[0][:40], []).append(str(D.d)); return [ant(a)] + c + [ant(a)]
    if 0 <= D.fe <= 5 and own: a = own; return [a] + c + [a]
    if bmv and own and 'Salva nos' not in own[0] and not re.search('Evígila|Média vita|Rex glorióse|Resurréxit|Ascéndens|Paráclitus', own[0]): return [own] + c + [own]
    if bmv: SHOW.setdefault('our Lady without her own antiphon', []).append(str(D.d))
    if D.fe == -1: a = E1('Véspere autem sábbati')
    if -43 <= D.fe <= -30: a = ('Evígila super nos, ætérne Salvátor, ne nos apprehéndat cállidus tentátor: quia tu factus es nobis sempitérnus adiútor.', 'Watch over us, eternal Saviour, lest the crafty tempter seize us: for thou hast been made for us an everlasting helper.')
    elif -29 <= D.fe <= -16: return [ant(MED)] + c + [ant(MED)] + MEDV
    elif -15 <= D.fe <= -4: a = E1('O Rex glorióse inter sanctos tuos, qui semper es laudábilis et tamen ineffábilis: tu in nobis es, Dómine, et nomen sanctum tuum invocátum est super nos: ne derelínquas nos, Deus noster: ut in die iudícii nos collocáre dignéris inter sanctos et eléctos tuos, Rex benedícte.')
    elif 6 <= D.fe <= 38: a = E1('Allelúia. Resurréxit Dóminus, allelúia: sicut dixit vobis, allelúia, allelúia.')
    elif 39 <= D.fe <= 48: a = E1('Allelúia. Ascéndens Christus in altum, allelúia, captívam duxit captivitátem, allelúia, allelúia.')
    elif 49 <= D.fe <= 55: a = E1('Allelúia. Spíritus Paráclitus, allelúia, docébit vos ómnia, allelúia, allelúia.')
    else: a = E1('Salva nos, Dómine, vigilántes, custódi nos dormiéntes: ut vigilémus cum Christo, et requiescámus in pace.')
    if not a[1]: SHOW.setdefault('no English: ' + a[0][:40], []).append(str(D.d))
    return [ant(a)] + c + [ant(a)]
FERH = {}
def ferial_hours(wd):
    """the antiphon and psalms of Prime, Terce, Sext and None of a weekday of the year, from the week after the second Sunday after the Epiphany or the like"""
    if wd in FERH: return FERH[wd]
    C = json.load(open(BASE + 'common.json', encoding='utf-8')); C = C.get('b', C); d = datetime.date(2027, 6, 13) + datetime.timedelta(wd)
    for k in range(0, 12):
        x = d + datetime.timedelta(7 * k); D = Day(x, json.load(open(BASE + x.strftime('%Y/%m-%d.json'), encoding='utf-8')), C); D.bmv = False
        if Day.ferial(D.t) or wd in (0, 6): break
    out = {}
    for h in ('Prima', 'Tertia', 'Sexta', 'Nona'):
        R_ = D.rows(h); i = find(R_, '^<h>Psalmi'); j = find(R_, r'^<h>(Capitulum|Versus)'); out[h] = psalm_rows(R_, i, j, head('Psalmi'))
    FERH[wd] = out; return out
C54 = None
def mart(D):
    """the Martyrology of the day, as in the Office of 1954 (Martyrologium O.P. 1925)"""
    global C54
    W = os.path.join(ROOT, 'data/office/'); C54 = C54 or json.load(open(W + 'common.json', encoding='utf-8')); p = W + D.d.strftime('%Y/%m-%d.json')
    if not os.path.exists(p): return None
    J = json.load(open(p, encoding='utf-8')); g = lambda i: J['b'].get(i) or C54.get('b', C54).get(i) or ''
    for r in J['h']['Prima']:
        a, e = g(r[0]), g(r[1])
        if re.match(r'^<h>Martyrolog', a):
            A, E = a.split('\n'), e.split('\n'); assert len(A) == len(E), D.d
            return [(re.sub(r' ⟨\w+⟩', '', x), re.sub(r' ⟨\w+⟩', '', y)) for x, y in zip(A, E) if not re.match(r'^⟦\w*⟧<n>.*⟨\w+⟩</n>$', x)]
    return None
def raw(D):
    """the last three days of Holy Week and All Souls: as the November text has them, line by line with the page"""
    H = {}
    for h in D.D['h']:
        out = []
        for r in D.rows(h):
            L = block(*r)
            if re.match(r'^<h>Hymnus', r[0]): L = [L[0]] + hymn(trim(L[1:]))
            out.append(gloria([x for x in L if not re.match(r'^<n>(The|All|In the absence|On a Double|Given by|After the)', x[0])]))
        H[h] = out
    return H
# ---- the lessons of Scripture that have no English in the November text: the Douay-Rheims (bible/en), by the words of the Vulgate (bible/la)
VG = []
def douay(la):
    if not VG:
        W_, V_, ix = [], [], collections.defaultdict(list)
        for g in sorted(glob.glob(os.path.join(ROOT, 'bible/la/*.txt'))):
            E_ = {}
            for l in open(g.replace('/la/', '/en/'), encoding='utf-8'): q = l.rstrip('\n').split('\t'); len(q) > 2 and E_.setdefault((q[0], q[1]), q[2])
            for l in open(g, encoding='utf-8'):
                q = l.rstrip('\n').split('\t')
                if len(q) < 3: continue
                V_.append((os.path.basename(g)[:-4], q[0], q[1], E_.get((q[0], q[1]), '')))
                for w in re.findall(r'[^\W\d_]+', q[2]): W_.append((nz(i62(w)), len(V_) - 1))
        for i in range(len(W_) - 2): ix[(W_[i][0], W_[i + 1][0], W_[i + 2][0])].append(i)
        VG.extend([W_, V_, ix])
    W_, V_, ix = VG; g = [nz(w) for w in re.findall(r'[^\W\d_]+', la)]; g = [x for x in g if x]
    if len(g) < 8: return None
    c = collections.Counter((i - k) // 5 for k in range(len(g) - 2) for i in ix.get((g[k], g[k + 1], g[k + 2]), ())[:60])
    if not c: return None
    q = c.most_common(1)[0][0]; hits = [i for k in range(len(g) - 2) for i in ix.get((g[k], g[k + 1], g[k + 2]), ()) if abs((i - k) // 5 - q) <= 4]
    if len(hits) < .45 * len(g): return None
    a, b = W_[min(hits)][1], W_[max(hits) + 2][1]; vs = [v for v in range(a, b + 1) if sum(1 for i in hits if W_[i][1] == v or W_[i + 2][1] == v) >= 1]
    first = next(i for i, x in enumerate(W_) if x[1] == a) if 0 else min(hits)
    cut = [W_[min(hits)][1] == W_[min(hits) - 1][1], W_[max(hits) + 2][1] == W_[min(len(W_) - 1, max(hits) + 3)][1]]   # begins or ends within a verse
    return ' '.join(V_[v][3] for v in vs).strip(), '%s %s:%s-%s' % (V_[a][0], V_[a][1], V_[a][2], V_[b][2]), cut
# ---- writing
def main():
    C = json.load(open(BASE + 'common.json', encoding='utf-8')); C = C.get('b', C); T = {}; use = collections.Counter(); days = {}; ps = {'la': set(), 'en': set()}; TI = {'S. Pii X Papæ Confessoris ~ III. classis': 'S. Pii X Papæ et Confessoris ~ III classis', 'Domini Nostri Jesu Christi Regis ~ I. classis': 'Domini nostri Iesu Christi Regis ~ I classis', 'Feria IV Cinerum ~ III. classis': 'Feria quarta cinerum ~ I classis', 'Feria IV Cinerum ~ I. classis': 'Feria quarta cinerum ~ I classis'}
    Pn = {}
    for f in glob.glob(BASE + 'psalter/[0-9][0-9].json') + glob.glob(os.path.join(ROOT, 'data/office/psalter/[0-9][0-9].json')): Pn.update(json.load(open(f, encoding='utf-8')))   # (the psalter of 1954, compared with its book, over that of November)
    only = [x for x in sys.argv[2:] if re.match(r'\d{4}-', x)]
    for f in sorted(glob.glob(BASE + '202*/*.json')):
        ds = f[-15:-5].replace('/', '-')
        if only and ds not in only: continue
        D = Day(datetime.date.fromisoformat(ds), json.load(open(f, encoding='utf-8')), C); D.bmv = bool(re.search('Mariæ', D.t)) and not re.search('Dominica|Famíli|Famili', D.t)
        H = A62.after(D, A62.apply(D, hours(D))); o = {'t': [TT_(title(D.t, TI, D.d))], 'tv': [TT_(title(D.tv, TI, D.d, 1))], 'src': 'o62', 'h': {}, 'b': {}}
        for h in ('Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Completorium'):
            rows = []
            for L in H[h]:
                if not L: continue
                L = [(x[0], x[1]) if not (x[0] and (not (x[1] or '').strip() or LAT.search(re.sub('<[^>]*>', '', x[1] or ''))) and nz(x[0]) and not x[0].startswith(('<h>', '§')) and not (L[0][0] or '').startswith('<h>Martyrolog')) and not (x[0] and x[1] and nz(x[0]) == nz(x[1]) and len(nz(x[0])) > 9 and not x[0].startswith(('<h>', '§')) and re.match(r'^(<r>)?[A-ZÍ]', x[0])) else (x[0], other_en(x[0], ds)) for x in L]
                L = [HEADS(POST(i62(x[0])), POST_EN(x[1] or '')) for x in L]; la = '\n'.join(x[0] for x in L); en = '\n'.join(x[1] for x in L); r = []
                for lg, t in (('la', la), ('en', en)):
                    ps[lg] |= set(re.findall(r'^§([\w.]+)', t, re.M)); k = hashlib.md5(t.encode()).hexdigest()[:10]; assert T.setdefault(k, t) == t; r.append(k); o['b'][k] = 1
                rows.append(r)
            o['h'][h] = rows
        for k in o['b']: use[k] += 1
        days[ds] = o
    os.makedirs(OUT + '/psalter', exist_ok=True); com = {k: T[k] for k in T if use[k] > 40}
    for ds, o in days.items():
        o['b'] = {k: T[k] for k in o['b'] if k not in com}; p = '%s/%s/%s.json' % (OUT, ds[:4], ds[5:]); os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(com, open(OUT + '/common.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); S = {}
    for lg in ps:
        for k in ps[lg]: S.setdefault(k[:2], {})[k] = PS_(NOTES.sub(' ', i62(Pn[k]))) if lg == 'la' else NOTES.sub(' ', Pn[k])
    for k in S: json.dump(S[k], open('%s/psalter/%s.json' % (OUT, k), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    json.dump(sorted(S), open(OUT + '/psalter/index.json', 'w')); json.dump({'from': min(days), 'to': max(days)}, open(OUT + '/range.json', 'w'))
    print(len(days), 'days', dict(stat)); print({k: (len(v), v[:4]) for k, v in SHOW.items()})
REF_EN = [(r'\bIdem\b', 'The same'), (r'\b[Ss]erm(\.|o\b)', 'Sermon'), (r'\b[Ll]ib(\.|er\b)', 'Book'), (r'\b[Hh]om(\.|il[ií]a\b)', 'Homily'), (r'\b[Tt]ract(\.|atus\b)', 'Tract'), (r'\b[Oo]rat(\.|io\b)', 'Oration'), (r'\b[Ee]pist(\.|ola\b)', 'Letter'), (r'\b[Bb]reve\b', 'Brief'), (r'\b[Cc]omm(\.|ent\.|entar\.)', 'Commentary'),
    (r'\bpost (medium|med\.)', 'after the middle'), (r'\bpost (initium|init\.)', 'after the beginning'), (r'\bcirca (medium|med\.)', 'about the middle'), (r'\bcirca (initium|init\.)', 'about the beginning'), (r'\bprope finem', 'near the end'), (r'\bante (medium|med\.)', 'before the middle'), (r'\bin (cap\.|c\.)', 'on chapter'), (r'\b(cap\.|c\.)', 'chapter'), (r'\bde Nativ(\.|itate) Domini', 'on the Nativity of the Lord'), (r'\bin Nativitate Domini', 'on the Nativity of the Lord'), (r'\bde Sanct(\.|is)', 'on the Saints'), (r'\bin Append\.', 'in the Appendix'), (r'\bet apud Gloss\. ord\.', 'and in the Ordinary Gloss'),
    (r'\bsuper Missus est', 'on “Missus est”'), (r'\bsuper Cantica', 'on the Canticle'), (r'\bin Evang(\.|elia)', 'on the Gospels'), (r'\bin Ioan(n?\.|nem)', 'on John'), (r'\bin Luc(\.|am)|\bLuc(\.|æ)', 'of Luke'), (r'\bMatth(\.|æi)', 'of Matthew'), (r'\bMarc(\.|i)', 'of Mark'), (r'\biunii\b', 'June'), (r'\balias\b', 'otherwise'), (r'\bin sancta Lumina\b', 'on the holy Lights'), (r'\bde Epiphania\b', 'on the Epiphany'), (r'\bde S\. Stéphano|\bde S\. Stephano', 'on Saint Stephen'), (r'\bin ', 'on '), (r'\bde ', 'on ')]
def ref_en(a):
    """the place of a lesson (Serm. 9 de Sanct.) in English"""
    t = a
    for x, y in REF_EN: t = re.sub(x, y, t)
    return t
EN62 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'en62.json'), encoding='utf-8')) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'en62.json')) else {}   # read/fill_en.py
def fold_(t): import unicodedata; return ''.join(c for c in unicodedata.normalize('NFD', t.lower().replace('æ', 'ae').replace('œ', 'oe').replace('ǽ', 'ae')) if not unicodedata.combining(c)).replace('j', 'i')
LAT = re.compile(r'(?<!\w)[a-zæœ]*[áéíóúǽý][a-zæœáéíóúǽ]*')   # a word of the Latin in the English
def other_en(a, ds):
    e = A62.hand62.EN.get(nz(a)[:40])
    if e: return e
    if not a.startswith('§') and not re.match(r'^<[rn]>[^<]*</[rn]>$', a):
        e = A62.en54.of(a) or A62.en54.of(POST(i62(a)))
        if e: m = re.match(r'^(?:<r>[^<]*</r> ?)?(?:\* )?', a); stat['English by the line'] += 1; return m[0] + (e if ' * ' not in e or ' * ' in a else e.replace(' * ', ' '))
    b = re.sub(r'<r>.*?</r>|<n>.*?</n>', '', a); k = re.sub('[^a-z]', '', fold_(b))
    if k in EN62: m = re.match(r'^(?:<r>[^<]*</r>( \*)? ?|\* )?', a); stat['English of the site'] += 1; return m[0].replace('Benedictio.', 'Blessing.') + EN62[k]
    e = title_en(a)
    if e: return e
    if a.startswith('<r>') and a.endswith('</r>') and re.search(r'\d|Sanct|Domini|Append|cap\.|Glos', a): return ref_en(a)
    if len(a) > 60 and not a.startswith('<'):
        d = douay(a)
        if d and d[0]:
            if any(d[2]): SHOW.setdefault('Douay by whole verses, the lesson begins or ends within one: %s | %s' % (d[1], a[:60]), []).append(ds)
            stat['Douay'] += 1; return d[0]
    SHOW.setdefault('no English: ' + a[:70], []).append(ds); return ''
def title(t, TI, d, vesp=0):
    """the name of the day as the book writes it: the feasts from its calendar, the days of the Time from its headings"""
    if t in TI: return TI[t]
    if not re.match('Feria|Sabbat|Dominica|Di[eé]|Sanctæ? Mari|Sanctissimi N|Sanctæ Fam|In Epiph|In Nativitate D|Sacrat|Festum|In Asc|In Vigilia Asc', t):
        ds = [d, d + datetime.timedelta(1)] if vesp else [d]; sc = lambda q: len(words(CAL.get(q.month * 100 + q.day, ('', '', []))[1]) & words(t)) - .1 * len(words(CAL.get(q.month * 100 + q.day, ('', '', []))[1]) - words(t))
        for q in sorted(ds, key=sc, reverse=True) + ([d - datetime.timedelta(k) for k in range(1, 15)] if 'Annunt' in t else []):
            c = CAL.get(q.month * 100 + q.day)
            if c and c[0] != 'm' and words(c[1]) & words(t): return re.sub(r'\bB\. Mari', 'Beatæ Mari', re.sub(r'\bB\. (Mariæ) V\.', r'B. \1 Virginis', full(c[1]))) + ' ~ %s classis' % {'1': 'I', '2': 'II', '3': 'III'}[c[0]]
        SHOW.setdefault('a feast not in the calendar: ' + t, []).append(str(d))
    t, _, c = t.partition('~'); m = re.search(r'(I+|IV)\.? classis', c); t = re.sub(r'\s+', ' ', t).strip(); FE = {'II': 'secunda', 'III': 'tertia', 'IV': 'quarta', 'V': 'quinta', 'VI': 'sexta'}
    n = re.sub(r'(?i)^Feria (II|III|IV|V|VI|secunda|tertia|quarta|quinta|sexta)\b', lambda x: 'Feria ' + FE.get(x[1].upper(), x[1].lower()), t)
    if re.match('Feria|Sabbato|Dominica|Die ', n):
        n = re.sub(r'\b(Post|Et Ultima|Hebdomadam|Octavam)\b', lambda x: x[1].lower(), n).replace('et Ultima', 'et ultima'); n = re.sub(r',? ([IV]+)\.? (Augusti|Septembris|Octobris|Novembris)', lambda x: ', %s %s' % (x[1], x[2].lower()), n)
    return i62(TI.get(t, n)) + (' ~ %s classis' % m[1] if m else '')
A62.B = sys.modules[__name__]
main()
