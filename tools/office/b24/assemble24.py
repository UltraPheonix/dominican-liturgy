#!/usr/bin/env python3
"""The 1954 Office of a day built ENTIRELY from the Breviarium S.O.P. 1924 (Theissling), Hour by Hour (Joseph, 16 Dec 2026).

Which Office a date has: js/orank.js (checked against the Ordo O.P. 1944). How it is said: the 1924 Rubricae generales and the
rubrics printed in the Proper of Time and the Psalter, each cited with its page. Every piece of text comes from a 1924 page and
carries that page (day.k); a piece read by eye (tools/office/b24/fix/*.json without machine:true) beats the machine reading;
text not yet checked by eye is marked "machine reading, not yet checked against the book". Nothing is taken from Divinum
Officium; its 1962 Latin (the site's former data, kept in tools/office/b24/orig/) is only a witness: every disagreement in a
slot is listed in tools/office/b24/xcheck.json. Where a rubric is silent or ambiguous nothing is guessed: the slot says
"in præparatione" and the question goes to tools/office/b24/questions.json.

English (Joseph's rule): a line keeps the site's existing English only where that English belongs to Latin identical to the
1924 line (accents, æ/ae, j/i, punctuation and case normalised); otherwise "English in preparation".

Sources in the raw page stream (stream24, pdf pages): the Psalter pdf 77-287 (psec24 cuts it into its Hours), the Proper of
Time pdf 288 on; psalms from psalms24.json (psalter24.py) in the site's psalter shards 50-66.

python3 tools/office/b24/assemble24.py 2026-12-17 [...] [--data]     (default: write to tools/office/b24/dry/)
"""
import json, os, re, sys, glob, hashlib, subprocess, shutil, difflib, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
DATA = os.path.join(REPO, 'data', 'office')
import src24, stream24 as S, psec24
from psalter24 import heading as ps_heading

PS = json.load(open(os.path.join(HERE, 'psalms24.json'), encoding='utf-8'))
FIXP = json.load(open(os.path.join(HERE, 'fix', 'psalter.json'), encoding='utf-8'))
TERM = json.load(open(os.path.join(HERE, 'fix', 'terminandi.json'), encoding='utf-8'))['terminandi']
COMMON = json.load(open(os.path.join(DATA, 'common.json'), encoding='utf-8'))
EN_PREP = 'English in preparation'
PREP = 'in præparatione'

def hid(s, n=10):
    return hashlib.blake2b(s.encode('utf-8'), digest_size=8).hexdigest()[:n]

def plainl(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', src24.plain(s))).strip()

# ------------------------------------------------------------------ English: the site's existing English, by identical Latin
def en_index():
    """normalised Latin line -> English line, from every [Latin, English] row of the site's 1954 data as it was (orig/, the
    current days, common.json), where the two blocks have the same number of lines"""
    ix = {}
    files = glob.glob(os.path.join(HERE, 'orig', '*', '*.json')) + glob.glob(os.path.join(DATA, '20*', '*.json'))
    for f in files:
        try: d = json.load(open(f, encoding='utf-8'))
        except ValueError: continue
        if d.get('src') == 'b24a': continue
        B = d.get('b', {})
        txt = lambda i: B.get(i) if i in B else COMMON.get(i)
        for h, rows in d.get('h', {}).items():
            for r in rows:
                if not isinstance(r, list) or len(r) != 2: continue
                a, b = txt(r[0]), txt(r[1])
                if not a or not b: continue
                al, bl = a.split('\n'), b.split('\n')
                if len(al) != len(bl): continue
                for x, y in zip(al, bl):
                    if x.startswith('§') or not plainl(x): continue
                    k = plainl(re.sub(r'^<r>[^<]*</r> ?', '', x))
                    ix.setdefault(k, re.sub(r'^<r>[^<]*</r> ?', '', y))
    return ix
_EN = None
def english(la):
    """the English block for a Latin block, line by line"""
    global _EN
    if _EN is None: _EN = en_index()
    out = []; hits = 0; need = 0
    for l in la.split('\n'):
        if l.startswith('§'): out.append(l); continue
        m = re.match(r'^(<r>[^<]*</r> ?)?(.*)$', l)
        pre, body = m.group(1) or '', m.group(2)
        if re.match(r'^<h>', body):
            out.append(H_EN.get(body, body)); continue
        if not plainl(body): out.append(l); continue
        need += 1
        e = _EN.get(plainl(body))
        if e is not None and not re.match(r'^<n>', body): out.append(pre + e); hits += 1
        else: out.append(pre + ('<n>%s</n>' % EN_PREP if body.startswith('<n>') else EN_PREP))
    return '\n'.join(out), hits, need
H_EN = {}

# ------------------------------------------------------------------ text helpers
def blocks_between(bl, start, end=None, after=0, incl_end=False):
    i = next((k for k in range(after, len(bl)) if re.search(start, bl[k]['t'])), None)
    if i is None: return None
    if end is None: return bl[i:]
    j = next((k for k in range(i + 1, len(bl)) if re.search(end, bl[k]['t'])), len(bl))
    return bl[i:j + 1] if incl_end else bl[i:j]

def first(bl, pat, after=0):
    return next((b for b in bl[after:] if re.search(pat, b['t'])), None)

def vr(t):
    """'V. x R. y' -> versicle and response lines"""
    t = re.sub(r'^℣\.?\s*', 'V. ', t.strip())
    parts = re.split(r'\s(?=R\.? (?=[A-ZÁÉÍÓÚ]))', t)
    out = []
    for p in parts:
        p = p.strip()
        if re.match(r'^V\.? ', p): out.append('<r>℣.</r> ' + re.sub(r'^V\.? ', '', p))
        elif re.match(r'^R\.? ', p): out.append('<r>℟.</r> ' + re.sub(r'^R\.? ', '', p))
        else: out.append(p)
    return out

def ant_text(t):
    return re.sub(r'^.*?\bAnt\b\.?\s*', '', t, count=1).strip()

def gloria():
    b = blocks_between(S.blocks(80, 80), r'^Glória Patri, et Fílio, \*', r'^Sicut erat', incl_end=True)
    return [x['t'] for x in b], [x['pg'] for x in b]

# ------------------------------------------------------------------ the day being built
class Day:
    def __init__(self, date, e):
        self.date, self.e = date, e
        self.h = {}; self.b = {}; self.k = {}; self.q = []; self.x = []
        self.n = {'eye': 0, 'machine': 0, 'missing': 0}
    def add(self, hour, la, pages=(), eye=False, cite=None, en=None, missing=False):
        if missing:
            self.n['missing'] += 1
        else:
            self.n['eye' if eye else 'machine'] += 1
        if en is None: en = english(la)[0]
        li, ei = hid(self.date + hour + la), hid(self.date + hour + 'en' + en)
        self.b[li] = la; self.b[ei] = en
        c = cite or (S.cite(pages, machine=not eye) if pages else '')
        if missing: c = (c + ' — ' if c else '') + PREP
        if c: self.k[li] = c
        self.h.setdefault(hour, []).append([li, ei])
    def question(self, hour, slot, text, page):
        self.q.append({'date': self.date, 'hour': hour, 'slot': slot, 'question': text, 'page': page})
    def missing(self, hour, head, why, page=''):
        self.add(hour, '<h>%s</h>\n<n>%s: %s</n>' % (head, PREP, why), missing=True, cite=page)

def lines_of(bl):
    """the blocks' texts, a word broken over two blocks joined ("Be- | nefactórum")"""
    out = []; pg = []
    for b in bl:
        if out and re.search(r'\w-$', out[-1]) and b['t'][:1].islower(): out[-1] = out[-1][:-1] + b['t']
        else: out.append(b['t'])
        pg.append(b['pg'])
    return out, pg

# ------------------------------------------------------------------ psalms
_used = set()
def psalm_at(b):
    """the psalms24 part whose printed heading is this block"""
    for k, r in PS.items():
        if r.get('pages') and k not in _used and r['head'] == b['t'] and r['pages'][0] in (b['pg'], b['pg'] + 1):
            return k
    for k, r in PS.items():
        if r.get('pages') and r['head'] == b['t'] and r['pages'][0] in (b['pg'], b['pg'] + 1): return k
    return None

def psalm_rows(key, ant=None, ant_pg=None):
    """an antiphon, the psalm (§ shard line), Glória Patri, the antiphon again"""
    r = PS[key]
    if r['head'].startswith('Canticum'):
        head = '<r>%s</r>' % r['head'] + ('\n<r>%s</r>' % r['ref'] if r.get('ref') else '')
    else:
        m = re.search(r',?\s*([ijvx]+)\.?\s*$', r['head'], re.I)
        head = '<r>Psalmus %d%s</r>' % (r['psalm'], (', ' + m.group(1)) if m and ps_heading(r['head']) and ps_heading(r['head'])[2] else '')
    gl, gp = gloria()
    la = (['<r>Ant.</r> ' + ant] if ant else []) + [head, '§' + r['la']] + gl + (['<r>Ant.</r> ' + ant] if ant else [])
    pages = list(r['pages']) + gp + ([ant_pg] if ant_pg else [])
    en_body = english('\n'.join((['<r>Ant.</r> ' + ant] if ant else []) + gl + (['<r>Ant.</r> ' + ant] if ant else [])))[0].split('\n')
    a = 1 if ant else 0
    en = en_body[:a] + [head.replace('Psalmus', 'Psalm'), '§' + r['en_id']] + en_body[a:]
    return '\n'.join(la), '\n'.join(en), pages, r

def section_psalms(bl, season='adv'):
    """[(psalms24 key, antiphon text, antiphon page)] in the order printed; each psalm's antiphon is the one printed after it
    (or after the last of the psalms it serves), the season's own where there is one ("In Adventu"), never the Paschal one"""
    heads = [i for i, b in enumerate(bl) if ps_heading(b['t'], b['cat'])]
    out = []
    for n, i in enumerate(heads):
        k = psalm_at(bl[i])
        if not k: continue
        _used.add(k)
        nxt = heads[n + 1] if n + 1 < len(heads) else len(bl)
        cands = [b for b in bl[i + 1:nxt] if re.search(r'\bAnt\b', b['t'][:40])]
        out.append([k, cands])
    res = []
    for n, (k, cands) in enumerate(out):
        pick = None
        for b in cands:
            lab = b['t'][:40]
            if re.search(r'Paschal', lab) and not re.search(r'Extra', lab): continue
            if season == 'adv' and re.search(r'Advent', lab): pick = b; break
            if pick is None and not re.search(r'Advent|Quadrag|Passion', lab): pick = b
        res.append([k, pick])
    # a psalm with no antiphon after it shares the next one's (divisions said under one antiphon)
    for n in range(len(res) - 1, -1, -1):
        if res[n][1] is None and n + 1 < len(res): res[n][1] = res[n + 1][1]
    return [(k, ant_text(b['t']) if b else None, b['pg'] if b else None) for k, b in res]

# ------------------------------------------------------------------ the Advent feria (Proper of Time, p. 215: pdf 293)
FERIA = {0: 'f2', 1: 'f3', 2: 'f4', 3: 'f5', 4: 'f6', 5: 'sab', 6: 'dom'}
FERIA_LA = {'f2': 'FERIA SECUNDA', 'f3': 'FERIA TERTIA', 'f4': 'FERIA QUARTA', 'f5': 'FERIA QUINTA', 'f6': 'FERIA SEXTA', 'sab': 'SABBATO'}
RUB293 = 'Brev. S.O.P. 1924, pp. 214-215 (pdf 292-293), In Officio feriali per Adventum'

def advent_unit(date):
    """the Proper of Time's own pages of this feria (lessons, Benedictus and Magnificat antiphons)"""
    d = datetime.date.fromisoformat(date)
    adv4 = datetime.date(d.year, 12, 25) - datetime.timedelta(days=(datetime.date(d.year, 12, 25).weekday() + 1) % 7 or 7)
    week = 4 - (-(-(adv4 - d).days // 7)) if d < adv4 else 4
    f = FERIA[d.weekday()]
    return week, f

def tempora_feria(week, f):
    """the Proper of Time's blocks for this feria: from its heading to the next feria's"""
    rng = {3: (310, 316), 4: (323, 326)}[week]
    bl = S.blocks(*rng)
    names = {'f2': 'FERIA SECUNDA', 'f3': 'FERIA TERTIA', 'f4': 'FERIA QUARTA', 'f5': 'FERIA QUINTA', 'f6': 'FERIA SEXTA', 'sab': 'SABBATO'}
    i = next((k for k, b in enumerate(bl) if b['t'].upper().startswith(names[f]) and b['cat'] == 'Section-header'), None)
    if i is None: return []
    j = next((k for k in range(i + 1, len(bl)) if bl[k]['cat'] == 'Section-header' and re.match(r'^(FERIA|SABBATO|DOMINICA|IN VIGILIA)', bl[k]['t'].upper())), len(bl))
    return bl[i:j]

def opening(day, hour, credo=False):
    """Pater noster and (at Matins and Prime) Credo said secretly, then V. Deus in adjutorium (p. 73, pdf 151; p. 1, pdf 77)"""
    rub = first(psec24.sections()[('f2', 'prim')], r'^Dicto secreto Pater noster')
    bl = S.blocks(77, 77)
    dia = first(bl, r'^V\. Deus in adjutórium')
    la = '<h>Incipit</h>\n<n>%s</n>\n' % rub['t'] + '\n'.join(vr(re.sub(r' Glória Patri.*$', '', dia['t'])))
    gl = re.search(r'(Glória Patri.*?Amen\.)\s*(.*)$', dia['t'])
    la += '\n' + gl.group(1) + ('\n' + gl.group(2) if gl.group(2) else '')
    day.add(hour, la, [rub['pg'], dia['pg']])

def conclusion(day, hour, terminandi=True):
    """Dóminus vobíscum, Benedicámus Dómino (p. 32, pdf 110), and the ending of the Hours under its condition (pp. 47-48)"""
    bl = S.blocks(110, 110)
    dv, bd = first(bl, r'^Dóminus vobíscum'), first(bl, r'^Benedicámus Dómino')
    day.add(hour, '<h>Conclusio</h>\n' + '\n'.join(vr('V. ' + dv['t']) + vr('V. ' + bd['t'])), [dv['pg'], bd['pg']])
    if terminandi:
        day.add(hour, '<h>Modus terminandi Horas</h>\n' + TERM['p47'], [125], cite=TERM['p47_cite'])
        day.add(hour, TERM['p48'], [126], eye=True, cite=TERM['p48_cite'])

def collect_of_week(week):
    """the Sunday's prayer, said on the ferias of its week ("Oratio Dominicæ", pp. 77, 87)"""
    rng = {3: (306, 310), 4: (319, 323)}[week]
    bl = S.blocks(*rng)
    i = next(k for k, b in enumerate(bl) if b['t'] == 'Oratio' or b['t'].startswith('Oratio '))
    b = bl[i + 1] if bl[i]['t'] == 'Oratio' else bl[i]
    return re.sub(r'^Oratio\s+', '', b['t']), b['pg']

def advent_minor(hour_key):
    """the Advent part of an Hour in the Psalter's Feria II (antiphon, chapter, short responsory, versicle, preces)"""
    sec = psec24.sections()
    src = {'prim': ('f2', 'prim', 0), 'tert': ('f2', 'tert', 0), 'sext': ('f2', 'sext', 0), 'non': ('f2', 'sext', 1)}[hour_key]
    bl = sec[(src[0], src[1])]
    idx = [k for k, b in enumerate(bl) if re.match(r'^A DOMINICA I ADVENTUS', b['t'])]
    i = idx[src[2]]
    j = next((k for k in range(i + 1, len(bl)) if re.match(r'^(AB OCTAVA|A FERIA|A DOMINICA|A SEPTUAG)', bl[k]['t'])), len(bl))
    return bl[i:j]

def build_feria_advent(date, e):
    """an Advent feria, 17-23 December, not an Ember day: Brev. 1924 pp. 214-215 (pdf 292-293)"""
    day = Day(date, e)
    week, f = advent_unit(date)
    sec = psec24.sections()
    T = tempora_feria(week, f)
    col, colpg = collect_of_week(week)
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    inv = first(T, r'^Invitatorium') or first(S.blocks(293, 293), r'^Invitatorium Regem')
    it = re.sub(r'^Invitatorium\s+', '', inv['t'])
    full, part = it.replace('* ', ''), it.split('* ')[-1]
    ps94 = PS['94:1']
    L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + it]
    for kind, l in ps94['lines']:
        if kind == 'v': L.append(l)
        elif 'integrum' in l: L.append('<r>Ant.</r> ' + full)
        elif 'altera' in l: L.append('<r>Ant.</r> ' + part)
    day.add(H, '\n'.join(L), [inv['pg'], 293] + ps94['pages'])
    hb = blocks_between(sec[('f2', 'mat')], r'^PER ADVENTUM', r'Amen\.$', incl_end=True)
    hl, hp = lines_of([b for b in hb[1:] if b['t'] != 'Hymnus'])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    pss = section_psalms(sec[(f, 'mat')], 'adv')
    if f == 'f4':
        day.question(H, 'psalms', 'Feria IV: "sumptis quidem in Feria IV tribus ultimis Antiphonis et Psalmis de 2 loco" — the second place is not yet read', RUB293)
    for n, (k, a, apg) in enumerate(pss):
        la, en, pg, r = psalm_rows(k, a, apg)
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en))
    v = first(sec[(f, 'mat')], r'^In feriali Officio Adventus')
    vi = sec[(f, 'mat')].index(v)
    vv = sec[(f, 'mat')][vi + 1]
    day.add(H, '\n'.join(vr(vv['t'])), [vv['pg']])
    day.question(H, 'Benedictiones', 'Which of the Benedictions (p. [pdf 76]: I, II or III Nocturn) are given before the three lessons of a ferial Office? The Breviary prints the sets without a rule for the Offices of three lessons.', 'Brev. S.O.P. 1924, pdf 76')
    les = [k for k, b in enumerate(T) if re.match(r'^Lectio (j|ij|iij)\b', b['t'])]
    for n, i in enumerate(les):
        j = les[n + 1] if n + 1 < len(les) else next((k for k in range(i + 1, len(T)) if re.match(r'^Ad (Benedictus|Magnificat)', T[k]['t'])), len(T))
        body = [b for b in T[i + 1:j] if b['cat'] == 'Text']
        head = T[i]['t'] + ((' — ' + T[i - 1]['t']) if n == 0 and T[i - 1]['cat'] == 'Section-header' else '')
        tl, tp = lines_of(body)
        day.missing(H, 'Benedictio', 'see the question on the Benedictions', 'Brev. S.O.P. 1924, pdf 76')
        day.add(H, '<h>%s</h>\n' % head + '\n'.join(tl), [T[i]['pg']] + tp)
        day.missing(H, 'Responsorium %s' % ['j', 'ij', 'iij'][n], 'the Advent Sunday responsories "secundum ordinem Nocturnorum": which Nocturn on this feria is not stated (question)', RUB293)
    if les:
        day.question(H, 'Responsoria', 'p. 215 (pdf 293): "Responsoria Historiæ Dominicalis dicantur etiam in Feriis per Adventum secundum ordinem Nocturnorum" — which Nocturn\'s three responsories on which feria (Mon/Thu I, Tue/Fri II, Wed/Sat III, as in the Roman use, or another order)?', RUB293)
    tdn = first(S.blocks(293, 293), r'^dum ordinem Nocturnorum')
    day.add(H, '<n>Non dicitur Te Deum, nec ultimum R. resumitur.</n>', [tdn['pg']])
    # ---------------- Lauds
    H = 'Laudes'
    va = blocks_between(sec[(f, 'vante')], r'^IN ADVENTU', r'^(AB |A DOMINICA|DOMINICIS)')
    vb = first(va, r'^Ante Laudes')
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', vb['t']))), [vb['pg']])
    opening(day, H)
    pl = section_psalms(sec[(f, 'laud2')], 'adv')
    # proper antiphons, 17-23 December (p. 239, pdf 317): on the six ferias before the Vigil, at Lauds only, over the usual psalms
    pa = blocks_between(S.blocks(317, 318), r'^' + FERIA_LA[f] + r'$', r'^(FERIA|SABBATO|IN DIE)')
    ants = [b for b in pa if re.match(r'^\d\. ', b['t'])]
    if len(ants) != 5 or len(pl) != 5: raise SystemExit('%s Lauds: %d antiphons, %d psalms' % (date, len(ants), len(pl)))
    for n, ((k, a0, apg0), ab) in enumerate(zip(pl, ants)):
        la, en, pg, r = psalm_rows(k, re.sub(r'^\d\. ', '', ab['t']), ab['pg'])
        if k.startswith('50:') and len(r['verses']) < 5: raise SystemExit('Ps 50 printed by its incipit only at %s' % r['cite'])
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en))
    day.question(H, 'antiphons', 'Lauds: the proper antiphons are said "super Psalmos Feriales consuetos" (p. 239, pdf 317); the psalms are those of the second place (p. 215, pdf 293). Before the psalm the site shows each antiphon in full: the book marks no point where an antiphon is only begun.', 'Brev. S.O.P. 1924, pp. 215, 239 (pdf 293, 317)')
    adv = blocks_between(sec[('f2', 'laud2')], r'^IN ADVENTU', r'^AB OCTAVA')
    cap_i = next(k for k, b in enumerate(adv) if b['t'].startswith('Capitulum'))
    cap = adv[cap_i]; capt = adv[cap_i + 1]
    day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), capt['t']), [cap['pg'], capt['pg']])
    day.question(H, 'Capitulum', 'The chapters of Lauds, Terce, Sext, None and Vespers are printed without "R. Deo grátias" (it is printed only at Compline, p. 50): is it answered after every chapter? Not added.', 'Brev. S.O.P. 1924, pp. 50, 69, 77, 87 (pdf 128, 147, 155, 165)')
    hy = blocks_between(adv, r'^Hymnus$', r'^V\.')
    hl, hp = lines_of(hy[1:])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vb = first(adv, r'^V\.')
    day.add(H, '\n'.join(vr(re.sub(r'\s*Ad Benedictus.*$', '', vb['t']))), [vb['pg']])
    ab = first(T, r'^Ad Benedictus')
    zk = next(k for k, r in PS.items() if r['head'].startswith('Canticum Zachari'))
    la, en, pg, r = psalm_rows(zk, ant_text(ab['t']), ab['pg'])
    day.add(H, '<h>Canticum: Benedictus</h>\n' + la, pg, en='<h>Canticle: Benedictus</h>\n' + en)
    pr = blocks_between(sec[('f2', 'laud2')], r'^MODUS DICENDI PRECES IN LAUDIBUS', r'^AB OCTAVA PASCH')
    pl_, pp = lines_of(pr[1:])
    day.add(H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if not l.startswith('Kyrie') else l for l in pl_), pp)
    day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + col, [colpg, 149])
    conclusion(day, H)
    # ---------------- Prime, Pretiosa
    H = 'Prima'
    opening(day, H)
    P = sec[(f, 'prim')]
    hy = blocks_between(P, r'^Hymnus$', r'^Psalm|^P\w*lmus')
    hl, hp = lines_of(hy[1:])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    adv = advent_minor('prim')
    an = first(adv, r'^Ant\.')
    a = ant_text(an['t'])
    pss = [k for k, _, _ in section_psalms(P, 'adv')]
    note = first(P, r'Quando ad Laudes dictus fuerit Psalmus 50')
    if note is None: raise SystemExit('%s Prime: the note on the fourth psalm not found' % date)
    m = re.search(r'subjungitur Psalmus (\d+)', note['t'])
    fourth = None
    if m:
        cand = [k for k, r in PS.items() if r['psalm'] == int(m.group(1)) and not r['head'].startswith('Canticum')]
        fourth = cand[0] if cand else None
    for n, k in enumerate(pss + ([fourth] if fourth else [])):
        la, en, pg, r = psalm_rows(k)
        if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % a + la, '<h>Psalms</h>\n' + english('<r>Ant.</r> ' + a)[0] + '\n' + en
        if fourth and k == fourth:
            la = '<n>%s</n>\n' % note['t'] + la; en = '<n>%s</n>\n' % EN_PREP + en; pg = pg + [note['pg']]
        if n == len(pss) - (0 if fourth else 1): la += '\n<r>Ant.</r> ' + a; en += '\n' + english('<r>Ant.</r> ' + a)[0]
        day.add(H, la, pg + [an['pg']], en=en)
    if not fourth: day.missing(H, 'Psalmus', 'the fourth psalm (note on p. %s) not found' % note['pg'])
    D = sec[('dom', 'prim')]
    cap = first(D, r'^Capitulum Zach')
    capt = D[D.index(cap) + 1]
    day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), capt['t']), [cap['pg'], capt['pg']])
    rr = first(S.blocks(292, 292), r'^R\. Jesu Christe')
    day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(vr(rr['t'])), [rr['pg']])
    vx = first(D, r'^V\. Exsúrge')
    day.add(H, '\n'.join(vr(vx['t'])), [vx['pg']])
    pr = blocks_between(D, r'^MODUS DICENDI PRECES AD PRIMAM', r'^¶ Si dictum fuerit')
    pl_, pp = lines_of(pr[1:])
    day.add(H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Dicto|Deinde)', l) else l for l in pl_), pp)
    day.question(H, 'Preces', 'Prime: the Preces (p. 31, pdf 109) say "Deinde Confíteor et Misereátur, ut supra": the site shows that line as printed, not the Confiteor written out again.', 'Brev. S.O.P. 1924, p. 31 (pdf 109)')
    ob = blocks_between(D, r'^¶ Si vero dictum fuerit Capitulum Pacem', r'^Dóminus vobíscum')
    ol, op = lines_of(ob[2:])
    day.add(H, '<h>Oratio</h>\nOrémus.\n' + ' '.join(ol), op)
    conclusion(day, H, terminandi=False)
    PR = sec[('dom', 'pret')]
    pb = blocks_between(PR, r'^Finitis quæ de Martyrologio', r'^Postea dicto Jube')
    pl_, pp = lines_of(pb)
    day.add(H, '<h>Ad Pretiosa</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Finitis|Hic |Deinde|Oratio absque)', l) else l for l in pl_), pp)
    reg = first(PR, r'^¶ Si vero de Regula')
    rgl = first(S.blocks(293, 293), r'^Ad Pretiosa legitur de Regula')
    day.add(H, '<n>%s</n>\n<n>%s</n>' % (rgl['t'], reg['t']), [rgl['pg'], reg['pg']])
    day.missing(H, 'Lectio de Regula', 'the reading of the Rule is not printed in the Breviary')
    eb = blocks_between(PR, r'^Finita Lectione dicatur', r'^Psalmus 116')
    el, ep = lines_of(eb)
    day.add(H, '\n'.join(('<n>%s</n>' % l) if l.startswith('Finita') else l for l in el), ep)
    for k, a, apg in section_psalms(PR, 'pa'):
        la, en, pg, r = psalm_rows(k)
        day.add(H, la, pg, en=en)
    fb = blocks_between(PR, r'^V\. Osténde nobis', r'^Fidélium ánimæ', incl_end=True)
    fl = []
    for b in fb:
        t = b['t']
        if t.startswith('Si non sequatur'): fl.append('<n>%s</n>' % t)
        elif t.startswith('Orémus'): fl.append('Orémus.')
        elif re.match(r'^(V\.|Dóminus vobíscum)', t): fl += vr(t if t.startswith('V.') else 'V. ' + t)
        elif t.startswith('Fidélium'): fl += vr('V. ' + t)
        else: fl.append(t)
    day.add(H, '\n'.join(fl), [b['pg'] for b in fb])
    # ---------------- Terce, Sext, None
    HYM = {'tert': ('f2', 'tert'), 'sext': ('f5', 'sext'), 'non': ('f5', 'non')}
    for H, hk in (('Tertia', 'tert'), ('Sexta', 'sext'), ('Nona', 'non')):
        opening(day, H)
        Q = sec[(f, hk)]
        hb = blocks_between(Q, r'^Hymnus$', r'Amen\.$', incl_end=True)
        if not hb or len(hb) < 3: hb = blocks_between(sec[HYM[hk]], r'^Hymnus$', r'Amen\.$', incl_end=True)
        hl, hp = lines_of(hb[1:])
        hl = [l + (' Amen.' if False else '') for l in hl]
        day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
        adv = advent_minor(hk)
        an = first(adv, r'^Ant\.')
        a = ant_text(an['t'])
        pss = [k for k, _, _ in section_psalms(Q, 'adv')]
        for n, k in enumerate(pss):
            la, en, pg, r = psalm_rows(k)
            if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % a + la, '<h>Psalms</h>\n' + english('<r>Ant.</r> ' + a)[0] + '\n' + en
            if n == len(pss) - 1: la += '\n<r>Ant.</r> ' + a; en += '\n' + english('<r>Ant.</r> ' + a)[0]
            day.add(H, la, pg + [an['pg']], en=en)
        cap = first(adv, r'^Capitulum'); capt = adv[adv.index(cap) + 1]
        ct = capt['t']
        nx = adv[adv.index(cap) + 2]
        if not re.match(r'^R\.', nx['t']): ct += ' ' + nx['t']
        day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), ct), [cap['pg'], capt['pg']])
        rb = first(adv, r'^R\. ')
        day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(vr(rb['t'])), [rb['pg']])
        vb = first(adv, r'^V\. ', after=adv.index(rb) + 1)
        day.add(H, '\n'.join(vr(vb['t'])), [vb['pg']])
        kb = first(adv, r'^Kyrie')
        day.add(H, '<h>Preces</h>\n' + re.sub(r'\s*Oratio Dominicæ\.?$', '', kb['t']), [kb['pg']])
        day.add(H, '<h>Oratio</h>\n' + col, [colpg, kb['pg']])
        conclusion(day, H)
    # ---------------- Vespers
    H = 'Vespera'
    opening(day, H)
    for n, (k, a, apg) in enumerate(section_psalms(sec[(f, 'vesp')], 'pa')):
        la, en, pg, r = psalm_rows(k, a, apg)
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en))
    adv = blocks_between(sec[('f2', 'vesp')], r'^IN ADVENTU', r'^AB OCTAVA')
    cap = first(adv, r'^Capitulum'); capt = adv[adv.index(cap) + 1]
    day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), capt['t']), [cap['pg'], capt['pg']])
    hy = blocks_between(adv, r'^Hymnus$', r'^V\.')
    hl, hp = lines_of(hy[1:])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vb = first(adv, r'^V\.')
    day.add(H, '\n'.join(vr(vb['t'])), [vb['pg']])
    d = datetime.date.fromisoformat(date)
    oa = first(S.blocks(316, 317), r'^Die %d\b' % d.day)
    ot = ant_text(oa['t'])
    if oa['t'].endswith('veni, et educ vinctum'): pass
    mk = next(k for k, r in PS.items() if r['head'].startswith('Canticum B. Mari') and r['pages'][0] == 168)
    la, en, pg, r = psalm_rows(mk, ot, oa['pg'])
    day.add(H, '<h>Canticum: Magnificat</h>\n' + la, pg + [316], en='<h>Canticle: Magnificat</h>\n' + en)
    np = first(S.blocks(316, 316), r'^¶ Debent sequentes')
    day.add(H, '<n>Et tunc in Vesperis nec Preces dicantur nec prostrationes fiant, etiam si Officium de Feria fuerit.</n>', [np['pg']])
    day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + col, [colpg])
    conclusion(day, H)
    # ---------------- Compline
    H = 'Completorium'
    C = sec[('dom', 'comp')]
    ob = blocks_between(C, r'^Dicto Jube domne', r'^V\. Convérte nos')
    lines = []
    for b in ob:
        t = b['t']
        if re.match(r'^(Dicto |Chorus|Respondeat|Postea|Quo finito|¶)', t): lines.append('<n>%s</n>' % t)
        elif re.match(r'^(℣|V)\.', t): lines += vr(t)
        else: lines.append(t)
    day.add(H, '<h>Incipit</h>\n' + '\n'.join(lines), [b['pg'] for b in ob])
    cb = blocks_between(C, r'^V\. Convérte nos', r'^1? ?A Septuagesima|^Psalmus 4')
    cl = []
    for b in cb: cl += vr(re.sub(r' Glória Patri.*$', '', b['t'])) + ([re.search(r'(Glória Patri.*)$', b['t']).group(1)] if 'Glória Patri' in b['t'] else [])
    day.add(H, '\n'.join(cl), [b['pg'] for b in cb])
    cps = section_psalms(sec[(f, 'comp')], 'pa')
    ca = cps[-1][1]
    for n, (k, a, apg) in enumerate(cps):
        la, en, pg, r = psalm_rows(k)
        if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % ca + la, '<h>Psalms</h>\n' + english('<r>Ant.</r> ' + ca)[0] + '\n' + en
        if n == len(cps) - 1: la += '\n<r>Ant.</r> ' + ca; en += '\n' + english('<r>Ant.</r> ' + ca)[0]
        day.add(H, la, pg + [cps[-1][2]], en=en)
    cap = first(C, r'^Capitulum Jer'); capt = C[C.index(cap) + 1]
    day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n' % re.sub(r'^Capitulum\s*', '', cap['t']) + '\n'.join(vr('V. ' + capt['t']))[len('<r>℣.</r> '):], [cap['pg'], capt['pg']])
    rb = first(C, r'^R\. In manus tuas')
    day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(vr(rb['t'])), [rb['pg']])
    hy = blocks_between(C, r'^Te lucis ante', r'^V Custódi|^V\. Custódi')
    hl, hp = lines_of(hy)
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vb = first(C, r'^V\.? Custódi')
    day.add(H, '\n'.join(vr(re.sub(r'^V ', 'V. ', re.sub(r' R ', ' R. ', vb['t'])))), [vb['pg']])
    nk = next(k for k, r in PS.items() if r['head'].startswith('Canticum Simeonis'))
    sa = first(C, r'^Ant\. Salva nos')
    la, en, pg, r = psalm_rows(nk, ant_text(sa['t']), sa['pg'])
    day.add(H, '<h>Canticum: Nunc dimittis</h>\n' + la, pg, en='<h>Canticle: Nunc dimittis</h>\n' + en)
    if e['preces']['completorium']:
        pr = blocks_between(C, r'^MODUS DICENDI PRECES IN COMPLETORIO', r'^Data Benedictione')
        pl_, pp = lines_of(pr[1:])
        day.add(H, '<h>Preces</h>\n' + '\n'.join(pl_), pp)
    ob = blocks_between(C, r'^Orémus Oratio', r'^Benedicámus Dómino')
    ol, op = lines_of(ob[1:])
    day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ' '.join(ol), op)
    bb = blocks_between(C, r'^Benedicámus Dómino', r'^MODUS DICENDI PRECES')
    bl_ = []
    for b in bb:
        if b['t'].startswith('Benedicámus'): bl_ += vr('V. ' + b['t'])
        elif b['t'].startswith('Deinde detur'):
            m = re.match(r'^(.*?:)\s*(Benedíctio.*)$', b['t']); bl_ += ['<n>%s</n>' % m.group(1), m.group(2)]
        else: bl_.append('<n>%s</n>' % b['t'])
    day.add(H, '<h>Benedictio</h>\n' + '\n'.join(bl_), [b['pg'] for b in bb])
    sr = first(C, r'^Data Benedictione')
    day.add(H, '<n>%s</n>' % sr['t'], [sr['pg']])
    sl = next(l for l in TERM['p47'].split('\n') if l.startswith('<r>Ant.</r> Salve Regína'))
    day.add(H, '<h>Salve Regina</h>\n' + sl, [125], cite=TERM['p47_cite'])
    fb = blocks_between(S.blocks(130, 130), r'^V\. Dignáre me', r'^Deinde dicto Fidélium', incl_end=True)
    fl = []
    for b in fb:
        t = b['t']
        if re.match(r'^(Poterit|Deinde)', t): fl.append('<n>%s</n>' % t)
        elif t.startswith('Orémus'): fl.append('Orémus.')
        elif t.startswith('V.'): fl += vr(t)
        elif t.startswith('Ant.'): fl.append('<r>Ant.</r> ' + ant_text(t))
        else: fl.append(t)
    day.add(H, '\n'.join(fl), [b['pg'] for b in fb])
    return day

# ------------------------------------------------------------------ output
def engine(year):
    r = subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), str(year)], capture_output=True, text=True, check=True, cwd=REPO)
    return {d['date']: d for d in json.loads(r.stdout)}

def title(e, date):
    if e['title']: return e['title']
    d = datetime.date.fromisoformat(date)
    week, f = advent_unit(date)
    return '%s infra Hebdomadam %s Adventus' % ({'f2': 'Feria II', 'f3': 'Feria III', 'f4': 'Feria IV', 'f5': 'Feria V', 'f6': 'Feria VI', 'sab': 'Sabbatum'}[f], ['I', 'II', 'III', 'IV'][week - 1])

def write(day, to_data):
    t = title(day.e, day.date) + ' ~ ' + day.e['rank']
    out = {'t': [t], 'tv': [t], 'h': day.h, 'b': day.b, 'k': day.k, 'src': 'b24a'}
    p = os.path.join(HERE, 'dry', day.date[:4], day.date[5:] + '.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if to_data:
        dp = os.path.join(DATA, day.date[:4], day.date[5:] + '.json')
        op = os.path.join(HERE, 'orig', day.date[:4], day.date[5:] + '.json')
        if os.path.exists(dp) and not os.path.exists(op):
            os.makedirs(os.path.dirname(op), exist_ok=True); shutil.copy(dp, op)
        shutil.copy(p, dp)
    return p

def xcheck(day):
    """the 1924 text of each Hour against the site's former (Divinum Officium 1962) text of that Hour: every 1924 line with no
    identical line in the former Hour is listed (witness only)"""
    op = os.path.join(HERE, 'orig', day.date[:4], day.date[5:] + '.json')
    if not os.path.exists(op): op = os.path.join(DATA, day.date[:4], day.date[5:] + '.json')
    O = json.load(open(op, encoding='utf-8'))
    if O.get('src') == 'b24a': return []
    out = []
    for hour, rows in day.h.items():
        old = set()
        for r in O['h'].get(hour, []):
            t = O.get('b', {}).get(r[0]) or COMMON.get(r[0]) or ''
            for l in t.split('\n'): old.add(plainl(re.sub(r'^<r>[^<]*</r> ?', '', l)))
        for r in rows:
            la = day.b[r[0]]
            if day.k.get(r[0], '').endswith(PREP): continue
            for l in la.split('\n'):
                if l.startswith('§') or l.startswith('<h>') or l.startswith('<n>'): continue
                body = re.sub(r'^<r>[^<]*</r> ?', '', l)
                if not plainl(body) or plainl(body) in old: continue
                best = max(old, key=lambda o: difflib.SequenceMatcher(None, o, plainl(body)).ratio(), default='')
                if difflib.SequenceMatcher(None, best, plainl(body)).ratio() <= 0.5: continue     # no counterpart: not a text disagreement
                out.append({'date': day.date, 'hour': hour, 'slot': (re.match(r'^<r>([^<]*)</r>', l) or re.match('', '')).group(1) if l.startswith('<r>') else '',
                            '1924': body, 'current': best if difflib.SequenceMatcher(None, best, plainl(body)).ratio() > 0.5 else '(none)',
                            'page': day.k.get(r[0], '')})
    return out

def main():
    dates = [a for a in sys.argv[1:] if re.match(r'^\d{4}-\d\d-\d\d$', a)]
    to_data = '--data' in sys.argv
    E = {}
    XC = os.path.join(HERE, 'xcheck.json'); QF = os.path.join(HERE, 'questions.json')
    xc = json.load(open(XC, encoding='utf-8')) if os.path.exists(XC) else []
    qs = json.load(open(QF, encoding='utf-8')) if os.path.exists(QF) else []
    for date in dates:
        y = int(date[:4])
        if y not in E: E[y] = engine(y)
        e = E[y][date]
        d = datetime.date.fromisoformat(date)
        if e['kind'] == 'temporal' and e['season'] == 'adv' and e['cls'] == 'FERM' and 17 <= d.day <= 23 and d.month == 12 and e['key'][-1:] not in ('f', 's'):
            day = build_feria_advent(date, e)
        else:
            print('%s: no builder yet for %s (%s)' % (date, e['title'] or e['key'], e['rank'])); continue
        p = write(day, to_data)
        x = xcheck(day)
        xc = [r for r in xc if r.get('date') != date] + x
        qs = [r for r in qs if r.get('date') != date] + day.q
        print('%s %s: eye %d, machine %d, missing %d; xcheck %d; questions %d -> %s' % (date, title(e, date), day.n['eye'], day.n['machine'], day.n['missing'], len(x), len(day.q), os.path.relpath(p, REPO)))
    json.dump(xc, open(XC, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(qs, open(QF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
