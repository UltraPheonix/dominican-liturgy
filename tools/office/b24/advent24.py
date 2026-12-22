#!/usr/bin/env python3
"""The last days of Advent in the 1954 Office, ENTIRELY from the Breviarium S.O.P. 1924 (advent helper, 16 Dec 2026): the IV
Sunday of Advent, the feasts of the last week (St Thomas the Apostle, the Patronage of Our Lady, B. Margaret of Savoy) with the
Memoria de Adventu, and the Vigil of Christmas from Matins to None (its Vespers are the I Vespers of Christmas). Called from
assemble24.main(); the Advent ferias stay in assemble24.build_feria_advent.

Sources: the raw page readings (stream24, pdf 1-1035) and, beyond, the laptop's labelling (src24.unit: labels_breviarium_1924,
labels_1924_commune); the pieces read by eye (fix/commune_virg.json 'nec', fix/sancti_12.json 'S1127b', fix/commune_conf.json,
and the texts marked EYE below, read on the page images) are shown as checked; all else is marked "machine reading, not yet
checked against the book". Every labelled piece carries the page it is printed on: found by its words in a tesseract (lat)
reading of the page image and kept in lab_pages24.json (set B24OCR=<directory of pNNNN.txt> to locate new pieces).
Printed pages (read on the page images): pdf - 78 in the Psalter and the Proper of Time (stream24.book), pdf - 74 in the
Proper of the Saints of December (pdf 1076-1085 = pp. 1002-1011), pdf - 1900 in the Commune Sanctorum to p. 124* (pdf 2024),
pdf - 1898 from p. 129* (pdf 2027; pdf 2030-2031 are second scans of pp. 130*-131*).
"""
import json, os, re, datetime
import assemble24 as A
import stream24 as S, psec24, src24
from psalter24 import heading as ps_heading

HERE = A.HERE
PS = A.PS
first, blocks_between, vr, resp_lines, lines_of, ant_text, english = A.first, A.blocks_between, A.vr, A.resp_lines, A.lines_of, A.ant_text, A.english
MACH = ' — machine reading, not yet checked against the book'
EYE = ' — read on the page image (16 Dec 2026)'
FIXD = ' — read by eye on the page (tools/office/b24/fix)'
FIX = {}
for _f in ('commune_conf', 'commune_virg', 'sancti_12'):
    FIX.update(json.load(open(os.path.join(HERE, 'fix', _f + '.json'), encoding='utf-8')))
LN = ['j', 'ij', 'iij', 'iv', 'v', 'vj', 'vij', 'viij', 'ix']

# ------------------------------------------------------------------ pages and citations
def bookp(pg):
    if pg <= 1035: return S.book(pg)
    if 1076 <= pg <= 1085: return str(pg - 74)
    if 1901 <= pg <= 2026: return '%d*' % (pg - 1900)
    if pg in (2030, 2031): return '%d*' % (pg - 1900)
    if 2027 <= pg <= 2060: return '%d*' % (pg - 1898)
    raise SystemExit('no printed page for pdf %d' % pg)

def cite(pages, how='machine'):
    pages = sorted(set(p for p in pages if p))
    rs = []
    for p in pages:
        if rs and p == rs[-1][1] + 1: rs[-1][1] = p
        else: rs.append([p, p])
    def one(a, b):
        x, y = bookp(a), bookp(b)
        pdf = 'pdf %d' % a if a == b else 'pdf %d-%d' % (a, b)
        if x is None: return pdf
        return ('p. %s' % x if a == b else 'pp. %s-%s' % (x, y)) + ' (' + pdf + ')'
    return 'Brev. S.O.P. 1924, ' + '; '.join(one(*r) for r in rs) + {'machine': MACH, 'eye': EYE, 'fix': FIXD}[how]

def add(day, H, la, pages, how='machine', note='', en=None):
    day.add(H, la, pages, eye=how != 'machine', cite=cite(pages, how) + ('; ' + note if note else ''), en=en)

PCF = os.path.join(HERE, 'lab_pages24.json')
_PC = json.load(open(PCF, encoding='utf-8')) if os.path.exists(PCF) else {}
_NEW = [False]
_OCR = {}
def _n(s):
    return re.sub(r'[^a-z]+', ' ', src24.plain(s)).strip()
def _ocr(p):
    if p not in _OCR:
        f = os.path.join(os.environ['B24OCR'], 'p%04d.txt' % p)
        t = open(f, encoding='utf-8').read() if os.path.exists(f) else ''
        w = _n(re.sub(r'-\s*\n\s*', '', t)).split()
        _OCR[p] = set(zip(w, w[1:]))
    return _OCR[p]
def page_of(text, lo, hi, end=False, top=False):
    """the pdf page (lo..hi) on which these words are printed (their first, or with end=True their last, twelve words)"""
    w = _n(text).split()
    w = w if top else (w[-12:] if end else w[:12])          # top: all its words
    if len(w) < 4 or lo == hi: return lo
    key = '%d-%d %s%s%s' % (lo, hi, 'END ' if end else '', 'TOP ' if top else '', ' '.join(w))
    if key in _PC: return _PC[key]
    if not os.environ.get('B24OCR'): raise SystemExit('the page of "%s" (pdf %d-%d) is not in lab_pages24.json: set B24OCR' % (text[:50], lo, hi))
    g = set(zip(w, w[1:]))
    sc = [(p, len(g & _ocr(p))) for p in range(lo, hi + 1)]
    best = max(x for _, x in sc)
    if top: p = next(p for p, x in sc if x == best) if best >= 2 else lo           # the page that holds most of the words
    else: p = next(p for p, x in sc if x >= max(2, best / 2)) if best >= 2 else lo     # the earliest page that holds the words
    _PC[key] = p; _NEW[0] = True
    return p
def save():
    if _NEW[0]: json.dump(dict(sorted(_PC.items())), open(PCF, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

class Lab:
    """a labelled unit: block texts as src24 cleaned them, each with the pages it is printed on (in order through the unit)"""
    def __init__(self, d, name, hi=None):
        self.u = src24.unit(d, name)
        a, b = self.u['pages']; b = hi or b
        self.pg = []; cur = a
        for lab, t in self.u['bl']:          # a block begins on the page where the last ended, or on one of the next two
            if lab.endswith('.psalm'): self.pg.append((cur, cur)); continue      # psalm verses: said from the Psalter, not located
            p = page_of(t, cur, min(cur + 2, b))
            e = page_of(t, p, min(p + 1, b), end=True)
            self.pg.append((p, max(p, e))); cur = max(p, e)
    def t(self, i, start=None):
        t = self.u['bl'][i][1]
        if start and not re.search(start, t): raise SystemExit('%s block %d does not begin /%s/: %r' % (self.u['file'], i, start, t[:70]))
        return t
    def p(self, *idx):
        return sorted({x for i in idx for x in range(self.pg[i][0], self.pg[i][1] + 1)})
    def j(self, idx, start=None):
        """blocks joined (a word broken over two blocks joined), and their pages"""
        out = ''
        for n, i in enumerate(idx):
            t = self.t(i, start if n == 0 else None)
            if out and re.search(r'\w-$', out) and t[:1].islower(): out = out[:-1] + t
            else: out = (out + ' ' + t).strip()
        return out, self.p(*idx)

# ------------------------------------------------------------------ the pieces
def prow(keys, a1=None, a2=None, gl=True):
    """one psalm (several divisions of the Psalter said as one psalm, under one Glória), with the antiphon before (a1) and/or
    after (a2)"""
    keys = [keys] if isinstance(keys, str) else list(keys)
    rs = [PS[k] for k in keys]
    head = A.psalm_head(keys[0], whole=len(rs) > 1)
    G, gp = A.gloria() if gl else ([], [])
    pre = ['<r>Ant.</r> ' + a1] if a1 else []; post = ['<r>Ant.</r> ' + a2] if a2 else []
    la = pre + [head] + ['§' + x['la'] for x in rs] + G + post
    eb = english('\n'.join(pre + G + post))[0].split('\n') if (pre or G or post) else []
    en = eb[:len(pre)] + [head.replace('Psalmus', 'Psalm')] + ['§' + x['en_id'] for x in rs] + eb[len(pre):]
    return '\n'.join(la), '\n'.join(en), [p for x in rs for p in x['pages']] + gp

def psalms(day, H, items, head='<h>Psalmi</h>\n', one=None, note=''):
    """items: [(keys, ant, ant pages, how)]; one=(ant, pages, how): a single antiphon before the first and after the last psalm"""
    for n, (keys, a, apg, how) in enumerate(items):
        last = n == len(items) - 1
        if one: a1, a2, apg, how = (one[0] if n == 0 else None), (one[0] if last else None), (one[1] if n in (0, len(items) - 1) else []), one[2]
        else: a1 = a2 = a
        gl = not (isinstance(keys, str) and keys.startswith('C:canticum_trium_puerorum'))
        la, en, pg = prow(keys, a1, a2, gl)
        note_ = ('' if gl else '"Hic non dicitur Glória Patri, neque Amen" (p. 12, pdf 88)') + (note if n == 0 and note else '')
        hh = head if n == 0 else ''
        day.add(H, hh + la, pg + list(apg), eye=False, en=(hh.replace('Psalmi', 'Psalms') + en),
                cite=cite(pg, 'machine') + ('; Ant. ' + cite(apg, how) if apg and how != 'machine' else (cite(apg, how).replace('Brev. S.O.P. 1924, ', '; Ant. ') if apg and not set(apg) <= set(pg) else '')) + ('; ' + note_ if note_ else ''))

def hymn_lines(t):
    """a hymn kept as one text with its stanzas on lines of their own: the fix files ('/' verse, '//' stanza)"""
    return [s.replace('/', ' ') for s in t.split('//')]

def bvm_doxology(hl):
    """"In fine Hymni dicantur duæ Strophæ María Mater et Glória tibi, ut in fine Hymni ad Matutinum. ¶ Dicantur etiam ad Laudes
    et ad omnes Horas, Vesperis tantum exceptis" (In Festis B. Mariæ V., p. 1*, pdf 1901): the last strophe (the doxology) gives
    way to the two"""
    t = '\n'.join(hl); t = t[:re.search(r'\s*(Præsta Pater|Deo Patri sit)', t).start()]
    return [l for l in t.split('\n') if l.strip()] + BVM_STROPHES + ['Amen.']

def ber(t):
    """a short responsory of the Hours with the double Allelúia, set out as the book prints such responsories (p. 267, pdf 345:
    "R. Verbum caro factum est, * Allelúia, allelúia. Verbum. V. Et habitávit in nobis. Allelúia. Glória. Verbum.")"""
    m = re.match(r'^R\.\s*(.+?)\s*\*\s*(.+?)\.\s+(.+?)\.\s+V\.\s*(.+?)\.\s+.+?\.\s+Glória\.\s+(.+?)\.?$', t)
    if not m: raise SystemExit('responsory not understood: %r' % t)
    a, b, cue, v, cue2 = m.groups()
    whole = a + ' ' + b[0].lower() + b[1:] if not re.match(r'^(Dóminus|Deus|Christus|Jesus)', b) else a + ' ' + b
    return 'R. %s, * Allelúia, allelúia. %s. V. %s. Allelúia. Glória. %s.' % (whole.rstrip(','), cue, v, cue)

# Prime's R. on a Totum Duplex outside Septuagesima - Easter: "Responsoria Horarum semper dicuntur cum duplici Alleluia, præterquam a
# Septuagesima usque ad Pascha" (§ XX.1, p. [27], pdf 47; § XIX.2 likewise). Prime's R. Jesu Christe is one of the "Responsoria
# Horarum": p. 267 (pdf 345) "quotidie dicuntur Responsoria Horarum cum Allelúia ... secundum quod suo loco notatur", and in its
# place, p. 343 (pdf 421), Prime's R. is printed with the double Allelúia; p. 294 (pdf 372), the exception at the Innocents, names
# it: "Responsoria ad Primam, Tertiam, Sextam et Nonam dicantur absque Allelúia"; p. 214 (pdf 292) counts it among the "RR.
# Horarum" (all read on the page images 16 Dec 2026). The form as printed p. 343, with the verse of the day.
PRIME_TD_NOTE = ('with the double Allelúia: § XX.1 (p. [27], pdf 47): "Responsoria Horarum semper dicuntur cum duplici Alleluia, præterquam a '
                 'Septuagesima usque ad Pascha"; Prime\'s R. is one of them (p. 267, pdf 345: "quotidie dicuntur Responsoria Horarum cum '
                 'Allelúia ... secundum quod suo loco notatur", and p. 343, pdf 421, prints Prime\'s R. so; p. 294, pdf 372: "Responsoria ad '
                 'Primam, Tertiam, Sextam et Nonam dicantur absque Allelúia" at the Innocents); set out as printed p. 343 (pdf 421), read on the '
                 'page image, with the verse of the day')
def prime_resp_question(day):
    """the ruling on Prime's R. on a Totum Duplex day in Advent, recorded in questions.json (f1b, 16 Dec 2026, from F1's reading)"""
    day.question('Prima', 'Responsorium breve', "Prime's short responsory on a Totum Duplex day in Advent: with the double Allelúia, as the "
                 "other Hours (\"Responsoria Horarum\"), or without?", 'Brev. S.O.P. 1924, p. [27] (pdf 47); p. 267 (pdf 345); p. 343 (pdf 421); '
                 'p. 294 (pdf 372); p. 214 (pdf 292)', status='settled',
                 ruling='From the book, read on the page images 16 Dec 2026 (F1): Prime\'s R. is one of the "Responsoria Horarum" and takes the '
                        'double Allelúia. § XX.1 (p. [27], pdf 47): "Responsoria Horarum semper dicuntur cum duplici Alleluia, præterquam a '
                        'Septuagesima usque ad Pascha"; p. 267 (pdf 345): "quotidie dicuntur Responsoria Horarum cum Allelúia ... secundum quod '
                        'suo loco notatur"; p. 343 (pdf 421) prints Prime\'s R. "Jesu Christe, Fili Dei vivi, miserére nobis, * Allelúia, '
                        'allelúia. Jesu Christe. V. Qui natus es de Vírgine María. Allelúia. Glória. Jesu Christe."; p. 294 (pdf 372) names '
                        'Prime in the Innocents\' exception: "Responsoria ad Primam, Tertiam, Sextam et Nonam dicantur absque Allelúia"; '
                        'p. 214 (pdf 292): "Versus Qui ventúrus es in mundum, dicatur ad Primam per totum Adventum, etiam in festis Sanctorum, '
                        'nisi aliter notetur".')
def prime_resp_td(verse):
    bl = S.blocks(421, 421)
    i = next(k for k, b in enumerate(bl) if b['t'].startswith('R. Jesu Christe, Fili Dei vivi'))
    t = bl[i]['t'] + ' ' + bl[i + 1]['t']
    if t != 'R. Jesu Christe, Fili Dei vivi, miserére nobis, * Allelúia, allelúia. Jesu Christe. V. Qui natus es de Vírgine María. Allelúia. Glória. Jesu Christe.':
        raise SystemExit('Prime R. p. 343: ' + t)
    if not re.match(r'^Qui [^.]+\.$', verse): raise SystemExit('Prime R.: verse %r' % verse)
    return t.replace('Qui natus es de Vírgine María.', verse), [421]

def resp_br(day, H, t, pages, how, note=''):
    add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(vr(t)), pages, how, note)

# the benedictions of the three Nocturns, p. [56] (pdf 76), read on the page image (16 Dec 2026; the page sets some words without
# accents: the accents as the site writes them throughout (the lead's ruling 16 Dec 2026), as assemble24.BENED)
BEN9 = [['Benedictióne perpétua benedícat nos Pater ætérnus.', 'Unigénitus Dei Fílius nos benedícere et adjuváre dignétur.', 'Spíritus sancti grátia illumináre dignétur sensus et corda nostra.'],
        ['Deus Pater omnípotens sit nobis propítius et clemens.', 'Ad gáudia Paradísi perdúcat nos misericórdia Christi.', 'Ignem sui amóris accéndat Deus in córdibus nostris.'],
        [A.BENED['hom'], A.BENED[1], A.BENED[2]]]
BEN9_CITE = 'Brev. S.O.P. 1924, p. [56] (pdf 76), Benedictiones ante Lectiones in Matutinis, In %s Nocturno — read on the page image (16 Dec 2026)'
JUBE = '; "Jube domne benedícere" by p. 390 (pdf 468): "Jube domne benedícere omnibus semper præmittitur Benedictionibus"'

def lesson_end(lines, notes):
    """the ending of a lesson: "Hæc dicit..." written out (p. 210, pdf 288), "R. Deo grátias" printed, or the clausula Tu autem
    added by the rubric p. 390 (pdf 468)"""
    last = lines[-1]
    if re.search(r'Hæc dicit\.\.\.?$', last):
        lines[-1] = re.sub(r'Hæc dicit\.\.\.?$', A.HAEC, last); notes.append(A.HAEC_NOTE)
    elif re.search(r'Hæc dicit Dóminus Deus: Convertímini ad me,? et salvi éritis\.$', last): pass
    elif re.search(r'\sR\. Deo grátias\.$', last): lines[-1] = re.sub(r'\s*R\. Deo grátias\.$', '', last)
    elif re.search(r'Tu autem Dómine\.?$', last): lines[-1] = re.sub(r'\s*Tu autem Dómine\.?$', ' ' + A.TU, last); notes.append('"Tu autem Dómine" completed as printed p. 21 (pdf 99)')
    else: lines[-1] = last + ' ' + A.TU; notes.append(A.TU_NOTE)
    lines.append('<r>℟.</r> Deo grátias.')
    return lines

def lessons_T(T):
    """{numeral: (head lines, text lines, pages)} of the lessons printed in the Proper of Time"""
    idx = [(k, m.group(1)) for k, b in enumerate(T) for m in [re.match(r'^Lectio (j|ij|iij|iv|v|vj|vij|viij|ix)\b', b['t'])] if m]
    out = {}
    for n, (i, num) in enumerate(idx):
        hl, pg = [], [T[i]['pg']]
        k = i - 1; pre = []
        while num in ('j', 'iv', 'vij') and k >= 0 and T[k]['cat'] == 'Text' and not re.match(r'^(R\.|V\.|Invitatorium|Hymnus|Psalmi|Ante Laudes|¶|Antiphonæ|Non |[A-Z ]{6,}$)', T[k]['t']):
            pre.insert(0, T[k]); k -= 1
        hl += ['<r>%s</r>' % re.sub(r'\s+', ' ', b['t']) for b in pre]; pg += [b['pg'] for b in pre]
        cap = re.sub(r'\s*\(vel [ijvx]+( si Dominica fuerit)?\)', '', re.sub(r'^Lectio [ijvx]+\s*', '', T[i]['t'])).strip()
        if cap: hl.append('<r>%s</r>' % cap)
        end = idx[n + 1][0] if n + 1 < len(idx) else len(T)
        lines = []
        for b in T[i + 1:end]:
            if re.match(r'^(R\.\s*[ijvx]+\b|Ad (Benedictus|Magnificat)|Non repetatur|Non dicatur|Ante Laudes|IN [IV]+ NOCTURNO)', b['t']) or b['cat'] == 'Section-header': break
            t = re.sub(r'\s+', ' ', b['t']); pg.append(b['pg'])
            if re.match(r'^(Homil|Sermo|\(|Cap\.\s*[IVXLC\d]+\.?$|Léctio sancti|De |Incipit)', t): lines.append('<r>%s</r>' % t); continue
            if re.match(r'^R\. Deo grátias\.$', t): lines[-1] += ' R. Deo grátias.'; continue
            if lines and not lines[-1].startswith('<r>'):
                lines[-1] = lines[-1][:-1] + t if re.search(r'\w-$', lines[-1]) and t[:1].islower() else lines[-1] + ' ' + t
            else: lines.append(t)
        out[num] = (hl, lines, pg)
    return out

def matins9(day, H, inv, hymn, noct, les, resp, bvm_ben=None, te_deum=True, after9=None):
    """inv, hymn: (la, pages, how[, note]); noct: 3 x (psalm items, (V. text, pages, how)); les: 9 x (head lines, text lines,
    pages, how, notes); resp: 9 x (text, pages, how, note); bvm_ben: 9 x (text, pages) (the feasts of Our Lady)"""
    A.opening(day, H)
    add(day, H, *inv)
    add(day, H, *hymn)
    for nn in range(3):
        items, (vt, vp, vh) = noct[nn]
        hp_ = list(items[0][2])[:1]
        day.add(H, '<h>In %s Nocturno</h>' % ['I', 'II', 'III'][nn], hp_, cite=cite(hp_), en='<h>%s Nocturn</h>' % ['First', 'Second', 'Third'][nn])
        psalms(day, H, items)
        add(day, H, '\n'.join(vr(vt)), vp, vh)
        A.pater_ante_lectionem(day, H)
        for k in range(3):
            n = nn * 3 + k
            homily = n == 6 and any(l.startswith('<r>Homil') for l in les[n][0] + les[n][1])
            if bvm_ben: bt, bp = bvm_ben[n]; bc = cite(bp, 'machine')
            else:
                bt = BEN9[nn][k] if not (n == 6 and not homily) else A.BENED['j']
                bp = [76]; bc = BEN9_CITE % ['I', 'II', 'III'][nn]
            day.add(H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if k else '') + bt + '\n<r>℟.</r> Amen.', bp, eye=not bvm_ben, cite=bc + (JUBE if k else ''))
            hl, tl, lp, lh, ln = les[n]
            notes = list(ln)
            tl = lesson_end(list(tl), notes)
            add(day, H, '<h>Lectio %s</h>\n' % LN[n] + '\n'.join(hl + tl), lp, lh, '; '.join(notes))
            rt, rp, rh, rn = resp[n]
            add(day, H, '<h>Responsorium %s</h>\n' % LN[n] + '\n'.join(resp_lines(rt)), rp, rh, rn)
    if after9: add(day, H, *after9)
    if te_deum:
        bl = blocks_between(S.blocks(85, 86), r'^Te Deum laudámus', r'^In te, Dómine, sperávi', incl_end=True)
        tl = [re.sub(r'herditáti', 'hereditáti', b['t']) for b in bl if not b['t'].startswith('Hic genuflectitur')]
        gn = first(bl, r'^Hic genuflectitur')
        tl.insert(next(i for i, l in enumerate(tl) if l.startswith('Te ergo quæsumus')), '<n>%s</n>' % gn['t'])
        tl = [x for l in tl for x in (l.split(' Te ætérnum') if l.startswith('Te Deum laudámus') else [l])]
        tl = [('Te ætérnum' + l if i == 1 else l) for i, l in enumerate(tl)]
        add(day, H, '<h>Canticum Te Deum</h>\n' + '\n'.join(tl), [b['pg'] for b in bl], 'machine', '"herditáti" read as "hereditáti" (the reader\'s slip); Psalter p. 9 (pdf 85): "Canticum SS. Ambrosii et Augustini"')

def invit(it, ipg, how, full=None, part=None, note=''):
    """the invitatory with Psalm 94 (p. 56, pdf 134 / the Psalter's), the antiphon whole or its second half as printed there"""
    full = full or it.replace('* ', '')
    part = part or it.split('* ')[-1]
    ps94 = PS['94:1']
    L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + it]
    for kind, l in ps94['lines']:
        if kind == 'v': L.append(l)
        elif 'integrum' in l: L.append('<r>Ant.</r> ' + full)
        elif 'altera' in l: L.append('<r>Ant.</r> ' + part)
    return ('\n'.join(L), ipg + ps94['pages'], how, note)

# ------------------------------------------------------------------ Memoriae
def mem(day, H, head, ant, ap, ah, v, vp, vh, ora, op, oh, note=''):
    la = '<h>%s</h>\n<r>Ant.</r> %s\n' % (head, ant) + A.ORA % (v[0], v[1], ora)
    pages = sorted(set(ap + vp + op))
    how = 'machine' if 'machine' in (ah, vh, oh) else ('fix' if 'fix' in (ah, vh, oh) else 'eye')
    c = 'Ant. %s; V. %s; Oratio %s' % (cite(ap, ah), cite(vp, vh), cite(op, oh))
    day.add(H, la, pages, eye=how != 'machine', cite=c.replace('Brev. S.O.P. 1924, ', '') .replace('Ant. ', 'Brev. S.O.P. 1924: Ant. ', 1) + ('; ' + note if note else ''))

ADV17 = None
def adv17():
    global ADV17
    if ADV17 is None: ADV17 = Lab('labels_breviarium_1924', '12-17_2')
    return ADV17
O_DAY = {17: 0, 18: 1, 19: 2, 20: 4, 21: 5, 22: 6, 23: 7}
def excita():
    L = adv17()
    return L.t(15, r'^Excita, quæsumus Dómine, poténtiam tuam, et veni, et magna'), L.p(15)

def mem_adventu_vesp(day, H):
    """"Septem proximis diebus ante Vigiliam Nativitatis cum aliquod festum in iisdem contigerit celebrari, Memoria de Adventu in
    Vesperis fiat per unam ex sequentibus Antiphonis, servato ordine quo hic positæ sunt"; "Sequens V. dicatur quotidie ad
    Memoriam de Adventu in Vesperis"; the prayer "Sabbato ante Dominicam IV et deinceps quotidie usque ad Vigiliam Nativitatis
    Domini exclusive" (pp. 1002-1003, pdf 1076-1077)"""
    L = adv17(); d = datetime.date.fromisoformat(day.date).day
    i = O_DAY[d]
    at, ap = L.j([i, i + 1] if d == 19 else [i], r'^Die %d\b' % d)
    o, opg = excita()
    vt = L.t(9, r'^V\. Roráte')
    mem(day, H, 'Memoria de Adventu', ant_text(at), ap, 'machine', [x.strip() for x in re.split(r'\s*R\.\s*', re.sub(r'^V\.\s*', '', vt))], L.p(9), 'machine', o, opg, 'machine',
        'p. 1002 (pdf 1076): "Memoria de Adventu in Vesperis fiat per unam ex sequentibus Antiphonis"')

def mem_adventu_laud(day, H, ant, ap, ah, note=''):
    """the Memoria of the Advent feria at Lauds: its Benedictus antiphon, the Advent V. of Lauds (Psalter p. 69, "Ad Laudes ...
    Capitulum, Hymnus et V. de Tempore Adventus, ut in Psalterio", p. 215, pdf 293), "Oratio Dominicæ ... vel ad Memoriam Feriæ
    in Laudibus et Vesperis" (p. 216, pdf 294)"""
    adv = blocks_between(psec24.sections()[('f2', 'laud2')], r'^IN ADVENTU', r'^AB OCTAVA')
    vb = first(adv, r'^V\. Vox clamántis')
    v = [x.strip() for x in re.split(r'\s*R\.\s*', re.sub(r'^V\.\s*', '', re.sub(r'\s*Ad Benedictus.*$', '', vb['t'])))]
    ob = first(S.blocks(322, 322), r'^Excita, quæsumus Dómine poténtiam')
    mem(day, H, 'Memoria de Adventu', ant, ap, ah, v, [vb['pg']], 'machine', ob['t'], [ob['pg'], 294], 'machine', note)

def mem_dominic_silos(day, H, hour):
    """St Dominic of Silos, Duplex (p. 1003, pdf 1077), Commune unius Abbatis "ut in Communi unius Confessoris Pontificis"
    (p. 97*): at Lauds the Benedictus antiphon and V. of Lauds (p. 84*), at II Vespers the Magnificat antiphon (p. 87*) and V.
    of the I Vespers (p. 75*) (§ XXXII.6-7, p. [42])"""
    cp = FIX['conf_pont']
    o = Lab('labels_breviarium_1924', '12-20')
    ot = o.t(3, r'^Deus qui Ecclésiam tuam beáti Domínici')
    if hour == 'laudes':
        mem(day, H, 'Memoria S. Dominici Abbatis', cp['laud']['ben'], [1984], 'fix', cp['laud']['V'], [1984], 'fix', ot, o.p(3), 'machine',
            'Commune unius Abbatis p. 97* (pdf 1997): "Omnia fiant ut in Communi unius Confessoris Pontificis"')
    else:
        mem(day, H, 'Memoria S. Dominici Abbatis', cp['v2']['magn'], [1987], 'fix', cp['v1']['V'], [1975], 'fix', ot, o.p(3), 'machine',
            'Commune unius Abbatis p. 97* (pdf 1997): "Omnia fiant ut in Communi unius Confessoris Pontificis"; II Vesperæ: "Capitulum, Hymnus et V. ut in j Vesperis" (p. 87*)')

# ------------------------------------------------------------------ the Hours shared by the Offices
def prime(day, H, ant, ap, ah, keys, fest, preces, rv, rvp, rvh, ora=None, hymn_bvm=False, note=''):
    """Prime: Jam lucis (Psalter p. 22), the psalms under the antiphon, Capitulum Regi sæculórum ("dicatur ad Primam omnibus
    Dominicis et Festis etiam trium Lectionum", p. 30, pdf 108), R. Jesu Christe with its V. (rv), V. Exsúrge; with or without
    the Preces (§ XLII.4, p. [47]); Oratio In hac hora ("Si dictum fuerit Capitulum Regi sæculórum", p. 31, pdf 109)"""
    sec = psec24.sections(); D = sec[('dom', 'prim')]
    A.opening(day, H)
    hy = blocks_between(D, r'^Hymnus$', r'^¶ Antiphona cum Psalmis')
    hl, hp = lines_of(hy[1:])
    t = '\n'.join(hl)   # p. 22 read in runs: each stanza on a line of its own (the layout only)
    for w in ('Linguam refrénans', 'Sint pura cordis', 'Ut cum dies abscésserit', 'Deo Patri sit glória'):
        t = re.sub(r'\s+' + w, '\n' + w, t, count=1)
    hl = t.split('\n')
    if hymn_bvm: add(day, H, '<h>Hymnus</h>\n' + '\n'.join(bvm_doxology(hl)), hp, 'machine', 'the two last strophes ' + BVM_CITE)
    else: add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    psalms(day, H, [(k, None, [], 'machine') for k in keys], one=(ant, ap, ah), note=fest)
    cap = first(D, r'^Capitulum I Tim'); capt = D[D.index(cap) + 1]
    add(day, H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), capt['t']), [cap['pg'], capt['pg']])
    resp_br(day, H, rv, rvp, rvh, note)
    vx = first(D, r'^V\. Exsúrge')
    add(day, H, '\n'.join(vr(vx['t'])), [vx['pg']])
    if preces:
        pr = blocks_between(D, r'^MODUS DICENDI PRECES AD PRIMAM', r'^¶ Si vero dictum fuerit')
        pl_, pp = lines_of(pr[1:])
        add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Dicto|Deinde|¶)', l) else l for l in pl_ if not l.startswith('Dóminus vobíscum')), pp)
    else:
        cb = blocks_between(D, r'^Deinde, nisi Preces dicendæ fuerint', r'^Deinde dicatur:')
        cl, cp_ = lines_of(cb)
        add(day, H, '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Deinde|Chorus|Respondeat|Postea|Quo finito|¶)', l) else re.sub(r'\s*R\. Amen\.$', '\n<r>℟.</r> Amen.', l) for l in cl), cp_)
    hh = blocks_between(D, r'^Orémus Oratio', r'^Dóminus vobíscum')
    hl_, hp_ = lines_of(hh[1:])
    add(day, H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ' '.join(hl_), hp_ + [first(D, r'^¶ Si dictum fuerit Capitulum Regi')['pg']])
    A.conclusion(day, H, terminandi=False)

def lectio_evangelium_extra(day, H, PR):
    """Sundays and feasts "De Evangelio occurrente legendum est" (p. 395, pdf 473); the Breviary does not print these days'
    Gospel: "¶ Fratres qui extra Chorum aut Capitulum sunt, si Evangelium proprium in promptu non habuerint, dicant:" (p. 21,
    pdf 99), the provision the site uses (the lead's ruling 16 Dec 2026: the site is for private recitation)"""
    bl = S.blocks(99, 99)
    jb = first(bl, r'^Postea dicto Jube Domne benedícere, si de Evangelio')
    m = re.match(r'^(.*?detur Benedictio:)\s*(.*?)\s*R\. Amen\.$', jb['t'])
    add(day, H, '<n>%s</n>\n%s\n<r>℟.</r> Amen.' % m.groups(), [jb['pg']])
    fr = first(bl, r'^¶ Fratres qui extra Chorum'); sj = bl[bl.index(fr) + 1]; ev = bl[bl.index(fr) + 2]
    t = re.sub(r'\s*Tu autem Dómine miserére nostri\.\s*R\. Deo grátias\.$', '', ev['t'])
    add(day, H, '<h>Lectio de Evangelio</h>\n<n>%s</n>\n<r>%s</r>\n%s %s\n<r>℟.</r> Deo grátias.' % (fr['t'], sj['t'], t, A.TU), [fr['pg'], ev['pg']], 'machine',
        'p. 395 (pdf 473): "De Evangelio occurrente legendum est omnibus diebus Dominicis, et festis Simplicibus et supra"; the Gospel of the day is not printed in the Breviary')
    day.question(H, 'Lectio de Evangelio', 'Pretiosa: the Gospel of the day is not printed in the Breviary for this day: the provision of p. 21 for one outside choir ("si Evangelium proprium in promptu non habuerint, dicant: ... In princípio") is shown.', 'Brev. S.O.P. 1924, pp. 21, 395 (pdf 99, 473)',
                 status='settled', ruling='The lead, 16 Dec 2026: the site is for private recitation; the p. 21 provision is used, cited')

def lectio_evangelium_vigil(day, H, PR):
    bl = S.blocks(99, 99)
    jb = first(bl, r'^Postea dicto Jube Domne benedícere, si de Evangelio')
    m = re.match(r'^(.*?detur Benedictio:)\s*(.*?)\s*R\. Amen\.$', jb['t'])
    add(day, H, '<n>%s</n>\n%s\n<r>℟.</r> Amen.' % m.groups(), [jb['pg']])
    T = S.blocks(329, 329)
    r = first(T, r'^Dicatur hoc Evangelium'); sm = T[T.index(r) + 1]; cp = T[T.index(r) + 2]; ev = T[T.index(r) + 3]
    t = re.sub(r'\s*Tu autem Dómine\.?$', '', ev['t'])
    add(day, H, '<h>Lectio de Evangelio</h>\n<n>%s</n>\n<r>%s %s</r>\n%s %s\n<r>℟.</r> Deo grátias.' % (r['t'], sm['t'], cp['t'], t, A.TU), [r['pg']], 'machine',
        '"Tu autem Dómine" completed as printed p. 21 (pdf 99); p. 395 (pdf 473): "Item in Vigilia Nativitatis Domini, Evangelium de Vigilia legatur, sive fuerit Dominica, sive non"')

def minor(day, H, hk, ant, ap, ah, keys, cap, capp, caph, rb, rbp, rbh, v, vp, vh, ora, op, oh, preces=False, hymn_bvm=False, rnote=''):
    """Terce, Sext, None: the hymn of the Psalter (Sunday), the psalms under one antiphon, chapter, short responsory, V., prayer"""
    sec = psec24.sections()
    A.opening(day, H)
    Q = sec[('dom', hk)]
    hb = blocks_between(Q, r'^(AD \w+ )?Hymnus$', r'(^|\s)Amen\.?$', incl_end=True)
    if not hb or len(hb) < 3: hb = blocks_between(sec[{'tert': ('f2', 'tert'), 'sext': ('f5', 'sext'), 'non': ('f5', 'non')}[hk]], r'^(AD \w+ )?Hymnus$', r'Amen\.$', incl_end=True)
    hl, hp = lines_of(hb[1:])
    hl[0] = re.sub(r'^R ector\b', 'Rector', hl[0])
    if hl[-1] == 'Amen': hl[-1] = 'Amen.'
    if hymn_bvm: add(day, H, '<h>Hymnus</h>\n' + '\n'.join(bvm_doxology(hl)), hp, 'machine', 'the two last strophes ' + BVM_CITE)
    else: add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    psalms(day, H, [(k, None, [], 'machine') for k in keys], one=(ant, ap, ah))
    add(day, H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % cap, capp, caph)
    resp_br(day, H, rb, rbp, rbh, rnote)
    add(day, H, '\n'.join(vr(v)), vp, vh)
    if preces: raise SystemExit('Preces at the little Hours of a feast: not built')
    add(day, H, '<h>Oratio</h>\n' + ora, op, oh)
    A.conclusion(day, H)

def sunday_hours(hk):
    """the Sunday's psalms of Terce, Sext, None (Psalter pp. 34-39) and its Advent chapter, R. and V. ("A DOMINICA I ADVENTUS
    AD VIGILIAM NATIVITATIS DOMINI")"""
    sec = psec24.sections(); Q = sec[('dom', hk)]
    A._used.clear()
    keys = [k for k, _, _ in A.section_psalms(Q, 'pa')]
    i = next(k for k, b in enumerate(Q) if b['t'].startswith('A DOMINICA I ADVENTUS'))
    adv = Q[i:i + 6]
    cap = first(adv, r'^Capitulum'); capt = adv[adv.index(cap) + 1]
    rb = first(adv, r'^R\. '); vb = adv[adv.index(rb) + 1]
    return keys, ((re.sub(r'^Capitulum\s*', '', cap['t']), capt['t']), [cap['pg'], capt['pg']]), (rb['t'], [rb['pg']]), (re.sub(r'^V ', 'V. ', vb['t']), [vb['pg']])

FEST = 'p. 26 (pdf 104): "in Totis Duplicibus I et II classis, in Festis Domini, B. Mariæ V. ..., Apostolorum ... ad Primam, Tertiam, Sextam, et Nonam dicuntur Psalmi de Dominica, sub Antiphonis Officio diei congruentibus ...; sed ad Primam loco Psalmi 117 Confitémini, in ipsa etiam die Dominica, semper dicitur Psalmus 53"; § XII.3 (p. [22])'
FESTAL_PRIME = ['53:3', '118:1#2', '118:17#2']      # "ad Primam loco Psalmi 117 Confitémini ... semper dicitur Psalmus 53" (p. 26-27, pdf 104-105)
TD1V = None
def td_vesp1_keys():
    """"IN TOTIS DUPLICIBUS AD I VESPERAS" (Psalter pp. 45-47, pdf 123-125; § XIX.1, p. [26]-[27])"""
    A._used.clear()
    return [k for k, _, _ in A.section_psalms(psec24.sections()[('dom', 'vesp1td')], 'pa') if not k.startswith('C:')]

def vesp_feast(day, H, items_or_keys, one, cap, capp, caph, resp, hymn, hp, hh, v, vp, vh, magn, mp, mh, ora, op, oh, mems):
    A.opening(day, H)
    if one: psalms(day, H, [(k, None, [], 'machine') for k in items_or_keys], one=one)
    else: psalms(day, H, items_or_keys)
    add(day, H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % cap, capp, caph)
    if resp: add(day, H, '<h>Responsorium</h>\n' + '\n'.join(resp_lines(resp[0])), resp[1], resp[2], '§ XIX.1 (p. [27]): "Post Capitulum dicatur Responsorium"')
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hymn), hp, hh)
    add(day, H, '\n'.join(vr(v)), vp, vh)
    mk = next(k for k, r in PS.items() if r['head'].startswith('Canticum B. Mari') and r['pages'][0] == 168)
    la, en, pg = prow(mk, magn, magn)
    day.add(H, '<h>Canticum: Magnificat</h>\n' + la, pg + mp, eye=False, cite=cite(pg) + '; Ant. ' + cite(mp, mh).replace('Brev. S.O.P. 1924, ', ''), en='<h>Canticle: Magnificat</h>\n' + en)
    add(day, H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ora, op, oh)
    for m in mems: m()
    A.conclusion(day, H)

def lauds_feast(day, H, ante, antes, laud_items, cap, capp, caph, hymn, hp, hh, v, vp, vh, ben, bp, bh, ora, op, oh, mems):
    add(day, H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', ante[0]))), ante[1], ante[2])
    A.opening(day, H)
    psalms(day, H, laud_items)
    add(day, H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % cap, capp, caph)
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hymn), hp, hh)
    add(day, H, '\n'.join(vr(v)), vp, vh)
    zk = next(k for k, r in PS.items() if r['head'].startswith('Canticum Zachari'))
    la, en, pg = prow(zk, ben, ben)
    day.add(H, '<h>Canticum: Benedictus</h>\n' + la, pg + bp, eye=False, cite=cite(pg) + '; Ant. ' + cite(bp, bh).replace('Brev. S.O.P. 1924, ', ''), en='<h>Canticle: Benedictus</h>\n' + en)
    add(day, H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ora, op, oh)
    for m in mems: m()
    A.conclusion(day, H)

def sunday_lauds_keys():
    M = psec24.sections()[('dom', 'mat')]
    i = next(k for k, b in enumerate(M) if b['t'].startswith('DOMINICA AD LAUDES I'))
    A._used.clear()
    return [k for k, _, _ in A.section_psalms(M[i:], 'pa')], first(M[i:], r'^¶ In Adventu: Antiphonæ de Laudibus')

def ants5(lines):
    """the five antiphons of Lauds "ET PER HORAS" from their printed texts ("1. ... Psalmus Dóminus regnávit, cum ceteris, pag. 11.")"""
    return [re.sub(r'\s*Psal-?\s*(mus)?\s*Dóminus regnávit,? cum ceteris,? pag\.\s*(11|II)\.?$', '', re.sub(r'^(I|\d)\.\s*', '', l)).strip() for l in lines]

# ------------------------------------------------------------------ the IV Sunday of Advent
def build_sunday(date, e):
    day = A.Day(date, e)
    sec = psec24.sections()
    T = blocks_between(S.blocks(319, 323), r'^DOMINICA IV ADVENTUS', r'^FERIA SECUNDA')
    M = sec[('dom', 'mat')]
    li = next(k for k, b in enumerate(M) if b['t'].startswith('DOMINICA AD LAUDES I'))
    H = 'Matutinum'
    inv = first(T, r'^Invitatorium')
    it = re.sub(r'^Invitatorium\s+', '', inv['t'])
    hb = blocks_between(M, r'^PER ADVENTUM', r'^Amen\.$', incl_end=True)
    hl, hp = lines_of([b for b in hb[1:] if b['t'] != 'Hymnus'])
    hr = first(T, r'^Hymnus Verbum supérnum')
    A._used.clear()
    pss = A.section_psalms(M[:li], 'adv')
    if len(pss) != 9: raise SystemExit('%s: %d psalms at Matins' % (date, len(pss)))
    noct = []
    for nn in range(3):
        items = [(k, a, [apg], 'machine') for k, a, apg in pss[nn * 3:nn * 3 + 3]]
        ab = first(M[:li], re.escape(pss[nn * 3 + 2][1][:30]))
        vb = M[M.index(ab) + 1]
        if not vb['t'].startswith('V.'): raise SystemExit('%s: the Advent V. of Nocturn %d not found' % (date, nn + 1))
        noct.append((items, (vb['t'], [vb['pg']], 'machine')))
    LS = lessons_T(T)
    RS = A.responsories(T)
    les = [(LS[n][0], LS[n][1], LS[n][2], 'machine', []) for n in LN]
    resp = [(RS[n][0], RS[n][1], 'machine', '') for n in LN]
    rr = first(T, r'^R\. Montes Israël\.$'); nd = first(S.blocks(291, 291), r'^¶ Non dicitur Te Deum, per totum Adventum')
    ps_rub = first(T, r'^Psalmi, Ant\. et VV\. Nocturnorum')
    day.add(H, '<n>%s</n>' % ps_rub['t'], [ps_rub['pg']], cite=cite([ps_rub['pg']]))
    matins9(day, H, invit(it, [inv['pg']], 'machine'), ('<h>Hymnus</h>\n' + '\n'.join(hl), hp + [hr['pg']], 'machine', 'p. 241 (pdf 319): "Hymnus Verbum supérnum pródiens, pag. 2"'),
            noct, les, resp, te_deum=False, after9=('<n>%s</n>\n<r>℟.</r> %s' % (nd['t'], re.sub(r'^R\.\s*', '', rr['t'])), [nd['pg'], rr['pg']], 'machine'))
    # the Matins rows begin with the rubric of p. 241: move it after the hymn
    rows = day.h[H]; r0 = rows.pop(0); rows.insert(3, r0)
    # ---------------- Lauds
    H = 'Laudes'
    keys, rub = sunday_lauds_keys()
    i0 = next(k for k, b in enumerate(T) if b['t'].startswith('ET PER HORAS ANTIPHONÆ'))
    al, ap_ = [], []
    for b in T[i0 + 1:]:
        if re.match(r'^(I|\d)\. ', b['t']): al.append(b['t']); ap_.append(b['pg'])
        elif al and b['cat'] == 'Text' and not re.match(r'^(Capitulum|Ad Benedictus)', b['t']):
            al[-1] = al[-1][:-1] + b['t'] if re.search(r'\w-$', al[-1]) else al[-1] + ' ' + b['t']
        else: break
    ants = ants5(al)
    if len(ants) != 5 or len(keys) != 5: raise SystemExit('%s Lauds: %d antiphons, %d psalms' % (date, len(ants), len(keys)))
    D = sec[('dom', 'laud2')]
    adv = blocks_between(D, r'^IN DOMINICIS ADVENTUS', r'^DOMINICIS AB OCTAVA')
    cap = first(adv, r'^Capitulum'); capt = adv[adv.index(cap) + 1]; capt2 = adv[adv.index(cap) + 2]
    hy = blocks_between(adv, r'^Hymnus$', r'^V\.'); hyl, hyp = lines_of(hy[1:])
    vb = first(adv, r'^V\. Vox clamántis')
    bb = first(T, r'^Ad Benedictus'); ob = first(T, r'^Oratio$'); ot = T[T.index(ob) + 1]
    ante = first(T, r'^Ante Laudes')
    lauds_feast(day, H, (ante['t'], [ante['pg']], 'machine'), None,
                [(k, a, [p, rub['pg']], 'machine') for k, a, p in zip(keys, ants, ap_)],
                (re.sub(r'^Capitulum\s*', '', cap['t']), capt['t'] + ' ' + capt2['t']), [cap['pg'], capt['pg'], capt2['pg']], 'machine',
                hyl, hyp, 'machine', vb['t'], [vb['pg']], 'machine', ant_text(bb['t']), [bb['pg']], 'machine', ot['t'], [ob['pg'], ot['pg']], 'machine',
                [lambda: mem_dominic_silos(day, 'Laudes', 'laudes')])
    # ---------------- Prime and the Hours
    keysP = ['117:1#1', '118:1', '118:17']
    rbA = first(S.blocks(292, 292), r'^R\. Jesu Christe')
    pr_rub = first(S.blocks(292, 292), r'^Psalmus Confitémini cum duobus sequentibus')
    prime(day, 'Prima', ants[0], ap_[:1], 'machine', keysP, 'p. 214 (pdf 292): "%s"' % pr_rub['t'], e['preces']['prima'], rbA['t'], [rbA['pg']], 'machine',
          note='p. 214 (pdf 292): "Versus Qui ventúrus es in mundum, dicatur ad Primam per totum Adventum"')
    A.pretiosa(day, 'Prima', lectio_evangelium_extra)
    ob2 = first(T, r'^Oratio$'); ot2 = T[T.index(ob2) + 1]
    for H, hk, n in (('Tertia', 'tert', 1), ('Sexta', 'sext', 2), ('Nona', 'non', 4)):
        ks, (cap_, capp), (rbt, rbp), (vt, vp) = sunday_hours(hk)
        minor(day, H, hk, ants[n], [ap_[n]], 'machine', ks, cap_, capp, 'machine', rbt, rbp, 'machine', vt, vp, 'machine',
              ot2['t'], [ot2['pg']], 'machine')
    # ---------------- Vespers: the I Vespers of St Thomas (§ XXXI.3, p. [39]; the engine)
    vesp_thomas(day, 1)
    A.compline(day, sec, e, 'dom')
    return day

# ------------------------------------------------------------------ St Thomas the Apostle (pp. 1005-1008; Commune Apostolorum pp. 28*-41*)
CA = None; TH = None
ANT_HOC = 'Hoc est præcéptum meum, ut diligátis ínvicem, sicut diléxi vos.'     # pp. 37*-38*, 41* (pdf 1937-1938, 1941), read on the page images
def ca():
    global CA, TH
    if CA is None: CA = Lab('labels_1924_commune', 'commune_apostolorum_et_evangelistarum'); TH = Lab('labels_breviarium_1924', '12-21')
    return CA, TH

def vesp_thomas(day, which):
    C, P = ca()
    H = 'Vespera'
    if which == 1:
        a, ap = C.j([49], r'^Super Psalmos Ant\. Estóte fortes')
        rubr = re.search(r'\s*(\(Infra Septuagesimam.*?\))\.?$', a).group(1)
        a = ant_text(re.sub(r'\s*\(Infra Septuagesimam.*?\)\.?$', '', a))
        keys = td_vesp1_keys()
        cap = (C.t(51, r'^Capitulum Ephes\. 2').replace('Capitulum ', ''), C.j([52, 53])[0]); capp = C.p(51, 52, 53)
        mt, mp = P.j([4], r'^Ad Magnificat Ant\. O Thoma'); ot, op = P.j([6], r'^Da nobis')
        sun = lambda: mem_dominica_vesp(day)
        mems = [sun, lambda: mem_dominic_silos(day, 'Vespera', 'vesperae')]
        vesp_feast(day, H, keys, (a, ap, 'machine'), cap, capp, 'machine', (C.t(57, r'^R\. Vos estis lux mundi'), C.p(57), 'machine'),
                   [C.t(i) for i in range(59, 65)], C.p(*range(59, 65)), 'machine', C.t(65, r'^V\. In omnem terram'), C.p(65), 'machine',
                   ant_text(mt), mp, 'machine', ot, op, 'machine', mems)
        r0 = day.h[H][1][0]
        day.k[r0] += '; Commune Apostolorum p. 28* (pdf 1928): "Sequentes Psalmi dicuntur in omni festo Toto Duplici ad primas Vesperas"; § XIX.1 (p. [27]): "Una sola Antiphona dicitur super Psalmos"; the antiphon\'s note "%s"' % rubr
    else:
        C.t(364, r'^Ant\. Hoc est præcéptum'); a, ap = 'Ant. ' + ANT_HOC, [1941]       # read on the page image
        keys = ['109:1', '112:1', '115:1', '125:1', ('138:1', '138:14')]
        cap = (C.t(51).replace('Capitulum ', ''), C.j([52, 53])[0]); capp = C.p(51, 52, 53, 365)
        mt, mp = C.j([368], r'^Ad Magnificat Ant\. In regeneratióne'); ot, op = P.j([6], r'^Da nobis')
        vesp_feast(day, H, keys, (ant_text(a), ap, 'eye'), cap, capp, 'machine', None,
                   [C.t(i) for i in range(59, 65)], C.p(*range(59, 65), 365), 'machine', C.t(366, r'^V\. In omnem terram'), C.p(366), 'machine',
                   ant_text(mt), mp, 'machine', ot, op, 'machine', [lambda: mem_patrocinium_v1(day), lambda: mem_adventu_vesp(day, 'Vespera')])
        r0 = day.h[H][1][0]
        day.k[r0] += '; Commune Apostolorum, AD II VESPERAS, pp. 39*-41* (pdf 1939-1941)'

def mem_dominica_vesp(day):
    """the Memoria of the Sunday at the I Vespers of St Thomas (§ XXXII.2 a, p. [41]): its II Vespers, "Ad Magnificat Ant. O.",
    V. Roráte, "Oratio Excita, quæsumus, ut in Laudibus" (p. 245, pdf 323); the O antiphon of 20 Dec. (p. 1002, pdf 1076)"""
    L = adv17()
    at, ap = L.j([4], r'^Die 20\b')
    T = S.blocks(323, 323)
    vb = first(T, r'^V\. Roráte'); mo = first(T, r'^Ad Magnificat Ant\. O\.'); oo = first(T, r'^Oratio Excita')
    ob = first(S.blocks(322, 322), r'^Excita, quæsumus Dómine poténtiam')
    mem(day, 'Vespera', 'Memoria Dominicæ IV Adventus', ant_text(at), ap + [mo['pg']], 'machine',
        [x.strip() for x in re.split(r'\s*R\.\s*', re.sub(r'^V\.\s*', '', vb['t']))], [vb['pg']], 'machine', ob['t'], [ob['pg'], oo['pg']], 'machine',
        'the only Memoria de Adventu of these Vespers (p. 1002, pdf 1076: "Memoria de Adventu in Vesperis fiat per unam ex sequentibus Antiphonis")')

def mem_patrocinium_v1(day):
    B, P = bvmc()
    mt, mp = B.j([16], r'^Ad Magnificat Ant\. Beatíssimæ'); vt = B.t(15, r'^V\. Ora pro nobis')
    ot, op = P.j([5, 6], r'^Deus, qui sub beatíssimæ')
    mem(day, 'Vespera', 'Memoria Patrocinii B. Mariæ V.', ant_text(mt), mp, 'machine', [x.strip() for x in re.split(r'\s*R\.\s*', re.sub(r'^V\.\s*', '', vt))], B.p(15), 'machine',
        ot, op, 'machine', 'p. 1008 (pdf 1082): "Omnia ... ut in Festis B. Mariæ Virginis, pag. 1* et sequentibus, præter hanc Orationem"')

def psalms_common(C, heads, ants):
    """the psalms of a Common (printed in full there; said from the Psalter's text): [(keys, ant text, ant pages, 'machine')]"""
    out = []
    for ks, ai in zip(heads, ants):
        a, ap = C.j([ai], r'^Ant\.')
        out.append((ks, ant_text(a), ap, 'machine'))
    return out

def build_thomas(date, e):
    day = A.Day(date, e)
    C, P = ca(); sec = psec24.sections()
    H = 'Matutinum'
    it = re.sub(r'^Invitatorium\s+', '', C.t(72, r'^Invitatorium Gaudéte'))
    inv = invit(it, C.p(72), 'machine', full=C.t(78, r'^Gaudéte et exsultáte, quia'), part=C.t(80, r'^Quia nómina'),
                note='the antiphon whole and in part as printed with Psalm 94 in the Common, p. 30* (pdf 1930)')
    hymn = ('<h>Hymnus</h>\n' + '\n'.join(C.t(i) for i in range(59, 65)), C.p(*range(59, 65), 91), 'machine', 'p. 30* (pdf 1930): "Hymnus Exsúltet cælum láudibus, ut in j. Vesperis"')
    noct = [(psalms_common(C, ['18:2', ('33:2', '33:12'), ('44:2', '44:11')], [110, 135, 157]), (C.t(158, r'^V\.'), C.p(158), 'machine')),
            (psalms_common(C, ['46:2', '60:2', '63:2'], [175, 185, 198]), (C.j([199, 200])[0], C.p(199, 200), 'machine')),
            (psalms_common(C, ['74:2', '96:1', '98:1'], [217, 233, 246]), (C.t(247, r'^V\.'), C.p(247), 'machine'))]
    noct[0] = ([(('18:2', '18:8'),) + x[1:] if x[0] == '18:2' else x for x in noct[0][0]], noct[0][1])
    L = {1: ([8, 9], [10, 11]), 2: ([13], [14]), 3: ([16], [17, 18]), 4: ([20, 21, 22], [23, 24]), 5: ([26, 27, 28], [29]), 6: ([32], [33]),
         7: ([36, 37], [38, 39, 40, 41]), 8: ([43], [44]), 9: ([46], [47])}
    R = {1: [12], 2: [15], 3: [19], 4: [25], 5: [30, 31], 6: [34], 7: [42], 8: [45], 9: [48]}
    les, resp = [], []
    for n in range(1, 10):
        hd, bd = L[n]
        hl = []
        for i in hd:
            t = P.t(i)
            if re.match(r'^(IN [IV]+ NOCTURNO|Lectio [ijvx]+$)', t): continue
            t = re.sub(r'^Lectio [ijvx]+\s*', '', t)
            if t: hl.append('<r>%s</r>' % t)
        tl = []
        for i in bd:
            t = P.t(i)
            if re.match(r'^(Homil|Sermo|\()', t): tl.append('<r>%s</r>' % t); continue
            if tl and not tl[-1].startswith('<r>'): tl[-1] = tl[-1][:-1] + t if re.search(r'\w-$', tl[-1]) and t[:1].islower() else tl[-1] + ' ' + t
            else: tl.append(t)
        les.append((hl, tl, P.p(*(hd + bd)), 'machine', []))
        rt, rp = P.j(R[n], r'^R\. %s\.' % LN[n - 1])
        resp.append((rt, rp, 'machine', ''))
    matins9(day, H, inv, hymn, noct, les, resp)
    # ---------------- Lauds
    H = 'Laudes'
    keys, rub = sunday_lauds_keys()
    al = [C.t(255, r'^I\. Hoc est'), C.t(257), C.t(258), C.t(259), C.t(260)]
    ants = ants5(al); ap_ = [C.p(255), C.p(257), C.p(258), C.p(259), C.p(260)]
    ants[0] = ANT_HOC; ap_[0] = [1937, 1938]          # read on the page image (the reader: "diligatis invicem,")
    hw = ['eye', 'machine', 'machine', 'machine', 'machine']
    bt, bp = P.j([50], r'^Ad Benedictus Ant\. Quia vidísti'); ot, op = P.j([52], r'^Da nobis')
    lauds_feast(day, H, (C.t(252, r'^Ante Laudes V\. Dedísti'), C.p(252), 'machine'), None,
                [(k, a, p + [rub['pg']], h) for k, a, p, h in zip(keys, ants, ap_, hw)],
                (C.t(262).replace('Capitulum ', ''), C.t(263)), C.p(262, 263), 'machine',
                [C.t(i) for i in range(268, 275)], C.p(*range(268, 275)), 'machine', C.t(275, r'^V\. Annuntiavérunt'), C.p(275), 'machine',
                ant_text(bt), bp, 'machine', ot, op, 'machine',
                [lambda: mem_adventu_laud(day, 'Laudes', ant_text(P.t(54, r'^Ant\. Nolíte timére')), P.p(53, 54), 'machine',
                                          'p. 1008 (pdf 1082): "%s"; p. 240 (pdf 318) likewise' % P.t(53))])
    # ---------------- Prime, Hours
    rbA = first(S.blocks(292, 292), r'^R\. Jesu Christe')
    if e['cls'] not in ('TD', 'TD1', 'TD2'): raise SystemExit('%s: St Thomas is not a Totum Duplex in the engine' % date)
    vt = re.search(r'V\. (Qui ventúrus es in mundum\.)', rbA['t']).group(1)
    rt, rp = prime_resp_td(vt)
    prime_resp_question(day)
    prime(day, 'Prima', ants[0], ap_[0], 'eye', FESTAL_PRIME, FEST, e['preces']['prima'], rt, rp + [rbA['pg']], 'eye',
          note=PRIME_TD_NOTE + '; the verse: p. 214 (pdf 292): "Versus Qui ventúrus es in mundum, dicatur ad Primam per totum Adventum, etiam in festis Sanctorum"')
    A.pretiosa(day, 'Prima', lectio_evangelium_extra)
    ora, orp = P.j([52])
    HR = {'tert': ((C.t(262).replace('Capitulum ', ''), C.t(263)), C.p(262, 263, 281), 282, 284),
          'sext': ((C.t(287).replace('Capitulum ', ''), C.t(288)), C.p(287, 288), 292, 293),
          'non': ((C.t(296).replace('Capitulum ', ''), C.t(297)), C.p(296, 297), 301, 302)}
    for H, hk, n in (('Tertia', 'tert', 1), ('Sexta', 'sext', 2), ('Nona', 'non', 4)):
        ks = sunday_hours(hk)[0]
        cap_, capp, ri, vi = HR[hk]
        minor(day, H, hk, ants[n], ap_[n], 'machine', ks, cap_, capp, 'machine', ber(C.t(ri, r'^R\. ')), C.p(ri, 283), 'machine', C.t(vi, r'^V\. '), C.p(vi), 'machine',
              ora, orp, 'machine', rnote='with the double Allelúia: "R. de Communi Sanctorum ad Horas cum duplici Allelúia dicantur in festis Totis Duplicibus ... extra Septuagesimam et extra Dominicas" (p. 39*); § XX.1 (p. [27]); set out as p. 267 (pdf 345) prints such responsories')
    vesp_thomas(day, 2)
    A.compline(day, sec, e, 'dom')
    return day

# ------------------------------------------------------------------ the Patronage of Our Lady (p. 1008; In Festis B. Mariæ V., pp. 1*-12*)
BC = None; PB = None
def bvmc():
    global BC, PB
    if BC is None: BC = Lab('labels_1924_commune', 'in_festis_b_mariae_virginis'); PB = Lab('labels_breviarium_1924', '12-22')
    return BC, PB
BVM_STROPHES = ['María, mater grátiæ, Mater misericórdiæ, Tu nos ab hoste prótege, Et hora mortis súscipe.', 'Glória tibi Dómine, Qui natus es de Vírgine, Cum Patre et Sancto Spíritu, In sempitérna sæcula.']
BVM_CITE = '"María Mater ... Glória tibi" as at the end of the hymn of Matins, In Festis B. Mariæ V. p. 3* (pdf 1903) — machine reading, not yet checked against the book; p. 1* (pdf 1901): "In fine Hymni dicantur duæ Strophæ María Mater et Glória tibi, ut in fine Hymni ad Matutinum. ¶ Dicantur etiam ad Laudes et ad omnes Horas, Vesperis tantum exceptis"'

def build_patroc(date, e):
    day = A.Day(date, e)
    B, P = bvmc(); sec = psec24.sections()
    global BVM_STROPHES
    BVM_STROPHES = [B.t(32, r'^María, mater grátiæ'), B.t(33, r'^Glória tibi Dómine')]
    H = 'Matutinum'
    it = re.sub(r'^Invitatorium\s+', '', B.t(26, r'^Invitatorium Solemnitátem'))
    inv = invit(it, B.p(26), 'machine')
    hymn = ('<h>Hymnus</h>\n' + '\n'.join(B.t(i) for i in range(28, 35)), B.p(*range(28, 35)), 'machine')
    noct = [(psalms_common(B, ['8:2', ('18:2', '18:8'), '23:1'], [45, 64, 76]), (B.t(77, r'^V\.'), B.p(77), 'machine')),
            (psalms_common(B, [('44:2', '44:11'), '45:2', '86:1'], [114, 127, 137]), (re.sub(r'^N\.', 'V.', B.t(138)), B.p(138), 'machine')),
            (psalms_common(B, ['95:1', '96:1', '97:1'], [170, 185, 197]), (B.t(198, r'^V\.'), B.p(198), 'machine'))]
    BEN = {0: 78, 1: 83, 2: 88, 3: 139, 4: 147, 5: 151, 6: 199, 7: 208, 8: 213}
    bvm_ben = []
    for n in range(9):
        t = re.sub(r'\s*R\. Amen\.$', '', re.sub(r'^Benedictio\s+', '', B.t(BEN[n], r'^Benedictio')))
        bvm_ben.append((t, B.p(BEN[n])))
    L = {1: ([79, 80], [81]), 2: ([84], [85, 86]), 3: ([89], [90]), 4: ([140, 141, 142, 143], [144]), 5: ([148], [149]), 6: ([152], [153]),
         7: ([201, 202], [203, 204, 205, 206]), 8: ([209], [210, 211]), 9: ([214], [215])}
    R = {1: [82], 2: [87], 3: [91], 4: [145, 146], 5: [150], 6: [154], 7: [207], 8: [212], 9: [216, 217]}
    les, resp = [], []
    for n in range(1, 10):
        hd, bd = L[n]; hl = []
        for i in hd:
            t = B.t(i)
            if re.match(r'^(IN [IV]+ NOCTURNO|Lectio [ijvx]+$)', t): continue
            if t == 'Chrysóstomi': hl[-1] = hl[-1][:-4] + ' Chrysóstomi</r>'; continue
            t = re.sub(r'^Lectio [ijvx]+\s*', '', t)
            if t: hl.append('<r>%s</r>' % t)
        tl = []
        for i in bd:
            t = B.t(i)
            if re.match(r'^(Homil|Sermo|\()', t): tl.append('<r>%s</r>' % t); continue
            if tl and not tl[-1].startswith('<r>'): tl[-1] = tl[-1][:-1] + t if re.search(r'\w-$', tl[-1]) and t[:1].islower() else tl[-1] + ' ' + t
            else: tl.append(t)
        les.append((hl, tl, B.p(*(hd + bd)), 'machine', []))
        rt, rp = B.j(R[n], r'^R\.? ?%s\.' % LN[n - 1])
        resp.append((re.sub(r'^R\s+(?=[ijvx]+\.)', 'R. ', rt), rp, 'machine', ''))
    matins9(day, H, inv, hymn, noct, les, resp, bvm_ben=bvm_ben)
    # ---------------- Lauds
    H = 'Laudes'
    keys, rub = sunday_lauds_keys()
    al = [B.t(i) for i in range(221, 226)]; ants = ants5(al); ap_ = [B.p(i) for i in range(221, 226)]
    bt, bp = B.j([236], r'^Ad Benedictus'); ot, op = P.j([5, 6], r'^Deus, qui sub beatíssimæ')
    T = S.blocks(323, 325)
    # the feria of the year: 22 December 2026 a Tuesday, 2027 a Wednesday ("Ponent Dómino glóriam", p. 247, pdf 325; rub54 no. 10, 22 Dec 2026)
    wf = datetime.date.fromisoformat(date).weekday(); T = S.blocks(323, 326)
    fb = first(T[next(k for k, b in enumerate(T) if b['t'].startswith('FERIA ' + ['SECUNDA', 'TERTIA', 'QUARTA', 'QUINTA', 'SEXTA'][wf])):], r'^Ad Benedictus Ant\.')
    lauds_feast(day, H, (B.t(218, r'^Ante Laudes'), B.p(218), 'machine'), None,
                [(k, a, p + [rub['pg']], 'machine') for k, a, p in zip(keys, ants, ap_)],
                (B.t(226).replace('Capitulum ', ''), re.sub(r'\s*R\. Deo grátias\.$', '', B.t(227))), B.p(226, 227), 'machine',
                [B.t(i) for i in range(229, 235)], B.p(*range(229, 235)), 'machine', B.t(235, r'^V\. Elégit'), B.p(235), 'machine',
                ant_text(bt), bp, 'machine', ot, op, 'machine',
                [lambda: mem_adventu_laud(day, 'Laudes', ant_text(fb['t']), [fb['pg']], 'machine', 'the Benedictus antiphon of the feria, Feria %s infra Hebd. IV Adventus' % ['II', 'III', 'IV', 'V', 'VI'][wf])])
    # ---------------- Prime, Hours
    if e['cls'] not in ('TD', 'TD1', 'TD2'): raise SystemExit('%s: the Patronage is not a Totum Duplex in the engine' % date)
    rt, rp = prime_resp_td('Qui natus es de Vírgine María.')
    prime_resp_question(day)
    prime(day, 'Prima', ants[0], ap_[0], 'machine', FESTAL_PRIME, FEST, e['preces']['prima'], rt,
          rp + [first(psec24.sections()[('dom', 'prim')], r'^R\. Jesu Christe')['pg']] + B.p(240), 'eye', hymn_bvm=True,
          note=PRIME_TD_NOTE + '; the verse "Qui natus es de Vírgine María" (In Festis B. Mariæ V., AD PRIMAM, p. 11*, pdf 1911: "R. Jesu Christe. V. Qui natus es de Vírgine María"; p. 214, pdf 292: "Versus Qui ventúrus es in mundum, dicatur ad Primam per totum Adventum, etiam in festis Sanctorum, nisi aliter notetur")')
    A.pretiosa(day, 'Prima', lectio_evangelium_extra)
    ora, orp = P.j([5, 6])
    NONE_R = ('R. Speciósa facta es, et suávis, * Allelúia, allelúia. Speciósa. V. In delíciis tuis sancta Dei Génitrix. Allelúia. Glória. Speciósa.', [1912], 'eye')
    NONE_V = ('V. Elégit eam Deus, et præelégit eam. R. Et habitáre eam facit in tabernáculo suo.', [1912], 'eye')
    HR = {'tert': ((B.t(226).replace('Capitulum ', ''), re.sub(r'\s*R\. Deo grátias\.$', '', B.t(227))), B.p(226, 227, 244), (B.t(245, r'^R\. Sancta'), B.p(245), 'machine'), (B.t(246, r'^V\. Post partum'), B.p(246), 'machine')),
          'sext': ((B.t(248).replace('Capitulum ', ''), B.t(249)), B.p(248, 249), (B.t(250, r'^R\. Post partum'), B.p(250), 'machine'), (B.t(251, r'^V\. Speciósa'), B.p(251), 'machine')),
          'non': ((B.t(253).replace('Capitulum ', ''), B.t(254)), B.p(253, 254), NONE_R, NONE_V)}
    for H, hk, n in (('Tertia', 'tert', 1), ('Sexta', 'sext', 2), ('Nona', 'non', 4)):
        ks = sunday_hours(hk)[0]
        cap_, capp, (rt, rp, rh), (vt, vp, vh) = HR[hk]
        minor(day, H, hk, ants[n], ap_[n], 'machine', ks, cap_, capp, 'machine', rt, rp, rh, vt, vp, vh, ora, orp, 'machine', hymn_bvm=True)
    # ---------------- II Vespers (p. 12*, pdf 1912, read on the page image)
    H = 'Vespera'
    a = 'Solémnitas gloriósæ Vírginis Maríæ ex sémine Abrahæ ortæ de tribu Juda, clara ex stirpe David.'
    keys = ['109:1', '112:1', '121:1', '126:1', '147:1']
    magn = 'Solémnitas tua Dei Génitrix Virgo gáudium annuntiávit univérso mundo: ex te enim ortus est Sol justítiæ Christus Deus noster: qui solvens maledictiónem dedit benedictiónem, et confúndens mortem donávit nobis vitam sempitérnam.'
    vesp_feast(day, H, keys, (a, [1912], 'eye'), (B.t(3).replace('Capitulum ', ''), B.t(4)), B.p(3, 4) + [1912], 'machine', None,
               ['<n>%s</n>' % B.t(7, r'^Hic genuflectitur')] + [B.t(i) for i in range(8, 15)], B.p(*range(7, 15)) + [1912], 'machine', B.t(15, r'^V\. Ora pro nobis'), B.p(15) + [1912], 'machine',
               magn, [1912], 'eye', ot, op, 'machine', [lambda: mem_margaret_v1(day), lambda: mem_adventu_vesp(day, 'Vespera')])
    day.k[day.h[H][1][0]] += '; p. 12* (pdf 1912): "Psalmus Dixit Dóminus cum ceteris de Communi unius Virginis" (Commune unius Virginis Martyris, AD II VESPERAS, pp. 110*-111*, pdf 2010-2011)'
    # ---------------- Compline of Our Lady ("AD UTRUMQUE COMPLETOR.", p. 1*)
    ca_, cap_ = B.j([20, 21], r'^Super Psalmos Dominicæ Ant\. Virgo María')
    nt, np_ = B.j([24], r'^Ad Nunc dimittis Ant\. Corde')
    A.compline(day, sec, e, 'dom', bvm={'ant': (ant_text(ca_), cite(cap_) + '; p. 1* (pdf 1901): "AD UTRUMQUE COMPLETOR."'),
                                        'nunc': (ant_text(nt), cite(np_)), 'strophes': (BVM_STROPHES, BVM_CITE)})
    return day

def mem_margaret_v1(day):
    n = FIX['nec']; m = FIX['S1127b']
    mem(day, 'Vespera', 'Memoria B. Margaritæ de Sabaudia', n['v1']['magn'], [2020], 'fix', n['v1']['V'], [2020], 'fix', m['oratio'], [1083], 'fix',
        'Commune unius nec Virginis nec Martyris, AD I VESPERAS, pp. 119*-120* (pdf 2019-2020); the prayer p. 1009 (pdf 1083)')

# ------------------------------------------------------------------ B. Margaret of Savoy (pp. 1009-1011; fix/sancti_12.json, fix/commune_virg.json 'nec')
SD_NOTE = ('§ XII.4 (p. [22]): "In quolibet alio Festo Toto Duplici ... et infra ... semper dicuntur Psalmi cum Antiphonis ad omnes '
           'Horas, et Versibus ad Matutinum, ut in Psalterio de occurrenti hebdomadæ die"; § XII.6 (pp. [22]-[23]): "ultimæ tres Antiphonæ '
           'cum Psalmis ad Matutinum Feriæ IV et omnes Antiphonæ cum Psalmis ad Laudes ejusque Feriæ semper sumuntur de I Loco, et Versus '
           'Nocturnorum atque Antiphonæ ad Horas etiam Tempore Adventus ... dicuntur ut per Annum"')

def build_margaret(date, e):
    """B. Margaret of Savoy, Semiduplex (pp. 1009-1011, pdf 1083-1085), Commune unius nec Virginis nec Martyris (pp. 119*-125*):
    the psalms of the Wednesday (§ XII.4, 6), her own I- and II-Nocturn lessons with the Common's responsories (§ XII.5)"""
    day = A.Day(date, e); sec = psec24.sections()
    n = FIX['nec']; m = FIX['S1127b']; nm = m['names']
    fill = lambda t: t.replace('{gen}', nm['gen']).replace('{voc}', nm['voc'])
    # the pages of the parts of the Common (fix/commune_virg.json 'nec': v1 pp. 119*-120*, Matins pp. 120*-124*, Lauds and Terce
    # p. 124*, Sext pp. 124*-125*, None and II Vespers p. 125*): a text repeated in the Common is looked for in its own part
    RNG = {'v1': (2019, 2020), 'inv': (2020, 2020), 'n1': (2020, 2021), 'n2': (2021, 2023), 'n3': (2023, 2024), 'laud': (2024, 2024),
           'tert': (2024, 2024), 'sext': (2024, 2025), 'non': (2025, 2025), 'v2': (2025, 2025)}
    def NP(t, part):
        t = t.replace('{gen}', 'N.').replace('{voc}', 'N.'); a = page_of(t, *RNG[part], top=True)
        return sorted({a, page_of(t, a, RNG[part][1], end=True)})
    MP = lambda t: sorted({page_of(t, 1083, 1085), page_of(t, 1083, 1085, end=True)})
    H = 'Matutinum'
    inv = invit(fill(n['mat']['inv']), NP('Invitatorium ' + n['mat']['inv'], 'inv'), 'fix', note='N. = %s' % nm['gen'])
    hymn = ('<h>Hymnus</h>\n' + '\n'.join(hymn_lines(n['v1']['hymn'])), NP(n['v1']['hymn'].replace('/', ' '), 'v1') + NP('Hymnus Hujus obténtu, ut supra.', 'inv'), 'fix', 'p. 120*: "Hymnus Hujus obténtu, ut supra"')
    M = sec[('f4', 'mat')]
    cut = [k for k, b in enumerate(M) if b['t'].startswith('IN III NOCTURNO')][1]
    A._used.clear()
    pss = A.section_psalms(M[:cut], 'pa')
    vv = [b for b in M[:cut] if b['t'].startswith('V.') and 'allelúia' not in b['t']]
    if len(pss) != 9 or len(vv) != 3: raise SystemExit('%s: Wednesday Matins %d psalms, %d versicles' % (date, len(pss), len(vv)))
    noct = [([(k, a, [apg], 'machine') for k, a, apg in pss[i * 3:i * 3 + 3]], (vv[i]['t'], [vv[i]['pg']], 'machine')) for i in range(3)]
    les, resp = [], []
    for i in range(1, 10):
        if i <= 6:
            t = m['l%d' % i]
            hl = ['<r>%s</r>' % x.replace('<r>', '').replace('</r>', '') for x in m['head%d' % i].split('\n')] if 'head%d' % i in m else []
            les.append((hl, [t], MP(t), 'fix', []))
        else:
            ev = n['mat']['ev']
            hl = []
            if i == 7: tl = [ev['text'], '<r>%s</r>' % ev['hom'], '<r>(%s)</r>' % ev['ref'], n['mat']['l7']]; hl = ['<r>%s</r>' % ev['head'], '<r>%s</r>' % ev['cap']]
            else: tl = [n['mat']['l%d' % i]]
            les.append((hl, tl, NP(n['mat']['l%d' % i], 'n3') + (NP(ev['text'], 'n3') if i == 7 else []), 'fix', ['p. 1010 (pdf 1084): "Homilia in Evangelium Símile est regnum cælórum thesáuro, de Communi unius nec Virginis nec Martyris, pag. 123*"'] if i == 7 else []))
        r = fill(n['mat']['r%d' % i])
        resp.append((re.sub(r'^R\.\s*', 'R. %s. ' % LN[i - 1], r), NP(re.sub(r'^R\.\s*', 'R. %s. ' % LN[i - 1], n['mat']['r%d' % i]), ['n1', 'n2', 'n3'][(i - 1) // 3]), 'fix', '§ XII.5 (p. [22]): "Hinc si Festum proprias Lectiones habuerit, Responsoria erunt de Proprio vel de Communi"' if i <= 6 else ''))
    matins9(day, H, inv, hymn, noct, les, resp)
    day.k[next(r[0] for r in day.h[H] if day.b[r[0]].startswith('<h>Psalmi</h>'))] += '; ' + SD_NOTE
    # ---------------- Lauds
    H = 'Laudes'
    A._used.clear()
    lp = A.section_psalms(sec[('f4', 'laud1')], 'pa')
    if len(lp) != 5: raise SystemExit('%s: %d psalms at Lauds' % (date, len(lp)))
    T = S.blocks(323, 326)
    fb = first(T[next(k for k, b in enumerate(T) if b['t'] == 'FERIA QUARTA'):], r'^Ad Benedictus Ant\.')
    al = n['mat']['ante_laudes']
    lauds_feast(day, H, ('V. %s R. %s' % (fill(al[0]), al[1]), NP('Ante Laudes V. Ora pro nobis beáta N.', 'laud'), 'fix'), None,
                [(k, a, [apg], 'machine') for k, a, apg in lp], tuple(n['laud']['cap']), NP(n['laud']['cap'][1], 'laud'), 'fix',
                hymn_lines(n['laud']['hymn']), NP(n['laud']['hymn'].replace('/', ' '), 'laud'), 'fix', 'V. %s R. %s' % tuple(n['laud']['V']), NP('V. ' + n['laud']['V'][0], 'laud'), 'fix',
                n['laud']['ben'], NP('Ad Benedictus Ant. ' + n['laud']['ben'], 'laud'), 'fix', m['oratio'], MP(m['oratio']), 'fix',
                [lambda: mem_adventu_laud(day, 'Laudes', ant_text(fb['t']), [fb['pg']], 'machine', 'the Benedictus antiphon of the feria, Feria IV infra Hebd. IV Adventus')])
    day.k[next(r[0] for r in day.h[H] if day.b[r[0]].startswith('<h>Psalmi</h>'))] += '; ' + SD_NOTE
    # ---------------- Prime, Hours
    A._used.clear()
    pp_ = A.section_psalms(sec[('f4', 'prim')], 'pa')
    rbA = first(S.blocks(292, 292), r'^R\. Jesu Christe')
    prime(day, 'Prima', pp_[-1][1], [pp_[-1][2]], 'machine', [k for k, _, _ in pp_], SD_NOTE, e['preces']['prima'], rbA['t'], [rbA['pg']], 'machine',
          note='p. 214 (pdf 292): "Versus Qui ventúrus es in mundum, dicatur ad Primam per totum Adventum, etiam in festis Sanctorum"')
    A.pretiosa(day, 'Prima', lectio_evangelium_extra)
    for H, hk in (('Tertia', 'tert'), ('Sexta', 'sext'), ('Nona', 'non')):
        A._used.clear()
        hp_ = A.section_psalms(sec[('f4', hk)], 'pa')
        x = n[hk]
        cap = n['laud']['cap'] if x['cap'] == 'laud' else x['cap']
        capp = NP(cap[1], 'laud' if x['cap'] == 'laud' else hk) + (NP('Capitulum Mulíerem fortem, ut in Laudibus.', hk) if x['cap'] == 'laud' else [])
        minor(day, H, hk, hp_[-1][1], [hp_[-1][2]], 'machine', [k for k, _, _ in hp_], tuple(cap), capp, 'fix', x['rbr'], NP(x['rbr'], hk), 'fix',
              'V. %s R. %s' % tuple(x['V']), NP('V. ' + x['V'][0], hk), 'fix', m['oratio'], MP(m['oratio']), 'fix')
        day.k[next(r[0] for r in day.h[H] if day.b[r[0]].startswith('<h>Psalmi</h>'))] += '; ' + SD_NOTE
    # ---------------- Vespers (II)
    A._used.clear()
    vp_ = [x for x in A.section_psalms(sec[('f4', 'vesp')], 'pa') if not x[0].startswith('C:')]
    vesp_feast(day, 'Vespera', [(k, a, [apg], 'machine') for k, a, apg in vp_], None, tuple(n['v1']['cap']), NP(n['v1']['cap'][1], 'v1') + [2025], 'fix', None,
               hymn_lines(n['v1']['hymn']), NP(n['v1']['hymn'].replace('/', ' '), 'v1') + [2025], 'fix', 'V. %s R. %s' % tuple(n['v1']['V']), NP('V. ' + n['v1']['V'][0], 'v1') + [2025], 'fix',
               n['v2']['magn'], NP('Ad Magnificat Ant. ' + n['v2']['magn'], 'v2'), 'fix', m['oratio'], MP(m['oratio']), 'fix', [lambda: mem_adventu_vesp(day, 'Vespera')])
    day.k[next(r[0] for r in day.h['Vespera'] if day.b[r[0]].startswith('<h>Psalmi</h>'))] += '; ' + SD_NOTE + '; II Vesperæ: "Capitulum, Hymnus et V. ut in j Vesperis" (p. 125*)'
    A.compline(day, sec, e, 'f4')
    return day

# ------------------------------------------------------------------ the Vigil of Christmas, Matins to None (pp. 248-251, pdf 326-330)
def build_vigil(date, e):
    """Matins to None; the Vespers and Compline are the I Vespers of Christmas and are kept as they stand in the site's data"""
    day = A.Day(date, e); sec = psec24.sections()
    T = blocks_between(S.blocks(326, 330), r'^IN VIGILIA$', r'^¶ Si Vigilia Nativit\. Domini venerit in Dominica')
    H = 'Matutinum'
    A.opening(day, H)
    npr = first(T, r'^Non fiant Prostrationes')
    add(day, H, '<n>%s</n>' % npr['t'], [npr['pg']])
    inv = first(T, r'^Invitatorium')
    add(day, H, *invit(re.sub(r'^Invitatorium\s+', '', inv['t']), [inv['pg']], 'machine'))
    hb = blocks_between(T, r'^Hymnus$', r'^Amen\.$', incl_end=True)
    hl, hp = lines_of(hb[1:])
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    rub = first(T, r'^Antiphonæ et Psalmi feriales')
    A._used.clear()
    fw = ['f2', 'f3', 'f4', 'f5', 'f6', 'sab', 'dom'][datetime.date.fromisoformat(date).weekday()]
    pss = [x for x in A.section_psalms(sec[(fw, 'mat')], 'pa') if not x[0].startswith('94:')]
    if len(pss) != 9: raise SystemExit('%s: %d psalms' % (date, len(pss)))
    psalms(day, H, [(k, a, [apg], 'machine') for k, a, apg in pss], note='p. 249 (pdf 327): "%s"; § XII.7 (p. [23]): the nine psalms "sine interruptione ... cum suis novem Antiphonis"' % rub['t'])
    vb = first(T, r'^V\. Hódie sciétis')
    add(day, H, '\n'.join(vr(vb['t'])), [vb['pg']])
    A.pater_ante_lectionem(day, H)
    LS = lessons_T(T); RS = {}
    for b in T:                       # "R. j. (vel vij ...)", "R. iij (vel ix)": the numeral printed with or without its point
        mm = re.match(r'^R\.\s*(j|ij|iij)\b\.?\s', b['t'])
        if mm: RS[mm.group(1)] = (b['t'], [b['pg']])
    for k in range(3):
        num = LN[k]
        bt = BEN9[2][k]
        day.add(H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if k else '') + bt + '\n<r>℟.</r> Amen.', [76], eye=True,
                cite=BEN9_CITE % 'III' + ('; "Si fuerit Homilia"' if k == 0 else '') + (JUBE if k else '') + '; the lessons are the Gospel and its Homily: ' + A.BEN3_HOM)
        hl_, tl, lp = LS[num]
        notes = ['"(vel %s si Dominica fuerit)" left out: today is not a Sunday' % LN[k + 6]] if k == 0 else ['"(vel %s)" left out: today is not a Sunday' % LN[k + 6]]
        tl = lesson_end(list(tl), notes)
        add(day, H, '<h>Lectio %s</h>\n' % num + '\n'.join(hl_ + tl), lp, 'machine', '; '.join(notes))
        rt, rp = RS[num]
        rt = re.sub(r'^\(vel [ijvx]+( si Dominica fuerit)?\)\.?\s*', '', re.sub(r'^R\.\s*[ijv]+\.?\s*', '', rt))
        add(day, H, '<h>Responsorium %s</h>\n' % num + '\n'.join(resp_lines('R. ' + rt)), rp, 'eye' if k == 0 else 'machine', '"(vel %s)" left out: today is not a Sunday' % LN[k + 6])
    nr = first(T, r'^Non repetatur prædictum R'); nt = first(T, r'^Non dicatur Canticum Te Deum')
    add(day, H, '<n>%s</n>\n<n>%s</n>' % (nr['t'], nt['t']), [nr['pg'], nt['pg']])
    # ---------------- Lauds ("Hac die in Laudibus et deinceps usque ad Vesperas exclusive fiat Officium sicut in festo Duplici", p. 250)
    H = 'Laudes'
    du = first(T, r'^¶ Hac die in Laudibus')
    keys, rub = sunday_lauds_keys()
    i0 = next(k for k, b in enumerate(T) if b['t'].startswith('ET PER HORAS ANTIPHONÆ'))
    al, ap_ = [], []
    for b in T[i0 + 1:]:
        if re.match(r'^(I|\d)\. ', b['t']): al.append(b['t']); ap_.append(b['pg'])
        else: break
    ants = ants5(al)
    if len(ants) != 5: raise SystemExit('%s Lauds: %d antiphons' % (date, len(ants)))
    cap = first(T, r'^Capitulum Isa\. 62'); capt = T[T.index(cap) + 1]
    hy = blocks_between(T, r'^Hymnus$', r'^V\. Constántes', after=T.index(cap)); hyl, hyp = lines_of(hy[1:])
    vb = first(T, r'^V\. Constántes')
    bb = first(T, r'^Ad Benedictus'); bt_ = bb['t'] + ' ' + T[T.index(bb) + 1]['t'] if not bb['t'].endswith('.') else bb['t']
    ob = first(T, r'^Oratio$', after=T.index(bb)); ot = T[T.index(ob) + 1]
    ante = first(T, r'^Ante Laudes V\. Crástina')
    add(day, H, '<n>%s</n>' % du['t'], [du['pg']])
    lauds_feast(day, H, (ante['t'], [ante['pg']], 'machine'), None, [(k, a, [p, rub['pg']], 'machine') for k, a, p in zip(keys, ants, ap_)],
                (re.sub(r'^Capitulum\s*', '', cap['t']), capt['t']), [cap['pg'], capt['pg']], 'machine', hyl, hyp, 'machine', vb['t'], [vb['pg']], 'machine',
                ant_text(bt_), [bb['pg'], bb['pg'] + 1], 'machine', ot['t'], [ob['pg'], ot['pg']], 'machine', [])
    rows = day.h[H]; r0 = rows.pop(0); rows.insert(1, r0)      # the rubric after the versicle before Lauds, as printed
    # ---------------- Prime and the Hours
    rh = first(T, r'^¶ Ad Horas Psalmi de Dominica; sed ad Primam')
    pc = first(T, r'^R\. Jesu Christe\. V\. Qui ventúrus')
    rbA = first(S.blocks(292, 292), r'^R\. Jesu Christe')
    prime(day, 'Prima', ants[0], ap_[:1], 'machine', FESTAL_PRIME, 'p. 251 (pdf 329): "%s"' % rh['t'], e['preces']['prima'], rbA['t'], [rbA['pg'], pc['pg']], 'machine',
          note='p. 251 (pdf 329): "%s" (the R. written out from p. 214, pdf 292)' % pc['t'])
    A.pretiosa(day, 'Prima', lectio_evangelium_vigil)
    hr = first(T, r'^¶ Hæc Oratio dicitur ad Tertiam')
    HR = {}
    for hk, head in (('tert', 'AD TERTIAM'), ('sext', 'AD SEXTAM'), ('non', 'AD NONAM')):
        i = next(k for k, b in enumerate(T) if b['t'] == head)
        c = T[i + 1]
        if hk == 'tert': cp_ = ((re.sub(r'^Capitulum\s*', '', cap['t']), capt['t']), [c['pg'], cap['pg'], capt['pg']])
        else: cp_ = ((re.sub(r'^Capitulum\s*', '', c['t']), T[i + 2]['t']), [c['pg'], T[i + 2]['pg']])
        rb = first(T, r'^R\. ', after=i + 1); vb_ = T[T.index(rb) + 1]
        HR[hk] = (cp_, rb, vb_)
    for H, hk, n in (('Tertia', 'tert', 1), ('Sexta', 'sext', 2), ('Nona', 'non', 4)):
        (cp_, cpp), rb, vb_ = HR[hk]
        minor(day, H, hk, ants[n], [ap_[n]], 'machine', sunday_hours(hk)[0], cp_, cpp, 'machine', rb['t'], [rb['pg']], 'machine', vb_['t'], [vb_['pg']], 'machine',
              ot['t'], [ot['pg'], hr['pg']], 'machine', rnote='')
        day.k[next(r[0] for r in day.h[H] if day.b[r[0]].startswith('<h>Psalmi</h>'))] += '; p. 251 (pdf 329): "Ad Horas Psalmi de Dominica"'
    keep(day, ('Vespera', 'Completorium'))
    return day

def keep(day, hours):
    """the Hours not built here, kept as they stand in the site's data (the I Vespers of Christmas: the Christmas helper)"""
    p = os.path.join(A.DATA, day.date[:4], day.date[5:] + '.json')
    old = json.load(open(p, encoding='utf-8'))
    day.kept = set(hours)
    for h in hours:
        if h not in old['h']: continue
        day.h[h] = old['h'][h]
        for r in old['h'][h]:
            for i in r:
                if i in old.get('b', {}): day.b[i] = old['b'][i]
                if i in old.get('k', {}): day.k[i] = old['k'][i]
        if h in old.get('p', {}): day.p = dict(getattr(day, 'p', {}) or {}, **{h: old['p'][h]})
        for r in old.get('p', {}).get(h, []):
            for i in (r if isinstance(r, list) else []):
                if isinstance(i, str) and i in old.get('b', {}): day.b[i] = old['b'][i]

# ------------------------------------------------------------------ dispatch
def handles(date, e):
    return e.get('key') in ('Adv4', 'S1221', 'S1222', 'S1127b', 'Dec24')

def build(date, e):
    return {'Adv4': build_sunday, 'S1221': build_thomas, 'S1222': build_patroc, 'S1127b': build_margaret, 'Dec24': build_vigil}[e['key']](date, e)
