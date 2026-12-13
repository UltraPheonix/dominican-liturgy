#!/usr/bin/env python3
"""Build the 1954 Office days from the Breviarium S.O.P. 1924 (Theissling) on the days where the site's data keep another
Office than 1954 (tools/office/diff54.json), with js/orank.js placing the Offices.

What a day is made of (Brev. 1924, Rubricae generales § XII.6, pp. [22]-[23]): on Semiduplex, Duplex and Totum Duplex
(communis) feasts the psalms with their antiphons, the Matins versicles of the Psalter and the I-Nocturn lessons with their
responsories are of the occurring feria; the feast (Proper or Common) gives the invitatory, hymns, the II- and III-Nocturn
lessons and responsories, the chapters, the Benedictus and Magnificat antiphons, the short responsories of Terce, Sext and
None and the prayer.

Sources of each piece, in this order:
  1. tools/office/b24/fix/*.json   - read by eye on the 1924 page (cited); shown as checked
  2. the site's current data (Divinum Officium, 1962) - the ferial psalter rows, the Scripture lessons of the day; the ordinary
  3. nothing: "in præparatione" (Joseph's rule for unchecked text, tools/handoff/state/office.md)

Output: data/office/YYYY/MM-DD.json in the same format as now (rows of [la, en] block ids, 'p' priest variants), plus
  'k': {la block id: "Brev. S.O.P. 1924, p. ..."}  - pieces read on the 1924 page
  'src': 'b24'                                     - the day was rebuilt from the 1924 Breviary
Idempotent: the DO original of every day touched is kept in tools/office/b24/orig/ and the build always starts from it.

python3 tools/office/b24/build54.py [--only YYYY-MM-DD ...] [--dry]
"""
import json, os, re, sys, glob, hashlib, subprocess, shutil, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
DATA = os.path.join(REPO, 'data', 'office')
ORIG = os.path.join(HERE, 'orig')
COMMON = json.load(open(os.path.join(DATA, 'common.json'), encoding='utf-8'))

def hid(s, n=10):
    return hashlib.blake2b(s.encode('utf-8'), digest_size=8).hexdigest()[:n]

# ------------------------------------------------------------------ sources
def load_fix():
    F = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'fix', '*.json'))):
        for k, v in json.load(open(f, encoding='utf-8')).items():
            if k.startswith('_'): continue
            F[k] = v
    return F
FIX = load_fix()
PS = FIX['benedictiones'] if 'benedictiones' in FIX else None

def engine(years):
    out = {}
    for y in years:
        r = subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), str(y)], capture_output=True, text=True, check=True, cwd=REPO)
        for d in json.loads(r.stdout): out[d['date']] = d
    return out

def day_path(date):
    return os.path.join(DATA, date[:4], date[5:] + '.json')

def orig(date):
    """the Divinum Officium day as it was before any 1924 rebuild"""
    p = os.path.join(ORIG, date[:4], date[5:] + '.json')
    if os.path.exists(p): return json.load(open(p, encoding='utf-8'))
    src = day_path(date)
    if not os.path.exists(src): return None
    d = json.load(open(src, encoding='utf-8'))
    if d.get('src') == 'b24' or d.get('vsrc') == 'b24': raise SystemExit('no original kept for ' + date)
    return d

def keep_orig(date):
    p = os.path.join(ORIG, date[:4], date[5:] + '.json')
    if not os.path.exists(p):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        shutil.copy(day_path(date), p)

def text(day, i):
    if i in day['b']: return day['b'][i]
    return COMMON.get(i, '')

# ------------------------------------------------------------------ the ferial psalter rows (from the DO data)
def is_ferial_psalter(day):
    m = day['h'].get('Matutinum', [])
    if len(m) < 12: return False
    t3 = text(day, m[3][0])
    if '<r>Ad Nocturnum</r>' not in t3: return False
    return all('<r>Psalmus' in text(day, m[i][0]) or 'Canticum' in text(day, m[i][0]) for i in range(3, 12))

REFCACHE = {}
def ferial_ref(date, eng):
    """a DO day of the same weekday 'per annum' (after Pentecost / after Epiphany) whose Hours keep the psalter of the feria:
    Matins and Hours' antiphons 'ut per Annum' and Lauds 'de I Loco' (§ XII.6, p. [22])"""
    d = datetime.date.fromisoformat(date); w = d.weekday()
    if w in REFCACHE: return REFCACHE[w]
    for f in sorted(glob.glob(os.path.join(ORIG, '20*', '*.json')) + glob.glob(os.path.join(DATA, '20*', '*.json'))):
        ds = f[-15:-11] + '-' + f[-10:-5]
        try: dd = datetime.date.fromisoformat(ds)
        except ValueError: continue
        if dd.weekday() != w: continue
        e = eng.get(ds)
        if not e or e.get('season') != 'pent' or not (6 <= dd.month <= 11): continue
        day = json.load(open(f, encoding='utf-8'))
        if day.get('src') == 'b24' or day.get('vsrc') == 'b24': continue
        t = (day.get('t') or [''])[0]
        if not re.match(r'(Feria|Sabbato)', t): continue
        if not is_ferial_psalter(day): continue
        REFCACHE[w] = (ds, day)
        return REFCACHE[w]
    raise SystemExit('no ferial reference for weekday %d' % w)

# ------------------------------------------------------------------ rendering
def acc_initial(s):
    return '<c>%s</c>%s' % (s[0], s[1:]) if s else s

def names(s, nm):
    for k, v in nm.items(): s = s.replace('{%s}' % k, v)
    return s

def resp_lines(r):
    """'R. A * B. V. C. — D. — Glória. — E.' as printed -> office lines"""
    r = r.strip()
    m = re.match(r'R\.\s*(.*?)\s+V\.\s+(.*)$', r)
    if not m: return '<r>℟.</r> ' + r[2:].strip()
    body, rest = m.group(1), m.group(2)
    parts = [p.strip() for p in re.split(r'\s+—\s+', rest)]
    out = ['<r>℟.</r> ' + body, '<r>℣.</r> ' + parts[0]]
    for p in parts[1:]:
        if p.startswith('Glória'): out.append('<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto.')
        else: out.append('<r>℟.</r> ' + p)
    return '\n'.join(out)

def rbr_lines(r):
    """short responsory 'R. A * B. A. V. C. B. Glória. A.'"""
    m = re.match(r'R\.\s*(.*?)\s*\*\s*(.*?)\.\s+(.*?)\.\s+V\.\s+(.*?)\.\s+(.*?)\.\s+Glória\.\s+(.*?)\.$', r.strip())
    if not m: return '<r>℟.br.</r> ' + r[2:].strip()
    a, b, a2, v, b2, a3 = m.groups()
    return '\n'.join(['<r>℟.br.</r> %s * %s.' % (a, b), '<r>℟.</r> %s * %s.' % (a, b), '<r>℣.</r> %s.' % v, '<r>℟.</r> %s.' % b,
                      '<r>℣.</r> Glória Patri, et Fílio, * et Spirítui Sancto.', '<r>℟.</r> %s * %s.' % (a, b)])

def hymn_lines(h):
    st = h.split('//'); out = []
    for i, s in enumerate(st):
        ls = s.split('/')
        if i == 0: ls[0] = acc_initial(ls[0])
        else: ls[0] = '<h>%s</h>%s' % (ls[0][0], ls[0][1:])
        out.append('\n'.join(ls))
    return '\n\n'.join(out)

def vr(v):
    return '<r>℣.</r> %s\n<r>℟.</r> %s' % (v[0], v[1])

# ------------------------------------------------------------------ the feast's pieces (Proper over Common)
class Feast:
    def __init__(self, key, eng):
        self.key = key; self.P = FIX[key]; self.eng = eng
        cn = self.P['common']; self.C = FIX.get('commune_' + cn.split('_')[0]) or {}
        allc = {}
        for f in glob.glob(os.path.join(HERE, 'fix', 'commune_*.json')):
            allc.update({k: v for k, v in json.load(open(f, encoding='utf-8')).items() if not k.startswith('_')})
        self.chain = []
        c = cn
        while c:
            self.chain.append(allc[c]); c = allc[c].get('inherit')
        self.nm = self.P.get('names', {})
        self.cite = {}
    def get(self, part, k):
        """the piece and its page: Proper first, then the Common chain"""
        pp = self.P.get(part, {}) if isinstance(self.P.get(part), dict) else {}
        if k in pp: return pp[k], 'Brev. S.O.P. 1924, ' + self.P['pages']
        for c in self.chain:
            sec = c.get(part, {})
            if k in sec:
                v = sec[k]
                if isinstance(v, str) and v in ('v1', 'laud', 'mat'):   # 'ut in j Vesperis' etc.
                    return self.get(v, k)
                return v, 'Brev. S.O.P. 1924, Commune, ' + (sec.get('page') or c.get('pages', ''))
        return None, None

# ------------------------------------------------------------------ the day
class Day:
    def __init__(self, date, base):
        self.date = date; self.base = base
        self.b = {}; self.k = {}; self.h = {}; self.p = {}
    def blk(self, la, en=None, cite=None):
        i = hid(la); self.b[i] = la
        if cite: self.k[i] = cite
        if en is None: return [i, i]
        j = hid(en); self.b[j] = en; return [i, j]
    def same(self, src_day, row):
        """a row of another DO day: carry its blocks"""
        for i in row:
            if i in src_day['b']: self.b[i] = src_day['b'][i]
        return list(row)

def lesson_block(n, ben, body, resp, head=None):
    body = body.replace(' * ', ' ')     # the Paschal division mark of the Proper's lessons
    s = '<r>℣.</r> Jube, domne, benedícere.\n<r>Benedictio.</r> %s\n<r>℟.</r> Amen.\n\n<h>Lectio %d</h>\n' % (ben, n)
    if head: s += head + '\n'
    s += acc_initial(body) + '\n<r>℣.</r> Tu autem, Dómine, miserére nostri.\n<r>℟.</r> Deo grátias.'
    if resp: s += '\n\n' + resp
    return s

def split_do_lesson(t):
    """a DO lesson block -> (lesson text from the heading to 'Deo gratias', responsory)"""
    m = re.search(r'<h>Lectio \d+</h>\n(.*?)(\n\n<r>℟\.</r> .*)?$', t, re.S)
    if not m: return None, None
    les = m.group(1); resp = (m.group(2) or '').strip()
    resp = re.split(r'\n\n<r>Te Deum</r>', resp)[0]
    les = re.sub(r'\n<r>℣\.</r> Tu autem.*$', '', les, flags=re.S)
    return les, resp

TE_DEUM = None
def te_deum():
    global TE_DEUM
    if TE_DEUM: return TE_DEUM
    for f in sorted(glob.glob(os.path.join(DATA, '2027', '*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        for rows in d['h'].values():
            for la, en in rows:
                t = text(d, la)
                if '<r>Te Deum</r>' in t:
                    TE_DEUM = t[t.index('<r>Te Deum</r>'):]
                    return TE_DEUM
    return ''

def build_feast_day(date, e, F, eng, ref):
    """Matins to None of a 9-lesson feast outside Paschaltide (§ XII.6)"""
    O = orig(date); rd, R = ref
    D = Day(date, O); nm = F.nm
    w = datetime.date.fromisoformat(date).weekday(); wk = str((w + 1) % 7)
    V = FIX['versus'][wk]; vpage = 'Brev. S.O.P. 1924, Psalterium, ' + V['page']
    B = FIX['benedictiones']; bpage = 'Brev. S.O.P. 1924, ' + B['page']
    get = F.get
    M = []
    rm = R['h']['Matutinum']
    M.append(D.same(R, rm[0]))                                  # Incipit
    inv, c = get('mat', 'inv'); inv = names(inv, nm)
    full = inv.replace(' * ', ' ').replace('*', ''); half = inv.split('*')[1].strip()
    half = half[0].upper() + half[1:]
    tmpl = text(R, rm[1][0]).split('\n')
    a0 = re.sub(r'^<r>Ant\.</r> ', '', tmpl[1]); h0 = a0.split('* ')[1] if '* ' in a0 else a0
    inv_t = '\n'.join(l.replace(a0, inv).replace('<r>Ant.</r> ' + h0, '<r>Ant.</r> ' + half) for l in tmpl)
    M.append(D.blk(inv_t, cite=c))
    # Iste Confessor: the first form everywhere (Joseph 3 Dec 13:31). PENDING: the second form for a Confessor's Office that
    # is not his dies natalis (Brev. 1924 p. 75*) - the book does not say which feasts those are.
    hy, c = get('v1', 'hymn')
    M.append(D.blk('<h>Hymnus</h>\n' + hymn_lines(hy), cite=c))
    # the nine psalms of the feria in three nocturns, with the Psalter's versicles (§ XII.6)
    ps = [text(R, rm[i][0]) for i in range(3, 12)]
    ps[0] = re.sub(r'^<h>Psalmi cum lectionibus</h>\n<r>Ad Nocturnum</r>\n', '', ps[0])
    pater = D.same(R, rm[13])
    # the nine lessons (§ XII.5-6 pp. [22]-[23]; § VII-VIII pp. [19]-[20])
    LS = lessons9(date, e, F, O)
    for n in range(3):
        hd = '<h>Psalmi cum lectionibus</h>\n' if n == 0 else ''
        for j in range(3):
            t = ps[3 * n + j]
            if j == 0: t = hd + '<r>Nocturnus %s</r>\n' % ['I', 'II', 'III'][n] + t
            M.append(D.blk(t, cite=None) if t != text(R, rm[3 + 3 * n + j][0]) else D.same(R, rm[3 + 3 * n + j]))
        M.append(D.blk(vr(V['v'][n]), cite=vpage))
        M.append(pater)
        for j in range(3):
            ln = 3 * n + j + 1
            hom = LS[ln].get('hom')
            ben = (B['n1'] if n == 0 else B['n2'] if n == 1 else (B['n3'] if hom or n == 2 else B['n3']))[j]
            x = LS[ln]
            if x.get('raw') is not None:
                s = '<r>℣.</r> Jube, domne, benedícere.\n<r>Benedictio.</r> %s\n<r>℟.</r> Amen.\n\n<h>Lectio %d</h>\n%s\n<r>℣.</r> Tu autem, Dómine, miserére nostri.\n<r>℟.</r> Deo grátias.' % (ben, ln, x['raw'])
                if x.get('resp'): s += '\n\n' + x['resp']
            else:
                s = lesson_block(ln, ben, names(x['body'], nm), resp_lines(names(x['r'], nm)) if x.get('r') else '', x.get('head'))
            if ln == 9 and e.get('teDeum'): s += '\n\n' + te_deum()
            M.append(D.blk(s, cite=x.get('cite')))
    # the end of Matins as in the DO data (said apart from Lauds)
    for row in rm[-3:]:
        t = text(R, row[0])
        if t.startswith('<h>Oratio</h>'): M.append(None)   # the prayer of the feast, below
        else: M.append(D.same(R, row))
    D.h['Matutinum'] = M
    return D

ENG = {}
def do_lessons(day):
    out = []
    for la, en in day['h']['Matutinum']:
        t = text(day, la)
        if '<h>Lectio ' in t:
            les, resp = split_do_lesson(t)
            if les: out.append((int(re.search(r'<h>Lectio (\d+)', t).group(1)), les, resp))
    return out

def lessons9(date, e, F, O):
    """lesson n -> {'body','r','head','cite'} (read on the 1924 page) or {'raw','resp'} (the site's current data)"""
    L = {}
    P = F.P
    def common(k):
        for cc in F.chain:
            if k in cc.get('mat', {}): return cc['mat'][k], cc
        return None, None
    feria = re.match(r'(Feria|Sabbato|Hebdomada|In Vigilia)', (O.get('t') or [''])[0])
    scr = [(l, r) for n, l, r in do_lessons(O)][:3] if feria else []
    homily = bool(scr) and bool(re.search(r'Homilía|Evangélii', scr[0][0]))
    if re.match(r'In Vigilia', (O.get('t') or [''])[0]):
        # a vigil's homily is dropped on a nine-lesson Office (§ XXXVII.2, p. [46]); the Scripture of the feria is not in
        # the current data on such a day
        scr, homily = [], False
    # I Nocturn: the feast's own lessons; else the Scripture of the day (§ XII.6); on ferias without Scripture (Lent, Ember
    # days, vigils: their lessons are a homily) the Common's (§ XII.5)
    for j in range(3):
        n = j + 1
        if not P.get('l%d' % n) and not homily and not scr and not P.get('l13_common'):
            # the Scripture of this day is not in the current data (the day keeps another Office there): to be read in the
            # Proprium de Tempore of 1924
            L[n] = {'body': 'Lectio de Scriptura occurrenti in præparatione.', 'r': None, 'cite': None}
            continue
        if P.get('l%d' % n) or homily or P.get('l13_common'):   # l13_common: 'Lectiones ... de Communi' (machine24.py)
            body = P.get('l%d' % n); cite = 'Brev. S.O.P. 1924, ' + P['pages']; cc = None
            if not body:
                body, cc = common('l%d' % n)
                cite = cc and 'Brev. S.O.P. 1924, Commune, ' + cc['mat'].get('page1', cc.get('pages', ''))
            r = P.get('r%d' % n) or common('r%d' % n)[0]
            src = P if P.get('l1') else (cc or {}).get('mat', {})
            head = ('%s\n<r>%s</r>' % (src.get('ev1', ''), src.get('l1ref', ''))) if n == 1 and src.get('ev1') else (('<r>%s</r>' % src['l%dref' % n]) if src.get('l%dref' % n) else None)
            if P.get('head%d' % n): head = P['head%d' % n]
            L[n] = {'body': body or 'Lectio in præparatione.', 'r': r, 'head': head, 'cite': cite if body else None}
        else:
            L[n] = {'raw': scr[j][0], 'resp': scr[j][1]}
    # II Nocturn: the feast's (Proper or Common)
    for n in (4, 5, 6):
        body = P.get('l%d' % n); cite = 'Brev. S.O.P. 1924, ' + P['pages']
        if not body:
            body, cc = common('l%d' % n); cite = cc and 'Brev. S.O.P. 1924, Commune, ' + cc.get('pages', '')
        r = P.get('r%d' % n) or common('r%d' % n)[0]
        L[n] = {'body': body or 'Lectio in præparatione.', 'r': r, 'cite': cite if body else None, 'head': P.get('head%d' % n)}
    # III Nocturn: the homily of a major feria with its responsories (§ VIII.1); a Sunday's homily read in the week (§ VII.2-3);
    # else the Proper's or the Common's homily
    sund = None
    if e.get('resumedSunday'):
        d0 = datetime.date.fromisoformat(date)
        for k in range(1, 7):
            sd = (d0 - datetime.timedelta(days=k))
            if sd.weekday() == 6:
                SO = orig(sd.isoformat())
                ls = [x for x in do_lessons(SO) if x[0] >= 7] if SO else []
                if len(ls) >= 3: sund = [(l, r) for _, l, r in ls[:3]]
                break
    if homily or sund:
        src = scr if homily else sund
        for j in range(3): L[7 + j] = {'raw': src[j][0], 'resp': src[j][1], 'hom': True}
        return L
    hsrc = [FIX_COMMONS[P['noct3']]] if P.get('noct3') in FIX_COMMONS else F.chain
    for j, n in enumerate((7, 8, 9)):
        body = P.get('l%d' % n); cite = 'Brev. S.O.P. 1924, ' + P['pages']; head = None; cc = None
        if not body:
            for c in hsrc:
                if 'l%d' % n in c.get('mat', {}): body = c['mat']['l%d' % n]; cc = c; break
            cite = cc and 'Brev. S.O.P. 1924, Commune, ' + cc['mat'].get('ev', {}).get('page', cc.get('pages', ''))
            if n == 7 and cc:
                ev = cc['mat']['ev']
                head = '%s\n<r>%s</r>\n%s\n\n%s\n<r>%s</r>' % (ev['head'], ev['cap'], acc_initial(ev['text']), ev['hom'], ev['ref'])
        r = P.get('r%d' % n)
        if not r:
            for c in ([cc] if cc else []) + F.chain:
                if 'r%d' % n in c.get('mat', {}): r = c['mat']['r%d' % n]; break
        L[n] = {'body': body or 'Lectio in præparatione.', 'r': r, 'head': head, 'cite': cite if body else None}
    return L

FIX_COMMONS = {}
for f in glob.glob(os.path.join(HERE, 'fix', 'commune_*.json')):
    FIX_COMMONS.update({k: v for k, v in json.load(open(f, encoding='utf-8')).items() if not k.startswith('_')})

CONCL = {
    'Per': 'Per Dóminum nostrum Jesum Christum Fílium tuum: qui tecum vivit et regnat in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum.',
    'Per eúmdem': 'Per eúmdem Dóminum nostrum Jesum Christum Fílium tuum: qui tecum vivit et regnat in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum.',
    'Qui vivis': 'Qui vivis et regnas cum Deo Patre in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum.',
    'Qui tecum': 'Qui tecum vivit et regnat in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum.'}
def conclusion(o):
    """a prayer as printed ('... Per.', '... Per eumdem.', '... Qui vivis.') -> (body, full conclusion)"""
    m = re.search(r'\s*(Per eúmdem|Per eumdem|Per|Qui vivis|Qui tecum)\.?\s*$', o)
    if not m: return o.strip(), ''
    k = m.group(1).replace('eumdem', 'eúmdem')
    return o[:m.start()].strip(), CONCL[k]

def oratio_rows(D, F, e):
    o = F.P.get('oratio')
    c = 'Brev. S.O.P. 1924, ' + F.P['pages']
    if not o:
        o, c = F.get('oratio', 'la')
    o = names(o, F.nm)
    body, concl = conclusion(o)
    lay = '<h>Oratio</h>\n<r>℣.</r> Dómine, exáudi oratiónem meam.\n<r>℟.</r> Et clamor meus ad te véniat.\n<c>O</c>rémus.\n%s' % acc_initial(body)
    if concl: lay += '\n<h>%s</h>%s' % (concl[0], concl[1:])
    lay += '\n<r>℟.</r> Amen.'
    pr = lay.replace('<r>℣.</r> Dómine, exáudi oratiónem meam.\n<r>℟.</r> Et clamor meus ad te véniat.', '<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.')
    en = None
    tr = ORA_EN.get(F.key)
    if tr: en = tr
    a = D.blk(lay, en and en[0], c); b = D.blk(pr, en and en[1], c)
    return a, b

ORA_EN = {}
def load_ora_en():
    """English of the prayer: the Missal's (data/orations.js, St Dominic Missal 1959), the same Collect as the Breviary's"""
    out = subprocess.run(['node', '-e', 'global.window={};require(%r);process.stdout.write(JSON.stringify(window.ORATIONS))' % os.path.join(REPO, 'data', 'orations.js')], capture_output=True, text=True, check=True).stdout
    O = json.loads(out)
    for k, v in O.items():
        en = v.get('or', [None, None])[1]
        if not en: continue
        m = re.search(r'[:;,]?\s*(Through (?:our|the same)|Who livest|Who liveth)', en)
        body, concl = (en[:m.start()].rstrip(' ;:,') + '.', en[m.start():].lstrip(' :;,')) if m else (en, '')
        def mk(v1, r1):
            s = '<h>Prayer</h>\n<r>℣.</r> %s\n<r>℟.</r> %s\n<c>L</c>et us pray.\n<c>%s</c>%s' % (v1, r1, body[0], body[1:])
            if concl: s += '\n<h>%s</h>%s' % (concl[0].upper(), concl[1:])
            return s + '\n<r>℟.</r> Amen.'
        ORA_EN[k] = (mk('O Lord, hear my prayer.', 'And let my cry come unto thee.'), mk('The Lord be with you.', 'And with thy spirit.'))

def cap_block(head, cap, extra, D, cite):
    s = '<h>%s</h>\n<r>%s</r>\n%s\n<r>℟.</r> Deo grátias.' % (head, cap[0], acc_initial(cap[1]))
    if extra: s += '\n\n' + extra
    return D.blk(s, cite=cite)

def lauds(D, F, e, R, orows):
    rl = R['h']['Laudes']; nm = F.nm
    al, c = F.get('mat', 'ante_laudes')
    inc = text(R, rl[0][0]).split('\n')
    al = [names(x, nm) for x in al]
    t = '\n'.join([inc[0], '<r>℣.</r> ' + al[0], '<r>℟.</r> ' + al[1]] + inc[3:])
    L = [D.blk(t, cite=c)]
    for i in range(1, 6): L.append(D.same(R, rl[i]))
    cap, c1 = F.get('laud', 'cap'); hy, c2 = F.get('laud', 'hymn'); v, c3 = F.get('laud', 'V')
    L.append(cap_block('Capitulum Hymnus Versus', cap, '<r>Hymnus</r>\n' + hymn_lines(hy) + '\n\n' + vr(v), D, c1))
    ben, c4 = F.get('laud', 'ben')
    bt = text(R, rl[7][0]).split('\n')
    a_first = bt[1]; a_last = bt[-1]
    bt[1] = '<r>Ant.</r> ' + names(ben, nm); bt[-1] = '<r>Ant.</r> ' + names(ben, nm)
    L.append(D.blk('\n'.join(bt), cite=c4))
    o, _ = with_comms(D, orows[0], e['laudes']['memoriae'], 'laud', D.date, ENG)
    L.append(o)
    L.append(D.same(R, rl[-1]))
    D.h['Laudes'] = L

def feast_comm(key, part, eng_title=None):
    """a feast's commemoration from its own Office: Lauds = Benedictus antiphon + Lauds versicle; I/II Vespers = Magnificat
    antiphon + versicle of those Vespers; with its prayer (§ XXXII-XXXIII, pp. [41]-[43])"""
    if key not in FIX or 'common' not in FIX[key] or FIX[key]['common'] not in FIX_COMMONS: return None
    F = Feast(key, {})
    if part == 'laud': a, c = F.get('laud', 'ben'); v, _ = F.get('laud', 'V')
    else:
        a, c = F.get(part, 'magn'); v, _ = F.get(part, 'V')
        if v in ('v1', None): v, _ = F.get('v1', 'V')
    o = F.P.get('oratio') or (F.get('oratio', 'la')[0])
    if not (a and v and o): return None
    return names(a, F.nm), v, names(o, F.nm), 'Brev. S.O.P. 1924, ' + F.P['pages']

def comm_of(m, part, date, eng):
    """the texts of one commemoration: (title, ant, [V, R], prayer, cite) or (title, None...) when not yet read"""
    t = m.get('title', '')
    k = m.get('key')
    if m.get('kind') in ('praecedentis', 'sequentis') and not k:
        # find the feast's key by its title on the neighbouring day
        for dd in (-1, 0, 1):
            x = eng.get((datetime.date.fromisoformat(date) + datetime.timedelta(days=dd)).isoformat())
            if x and x.get('title') == t: k = x.get('key'); break
    if m.get('kind') == 'feria':
        r = feria_comm(date, part)
        if r: return r
        return 'Feriæ', None, None, None, None
    mk = 'mem:' + t
    gt = genitive(t)
    for kk in ([mk] + (['oct:' + k] if k else [])):
        if kk not in FIX: continue
        M = FIX[kk]; gt = M.get('title', gt)
        if 'common' in M:
            r = feast_comm(kk, part)
            if r: return (gt,) + r
        sec = M.get(part) or M.get('all')
        if sec: return gt, sec['ant'], sec['V'], sec['oratio'], 'Brev. S.O.P. 1924, ' + M['pages']
    if k:
        r = feast_comm(k, part)
        if r: return (gt,) + r
    return gt, None, None, None, None

def feria_comm(date, part):
    """the commemoration of the feria (Advent, Lent, Ember days, vigils): its Benedictus / Magnificat antiphon, versicle and
    prayer, from the site's current data of that feria (Divinum Officium; not yet read on the 1924 page)"""
    O = orig(date)
    if not O or not re.match(r'(Feria|Sabbato|Hebdomada)', (O.get('t') or [''])[0]): return None
    hour = 'Laudes' if part == 'laud' else 'Vespera'
    ant = v = o = None
    for la, en in O['h'][hour]:
        t = text(O, la)
        if t.startswith('<h>Canticum'):
            m = re.search(r'<r>Ant\.</r> (.*)$', t); ant = m and m.group(1).replace('* ', '')
        elif t.startswith('<h>Capitulum'):
            vv = re.findall(r'<r>℣\.</r> (.*)\n<r>℟\.</r> (.*)', t)
            if vv: v = list(vv[-1])
        elif t.startswith('<h>Oratio'):
            m = re.search(r'<c>O</c>rémus\.\n<c>(.)</c>(.*?)\n<h>', t, re.S)
            if m: o = m.group(1) + m.group(2)
    if not (ant and v and o): return None
    return 'Feriæ', ant, v, o, None

def genitive(t):
    t = re.sub(r'^S\. Maria in Sabbato', 'S. Mariæ in Sabbato', t)
    t = re.sub(r'^Festivitas ', 'Festivitatis ', t)
    return t

def with_comms(D, orow, mems, part, date, eng):
    """the prayer of the Hour followed by its commemorations, each with antiphon, versicle and prayer; the conclusion only
    after the first and the last prayer"""
    lay = D.b[orow[0]]
    cs = [comm_of(m, part, date, eng) for m in mems if not (m.get('kind') == 'praecedentis' and part == 'laud')]
    if not cs: return orow, None
    add = []; cites = []
    concl = 'Per Dóminum nostrum Jesum Christum Fílium tuum: qui tecum vivit et regnat in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum.'
    for n, (t, a, v, o, c) in enumerate(cs):
        if not a:
            add.append('<r>Commemoratio %s</r>\n<n>Antiphona, versus et oratio in præparatione.</n>' % t); continue
        body, cc = conclusion(o)
        body = body.rstrip(':;,')
        if not body.endswith(('.', '?', '!')): body += '.'
        s = '<r>Commemoratio %s</r>\n<r>Ant.</r> %s\n<r>℣.</r> %s\n<r>℟.</r> %s\n<c>O</c>rémus.\n%s' % (t, a, v[0], v[1], acc_initial(body))
        if n == len(cs) - 1:
            cc = cc or concl
            s += '\n<h>%s</h>%s\n<r>℟.</r> Amen.' % (cc[0], cc[1:])
        add.append(s); cites.append(c)
    new = lay + '\n\n' + '\n\n'.join(add)
    pr = D.b[D.PRI[orow[0]][0]] + '\n\n' + '\n\n'.join(add)
    a = D.blk(new, None, D.k.get(orow[0])); b = D.blk(pr, None, D.k.get(orow[0]))
    D.PRI[a[0]] = b
    return a, cites

def memoriae(D, mems, hour):
    return []

def little(D, F, e, R, hour, orows, Odate):
    rr = R['h'][hour]
    key = {'Tertia': 'tert', 'Sexta': 'sext', 'Nona': 'non'}[hour]
    cap, c1 = F.get(key, 'cap')
    if cap == 'laud' or cap is None: cap, c1 = F.get('laud', 'cap')
    rb, c2 = F.get(key, 'rbr'); v, c3 = F.get(key, 'V')
    rows = []
    for row in rr:
        t = text(R, row[0])
        if t.startswith('<h>Capitulum'):
            rows.append(cap_block('Capitulum Responsorium Versus', cap, rbr_lines(names(rb, F.nm)) + '\n\n' + vr(v), D, c2))
        elif t.startswith('<h>Oratio</h>'):
            rows.append(orows[0])
        else:
            rows.append(D.same(R, row))
    D.h[hour] = rows

def prime(D, R, O):
    rows = []
    for row in R['h']['Prima']:
        t = text(R, row[0])
        if t.startswith('<h>Martyrologium'):
            mo = [r for r in O['h']['Prima'] if text(O, r[0]).startswith('<h>Martyrologium')]
            rows.append(D.same(O, mo[0]) if mo else D.same(R, row))
        else: rows.append(D.same(R, row))
    D.h['Prima'] = rows

def vespers_feast(D, F, which, R, orows, mems, e):
    """II Vespers (which='v2') or I Vespers a capitulo (which='v1') of a Semiduplex/Duplex feast: the psalms of the feria
    (§ XII.6; § XVI.1 p. [25] 'a Capitulo'), chapter, (I Vespers: responsory, § XVII p. [26]), hymn, versicle, Magnificat"""
    rv = R['h']['Vespera']; nm = F.nm
    V = [D.same(R, rv[i]) for i in range(0, 6)]
    cap, c1 = F.get(which, 'cap')
    if cap == 'v1' or cap is None: cap, c1 = F.get('v1', 'cap')
    hy, _ = F.get(which, 'hymn')
    if hy in ('v1', None): hy, _ = F.get('v1', 'hymn')
    v, _ = F.get(which, 'V')
    if v in ('v1', None): v, _ = F.get('v1', 'V')
    extra = ''
    if which == 'v1':
        r, _ = F.get('v1', 'resp'); extra = resp_lines(names(r, nm)) + '\n\n'
    V.append(cap_block('Capitulum Hymnus Versus', cap, extra + '<r>Hymnus</r>\n' + hymn_lines(hy) + '\n\n' + vr(v), D, c1))
    mg, c4 = F.get(which, 'magn')
    mt = text(R, rv[7][0]).split('\n')
    mt[1] = '<r>Ant.</r> ' + names(mg, nm); mt[-1] = '<r>Ant.</r> ' + names(mg, nm)
    V.append(D.blk('\n'.join(mt), cite=c4))
    o, _ = with_comms(D, orows[0], mems, which, D.date, ENG)
    V.append(o)
    V.append(D.same(R, rv[-1]))
    return V

def priest(D, R, O):
    """priest variants: the prayer and the conclusion (Dominus vobiscum) - by block, as the DO data has them"""
    pm = {}
    for src in (R, O):
        for h, pp in (src.get('p') or {}).items():
            rows = src['h'][h]
            for i, row in (pp.get('i') or {}).items():
                i = int(i)
                if i < len(rows): pm[rows[i][0]] = row
                for x in row:
                    if x in src['b']: D.b[x] = src['b'][x]
    for h, rows in D.h.items():
        ii = {}
        for n, row in enumerate(rows):
            if row[0] in pm: ii[str(n)] = pm[row[0]]
            elif row[0] in D.PRI: ii[str(n)] = D.PRI[row[0]]
        if ii: D.p[h] = {'i': ii}

def title_of(e):
    return '%s ~ %s' % (e['title'], e['rank'])

def build(date, eng, dry=False):
    e = eng[date]
    if not e.get('key') or e['key'] not in FIX or e['cls'] not in ('SD', 'D', 'TD', 'S'): return None
    if e.get('season') == 'pasc': return None
    F = Feast(e['key'], e)
    ref = ferial_ref(date, eng)
    D = build_feast_day(date, e, F, eng, ref)
    O = orig(date); R = ref[1]
    orows = oratio_rows(D, F, e); D.PRI = {orows[0][0]: orows[1]}
    D.h['Matutinum'] = [orows[0] if r is None else r for r in D.h['Matutinum']]
    lauds(D, F, e, R, orows)
    prime(D, R, O)
    for h in ('Tertia', 'Sexta', 'Nona'): little(D, F, e, R, h, orows, O)
    # Vespers: II Vespers when the Vespers of the day are its own; otherwise the DO Vespers stay (another Office)
    v = e['vesperae']
    if v['of'] == 'cur':
        D.h['Vespera'] = vespers_feast(D, F, 'v2', R, orows, v.get('memoriae', []), e); tv = [title_of(e)]
    else:
        D.h['Vespera'] = [D.same(O, r) for r in O['h']['Vespera']]; tv = O.get('tv') or O.get('t')
    D.h['Completorium'] = [D.same(O, r) for r in O['h']['Completorium']]
    priest(D, R, O)
    out = {'t': [title_of(e)], 'tv': tv, 'h': D.h, 'p': D.p, 'b': {}, 'k': D.k, 'src': 'b24'}
    used = set(x for rows in D.h.values() for row in rows for x in row) | set(x for pp in D.p.values() for row in pp['i'].values() for x in row)
    for x in used:
        if x in COMMON: continue
        if x in D.b: out['b'][x] = D.b[x]
        elif x in O['b']: out['b'][x] = O['b'][x]
        elif x in R['b']: out['b'][x] = R['b'][x]
        else: raise SystemExit('%s: block %s has no text' % (date, x))
    out['k'] = {k: v for k, v in D.k.items() if k in used}
    if not dry:
        keep_orig(date)
        json.dump(out, open(day_path(date), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return out

def first_vespers(date, eng, dry=False):
    """the evening before a rebuilt feast whose I Vespers are 'a capitulo' (§ XXXI): the Vespers of this day become the
    feast's I Vespers (the psalms of this day's feria)"""
    e = eng[date]; v = e['vesperae']
    if v['of'] != 'next': return None
    nd = (datetime.date.fromisoformat(date) + datetime.timedelta(days=1)).isoformat()
    n = eng.get(nd)
    if not n or not n.get('key') or n['key'] not in FIX or n['cls'] not in ('SD', 'D', 'TD', 'S') or n.get('season') == 'pasc': return None
    F = Feast(n['key'], n); R = ferial_ref(date, eng)[1]
    cur = json.load(open(day_path(date), encoding='utf-8'))
    O = orig(date)
    D = Day(date, cur)
    orows = oratio_rows(D, F, n); D.PRI = {orows[0][0]: orows[1]}
    D.h['Vespera'] = vespers_feast(D, F, 'v1', R, orows, v.get('memoriae', []), n)
    # carry the new Vespers into the day as it stands (rebuilt or DO)
    cur['h']['Vespera'] = D.h['Vespera']; cur['tv'] = [title_of(n)]
    for x in set(x for row in D.h['Vespera'] for x in row):
        if x in COMMON: continue
        cur['b'][x] = D.b.get(x) or R['b'].get(x) or cur['b'].get(x)
    pv = {}
    for nn, row in enumerate(D.h['Vespera']):
        if row[0] in D.PRI: pv[str(nn)] = D.PRI[row[0]]
        else:
            for src in (R,):
                for i, prow in ((src.get('p') or {}).get('Vespera', {}).get('i') or {}).items():
                    if src['h']['Vespera'][int(i)][0] == row[0]:
                        pv[str(nn)] = prow
                        for x in prow:
                            if x in src['b']: cur['b'][x] = src['b'][x]
    cur.setdefault('p', {})['Vespera'] = {'i': pv}
    for x in set(x for row in pv.values() for x in row):
        if x not in COMMON and x not in cur['b']: cur['b'][x] = D.b.get(x) or R['b'].get(x)
    cur.setdefault('k', {}).update({k: v for k, v in D.k.items()})
    cur['vsrc'] = 'b24'      # only the Vespers rebuilt (the day keeps its other Hours)
    if not dry:
        keep_orig(date)
        json.dump(cur, open(day_path(date), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    return cur

def main():
    args = sys.argv[1:]; dry = '--dry' in args; args = [a for a in args if a != '--dry']
    only = args[args.index('--only') + 1:] if '--only' in args else None
    load_ora_en()
    global ENG
    eng = engine([2026, 2027]); ENG = eng
    diff = json.load(open(os.path.join(REPO, 'tools/office/diff54.json'), encoding='utf-8'))
    dates = only or sorted(diff)
    # restore the originals of the dates to be built (idempotent)
    done = []
    for d in dates:
        p = os.path.join(ORIG, d[:4], d[5:] + '.json')
        if os.path.exists(p): shutil.copy(p, day_path(d))
        prev = (datetime.date.fromisoformat(d) - datetime.timedelta(days=1)).isoformat()
        pp = os.path.join(ORIG, prev[:4], prev[5:] + '.json')
        if os.path.exists(pp) and prev not in dates: shutil.copy(pp, day_path(prev))
    for d in dates:
        if d not in eng: continue
        r = build(d, eng, dry)
        if r: done.append(d)
    for d in done:
        prev = (datetime.date.fromisoformat(d) - datetime.timedelta(days=1)).isoformat()
        if prev in eng and os.path.exists(day_path(prev)): first_vespers(prev, eng, dry)
    print('built', len(done), done)

if __name__ == '__main__':
    main()
