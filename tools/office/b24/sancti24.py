#!/usr/bin/env python3
"""The 1954 Office of the Proper of the Saints and of the Commons, and of the Season after the Epiphany and from Septuagesima,
built ENTIRELY from the Breviarium S.O.P. 1924 (Theissling), Hour by Hour, for assemble24.py (main() dispatches here).

Which Office a date has, its rank, its Memoriae, Te Deum and Preces: js/orank.js. How the Office is said: the Rubricae
generales of 1924 (§ XII.3-9, pp. [22]-[23]; §§ XV-XX, pp. [25]-[27]) and the rubrics printed in the Proper of the Time, the
Psalter, the Proper of the Saints and the Commons, each quoted with its page where it decides something. Every piece of text
is read from a 1924 page and carries that page; text not yet read by eye is marked "machine reading, not yet checked against
the book"; what the book does not give (or the scan lacks) is "in præparatione" with the reason.

Sources: the raw page readings (one JSON list of blocks per pdf page): pdf 1-1035 in /home/claude/b24pages/breviarium_1924
(stream24), the rest (Proper of the Saints, Commons) in /home/claude/b1924/breviarium_1924, the same reader's output for the
whole book; the laptop's labels (src24) are a witness only. Book page numbers of the Saints and Commons are those printed in
the running heads (BOOK below, checked against every running head of pdf 1085-1141 and 1940-2029).
"""
import json, os, re, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import src24, stream24 as S, psec24
import assemble24 as A
from psalter24 import heading as ps_heading

# the whole book's raw readings: B24ALL, else B24PAGES (stream24's folder) when it holds the pages beyond pdf 1035 (as the laptop's
# ~/Desktop/overnight/results/breviarium_1924 does), else the copy in this workspace
RAW2 = os.environ.get('B24ALL') or (S.PAGES if os.path.exists(os.path.join(S.PAGES, 'p1975.json')) else '/home/claude/b1924/breviarium_1924')
MACH = ' — machine reading, not yet checked against the book'
# pdf 1088-1089 are second scans of pp. 1012-1013 (pdf 1086-1087): left out
DUP = {1088, 1089}

def book(pg):
    """the printed page of a pdf page: the Psalter and Proper of the Time by stream24; the Saints and Commons by their running
    heads (pdf 1085-1087 = pp. 1011-1013; pdf 1090-1141 = pp. 1014-1065; pdf 1940-2025 = pp. 40*-125*; pdf 2026 = p. 128*,
    pdf 2027-2036 = pp. 129*-138*)"""
    if pg == 77: return 1                 # the Psalter's first page (stream24.book has no number for it)
    if pg <= 1035: return S.book(pg)
    if 1085 <= pg <= 1087: return str(pg - 74)
    if 1090 <= pg <= 1141: return str(pg - 76)
    if 1940 <= pg <= 2025: return '%d*' % (pg - 1900)
    if 2026 <= pg <= 2060: return '%d*' % (pg - 1898)
    return None

def _load(pg):
    s = open(os.path.join(RAW2, 'p%04d.json' % pg), encoding='utf-8').readline()
    try: return json.loads(s, strict=False)
    except ValueError: return json.loads(re.sub(r'\\(?!["\\/bfnrtu])', r'\\\\', s), strict=False)

_RAW = {}
def page(pg):
    """the blocks of one pdf page as stream24 gives them ({'pg', 'cat', 't', 'x', 'eye'}), for any page of the book"""
    if pg <= 1035: return S.page(pg)
    if pg in _RAW: return _RAW[pg]
    out = []
    if pg not in DUP and os.path.exists(os.path.join(RAW2, 'p%04d.json' % pg)):
        for b in S.geometric(_load(pg)):
            if b.get('category') in ('Page-header', 'Picture', 'Page-footer', 'Table') or not b.get('text', '').strip(): continue
            used = []
            t = re.sub(r'^#+\s*', '', src24.apply_eye(S.dropcap(src24.clean(b['text'])), pg, pg, used))
            out.append({'pg': pg, 'cat': b['category'], 't': t, 'x': b['bbox'][0], 'eye': used})
    _RAW[pg] = out
    return out

def blocks(a, b):
    out = []
    for pg in range(a, b + 1): out.extend(page(pg))
    return out

def cite(pages, machine=True):
    pages = sorted(set(p for p in pages if p))
    if not pages: return ''
    rs = []
    for p in pages:
        if rs and (p == rs[-1][1] + 1 or (p in DUP or p - 1 in DUP) and p == rs[-1][1] + 3): rs[-1][1] = p
        else: rs.append([p, p])
    def one(r):
        a, b = r
        ba, bb = book(a), book(b)
        pdf = 'pdf %d' % a if a == b else 'pdf %d-%d' % (a, b)
        if ba is None: return pdf
        return ('p. %s' % ba if a == b else 'pp. %s-%s' % (ba, bb)) + ' (' + pdf + ')'
    return 'Brev. S.O.P. 1924, ' + '; '.join(one(r) for r in rs) + (MACH if machine else '')

# ------------------------------------------------------------------ reading a unit of the book into its parts and pieces
PARTS = [(r'^AD I VESPERAS', 'v1'), (r'^AD MATUTINUM', 'mat'), (r'^IN I NOCTURNO', 'n1'), (r'^IN II NOCTURNO', 'n2'),
         (r'^IN III NOCTURNO', 'n3'), (r'^AD LAUDES', 'laud'), (r'^AD PRIMAM', 'prim'), (r'^AD TERTIAM', 'tert'),
         (r'^AD SEXTAM', 'sext'), (r'^AD NONAM', 'non'), (r'^AD II VESPERAS', 'v2'), (r'^IN FESTO TRIUM LECTIONUM', 'tri'),
         (r'^¶? ?Aliud Evangelium', 'alt')]

def seg(a, b, start, end=None, after=None):
    """the blocks of pdf a..b from the first matching start (regex) to the block before the first matching end"""
    bl = blocks(a, b)
    i = next((k for k, x in enumerate(bl) if re.search(start, x['t']) and (after is None or k > after)), None)
    if i is None: raise SystemExit('not found: /%s/ in pdf %d-%d' % (start, a, b))
    j = next((k for k in range(i + 1, len(bl)) if end and re.search(end, bl[k]['t'])), len(bl))
    return bl[i:j]

def parts(bl):
    """{'head': [...], 'v1': [...], 'mat': [...], 'n1': ...}: the blocks of a unit under its printed part headings"""
    out = {'head': []}; cur = 'head'
    for b in bl:
        t = b['t'].strip()
        hit = next((k for rx, k in PARTS if re.match(rx, t)), None)
        if hit and (b['cat'] == 'Section-header' or len(t) < 40 or hit in ('alt', 'n2', 'n3', 'n1')):
            n = 1
            while (hit if n == 1 else '%s#%d' % (hit, n)) in out: n += 1
            cur = hit if n == 1 else '%s#%d' % (hit, n); out[cur] = []
            rest = re.sub(r'^(IN (I|II|III) NOCTURNO|¶? ?Aliud Evangelium)\s*', '', t)
            if rest and rest != t: out[cur].append(dict(b, t=rest))
            continue
        out[cur].append(b)
    return out

def P(lines, pages, **kw):
    """a piece: its lines and pdf pages"""
    return dict({'l': lines if isinstance(lines, list) else [lines], 'pg': sorted(set(pages))}, **kw)

def join_blocks(bl):
    """the text of blocks that run on (a word broken over two blocks joined)"""
    t = ''
    for b in bl:
        x = re.sub(r'\s+', ' ', b['t']).strip()
        if t and re.search(r'\w-$', t) and x[:1].islower(): t = t[:-1] + x
        elif t: t += ' ' + x
        else: t = x
    return t

STOP = r'^(R\.|V\.|℣|Hymnus|Capitulum|Ad (Benedictus|Magnificat)|Oratio|Lectio|Invitatorium|Ant\.|Psalm|Ante Laudes|¶|Super Psalmos|In Festis|Homil|Sermo|Léctio|De |Ex |Incipit|IN [IV]+ NOCT|AD [A-Z]|\d\. )'
def run_on(bl, i, stop=STOP):
    """block i and the blocks that continue its text (not starting a new piece)"""
    out = [bl[i]]; k = i + 1
    while k < len(bl) and not re.match(stop, bl[k]['t']) and bl[k]['cat'] != 'Section-header':
        out.append(bl[k]); k += 1
    return out

def find(bl, rx, after=-1):
    return next((k for k, b in enumerate(bl) if k > after and re.search(rx, b['t'])), None)

def piece_cap(bl):
    """Capitulum: [ref, text] (a cue "Capitulum Diléctus Deo, ut in Laudibus" -> ('cue', text))"""
    i = find(bl, r'^Capitulum\b')
    if i is None: return None
    t = bl[i]['t']
    if t.strip() == 'Capitulum' and i + 1 < len(bl) and re.match(r'^(?:[1-4] )?[A-Z][a-zæ]*\.?\s*[\dIVXL]+(?:[,.]\s*\d+)?$', bl[i + 1]['t'].strip()):
        bl = bl[:i] + [dict(bl[i], t='Capitulum ' + bl[i + 1]['t'].strip())] + bl[i + 2:]; t = bl[i]['t']     # "Capitulum" | "Jac. I"
    m = re.match(r'^Capitulum\s+((?:[1-4] )?[A-Z][a-zæ]*\.?\s*[\dIVXL]+(?:[,.]\s*\d+)?)\s*(.*)$', t)
    if m and not re.search(r'\but (in|supra)\b', t):
        ref, rest = m.group(1).strip(), m.group(2).strip()
        tb = run_on(bl, i + 1) if not rest else []
        body = rest or join_blocks(tb)
        body = re.sub(r'\s*R\. Deo grátias\..*$', '', body)
        return P(['<r>%s</r>' % ref, body], [bl[i]['pg']] + [b['pg'] for b in tb])
    return P([t], [bl[i]['pg']], cue=True)

def piece_hymn(bl):
    i = find(bl, r'^Hymnus\b')
    if i is None: return None
    if bl[i]['t'].strip() != 'Hymnus': return P([bl[i]['t']], [bl[i]['pg']], cue=True)
    out = []
    for b in bl[i + 1:]:
        if re.match(r'^(V\.|℣|X\.|Ad (Benedictus|Magnificat)|¶|Oratio)', b['t']) or b['cat'] == 'Section-header': break
        out.append(b)
    lines = []
    for b in out:
        x = re.sub(r'\s+', ' ', b['t']).strip()
        if lines and re.search(r'\w-$', lines[-1]) and x[:1].islower(): lines[-1] = lines[-1][:-1] + x
        else: lines.append(x)
    return P(lines, [bl[i]['pg']] + [b['pg'] for b in out])

def piece_after(bl, rx, strip=None, stop=STOP):
    i = find(bl, rx)
    if i is None: return None
    rb = run_on(bl, i, stop)
    t = join_blocks(rb)
    if strip: t = re.sub(strip, '', t).strip()
    return P([t], [b['pg'] for b in rb])

def piece_oratio(bl):
    i = find(bl, r'^Oratio\b')
    if i is None: return None
    if bl[i]['t'].strip() in ('Oratio', 'Orémus Oratio'):
        rb = run_on(bl, i + 1)
    else:
        rb = run_on(bl, i); rb = [dict(rb[0], t=re.sub(r'^Oratio\s*', '', rb[0]['t']))] + rb[1:]
    return P([join_blocks(rb)], [bl[i]['pg']] + [b['pg'] for b in rb])

def lessons(bl):
    """{n: piece} of Lectio n in a part: the titles printed before it (De Epístola..., Léctio sancti Evangélii..., Homilía...,
    (source)) on lines of their own, then the text"""
    idx = [k for k, b in enumerate(bl) if re.match(r'^(\(.*\)\s*)?Lectio [ijvx]+\b', b['t'])]
    out = {}
    for n, i in enumerate(idx):
        m = re.match(r'^(\(.*\)\s*)?Lectio ([ijvx]+)\b\.?\s*(.*)$', bl[i]['t'])
        num = m.group(2); cap = m.group(3).strip()
        prev = idx[n - 1] if n else -1
        pre = []
        k = i - 1
        while k > prev and re.match(r'^(De |Ex |Incipit|Sermo|Homil|Léctio sancti|\(|Lectio sancti)', bl[k]['t']):
            pre.insert(0, bl[k]); k -= 1
        hl = ['<r>%s</r>' % re.sub(r'\s+', ' ', b['t']) for b in pre]
        if m.group(1): hl.append('<r>%s</r>' % m.group(1).strip())
        if cap: hl.append('<r>%s</r>' % cap)
        end = idx[n + 1] if n + 1 < len(idx) else len(bl)
        body = []; mid = []
        for b in bl[i + 1:end]:
            if re.match(r'^(R\.\s*[ijvx]+\.|R\. [ijvx]+\b|Ante Laudes|Ad (Benedictus|Magnificat)|¶|Te Deum)', b['t']): break
            if re.match(r'^(De |Ex |Incipit|Sermo|Homil|Léctio sancti)', b['t']) and k != i and n + 1 < len(idx): break
            body.append(b)
        lines = []
        for b in body:
            t = re.sub(r'\s+', ' ', b['t'])
            if re.match(r'^(Homil|\(|Léctio sancti|Sermo|Ex )', t): lines.append('<r>%s</r>' % t); continue
            if lines and not lines[-1].startswith('<r>'):
                lines[-1] = lines[-1][:-1] + t if re.search(r'\w-$', lines[-1]) and t[:1].islower() else lines[-1] + ' ' + t
            else: lines.append(t)
        out[num] = P(hl + lines, [bl[i]['pg']] + [b['pg'] for b in pre + body], n=num)
    return out

def resps(bl):
    """{n: piece} of R. n. with the blocks that continue it"""
    out = {}
    for i, b in enumerate(bl):
        m = re.match(r'^R\.\s*([ijvx]+)\.\s', b['t'])
        if not m: continue
        grp = [b]; k = i + 1
        while k < len(bl) and bl[k]['cat'] == 'Text' and (not re.match(A.STRUCT, bl[k]['t']) or re.match(r'^V\. (?![ijv]+\.)', bl[k]['t'])):
            grp.append(bl[k]); k += 1
        out.setdefault(m.group(1), P([join_blocks(grp)], [x['pg'] for x in grp]))
    return out

def nlessons(bl, first):
    """the three lessons of a nocturn in their printed order, numbered first..first+2 (the reader sometimes reads the numeral
    wrongly: "Lectio I" for v, p. 55*); raises if the nocturn does not print exactly three"""
    idx = [k for k, b in enumerate(bl) if re.match(r'^(\(.*\)\s*)?(Lectio|I ectio)\s+[ijvxIVXl1]+\b', b['t'])]
    if len(idx) != 3: raise SystemExit('nocturn at pdf %s: %d lessons' % (bl[0]['pg'] if bl else '?', len(idx)))
    fake = [dict(b, t=re.sub(r'^((\(.*\)\s*)?)(?:Lectio|I ectio)\s+[ijvxIVXl1]+\b', r'\1Lectio ' + ROMN[first + n], b['t'])) if k == idx[n] else b
            for n in range(3) for k, b in [(idx[n], bl[idx[n]])]]
    bl2 = list(bl)
    for n, k in enumerate(idx): bl2[k] = fake[n]
    L = lessons(bl2)
    return [L[ROMN[first + n]] for n in range(3)]
def nresps(bl, first):
    """{n: piece} of the responsories of a nocturn by their printed order (the reader sometimes misreads the numeral: "R. iij"
    for R. ij, p. 45*); by their numerals when a nocturn does not print three"""
    idx = [i for i, b in enumerate(bl) if re.match(r'^R\.\s*[ijvxIVX]+[.:]?\s', b['t'])]
    out = {}
    for n, i in enumerate(idx):
        grp = [bl[i]]; k = i + 1
        while k < len(bl) and bl[k]['cat'] == 'Text' and (not re.match(A.STRUCT, bl[k]['t']) or re.match(r'^V\. (?![ijv]+\.)', bl[k]['t'])):
            grp.append(bl[k]); k += 1
        num = first + n if len(idx) == 3 else ROMI.get(re.match(r'^R\.\s*([ijvxIVX]+)', bl[i]['t']).group(1).lower())
        if num: out.setdefault(num, P([join_blocks(grp)], [x['pg'] for x in grp]))
    return out
ROMN = {1: 'j', 2: 'ij', 3: 'iij', 4: 'iv', 5: 'v', 6: 'vj', 7: 'vij', 8: 'viij', 9: 'ix'}

_U = {}
def U(a, b):
    """the parts of the unit printed on pdf a..b"""
    if (a, b) not in _U: _U[(a, b)] = parts(blocks(a, b))
    return _U[(a, b)]

# ------------------------------------------------------------------ text of a piece for the day
def subst(t, names):
    """'N.' of the Commons -> the Saint's name in the case the sentence asks (names: {'nom','gen','dat','acc','voc'}); an "N."
    closing a sentence ("Ora pro nobis beáte N. R. Ut digni", "sancto suo N.") keeps its full stop"""
    if not names: return t
    t = re.sub(r'\bN\.?(?=\s+(R\.|V\.|—|\*)|\s*$)', '@N@.', t)
    t = re.sub(r'\bN\.(?=[\s,:;])|\bN(?=[,:;])', '@N@', t)
    rules = [(r'(beáti|beátæ|sancti|sanctæ|Mártyris|Confessóris|Patris nostri) @N@', 'gen'),
             (r'(Sancte|beáte|sancte|Sancta|beáta|sancta|Dómini|Christi) @N@', 'voc'),
             (r'(suo) @N@', 'dat'), (r'(amícus) @N@', 'nom')]
    for rx, case in rules: t = re.sub(rx, lambda m: m.group(1) + ' ' + names[case], t)
    if '@N@' in t: raise SystemExit('N. not placed: ' + t[:120])
    return t

def vlines(t):
    return A.vr(re.sub(r'^(X|℣)\.?\s', 'V. ', t.strip()))

def ant_of(t):
    return re.sub(r'^.*?\bAnt\b\.?\s*', '', t, count=1).strip()

# pieces read on the page image (17 Dec 2026, crops at 150 dpi): (pdf page, the piece's first words, [(reader, page)])
EYE = [(1085, 'Deus, qui pópulo tuo ætérnæ salútis beátum Hilárium', [('tribuisti:', 'tribuísti:')]),
       (1984, 'Diléctus Deo et homínibus, cujus memória in benedictióne est', []),
       (1132, 'Deus, qui beátam Maríam, tuæ grátiæ ubertáte', [('cum ipsa consequi', 'cum ipsa cónsequi')]),
       (2024, 'Manum suam apéruit', [('apéruit ínopí,', 'apéruit ínopi,')]),
       (1099, 'Dómine Jesu Christe, qui beátum Andréam', []),
       (1984, 'Euge serve bone, et fidélis, quia in pauca fuísti fidélis, supra multa te constítuam, dicit', [])]

def add(day, H, la, pg, eye=False, note=None, en=None, missing=False):
    for epg, start, fixes in EYE:
        for a, b in fixes:
            if start in la and epg in pg: la = la.replace(a, b)
        if start in la and epg in pg:
            note = (note + '; ' if note else '') + '"%s ..." read on the page image (p. %s, 17 Dec 2026)%s' % (start[:40], book(epg), (': ' + '; '.join('%s → %s' % f for f in fixes)) if fixes else ': as read')
    c = cite(pg, machine=not eye)
    if note: c = (c + '; ' if c else '') + note
    day.add(H, la, cite=c, eye=eye, en=en, missing=missing)

def prep(day, H, head, why, pg=(), note=None):
    c = cite(pg, machine=False).replace(MACH, '') if pg else ''
    if note: c = (c + '; ' if c else '') + note
    day.missing(H, head, why, c)

SEC = psec24.sections()
PS = A.PS
SEPT = ('sept', 'quad', 'pass')

def opening(day, H, e, matins=False):
    if e['season'] not in SEPT:
        A.opening(day, H)                    # SHARED (advent helper, v488): p. 1 (pdf 77), p. 389 (pdf 467)
        li = day.h[H][-1][0]                 # stream24.book() has no number for pdf 77, which is p. 1
        day.k[li] = day.k[li].replace('Brev. S.O.P. 1924, pdf 77;', 'Brev. S.O.P. 1924, p. 1 (pdf 77);')
        return
    return opening_sept(day, H, e, matins)

def opening_sept(day, H, e, matins=False):
    """Matins: "Dicto Pater noster, et Credo, V. Dómine lábia, et V. Deus in adjutórium, Glória Patri. Sicut erat. Allelúia"
    (p. 389, pdf 467), V. Dómine lábia and V. Deus in adjutórium as printed p. 1 (pdf 77); the other Hours as p. 73 (pdf
    151); from Septuagesima "omisso Allelúia dicitur: Laus tibi Dómine, Rex ætérnæ glóriæ" (p. 56, pdf 134)"""
    dia = A.first(S.blocks(77, 77), r'^V\. Deus in adjutórium')
    if matins:
        rub = A.first(S.blocks(467, 467), r'^Dicto Pater noster, et Credo')
        dl = A.first(S.blocks(77, 77), r'^V\. Dómine lábia')
        la = '<h>Incipit</h>\n<n>%s</n>\n' % rub['t'] + '\n'.join(A.vr(dl['t'])) + '\n'
        pg = [rub['pg'], dl['pg'], dia['pg']]
    else:
        rub = A.first(SEC[('f2', 'prim')], r'^Dicto secreto Pater noster')
        la = '<h>Incipit</h>\n<n>%s</n>\n' % rub['t']; pg = [rub['pg'], dia['pg']]
    la += '\n'.join(A.vr(re.sub(r' Glória Patri.*$', '', dia['t'])))
    gl = re.search(r'(Glória Patri.*?Amen\.)', dia['t']).group(1)
    la += '\n' + gl
    if e['season'] in SEPT:
        lt = A.first(S.blocks(134, 134), r'^¶ A Septuagesima vero usque')
        la += '\n<n>%s</n>\nLaus tibi Dómine, Rex ætérnæ glóriæ.' % lt['t'].lstrip('¶ ').split(':')[0]
        pg.append(lt['pg'])
    else:
        la += '\nAllelúia.'
    add(day, H, la, pg)

def invitatory(day, inv, names):
    """the Invitatory with Psalm 94 (pp. 56-57, pdf 134-135: the repetitions as printed there)"""
    it = subst(re.sub(r'^Invitatorium\s+', '', inv['l'][0]).strip(), names)
    it = re.sub(r'\s*Quo dicto.*$', '', it)
    it = re.sub(r':\s*\*', ': *', it)
    full, part = it.replace('* ', '').replace('*', ''), it.split('*')[-1].strip()
    ps94 = PS['94:1']
    L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + it]
    for kind, l in ps94['lines']:
        if kind == 'v': L.append(l)
        elif 'integrum' in l: L.append('<r>Ant.</r> ' + full)
        elif 'altera' in l: L.append('<r>Ant.</r> ' + part[0].upper() + part[1:])
    add(day, 'Matutinum', '\n'.join(L), inv['pg'] + ps94['pages'], note=inv.get('note'))

def hymn_add(day, H, hy, note=None):
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hy['l']), hy['pg'], eye=hy.get('eye', False), note=hy.get('note') or note)

def feria_noct(f, place=1):
    """the Psalter's Matins of the feria (pp. 4-?): three nocturns of [(psalm key, antiphon, page)] and the versicle "In Festis
    novem Lectionum" (I, II) / "In feriali Officio per Annum et in Festis" (III); Feria IV: the III Nocturn of the I place
    (§ XII.6, p. [22]: "ultimæ tres Antiphonæ cum Psalmis ad Matutinum Feriæ IV ... semper sumuntur de I Loco")"""
    M = SEC[(f, 'mat')]
    idx = [k for k, b in enumerate(M) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])]
    out = []
    for n in range(3):
        a = idx[n]; b = idx[n + 1] if n + 1 < len(idx) else len(M)
        nb = M[a:b]
        pss = A.section_psalms(nb, 'pa')
        vrx = r'^In Festis novem Lectio\s?num' if n < 2 else r'^In feriali Officio per An+um et in Festis'
        vi = A.first(nb, vrx)
        vb = nb[nb.index(vi) + 1]
        vt = vb['t']
        if not re.search(r'\sR\. ', vt): vt += ' ' + nb[nb.index(vi) + 2]['t']
        out.append((pss, P([vt], [vb['pg'], vi['pg']])))
    return out

def psalm_add(day, H, k, ant, apg, first_in_hour=False, note=None, en_pre=''):
    la, en, pg, r = A.psalm_rows(k, ant, apg)
    if first_in_hour: la, en = '<h>Psalmi</h>\n' + la, '<h>Psalms</h>\n' + en
    add(day, H, la, pg, note=note, en=en)

def group_psalms(day, H, keys, ant, apg, note=None, pre_note=None):
    """psalms said under one antiphon (the minor Hours): the antiphon before the first and after the last"""
    for n, k in enumerate(keys):
        la, en, pg, r = A.psalm_rows(k)
        if n == 0:
            la = '<h>Psalmi</h>\n' + ('<n>%s</n>\n' % pre_note if pre_note else '') + '<r>Ant.</r> %s\n' % ant + la
            en = '<h>Psalms</h>\n' + ('<n>%s</n>\n' % A.EN_PREP if pre_note else '') + A.english('<r>Ant.</r> ' + ant)[0] + '\n' + en
        if n == len(keys) - 1: la += '\n<r>Ant.</r> ' + ant; en += '\n' + A.english('<r>Ant.</r> ' + ant)[0]
        add(day, H, la, pg + ([apg] if apg else []), note=note, en=en)

# ------------------------------------------------------------------ the Matins
def bened9():
    """the nine benedictions of an Office of nine lessons, as printed in the Matins of the I Sunday after the Octave of the
    Epiphany (pp. 389-393, pdf 467-471): "Hæc Benedictio et octo sequentes erunt dicendæ ante Lectiones Matutinarum eo ordine
    quo positæ sunt, quandocumque novem dicuntur Lectiones" (p. 390, pdf 468); before the seventh "Si non sequitur Homilia ...
    Ille nos benedícat ... Si autem sequatur Homilia ... Evangélica léctio" (p. 392, pdf 470)"""
    bl = S.blocks(467, 471)
    out = []
    for b in bl:
        m = re.search(r'Benedictio (.*?) R\. Amen\.', b['t'])
        if not m or b['t'].startswith('¶ Si'): continue
        out.append((m.group(1).replace('Benedictionóne', 'Benedictióne'), b['pg']))     # the reader's slip, p. 389 (pdf 467)
    nh = next(b for b in bl if b['t'].startswith('¶ Si non sequitur Homilia'))
    ho = next(b for b in bl if b['t'].startswith('¶ Si autem sequatur Homilia'))
    seven = {False: (re.search(r'Benedictio (.*?) R\. Amen', nh['t']).group(1), nh['pg']),
             True: (re.search(r'Benedictio (.*?) R\. Amen', ho['t']).group(1), ho['pg'])}
    if len(out) != 8: raise SystemExit('benedictions: %d found' % len(out))
    return out[:6], seven, out[6:]

def bened3():
    """three lessons: the benedictions of the III Nocturn (ruling 16 Dec 2026, Q9 settled), as printed pp. 392-393 (pdf 470-471)"""
    b6, seven, b89 = bened9()
    return seven, b89

def te_deum():
    bl = S.blocks(85, 86)
    i = next(k for k, b in enumerate(bl) if b['t'].startswith('Te Deum laudámus'))
    j = next(k for k, b in enumerate(bl) if b['t'].startswith('Hic nunquam dicitur'))
    L = ['<h>Te Deum</h>']
    for b in bl[i:j + 1]:
        L.append('<n>%s</n>' % b['t'] if b['t'].startswith('Hic ') else b['t'])
    return '\n'.join(L), [b['pg'] for b in bl[i:j + 1]]

PATER = None
def pater_ne_nos():
    b = A.first(S.blocks(467, 467), r'^Post V\. dicto Pater noster secreto')
    t = b['t']
    m = re.match(r'^(.*?alte:)\s*(Et ne nos.*?)\s*R\.\s*(Sed líbera.*)$', t)
    return '<n>%s</n>\n<r>℣.</r> %s\n<r>℟.</r> %s' % (m.group(1), m.group(2), m.group(3)), b['pg']

def lesson_text(les, names=None):
    """a lesson as printed, with the clausula Tu autem (p. 390, pdf 468: "Per hanc clausulam Tu autem, terminantur semper
    Lectiones ...") and R. Deo grátias"""
    lines = [subst(l, names) for l in les['l']]
    last = lines[-1]
    note = None
    if re.search(r'Tu autem Dómine miserére nostri\.?\s*R\. Deo grátias\.?$', last):
        lines[-1] = re.sub(r'\s*R\. Deo grátias\.?$', '', last); lines.append('<r>℟.</r> Deo grátias.')
    else:
        lines[-1] = last + ' ' + A.TU; lines.append('<r>℟.</r> Deo grátias.'); note = A.TU_NOTE
    return lines, note

def matins(day, O, e):
    H = 'Matutinum'
    names = O.get('names')
    opening(day, H, e, matins=True)
    invitatory(day, O['inv'], names)
    hymn_add(day, H, O['hymn_mat'])
    b6, seven, b89 = bened9()
    for n in range(3):
        pss, V = O['noct'][n]
        for i, (k, a, apg) in enumerate(pss):
            if isinstance(k, dict):       # a psalm named by the Proper / Common, said from the Psalter's printing
                la, en, pg, r = A.psalm_rows(k['key'], a, apg)
                if i == 0 and n == 0: la, en = '<h>Psalmi</h>\n' + la, '<h>Psalms</h>\n' + en
                add(day, H, ('<h>Nocturnus %s</h>\n' % ['I', 'II', 'III'][n] if i == 0 else '') + la, pg + k.get('pg', []), note=k.get('note'),
                    en=('<h>Nocturn %s</h>\n' % ['I', 'II', 'III'][n] if i == 0 else '') + en)
            else:
                la, en, pg, r = A.psalm_rows(k, a, apg)
                add(day, H, ('<h>Nocturnus %s</h>\n' % ['I', 'II', 'III'][n] if i == 0 else '') + la, pg + (pss.note if hasattr(pss, 'note') else []),
                    note=O.get('noct_note'), en=('<h>Nocturn %s</h>\n' % ['I', 'II', 'III'][n] if i == 0 else '') + en)
        add(day, H, '\n'.join(vlines(subst(V['l'][0], names))), V['pg'], note=V.get('note') or O.get('noct_note'))
        A.pater_ante_lectionem(day, H)       # SHARED (advent helper, v488): p. 389 (pdf 467), ends "Jube domne benedícere."
        for j in range(3):
            num = 3 * n + j + 1
            les = O['lessons'][num]
            if num == 7:
                hom = any(re.match(r'^<r>(Homil|Léctio sancti Evang)', l) for l in les['l'])
                bt, bp = seven[hom]
            else:
                bt, bp = (b6[num - 1] if num <= 6 else b89[num - 8])
            # p. 390 (pdf 468): "Jube domne benedícere omnibus semper præmittitur Benedictionibus" (before j, iv, vij it ends the row above)
            add(day, H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if j else '') + '%s\n<r>℟.</r> Amen.' % bt, [bp] + ([468] if j else []),
                note='; '.join(x for x in ('the reader\'s slip corrected: Benedictionóne → Benedictióne' if num == 1 else None,
                                           '"Jube domne benedícere" by p. 390 (pdf 468): "omnibus semper præmittitur Benedictionibus"' if j else None) if x) or None)
            lines, tnote = lesson_text(les, names)
            nt = '; '.join(x for x in (les.get('note'), tnote) if x)
            add(day, H, '<h>Lectio %s</h>\n' % ROMN[num] + '\n'.join(lines), les['pg'], eye=les.get('eye', False), note=nt or None)
            r = O['resp'][num]
            add(day, H, '<h>Responsorium %s</h>\n' % ROMN[num] + '\n'.join(A.resp_lines(subst(r['l'][0], names))), r['pg'], note=r.get('note'))
    if e['teDeum']:
        la, pg = te_deum()
        add(day, H, la, pg, note='Te Deum after the ninth responsory: "Canticum ... quod dicendum erit post nonum R." (p. 9, pdf 85); said by %s' % O.get('tedeum_rule', 'the engine'))
    elif e['cls'] in ('SD', 'S') and e['lessons'] == 9:
        # § XVI.1 (pp. [25]-[26]), for the Semiduplex by § XVII: "Te Deum semper dicatur, nisi a Septuagesima usque ad Dominicam in
        # Ramis Palmarum; et tunc loco ejus nonum Responsorium repetatur usque ad Versum exclusive"
        r = O['resp'][9]
        first = A.resp_lines(subst(r['l'][0], names))[0]
        add(day, H, '<n>Te Deum semper dicatur, nisi a Septuagesima usque ad Dominicam in Ramis Palmarum; et tunc loco ejus nonum Responsorium repetatur usque ad Versum exclusive.</n>\n' + first, r['pg'],
            note='§ XVI.1 (pp. [25]-[26]), for the Semiduplex by § XVII (p. [26]): "Te Deum semper dicatur, nisi a Septuagesima usque ad Dominicam in Ramis Palmarum; et tunc loco ejus nonum Responsorium repetatur usque ad Versum exclusive"')

# ------------------------------------------------------------------ Lauds, the Hours, Vespers
def zach(): return next(k for k, r in PS.items() if r['head'].startswith('Canticum Zachari'))
def magn(): return next(k for k, r in PS.items() if r['head'].startswith('Canticum B. Mari') and r['pages'][0] == 168)

def oratio_add(day, H, O, dv=True):
    o = O['oratio']
    la = '<h>Oratio</h>\n' + ('<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' if dv else '') + subst(o['l'][0], O.get('names'))
    add(day, H, la, o['pg'] + ([149] if dv else []), note=o.get('note'), eye=o.get('eye', False))

def cap_add(day, H, cap, names=None):
    add(day, H, '<h>Capitulum</h>\n' + '\n'.join(subst(l, names) for l in cap['l']), cap['pg'], note=cap.get('note'), eye=cap.get('eye', False))

def v_add(day, H, V, names=None):
    add(day, H, '\n'.join(vlines(subst(V['l'][0], names))), V['pg'], note=V.get('note'))

def cant_add(day, H, which, ant, names=None):
    k = zach() if which == 'B' else magn()
    a = subst(ant_of(ant['l'][0]), names)
    la, en, pg, r = A.psalm_rows(k, a, None)
    head = '<h>Canticum: %s</h>\n' % ('Benedictus' if which == 'B' else 'Magnificat')
    add(day, H, head + la, pg + ant['pg'], note=ant.get('note'), en=head.replace('Canticum', 'Canticle') + en)

def lauds(day, O, e, f):
    H = 'Laudes'
    al = O['ante_laudes']
    add(day, H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vlines(subst(re.sub(r'^Ante Laudes\.?\s*', '', al['l'][0]), O.get('names')))), al['pg'], note=al.get('note'))
    opening(day, H, e)
    lp = O['laud_psalms']          # [(key, antiphon, page)]
    for n, (k, a, apg) in enumerate(lp):
        la, en, pg, r = A.psalm_rows(k, a, apg)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en), note=O.get('laud_note'))
    cap_add(day, H, O['laud_cap'], O.get('names'))
    hymn_add(day, H, O['laud_hymn'])
    v_add(day, H, O['laud_V'], O.get('names'))
    cant_add(day, H, 'B', O['bened'], O.get('names'))
    oratio_add(day, H, O)
    for m in O.get('mem_laud', []): memoria_add(day, H, m)
    A.conclusion(day, H)

def feria_hour(f, hk):
    """the psalms of a minor Hour of the feria and the antiphon 'Per Annum' printed with them"""
    Q = SEC[(f, hk)]
    pss = A.section_psalms(Q, 'pa')
    return [k for k, _, _ in pss], pss[-1][1], pss[-1][2]

def prime(day, O, e, f):
    H = 'Prima'
    opening(day, H, e)
    D = SEC[('dom', 'prim')]
    P_ = SEC[(f, 'prim')]
    hy = A.blocks_between(P_, r'^(AD PRIMAM )?Hymnus$', r'^Psalm|^P\w*lmus')
    hl, hp = A.lines_of(hy[1:])
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    keys, ant, apg = O['prime_psalms']
    group_psalms(day, H, keys, ant, apg, note=O.get('prime_note'), pre_note=O.get('prime_pre'))
    cap = A.first(D, r'^Capitulum I Tim'); capt = D[D.index(cap) + 1]
    rub = A.first(D, r'^¶ Capitulum Regi sæculórum dicatur ad Primam')
    add(day, H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), re.sub(r'\s*R\. Deo grátias\.$', '', capt['t'])) + '\n<r>℟.</r> Deo grátias.',
        [cap['pg'], capt['pg'], rub['pg']], note='"Capitulum Regi sæculórum dicatur ad Primam omnibus Dominicis et Festis etiam trium Lectionum" (p. 32, pdf 108)')
    rr = A.first(D, r'^R\. Jesu Christe Fili Dei vivi')
    add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(rr['t'])), [rr['pg']])
    vx = A.first(D, r'^V\. Exsúrge')
    add(day, H, '\n'.join(A.vr(vx['t'])), [vx['pg']])
    if e['preces']['prima']:
        pr = A.blocks_between(D, r'^MODUS DICENDI PRECES AD PRIMAM', r'^¶ Si dictum fuerit')
        pl_, pp = A.lines_of(pr[1:])
        add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Dicto|Deinde)', l) else l for l in pl_), pp)
    else:
        cb = A.blocks_between(D, r'^Deinde, nisi Preces dicendæ fuerint', r'^¶ Quando autem Frater solus')
        L = []
        for b in cb:
            t = b['t']
            if re.match(r'^(Deinde|Chorus|Respondeat|Postea|Quo finito)', t): L.append('<n>%s</n>' % t)
            else: L += [t] if 'R. Amen' not in t else [re.sub(r'\s*R\. Amen\.$', '', t), '<r>℟.</r> Amen.']
        L = [re.sub(r'^Respondeat Prælat\.: Amen\.$', '<r>℟.</r> Amen.', re.sub(r'^<n>(Respondeat Prælat\.: Amen\.)</n>$', r'\1', l)) for l in L]
        add(day, H, '<h>Confiteor</h>\n' + '\n'.join(L), [b['pg'] for b in cb], note='"Deinde, nisi Preces dicendæ fuerint, subditur a Prælato" (p. 32, pdf 108); the Confíteor said by the brother alone (p. 33, pdf 109) not shown')
    ob = A.blocks_between(D, r'^Orémus Oratio', r'^Dóminus vobíscum')
    ol, op = A.lines_of(ob[1:])
    rub2 = A.first(D, r'^¶ Si dictum fuerit Capitulum Regi')
    add(day, H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ' '.join(ol), op + [rub2['pg']],
        note='"Si dictum fuerit Capitulum Regi sæculórum, dicatur Oratio In hac hora, ut supra" (p. 33, pdf 109)')
    A.conclusion(day, H, terminandi=False)
    pretiosa(day, O, e)

def pretiosa(day, O, e):
    H = 'Prima'
    PR = SEC[('dom', 'pret')]
    pb = A.blocks_between(PR, r'^Finitis quæ de Martyrologio', r'^Postea dicto Jube')
    pl_, pp = A.lines_of(pb)
    add(day, H, '<h>Ad Pretiosa</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Finitis|Hic |Deinde|Oratio absque)', l) else l for l in pl_), pp)
    jb = A.first(PR, r'^Postea dicto Jube Domne')
    ev = O.get('pretiosa')            # 'regula' on ferias; else the Gospel of the feast or Sunday
    if ev == 'regula':
        reg = A.first(PR, r'^¶ Si vero de Regula')
        add(day, H, '<n>%s</n>\n<n>%s</n>' % (O['pretiosa_rub'][0], reg['t']), [O['pretiosa_rub'][1], reg['pg']])
        prep(day, H, 'Lectio de Regula', 'the reading of the Rule is not printed in the Breviary')
    else:
        rub = A.first(S.blocks(473, 473), r'^¶ De Evangelio occurrente')
        m = re.match(r'^(.*?)(Divínum auxílium máneat semper nobíscum\.) R\. Amen\.$', jb['t'])
        add(day, H, '<n>%s</n>\nJube domne benedícere.\n%s\n<r>℟.</r> Amen.' % (m.group(1).strip(), m.group(2)), [jb['pg'], rub['pg']],
            note='"De Evangelio occurrente legendum est omnibus diebus Dominicis, et festis Simplicibus et supra" (p. 395, pdf 473)')
        if isinstance(ev, dict):
            lines, tn = lesson_text(ev)
            add(day, H, '<h>Evangelium</h>\n' + '\n'.join(lines), ev['pg'], note=ev.get('note'))
        else:
            # the Gospel of the feast is not printed in the Proper of the Saints: p. 21 (pdf 99) "Fratres qui extra Chorum aut
            # Capitulum sunt, si Evangelium proprium in promptu non habuerint, dicant: Secúndum Joánnem. Cap 1 In princípio ..."
            # (the lead, 17 Dec 2026)
            PR2 = S.blocks(99, 99)
            fr = A.first(PR2, r'^¶ Fratres qui extra Chorum'); sj = A.first(PR2, r'^Secúndum Joánnem'); ip = A.first(PR2, r'^In princípio erat Verbum')
            t = re.sub(r'\s*R\. Deo grátias\.$', '', ip['t'])
            add(day, H, '<h>Evangelium</h>\n<n>%s</n>\n<r>%s</r>\n%s\n<r>℟.</r> Deo grátias.' % (fr['t'].lstrip('¶ '), sj['t'], t), [fr['pg'], sj['pg'], ip['pg'], rub['pg']],
                note='"semper legatur de Evangelio festi" (p. 395, pdf 473); the Gospel of the feast is not printed in the Breviary, so the text the book gives for this case, p. 21 (pdf 99)')
    eb = A.blocks_between(PR, r'^Finita Lectione dicatur', r'^Psalmus 116')
    el, ep = A.lines_of(eb)
    add(day, H, '\n'.join(('<n>%s</n>' % l) if l.startswith('Finita') else l for l in el), ep)
    for k, a, apg in A.section_psalms(PR, 'pa'):
        la, en, pg, r = A.psalm_rows(k)
        add(day, H, la, pg, en=en)
    fb = A.blocks_between(PR, r'^V\. Osténde nobis', r'^Fidélium ánimæ', incl_end=True)
    fl = []
    for b in fb:
        t = b['t']
        if t.startswith('Si non sequatur'): fl.append('<n>%s</n>' % t)
        elif t.startswith('Orémus'): fl.append('Orémus.')
        elif re.match(r'^(V\.|Dóminus vobíscum)', t): fl += A.vr(t if t.startswith('V.') else 'V. ' + t)
        elif t.startswith('Fidélium'): fl += A.vr('V. ' + t)
        else: fl.append(t)
    add(day, H, '\n'.join(fl), [b['pg'] for b in fb])

HOURS = (('Tertia', 'tert'), ('Sexta', 'sext'), ('Nona', 'non'))
def minor(day, O, e, f):
    HYM = {'tert': ('dom', 'tert'), 'sext': ('dom', 'sext'), 'non': ('dom', 'non')}
    for H, hk in HOURS:
        opening(day, H, e)
        hb = A.blocks_between(SEC[HYM[hk]], r'^(AD \w+ )?Hymnus$', r'(^|\s)Amen\.?$', incl_end=True)
        hl, hp = A.lines_of(hb[1:])
        hl[0] = re.sub(r'^R ector\b', 'Rector', hl[0])
        if hl[-1] == 'Amen': hl[-1] = 'Amen.'
        add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
        keys, ant, apg = O['hour_psalms'][hk]
        group_psalms(day, H, keys, ant, apg, note=O.get('hour_note'))
        h = O['hours'][hk]
        cap_add(day, H, h['cap'], O.get('names'))
        add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(subst(h['rbr']['l'][0], O.get('names')))), h['rbr']['pg'], note=h['rbr'].get('note'))
        v_add(day, H, h['V'], O.get('names'))
        oratio_add(day, H, O)
        A.conclusion(day, H)

def vespers(day, e, f, psal, VO, mems):
    """psal: [(key, antiphon, page)] of the psalms (with their note); VO: the Office from the chapter on (cap, resp, hymn, V,
    magn, oratio, names)"""
    H = 'Vespera'
    opening(day, H, e)
    keys, note = psal
    for n, (k, a, apg) in enumerate(keys):
        if a is None: continue
        la, en, pg, r = A.psalm_rows(k, a, apg)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en), note=note)
    cap_add(day, H, noted(VO['cap'], VO.get('divide')) if VO.get('divide') else VO['cap'], VO.get('names'))
    if VO.get('resp'):
        add(day, H, '<h>Responsorium</h>\n' + '\n'.join(A.resp_lines(subst(VO['resp']['l'][0], VO.get('names')))), VO['resp']['pg'], note=VO['resp'].get('note'))
    hymn_add(day, H, VO['hymn'])
    v_add(day, H, VO['V'], VO.get('names'))
    cant_add(day, H, 'M', VO['magn'], VO.get('names'))
    oratio_add(day, H, VO)
    for m in mems: memoria_add(day, H, m)
    A.conclusion(day, H)

def memoria_add(day, H, m):
    """m: {'title', 'ant': piece, 'V': piece, 'oratio': piece, 'names', 'note'} or {'title', 'missing': why}"""
    if m.get('missing'):
        prep(day, H, 'Memoria ' + m['title'], m['missing'], m.get('pg', ()), m.get('note')); return
    nm = m.get('names')
    a = subst(ant_of(m['ant']['l'][0]), nm)
    v = vlines(subst(m['V']['l'][0], nm))
    la = '<h>Memoria %s</h>\n<r>Ant.</r> %s\n%s\nOrémus.\n%s' % (m['title'], a, '\n'.join(v), subst(m['oratio']['l'][0], nm))
    notes = [x for x in (m.get('note'), m['ant'].get('note'), m['V'].get('note'), m['oratio'].get('note')) if x]
    add(day, H, la, m['ant']['pg'] + m['V']['pg'] + m['oratio']['pg'], note='; '.join(notes) or None, eye=m.get('eye', False))

# ------------------------------------------------------------------ the Commons
def noted(p, note):
    if p is None: return None
    q = dict(p); q['note'] = (q['note'] + '; ' if q.get('note') else '') + note if note else q.get('note'); return q

def laud_ants(part):
    """the five antiphons "AD LAUDES ET PER HORAS ANTIPHONÆ" (1. ... 5.), each with the blocks that continue it"""
    out = []
    for i, b in enumerate(part):
        if re.match(r'^[1-5I]\.\s', b['t']):
            rb = run_on(part, i, stop=STOP)
            t = re.sub(r'^[1-5I]\.\s*', '', join_blocks(rb))
            t = re.sub(r'\s*Psalmus .*$', '', t)
            out.append(P([t], [x['pg'] for x in rb]))
    return out

def common(u, label):
    """the standard pieces of a Common (u = parts), each noted with the Common's name"""
    C = {'label': label}
    def g(k, v):
        if v is not None: C[k] = noted(v, None)
    v1 = u.get('v1', [])
    g('v1_ant', piece_after(v1, r'[Ss]uper Psalmos Ant', strip=r'^.*?[Ss]uper Psalmos Ant\.?\s*'))
    g('v1_cap', piece_cap(v1)); g('v1_hymn', piece_hymn(v1)); g('v1_V', piece_after(v1, r'^(V|X)\. ')); g('v1_magn', piece_after(v1, r'^Ad Magn[ií]ficat'))
    if v1:
        r = piece_after(v1, r'^R\. ', stop=r'^(Hymnus|V\.|Ad |Oratio|¶)')
        if r: C['v1_resp'] = r
    for part in ('v1', 'head', 'mat'):
        if part in u and 'oratio' not in C:
            o = piece_oratio(u[part])
            if o: C['oratio'] = o
    if 'mat' in u:
        g('inv', piece_after(u['mat'], r'^Invitatorium'))
        hy = piece_hymn(u['mat'])
        if hy and not hy.get('cue'): C['mat_hymn'] = hy
    C['L'] = {}; C['R'] = {}
    for n, part in enumerate(('n1', 'n2', 'n3')):
        if part not in u: continue
        try:
            for x in nlessons(u[part], 3 * n + 1): C["L"][3 * n + ROMN_I[x["n"]] + 1] = x
        except SystemExit: pass
        for k, v in nresps(u[part], 3 * n + 1).items(): C['R'][k] = v
        al = piece_after(u[part], r'^Ante Laudes')
        if al: C['ante_laudes'] = al
    if 'laud' in u:
        la = laud_ants(u['laud'])
        if len(la) == 5: C['laud_ants'] = la
        g('laud_cap', piece_cap(u['laud'])); g('laud_hymn', piece_hymn(u['laud'])); g('laud_V', piece_after(u['laud'], r'^(V|X)\. '))
        g('bened', piece_after(u['laud'], r'^Ad Benedictus'))
    for hk in ('tert', 'sext', 'non'):
        if hk in u:
            C[hk] = {'cap': piece_cap(u[hk]), 'rbr': piece_after(u[hk], r'^R\. '), 'V': piece_after(u[hk], r'^(V|X)\. ')}
    if 'v2' in u:
        g('v2_magn', piece_after(u['v2'], r'^Ad Magn[ií]ficat'))
        a = [b for b in u['v2'] if re.match(r'^(Super Psalmos )?Ant\.', b['t'])]
        if a: C['v2_ant'] = P([ant_of(a[0]['t'])], [a[0]['pg']])
        c = piece_cap(u['v2'])
        if c and not c.get('cue'): C['v2_cap'] = c
    return C
ROMI = {'j': 1, 'i': 1, 'ij': 2, 'ii': 2, 'iij': 3, 'iii': 3, 'iv': 4, 'v': 5, 'vj': 6, 'vi': 6, 'vij': 7, 'vii': 7, 'viij': 8, 'viii': 8, 'ix': 9}
ROMN_I = {'j': 0, 'ij': 1, 'iij': 2, 'iv': 0, 'v': 1, 'vj': 2, 'vij': 0, 'viij': 1, 'ix': 2}

_C = {}
def CP():
    """Commune unius Confessoris Pontificis, pp. 75*-87* (pdf 1975-1987)"""
    if 'CP' in _C: return _C['CP']
    u = parts(seg(1975, 1987, r'^COMMUNE UNIUS CONFESSORIS PONTIFICIS', r'^IN FESTO TRIUM LECTIONUM'))
    C = common(u, 'Commune unius Confessoris Pontificis')
    v1 = u['v1']
    i = find(v1, r'^¶ Si in aliquo die celebretur Officium alicujus Confessoris')
    var = []
    for b in v1[i + 1:]:
        if re.match(r'^Ob sacrum cujus', b['t']): break
        var.append(b)
    full = C['v1_hymn']['l']
    k = next(n for n, l in enumerate(full) if l.startswith('Ob sacrum cujus'))
    C['v1_hymn_nn'] = P([b['t'].rstrip(',') if n == 0 else b['t'] for n, b in enumerate(var)] + full[k:], [v1[i]['pg']] + [b['pg'] for b in var] + C['v1_hymn']['pg'],
                        note='"Si in aliquo die celebretur Officium alicujus Confessoris, et non sit natalis ipsius, præfatus Hymnus ita inchoetur: Iste Conféssor Dómini sacrátus / Sóbrius, castus fuit et quiétus, / Vita dum præsens vegetávit ejus / Córporis artus. / Ob sacrum cujus, etc., ut supra" (p. 75*, pdf 1975; read on the page image)')
    C['tert']['cap'] = C['laud_cap']
    C['v2_cap'] = C['v1_cap']; C['v2_hymn'] = C['v1_hymn']; C['v2_V'] = C['v1_V']
    _C['CP'] = C
    return C

def DOC():
    """Commune unius Doctoris, pp. 88*-90* (pdf 1988-1991): "Omnia fiant ut in Communi unius Confessoris Pontificis, pag. 75* et
    sequentibus, præter hic notata" (p. 88*)"""
    u = parts(seg(1988, 1991, r'^UNIUS DOCTORIS', r'^COMMUNE UNIUS CONFESSORIS NON'))
    return common(u, 'Commune unius Doctoris')

def CNP():
    """Commune unius Confessoris non Pontificis, pp. 91*-96*: "Omnia fiant ut in Communi unius Confessoris Pontificis pag. 75*
    et sequentibus, præter hic posita" (p. 91*)"""
    u = parts(seg(1991, 1997, r'^COMMUNE UNIUS CONFESSORIS NON PONTIFICIS', r'^¶? ?Aliud Evangelium'))
    return common(u, 'Commune unius Confessoris non Pontificis')

def MP():
    """Commune unius Martyris Pontificis, pp. 42*-52* (pdf 1942-1952)"""
    if 'MP' in _C: return _C['MP']
    u = parts(seg(1942, 1953, r'^COMMUNE UNIUS MARTYRIS PONTIFICIS', r'^IN FESTO$|^IN FESTO TRIUM'))
    C = common(u, 'Commune unius Martyris Pontificis')
    C['tert']['cap'] = C['laud_cap']
    _C['MP'] = C
    return C

def MNP():
    """Commune unius Martyris non Pontificis, pp. 53*-57* (pdf 1953-1957)"""
    u = parts(seg(1953, 1957, r'^UNIUS MARTYRIS$', r'^¶? ?Aliud Evangelium'))
    return common(u, 'Commune unius Martyris non Pontificis')

# ------------------------------------------------------------------ the Proper of the Time (lessons of the I Nocturn on feasts)
def week1_feria(name):
    """a feria of the week after the I Sunday after the Octave of the Epiphany (pp. 398-406, pdf 476-484)"""
    nxt = {'FERIA SECUNDA': 'FERIA TERTIA', 'FERIA TERTIA': 'FERIA QUARTA', 'FERIA QUARTA': 'FERIA QUINTA', 'FERIA QUINTA': 'FERIA SEXTA',
           'FERIA SEXTA': 'SABBATO', 'SABBATO': 'DOMINICA SECUNDA'}[name]
    return seg(476, 485, r'^%s$' % name, r'^%s' % nxt)

FER_NAME = {'f2': 'FERIA SECUNDA', 'f3': 'FERIA TERTIA', 'f4': 'FERIA QUARTA', 'f5': 'FERIA QUINTA', 'f6': 'FERIA SEXTA', 'sab': 'SABBATO'}
RUB460 = ('"Quando in Festis infra hanc hebdomadam in I Nocturno dicendæ sunt Lectiones de Feria, Responsoria sumuntur ex hebdomada '
          'sequenti secundum ordinem Feriarum" (p. 382, pdf 460)')

def wd(date):
    return A.FERIA[datetime.date.fromisoformat(date).weekday()]

def common_names(**kw): return kw

def mem_conf_order(hour, n):
    """the antiphon and versicle of the n-th (0-based) of several Memoriae of Confessors (pp. 76*, 84*, 87*): which entry of
    the printed list"""
    raise NotImplementedError

# ------------------------------------------------------------------ assembling a day
def build(date, e, O, VESP):
    """O: the Office of the day (Matins to None); VESP: (psalms, Office from the chapter, memoriae)"""
    f = wd(date)
    day = A.Day(date, e)
    matins(day, O, e)
    lauds(day, O, e, f)
    prime(day, O, e, f)
    minor(day, O, e, f)
    vespers(day, e, f, *VESP)
    fc = 'dom' if e['completorium']['psalms'] == 'dom' else f
    A.compline(day, SEC, e, fc)
    for q in O.get('questions', []) + VESP[1].get('questions', []): day.question(*q[:4], **(q[4] if len(q) > 4 else {}))
    return day

def feria_psalms_hours(f):
    return {'tert': feria_hour(f, 'tert'), 'sext': feria_hour(f, 'sext'), 'non': feria_hour(f, 'non')}

def duplex_base(date, f, C, note_rub):
    """an Office of nine lessons by § XII.6 (p. [22]-[23]): "Antiphonæ vero, Psalmi et Versus trium Nocturnorum ... de Feria
    occurrenti ... Ad Laudes et ad Vesperas Antiphonæ cum Psalmis de Feria ... Ad Horas minores et Completorium Antiphonæ cum
    Psalmis semper de Feria currenti"; § XII.6: "omnes Antiphonæ cum Psalmis ad Laudes ... semper sumuntur de I Loco" """
    O = {}
    O['noct'] = feria_noct(f)
    O['noct_note'] = 'psalms, antiphons and versicles of the feria by § XII.6 (p. [23])'
    O['laud_psalms'] = A.section_psalms(SEC[(f, 'laud1')], 'pa')
    O['laud_note'] = 'Lauds of the feria, I place, by § XII.6 (pp. [22]-[23])'
    O['prime_psalms'] = feria_hour(f, 'prim')
    O['hour_psalms'] = feria_psalms_hours(f)
    O['prime_note'] = O['hour_note'] = 'psalms and antiphon of the feria by § XII.6 (p. [23]): "Ad Horas minores ... Antiphonæ cum Psalmis semper de Feria currenti"'
    return O

def vesp_feria_psalms(f):
    pss = [x for x in A.section_psalms(SEC[(f, 'vesp')], 'pa') if not x[0].startswith('C:')]
    return pss, 'psalms and antiphons of the feria by § XII.6 (p. [23]): "Ad Laudes et ad Vesperas Antiphonæ cum Psalmis de Feria"'

def proper_head(bl):
    """the opening of a feast in the Proper of the Saints: its prayer ("Duplex Oratio" | text), the Memoriae printed with it
    ("In j Vesperis et Laudibus Memoria S. N." | Oratio | text) and its rubrics"""
    out = {'mems': [], 'rub': []}
    i = 0
    while i < len(bl):
        t = bl[i]['t']
        if re.search(r'(^|\s)\(?Oratio\)?$', t) and 'oratio' not in out and not out['mems']:
            rb = run_on(bl, i + 1, STOP[:-1] + r'|In |Item |Ante Dom|Utrumque|Omnia )'); out['oratio'] = P([join_blocks(rb)], [bl[i]['pg']] + [b['pg'] for b in rb]); i += 1 + len(rb); continue
        m = re.search(r'Memoria (S\..*?|SS\..*?|B\..*?)\.?$', t)
        if m and re.search(r'Vesperis|Laudibus', t):
            j = find(bl, r'^Oratio$', i)
            rb = run_on(bl, j + 1, STOP[:-1] + r'|In |Item |Ante Dom|Utrumque|Omnia )')
            out['mems'].append({'title': m.group(1), 'rub': P([t], [bl[i]['pg']]), 'oratio': P([join_blocks(rb)], [bl[j]['pg']] + [b['pg'] for b in rb])})
            i = j + 1 + len(rb); continue
        if t.startswith(('¶', 'Ante Dom', 'Utrumque', 'Omnia', 'Ad Laudes', 'Ad Horas')) or 'Lectiones' in t: out['rub'].append(bl[i])
        i += 1
    return out

def plures(part, start_rx, C):
    """the list "Si contingat fieri plures Memorias ... Pro j Memoria dicatur Ant. ...; Versiculi autem hoc ordine dicantur:
    I V. ...": [(antiphon piece, versicle piece)] for the first, second and third Memoria"""
    i = find(part, start_rx)
    ants = []; vs = []
    every = [C.get('v1_magn'), C.get('v2_magn'), C.get('bened')] + C.get('laud_ants', [])
    for b in part[i + 1:i + 12]:
        m = re.match(r'^Pro (j|ij|iij) Memoria dicatur Ant\. (.*?)[,;:.]?\s*(ut ad|quæ est|$)', b['t'])
        if m:
            inc = plainl(m.group(2))
            full = next((x for x in every if x and plainl(ant_of(x['l'][0])).startswith(inc[:15])), None)
            if full is None and len(m.group(2)) > 40: full = P([m.group(2).rstrip(';:,.') + '.'], [b['pg']])
            ants.append(noted(full, 'by "%s" (%s)' % (b['t'].rstrip(':;,'), cite([b['pg']], False))))
        m = re.match(r'^(I{1,3}) [VX]\. (.*)$', b['t'])
        if m: vs.append(P(['V. ' + m.group(2)], [b['pg']], note='"Versiculi autem hoc ordine dicantur: %s ..." (%s)' % (m.group(1), cite([b['pg']], False))))
    if len(ants) != 3 or len(vs) != 3: raise SystemExit('plures Memorias list at pdf %s: %d antiphons, %d versicles' % (part[i]['pg'], len(ants), len(vs)))
    return list(zip(ants, vs))

def plainl(s): return A.plainl(s)

def mem(title, ant, V, oratio, names=None, note=None):
    return {'title': title, 'ant': ant, 'V': V, 'oratio': oratio, 'names': names, 'note': note}

QMEM = ('The Memoriae of several Confessors (or Martyrs) at one Hour: the antiphons and versicles of the list "Si contingat fieri '
        'plures Memorias de aliis Confessoribus in j Vesperis / in Laudibus / in ij Vesperis ... Pro j Memoria ... Pro ij Memoria ... '
        'Versiculi autem hoc ordine dicantur" (pp. 76*, 84*, 87*; Martyrs pp. 42*-43*, 50*-51*, 53*) are given to the Memoriae of '
        'Confessors at the Hour in their order (the Memoria de præcedenti counted first), so that no antiphon is said twice. '
        'Is this how the rubric is meant when the Office itself is not of a Confessor?')

# ------------------------------------------------------------------ the feasts
NAMES = {
    'S0114': dict(nom='Hilárius', gen='Hilárii', dat='Hilário', acc='Hilárium', voc='Hilári'),
    'S0115': dict(nom='Francíscus', gen='Francísci', dat='Francísco', acc='Francíscum', voc='Francísce'),
    'Maurus': dict(nom='Maurus', gen='Mauri', dat='Mauro', acc='Maurum', voc='Maure'),
    'Paulus': dict(nom='Paulus', gen='Pauli', dat='Paulo', acc='Paulum', voc='Paule'),
}
RUL_N = 'Lead, 17 Dec 2026: decline the printed name by ordinary Latin grammar, with accents as the book accents that name elsewhere; list every form'
RUL_MEM = 'Lead, 17 Dec 2026: read the Common\'s own list in order, counting only the Memoriae of that Common at that Hour; the Office of the day does not count; a preceding feast\'s Memoria counts only if it is of the same Common'
QNAME = ('"N." of the Commons is given as the Saint\'s name in the case the sentence asks (the nominative, genitive and '
         'accusative as printed in the Proper; the dative and vocative formed from them): %s. Confirm.')

def S0114(date, e):
    """S. Hilarii, Duplex (p. 1011, pdf 1085): Commune unius Doctoris (pp. 88*-90*), which is "ut in Communi unius Confessoris
    Pontificis ... præter hic notata" (p. 88*)"""
    f = wd(date)
    C, D = CP(), DOC()
    u = parts(seg(1085, 1087, r'^Die 14 Januarii', r'^Die 15 Januarii'))
    h = proper_head(u['head'])
    nm = NAMES['S0114']
    O = duplex_base(date, f, C, None)
    O['names'] = nm
    cn = 'Commune unius Doctoris p. 88*: "Omnia fiant ut in Communi unius Confessoris Pontificis, pag. 75* et sequentibus, præter hic notata"; Commune unius Confessoris Pontificis'
    O['oratio'] = h['oratio']
    O['inv'] = noted(C['inv'], cn)
    O['hymn_mat'] = noted(C['v1_hymn_nn'], 'not the day of his death: "Migrávit in cælum Idibus Januárii" (lesson vj, p. 1012, pdf 1086)')
    # I Nocturn: "Ante Dom. I post Oct. Epiphaniæ in j Nocturno Lectiones Et ego, fratres, pag. 382" (p. 1011)
    rub = h['rub'][0]
    L1 = nlessons(seg(460, 461, r'^DIE XIV JANUARII', r'^DIE XV JANUARII'), 1)
    R1 = nresps(week1_feria(FER_NAME[f]), 1)
    O['lessons'] = {}; O['resp'] = {}
    for n in range(3):
        O['lessons'][n + 1] = noted(L1[n], 'by "%s" (p. 1011, pdf 1085)' % rub['t'])
        O['resp'][n + 1] = noted(R1[n + 1], 'the responsory of Feria V of the following week by ' + RUB460)
    L2 = nlessons(u['n2'], 4)
    for n in range(3):
        O['lessons'][n + 4] = L2[n]
        O['resp'][n + 4] = noted(C['R'][n + 4], cn + ' (the Commune unius Doctoris prints no responsories in the II Nocturn)')
        O['lessons'][n + 7] = noted(D['L'][n + 7], '"Homilia in Evangelium Vos estis sal terræ, de Communi unius Doctoris, p. 90*" (p. 1012, pdf 1086)')
        O['resp'][n + 7] = noted(D['R'][n + 7], 'Commune unius Doctoris')
    O['ante_laudes'] = noted(C['ante_laudes'], cn)
    for k in ('laud_cap', 'laud_hymn', 'laud_V', 'bened'): O[k] = noted(C[k], cn)
    O['hours'] = {hk: {x: noted(C[hk][x], cn) for x in ('cap', 'rbr', 'V')} for hk in ('tert', 'sext', 'non')}
    O['pretiosa'] = None
    M = MP()
    fx = h['mems'][0]
    O['mem_laud'] = [mem(fx['title'], noted(M['bened'], 'Commune unius Martyris (non Pontificis, p. 53*: "Omnia ut in Communi unius Martyris Pontificis"), Ad Benedictus'),
                         noted(M['laud_V'], 'Commune unius Martyris Pontificis, Lauds'), noted(fx['oratio'], '"%s" (p. 1011)' % fx['rub']['l'][0]))]
    O['questions'] = [(  'Matutinum', 'N.', QNAME % 'Hilário, Hilári (Hilárius, Hilárium, p. 1011-1012)', 'Brev. S.O.P. 1924, pp. 76*, 83*, 1011')]
    # Vespers: of the following feast a capitulo
    nx = S0115_office('2027-01-15', None, only_v1=True)
    VO = dict(nx['v1'])
    VO['divide'] = ('A capitulo de sequenti, et commemoratio præcedentis.', [], 'the engine (js/orank.js, %s): Vespers divided at the chapter, § XII.9 (p. [23]): "Festa Duplicia, in paritate nobilitatis ... in concomitantia dividunt Vesperas a Capitulo"' % e['vesperae'].get('cite', ''))
    cl = plures(C_part('CP', 'v1'), r'^¶ Si contingat fieri plures Memorias de aliis Confessoribus in j Vesperis', C)
    mems = [mem('S. Hilarii Episcopi Confessoris et Ecclesiæ Doctoris', cl[0][0], cl[0][1], h['oratio'], nm, 'de præcedenti'),
            mem(nx['mems'][0]['title'], cl[1][0], cl[1][1], nx['mems'][0]['oratio'], NAMES['Maurus']),
            mem(nx['mems'][1]['title'], cl[2][0], cl[2][1], nx['mems'][1]['oratio'], NAMES['Paulus'])]
    VO['questions'] = [('Vespera', 'Memoriae', QMEM, 'Brev. S.O.P. 1924, pp. 76*, 84*, 87*')]
    return O, (vesp_feria_psalms(f), VO, mems)

def C_part(which, part):
    return {'CP': lambda: parts(seg(1975, 1987, r'^COMMUNE UNIUS CONFESSORIS PONTIFICIS', r'^IN FESTO TRIUM LECTIONUM')),
            'MP': lambda: parts(seg(1942, 1953, r'^COMMUNE UNIUS MARTYRIS PONTIFICIS', r'^IN FESTO$|^IN FESTO TRIUM'))}[which]()[part]

def S0115_office(date, e, only_v1=False):
    """B. Francisci de Capillas Mart. O. P., Duplex (pp. 1012-1014, pdf 1086-1087, 1090): Commune unius Martyris non
    Pontificis (p. 53*: "Omnia ut in Communi unius Martyris Pontificis, praeter hic posita")"""
    M, MN = MP(), MNP()
    u = parts(seg(1086, 1090, r'^B\. FRANCISCI DE CAPILLAS', r'^Die 16 Januarii'))
    h = proper_head(u['head'])
    nm = NAMES['S0115']
    cn = 'Commune unius Martyris non Pontificis p. 53*: "Omnia ut in Communi unius Martyris Pontificis, praeter hic posita"; Commune unius Martyris Pontificis'
    v1 = {'cap': noted(M['v1_cap'], cn), 'resp': noted(M['v1_resp'], cn + ' (§ XVIII.1, p. [26]: the Duplex "incipiet a Capitulo. Post quod habet Responsorium cum Versu et Gloria Patri")'),
          'hymn': noted(M['v1_hymn'], cn), 'V': noted(M['v1_V'], cn), 'magn': noted(M['v1_magn'], cn), 'oratio': h['oratio'], 'names': nm}
    return {'v1': v1, 'mems': h['mems'], 'head': h, 'u': u}

# ------------------------------------------------------------------ running (the same output as assemble24.main)
TITLE = {}
def title(e, date):
    return e['title'] or TITLE.get(e['key'], e['key'])

def write(day, to_data):
    t = title(day.e, day.date) + ' ~ ' + day.e['rank']
    out = {'t': [t], 'tv': [t], 'h': day.h, 'b': day.b, 'k': day.k, 'src': 'b24a'}
    p = os.path.join(HERE, 'dry', day.date[:4], day.date[5:] + '.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if to_data:
        dp = os.path.join(A.DATA, day.date[:4], day.date[5:] + '.json')
        op = os.path.join(HERE, 'orig', day.date[:4], day.date[5:] + '.json')
        if os.path.exists(dp) and not os.path.exists(op):
            os.makedirs(os.path.dirname(op), exist_ok=True); A.shutil.copy(dp, op)
        A.shutil.copy(p, dp)
    return p

def main(argv):
    dates = [a for a in argv if re.match(r'^\d{4}-\d\d-\d\d$', a)]
    to_data = '--data' in argv
    E = {}
    XC = os.path.join(HERE, 'xcheck.json'); QF = os.path.join(HERE, 'questions.json')
    xc = json.load(open(XC, encoding='utf-8')) if os.path.exists(XC) else []
    qs = json.load(open(QF, encoding='utf-8')) if os.path.exists(QF) else []
    for date in dates:
        y = int(date[:4])
        if y not in E: E[y] = A.engine(y)
        e = E[y][date]
        day = DAY(date, e)
        p = write(day, to_data)
        x = A.xcheck(day)
        xc = [r for r in xc if r.get('date') != date] + x
        qs = [r for r in qs if r.get('date') != date] + day.q
        print('%s %s: eye %d, machine %d, missing %d; xcheck %d; questions %d -> %s' % (date, title(e, date), day.n['eye'], day.n['machine'], day.n['missing'], len(x), len(day.q), os.path.relpath(p, A.REPO)))
    json.dump(xc, open(XC, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(qs, open(QF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def handles(e):
    """for assemble24.main(): the days this module builds"""
    return e['date'] >= '2027-01-14' and e['date'] <= '2027-01-31'


# ======================================================================== the feasts of nine lessons by § XII.6, generically
def VMC():
    """Commune unius Virginis Martyris, pp. 99*-111* (pdf 1999-2011)"""
    if 'VM' not in _C:
        u = parts(seg(1999, 2012, r'^COMMUNE UNIUS VIRGINIS MARTYRIS', r'^COMMUNE UNIUS VIRGINIS NON|^UNIUS VIRGINIS NON'))
        _C['VM'] = common(u, 'Commune unius Virginis Martyris'); _C['VMu'] = u
    return _C['VM']

def NVMC():
    """Commune unius nec Virginis nec Martyris, pp. 119*-124* (pdf 2019-2024)"""
    if 'NVM' not in _C:
        u = parts(seg(2019, 2025, r'NEC VIRGINIS NEC MARTYRIS', r'^COMMUNE SANCTORUM'))
        _C['NVM'] = common(u, 'Commune unius nec Virginis nec Martyris'); _C['NVMu'] = u
    return _C['NVM']

def PMC():
    """Commune plurimorum Martyrum, pp. 58*-74* (pdf 1958-1974)"""
    if 'PM' not in _C:
        u = parts(seg(1958, 1974, r'^COMMUNE PLURIMORUM MARTYRUM', None))
        _C['PM'] = common(u, 'Commune plurimorum Martyrum'); _C['PMu'] = u
    return _C['PM']

FAM = {'CP': CP, 'MP': MP, 'VM': VMC, 'NVM': NVMC, 'PM': PMC}
FAMNOTE = {'CP': 'Commune unius Confessoris Pontificis (pp. 75*-87*), to which the Commons of a Doctor (p. 88*), a Confessor non Pontiff (p. 91*) and an Abbot (p. 97*) refer: "Omnia fiant ut in Communi unius Confessoris Pontificis ... præter hic posita"',
           'MP': 'Commune unius Martyris Pontificis (pp. 42*-52*), to which the Common of a Martyr non Pontiff refers (p. 53*: "Omnia ut in Communi unius Martyris Pontificis, praeter hic posita")',
           'VM': 'Commune unius Virginis Martyris (pp. 99*-111*)', 'NVM': 'Commune unius nec Virginis nec Martyris (pp. 119*-124*)',
           'PM': 'Commune plurimorum Martyrum (pp. 58*-74*)'}
PLURES = {('CP', 'v1'): ('CP', 'v1', r'^¶ Si contingat fieri plures Memorias de aliis Confessoribus in j Vesperis'),
          ('CP', 'laud'): ('CP', 'laud', r'^¶ Si contingat fieri plures Memorias de aliis Confessoribus in Laudibus'),
          ('CP', 'v2'): ('CP', 'v2', r'^¶ Si contingat fieri plures Memorias de aliis Confessoribus in ij Vesperis'),
          ('MP', 'v1'): ('MP', 'v1', r'^¶ Si contingat fieri plures Memorias de aliis singulis Martyribus in j Vesperis'),
          ('MP', 'laud'): ('MP', 'laud', r'^¶ Si contingat fieri plures Memorias de aliis singulis Martyribus in Laudibus'),
          ('MP', 'v2'): ('MP', 'v2', r'^¶ Si contingat fieri plures Memorias de aliis singulis Martyribus in ij Vesperis')}

def fam_piece(fam, hour):
    """(antiphon, versicle) of a Memoria from its Common: I Vespers (Magnificat), Lauds (Benedictus), II Vespers"""
    C = FAM[fam]()
    n = FAMNOTE[fam]
    if hour == 'v1': return noted(C['v1_magn'], n), noted(C['v1_V'], n)
    if hour == 'laud': return noted(C['bened'], n), noted(C['laud_V'], n)
    return noted(C['v2_magn'], n), noted(C.get('v2_V') or C['v1_V'], n + ('' if C.get('v2_V') else ' (II Vespers: "Capitulum, Hymnus et V. ut in j Vesperis")'))

def assign_mems(items, hourkind):
    """items: [{'title','fam','hour': 'v1'|'v2'|'laud','oratio','names', 'own': (ant, V) printed for it}]: the antiphon and
    versicle of each. The lead's ruling (17 Dec 2026): read the Common's own list "Si contingat fieri plures Memorias ..." in
    order, counting only the Memoriae of that Common at that Hour (the Office of the day does not count; a preceding feast
    counts if it is of the same Common); each Memoria takes the entry of the list printed for its own Vespers or Lauds"""
    out = []
    for it in items:
        if it.get('missing'): out.append(it); continue
        if it.get('done'): out.append(it['done']); continue
        if it.get('own'):
            a, v = it['own']
        else:
            same = [x for x in items if x.get('fam') == it['fam'] and not x.get('own') and not x.get('missing')]
            if len(same) > 1 and (it['fam'], it['hour']) in PLURES:
                fam, part, rx = PLURES[(it['fam'], it['hour'])]
                lst = plures(C_part(fam, part), rx, FAM[fam]())
                a, v = lst[same.index(it)]
                it = dict(it, note=(it.get('note') + '; ' if it.get('note') else '') + 'the %s of %d Memoriae of the %s at this Hour, by the ruling of 17 Dec 2026' % (['first', 'second', 'third'][same.index(it)], len(same), FAM[fam]()['label']))
            else:
                a, v = fam_piece(it['fam'], it['hour'])
        out.append(mem(it['title'], a, v, it['oratio'], it.get('names'), it.get('note')))
    return out

def C_part(which, part):
    if which == 'CP': u = parts(seg(1975, 1987, r'^COMMUNE UNIUS CONFESSORIS PONTIFICIS', r'^IN FESTO TRIUM LECTIONUM'))
    elif which == 'MP': u = parts(seg(1942, 1953, r'^COMMUNE UNIUS MARTYRIS PONTIFICIS', r'^IN FESTO$|^IN FESTO TRIUM'))
    return u[part]

# the feasts: proper unit, Common family, names, Iste Confessor (natalis?), III Nocturn
F = {
  'S0114': dict(u=(1085, 1087, r'^Die 14 Januarii', r'^Die 15 Januarii'), fam='CP', III=('DOC', 'n3'), natalis=False,
                natnote='"Migrávit in cælum Idibus Januárii" (lesson vj, p. 1012, pdf 1086): the 13th, not the 14th',
                title='S. Hilarii Episcopi Confessoris et Ecclesiæ Doctoris', names=dict(nom='Hilárius', gen='Hilárii', dat='Hilário', acc='Hilárium', voc='Hilári')),
  'S0115': dict(u=(1086, 1090, r'^B\. FRANCISCI DE CAPILLAS', r'^Die 16 Januarii'), fam='MP', III=('MNP', 'n3'),
                title='B. Francisci de Capillas Martyris', names=dict(nom='Francíscus', gen='Francísci', dat='Francísco', acc='Francíscum', voc='Francísce')),
  'S0116b': dict(u=(1090, 1092, r'^Die 16 Januarii', r'^Die 17 Januarii'), fam='CP', III=('CNP', 'n3'), natalis=None,
                 title='B. Gundisalvi Confessoris', names=dict(nom='Gundisálvus', gen='Gundisálvi', dat='Gundisálvo', acc='Gundisálvum', voc='Gundisálve')),
  'S0117': dict(u=(1092, 1094, r'^Die 17 Januarii', r'^Die 18 Januarii'), fam='CP', title='S. Antonii Abbatis',
                names=dict(nom='Antónius', gen='Antónii', dat='António', acc='Antónium', voc='Antóni')),
  'S0119b': dict(u=(1099, 1101, r'^Die 19 Januarii', r'^Die 20 Januarii'), fam='CP', title='B. Andreæ a Piscaria Confessoris',
                 names=dict(nom='Andréas', gen='Andréæ', dat='Andréæ', acc='Andréam', voc='Andréa')),
  'S0120': dict(u=(1101, 1102, r'^Die 20 Januarii', r'^Die 21 Januarii'), fam='PM', III=('PM', 'alt'),
                title='SS. Fabiani et Sebastiani Martyrum', names=None),
  'S0127': dict(u=(1131, 1132, r'^Die 27 Januarii', r'^Die 28 Januarii'), fam='CP', III=('DOC', 'n3'), natalis=False,
                natnote='"ánimam Deo réddidit, décimo octávo Kaléndas Octóbris" (lesson vj, p. 1056, pdf 1132): 14 September',
                title='S. Joannis Chrysostomi Episcopi Confessoris et Ecclesiæ Doctoris', names=dict(nom='Joánnes', gen='Joánnis', dat='Joánni', acc='Joánnem', voc='Joánnes')),
  'S0128': dict(u=(1137, 1138, r'^Die 31 Januarii', r'^Die I Februarii'), fam='CP', III=('CNP', 'alt#2'), natalis=False,
                natnote='"spíritum Deo réddidit média nocte Vigíliæ Nativitátis Dómini" (lesson vj, p. 1062, pdf 1138)',
                title='S. Petri Nolasco Confessoris', names=dict(nom='Petrus', gen='Petri', dat='Petro', acc='Petrum', voc='Petre')),
  'S0129': dict(u=(1134, 1136, r'^Die 29 Januarii', r'^Die 30 Januarii'), fam='CP', III=('DOC', 'n3'), natalis=False,
                natnote='"post Sacrum in die sancti Joannis Evangelístæ Lugdúni celebrátum, gravi morbo corréptus, sequénti die migrávit" (lesson vj, p. 1059, pdf 1135): 28 December',
                title='S. Francisci Salesii Episcopi Confessoris et Ecclesiæ Doctoris', names=dict(nom='Francíscus', gen='Francísci', dat='Francísco', acc='Francíscum', voc='Francísce')),
  'S0130b': dict(u=(1132, 1134, r'^Die 28 Januarii', r'^Die 29 Januarii'), fam='NVM', III=('NVM', 'n3'),
                 title='B. Mariæ Mancini Viduæ', names=dict(nom='María', gen='Maríæ', dat='Maríæ', acc='Maríam', voc='María')),
  'S0130': dict(u=(1136, 1137, r'^Die 30 Januarii', r'^Die 31 Januarii'), fam='VM', title='S. Martinæ Virginis et Martyris',
                names=dict(nom='Martína', gen='Martínæ', dat='Martínæ', acc='Martínam', voc='Martína')),
  'S0201': dict(u=(1138, 1139, r'^Die I Februarii', r'^Die 2 Febr'), fam='MP', title='S. Ignatii Episcopi et Martyris',
                names=dict(nom='Ignátius', gen='Ignátii', dat='Ignátio', acc='Ignátium', voc='Ignáti')),
}

def common3(which):
    return {'DOC': DOC, 'MNP': MNP, 'CNP': CNP, 'PM': PMC, 'NVM': NVMC, 'CP': CP, 'MP': MP, 'VM': VMC}[which]()

def common3_unit(which, part):
    """lessons and responsories of a part of a Common, by their printed order"""
    rng = {'DOC': (1988, 1991, r'^UNIUS DOCTORIS', r'^COMMUNE UNIUS CONFESSORIS NON'), 'MNP': (1953, 1957, r'^UNIUS MARTYRIS$', None),
           'CNP': (1991, 1997, r'^COMMUNE UNIUS CONFESSORIS NON PONTIFICIS', r'^COMMUNE$|^UNIUS ABBATIS'), 'PM': (1958, 1974, r'^COMMUNE PLURIMORUM MARTYRUM', None),
           'NVM': (2019, 2025, r'NEC VIRGINIS NEC MARTYRIS', r'^COMMUNE SANCTORUM')}[which]
    u = parts(seg(*rng))
    bl = u[part]
    L = nlessons(bl, 7); R = nresps(bl, 7)
    return L, R, cite([bl[0]['pg']], False)

_P = {}
def proper(key):
    if key not in _P:
        a, b, s, e_ = F[key]['u']
        u = parts(seg(a, b, s, e_))
        _P[key] = (u, proper_head(u['head']))
    return _P[key]

def homily_ref(u):
    b = next((x for x in u.get('n3', []) if x['t'].startswith('Homilia in Evangelium')), None)
    return b

# ------------------------------------------------------------------ the Office of a feast of nine lessons (§ XII.6)
FEAST_DATE = {'S0119b': '01-19', 'S0114': '01-14', 'S0115': '01-15', 'S0116b': '01-16', 'S0117': '01-17', 'S0120': '01-20', 'S0127': '01-27',
              'S0128': '01-28', 'S0129': '01-29', 'S0130b': '01-30', 'S0201': '02-01'}

def iste(key, C, where):
    """the hymn Iste Conféssor: on a day that is not the Saint's natalis its first stanza is changed (p. 75*)"""
    f = F[key]
    if f.get('natalis') is False:
        return noted(C['v1_hymn_nn'], 'not the day of his death: ' + f['natnote'])
    if f.get('natalis') is True:
        return noted(C['v1_hymn'], 'the day of his death')
    return dict(noted(C['v1_hymn'], 'Iste Conféssor as printed: whether this is the day of his death (p. 75*: "et non sit natalis ipsius") is not stated in his lessons'), q=True)

def hymn_of(key, where):
    fam = F[key]['fam']; C = FAM[fam]()
    if fam == 'CP': return iste(key, C, where)
    return noted(C['v1_hymn'], FAMNOTE[fam])

def tempora_I(date, f):
    """(three lessons, three responsories, note) of the Scripture of the occurring feria (§ XII.5, p. [22]: "In omnibus novem
    Lectionum Officiis in I Nocturno dicuntur semper Lectiones de Scriptura occurrenti juxta Rubricas, adhibitis Responsoriis
    quæ singulis Feriis assignantur")"""
    d = date[5:]
    if d == '01-14': L = seg(460, 461, r'^DIE XIV JANUARII', r'^DIE XV JANUARII'); R = week1_feria(FER_NAME[f]); rn = RUB460
    elif d == '01-15': L = seg(461, 462, r'^DIE XV JANUARII', r'^¶ Aliis diebus'); R = week1_feria(FER_NAME[f]); rn = RUB460
    elif '01-18' <= d <= '01-23': L = R = week1_feria(FER_NAME[f]); rn = 'the responsories printed with the feria (p. %s)' % book(R[0]['pg'])
    elif '01-25' <= d <= '01-30':
        L = seg(515, 519, r'^%s$' % FER_NAME[f], r'^(FERIA|SABBATO|AD VESPERAS)', after=None)
        R = septuag_resps()
        rn = None
    else: raise SystemExit('no Scripture for ' + date)
    les = nlessons(L, 1)
    if '01-25' <= d <= '01-30':
        num = {'f2': (1, 2, 3), 'f5': (1, 2, 3), 'f3': (4, 5, 6), 'f6': (4, 5, 6), 'f4': (7, 8, 9), 'sab': (7, 8, 9)}[f]
        rub = A.first(S.blocks(515, 515), r'^¶ R\. matutinalia')
        rs = [noted(R[n], 'R. %s of Septuagesima Sunday by "%s" (p. 437, pdf 515) and § IX.1 (pp. [20]-[21])' % (ROMN[n], rub['t'])) for n in num]
    else:
        RR = nresps(R, 1)
        rs = [noted(RR[n + 1], rn) for n in range(3)]
    return les, rs

def septuag_resps():
    """the nine responsories of the Matins of Septuagesima Sunday"""
    bl = seg(508, 513, r'^DOM(INICA|\.) IN SEPTUAGESIMA', r'^AD LAUDES')
    idx = [k for k, b in enumerate(bl) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])]
    out = {}
    for n in range(3):
        nb = bl[idx[n]:idx[n + 1] if n + 1 < len(idx) else len(bl)]
        out.update(nresps(nb, 3 * n + 1))
    if sorted(out) != list(range(1, 10)): raise SystemExit('Septuagesima responsories: %s' % sorted(out))
    return out

def feast_office(date, e, key):
    f = wd(date)
    fz = F[key]; fam = fz['fam']; C = FAM[fam](); fn = FAMNOTE[fam]
    u, h = proper(key)
    O = duplex_base(date, f, C, None)
    nm = fz['names']; O['names'] = nm
    O['oratio'] = h['oratio']
    O['inv'] = noted(C['inv'], fn)
    O['hymn_mat'] = hymn_of(key, 'mat')
    O['lessons'] = {}; O['resp'] = {}
    if 'n1' in u and len([b for b in u['n1'] if re.match(r'^Lectio', b['t'])]) == 3:
        L1 = nlessons(u['n1'], 1)
        for n in range(3):
            O['lessons'][n + 1] = noted(L1[n], 'the feast\'s own lessons')
            O['resp'][n + 1] = noted(C['R'][n + 1], fn + '; § XII.5 (p. [22]): "si Festum proprias Lectiones habuerit, Responsoria erunt de Proprio vel de Communi"')
    else:
        L1, R1 = tempora_I(date, f)
        rub = next((b['t'] for b in h['rub'] if 'Nocturno' in b['t']), None)
        for n in range(3):
            O['lessons'][n + 1] = noted(L1[n], ('by "%s" (%s)' % (rub, cite([u['head'][0]['pg']], False))) if rub else 'Scripture of the occurring feria by § XII.5 (p. [22])')
            O['resp'][n + 1] = R1[n]
    L2 = nlessons(u['n2'], 4)
    R2p = nresps(u['n2'], 4)
    for n in range(3):
        O['lessons'][n + 4] = L2[n]
        O['resp'][n + 4] = R2p.get(n + 4) or noted(C['R'][n + 4], fn)
    hr = homily_ref(u)
    L3, R3, c3 = common3_unit(*fz['III'])
    for n in range(3):
        O['lessons'][n + 7] = noted(L3[n], '"%s" (%s)' % (hr['t'], cite([hr['pg']], False)) if hr else None)
        O['resp'][n + 7] = noted(R3.get(n + 7) or C['R'][n + 7], common3(fz['III'][0])['label'] if R3.get(n + 7) else fn)
    O['ante_laudes'] = noted(C['ante_laudes'], fn)
    for k in ('laud_cap', 'laud_hymn', 'laud_V', 'bened'): O[k] = noted(C[k], fn)
    O['hours'] = {hk: {x: noted(C[hk][x] if C[hk][x] and not C[hk][x].get('cue') else (C['laud_cap'] if x == 'cap' else None), fn) for x in ('cap', 'rbr', 'V')} for hk in ('tert', 'sext', 'non')}
    O['pretiosa'] = None
    O['questions'] = []
    if O['hymn_mat'].get('q'):
        O['questions'].append(('Matutinum', 'Hymnus', 'Iste Conféssor: is %s the day of the death of %s? The hymn begins otherwise "si ... non sit natalis ipsius" (p. 75*, pdf 1975); his lessons do not give the day. Shown as printed.' % (date, fz['title']), 'Brev. S.O.P. 1924, p. 75* (pdf 1975)'))
    O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud')
    return O

# ------------------------------------------------------------------ Memoriae of the engine
MEMS = {   # engine title -> (feast whose page prints its prayer, Common family, names, date of the Saint)
    'S. Felicis Presb. et Mart.': ('S0114', 'MP', dict(nom='Felix', gen='Felícis', dat='Felíci', acc='Felícem', voc='Felix'), '01-14'),
    'S. Mauri Abbatis': ('S0115', 'CP', dict(nom='Maurus', gen='Mauri', dat='Mauro', acc='Maurum', voc='Maure'), '01-15'),
    'S. Pauli primi Eremitæ Conf.': ('S0115', 'CP', dict(nom='Paulus', gen='Pauli', dat='Paulo', acc='Paulum', voc='Paule'), '01-15'),
    'S. Marcelli I Papæ et Mart.': ('S0116b', 'MP', dict(nom='Marcéllus', gen='Marcélli', dat='Marcéllo', acc='Marcéllum', voc='Marcélle'), '01-16'),
    'S. Juliani Ep. et Conf.': ('S0127', 'CP', dict(nom='Juliánus', gen='Juliáni', dat='Juliáno', acc='Juliánum', voc='Juliáne'), '01-27'),
}
def mem_list(ms, date, hour):
    """the engine's Memoriae at Lauds or Vespers -> Memoria pieces"""
    items = []
    for m in ms:
        if m['kind'] in ('bvm',):
            if hour == 'laud' and '01-14' <= date[5:] <= '02-02': items.append({'done': bvm_parvum_nat()}); continue
            raise SystemExit('%s: Memoria of Our Lady on Saturday at %s not built for this season' % (date, hour))
        if m['kind'] == 'bvmSun':
            items.append({'done': bvm_sun()}); continue
        k = m.get('key')
        if k in ('S0131',):
            # feast added after 1924 (canonised 1934): Joseph's ruling (17 Dec 2026), the text from the 1962 Breviary; rubrics, rank
            # and Hours by 1924. The 1962 page gives him "Confessoris ... III classis", Lectio iii, R. iii and the Oratio only, so the
            # antiphon and versicle of the Memoria are those of the Common of a Confessor (1924), like any Confessor's
            o = P(['Deus, qui sanctum Ioánnem Confessórem tuum adolescéntium patrem et magístrum excitásti, ac per eum, auxiliatríce Vírgine María, novas in Ecclésia tua famílias floréscere voluísti: concéde, quæsumus, ut eódem caritátis igne succénsi, ánimas quærere, tibíque soli servíre valeámus. Per.'], [],
                  note='Oratio: ' + CITE62 % (897, 492) + ', read on the page image (17 Dec 2026)')
            items.append({'title': 'S. Joannis Bosco Confessoris', 'fam': 'CP', 'hour': 'laud' if hour == 'laud' else ('v2' if date[5:] == '01-31' else 'v1'), 'oratio': o,
                          'names': dict(nom='Joánnes', gen='Joánnis', dat='Joánni', acc='Joánnem', voc='Joánnes'),
                          'note': 'antiphon and versicle of the Common of a Confessor (1924): the 1962 page prints none of its own (p. 897)'})
            continue
        if m['title'] == 'S. Agnetis secundo':
            items.append({'done': agnes2(hour)}); continue
        if k and k in F:
            fz = F[k]; u, h = proper(k)
            sd = FEAST_DATE[k]
            hr = 'laud' if hour == 'laud' else ('v2' if sd == date[5:] else 'v1')
            note = {'sequentis': 'de sequenti', 'praecedentis': 'de præcedenti'}.get(m['kind'])
            items.append({'title': fz['title'], 'fam': fz['fam'], 'hour': hr, 'oratio': h['oratio'], 'names': fz['names'], 'note': note})
            continue
        if m['title'] == 'S. Martinæ Virg. et Mart.':
            u, h = proper('S0130'); fz = F['S0130']
            items.append({'title': fz['title'], 'fam': 'VM', 'hour': 'laud' if hour == 'laud' else ('v2' if date[5:] == '01-30' else 'v1'),
                          'oratio': noted(h['oratio'], 'her own feast, Simplex (p. 1060, pdf 1136)'), 'names': fz['names']})
            continue
        if m['title'] in MEMS:
            src, fam, nm, sd = MEMS[m['title']]
            u, h = proper(src)
            pm = next(x for x in h['mems'] if plainl(x['title'])[:10] in plainl(m['title']) or plainl(m['title'])[:10] in plainl(x['title']))
            hr = 'laud' if hour == 'laud' else ('v2' if sd == date[5:] else 'v1')
            items.append({'title': pm['title'], 'fam': fam, 'hour': hr, 'oratio': noted(pm['oratio'], '"%s" (%s)' % (pm['rub']['l'][0], cite(pm['rub']['pg'], False))), 'names': nm})
            continue
        items.append({'title': m['title'], 'missing': 'not yet built from the 1924 pages'})
    return assign_mems(items, hour)

def bvm_sun():
    """the Memoria of Our Lady on Sundays (p. 22, pdf 98)"""
    bl = S.blocks(98, 98)
    a = A.first(bl, r'^Ant\. Sub tuum'); v = A.first(bl, r'^V\. Post partum'); i = bl.index(A.first(bl, r'^Oratio$', ))
    o = A.first(bl, r'^Prótege Dómine')
    vt = re.sub(r'\s*(T\. P\.|P\. T)\.? Allelúia\.?', '', v['t'])
    return mem('de S. Maria', P([a['t']], [a['pg']]), P([vt], [v['pg']], note='"T. P. Allelúia" omitted outside Paschaltide'), P([o['t']], [o['pg']]),
               note='"In omnibus Dominicis per totum annum, quando de simplici Dominica agitur, fit Memoria de beata Maria in Laudibus" (p. 22, pdf 98)')

def bvm_parvum_nat():
    """the Saturday Memoria of Our Lady at Lauds, from the Nativity to the Purification. Joseph's ruling (16 Dec 2026): the
    Saturday Office's own Lauds (pp. 132*-133*) is missing from the scan, use the Officium parvum B. M. V. The shared
    assemble24.memoria() gives its Advent pieces; for this season the Officium parvum prints (p. 146*, pdf 2044) "A j Vesperis
    Nativit. Dom. usque ad ij Vesp. Purificat. inclusive ... Ad Benedictus Ant. Génuit puérpera ... Oratio Deus, qui
    salútis"; the V. of its Lauds (p. 143*, pdf 2041) "V. Elégit eam Deus. R. Et habitáre eam facit.", written out as at Sext
    (p. 145*, pdf 2043), as the shared function does"""
    bl = blocks(2041, 2044)
    a = A.first(bl, r'^Ad Benedictus Ant\. Génuit puérpera'); o = A.first(bl, r'^Deus, qui salútis ætérnæ'); hd = A.first(bl, r'^Ad Vesperis Nativit')
    v3 = A.first(bl, r'^V\. Elégit eam Deus\. R\. Et habitáre eam facit\.'); v5 = A.first(bl, r'^V\. Elégit eam Deus, et præelégit eam\.')
    return dict(eye=True, **mem('de S. Maria', P([ant_of(a['t'])], [a['pg']]), P([v5['t']], [v3['pg'], v5['pg']]), P([o['t']], [o['pg'], hd['pg']]),
               note='read on the page image (p. 146*, 17 Dec 2026): the antiphon, the prayer and the heading "A j Vesperis Nativit. Dom. usque ad ij Vesp. Purificat. inclusive"; Joseph\'s ruling (16 Dec 2026): the Officium parvum B. M. V. in place of the Saturday Office\'s Lauds, pp. 132*-133*, missing from the scan (the V. as read by the advent helper, shared memoria())'))

def agnes2(hour):
    """S. Agnes secundo: printed with B. Maria Mancini, 28 Jan. (pp. 1057-1058, pdf 1133-1134)"""
    u, h = proper('S0130b')
    bl = blocks(1133, 1134)
    if hour == 'laud':
        a = A.first(bl, r'^Ad Memoriam S\. Agnetis in L')
    else:
        a = A.first(bl, r'^Ad Memoriam ejus in j Vesperis')
    v = bl[bl.index(a) + 1]
    o = bl[bl.index(A.first(bl[bl.index(a):], r'^Oratio$')) + 1] if hour != 'laud' else None
    if o is None:
        oi = A.first(bl, r'^Deus, qui nos ánnua beátæ Agnétis')
        o = oi
    return mem('S. Agnetis Virginis et Martyris secundo', P([ant_of(a['t'])], [a['pg']]), P([v['t']], [v['pg']]), P([o['t']], [o['pg']]),
               note='"In j Vesperis et Laudibus fiat Memoria de S. Agnete Virgine et Martyre secundo" (p. 1057, pdf 1133)')


# ------------------------------------------------------------------ Vespers of the day
def vo_feast(key, which):
    """the Vespers of a feast from the chapter on: I Vespers (§ XVIII.1, p. [26]: the Duplex "incipiet a Capitulo. Post quod
    habet Responsorium cum Versu et Gloria Patri"; § XVII: the Semiduplex likewise) or II Vespers"""
    fz = F[key]; fam = fz['fam']; C = FAM[fam](); fn = FAMNOTE[fam]
    u, h = proper(key)
    if which == 'v1':
        VO = {'cap': C['v1_cap'], 'resp': C['v1_resp'], 'V': C['v1_V'], 'magn': C['v1_magn']}
    else:
        VO = {'cap': C.get('v2_cap') or C['v1_cap'], 'V': C.get('v2_V') or C['v1_V'], 'magn': C['v2_magn']}
    VO = {k: noted(v, fn + ('' if which == 'v1' or k == 'magn' else ' (II Vespers: "Capitulum, Hymnus et V. ut in j Vesperis")')) for k, v in VO.items()}
    VO['hymn'] = hymn_of(key, which)
    VO['oratio'] = h['oratio']; VO['names'] = fz['names']
    return VO

def vo_sunday1():
    """I Vespers of the I Sunday after the Octave of the Epiphany, from the chapter (pp. 385-386, pdf 463-464): Capitulum 2 Cor.
    1, R. Deus, qui sedes ("hac die tantum"), Hymnus O lux beáta Trínitas (p. 202), V. Vespertína, Ad Magnificat Pecáta mea,
    the Sunday's prayer"""
    bl = S.blocks(463, 464)
    cap = A.first(bl, r'^Capitulum 2 Cor'); ct = bl[bl.index(cap) + 1]
    rb = A.first(bl, r'^Deinde dicatur R\. Deus, qui sedes')
    m = re.match(r'^Deinde dicatur R\. (.*?\* .*?\.) Postea V\. (.*?) Deinde repetatur ultima pars Responsorii: (.*?) Postea dicatur V\. (Glória Patri.*?) Ultimo repetatur: (.*?) (Et hoc modo.*)$', rb['t'])
    resp = P(['R. %s V. %s — %s — %s — %s' % (m.group(1), m.group(2), m.group(3), m.group(4), m.group(5))], [rb['pg']],
             note='the responsory as the rubric spells it out (p. 385, pdf 463): "Deinde dicatur R. ... Postea V. ... Deinde repetatur ultima pars Responsorii ... Postea dicatur V. Glória Patri ... Ultimo repetatur ..."; "R. autem Deus, qui sedes hac die tantum dicatur"')
    hy = hymn_o_lux()
    V = A.first(bl, r'^V\. Vespertína'); mg = A.first(bl, r'^Ad Magnificat Ant\. Pec')
    ob = A.first(bl, r'^Omnípotens sempitérne Deus, qui cæléstia')
    return {'cap': P(['<r>%s</r>' % re.sub(r'^Capitulum\s*', '', cap['t']), re.sub(r'\s*R\. Deo grátias\.$', '', ct['t'])], [cap['pg'], ct['pg']]),
            'resp': resp, 'hymn': hy, 'V': P([V['t']], [V['pg']]), 'magn': P([mg['t']], [mg['pg']]),
            'oratio': P([re.sub(r'\s*Per Dóminum nostrum.*$', ' Per Dóminum.', ob['t']) if False else ob['t']], [ob['pg']])}

def hymn_o_lux():
    """O lux beáta Trínitas, p. 202 (Saturday Vespers in the Psalter)"""
    V = SEC[('sab', 'vesp')]
    i = find(V, r'^O lux beáta')
    j = find(V, r'Amen\.?$', i - 1)
    hl, hp = A.lines_of(V[i:j + 1])
    return P(hl, hp, note='"Hymnus O lux beáta Trínitas, pag. 202" (p. 385, pdf 463)')

def vo_sexag1():
    """I Vespers of Sexagesima, from the chapter: "Capitulum præcedens, Hymnus, et V. dicantur omnibus Sabbatis ad Vesperas usque
    ad Quadragesimam exclusive" (p. 385, pdf 463); R., Ad Magnificat and Oratio printed on Saturday, p. 441 (pdf 519)"""
    S1 = vo_sunday1()
    rub = A.first(S.blocks(463, 463), r'^¶ Capitulum præcedens, Hymnus')
    bl = seg(519, 519, r'^AD VESPERAS', r'^DOMINICA IN SEXAGESIMA')
    r = A.first(bl, r'^R\. Benedícens'); mg = A.first(bl, r'^Ad Magnificat'); oi = A.first(bl, r'^Oratio$'); o = bl[bl.index(oi) + 1]
    n = '"%s" (p. 385, pdf 463)' % rub['t'].lstrip('¶ ').split('. R. autem')[0]
    return {'cap': noted(S1['cap'], n), 'resp': P([r['t']], [r['pg']]), 'hymn': noted(S1['hymn'], n), 'V': noted(S1['V'], n),
            'magn': P([mg['t']], [mg['pg']]), 'oratio': P([o['t']], [o['pg']])}

def vo_agnes1():
    """I Vespers of S. Agnes from the chapter (pp. 1026-1027, pdf 1102-1103)"""
    u = parts(seg(1102, 1103, r'^Die 21 Januarii', r'^AD MATUTINUM'))
    v1 = u['v1']
    VO = {'cap': piece_cap(v1), 'resp': piece_after(v1, r'^R\. '), 'V': piece_after(v1, r'^V\. '), 'magn': piece_after(v1, r'^Ad Magn'),
          'oratio': piece_oratio(v1)}
    hc = A.first(v1, r'^Hymnus Vírginis Proles')
    VO['hymn'] = noted(VMC()['v1_hymn'], '"%s" (p. 1026, pdf 1102)' % hc['t'])
    VO['resp'] = noted(VO['resp'], 'printed with its repetition marked "—" before the second part')
    return VO

NEXT_VO = {'2027-01-14': lambda: vo_feast('S0115', 'v1'), '2027-01-16': vo_sunday1, '2027-01-20': vo_agnes1,
           '2027-01-27': lambda: vo_feast('S0128', 'v1'), '2027-01-28': lambda: vo_feast('S0129', 'v1'), '2027-01-30': vo_sexag1}

def vespers_spec(date, e):
    ve = e['vesperae']; f = wd(date)
    psal = vesp_feria_psalms(f)
    if ve['of'] == 'cur':
        VO = vo_feast(e['key'], 'v2')
    else:
        VO = NEXT_VO[date]()
        if ve['how'] == 'capitulo':
            VO['divide'] = 'Vespers of the following Office from the chapter (the psalms are those of the feria either way); the engine (js/orank.js), %s; § XII.9 (p. [23]): "Festa Duplicia, in paritate nobilitatis ... in concomitantia dividunt Vesperas a Capitulo"' % ve.get('cite', '')
    mems = mem_list(ve['memoriae'], date, 'vesp')
    return psal, VO, mems

POST1924 = {'S0118': 'S. Margaritæ ab Hungaria Virginis', 'S0131': 'S. Joannis Bosco Confessoris'}
POSTWHY = 'feast added after 1924, source to be read'
CITE62 = 'Brev. O.P. 1962, pars prior, p. %d (pdf %d) — feast added after 1924, text from the 1962 Breviary (Joseph\'s ruling)'
def post1924(date, e):
    """a feast the Breviary of 1924 does not have in its 1954 form: the Hours are opened and closed as the book orders, the
    feast's own parts are in præparatione; the Memoriae of the day are built"""
    day = A.Day(date, e)
    t = POST1924[e['key']]
    why = POSTWHY + (' (S. Margaret of Hungary, canonised 1943, Totum Duplex II classis in 1954; the 1924 book has B. Margaret, Semiduplex, on 26 January, pp. 1053-1054: not the 1954 Office)' if e['key'] == 'S0118' else '')
    for H in ('Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera'):
        opening(day, H, e, matins=(H == 'Matutinum'))
        prep(day, H, t, why)
        if H == 'Matutinum' and e['teDeum']:
            la, pg = te_deum(); add(day, H, la, pg, note='said by the engine (rank %s)' % e['rank'])
        if H == 'Laudes':
            for m in mem_list(e['laudes']['memoriae'], date, 'laud'): memoria_add(day, H, m)
        if H == 'Vespera':
            for m in mem_list(e['vesperae']['memoriae'], date, 'vesp'): memoria_add(day, H, m)
        A.conclusion(day, H, terminandi=(H != 'Prima'))
        if H == 'Prima': pretiosa(day, {'pretiosa': None}, e)
    A.compline(day, SEC, e, 'dom' if e['completorium']['psalms'] == 'dom' else wd(date))
    return day

SIMPLE = {'S0114', 'S0115', 'S0116b', 'S0120', 'S0127', 'S0128', 'S0129', 'S0130b'}
def DAY(date, e):
    k = e['key']
    A._used.clear()          # psalm_at() prefers a printing not yet used: the same choice whatever was built before
    if k in SIMPLE and date[5:] == FEAST_DATE[k]:
        O = feast_office(date, e, k)
        if F[k]['names']: O['questions'].append(('Matutinum', 'N.', QNAME % ', '.join('%s %s' % (c, F[k]['names'][c]) for c in ('nom', 'gen', 'dat', 'acc', 'voc')), 'Brev. S.O.P. 1924, Proper p. %s' % book(F[k]['u'][0]), {'status': 'settled', 'ruling': RUL_N}))
        V = vespers_spec(date, e)
        day = build(date, e, O, V)
        if any(m['kind'] == 'bvm' for m in e['laudes']['memoriae']):
            day.question('Laudes', 'Memoria de S. Maria', 'Lauds of Saturday: the Memoria of Our Lady (Officium B. M. V. in Sabbato impeded): its own Lauds, pp. 132*-133*, are missing from the scan.', 'Brev. S.O.P. 1924, pp. 131*, 134*, 143*-146* (pdf 2029, 2032, 2041-2044)',
                         status='settled', ruling='Joseph 16 Dec 2026: use the Officium parvum B. M. V.; from the Nativity to the Purification its Ad Benedictus Ant. "Génuit puérpera" and Oratio "Deus, qui salútis" (p. 146*, pdf 2044), V. "Elégit eam Deus" (pp. 143*, 145*)')
        for H, ms in (('Laudes', O['mem_laud']), ('Vespera', V[2])):
            if any('ruling of 17 Dec 2026' in (m.get('note') or '') for m in ms):
                day.question(H, 'Memoriae', QMEM, 'Brev. S.O.P. 1924, pp. 76*, 84*, 87*, 42*-53*', status='settled', ruling=RUL_MEM)
        return day
    if k in POST1924: return post1924(date, e)
    raise SystemExit('%s: no builder yet for %s (%s)' % (date, e['title'] or e['key'], e['rank']))


def builds(e):
    """for assemble24.main(): True for the days this module builds now"""
    k = e['key']
    return (k in SIMPLE and e['date'][5:] == FEAST_DATE[k]) or (k in POST1924 and '2027-01-14' <= e['date'] <= '2027-01-31')

if __name__ == '__main__':
    main(sys.argv[1:])
