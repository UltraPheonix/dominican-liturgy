#!/usr/bin/env python3
"""The 1954 Office of Christmas and its octave, and of the Epiphany and its octave (24 Dec. evening - 13 Jan.), built ENTIRELY
from the Breviarium S.O.P. 1924 (Theissling), Hour by Hour (Joseph, 16 Dec 2026: "we really should get the 1954 office done
asap"). A library on top of assemble24.py (imported, not changed): the same Day, the same English rule, the same marks.

Which Office a date has: js/orank.js. How it is said: the rubrics printed on the day's own pages (Proper of Time pdf 326-460),
the Psalter (pdf 77-287) and the Rubricae generales, each cited. Where the Proper of Time says nothing for a part, the general
law is followed and cited: Rubr. gen. § XII n. 3 (p. [22]): in the feasts of the Lord, of Apostles and Evangelists, in Totis
Duplicibus I and II classis and through the octaves of the Lord, "Psalmi ad Laudes, Horas et Completorium semper sumantur ex
Dominica, ut in Psalterio"; the Psalter itself says so at Lauds (p. 13, pdf 91) and Prime (pp. 26-27, pdf 104-105).

python3 tools/office/b24/proper24.py 2026-12-24v 2026-12-25 [...] [--data]   (default: tools/office/b24/dry/)
"""
import json, os, re, sys, datetime, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import assemble24 as A
import stream24 as S, psec24, src24
from assemble24 import Day, first, blocks_between, vr, ant_text, lines_of, resp_lines, PS, english, opening, conclusion, gloria, \
    EN_PREP, PREP, plainl, TERM
from psalter24 import heading as ps_heading

SEC = psec24.sections()
if ('f2', 'non') not in SEC:
    # h1: psec24 gives the Feria II Sext and None as one section (the reader takes "AD NONAM Hymnus", pdf 159, for text): split there
    _x = SEC[('f2', 'sext')]; _i = next(k for k, b in enumerate(_x) if b['t'].startswith('AD NONAM'))
    SEC[('f2', 'sext')], SEC[('f2', 'non')] = _x[:_i], _x[_i:]
# the reader's slips in these pages, each read on the page image (16 Dec 2026): pdf 86 "here-ditáti", pdf 330 "vobís-cum",
# pdf 331 "expe-ctatióne", pdf 357 "gaudeátis", pdf 360 "Joán-nes", pdf 363 "Dómine benígnus" (drop capital read twice) (the book's own misprints are kept: pdf 345 "Natívitatis líberet", pdf 348 "Infírma nostris córporis")
for _s in [('herditáti', 'hereditáti'), ('erit vobícum', 'erit vobíscum'), ('expectatione lætíficas', 'expectatióne lætíficas'),
           ('ut gaudeátsi,', 'ut gaudeátis,'), ('beátus Joánes.', 'beátus Joánnes.'), ('Dómine Ebenígnus', 'Dómine benígnus'),
           ('suffert tentaciónem', 'suffert tentatiónem'), ('Adusque terrælímitem', 'Adusque terræ límitem'), ('péperitsine dolóre', 'péperit sine dolóre'),
           ('peccáta munidi', 'peccáta mundi'),   # f1b: "ut u pra" is the book's own misprint: assemble24.MISPRINTS (p. 51)
           ('illumináre Jerusallem', 'illumináre Jerúsalem'), ('illumináre Jerússalem', 'illumináre Jerúsalem'), ('Unigénitum tuum Gênibus', 'Unigénitum tuum Géntibus'),
           ('Tharsis et insulæ', 'Tharsis et ínsulæ'), ('humíliátus', 'humiliátus'), ('nómini tuo. Alelúia.', 'nómini tuo. Allelúia.'),
           ('Jerúscalem', 'Jerúsalem'), ('A patrè Unigénitus', 'A patre Unigénitus'), ('Deo Patre nosto,', 'Deo Patre nostro,'),
           ('unda orígenem.', 'unda oríginem.'), ('idípsum dicáti omnes', 'idípsum dicátis omnes'),
           ('operátur justíttiam', 'operátur justítiam'), ('cum Dómino quadlóquia', 'cum Dómino collóquia'),   # h1: pdf 137 "justí-tiam", pdf 420 "col-lóquia"
           ('caritátis ofíciis', 'caritátis offíciis'), ('submisiónis ánimi', 'submissiónis ánimi'), ('aut in óperre', 'aut in ópere'),
           ('quodcúmque fáctis in verbo', 'quodcúmque fácitis in verbo'), ('cum Máría et Joseph', 'cum María et Joseph')]:
    # h1: pdf 449 "of-fíciis", "submis-siónis"; pdf 448 "fáci-tis", "ópe-re"; pdf 452 "Ma-ría"; pdf 455 "no-stro", "oríginem", "dicátis";
    # pdf 458 "Jerúsa-lem" twice (read on the page images)
    # h1, 16 Dec 2026, read on the page images: pdf 451 "humi-liátus"; pdf 460 "Al-lelúia"; pdf 458 "Jerúsa-lem", and "A patre" (a speck
    # over the e, the hymn as printed p. 357, pdf 435)
    # h1, 16 Dec 2026: pdf 441 (p. 363) prints "ínsu-læ" (read on the page image); the reader lost the accent
    # read on the page images 16 Dec 2026: pdf 1942 (Commune, p. 42*) "ten-tatiónem"; pdf 392 "mun-di"; pdf 129 "su-pra" (the s not inked);
    # pdf 438 "Jerúsa-lem"; pdf 439 "Jerú-salem", "Gén-tibus"
    if _s not in A.SLIPS: A.SLIPS.append(_s)
FIXP = json.load(open(os.path.join(HERE, 'fix', 'psalter.json'), encoding='utf-8'))
BEN = FIXP['benedictiones']
BEN_CITE = 'Brev. S.O.P. 1924, Benedictiones ante Lectiones in Matutinis, p. [56] (pdf 76), read by eye (fix/psalter.json); ' \
           'ruling 16 Dec 2026: nine lessons, each Nocturn its own set'
MACH = ' — machine reading, not yet checked against the book'

# ------------------------------------------------------------------ text helpers
STRUCT = re.compile(r'^(\d\.\s|\.\s[A-Z]|Ant\.|V\.?\s|X\.\s|R\.?\s|℣|℟|¶|Lecti?o\b|Léctio\b|Capitulum\b|Hymnus\b|Oratio\b|Orémus\b|'
                    r'Ad (Benedictus|Magnificat|Nunc|Memoriam)|Ps\w*lmus\b|Canticum\b|IN [IVX]|AD [A-Z]|Jube|Homil|Sermo\b|\(|Cap\.|'
                    r'Inítium|Super Psalmos|Postea|Dóminus vobíscum|Benedicámus|Glória tibi|Amen\.?$|Die \d|Et fi(at|t) Mem|Memoria de|Mem\. de|De S\. \w+ fiat|De (?:Epístola|libro|Actibus|Sermóne)|Non dicatur|Memoria fiat|Completorium |[A-ZÆ][A-ZÆ .,]{5,}$)')

def cont(bl, i):
    """block i with the blocks that carry on the same piece (a piece printed over two blocks, columns or pages)"""
    t = bl[i]['t']; pg = [bl[i]['pg']]; k = i + 1
    while k < len(bl) and bl[k]['cat'] == 'Text' and not STRUCT.match(bl[k]['t']):
        n = bl[k]['t']
        t = t[:-1] + n if re.search(r'\w-$', t) and n[:1].islower() else t + ' ' + n
        pg.append(bl[k]['pg']); k += 1
    return t, pg, k

def idx(bl, pat, after=0, before=None):
    for k in range(after, len(bl) if before is None else before):
        if re.search(pat, bl[k]['t']): return k
    return None

def fix_star(t):
    return re.sub(r'(?<=\S)\*', ' *', t)

def short_resp(t):
    """'R. A, * B. A. V. C. B. Glória. A.' -> the responsory and its verse as printed"""
    t = re.sub(r'^R\.\s*', '', re.sub(r'\s+', ' ', t.strip()))
    m = re.search(r'\sV\.\s', t)
    return ['<r>℟.</r> ' + (t[:m.start()] if m else t).strip()] + (['<r>℣.</r> ' + t[m.end():].strip()] if m else [])

def cap_text(head, text):
    return '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', head).strip(' .'), text)

# ------------------------------------------------------------------ psalms
def pkeys(n):
    """the psalms24 parts that make up psalm n, in order (the first printing of each part)"""
    c = [(k, r) for k, r in PS.items() if r['psalm'] == n and not k.startswith('C:') and r.get('pages')]
    out = []; seen = set()
    for k, r in sorted(c, key=lambda x: (x[1]['from'], '#' in x[0], x[1]['pages'][0])):
        if r['from'] in seen: continue
        seen.add(r['from']); out.append(k)
    return out

def prow(keys, ant=None, apg=None, printed=(), nogloria=None, head=None):
    """an antiphon, the psalm (one § shard line per part of the Psalter, said as one psalm under one Glória Patri where the
    Proper prints it whole), Glória Patri, the antiphon again -> (la, en, pages)"""
    rs = [PS[k] for k in keys]; r0 = rs[0]
    if head: h = head
    elif r0['head'].startswith('Canticum'): h = '<r>%s</r>' % r0['head'] + ('\n<r>%s</r>' % r0['ref'] if r0.get('ref') else '')
    else: h = '<r>Psalmus %d</r>' % r0['psalm']
    if nogloria: gl, gp = [nogloria[0] if len(nogloria) > 2 else '<n>%s</n>' % nogloria[0]], [nogloria[1]]          # three members: a verse said in its place (the Dead)
    else: gl, gp = gloria()
    an = ['<r>Ant.</r> ' + ant] if ant else []
    la = an + [h] + ['§' + r['la'] for r in rs] + gl + an
    e_an = english('\n'.join(an))[0].split('\n') if an else []
    e_gl = english('\n'.join(gl))[0].split('\n')
    en = e_an + [h.replace('<r>Psalmus ', '<r>Psalm ')] + ['§' + r['en_id'] for r in rs] + e_gl + e_an
    pages = [p for r in rs for p in r['pages']] + gp + ([apg] if apg else []) + list(printed)
    return '\n'.join(la), '\n'.join(en), pages

def check_printed(n, verses):
    """the psalm as printed in the Proper against the Psalter's text (both machine readings): the ratio"""
    a = plainl(' '.join(verses)); b = plainl(' '.join(v for k in pkeys(n) for v in PS[k]['verses']))
    return difflib.SequenceMatcher(None, a, b).ratio()

LAUDS_I = ['92:1', '99:2', '62:2', 'C:canticum_trium_puerorum', '148:1']
LAUDS_RUB = 'Psalter, Dominica ad Laudes I, p. 13 (pdf 91): "Psalmi cum Cantico de Dominica superius appositi dicuntur etiam, sub ' \
            'Antiphonis Officio diei congruentibus, ... infra Octavas Nativitatis, Epiphaniæ ..., in Totis Duplicibus I vel II classis, ' \
            'in Festis novem Lectionum Domini ..., Apostolorum, Evangelistarum ..."; Rubr. gen. § XII n. 3 (p. [22])'
NOGL = ('Hic non dicitur Glória Patri, neque Amen.', 88)

def lauds_psalms(day, H, ants, extra_cite=''):
    """the Sunday's psalms of Lauds I (pp. 11-15, pdf 87-91) under the five antiphons of the day [(text, page)]"""
    if len(ants) != 5: raise SystemExit('%s Lauds: %d antiphons' % (day.date, len(ants)))
    for n, (k, (a, apg)) in enumerate(zip(LAUDS_I, ants)):
        la, en, pg = prow([k], a, apg, nogloria=NOGL if k.startswith('C:canticum_trium') else None)
        c = S.cite(pg) + ('; ' + LAUDS_RUB + extra_cite if n == 0 else '')
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, cite=c, en=(('<h>Psalms</h>\n' if n == 0 else '') + en))

def numbered_ants(bl, i0, n=5, end=None):
    """the antiphons '1. ...' to '5. ...' from block i0 on (a number the reader lost or read "I." is read from its place)
    -> [(text, pg)]"""
    out = []; k = i0; end = end or len(bl)
    while len(out) < n and k < end:
        if re.match(r'^(\d\.|\.|I\.|l\.)\s', bl[k]['t']):
            t, pg, k2 = cont(bl, k)
            t = re.sub(r'^(\d\.|\.|I\.|l\.)\s*', '', t)
            t = re.sub(r'\s*Psalmus\s+[A-ZÁÉÍÓÚ].*$', '', t)       # "Psalmus Dóminus regnávit cum ceteris, pag. 11."
            out.append((t, pg[0])); k = k2
        else: k += 1
    return out

# ------------------------------------------------------------------ hymns
DOX_NAT = ['Glória tibi Dómine,', 'Qui natus es de Vírgine,', 'Cum Patre et Sancto Spíritu,', 'In sempitérna sæcula.', 'Amen.']
DOX_NAT_CITE = 'the strophe Glória tibi Dómine, Qui natus es de Vírgine, p. 253 (pdf 331): "Ista Stropha ... dicatur ad omnes ' \
               'Hymnos ejusdem metri, etiam in festis Sanctorum, usque ad Epiphaniam exclusive" (read by eye 3 Dec, fix/sancti_01.json)'
DOX_START = r'(Præsta Pater|Deo Patri sit glória|Glória tibi Dómine|Laus, honor, virtus|Sit laus Patri)'

def hymn_lines(bl):
    hl, hp = lines_of(bl)
    hl = [re.sub(r'\s+', ' ', l).strip() for l in hl if l.strip()]
    if hl and hl[0][:1].islower(): hl[0] = hl[0][0].upper() + hl[0][1:]     # the drop capital the reader lost ("quæ vox", pdf 363)
    return hl, hp

DOX_EPI = ['Glória tibi Dómine,', 'Qui apparuísti hódie,', 'Cum Patre et Sancto Spíritu,', 'In sempitérna sæcula.', 'Amen.']
DOX_EPI_CITE = 'the strophe Glória tibi Dómine, Qui apparuísti hódie, p. 347 (pdf 425): "Hæc Stropha Glória tibi Dómine, qui apparuísti ' \
               'dicátur in fine omnium Hymnorum ejusdem metri, etiam de Sanctis per Octavam Epiphaniæ, nisi aliter notetur"'
def nat_dox(hl, dox=None):
    """the hymn with its last strophe changed to the Christmas (or the Epiphany) strophe"""
    txt = '\n'.join(hl)
    ms = list(re.finditer(DOX_START, txt))
    if not ms: raise SystemExit('no doxology in hymn ' + hl[0][:30])
    head = txt[:ms[-1].start()].rstrip()
    return head.split('\n') + (dox or DOX_NAT)

def dox_hymn(day, H, hl, hp, mode):
    """the hymn of an Hour with the strophe of the season: mode 'nat' (to the Epiphany exclusive, p. 253), 'epi' (I Vespers of
    the Epiphany to its octave day, p. 347), True (by the date), False (as printed)"""
    if mode is True: mode = 'epi' if '01-06' <= day.date[5:] <= '01-13' else 'nat'
    if not mode: day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp); return
    d, c, pg = (DOX_EPI, DOX_EPI_CITE, 425) if mode == 'epi' else (DOX_FAM, DOX_FAM_CITE, 446) if mode == 'fam' else (DOX_NAT, DOX_NAT_CITE, 331)
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(nat_dox(hl, d)), hp + [pg], cite=S.cite(hp) + '; ' + c)

def psalter_hymn(sec_key, start=r'^(AD \w+ )?Hymnus$', end=r'(^|\s)Amen\.?$'):
    hb = blocks_between(SEC[sec_key], start, end, incl_end=True)
    return hymn_lines(hb[1:])

# ------------------------------------------------------------------ Matins
def invitatory(day, H, it, pages, cite=None):
    full, part = it.replace('* ', ''), it.split('* ')[-1]
    ps94 = PS['94:1']
    L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + it]
    for kind, l in ps94['lines']:
        if kind == 'v': L.append(l)
        elif 'integrum' in l: L.append('<r>Ant.</r> ' + full)
        elif 'altera' in l: L.append('<r>Ant.</r> ' + part)
    day.add(H, '\n'.join(L), list(pages) + ps94['pages'], cite=cite)

JUBE_NOTE = '; "Jube domne benedícere" by p. 390 (pdf 468): "omnibus semper præmittitur Benedictionibus"'
def benediction(day, H, text, j, note='', pages=(76,), cite=None, eye=True):
    """the benediction before a lesson; before the first lesson of a Nocturn (j == 0) the Pater noster / Et ne nos row of p. 389
    (pdf 467), which ends "Jube domne benedícere" (assemble24.pater_ante_lectionem); before the others "Jube domne benedícere."
    by p. 390 (pdf 468)"""
    if j == 0: A.pater_ante_lectionem(day, H)
    day.add(H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if j else '') + text + '\n<r>℟.</r> Amen.', list(pages), eye=eye,
            cite=(cite or BEN_CITE) + note + (JUBE_NOTE if j else ''))

TITLE = re.compile(r'^(Léctio sancti|Homil|Sermo|\(|Cap\.\s*[IVXLC\d]+\.?$|De |Ex |Inítium|Incipit|Lectio sancti)')
def lessons(bl, a, b):
    """the lessons and responsories printed between blocks a and b: [{'n', 'heads', 'lines', 'pg', 'resp', 'rpg'}]"""
    out = []; k = a; pre = []
    while k < b:
        t = bl[k]['t']
        m0 = re.match(r'^((?:De|Ex) (?:Epístola|libro|Actibus)[^.]*?)\s+(Lecti?o\s+[ijvx]+\b.*)$', t)    # title and lesson in one block (pdf 443)
        m = re.match(r'^(\(.*?\)\s*)?Lecti?o\s+([ijvx]+)\b\s*(.*)$', m0.group(2) if m0 else t)     # "Lecto v" (pdf 381): the reader's slip
        if m:
            L = {'n': m.group(2), 'heads': ['<r>%s</r>' % x['t'] for x in pre] + (['<r>%s</r>' % m0.group(1)] if m0 else []),
                 'lines': [], 'pg': [x['pg'] for x in pre] + [bl[k]['pg']], 'resp': None, 'rpg': [], 'rnote': ''}
            if m.group(1): L['heads'].append('<r>%s</r>' % m.group(1).strip())
            if m.group(3).strip(): L['heads'].append('<r>%s</r>' % m.group(3).strip())
            pre = []; k += 1
            while k < b and not re.match(r'^(R\.|Jube|Lecti?o\s+[ijvx]+\b|IN [IVX]+ NOCTURNO|V\.\s|Ante Laudes)', bl[k]['t']):
                x = re.sub(r'\s+', ' ', bl[k]['t'])
                if TITLE.match(x) and any(not l.startswith('<r>') for l in L['lines']):
                    # titles printed before the next lesson (a lesson without a responsory after it, pp. 363-367)
                    k2 = k
                    while k2 < b and TITLE.match(re.sub(r'\s+', ' ', bl[k2]['t'])): k2 += 1
                    if k2 < b and re.match(r'^Lecti?o\s+[ijvx]+\b', bl[k2]['t']): break
                L['pg'].append(bl[k]['pg'])
                if TITLE.match(x) and (len(x) < 90 or x.startswith('(')): L['lines'].append('<r>%s</r>' % x)
                elif L['lines'] and not L['lines'][-1].startswith('<r>'):
                    L['lines'][-1] = L['lines'][-1][:-1] + x if re.search(r'\w-$', L['lines'][-1]) and x[:1].islower() else L['lines'][-1] + ' ' + x
                else: L['lines'].append(x)
                k += 1
            if k < b and re.match(r'^R\. Deo grátias\.?$', bl[k]['t']):
                L['lines'].append('<r>℟.</r> Deo grátias.'); L['pg'].append(bl[k]['pg']); k += 1
            if L['lines'] and re.search(r'\s((RR\.|℞℞\.) (ut in Officio )?Dominicæ.*)$', L['lines'][-1]):
                m2 = re.search(r'\s((RR\.|℞℞\.) (ut in Officio )?Dominicæ.*)$', L['lines'][-1])
                L['rr_rub'] = m2.group(1); L['lines'][-1] = L['lines'][-1][:m2.start()]
            if L['lines'] and re.search(r'\sTu autem(?: Dómine)?\.(\.\.)?$', L['lines'][-1]):
                m2 = re.search(r'\s(Tu autem(?: Dómine)?\.(\.\.)?)$', L['lines'][-1])
                L['lines'][-1] = L['lines'][-1][:m2.start()]; L['lines'].append('<r>℣.</r> ' + m2.group(1))
            if L['lines'] and re.search(r'\sR\. Deo grátias\.$', L['lines'][-1]):
                L['lines'][-1] = re.sub(r'\s*R\. Deo grátias\.$', '', L['lines'][-1]); L['lines'].append('<r>℟.</r> Deo grátias.')
            if k < b and re.match(r'^(R\.\s|V\.\s*[ijvx]+\.\s)', bl[k]['t']):
                rt, rp, k = cont(bl, k)
                # h1: a verse the reader gives as a block of its own (p. 319, pdf 397: R. viij, "V. Beátam me dicent..."; p. 345,
                # pdf 423-424: R. ij, "V. Qui cælum terrámque..." on the next page) belongs to the responsory
                if not re.search(r'\sV\.?\s', rt) and k < b and re.match(r'^V\.\s', bl[k]['t']):
                    vt_, vp_, k = cont(bl, k); rt += ' ' + vt_; rp = rp + vp_
                m3 = re.search(r'\s(Ante Laudes V\..*)$', rt)
                if m3: L['ante'] = (m3.group(1), rp[-1]); rt = rt[:m3.start()]
                m4 = re.search(r'\s+(Dicatur )?Canticum Te Deum laud[áa]mus\.$', rt)         # h1: the rubric after R. iij read into its block (p. 346)
                if m4: rt = rt[:m4.start()]
                if rt.startswith('V.'): rt = 'R.' + rt[2:]; L['rnote'] = '; the reader\'s "V. %s." read as "R. %s." (the responsory\'s place after the lesson)' % (L['n'], L['n'])
                L['resp'] = rt; L['rpg'] = rp
            out.append(L); continue
        if TITLE.match(t) and bl[k]['cat'] in ('Text', 'Section-header') and not t.startswith('Cap.'): pre.append(bl[k])
        elif re.match(r'^(R\.|V\.|Ant\.|Jube|¶|IN )', t): pre = []
        k += 1
    return out

LESSON_RULE = ('p. 390 (pdf 468): "Per hanc clausulam Tu autem, terminantur semper Lectiones, nisi in triduo ante Pascha, in die '
               'Animarum, et in Officio Defunctorum, et nisi ubi loco Tu autem, erit signatum ut dicatur: Hæc dicit Dóminus Deus, etc."; '
               'the clausula as printed in full p. 21 (pdf 99): "Tu autem Dómine miserére nostri. R. Deo grátias."')
def lesson_question(day):
    day.question('Matutinum', 'Lectiones', 'How does every lesson of Matins end?', 'Brev. S.O.P. 1924, pp. 21, 390 (pdf 99, 468)',
                 status='settled', ruling='Ruling (lead, v480), from the book: ' + LESSON_RULE + '. Every lesson ends "Tu autem Dómine '
                 'miserére nostri. R. Deo grátias." unless "Hæc dicit..." is marked; a printed "Tu autem." / "Tu autem Dómine." is the '
                 'book\'s abbreviation, written out as on p. 21.')

TU_FULL = A.TU
def lesson_end(lines, pg_note=''):
    """(lines, note): the lesson's ending by ruling 1 (p. 390, pdf 468): the clausula "Tu autem Dómine miserére nostri. R. Deo
    grátias." (p. 21, pdf 99) after every lesson, unless "Hæc dicit Dóminus Deus..." is marked; the book's abbreviations written out"""
    L = list(lines)
    if L and L[-1] == '<r>℟.</r> Deo grátias.':
        prev = L[-2] if len(L) > 1 else ''
        if re.search(r'(Hæc dicit Dóminus Deus: Convertímini ad me,? et salvi éritis\.|miserére nostri\.)$', prev): return L, ''
        raise SystemExit('a lesson ends "R. Deo grátias." without its clausula: ' + prev[-60:])
    if L and re.search(r'Hæc dicit Dóminus Deus: Convertímini ad me,? et salvi éritis\.$', L[-1]):
        L.append('<r>℟.</r> Deo grátias.')
        return L, '; "R. Deo grátias." after "Hæc dicit..." as printed at the lessons of Christmas, p. 256 (pdf 334)'
    if L and re.match(r'^<r>℣\.</r> Tu autem( Dómine)?\.(\.\.)?$', L[-1]):
        pr = L.pop()[len('<r>℣.</r> '):]
        L[-1] += ' ' + TU_FULL; L.append('<r>℟.</r> Deo grátias.')
        return L, '; "%s" printed%s, written out as printed p. 21 (pdf 99) (rule p. 390, pdf 468)' % (pr, pg_note)
    if L and re.search(r'Hæc dicit\.\.\.?$', L[-1]):
        L[-1] = re.sub(r'Hæc dicit\.\.\.?$', A.HAEC, L[-1]); L.append('<r>℟.</r> Deo grátias.')
        return L, '; "Hæc dicit..." printed, written out as printed in full at the lessons of Christmas, p. 256 (pdf 334)'
    if L and L[-1].startswith('<r>'): raise SystemExit('a lesson ends in a heading: ' + L[-1])
    L[-1] += ' ' + TU_FULL; L.append('<r>℟.</r> Deo grátias.')
    return L, '; ' + A.TU_NOTE

def add_lesson(day, H, L, num, extra_cite=''):
    lines, note = lesson_end(L['lines'])
    la = '<h>Lectio %s</h>\n' % num + '\n'.join(L['heads'] + lines)
    day.add(H, la, L['pg'], cite=S.cite(L['pg']) + extra_cite + note)

def add_resp(day, H, L, num):
    if not L['resp']: raise SystemExit('%s: no responsory after lesson %s' % (day.date, num))
    day.add(H, '<h>Responsorium %s</h>\n' % num + '\n'.join(resp_lines(L['resp'])), L['rpg'], cite=S.cite(L['rpg']) + L.get('rnote', ''))

NUMS = ['j', 'ij', 'iij', 'iv', 'v', 'vj', 'vij', 'viij', 'ix']

def te_deum(day, H, ref_pg=None):
    bl = S.blocks(85, 86)
    i = idx(bl, r'^Te Deum laudámus'); j = idx(bl, r'^Hic nunquam dicitur Glória Patri', i)
    L = ['<h>Te Deum</h>']
    for b in bl[i:j + 1]:
        t = fix_star(b['t'])
        if t.startswith('Te Deum laudámus:'):
            m = re.match(r'^(.*?confitémur\.)\s*(Te ætérnum.*)$', t); L += [m.group(1), m.group(2)] if m else [t]
        elif re.match(r'^Hic (genuflectitur|nunquam)', t): L.append('<n>%s</n>' % t)
        else: L.append(t)
    day.add(H, '\n'.join(L), [b['pg'] for b in bl[i:j + 1]] + ([ref_pg] if ref_pg else []))

# ------------------------------------------------------------------ the little Hours on these feasts (Sunday's psalms)
def prime(day, ant, apg, nat_dox_on=True, pret_gospel=None, extra=None, feria=None, pverse='nat', pret_rule=False, preces=False):
    """Prime: Hymn Jam lucis, Ps 53, 118 j, 118 ij (pp. 26-27, pdf 104-105: "In Vigiliis Nativitatis ... infra Octavas
    Nativitatis, Epiphaniæ ..., in Totis Duplicibus I et II classis, in Festis Domini ..."), the first antiphon of Lauds
    (p. 30, pdf 108), Capitulum Regi sæculórum (p. 30), R. Jesu Christe with V. Qui natus es de Vírgine María (p. 267, pdf
    345), V. Exsúrge, the Confiteor (no Preces in the solemn octaves, § XXVI n. 2), Oratio In hac hora; Pretiosa"""
    H = 'Prima'; P = SEC[('dom', 'prim')]
    opening(day, H)
    hl, hp = psalter_hymn(('dom', 'prim'))
    dox_hymn(day, H, hl, hp, nat_dox_on)
    seg = blocks_between(P, r'^¶ In Vigiliis Nativitatis Domini', r'^Si Athanasianum Symbolum omittatur')
    rub = seg[0]
    if feria: seg = SEC[(feria, 'prim')]
    fp = A.section_psalms(seg, 'pa'); pss = [k for k, _, _ in fp]
    if feria: ant, apg = fp[-1][1], fp[-1][2]
    if len(pss) != 3: raise SystemExit('Prime: %d psalms' % len(pss))
    for n, k in enumerate(pss):
        la, en, pg = A.psalm_rows(k)[:3]
        if n == 0:
            la = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % ant + la; en = '<h>Psalms</h>\n' + english('<r>Ant.</r> ' + ant)[0] + '\n' + en
        if n == 2: la += '\n<r>Ant.</r> ' + ant; en += '\n' + english('<r>Ant.</r> ' + ant)[0]
        c = S.cite(pg + [apg, rub['pg'], rub['pg'] + 1, 108]) + ('; Psalter p. 26 (pdf 104): "' + rub['t'][:120] + '..."; p. 30 (pdf 108): the Antiphon "j. Laudum"' if n == 0 else '')
        if feria: c = S.cite(pg + [apg]) + ('; the psalms and antiphon of the feria (Psalter p. 105, pdf 183; p. 73, pdf 151: "Antiphonæ ... per Annum ... in Festis ... quando juxta Rubricas sumendi sint Psalmi de Feria")' if n == 0 else '')
        day.add(H, la, pg + [apg], cite=c, en=en)
    ci = idx(P, r'^Capitulum I Tim'); ct = P[ci + 1]['t']
    m = re.match(r'^(.*?)\s*R\. Deo grátias\.$', ct)
    day.add(H, cap_text(P[ci]['t'], (m.group(1) + '\n<r>℟.</r> Deo grátias.') if m else ct), [P[ci]['pg'], P[ci + 1]['pg']])
    prime_resp(day, H, pverse)
    vx = P[idx(P, r'^V\. Exsúrge')]
    day.add(H, '\n'.join(vr(vx['t'])), [vx['pg']])
    if preces:
        # h1: the Preces of Prime (p. 31, pdf 109), then "Si dictum fuerit Capitulum Regi sæculórum, dicatur Oratio In hac hora, ut supra"
        pr = blocks_between(P, r'^MODUS DICENDI PRECES AD PRIMAM', r'^¶ Si dictum fuerit')
        pl_, pp = lines_of(pr[1:])
        day.add(H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Dicto|Deinde)', l) else l for l in pl_), pp)
        day.question(H, 'Preces', 'Prime: the Preces (p. 31, pdf 109) say "Deinde Confíteor et Misereátur, ut supra": the site shows that line as printed, not the Confiteor written out again.', 'Brev. S.O.P. 1924, p. 31 (pdf 109)', status='settled', ruling='Ruling 16 Dec 2026: the Prime preces "Deinde Confíteor et Misereátur, ut supra" shown as printed')
        si = first(P, r'^¶ Si dictum fuerit Capitulum Regi sæculórum, dicatur Oratio In hac hora')
        oi = idx(P, r'^In hac hora hujus'); ot, op, _ = cont(P, oi)
        day.add(H, '<h>Oratio</h>\n<n>%s</n>\n' % si['t'] + ot, [si['pg']] + op, cite=S.cite([si['pg']] + op) + '; the Preces end "Dóminus vobíscum. R. Et cum spíritu tuo. Oremus." (p. 31)')
        conclusion(day, H, terminandi=False)
        pretiosa(day, pret_gospel, pret_rule)
        return
    a = idx(P, r'^Deinde, nisi Preces dicendæ fuerint'); b = idx(P, r'^Deinde dicatur:', a)
    lines = []
    for x in P[a:b]:
        t = x['t']
        if re.match(r'^(Deinde|Chorus|Respondeat|Postea|Quo finito|¶)', t): lines.append('<n>%s</n>' % t)
        else: lines.append(t)
    lines2, pg2 = lines_of(P[a:b])
    day.add(H, '<h>Confiteor</h>\n' + '\n'.join(l if not re.match(r'^(Deinde|Chorus|Respondeat|Postea|Quo finito|¶)', l) else '<n>%s</n>' % l for l in lines2),
            pg2, cite=S.cite(pg2) + '; no Preces in the solemn octaves (Rubr. gen. § XXVI n. 2, p. [30]; the engine)')
    oi = idx(P, r'^In hac hora hujus'); ot, op, _ = cont(P, oi)
    day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ot, [P[oi - 1]['pg']] + op)
    conclusion(day, H, terminandi=False)
    pretiosa(day, pret_gospel, pret_rule)

RESP_RUB = ('p. 267 (pdf 345), at Christmas: "Ab hac die usque in crastinum Octavæ Epiphaniæ exclusive, quotidie dicuntur Responsoria '
            'Horarum cum Allelúia, excepto festo sanctorum Innocentium, secundum quod suo loco notatur"; p. 359 (pdf 437): "Et sic deinceps '
            'usque in crastinum Octavæ diei Epiphaniæ exclusive dicantur quotidie Responsoria Horarum cum duplici Allelúia, etiam in festis '
            'Sanctorum"; Rubr. gen. § XXVI n. 2 (p. [30]): "Responsoria Horarum dicuntur quotidie (extra Septuagesimam) cum Alleluia"')
PRIME_RUB = ('Prime\'s R. is one of the "Responsoria Horarum": p. 294 (pdf 372), Holy Innocents: "Responsoria ad Primam, Tertiam, Sextam et '
             'Nonam dicantur absque Allelúia, nisi Dominica fuerit"; the form with the double Allelúia as printed p. 343 (pdf 421), '
             'Octave of the Innocents, read by eye 16 Dec 2026')
def innocents_weekday(day):
    return day.e.get('key') == 'S1228' and day.e.get('cls') != 'OCTD' and datetime.date.fromisoformat(day.date).weekday() != 6

def prime_resp(day, H, verse='nat'):
    """R. Jesu Christe at Prime, 25 Dec. - 13 Jan.: with the double Allelúia (p. 343, pdf 421), the verse of the season (Qui natus
    es de Vírgine María, p. 267; Qui apparuísti hódie, p. 358); on the Innocents on a weekday without Allelúia (p. 294)"""
    if innocents_weekday(day):
        P = SEC[('dom', 'prim')]; rb = P[idx(P, r'^R\. Jesu Christe Fili Dei vivi')]
        t = rb['t'].replace('V. Qui sedes ad déxteram Patris.', 'V. Qui natus es de Vírgine María.')
        if 'Qui natus' not in t: raise SystemExit('Prime R.: the verse not replaced')
        day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(short_resp(t)), [rb['pg'], 372],
                cite=S.cite([rb['pg']]) + ' (the R. of p. 30) with the V. of the octave, "R. Jesu Christe. V. Qui natus es de Vírgine María" (p. 294, pdf '
                '372), as the Advent form p. 214 (pdf 292) changes the verse; without Allelúia: p. 294 (pdf 372): "Responsoria ad Primam, '
                'Tertiam, Sextam et Nonam dicantur absque Allelúia, nisi Dominica fuerit"')
        return
    bl = S.blocks(421, 421); i = idx(bl, r'^R\. Jesu Christe, Fili Dei vivi'); t, pg, _ = cont(bl, i)
    if t != 'R. Jesu Christe, Fili Dei vivi, miserére nobis, * Allelúia, allelúia. Jesu Christe. V. Qui natus es de Vírgine María. Allelúia. Glória. Jesu Christe.':
        raise SystemExit('Prime R. p. 343: ' + t)
    c = 'Brev. S.O.P. 1924, p. 343 (pdf 421), read by eye 16 Dec 2026; ' + RESP_RUB + '; ' + PRIME_RUB
    if verse == 'fam':        # h1: the Holy Family, p. 375 (pdf 453): "et ad eam [Primam] in Responsorio V. Qui Maríæ et Joseph súbditus fuísti"
        t = t.replace('Qui natus es de Vírgine María.', 'Qui Maríæ et Joseph súbditus fuísti.')
        c += '; the V. of the Holy Family, p. 375 (pdf 453): "Ad Horas Psalmi de Dominica, ad Primam tamen ut in Festis; et ad eam in Responsorio V. Qui Maríæ et Joseph súbditus fuísti"'
    if verse == 'epi':
        t = t.replace('Qui natus es de Vírgine María.', 'Qui apparuísti hódie.')
        c += '; the V. of the Epiphany, "R. Jesu Christe. V. Qui apparuísti hódie" (p. 358, pdf 436): "Et dicatur quotidie usque ad diem Octavam inclusive, etiam in festis Sanctorum, nisi aliter notetur"'
    day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(short_resp(t)), pg + ([436] if verse == 'epi' else [453] if verse == 'fam' else []), eye=True, cite=c)

PRET_RUB = ('p. 395 (pdf 473): "De Evangelio occurrente legendum est omnibus diebus Dominicis, et festis Simplicibus et supra, ... et '
            'quotidie infra Octavas Solemnes, et Solemnissimas. ... Ceteris vero diebus legendum est de Regula"')
def pretiosa(day, gospel=None, rule=False):
    """Pretiosa (pp. 20-22, pdf 98-100). gospel: (heading, text, pages) printed for the day; rule: the day reads the Rule. A Gospel
    day without its Gospel printed in the Breviary: p. 21 (pdf 99) "Fratres qui extra Chorum aut Capitulum sunt, si Evangelium
    proprium in promptu non habuerint, dicant: Secúndum Joánnem. Cap 1 In princípio..."; the Rule: "De Constitutionibus extra
    Chorum aut Capitulum: Lectio Quóniam ex præcépto Régulæ..." (p. 21) - the Breviary's own text for one praying outside choir"""
    H = 'Prima'; PR = SEC[('dom', 'pret')]
    pb = blocks_between(PR, r'^Finitis quæ de Martyrologio', r'^Postea dicto Jube')
    pl_, pp = lines_of(pb)
    # the heading "Oratio absque Orémus" and the prayer under it, joined by the reader (p. 20, pdf 98): as assemble24.pretiosa
    pl_ = [x for l in pl_ for x in (['Oratio absque Orémus', l[len('Oratio absque Orémus '):]] if l.startswith('Oratio absque Orémus ') else [l])]
    day.add(H, '<h>Ad Pretiosa</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Finitis|Hic |Deinde|Oratio absque)', l) else l for l in pl_), pp)
    jb = first(PR, r'^Postea dicto Jube'); m = re.match(r'^(.*?:)\s*(Divínum.*?)\s*R\. Amen\.$', jb['t'])
    if rule:
        rb = first(PR, r'^¶ Si vero de Regula'); m2 = re.match(r'^(.*?:)\s*(Reguláribus.*?)\s*R\. Amen\.$', rb['t'])
        day.add(H, '<n>%s</n>\n<n>%s</n>\n%s\n<r>℟.</r> Amen.' % (m.group(1).replace(', si de Evangelio legendum fuerit, detur Benedictio:', ''), m2.group(1), m2.group(2)),
                [jb['pg'], rb['pg']], cite=S.cite([jb['pg'], rb['pg']]) + '; ' + PRET_RUB)
        regula(day, H)
    else:
        day.add(H, '<n>%s</n>\n%s\n<r>℟.</r> Amen.' % (m.group(1), m.group(2)), [jb['pg']])
        if gospel:
            hd, tx, gp = gospel
            tx = re.sub(r'\s*(Tu autem( Dómine)?\.(\.\.)?)$', '\n<r>℣.</r> \\1', tx)
            tl, note = lesson_end(tx.split('\n'))
            day.add(H, '<h>Lectio</h>\n<r>%s</r>\n%s' % (hd, '\n'.join(tl)), gp, cite=S.cite(gp) + note)
        else:
            fi = idx(PR, r'^¶ Fratres qui extra Chorum'); hd = PR[fi + 1]; lt, lp = PR[fi + 2]['t'], [PR[fi + 2]['pg']]
            if not lt.endswith(' ' + TU_FULL + ' R. Deo grátias.'): raise SystemExit('Pretiosa: In princípio p. 21')
            tx = lt.replace(' R. Deo grátias.', '\n<r>℟.</r> Deo grátias.')
            tl, note = lesson_end(tx.split('\n'))
            day.add(H, '<h>Lectio</h>\n<n>%s</n>\n<r>%s</r>\n%s' % (PR[fi]['t'], hd['t'], '\n'.join(tl)), [PR[fi]['pg'], hd['pg']] + lp,
                    cite=S.cite([PR[fi]['pg'], hd['pg']] + lp) + '; ' + PRET_RUB + '; the Gospel of the feast is not printed in the Breviary for '
                    'this day, so the Breviary\'s own reading for one praying outside choir "si Evangelium proprium in promptu non habuerint" (p. 21, pdf 99)')
        day.question(H, 'Lectio ad Pretiosa', 'Which reading at Pretiosa on the days of Christmastide?', 'Brev. S.O.P. 1924, pp. 21, 395 (pdf 99, 473)',
                     status='settled', ruling='From the book: ' + PRET_RUB + '. Where the Breviary prints the Gospel (25 and 30 Dec., the '
                     'Sunday, the octave day of the Epiphany) it is read; elsewhere the Gospel of the feast is not in the Breviary, and p. 21 '
                     '(pdf 99) gives the reading for one outside choir: "Fratres qui extra Chorum aut Capitulum sunt, si Evangelium proprium in '
                     'promptu non habuerint, dicant: Secúndum Joánnem. Cap 1 In princípio erat Verbum..."; a day of the Rule (4 Jan., p. 343: '
                     '"Legendum est de Regula") takes "De Constitutionibus extra Chorum aut Capitulum: Lectio Quóniam ex præcépto Régulæ..." '
                     '(p. 21) with the benediction "Reguláribus disciplínis..."')
    eb = blocks_between(PR, r'^Finita Lectione dicatur', r'^Psalmus 116')
    el, ep = lines_of(eb)
    day.add(H, '\n'.join(('<n>%s</n>' % l) if l.startswith('Finita') else l for l in el), ep)
    for k, a, apg in A.section_psalms(PR, 'pa'):
        la, en, pg, r = A.psalm_rows(k)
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

HOUR_SEC = {'Tertia': 'tert', 'Sexta': 'sext', 'Nona': 'non'}
def little_hour(day, H, ant, apg, cap, resp, vers, oratio, nat_dox_on=True, extra_q=None, feria=None, resp_cite=None):
    """Terce, Sext, None: the Sunday's hymn and psalms (pp. 34-41, pdf 110-117), the antiphon of Lauds (ij, iij, v: pp. 36, 38,
    41), the day's chapter, short responsory, versicle and prayer. cap/resp/vers/oratio: (text..., pages)"""
    hk = HOUR_SEC[H]; Q = SEC[('dom', hk)]
    opening(day, H)
    hl, hp = psalter_hymn(('dom', hk), r'^(AD \w+ )?Hymnus$', r'(^|\s)Amen\.?$')
    dox_hymn(day, H, hl, hp, nat_dox_on)
    if feria:
        FQ = SEC[(feria, hk)]; fp = A.section_psalms(FQ, 'pa'); pss = [k for k, _, _ in fp]; ant, apg = fp[-1][1], fp[-1][2]; ap = None
    else:
        pss = [k for k, _, _ in A.section_psalms(Q, 'pa')]; ap = first(Q, r'^Antiphona propria')
    if len(pss) != 3: raise SystemExit('%s: %d psalms' % (H, len(pss)))
    for n, k in enumerate(pss):
        la, en, pg = A.psalm_rows(k)[:3]
        if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % ant + la, '<h>Psalms</h>\n' + english('<r>Ant.</r> ' + ant)[0] + '\n' + en
        if n == 2: la += '\n<r>Ant.</r> ' + ant; en += '\n' + english('<r>Ant.</r> ' + ant)[0]
        c = S.cite(pg + [apg]) + ('; the Antiphon: "%s" (%s); Rubr. gen. § XII n. 3 (p. [22])' % (ap['t'], S.cite([ap['pg']], machine=False)[17:]) if n == 0 and ap else '')
        if feria and n == 0: c += '; the psalms and antiphon of the feria, as the Proper directs'
        day.add(H, la, pg + [apg], cite=c, en=en)
    day.add(H, cap_text(cap[0], cap[1]), cap[2])
    day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(short_resp(fix_star(resp[0]))), resp[1], cite=(S.cite(resp[1]) + resp_cite) if resp_cite else None)
    day.add(H, '\n'.join(vr(vers[0])), vers[1])
    dv = first(Q, r'^Dóminus vobíscum.*Oratio propria')
    day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + oratio[0], list(oratio[1]) + [dv['pg']])
    conclusion(day, H)

# ------------------------------------------------------------------ Vespers, Compline
def magnificat(day, H, ant, apg):
    mk = 'C:canticum_b_mariae_v_lucae_i'
    la, en, pg = prow([mk], ant, apg)
    day.add(H, '<h>Canticum: Magnificat</h>\n' + la, pg, en='<h>Canticle: Magnificat</h>\n' + en)

def benedictus(day, H, ant, apg):
    zk = next(k for k, r in PS.items() if r['head'].startswith('Canticum Zachari'))
    la, en, pg = prow([zk], ant, apg)
    day.add(H, '<h>Canticum: Benedictus</h>\n' + la, pg, en='<h>Canticle: Benedictus</h>\n' + en)

def oratio(day, H, text, pages, cite=None):
    m = re.search(r'\s+(Et fi(at|t) Memoria .*)$', text)       # a rubric printed in the prayer's block (p. 271, pdf 349)
    if m: text = text[:m.start()]
    day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + text + ('\n<n>%s</n>' % m.group(1) if m else ''), pages, cite=cite)

def memoria(day, H, title, ant, v, orat, pages, cite=None):
    if v.startswith('V ') : v = 'V.' + v[1:]
    la = '<h>Memoria %s</h>\n<r>Ant.</r> %s\n%s\nOrémus.\n%s' % (title, ant, '\n'.join(vr(v)), orat)
    day.add(H, la, pages, cite=cite)

def compline(day, ant, apg, nd_ant, nd_pg, nat_dox_on=True, cite_ant='', resp_rub=None):
    """Compline: the Sunday's (pp. 50-54, pdf 126-130), with the day's antiphons over the psalms and at the Nunc dimittis
    (p. 50, pdf 128: "adhibita simul Antiphona juxta diversitatem Temporis assignata ... per Octavas privilegiatas ... et
    quotiescumque super Psalmos Antiphona propria habeatur")"""
    H = 'Completorium'; C = SEC[('dom', 'comp')]; e = day.e
    ob = blocks_between(C, r'^Dicto Jube domne', r'^V\. Convérte nos')
    lines = []
    for b in ob:
        t = b['t']
        if re.match(r'^(Dicto |Chorus|Respondeat|Postea|Quo finito|¶|1 Quando|Deinde)', t): lines.append('<n>%s</n>' % re.sub(r'^1 Quando', '¶ Quando', t))
        elif re.match(r'^(℣|V)\.', t): lines += vr(t)
        else: lines.append(t)
    day.add(H, '<h>Incipit</h>\n' + '\n'.join(lines), [b['pg'] for b in ob])
    cb = blocks_between(C, r'^V\. Convérte nos', r'^1? ?A Septuagesima|^Psalmus 4')
    cl = []
    for b in cb: cl += vr(re.sub(r' Glória Patri.*$', '', b['t'])) + ([re.search(r'(Glória Patri.*)$', b['t']).group(1)] if 'Glória Patri' in b['t'] else [])
    day.add(H, '\n'.join(cl), [b['pg'] for b in cb])
    cps = A.section_psalms(C, 'pa')
    cps = [x for x in cps if not x[0].startswith('C:')]
    rub = first(C, r'^¶ Psalmi de Dominica superius appositi')
    for n, (k, a, _) in enumerate(cps):
        la, en, pg = A.psalm_rows(k)[:3]
        if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % ant + la, '<h>Psalms</h>\n' + english('<r>Ant.</r> ' + ant)[0] + '\n' + en
        if n == len(cps) - 1: la += '\n<r>Ant.</r> ' + ant; en += '\n' + english('<r>Ant.</r> ' + ant)[0]
        c = S.cite(pg + [apg]) + ('; p. 50 (pdf 128): "' + rub['t'][:150] + '..."' + cite_ant if n == 0 else '')
        day.add(H, la, pg + [apg], cite=c, en=en)
    cap = first(C, r'^Capitulum Jer'); capt = C[C.index(cap) + 1]
    m = re.match(r'^(.*?)\s*R\. Deo grátias\.$', capt['t'])
    day.add(H, cap_text(cap['t'], m.group(1) + '\n<r>℟.</r> Deo grátias.' if m else capt['t']), [cap['pg'], capt['pg']])
    if day.date[5:] >= '12-24' or day.date[5:] <= '01-13':
        # the R. with the double Allelúia, as printed for Paschaltide p. 54 (pdf 132), read by eye 16 Dec 2026 (the page prints
        # "Gloria" unaccented)
        rb = first(S.blocks(132, 132), r'^R\. In manus tuas Dómine comméndo spíritum meum, \* Allelúia')
        want = 'R. In manus tuas Dómine comméndo spíritum meum, * Allelúia, Allelúia. In manus. V. Redemísti me Dómine, Deus veritátis. Allelúia, allelúia. Gloria. In manus.'
        if rb['t'] != want: raise SystemExit('In manus p. 54: ' + rb['t'])
        c = ('Brev. S.O.P. 1924, p. 54 (pdf 132), the form "cum duplici Allelúia", read by eye 16 Dec 2026; p. 296 (pdf 374), at the Holy Innocents: "IN COMPLETORIO R. In manus tuas dicatur cum duplici '
             'Allelúia, etiamsi Dominica non fuerit"; ' + RESP_RUB)
        if resp_rub: c += '; this day: "%s" (p. %s, pdf %d)' % (resp_rub[0], S.pnum(resp_rub[1]), resp_rub[1])
        if day.date[5:] == '12-24':
            c += ('; the Compline after the I Vespers is of the feast: its page, p. 253 (pdf 331), prints only the two antiphons, so the '
                  'Christmastide form (ruling 16 Dec 2026: p. 267\'s "Ab hac die" belongs to Christmas Day, whose Office begins at I Vespers)'
                  '; Antiphonarium S.O.P. 1933, p. 98, pdf 102, read on the page image, "Ad I Completorium Festi": "In manus tuas, cum Allelúia, quotidie dicatur usque ad Octavam diem Epiphaniæ inclusive, etiam in Festo et in Octava Sanctorum Innocentium Martyrum"')
        day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(short_resp(rb['t'])),
                [rb['pg']] + ([resp_rub[1]] if resp_rub else []), eye=True, cite=c)
        day.question(H, 'Responsorium breve', 'Compline, 24 Dec. evening - 13 Jan.: R. In manus tuas with Allelúia, and in what form?',
                     'Brev. S.O.P. 1924, pp. 54, 253, 267, 296 (pdf 132, 331, 345, 374)', status='settled',
                     ruling='From the book: with the double Allelúia in the form printed p. 54 (pdf 132). ' + RESP_RUB + '; p. 296 (pdf 374): '
                     '"R. In manus tuas dicatur cum duplici Allelúia, etiamsi Dominica non fuerit" (the Innocents\' "absque Allelúia", p. 294, '
                     'names only Prime, Terce, Sext and None). 24 Dec. evening (lead\'s ruling 16 Dec 2026): the Compline after the I Vespers '
                     'is of the feast; p. 253 (pdf 331) prints nothing on the R., so the feast\'s form.')
    else:
        rb = first(C, r'^R\. In manus tuas')
        day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(short_resp(rb['t'].replace('Clória', 'Glória'))), [rb['pg']])
    hy = blocks_between(C, r'^Te lucis ante', r'^V Custódi|^V\. Custódi')
    hl, hp = hymn_lines(hy)
    dox_hymn(day, H, hl, hp, nat_dox_on)
    vb = first(C, r'^V\.? Custódi')
    day.add(H, '\n'.join(vr(re.sub(r'^V ', 'V. ', re.sub(r' R ', ' R. ', vb['t'])))), [vb['pg']])
    nk = next(k for k, r in PS.items() if r['head'].startswith('Canticum Simeonis'))
    la, en, pg = prow([nk], nd_ant, nd_pg)
    day.add(H, '<h>Canticum: Nunc dimittis</h>\n' + la, pg, en='<h>Canticle: Nunc dimittis</h>\n' + en)
    ob = blocks_between(C, r'^Orémus Oratio', r'^Benedicámus Dómino')
    ol, op = lines_of(ob[1:])
    if e['preces']['completorium']:
        # h1: the Preces of Compline (p. 51, pdf 129), as assemble24.compline
        pr = blocks_between(C, r'^MODUS DICENDI PRECES IN COMPLETORIO', r'^Data Benedictione')
        pl_, pp = lines_of(pr[1:])
        day.add(H, '<h>Preces</h>\n' + '\n'.join(pl_), pp)
        day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ' '.join(ol), op)
    else:
        pn = first(C, r'^Post Antiphonam ad Nunc dimittis, nisi Preces')
        day.add(H, '<h>Oratio</h>\n<n>%s</n>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' % pn['t'] + ' '.join(ol),
                [pn['pg']] + op, cite=S.cite([pn['pg']] + op) + '; no Preces in the solemn octaves (§ XXVI n. 2, p. [30]; the engine)')
    bb = blocks_between(C, r'^Benedicámus Dómino', r'^MODUS DICENDI PRECES')
    bl_ = []
    for b in bb:
        if b['t'].startswith('Benedicámus'): bl_ += vr('V. ' + b['t'])
        elif b['t'].startswith('Deinde detur'):
            m = re.match(r'^(.*?:)\s*(Benedíctio.*)$', b['t']); bl_ += ['<n>%s</n>' % m.group(1), m.group(2)]
        else: bl_.append('<n>%s</n>' % re.sub(r'^T Si', '¶ Si', b['t']))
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

# ------------------------------------------------------------------ the days
NAT = (326, 349)
def nat_blocks():
    return S.blocks(*NAT)

def vespers1_nat(day):
    """24 Dec., evening: I Vespers of Christmas (pp. 252-253, pdf 330-331) and its Compline"""
    bl = nat_blocks(); H = 'Vespera'
    i0 = idx(bl, r'^AD I VESPERAS'); ia = idx(bl, r'^1\. Rex pacíficus', i0)
    opening(day, H)
    ants = numbered_ants(bl, ia)
    m = re.search(r'Psalmus Laudáte púeri cum ceteris pag\. 45', bl[ia]['t'])
    if not m: raise SystemExit('I Vespers: the psalm reference not found')
    pss = [x for x in A.section_psalms(SEC[('dom', 'vesp1td')], 'pa') if not x[0].startswith('C:')]
    if len(pss) != 5 or len(ants) != 5: raise SystemExit('I Vespers: %d psalms %d antiphons' % (len(pss), len(ants)))
    for n, ((k, _, _), (a, apg)) in enumerate(zip(pss, ants)):
        la, en, pg = prow([k], a, apg)
        c = S.cite(pg) + ('; "Psalmus Laudáte púeri cum ceteris pag. 45" (p. 252, pdf 330): In totis duplicibus ad I Vesperas, pp. 45-47 (pdf 123-125)' if n == 0 else '')
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, cite=c, en=(('<h>Psalms</h>\n' if n == 0 else '') + en))
    ci = idx(bl, r'^Capitulum Isaiæ 9', i0); ct, cp, k = cont(bl, ci + 1)
    day.add(H, cap_text(bl[ci]['t'], ct), [bl[ci]['pg']] + cp)
    rt, rp, k = cont(bl, idx(bl, r'^R\. Judæa et Jerúsalem', ci))
    day.add(H, '<h>Responsorium</h>\n' + '\n'.join(resp_lines(rt)), rp)
    hi = idx(bl, r'^Hymnus$', ci); he = idx(bl, r'^Amen\.$', hi)
    hl, hp = hymn_lines(bl[hi + 1:he + 1])
    rub = bl[he + 1]
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl) + '\n<n>%s</n>' % rub['t'], hp + [rub['pg']])
    vb = bl[idx(bl, r'^V\. Tamquam sponsus', he)]
    day.add(H, '\n'.join(vr(vb['t'])), [vb['pg']])
    mi = idx(bl, r'^Ad Magnificat Ant\. Cum ortus', he); mt, mp, k = cont(bl, mi)
    magnificat(day, H, ant_text(mt), mp[0])
    oi = idx(bl, r'^Deus, qui nos redemptiónis', mi); ot, op, k = cont(bl, oi)
    ot = re.sub(r'qui tecum vivit\.\.\.$', 'qui tecum vivit...', ot)
    oratio(day, H, ot, [bl[oi - 1]['pg']] + op)
    conclusion(day, H)
    cpi = idx(bl, r'^AD COMPLETORIUM', oi)
    a1 = bl[idx(bl, r'^Super Psalmos Dominicæ Ant\.', cpi)]; a2 = bl[idx(bl, r'^Ad Nunc dimittis Ant\.', cpi)]
    compline(day, ant_text(a1['t']), a1['pg'], ant_text(a2['t']), a2['pg'],
             cite_ant='; the antiphon: "Super Psalmos Dominicæ Ant. ..." (p. 253, pdf 331)')

def build_nat(date, e):
    """25 December: Christmas (pp. 252-271, pdf 330-349)"""
    day = Day(date, e); bl = nat_blocks()
    iv = idx(bl, r'^AD I VESPERAS'); im = idx(bl, r'^AD MATUTINUM', iv)
    il = idx(bl, r'^AD LAUDES', im); ip = idx(bl, r'^AD PRETIOSA', il); i1 = idx(bl, r'^AD PRIMAM', ip)
    i3 = idx(bl, r'^AD TERTIAM', i1); i6 = idx(bl, r'^AD SEXTAM', i3); i9 = idx(bl, r'^AD NONAM', i6)
    i2v = idx(bl, r'^AD II VESPERAS', i9); ic = idx(bl, r'^AD COMPLETORIUM', i2v); iend = idx(bl, r'^PER OCTAVAM NATIVITATIS', ic)
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    inv = bl[idx(bl, r'^Invitatorium', im)]
    invitatory(day, H, re.sub(r'^Invitatorium\s+', '', inv['t']), [inv['pg']])
    hi = idx(bl, r'^Hymnus$', im); he = idx(bl, r'^Glória tibi Dómine, etc\.', hi)
    hl, hp = hymn_lines(bl[hi + 1:he])
    v1h = idx(bl, r'^Glória tibi Dómine, Qui natus', iv)
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl + DOX_NAT), hp + [bl[he]['pg'], bl[v1h]['pg']],
            cite=S.cite(hp + [bl[he]['pg']]) + '; "Glória tibi Dómine, etc. ut in j Vesperis" (p. 254, pdf 332) written out from p. 253 (pdf 331)')
    noct = [idx(bl, r'^IN I NOCTURNO', im), idx(bl, r'^IN II NOCTURNO', im), idx(bl, r'^IN III NOCTURNO', im), il]
    psn = 0; les_all = []
    for nn in range(3):
        a, b = noct[nn], noct[nn + 1]
        heads = [k for k in range(a, b) if re.match(r'^Psalmus (\d+)$', bl[k]['t'])]
        if len(heads) != 3: raise SystemExit('Nocturn %d: %d psalms' % (nn + 1, len(heads)))
        for j, k in enumerate(heads):
            n = int(re.match(r'^Psalmus (\d+)$', bl[k]['t']).group(1))
            ai = idx(bl, r'^Ant\.', k + 1); at, ap, _ = cont(bl, ai)
            verses = [x['t'] for x in bl[k + 1:ai]]
            r = check_printed(n, verses)
            if r < 0.9: raise SystemExit('Ps %d printed differs from the Psalter (%.2f)' % (n, r))
            la, en, pg = prow(pkeys(n), ant_text(at), ap[0], printed=[bl[k]['pg'], bl[ai - 1]['pg']])
            c = S.cite(pg) + ('; printed in full on p. %s (pdf %d), the text from the Psalter' % (S.pnum(bl[k]['pg']), bl[k]['pg']))
            hd = '<h>In %s Nocturno</h>\n' % ['I', 'II', 'III'][nn] if j == 0 else ''
            day.add(H, hd + la, pg, cite=c, en=(hd.replace('In ', 'In ') + en))
            psn += 1
        vi = idx(bl, r'^V\.\s', heads[-1] + 1, b); vb = bl[vi]
        day.add(H, '\n'.join(vr(vb['t'])), [vb['pg']])
        if nn == 0:
            rb = bl[idx(bl, r'^¶ Tres Lectiones sequentes', vi, b)]
            day.add(H, '<n>%s</n>' % rb['t'], [rb['pg']])
        LS = lessons(bl, vi + 1, b)
        if len(LS) != 3: raise SystemExit('Nocturn %d: %d lessons' % (nn + 1, len(LS)))
        bset = BEN['n%d' % (nn + 1)] if nn < 2 else BEN['n3']
        for j, L in enumerate(LS):
            num = NUMS[nn * 3 + j]
            if nn < 2: benediction(day, H, bset[j], j)
            else:
                # the III Nocturn's benedictions are printed with the lessons (p. 263-264, pdf 341-342)
                pb = [x for x in range(vi, b) if bl[x]['t'].startswith('Jube domne benedícere')][j]
                bt = re.sub(r'^Jube domne benedícere\.\s*Benedictio\s*', '', bl[pb]['t'])
                if plainl(bt) == plainl(bset[j]):
                    benediction(day, H, bset[j], j, pages=[bl[pb]['pg'], 76],
                                cite='Brev. S.O.P. 1924, p. %s (pdf %d), as printed; the words as read by eye on p. [56] (pdf 76, fix/psalter.json)' % (S.pnum(bl[pb]['pg']), bl[pb]['pg']))
                else:     # the day prints its own benediction (Christmas, p. 264, pdf 342): the page, not the table of p. [56]
                    benediction(day, H, bt, j, pages=[bl[pb]['pg'], bl[pb + 1]['pg']], eye=False,
                                cite=S.cite([bl[pb]['pg'], bl[pb + 1]['pg']]) + '; printed for this day (the table p. [56], pdf 76, has "%s")' % bset[j])
                    day.x.append('benediction %s: the day prints "%s", the table p. [56] "%s"' % (num, bt, bset[j]))
            add_lesson(day, H, L, num)
            add_resp(day, H, L, num)
            les_all.append(L)
    # after the ninth responsory: the Genealogy, then Te Deum (p. 265, pdf 343)
    gi = idx(bl, r'^Postea sequitur: Dóminus vobíscum', noct[2]); ti = idx(bl, r'^Canticum Te Deum, p\. 9', gi)
    G = ['<h>Evangelium</h>']; gp = []
    for x in bl[gi:ti]:
        t = x['t']; gp.append(x['pg'])
        if t.startswith('Postea sequitur:'):
            m = re.match(r'^(Postea sequitur:)\s*(.*)$', t); G.append('<n>%s</n>' % m.group(1)); G += vr('V. ' + m.group(2))
        elif t.startswith('Inítium') or re.match(r'^Cap\. I', t): G.append('<r>%s</r>' % t)
        elif t.startswith('R. '): G += vr(t)
        elif G[-1].startswith('<r>') or G[-1].startswith('<n>'): G.append(t)
        else: G[-1] = G[-1][:-1] + t if re.search(r'\w-$', G[-1]) and t[:1].islower() else G[-1] + ' ' + t
    day.add(H, '\n'.join(G), gp)
    te_deum(day, H, bl[ti]['pg'])
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    fi = idx(bl, r'^¶ Finito Te Deum', ti); pv = bl[fi + 1]; dv = bl[fi + 2]
    day.add(H, '<h>Versus ante Laudes</h>\n<n>%s</n>\n' % fi_t(bl[fi]['t']) + '\n'.join(vr(pv['t'])), [bl[fi]['pg'], pv['pg']])
    m = re.match(r'^(V\. Deus in adjutórium.*?festína\.)\s*(Glória Patri\.\.\.\s*Sicut erat\.\.\.)\s*(Allelúia\.)$', dv['t'])
    day.add(H, '<h>Incipit</h>\n' + '\n'.join(vr(m.group(1))) + '\n' + m.group(2) + '\n' + m.group(3), [dv['pg']])
    ants = numbered_ants(bl, il)
    lauds_psalms(day, H, ants, '; "Psalmus Dóminus regnávit cum ceteris, pag. 11" (p. 266, pdf 344)')
    nb = bl[idx(bl, r'^Non dicatur Capitulum, neque Hymnus', il)]
    m = re.match(r'^(.*?ad Benedictus Ant\.)\s*(.*)$', nb['t'])
    # no chapter: the slot headed with what is left out, not "Capitulum" alone (Day.add answers every chapter with Deo grátias)
    day.add(H, '<h>Capitulum, Hymnus, Versus</h>\n<n>%s</n>' % m.group(1), [nb['pg']])
    benedictus(day, H, m.group(2), nb['pg'])
    oi = idx(bl, r'^Concéde, quæsumus omnípotens Deus', il); ot, op, _ = cont(bl, oi)
    oratio(day, H, ot, [bl[oi - 1]['pg'], bl[oi - 3]['pg']] + op)
    for mm in e['laudes']['memoriae']: raise SystemExit('Christmas Lauds: a memoria?')
    conclusion(day, H)
    ri = idx(bl, r'^¶ Prædicto modo dicantur Laudes', oi); re_ = idx(bl, r'^Et sic terminentur simul Missa et Laudes', ri)
    M = []
    for x in bl[ri:re_ + 1]:
        t = x['t']
        if re.match(r'^(¶|Repetita|Subjungat|Et sic)', t):
            m = re.match(r'^(Subjungat Diaconus:)\s*(.*)$', t)
            if m: M += ['<n>%s</n>' % m.group(1)] + vr('V. ' + m.group(2))
            else: M.append('<n>%s</n>' % t)
        elif t.startswith('Dóminus vobíscum'): M += vr('V. ' + t)
        elif t.startswith('Orémus'): M.append('<r>%s</r>' % t)
        else: M.append(t)
    day.add(H, '<h>Quando Missa celebratur</h>\n' + '\n'.join(M), [x['pg'] for x in bl[ri:re_ + 1]])
    # ---------------- Prime
    gs = idx(bl, r'^Secúndum Joánnem C\. I', ip); gt, gpg, _ = cont(bl, gs + 1)
    prime(day, ants[0][0], ants[0][1], pret_gospel=(bl[gs]['t'], gt, [bl[ip]['pg'], bl[gs]['pg']] + gpg))
    pv = bl[idx(bl, r'^R\. Jesu Christe\. V\. Qui natus', i1)]; pr = bl[idx(bl, r'^¶ Iste V\. dicatur quotidie ad Primam', i1)]
    # ---------------- Terce, Sext, None
    orat3 = None
    for H, a, b, an in (('Tertia', i3, i6, 1), ('Sexta', i6, i9, 2), ('Nona', i9, i2v, 4)):
        ci = idx(bl, r'^Capitulum', a, b); ct, cp, k = cont(bl, ci + 1)
        ri = idx(bl, r'^R\.\s', k, b); rt, rp, k = cont(bl, ri)
        vi = idx(bl, r'^V\.\s', k, b); vt = bl[vi]['t']
        if H == 'Tertia':
            oi = idx(bl, r'^Concéde, quæsumus', vi, b); ot, op, _ = cont(bl, oi)
            ru = bl[idx(bl, r'^¶ Hæc Oratio dicatur etiam ad Sextam', oi, b)]
            orat3 = (ot, op + [ru['pg']])
        little_hour(day, H, ants[an][0], ants[an][1], (bl[ci]['t'], ct, [bl[ci]['pg']] + cp), (rt, rp), (vt, [bl[vi]['pg']]),
                    orat3 if H == 'Tertia' else (orat3[0], orat3[1]))
    ra = bl[idx(bl, r'^¶ Ab hac die usque in crastinum Octavæ Epiphaniæ', i9)]
    # ---------------- II Vespers
    H = 'Vespera'
    opening(day, H)
    heads = [k for k in range(i2v, ic) if re.match(r'^Psalmus (\d+)$', bl[k]['t'])]
    if len(heads) != 5: raise SystemExit('II Vespers: %d psalms' % len(heads))
    for j, k in enumerate(heads):
        n = int(re.match(r'^Psalmus (\d+)$', bl[k]['t']).group(1))
        ai = idx(bl, r'^Ant\.', k + 1); at, ap, _ = cont(bl, ai)
        r = check_printed(n, [x['t'] for x in bl[k + 1:ai]])
        if r < 0.9: raise SystemExit('Ps %d printed differs from the Psalter (%.2f)' % (n, r))
        la, en, pg = prow(pkeys(n), ant_text(at), ap[0], printed=[bl[k]['pg'], bl[ai - 1]['pg']])
        c = S.cite(pg) + '; printed in full on p. %s (pdf %d), the text from the Psalter' % (S.pnum(bl[k]['pg']), bl[k]['pg'])
        day.add(H, ('<h>Psalmi</h>\n' if j == 0 else '') + la, pg, cite=c, en=(('<h>Psalms</h>\n' if j == 0 else '') + en))
    pr = bl[idx(bl, r'^¶ Prædicti Psalmi cum suis Antiphonis dicantur quotidie ad Vesperas', i2v, ic)]
    day.add(H, '<n>%s</n>' % pr['t'], [pr['pg']])
    vespers_rest(day, bl, i2v, ic, mem_stephen(bl, ic))
    # ---------------- Compline
    a1 = bl[idx(bl, r'^Super Psalmos Dominicæ Ant\.', ic)]; a2 = bl[idx(bl, r'^Ad Nunc dimittis Ant\.', ic)]
    r3 = bl[idx(bl, r'^¶ Prædictæ Antiphonæ et Psalmi dicantur quotidie in Completorio', ic)]
    compline(day, ant_text(a1['t']), a1['pg'], ant_text(a2['t']), a2['pg'],
             cite_ant='; the antiphons p. 271 (pdf 349): "%s"' % r3['t'])
    return day

def fi_t(t):
    return re.sub(r'di catur', 'dicatur', t)

def vespers_rest(day, bl, a, b, memoriae):
    """chapter, hymn, versicle, Magnificat, prayer of the II Vespers printed between blocks a and b; then the Memoriae"""
    H = 'Vespera'
    ci = idx(bl, r'^Capitulum', a, b); ct, cp, k = cont(bl, ci + 1)
    day.add(H, cap_text(bl[ci]['t'], ct), [bl[ci]['pg']] + cp)
    hi = idx(bl, r'^Hymnus$', k, b); he = idx(bl, r'^Amen\.?$', hi, b)
    hl, hp = hymn_lines(bl[hi + 1:he + 1])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vi = idx(bl, r'^V\.\s', he, b)
    day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    mi = idx(bl, r'^Ad Magnificat Ant\.', vi, b); mt, mp, k = cont(bl, mi)
    magnificat(day, H, ant_text(mt), mp[0])
    oi = idx(bl, r'^Oratio$', k, b); ot, op, _ = cont(bl, oi + 1)
    oratio(day, H, ot, [bl[oi]['pg']] + op)
    for m in memoriae: memoria(day, H, *m)
    conclusion(day, H)

def mem_stephen(bl, after):
    """the Memoria of St Stephen at the II Vespers of Christmas: "IN I VESPERIS Ad Memoriam Ant. ..." (p. 271, pdf 349)"""
    i = idx(bl, r'^Ad Memoriam Ant\. Tu principátum', after); at, ap, _ = cont(bl, i)
    vi = idx(bl, r'^V\. Glória et honóre', i)
    oi = idx(bl, r'^Da nobis, quæsumus Dómine, imitári', vi); ot, op, _ = cont(bl, oi)
    return [('S. Stephani Protomartyris', ant_text(at), bl[vi]['t'], ot, ap + [bl[vi]['pg']] + op)]


# ------------------------------------------------------------------ the feasts within the octave (26-28 Dec.)
COMMUNE = {'mart': ('Commune unius Martyris (Pontificis)', 'commune_unius_martyris_pontificis', 43, [[1, 2, 3], [4, 5, 8], [10, 14, 20]]),
           'apost': ('Commune Apostolorum et Evangelistarum', 'commune_apostolorum_et_evangelistarum', 31, [[18, 33, 44], [46, 60, 63], [74, 96, 98]])}

def commune_verses(unit, n, label='mat.psalm'):
    """the verses of psalm n as printed in a Commune unit (labels: no page per block), for the check against the Psalter"""
    x = src24.unit('labels_1924_commune', unit); out = []; on = False
    for lab, t in x['bl']:
        if re.match(r'^Psalmus %d$' % n, t.strip()): on = True; continue
        if on and lab == label: out.append(t)
        elif on and out: break
    return out

def nat_vesp_psalms(day):
    """"Psalmi et Antiphonæ de Nativitate, pag. 268": the II Vespers of Christmas (pp. 268-270, pdf 346-348)"""
    bl = nat_blocks(); H = 'Vespera'
    i2v = idx(bl, r'^AD II VESPERAS'); ic = idx(bl, r'^AD COMPLETORIUM', i2v)
    heads = [k for k in range(i2v, ic) if re.match(r'^Psalmus (\d+)$', bl[k]['t'])]
    for j, k in enumerate(heads):
        n = int(re.match(r'^Psalmus (\d+)$', bl[k]['t']).group(1))
        ai = idx(bl, r'^Ant\.', k + 1); at, ap, _ = cont(bl, ai)
        la, en, pg = prow(pkeys(n), ant_text(at), ap[0], printed=[bl[k]['pg'], bl[ai - 1]['pg']])
        c = S.cite(pg) + '; printed in full on p. %s (pdf %d), the text from the Psalter' % (S.pnum(bl[k]['pg']), bl[k]['pg'])
        day.add(H, ('<h>Psalmi</h>\n' if j == 0 else '') + la, pg, cite=c, en=(('<h>Psalms</h>\n' if j == 0 else '') + en))

def nat_compline(day, resp_rub=None):
    bl = nat_blocks(); ic = idx(bl, r'^AD COMPLETORIUM', idx(bl, r'^AD II VESPERAS'))
    a1 = bl[idx(bl, r'^Super Psalmos Dominicæ Ant\.', ic)]; a2 = bl[idx(bl, r'^Ad Nunc dimittis Ant\.', ic)]
    r3 = bl[idx(bl, r'^¶ Prædictæ Antiphonæ et Psalmi dicantur quotidie in Completorio', ic)]
    compline(day, ant_text(a1['t']), a1['pg'], ant_text(a2['t']), a2['pg'], cite_ant='; the antiphons p. 271 (pdf 349): "%s"' % r3['t'], resp_rub=resp_rub)

def piece_after(bl, pat, a, b):
    """(text, pages) of the piece whose block matches pat between a and b (with its continuation)"""
    i = idx(bl, pat, a, b)
    if i is None: return None
    t, pg, _ = cont(bl, i)
    return t, pg, i

def memoria_printed(bl, a, b, title):
    """a Memoria printed as 'Ant. ...' 'V. ...' 'Oratio' '...' from block a -> args for memoria()"""
    ai = idx(bl, r'^(Ad Memoriam )?Ant\.', a, b); at, ap, k = cont(bl, ai)
    vi = idx(bl, r'^V\.?\s', k, b); vt = bl[vi]['t']
    if ' R. ' not in vt and bl[vi + 1]['t'].startswith('R. '): vt += ' ' + bl[vi + 1]['t']
    oi = idx(bl, r'^Oratio$', vi, b); ot, op, _ = cont(bl, oi + 1)
    return (title, ant_text(at), vt, ot, ap + [bl[vi]['pg'], bl[oi]['pg']] + op)

MEM_T = {'Nativitate': 'de Nativitate Domini', 'S. Stephano': 'de S. Stephano', 'S. Joanne': 'de S. Joanne', 'SS. Innocentibus': 'de SS. Innocentibus', 'B. Maria V': 'de B. Maria V.'}
def memoriae_list(bl, a, b):
    """every "Memoria de ...:" printed between blocks a and b, in order"""
    out = []
    for k in range(a, b):
        m = re.match(r'^Memoria de (.*?)[.:]?$', bl[k]['t'])
        if m: out.append(memoria_printed(bl, k, min(b + 4, len(bl)), MEM_T.get(m.group(1), 'de ' + m.group(1))))
    return out

def build_feast(date, e, a_pat, b_pat, comm, mem_next):
    """a feast with its whole Office printed in the Proper of Time within the octave of Christmas (26-28 Dec.)"""
    day = Day(date, e); bl = S.blocks(349, 380)
    a = idx(bl, a_pat); b = idx(bl, b_pat, a + 1)
    im = idx(bl, r'^AD MATUTINUM', a, b); il = idx(bl, r'^AD LAUDES', im, b)
    i3 = idx(bl, r'^AD TERTIAM', il, b); i6 = idx(bl, r'^AD SEXTAM', i3, b); i9 = idx(bl, r'^AD NONAM', i6, b)
    i2v = idx(bl, r'^AD II VESPERAS', i9, b)
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    inv = bl[idx(bl, r'^Invitatorium', im, b)]
    invitatory(day, H, re.sub(r'^Invitatorium\s+', '', inv['t']), [inv['pg']])
    hi = idx(bl, r'^Hymnus$', im, b); he = idx(bl, r'^Amen\.?$', hi, b)
    hl, hp = hymn_lines(bl[hi + 1:he + 1])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    noct = [idx(bl, r'^IN I NOCTURNO', im, b), idx(bl, r'^IN II NOCTURNO', im, b), idx(bl, r'^IN III NOCTURNO', im, b), il]
    cname, cunit, cpage, cps = COMMUNE[comm]
    for nn in range(3):
        x, y = noct[nn], noct[nn + 1]
        ants = []; k = x + 1
        while len(ants) < 3:
            ai = idx(bl, r'^Ant\.', k, y); at, ap, k = cont(bl, ai)
            m = re.search(r'\s*Psalmi de Communi .*$', at)
            if m: ref = at[m.start():].strip(); at = at[:m.start()]
            ants.append((ant_text(at), ap))
        heads = [q for q in range(x, y) if re.match(r'^Psalmus (\d+|I)$', bl[q]['t'])]
        if heads and len(heads) != 3: raise SystemExit('%s nocturn %d: %d psalms printed' % (date, nn + 1, len(heads)))
        for j, (at, ap) in enumerate(ants):
            if heads:      # the psalms printed in full in the Proper, each followed by its antiphon
                q = heads[j]; n = int(re.sub(r'^I$', '1', re.match(r'^Psalmus (\d+|I)$', bl[q]['t']).group(1)))
                q2 = idx(bl, r'^Ant\.', q + 1, y)
                r = check_printed(n, [z['t'] for z in bl[q + 1:q2]])
                if r < 0.9: raise SystemExit('Ps %d printed differs from the Psalter (%.2f)' % (n, r))
                la, en, pg = prow(pkeys(n), at, ap[0], printed=[bl[q]['pg'], bl[q2 - 1]['pg']])
                c = S.cite(pg) + '; printed in full on p. %s (pdf %d), the text from the Psalter' % (S.pnum(bl[q]['pg']), bl[q]['pg'])
            else:
                n = cps[nn][j]
                r = check_printed(n, commune_verses(cunit, n))
                if r < 0.9: raise SystemExit('Ps %d of the %s differs from the Psalter (%.2f)' % (n, cname, r))
                la, en, pg = prow(pkeys(n), at, ap[0])
                c = S.cite(pg) + '; the psalm of the %s, p. %d* (pdf %d) ff., as the Proper directs ("Psalmi de Communi ..., pag. %d* et sequentibus", p. %s), the text from the Psalter' % (cname, cpage, 1900 + cpage, cpage, S.pnum(ants[0][1][0]))
            hd = '<h>In %s Nocturno</h>\n' % ['I', 'II', 'III'][nn] if j == 0 else ''
            day.add(H, hd + la, pg + ap, cite=c, en=hd + en)
        vi = idx(bl, r'^V\.\s', k, y); vb = bl[vi]
        day.add(H, '\n'.join(vr(vb['t'])), [vb['pg']])
        LS = lessons(bl, vi + 1, y)
        if len(LS) != 3: raise SystemExit('%s nocturn %d: %d lessons' % (date, nn + 1, len(LS)))
        bset = BEN['n%d' % (nn + 1)] if nn < 2 else BEN['n3']
        for j, L in enumerate(LS):
            num = NUMS[nn * 3 + j]
            benediction(day, H, bset[j], j)
            add_lesson(day, H, L, num)
            add_resp(day, H, L, num)
    nt = idx(bl, r'^Non dicatur Canticum Te Deum', noct[2], il)
    if nt is not None and not (re.search(r'nisi Dominica fuerit', bl[nt]['t']) and datetime.date.fromisoformat(date).weekday() == 6):
        rr = re.sub(r'\s+V\.\s.*$', '', LS[-1]['resp'])
        rr = re.sub(r'^R\.\s*[ijvx]+\.\s*', '', rr)
        day.add(H, '<n>%s</n>\n<r>℟.</r> %s' % (bl[nt]['t'], rr), [bl[nt]['pg']] + LS[-1]['rpg'],
                cite=S.cite([bl[nt]['pg']] + LS[-1]['rpg']) + '; the ninth responsory said again to its verse, as the rubric directs (the engine agrees: js/orank.js teDeum(), audit Q4)')
        if e['teDeum']: raise SystemExit('%s: the page says no Te Deum, the engine gives it' % date)
    else:
        te_deum(day, H)
        day.k[day.h[H][-1][0]] += '; said in the solemn octaves (Rubr. gen. § XXVI n. 2, p. [30]: "Canticum Te Deum semper dicitur"; the engine)'
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    va = idx(bl, r'^Ante Laudes V\.', noct[2], il + 1)
    ante = (bl[va]['t'], bl[va]['pg']) if va is not None else LS[-1].get('ante')
    if ante:
        day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', ante[0]))), [ante[1]])
    else:
        day.missing(H, 'Versus ante Laudes', 'not printed for this day', S.cite([bl[il]['pg']], machine=False))
        day.question(H, 'Versus ante Laudes', 'The Proper prints no "Ante Laudes V." for this feast (St John\'s and Christmas have one). Is the '
                     'versicle of the %s ("Ante Laudes V. Ora pro nobis beáte N. R. Ut digni efficiámur promissiónibus Christi.", with N. '
                     'the Saint\'s name) to be said, or another?' % cname, S.cite([bl[il]['pg']], machine=False))
    opening(day, H)
    ants = numbered_ants(bl, il, end=idx(bl, r'^Capitulum', il, i3))
    lauds_psalms(day, H, ants, '; "Psalmus Dóminus regnávit cum ceteris, pag. 11" (p. %s)' % S.pnum(ants[0][1]))
    ci = idx(bl, r'^Capitulum', il, i3); ct, cp, k = cont(bl, ci + 1)
    lauds_cap = (bl[ci]['t'], ct, [bl[ci]['pg']] + cp)
    day.add(H, cap_text(*lauds_cap[:2]), lauds_cap[2])
    hi = idx(bl, r'^Hymnus$', k, i3); he = idx(bl, r'^Amen\.?$', hi, i3)
    hl, hp = hymn_lines(bl[hi + 1:he + 1])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vi = idx(bl, r'^V\.\s', he, i3); day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    bt, bp, bi = piece_after(bl, r'^Ad Benedictus Ant', vi, i3)
    benedictus(day, H, ant_text(bt), bp[0])
    oi = idx(bl, r'^Oratio$', bi, i3); ot, op, k = cont(bl, oi + 1)
    feast_or = (ot, [bl[oi]['pg']] + op)
    oratio(day, H, ot, feast_or[1])
    mi = idx(bl, r'^(Memoria de Nativitate|Mem\. de Nativit)', k, i3)
    if len(e['laudes']['memoriae']) != 1 or e['laudes']['memoriae'][0]['key'] != 'Dec25_3' or mi is None:
        raise SystemExit('%s Lauds: memoriae %s / printed %s' % (date, e['laudes']['memoriae'], mi))
    memoria(day, H, *memoria_printed(bl, mi, i3, 'de Nativitate Domini'))
    conclusion(day, H)
    # ---------------- Prime
    prime(day, ants[0][0], ants[0][1])
    # ---------------- Terce, Sext, None
    for H, x, y, an in (('Tertia', i3, i6, 1), ('Sexta', i6, i9, 2), ('Nona', i9, i2v, 4)):
        ci = idx(bl, r'^Capitulum', x, y)
        if re.search(r'ut in Laudibus\.?$', bl[ci]['t']):
            cap = (lauds_cap[0], lauds_cap[1], lauds_cap[2] + [bl[ci]['pg']]); k = ci + 1
        else:
            ct, cp, k = cont(bl, ci + 1); cap = (bl[ci]['t'], ct, [bl[ci]['pg']] + cp)
        ri = idx(bl, r'^R\.\s', k, y); rt, rp, k = cont(bl, ri)
        vi = idx(bl, r'^V\.\s', k, y)
        o2 = idx(bl, r'^Oratio', vi, y)
        orr = (feast_or[0], feast_or[1] + ([bl[o2]['pg']] if o2 is not None else []))
        little_hour(day, H, ants[an][0], ants[an][1], cap, (rt, rp), (bl[vi]['t'], [bl[vi]['pg']]), orr)
        if o2 is None: day.k[day.h[H][-2][0]] += '; the prayer of Lauds (Rubr. gen. § XII n. 6, p. [23]: "Ad Tertiam, Sextam et Nonam Capitulum, Responsorium breve et Oratio sumuntur ex Proprio")'
    # ---------------- II Vespers
    H = 'Vespera'
    opening(day, H)
    pr = bl[idx(bl, r'^Psalmi et Antiphonæ de Nativitate, pag\. 268', i2v, b)]
    nat_vesp_psalms(day)
    day.k[day.h[H][1][0]] += '; "%s" (p. %s, pdf %d)' % (pr['t'], S.pnum(pr['pg']), pr['pg'])
    ci = idx(bl, r'^Capitulum', i2v, b)
    if re.search(r'ut in Laudibus\.?$', bl[ci]['t']): day.add(H, cap_text(*lauds_cap[:2]), lauds_cap[2] + [bl[ci]['pg']]); k = ci + 1
    else:
        ct, cp, k = cont(bl, ci + 1); day.add(H, cap_text(bl[ci]['t'], ct), [bl[ci]['pg']] + cp)
    hi = idx(bl, r'^Hymnus$', k, b); he = idx(bl, r'^Amen\.?$', hi, b)
    hl, hp = hymn_lines(bl[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vi = idx(bl, r'^V\.\s', he, b); day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    mt, mp, mi = piece_after(bl, r'^Ad Magnificat Ant\.', vi, b)
    magnificat(day, H, ant_text(mt), mp[0])
    oi = idx(bl, r'^Oratio', mi, b + 3)
    if re.search(r'ut ad Tertiam\.?$', bl[oi]['t']):
        oratio(day, H, feast_or[0], feast_or[1] + [bl[oi]['pg']]); k = oi + 1
    else:
        ot, op, k = cont(bl, oi + 1)
        oratio(day, H, ot, [bl[oi]['pg']] + op)
    rub = bl[idx(bl, r'^Et fi\w* Mem', k, b + 3)]
    want = [m['key'] for m in e['vesperae']['memoriae']]
    if want[-1] != 'Dec25_3' or len(want) != 2: raise SystemExit('%s Vespers memoriae %s' % (date, want))
    nx = idx(bl, r'^IN I VESPERIS', k)
    m1 = memoria_printed(bl, nx, nx + 12, mem_next)
    mn = idx(bl, r'^(Memoria de Nativitate|Mem\. de Nativit)', nx)
    m2 = memoria_printed(bl, mn, mn + 8, 'de Nativitate Domini')
    for m in (m1, m2):
        memoria(day, H, *m)
    day.k[day.h[H][-2][0]] += '; "%s" (p. %s, pdf %d)' % (rub['t'], S.pnum(rub['pg']), rub['pg'])
    conclusion(day, H)
    ri = idx(bl, r'^R\. In manus tuas dicatur cum duplici', k, b + 6)
    nat_compline(day, (bl[ri]['t'], bl[ri]['pg']) if ri is not None else None)
    return day


# ------------------------------------------------------------------ St Thomas of Canterbury, 29 Dec. (pp. 302-306, pdf 380-384)
CUM = 'commune_unius_martyris_pontificis'
def cpiece(unit, pat, after=None):
    """a piece of a Commune unit (labels: the text as machine-read, eye answers applied)"""
    x = src24.unit('labels_1924_commune', unit); on = after is None
    for lab, t in x['bl']:
        if not on and re.search(after, t): on = True; continue
        if on and re.search(pat, t): return re.sub(r'\s+', ' ', t).strip()
    raise SystemExit('Commune %s: %s not found' % (unit, pat))

def ccite(pg, what='Commune unius Martyris (Pontificis)', extra=''):
    return 'Brev. S.O.P. 1924, %s, p. %d* (pdf %d; the page found on the page image, the words as machine-read)%s' % (what, pg - 1900, pg, extra) + MACH

def build_thomas(date, e):
    day = Day(date, e); bl = S.blocks(374, 388); BS = S.blocks(349, 356)
    a = idx(bl, r'^Die 29 Decembris S\. THOMÆ'); b = idx(bl, r'^Die 30 Decembris', a)
    rub = bl[idx(bl, r'^¶ Ad omnes Horas, præterquam ad Vesperas', a, b)]
    RUB = '; "%s" (p. %s, pdf %d)' % (rub['t'], S.pnum(rub['pg']), rub['pg'])
    noct = [idx(bl, r'^IN I NOCTURNO', a, b), idx(bl, r'^IN II NOCTURNO', a, b), idx(bl, r'^IN III NOCTURNO', a, b), idx(bl, r'^AD LAUDES', a, b)]
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    it = re.sub(r'^Invitatorium\s+', '', cpiece(CUM, r'^Invitatorium Regem sempitérnum'))
    invitatory(day, H, it, [1943], cite=ccite(1943) + '; Psalmus 94, p. 56 (pdf 134)' + RUB)
    hi = idx(BS, r'^Hymnus$', idx(BS, r'^AD MATUTINUM')); he = idx(BS, r'^Amen\.?$', hi)
    hl, hp = hymn_lines(BS[hi + 1:he + 1])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp, cite=S.cite(hp) + '; the Commune\'s hymn ("Hymnus Deus tuórum militum, ut in j Vesperis", p. 43*, pdf 1943) as printed with the strophe Glória tibi Dómine on St Stephen\'s day')
    fw = ['f2', 'f3', 'f4', 'f5', 'f6', 'sab', 'dom'][datetime.date.fromisoformat(date).weekday()]          # the feria on which 29 December falls (2026: Feria III)
    if fw == 'dom': raise SystemExit('29 December on a Sunday: not built')
    FM = A.section_psalms(SEC[('f3', 'mat')], 'pa') if fw == 'f3' else None
    if FM is not None and len(FM) != 9: raise SystemExit('Feria III Matins: %d psalms' % len(FM))
    if FM is None:
        import sancti24
        FN_ = sancti24.feria_noct(fw); FM = [x for pss, _ in FN_ for x in pss]
    VV = FIXP['versus']['2']['v'] if fw == 'f3' else [A.vr(v_['l'][0]) for _, v_ in FN_]
    for nn in range(3):
        for j in range(3):
            k, at, apg = FM[nn * 3 + j]
            la, en, pg = A.psalm_rows(k, at, apg)[:3]
            hd = '<h>In %s Nocturno</h>\n' % ['I', 'II', 'III'][nn] if j == 0 else ''
            day.add(H, hd + la, pg, cite=S.cite(pg) + ('; Antiphons, Psalms and Versicles of Feria %s' % ('III (Psalter pp. 92-97, pdf 170-175)' if fw == 'f3' else dict(f2='II', f4='IV', f5='V', f6='VI', sab='VII (Sabbato)')[fw]) + RUB if nn == 0 and j == 0 else ''), en=hd + en)
        v = VV[nn]
        if fw != 'f3': day.add(H, '\n'.join(v), FN_[nn][1]['pg'])
        else: day.add(H, '<r>℣.</r> %s\n<r>℟.</r> %s' % (v[0], v[1]), [], eye=True,
                cite='Brev. S.O.P. 1924, Psalter, Feria III ad Matutinum (pdf 170-175), the versicle of the %s Nocturn "in Festis novem Lectionum", read by eye (fix/psalter.json)' % ['I', 'II', 'III'][nn])
        LS = lessons(bl, noct[nn] + 1, noct[nn + 1])
        if len(LS) != 3: raise SystemExit('%s nocturn %d: %d lessons' % (date, nn + 1, len(LS)))
        bset = BEN['n%d' % (nn + 1)] if nn < 2 else BEN['n3']
        for j, L in enumerate(LS):
            num = NUMS[nn * 3 + j]
            benediction(day, H, bset[j], j)
            add_lesson(day, H, L, num)
            if nn == 0:
                if L['resp']: raise SystemExit('a responsory printed after lesson %s' % num)
                if j == 0:
                    rr = LS[0].get('rr_rub')
                    if not rr: raise SystemExit('29 Dec: the rubric on the responsories of the I Nocturn not found')
                    RS = A.responsories(S.blocks(374, 377))
                    rnum = {0: ['j', 'ij', 'iij'], 3: ['j', 'ij', 'iij'], 1: ['iv', 'v', 'vj'], 4: ['iv', 'v', 'vj'], 2: ['vij', 'viij', 'ix'], 5: ['vij', 'viij', 'ix']}[datetime.date.fromisoformat(date).weekday()]
                rt, rp = RS[rnum[j]]
                day.add(H, '<h>Responsorium %s</h>\n' % num + '\n'.join(resp_lines(rt)), rp,
                        cite=S.cite(rp) + '; R. %s of the Sunday within the Octave: "%s" (p. 303, pdf 381), by Rubr. gen. § IX n. 1 (pp. [20]-[21]): Mon./Thu. the first three, Tue./Fri. the middle three, Wed./Sat. the last three' % (rnum[j], rr))
            else: add_resp(day, H, L, num)
            if nn == 2 and j == 2: ante = L.get('ante')
    te_deum(day, H)
    day.k[day.h[H][-1][0]] += '; said in the solemn octaves (Rubr. gen. § XXVI n. 2, p. [30]; the engine)'
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    va = idx(bl, r'^Ante Laudes V\.', noct[2], noct[3] + 1)
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', bl[va]['t']))), [bl[va]['pg']])
    opening(day, H)
    for n, (k, at, apg) in enumerate(A.section_psalms(SEC[(fw, 'laud1')], 'pa')):
        la, en, pg = prow([k], at, apg)
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en),
                cite=S.cite(pg) + ('; Feria %s ad Laudes I%s; Rubr.' % (dict(f2='II', f3='III', f4='IV', f5='V', f6='VI', sab='VII (Sabbato)')[fw], ' (Psalter pp. 98-100, pdf 176-178)' if fw == 'f3' else '') + ' gen. § XII n. 6 (p. [22]-[23])' + RUB if n == 0 else ''))
    ct = cpiece(CUM, r'^Beátus vir, qui suffert', after=r'Volo Pater ut ubi')
    day.add(H, cap_text('Jac. I', ct), [], cite=ccite(1950))
    li = idx(BS, r'^AD LAUDES'); hi = idx(BS, r'^Hymnus$', li); he = idx(BS, r'^Amen\.?$', hi)
    hl, hp = hymn_lines(BS[hi + 1:he + 1])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp, cite=S.cite(hp) + '; the Commune\'s hymn (Martyr Dei, p. 50*, pdf 1950) as printed with the strophe Glória tibi Dómine on St Stephen\'s day')
    day.add(H, '\n'.join(vr(cpiece(CUM, r'^V\. Coróna áurea super caput ejus', after=r'Volo Pater ut ubi'))), [], cite=ccite(1950))
    benedictus(day, H, ant_text(cpiece(CUM, r'^Ad Benedictus Ant\. Qui vult')), None)
    day.k[day.h[H][-1][0]] = S.cite(PS[next(k for k, r in PS.items() if r['head'].startswith('Canticum Zachari'))]['pages'] + [80]) + '; the antiphon: ' + ccite(1950)
    oi = idx(bl, r'^Deus, pro cujus Ecclésia gloriósus', a, b); ot, op, _ = cont(bl, oi)
    T_OR = (ot, op)
    oratio(day, H, ot, op, cite=S.cite(op) + '; the prayer of the feast (printed at its I Vespers)')
    ms = memoriae_list(S.blocks(378, 379), 0, len(S.blocks(378, 379)))
    want = e['laudes']['memoriae']
    if len(ms) != len(want): raise SystemExit('Lauds memoriae %d printed, %d engine' % (len(ms), len(want)))
    lr = bl[idx(bl, r'^Memoriæ fiant Octavarum ut in Officio Dominicæ', noct[3])]
    for m in ms: memoria(day, H, *m)
    day.k[day.h[H][-len(ms)][0]] += '; "%s" (p. %s, pdf %d)' % (lr['t'], S.pnum(lr['pg']), lr['pg'])
    conclusion(day, H)
    # ---------------- Prime, Terce, Sext, None (the feria's psalms; the Commune's chapters; the RR. with Allelúia as printed on St Stephen's day)
    prime(day, None, None, feria=fw)
    st = {}
    for H, pat in (('Tertia', r'^AD TERTIAM'), ('Sexta', r'^AD SEXTAM'), ('Nona', r'^AD NONAM')):
        x = idx(BS, pat); ri = idx(BS, r'^R\.\s', x); rt, rp, k = cont(BS, ri); vi = idx(BS, r'^V\.\s', k)
        st[H] = ((rt, rp), (BS[vi]['t'], [BS[vi]['pg']]))
    caps = {'Tertia': ('Jac. I', ct, 1950), 'Sexta': ('Sap. 10', cpiece(CUM, r'^Custodívit illum Dóminus'), 1951),
            'Nona': ('Eccli. 4', cpiece(CUM, r'^Pro justítia agonizáre'), 1951)}
    for H in ('Tertia', 'Sexta', 'Nona'):
        cr = cpiece(CUM, {'Tertia': r'^R\. Glória et honóre \*', 'Sexta': r'^R\. Posuísti Dómine \*', 'Nona': r'^R\. Magna est glória ejus \*'}[H])
        little_hour(day, H, None, None, (caps[H][0], caps[H][1], []), st[H][0], st[H][1], T_OR, feria=fw,
                    resp_cite='; the Commune\'s responsory (p. 51*, pdf 1951: "%s") said "cum Allelúia" in the solemn octaves (p. 267, pdf 345; Rubr. gen. § XXVI n. 2), in the form printed for it on St Stephen\'s day' % cr)
        ci = [i for i, r in enumerate(day.h[H]) if day.b[r[0]].startswith('<h>Capitulum')][-1]
        day.k[day.h[H][ci][0]] = ccite(caps[H][2])
    # ---------------- II Vespers
    H = 'Vespera'
    opening(day, H)
    nat_vesp_psalms(day)
    vr_ = bl[idx(bl, r'^Psalmi et Antiphonæ super Psalmos de Nativitate', noct[3], b)]
    day.k[day.h[H][1][0]] += '; "%s" (p. %s, pdf %d)' % (vr_['t'], S.pnum(vr_['pg']), vr_['pg'])
    day.add(H, cap_text('Jac. I', cpiece(CUM, r'^Beátus vir, qui suffert')), [], cite=ccite(1942, extra=' (II Vespers: "Capitulum, Hymnus et V. ut in j Vesperis pag. 42*", p. 53*, pdf 1953)'))
    x = idx(BS, r'^AD II VESPERAS'); hi = idx(BS, r'^Hymnus$', x); he = idx(BS, r'^Amen\.?$', hi)
    hl, hp = hymn_lines(BS[hi + 1:he + 1])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp, cite=S.cite(hp) + '; the Commune\'s hymn (p. 42*, pdf 1942) as printed with the strophe Glória tibi Dómine on St Stephen\'s day')
    day.add(H, '\n'.join(vr(cpiece(CUM, r'^V\. Glória et honóre coronásti eum Dómine\. R\.'))), [], cite=ccite(1942))
    mg = cpiece('commune_unius_martyris_non_pontificis', r'^Ad Magnificat Ant\. Iste est qui pro lege')
    magnificat(day, H, ant_text(mg), None)
    day.k[day.h[H][-1][0]] = S.cite([125, 80]) + '; the antiphon: ' + ccite(1953)
    oratio(day, H, T_OR[0], T_OR[1], cite=S.cite(T_OR[1]) + '; the prayer of the feast')
    ms = memoriae_list(bl, noct[3], b)
    if len(ms) != len(e['vesperae']['memoriae']): raise SystemExit('Vespers memoriae %d printed, %d engine' % (len(ms), len(e['vesperae']['memoriae'])))
    for m in ms: memoria(day, H, *m)
    conclusion(day, H)
    nat_compline(day)
    return day


# ------------------------------------------------------------------ the Sunday within the Octave, kept on 30 Dec. (pp. 296-302, pdf 374-380)
def nat_noct_psalms(day, H, nn, cite_extra=''):
    """the antiphons, psalms and versicle of Nocturn nn of Christmas (pp. 254-263, pdf 332-341)"""
    bl = nat_blocks(); im = idx(bl, r'^AD MATUTINUM', idx(bl, r'^AD I VESPERAS'))
    noct = [idx(bl, r'^IN I NOCTURNO', im), idx(bl, r'^IN II NOCTURNO', im), idx(bl, r'^IN III NOCTURNO', im), idx(bl, r'^AD LAUDES', im)]
    a, b = noct[nn], noct[nn + 1]
    heads = [k for k in range(a, b) if re.match(r'^Psalmus (\d+)$', bl[k]['t'])]
    for j, k in enumerate(heads):
        n = int(re.match(r'^Psalmus (\d+)$', bl[k]['t']).group(1))
        ai = idx(bl, r'^Ant\.', k + 1); at, ap, _ = cont(bl, ai)
        la, en, pg = prow(pkeys(n), ant_text(at), ap[0], printed=[bl[k]['pg'], bl[ai - 1]['pg']])
        c = S.cite(pg) + '; printed in full on p. %s (pdf %d), the text from the Psalter' % (S.pnum(bl[k]['pg']), bl[k]['pg']) + (cite_extra if j == 0 else '')
        hd = '<h>In %s Nocturno</h>\n' % ['I', 'II', 'III'][nn] if j == 0 else ''
        day.add(H, hd + la, pg, cite=c, en=hd + en)
    vb = bl[idx(bl, r'^V\.\s', heads[-1] + 1, b)]
    day.add(H, '\n'.join(vr(vb['t'])), [vb['pg']])

def build_sunday_oct(date, e):
    day = Day(date, e); bl = S.blocks(374, 380); NB = nat_blocks()
    a = idx(bl, r'^INFRA OCTAVAM NATIVITATIS DOMINI'); b = idx(bl, r'^Die 29 Decembris S\. THOMÆ', a)
    tr = bl[idx(bl, r'^Si Dominica venerit die 25', a)]
    TR = '; "%s" (p. %s, pdf %d)' % (tr['t'], S.pnum(tr['pg']), tr['pg'])
    im = idx(bl, r'^AD MATUTINUM', a); il = idx(bl, r'^AD LAUDES', im)
    noct = [idx(bl, r'^IN I NOCTURNO', im), idx(bl, r'^IN II NOCTURNO', im), idx(bl, r'^IN III NOCTURNO', im), il]
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    r13 = bl[idx(bl, r'^Invitatorium Christus natus est nobis, Hymnus', im)]
    R13 = '; "%s" (p. %s, pdf %d)' % (r13['t'], S.pnum(r13['pg']), r13['pg'])
    inv = NB[idx(NB, r'^Invitatorium Christus natus')]
    invitatory(day, H, re.sub(r'^Invitatorium\s+', '', inv['t']), [inv['pg'], r13['pg']], cite=S.cite([inv['pg'], 134]) + R13 + TR)
    hi = idx(NB, r'^Hymnus$', idx(NB, r'^AD MATUTINUM', idx(NB, r'^AD I VESPERAS'))); he = idx(NB, r'^Glória tibi Dómine, etc\.', hi)
    hl, hp = hymn_lines(NB[hi + 1:he])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl + DOX_NAT), hp + [NB[he]['pg'], 331],
            cite=S.cite(hp + [NB[he]['pg']]) + '; "Glória tibi Dómine, etc. ut in j Vesperis" (p. 254, pdf 332) written out from p. 253 (pdf 331)')
    # the lessons of the I Nocturn: j and ij "de Scriptura diei currentis" (30 Dec., p. 307, pdf 385), iij as printed for 30 Dec. (p. 297)
    D30 = S.blocks(384, 386)
    d30 = idx(D30, r'^Die 30 Decembris'); d30e = idx(D30, r'^Extra Dominicam iij Lectio', d30)
    L30 = lessons(D30, d30, d30e)
    if len(L30) != 2: raise SystemExit('30 Dec: %d lessons of the Scripture' % len(L30))
    r15 = bl[idx(bl, r'^Lectiones de Scriptura diei currentis', noct[0])]; r21 = bl[idx(bl, r'^Si die 30 Decembris fiat Officium Dominicæ', noct[0])]
    RS = A.responsories(bl[noct[0]:noct[1]])
    L3 = lessons(bl, idx(bl, r'^Lectio iij', r21['pg'] and noct[0]), noct[1])
    for nn in range(3):
        nat_noct_psalms(day, H, nn, R13 if nn == 0 else '')
        bset = BEN['n%d' % (nn + 1)] if nn < 2 else BEN['n3']
        LS = lessons(bl, noct[nn] + 1, noct[nn + 1]) if nn else [L30[0], L30[1], L3[-1]]
        if len(LS) != 3: raise SystemExit('%s nocturn %d: %d lessons' % (date, nn + 1, len(LS)))
        for j, L in enumerate(LS):
            num = NUMS[nn * 3 + j]
            benediction(day, H, bset[j], j)
            if nn == 0 and j < 2:
                add_lesson(day, H, L, num, '; "%s" (p. %s, pdf %d)' % (r15['t'], S.pnum(r15['pg']), r15['pg']))
                rt, rp = RS[num]
                day.add(H, '<h>Responsorium %s</h>\n' % num + '\n'.join(resp_lines(rt)), rp)
            else:
                add_lesson(day, H, L, num, ('; "%s" (p. %s, pdf %d)' % (r21['t'], S.pnum(r21['pg']), r21['pg'])) if nn == 0 else '')
                add_resp(day, H, L, num)
            ante = L.get('ante')
    te_deum(day, H)
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    va = idx(bl, r'^Ante Laudes V\.', noct[2], il + 1)
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', bl[va]['t']))), [bl[va]['pg']])
    opening(day, H)
    i3 = idx(bl, r'^AD TERTIAM', il); i6 = idx(bl, r'^AD SEXTAM', i3); i9 = idx(bl, r'^AD NONAM', i6); iv = idx(bl, r'^AD VESPERAS', i9)
    ants = numbered_ants(bl, il, end=idx(bl, r'^Capitulum', il))
    lauds_psalms(day, H, ants, '; "Psalmus Dóminus regnávit cum ceteris" (p. 299, pdf 377)')
    ci = idx(bl, r'^Capitulum', il); ct, cp, k = cont(bl, ci + 1)
    day.add(H, cap_text(bl[ci]['t'], ct), [bl[ci]['pg']] + cp)
    hi = idx(bl, r'^Hymnus$', k); he = idx(bl, r'^Amen\.?$', hi)
    hl, hp = hymn_lines(bl[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vi = idx(bl, r'^V\.\s', he); day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    bt, bp, bi = piece_after(bl, r'^Ad Benedictus Ant', vi, i3)
    benedictus(day, H, ant_text(bt), bp[0])
    oi = idx(bl, r'^Oratio$', bi, i3); ot, op, k = cont(bl, oi + 1)
    S_OR = (ot, [bl[oi]['pg']] + op)
    oratio(day, H, ot, S_OR[1])
    ms = memoriae_list(bl, k, i3)
    if len(ms) != len(e['laudes']['memoriae']): raise SystemExit('Lauds memoriae %d / %d' % (len(ms), len(e['laudes']['memoriae'])))
    for m in ms: memoria(day, H, *m)
    conclusion(day, H)
    # ---------------- Prime (Gospel at Pretiosa, p. 301), Terce, Sext, None
    ip = idx(bl, r'^AD PRETIOSA', k); gi = idx(bl, r'^Evangelium Secúndum Lucam', ip); gt, gp, _ = cont(bl, gi + 1)
    hr = bl[idx(bl, r'^¶ Ad Horas minores, etiam extra Dominicam', ip)]
    prime(day, ants[0][0], ants[0][1], pret_gospel=(re.sub(r'^Evangelium\s*', '', bl[gi]['t']), gt, [bl[gi]['pg']] + gp))
    day.k[day.h['Prima'][2][0]] += '; "%s" (p. %s, pdf %d)' % (hr['t'], S.pnum(hr['pg']), hr['pg'])
    orr = None
    for H, x, y, an in (('Tertia', i3, i6, 1), ('Sexta', i6, i9, 2), ('Nona', i9, iv, 4)):
        ci = idx(bl, r'^Capitulum', x, y); ct, cp, k = cont(bl, ci + 1)
        ri = idx(bl, r'^R\.\s', k, y); rt, rp, k = cont(bl, ri)
        vi = idx(bl, r'^V\.\s', k, y)
        o2 = idx(bl, r'^Oratio Omnípotens ut supra', i3, iv)
        little_hour(day, H, ants[an][0], ants[an][1], (bl[ci]['t'], ct, [bl[ci]['pg']] + cp), (rt, rp), (bl[vi]['t'], [bl[vi]['pg']]),
                    (S_OR[0], S_OR[1] + [bl[o2]['pg']]))
        day.k[day.h[H][2][0]] += '; "%s" (p. %s, pdf %d)' % (hr['t'], S.pnum(hr['pg']), hr['pg'])
    # ---------------- II Vespers (the Sunday's, "ac si ipsa die occurrerit", p. 296)
    H = 'Vespera'
    opening(day, H)
    vr0 = bl[idx(bl, r'^Antiphonæ, Psalmi, Cap\. et Hymnus de Nativitate', iv)]
    nat_vesp_psalms(day)
    day.k[day.h[H][1][0]] += '; "%s" (p. %s, pdf %d)' % (vr0['t'], S.pnum(vr0['pg']), vr0['pg']) + TR
    i2v = idx(NB, r'^AD II VESPERAS'); ic = idx(NB, r'^AD COMPLETORIUM', i2v)
    ci = idx(NB, r'^Capitulum', i2v, ic); ct, cp, k = cont(NB, ci + 1)
    day.add(H, cap_text(NB[ci]['t'], ct), [NB[ci]['pg']] + cp + [vr0['pg']])
    hi = idx(NB, r'^Hymnus$', k, ic); he = idx(NB, r'^Amen\.?$', hi, ic)
    hl, hp = hymn_lines(NB[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp + [vr0['pg']])
    vb = bl[idx(bl, r'^V\.\s', iv)]; day.add(H, '\n'.join(vr(vb['t'])), [vb['pg']])
    mt, mp, mi = piece_after(bl, r'^Ad Magnificat Ant\.', iv, b)
    magnificat(day, H, ant_text(mt), mp[0])
    oratio(day, H, S_OR[0], S_OR[1])
    want = [m['kind'] for m in e['vesperae']['memoriae']]
    if want[0] != 'sequentis' or len(want) != 5: raise SystemExit('30 Dec Vespers memoriae %s' % want)
    SB = S.blocks(386, 386); so = idx(SB, r'^Da, quæsumus omnípotens Deus: ut beáti Silvéstri'); sot, sop, _ = cont(SB, so)
    ma = cpiece('commune_unius_confessoris_pontificis', r'^Ad Magnificat Ant\. Conféssor Dómini N\.')
    mv = cpiece('commune_unius_confessoris_pontificis', r'^V\. Amávit eum Dóminus')
    ant = ant_text(ma).replace('Dómini N.', 'Dómini Silvéster')
    memoria(day, H, 'S. Silvestri Papæ et Confessoris', ant, mv, sot, sop,
            cite=ccite(1975, 'Commune unius Confessoris Pontificis', ': the Antiphon ad Magnificat and the V. of its I Vespers (Rubr. gen. § XXXII n. 7, p. [41]: "per Antiphonas ... ex Communi Sanctorum desumptas, quæ notantur in Vesperis"), N. = Silvéster') + '; the prayer: ' + S.cite(sop))
    day.question(H, 'Memoria S. Silvestri', 'The Memoria of St Silvester at the II Vespers of the Sunday (kept on 30 Dec.): the antiphon "Conféssor Dómini N." of the Commune Confessoris Pontificis (p. 75*, pdf 1975) with N. given as "Silvéster" (the vocative of the name printed in the Proper, p. 308), the V. Amávit eum, the prayer of p. 308 (pdf 386). Confirm.', 'Brev. S.O.P. 1924, pp. 75*, 308 (pdf 1975, 386)', status='settled', ruling='Settled 16 Dec 2026 (lead): the antiphon addresses the Saint ("Conféssor Dómini N. astántem plebem corróbora sancta intercessióne...", p. 75*, pdf 1975, read on the page image), so N. is the vocative, "Silvéster" (genitive "Silvéstri" in the Proper, p. 308, pdf 386).')
    T = S.blocks(374, 388); tv = idx(T, r'^AD II VESPERAS', idx(T, r'^Die 29 Decembris S\. THOMÆ')); te_ = idx(T, r'^Die 30 Decembris', tv)
    ms = memoriae_list(T, tv, te_)
    if len(ms) != 4: raise SystemExit('the octaves\' memoriae: %d' % len(ms))
    ex = bl[idx(bl, r'^Extra diem 31 Decembris fiant Memoriæ', mi)]
    for m in ms: memoria(day, H, *m)
    day.k[day.h[H][-4][0]] += '; "%s" (p. %s, pdf %d)' % (ex['t'], S.pnum(ex['pg']), ex['pg'])
    conclusion(day, H)
    nat_compline(day)
    return day

# ------------------------------------------------------------------ the Circumcision, 1 Jan. (pp. 310-322, pdf 388-400)
CIRC = (386, 400)
def xv(t):
    """the reader's "X." for the versicle sign (pdf 399)"""
    return re.sub(r'(^|\s)X\.\s', r'\1V. ', t)
XNOTE = ' (the reader\'s "X." for the sign V. read as V.)'

def super_psalmos(day, H, ant, apg, keys, cite0, check=None):
    """one antiphon over all the psalms ("Super Psalmos Ant."): before the first psalm and after the last, each psalm with its
    Glória Patri -> keys: [psalms24 keys of each psalm]"""
    for n, ks in enumerate(keys):
        rs = [PS[k] for k in ks]; r0 = rs[0]
        if r0['head'].startswith('Canticum'): h = ['<r>%s</r>' % r0['head']] + (['<r>%s</r>' % r0['ref']] if r0.get('ref') else [])
        else: h = ['<r>Psalmus %d</r>' % r0['psalm']]
        la = h + ['§' + r['la'] for r in rs]
        en = [x.replace('<r>Psalmus ', '<r>Psalm ') for x in h] + ['§' + r['en_id'] for r in rs]
        if ks[0].startswith('C:canticum_trium'): gl, gp = ['<n>%s</n>' % NOGL[0]], [NOGL[1]]     # "Hic non dicitur Glória Patri" (p. 10)
        else: gl, gp = gloria()
        la += gl; en += english('\n'.join(gl))[0].split('\n')
        pg = [q for r in rs for q in r['pages']] + gp
        if n == 0:
            la = ['<h>Psalmi</h>', '<r>Ant.</r> ' + ant] + la; en = ['<h>Psalms</h>', english('<r>Ant.</r> ' + ant)[0]] + en; pg += [apg]
        if n == len(keys) - 1:
            la.append('<r>Ant.</r> ' + ant); en.append(english('<r>Ant.</r> ' + ant)[0]); pg += [apg]
        day.add(H, '\n'.join(la), pg, cite=S.cite(pg) + (cite0 if n == 0 else ''), en='\n'.join(en))

def circ_idx(bl):
    i0 = idx(bl, r'^IN CIRCUMCISIONE DOMINI'); iv = idx(bl, r'^AD I VESPERAS', i0); im = idx(bl, r'^AD MATUTINUM', iv)
    il = idx(bl, r'^AD LAUDES', im); i3 = idx(bl, r'^AD TERTIAM', il); i6 = idx(bl, r'^AD SEXTAM', i3); i9 = idx(bl, r'^AD NONAM', i6)
    i2v = idx(bl, r'^AD II VESPERAS', i9); iend = idx(bl, r'^DOMINICA$', i2v)
    return i0, iv, im, il, i3, i6, i9, i2v, iend

def circ_vesp_parts(bl, iv, im):
    """chapter, hymn, versicle of the I Vespers of the Circumcision (p. 310-311, pdf 388-389), said again at the II Vespers"""
    ci = idx(bl, r'^Capitulum Hebr\. I', iv, im); ct, cp, k = cont(bl, ci + 1)
    hi = idx(bl, r'^Hymnus$', k, im); he = idx(bl, r'^Amen\.$', hi, im)
    hl, hp = hymn_lines(bl[hi + 1:he + 1])
    vi = idx(bl, r'^V\. Tamquam sponsus', he, im)
    return (bl[ci]['t'], ct, [bl[ci]['pg']] + cp), (hl, hp), (bl[vi]['t'], [bl[vi]['pg']]), k

def vespers1_circ(day):
    """31 Dec., evening: I Vespers of the Circumcision (pp. 310-311, pdf 388-389): "Vesperæ dicuntur de sequenti sine Memoria"
    (p. 310); Compline of the Circumcision with the antiphons of Christmas (p. 271)"""
    bl = S.blocks(*CIRC); H = 'Vespera'
    i0, iv, im, il, i3, i6, i9, i2v, iend = circ_idx(bl)
    sm = bl[idx(bl, r'^Vesperæ dicuntur de sequenti sine Memoria')]
    opening(day, H)
    at, ap, k = cont(bl, iv + 1)
    m = re.match(r'^Super Psalmos Ant\.\s*(.*?)\s*(Psalmus Laudáte púeri, cum ceteris, pag\. 45\.)$', at)
    if not m: raise SystemExit('Circumcision I Vespers: ' + at)
    pss = [x for x in A.section_psalms(SEC[('dom', 'vesp1td')], 'pa') if not x[0].startswith('C:')]
    if len(pss) != 5: raise SystemExit('I Vespers: %d psalms' % len(pss))
    super_psalmos(day, H, m.group(1), ap[0], [[x[0]] for x in pss],
                  '; "Super Psalmos Ant. ... %s" (p. 310, pdf 388): In totis duplicibus ad I Vesperas, pp. 45-47 (pdf 123-125); "%s" (p. %s, pdf %d)' % (m.group(2), sm['t'], S.pnum(sm['pg']), sm['pg']))
    cap, hy, vv, k = circ_vesp_parts(bl, iv, im)
    day.add(H, cap_text(cap[0], cap[1]), cap[2])
    rt, rp, _ = cont(bl, idx(bl, r'^R\. Verbum caro factum est', iv, im))
    day.add(H, '<h>Responsorium</h>\n' + '\n'.join(resp_lines(rt)), rp)
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hy[0]), hy[1])
    day.add(H, '\n'.join(vr(vv[0])), vv[1])
    mt, mp, mi = piece_after(bl, r'^Ad Magnificat Ant\. Qui de terra', iv, im)
    magnificat(day, H, ant_text(mt), mp[0])
    oi = idx(bl, r'^Oratio$', mi, im); ot, op, _ = cont(bl, oi + 1)
    oratio(day, H, ot, [bl[oi]['pg']] + op)
    if day.e['vesperae']['memoriae']: raise SystemExit('31 Dec. Vespers: the engine gives Memoriae, the page none')
    conclusion(day, H)
    nat_compline(day)

def build_circ(date, e):
    """1 January: the Circumcision, Totum Duplex II classis (pp. 310-322, pdf 388-400)"""
    day = Day(date, e); bl = S.blocks(*CIRC)
    i0, iv, im, il, i3, i6, i9, i2v, iend = circ_idx(bl)
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    inv = bl[idx(bl, r'^Invitatorium', im)]
    invitatory(day, H, re.sub(r'^Invitatorium\s+', '', inv['t']), [inv['pg']])
    hi = idx(bl, r'^Hymnus$', im); he = idx(bl, r'^Amen\.$', hi)
    hl, hp = hymn_lines(bl[hi + 1:he + 1])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    noct = [idx(bl, r'^IN I NOCTURNO', im), idx(bl, r'^IN II NOCTURNO', im), idx(bl, r'^IN III NOCTURNO', im), il]
    for nn in range(3):
        a, b = noct[nn], noct[nn + 1]
        heads = [k for k in range(a, b) if re.match(r'^Psalmus (\d+)$', bl[k]['t'])]
        if len(heads) != 3: raise SystemExit('1 Jan. Nocturn %d: %d psalms' % (nn + 1, len(heads)))
        for j, k in enumerate(heads):
            n = int(re.match(r'^Psalmus (\d+)$', bl[k]['t']).group(1))
            ai = idx(bl, r'^Ant\.', k + 1); at, ap, _ = cont(bl, ai)
            r = check_printed(n, [x['t'] for x in bl[k + 1:ai]])
            if r < 0.9: raise SystemExit('Ps %d printed differs from the Psalter (%.2f)' % (n, r))
            la, en, pg = prow(pkeys(n), ant_text(at), ap[0], printed=[bl[k]['pg'], bl[ai - 1]['pg']])
            c = S.cite(pg) + '; printed in full on p. %s (pdf %d), the text from the Psalter' % (S.pnum(bl[k]['pg']), bl[k]['pg'])
            hd = '<h>In %s Nocturno</h>\n' % ['I', 'II', 'III'][nn] if j == 0 else ''
            day.add(H, hd + la, pg, cite=c, en=hd + en)
        vi = idx(bl, r'^V\.?\s', heads[-1] + 1, b); vt = re.sub(r'^V ', 'V. ', bl[vi]['t'])
        day.add(H, '\n'.join(vr(vt)), [bl[vi]['pg']])
        LS = lessons(bl, vi + 1, b)
        if len(LS) != 3: raise SystemExit('1 Jan. Nocturn %d: %d lessons' % (nn + 1, len(LS)))
        bset = BEN['n%d' % (nn + 1)] if nn < 2 else BEN['n3']
        for j, L in enumerate(LS):
            num = NUMS[nn * 3 + j]
            benediction(day, H, bset[j], j)
            add_lesson(day, H, L, num, '; the reader\'s "Lectio %s" is the %s lesson' % (L['n'], num) if L['n'] != num else '')
            add_resp(day, H, L, num)
    te_deum(day, H)
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    va = idx(bl, r'^Ante Laudes V\.', noct[2], il + 1)
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', bl[va]['t']))), [bl[va]['pg']])
    opening(day, H)
    ph = bl[idx(bl, r'^ET PER HORAS ANTIPHONÆ', il)]
    ants = numbered_ants(bl, il, end=idx(bl, r'^Capitulum', il))
    lauds_psalms(day, H, ants, '; "Psalmus Dóminus regnávit, cum ceteris, pag. 11" (p. 320, pdf 398); "%s" (p. 320)' % ph['t'])
    ci = idx(bl, r'^Capitulum Hebr', il); ct, cp, k = cont(bl, ci + 1)
    lauds_cap = (bl[ci]['t'], ct, [bl[ci]['pg']] + cp)
    day.add(H, cap_text(*lauds_cap[:2]), lauds_cap[2])
    hi = idx(bl, r'^Hymnus$', k, i3); ha = idx(bl, r'^Amen\.\s*X\.\s', hi, i3)
    hl, hp = hymn_lines(bl[hi + 1:ha])
    if not hl[0].startswith('Asolis ortus'): raise SystemExit('1 Jan. Lauds hymn: ' + hl[0][:20])
    hl[0] = 'A solis ortus' + hl[0][len('Asolis ortus'):]
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl + ['Amen.']), hp + [bl[ha]['pg']], cite=S.cite(hp + [bl[ha]['pg']]) + ' (the reader\'s "Asolis" is the drop capital A of "A solis")')
    vt = xv(re.sub(r'^Amen\.\s*', '', bl[ha]['t']))
    day.add(H, '\n'.join(vr(vt)), [bl[ha]['pg']], cite=S.cite([bl[ha]['pg']]) + XNOTE)
    bt, bp, bi = piece_after(bl, r'^Ad Benedictus Ant', ha, i3)
    benedictus(day, H, ant_text(bt), bp[0])
    oi = idx(bl, r'^Oratio$', bi, i3); ot, op, k = cont(bl, oi + 1)
    feast_or = (ot, [bl[oi]['pg']] + op)
    oratio(day, H, ot, feast_or[1])
    if e['laudes']['memoriae']: raise SystemExit('1 Jan. Lauds: the engine gives Memoriae, the page none')
    conclusion(day, H)
    hr = bl[idx(bl, r'^¶ Ad Horas Psalmi de Dominica; ad Primam tamen ut in Festis', oi, i3)]
    HR = '; "%s" (p. %s, pdf %d)' % (hr['t'], S.pnum(hr['pg']), hr['pg'])
    # ---------------- Prime
    prime(day, ants[0][0], ants[0][1])
    day.k[day.h['Prima'][2][0]] += HR
    # ---------------- Terce, Sext, None
    for H, x, y, an in (('Tertia', i3, i6, 1), ('Sexta', i6, i9, 2), ('Nona', i9, i2v, 4)):
        ci = idx(bl, r'^Capitulum', x, y)
        if re.search(r'ut in Laudibus\.?$', bl[ci]['t']):
            cap = (lauds_cap[0], lauds_cap[1], lauds_cap[2] + [bl[ci]['pg']]); k = ci + 1
        else:
            ct, cp, k = cont(bl, ci + 1); cap = (bl[ci]['t'], ct, [bl[ci]['pg']] + cp)
        ri = idx(bl, r'^R\.\s', k, y); rt, rp, k = cont(bl, ri)
        vi = idx(bl, r'^X\.\s', k, y)
        if idx(bl, r'^Oratio', vi, y) is not None: raise SystemExit('1 Jan. %s: an Oratio printed' % H)
        little_hour(day, H, ants[an][0], ants[an][1], cap, (xv(rt), rp), (xv(bl[vi]['t']), [bl[vi]['pg']]), feast_or,
                    resp_cite='; the R. as printed for this Hour' + XNOTE + '; ' + RESP_RUB)
        day.k[day.h[H][-2][0]] += '; the prayer of Lauds (Rubr. gen. § XII n. 6, p. [23]: "Ad Tertiam, Sextam et Nonam Capitulum, Responsorium breve et Oratio sumuntur ex Proprio")'
        day.k[day.h[H][2][0]] += HR
        vrow = [i for i, r in enumerate(day.h[H]) if day.b[r[0]].startswith('<r>℣.</r>')][-1]
        day.k[day.h[H][vrow][0]] += XNOTE
    # ---------------- II Vespers
    H = 'Vespera'
    opening(day, H)
    at, ap, k = cont(bl, i2v + 1)
    m = re.match(r'^Super Psalmos Ant\.\s*(.*?)\s*(Psalmus Dixit Dóminus cum ceteris ut in Communi unius Virginis, pag\. 110\*\.)$', at)
    if not m: raise SystemExit('1 Jan. II Vespers: ' + at)
    keys = []
    for n in (109, 112, 121, 126, 147):
        r = check_printed(n, commune_verses('commune_unius_virginis_martyris', n, 'v2.psalm'))
        if r < 0.9: raise SystemExit('Ps %d of the Commune of a Virgin differs (%.2f)' % (n, r))
        keys.append(pkeys(n))
    super_psalmos(day, H, m.group(1), ap[0], keys, '; "%s" (p. 321-322, pdf 399-400): the II Vespers of the Commune unius Virginis, '
                  'p. 110* (pdf 2010), Psalms 109, 112, 121, 126, 147 (the labelled Commune, compared with the Psalter), the text from the Psalter' % m.group(2))
    rr = bl[idx(bl, r'^Capitulum Multifáriam, Hymnus Veni Redémptor', i2v)]
    RR = '; "%s" (p. %s, pdf %d)' % (rr['t'], S.pnum(rr['pg']), rr['pg'])
    cap, hy, vv, _ = circ_vesp_parts(bl, iv, im)
    day.add(H, cap_text(cap[0], cap[1]), cap[2] + [rr['pg']], cite=S.cite(cap[2] + [rr['pg']]) + RR)
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hy[0]), hy[1] + [rr['pg']], cite=S.cite(hy[1] + [rr['pg']]) + RR)
    day.add(H, '\n'.join(vr(vv[0])), vv[1] + [rr['pg']], cite=S.cite(vv[1] + [rr['pg']]) + RR)
    mt, mp, mi = piece_after(bl, r'^Ad Magnificat Ant\.', rr and idx(bl, r'^Capitulum Multifáriam, Hymnus', i2v), iend)
    magnificat(day, H, ant_text(mt), mp[0])
    oi = idx(bl, r'^Oratio$', mi, iend); ot, op, k = cont(bl, oi + 1)
    oratio(day, H, ot, [bl[oi]['pg']] + op)
    mr = bl[idx(bl, r'^Et fit Memoria de sequenti Festo B\. Stephanæ', oi, iend)]
    want = [(m_['kind'], m_['key']) for m_ in e['vesperae']['memoriae']]
    if want != [('sequentis', 'S0102b')]: raise SystemExit('1 Jan. Vespers memoriae %s' % want)
    memoria(day, H, *mem_stephana(), cite=None)
    day.k[day.h[H][-1][0]] += '; "%s" (p. %s, pdf %d)' % (mr['t'], S.pnum(mr['pg']), mr['pg'])
    conclusion(day, H)
    nat_compline(day)
    return day

def mem_stephana():
    """the Memoria of Bl. Stephana in her I Vespers (p. 332, pdf 410): "Ad Memoriam Ant. Ista est Virgo sápiens ... V. Ora pro
    nobis..." - the V. written out from her Lauds, p. 335 (pdf 413) "Ora pro nobis beáta Stéphana. R. Ut digni.", the R. in full
    as printed p. 310 (pdf 388) "R. Ut digni efficiámur promissiónibus Christi" """
    bl = S.blocks(410, 410)
    ai = idx(bl, r'^Ad Memoriam Ant\. Ista est Virgo'); at, ap, k = cont(bl, ai)
    vi = idx(bl, r'^V\. Ora pro nobis\.\.\.$', k)
    oi = idx(bl, r'^Oratio$', vi); ot, op, _ = cont(bl, oi + 1)
    v2 = first(S.blocks(413, 413), r'Ora pro nobis beáta Stéphana\. R\. Ut digni\.')
    v3 = first(S.blocks(388, 388), r'R\. Ut digni efficiámur promissiónibus Christi\.')
    if not v2 or not v3: raise SystemExit('Bl. Stephana: the versicle not found')
    return ('B. Stephanæ Virginis', ant_text(at), 'V. Ora pro nobis beáta Stéphana. R. Ut digni efficiámur promissiónibus Christi.', ot,
            ap + [bl[vi]['pg'], 413, 388, bl[oi]['pg']] + op)

# ------------------------------------------------------------------ the Epiphany, 6 Jan. (pp. 347-361, pdf 425-439)
EPI = (425, 439)
def epi_idx(bl):
    i0 = idx(bl, r'^IN EPIPHANIA DOMINI'); iv = idx(bl, r'^AD I VESPERAS', i0); ic = idx(bl, r'^AD COMPLETORIUM', iv)
    im = idx(bl, r'^AD MATUTINUM', ic); il = idx(bl, r'^AD LAUDES', im); i1 = idx(bl, r'^AD PRIMAM', il)
    i3 = idx(bl, r'^AD TERTIAM', i1); i6 = idx(bl, r'^AD SEXTAM', i3); i9 = idx(bl, r'^AD NONAM', i6)
    i2v = idx(bl, r'^AD II VESPERAS', i9); iend = idx(bl, r'^PER OCTAVAM EPIPHANIÆ', i2v)
    return i0, iv, ic, im, il, i1, i3, i6, i9, i2v, iend

def epi_compline(day, dox='epi'):
    bl = S.blocks(*EPI); i0, iv, ic, im = epi_idx(bl)[:4]
    a1t, a1p, k = cont(bl, idx(bl, r'^Super Psalmos Dominicæ Ant\.', ic, im)); a2 = bl[idx(bl, r'^Ad Nunc dimittis Ant\.', ic, im)]
    r3 = bl[idx(bl, r'^¶ Prædictæ Antiphonæ et Psalmi dicantur quotidie in Completorio', ic, im)]
    compline(day, ant_text(re.sub(r'^Super Psalmos Dominicæ Ant\.\s*', 'Ant. ', a1t)), a1p[0], ant_text(a2['t']), a2['pg'], nat_dox_on=dox,
             cite_ant='; the antiphons p. 347-348 (pdf 425-426): "%s"' % r3['t'])

def vespers1_epi(day):
    """5 Jan., evening: I Vespers of the Epiphany (p. 347, pdf 425) and its Compline (pp. 347-348)"""
    bl = S.blocks(*EPI); H = 'Vespera'
    i0, iv, ic, im = epi_idx(bl)[:4]
    opening(day, H)
    at, ap, k = cont(bl, iv + 1)
    m = re.match(r'^Super Psalmos Ant\.\s*(.*?)\s*(Psalmus Laudáte púeri Cum ceteris, pag\. 45\.)$', at)
    if not m: raise SystemExit('Epiphany I Vespers: ' + at)
    pss = [x for x in A.section_psalms(SEC[('dom', 'vesp1td')], 'pa') if not x[0].startswith('C:')]
    super_psalmos(day, H, m.group(1), ap[0], [[x[0]] for x in pss],
                  '; "Super Psalmos Ant. ... %s" (p. 347, pdf 425): In totis duplicibus ad I Vesperas, pp. 45-47 (pdf 123-125)' % m.group(2))
    ci = idx(bl, r'^Capitulum Isaiæ 60', iv, ic); ct, cp, k = cont(bl, ci + 1)
    if not ct.startswith('S surge'): raise SystemExit('Epiphany I Vespers chapter: ' + ct[:20])
    ct = 'Surge' + ct[len('S surge'):]
    day.add(H, cap_text(bl[ci]['t'], ct), [bl[ci]['pg']] + cp, cite=S.cite([bl[ci]['pg']] + cp) + ' (the reader\'s "S surge" is the drop capital S of "Surge")')
    rt, rp, k = cont(bl, idx(bl, r'^R\. In colúmbæ spécie', ci, ic))
    day.add(H, '<h>Responsorium</h>\n' + '\n'.join(resp_lines(rt)), rp)
    hi = idx(bl, r'^Hymnus$', k, ic); he = idx(bl, r'^Amen\.$', hi, ic)
    hl, hp = hymn_lines(bl[hi + 1:he + 1]); rub = bl[he + 1]
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl) + '\n<n>%s</n>' % rub['t'], hp + [rub['pg']])
    vi = idx(bl, r'^V\. Reges Tharsis', he, ic); day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    mt, mp, mi = piece_after(bl, r'^Ad Magnificat Ant\.', vi, ic)
    magnificat(day, H, ant_text(mt), mp[0])
    oi = idx(bl, r'^Oratio$', mi, ic); ot, op, _ = cont(bl, oi + 1)
    oratio(day, H, ot, [bl[oi]['pg']] + op)
    if day.e['vesperae']['memoriae']: raise SystemExit('5 Jan. Vespers: the engine gives Memoriae')
    conclusion(day, H)
    epi_compline(day)

def gospel_after_ix(day, H, bl, a, b):
    """after the ninth responsory: "Postea sequitur: Dóminus vobíscum ..." and the Gospel (Christmas p. 265, Epiphany p. 356)"""
    G = ['<h>Evangelium</h>']; gp = []
    for x in bl[a:b]:
        t = x['t']; gp.append(x['pg'])
        if t.startswith('Postea sequitur:'):
            m = re.match(r'^(Postea sequitur:)\s*(.*)$', t); G.append('<n>%s</n>' % m.group(1)); G += vr('V. ' + m.group(2))
        elif t.startswith('Sequéntia') or t.startswith('Inítium') or re.match(r'^Cap\. [IV\d]', t): G.append('<r>%s</r>' % t)
        elif t.startswith('R. '): G += vr(t)
        elif G[-1].startswith('<r>') or G[-1].startswith('<n>'): G.append(t)
        else: G[-1] = G[-1][:-1] + t if re.search(r'\w-$', G[-1]) and t[:1].islower() else G[-1] + ' ' + t
    day.add(H, '\n'.join(G), gp)

def printed_psalm(bl, k, end):
    """a psalm printed in full whose text is not the Psalter's form (Ps 94 as a psalm, p. 353-354): the page's verses"""
    vl, vp = lines_of(bl[k + 1:end])
    return [re.sub(r'\s+', ' ', v).strip() for v in vl if v.strip()], vp

def build_epi(date, e):
    """6 January: the Epiphany, Totum Duplex I classis (pp. 347-361, pdf 425-439)"""
    day = Day(date, e); bl = S.blocks(*EPI)
    i0, iv, ic, im, il, i1, i3, i6, i9, i2v, iend = epi_idx(bl)
    # ---------------- Matins: "Non dicatur Invitatorium, neque Hymnus" (p. 348)
    H = 'Matutinum'
    opening(day, H)
    nr = bl[idx(bl, r'^Non dicatur Invitatorium, neque Hymnus', im)]
    day.add(H, '<n>%s</n>' % nr['t'], [nr['pg']])
    noct = [idx(bl, r'^IN I NOCTURNO', im), idx(bl, r'^IN II NOCTURNO', im), idx(bl, r'^IN III NOCTURNO', im), il]
    for nn in range(3):
        a, b = noct[nn], noct[nn + 1]
        heads = [k for k in range(a, b) if re.match(r'^Psalmus (\d+),?$', bl[k]['t'])]
        if nn == 2:
            r94 = bl[idx(bl, r'^¶ Prædicta Ant\. Veníte adorémus cum suo Psalmo', a, b)]
            # "Prædicta Ant. Veníte adorémus cum suo Psalmo Veníte exsultémus hodie tantum dicatur. Infra Octavam, loco Psalmi
            # Veníte exsultémus dicatur sequens Psalmus Fundaménta" (p. 354, pdf 432): Ps 86 is printed for the days within the octave
            heads = [k for k in heads if not bl[k]['t'].startswith('Psalmus 86')]
        if len(heads) != 3: raise SystemExit('6 Jan. Nocturn %d: %d psalms' % (nn + 1, len(heads)))
        for j, k in enumerate(heads):
            n = int(re.match(r'^Psalmus (\d+)', bl[k]['t']).group(1))
            ai = idx(bl, r'^Ant\.', k + 1); at, ap, _ = cont(bl, ai)
            hd = '<h>In %s Nocturno</h>\n' % ['I', 'II', 'III'][nn] if j == 0 else ''
            if n == 94:
                vl, vp = printed_psalm(bl, k, ai); gl, gp = gloria(); an = '<r>Ant.</r> ' + ant_text(at)
                la = '\n'.join([an, '<r>Psalmus 94</r>'] + vl + gl + [an])
                day.add(H, hd + la, [bl[k]['pg']] + vp + gp + ap,
                        cite=S.cite([bl[k]['pg']] + vp + ap) + '; Ps 94 as printed here as a psalm of the Nocturn (pp. 353-354, pdf 431-432); "%s" (p. %s, pdf %d)' % (r94['t'], S.pnum(r94['pg']), r94['pg']))
                continue
            r = check_printed(n, [x['t'] for x in bl[k + 1:ai]])
            if r < 0.9: raise SystemExit('Ps %d printed differs from the Psalter (%.2f)' % (n, r))
            la, en, pg = prow(pkeys(n), ant_text(at), ap[0], printed=[bl[k]['pg'], bl[ai - 1]['pg']])
            c = S.cite(pg) + '; printed in full on p. %s (pdf %d), the text from the Psalter' % (S.pnum(bl[k]['pg']), bl[k]['pg'])
            day.add(H, hd + la, pg, cite=c, en=hd + en)
        ai = idx(bl, r'^Ant\.', heads[-1] + 1, b)
        vi = idx(bl, r'^V\.?\s', ai, b); vt = re.sub(r'^V ', 'V. ', bl[vi]['t'])
        day.add(H, '\n'.join(vr(vt)), [bl[vi]['pg']])
        LS = lessons(bl, vi + 1, b)
        if len(LS) != 3: raise SystemExit('6 Jan. Nocturn %d: %d lessons' % (nn + 1, len(LS)))
        bset = BEN['n%d' % (nn + 1)] if nn < 2 else BEN['n3']
        for j, L in enumerate(LS):
            num = NUMS[nn * 3 + j]
            benediction(day, H, bset[j], j)
            add_lesson(day, H, L, num)
            add_resp(day, H, L, num)
    gi = idx(bl, r'^Postea sequitur: Dóminus vobíscum', noct[2], il); ti = idx(bl, r'^Dicatur Canticum Te Deum', gi, il)
    gospel_after_ix(day, H, bl, gi, ti)
    te_deum(day, H, bl[ti]['pg'])
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    va = idx(bl, r'^Ante Laudes V\.', ti, il + 1)
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', bl[va]['t']))), [bl[va]['pg']])
    opening(day, H)
    ph = bl[idx(bl, r'^ET PER HORAS ANTIPHONÆ', il)]
    ants = numbered_ants(bl, il, end=idx(bl, r'^Capitulum', il))
    lauds_psalms(day, H, ants, '; "Psalmus Dóminus regnávit cum ceteris, pag. 11" (p. 357, pdf 435); "%s" (p. 357)' % ph['t'])
    ci = idx(bl, r'^Capitulum Isaiæ 60', il, i1); ct, cp, k = cont(bl, ci + 1)
    lauds_cap = (bl[ci]['t'], ct, [bl[ci]['pg']] + cp)
    day.add(H, cap_text(*lauds_cap[:2]), lauds_cap[2])
    hi = idx(bl, r'^Hymnus$', k, i1); he = idx(bl, r'^Amen\.$', hi, i1)
    hl, hp = hymn_lines(bl[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vi = idx(bl, r'^V\.\s', he, i1); day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    bt, bp, bi = piece_after(bl, r'^Ad Benedictus Ant', vi, i1)
    benedictus(day, H, ant_text(bt), bp[0])
    oi = idx(bl, r'^Oratio$', bi, i1); ot, op, k = cont(bl, oi + 1)
    feast_or = (ot, [bl[oi]['pg']] + op)
    oratio(day, H, ot, feast_or[1])
    if e['laudes']['memoriae']: raise SystemExit('6 Jan. Lauds: the engine gives Memoriae, the page none')
    conclusion(day, H)
    hr = bl[idx(bl, r'^¶ Ad Horas Psalmi de Dominica, ad Primam tamen ut in Festis', oi, i1)]
    HR = '; "%s" (p. %s, pdf %d)' % (hr['t'], S.pnum(hr['pg']), hr['pg'])
    # ---------------- Prime
    prime(day, ants[0][0], ants[0][1], pverse='epi')
    day.k[day.h['Prima'][2][0]] += HR
    # ---------------- Terce, Sext, None
    for H, x, y, an in (('Tertia', i3, i6, 1), ('Sexta', i6, i9, 2), ('Nona', i9, i2v, 4)):
        ci = idx(bl, r'^Capitulum', x, y); ct, cp, k = cont(bl, ci + 1); cap = (bl[ci]['t'], ct, [bl[ci]['pg']] + cp)
        ri = idx(bl, r'^R\.\s', k, y); rt, rp, k = cont(bl, ri)
        vi = idx(bl, r'^V\.\s', k, y)
        if idx(bl, r'^Oratio', vi, y) is not None: raise SystemExit('6 Jan. %s: an Oratio printed' % H)
        little_hour(day, H, ants[an][0], ants[an][1], cap, (rt, rp), (bl[vi]['t'], [bl[vi]['pg']]), feast_or, resp_cite='; ' + RESP_RUB)
        day.k[day.h[H][-2][0]] += '; the prayer of Lauds (Rubr. gen. § XII n. 6, p. [23]: "Ad Tertiam, Sextam et Nonam Capitulum, Responsorium breve et Oratio sumuntur ex Proprio")'
        day.k[day.h[H][2][0]] += HR
    # ---------------- II Vespers: the five psalms printed in full, the one antiphon after them (pp. 359-360)
    H = 'Vespera'
    opening(day, H)
    heads = [k for k in range(i2v, iend) if re.match(r'^Psalmus (\d+)$', bl[k]['t'])]
    ai = idx(bl, r'^Ant\.', heads[-1], iend); at, ap, _ = cont(bl, ai)
    keys = []
    for j, k in enumerate(heads):
        n = int(re.match(r'^Psalmus (\d+)$', bl[k]['t']).group(1))
        r = check_printed(n, [x['t'] for x in bl[k + 1:(heads[j + 1] if j + 1 < len(heads) else ai)]])
        if r < 0.9: raise SystemExit('Ps %d printed differs from the Psalter (%.2f)' % (n, r))
        keys.append(pkeys(n))
    if [PS[kk[0]]['psalm'] for kk in keys] != [109, 110, 111, 112, 116]: raise SystemExit('6 Jan. II Vespers psalms')
    super_psalmos(day, H, ant_text(at), ap[0], keys, '; Psalms 109, 110, 111, 112, 116 printed in full on pp. 359-360 (pdf 437-438), '
                  'the one antiphon printed after them (p. 360), said before the first and after the last; the text from the Psalter')
    ci = idx(bl, r'^Capitulum Isaiæ 60', ai, iend); ct, cp, k = cont(bl, ci + 1)
    day.add(H, cap_text(bl[ci]['t'], ct), [bl[ci]['pg']] + cp)
    hi = idx(bl, r'^Hymnus$', k, iend); he = idx(bl, r'^Amen\.$', hi, iend)
    hl, hp = hymn_lines(bl[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vi = idx(bl, r'^V\.\s', he, iend); day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    mt, mp, mi = piece_after(bl, r'^Ad Magnificat Ant\.', vi, iend)
    magnificat(day, H, ant_text(mt), mp[0])
    oi = idx(bl, r'^Oratio$', mi, iend + 2); ot, op, _ = cont(bl, oi + 1)
    oratio(day, H, ot, [bl[oi]['pg']] + op)
    if e['vesperae']['memoriae']: raise SystemExit('6 Jan. II Vespers: the engine gives Memoriae')
    conclusion(day, H)
    epi_compline(day)
    return day

# ------------------------------------------------------------------ within the octave of the Epiphany (pp. 361-367, pdf 439-445)
# the Rule at Pretiosa, p. 400 (pdf 478): the texts of Feria II, III, IV read on the page image (16 Dec 2026) - assemble24.REGULA
# has Feria V, VI and Sabbato (the 20-24 Dec helper); these three are kept here until they are moved there
REGULA_X = {
    'f2': ('Hæc ígitur sunt: quæ ut observétis præcípimus in Monastério constitúti. Primum, propter quod in unum estis congregáti, ut unánimes habitétis in domo: et sit vobis ánima una et cor unum in Deo.', [478]),
    'f3': ('Et non dicátis áliquid próprium: sed sint vobis omnia commúnia. Et distribuátur unicuíque vestrum a Præpósito vestro víctus et teguméntum; non æquáliter ómnibus, quia non æquáliter valétis omnes: sed pótius unicuíque, sicut cuique opus fúerit.', [478]),
    'f4': ('Oratiónibus instáte horis et tempóribus constitútis. In Oratório nemo áliquid agat, nisi ad quod factum est, unde et nomen accépit; ut si forte áliqui, étiam præter horas constitútas (si eis vacat) oráre volúerint, non eis sint impediménto, qui ibi áliquid agéndum putáverint. Psalmis et Hymnis cum orátis Deum: hoc versétur in corde, quod profértur in ore.', [478]),
}
def regula(day, H):
    """the reading of the Rule at Pretiosa: p. 400 (pdf 478), "Et loco Lectionis de Evangelio dicantur pro Lectione sex sequentes
    textus ex Regula B. Augustini juxta ordinem Feriarum, præmisso semper: Séquitur in Régula beáti Augustíni Epíscopi:" """
    f = A.FERIA[datetime.date.fromisoformat(day.date).weekday()]
    if f in A.REGULA: A.pretiosa_regula(day, H); return
    t, pg = REGULA_X[f]
    day.add(H, '<h>Lectio de Regula</h>\n<n>Et loco Lectionis de Evangelio dicantur pro Lectione sex sequentes textus ex Regula B. Augustini juxta ordinem Feriarum, præmisso semper:</n>\n'
            'Séquitur in Régula beáti Augustíni Epíscopi:\n' + t + ' ' + TU_FULL + '\n<r>℟.</r> Deo grátias.', [478] + pg, eye=True,
            cite=S.cite([478] + pg, machine=False) + ' — read on the page image (16 Dec 2026), the text of %s; "Tu autem..." added by the rubric p. 390 (pdf 468), text as printed p. 21 (pdf 99); p. 395 (pdf 473): "Ceteris vero diebus legendum est de Regula"' % {'f2': 'Feria II', 'f3': 'Feria III', 'f4': 'Feria IV'}[f])

OCT_DAYS = ['PRIMA DIE', 'SECUNDA DIE', 'TERTIA DIE', 'QUARTA DIE', 'QUINTA DIE']
def epi_oct_n(date):
    """which of the five days printed (Prima ... Quinta die infra Octavam, pp. 363-367): the five days of the octave said between
    7 and 12 Jan., in order - the sixth is the Holy Family's (p. 367); the book prints five sets for these five days"""
    d0 = datetime.date.fromisoformat(date); n = 0
    for k in range(7, d0.day + 1):
        d = datetime.date(d0.year, 1, k)
        fam = d.weekday() == 6 and k <= 12 or (k == 12 and datetime.date(d0.year, 1, 13).weekday() == 6)
        if not fam: n += 1
    return n

def build_epi_oct(date, e):
    """a day within the octave of the Epiphany (Infra Octavam simplicem privilegiatam): pp. 361-363 (pdf 439-441), "Per Octavam
    Epiphaniæ quando de Octava agitur", and the day's own antiphon and lessons (pp. 363-367, pdf 441-445)"""
    day = Day(date, e); bl = S.blocks(439, 445); FB = S.blocks(*EPI)
    f = A.FERIA[datetime.date.fromisoformat(date).weekday()]
    order = {'f2': 0, 'f5': 0, 'f3': 1, 'f6': 1, 'f4': 2, 'sab': 2}[f]
    n = epi_oct_n(date); i0 = idx(bl, r'^PER OCTAVAM EPIPHANIÆ QUANDO')
    a = idx(bl, r'^' + OCT_DAYS[n - 1]); b = idx(bl, r'^' + OCT_DAYS[n], a + 1) if n < 5 else idx(bl, r'^Dominica infra Octavam Epiphaniæ', a)
    ORD = 'Rubr. gen. § IX n. 1 (pp. [20]-[21]): Mon./Thu. the first three, Tue./Fri. the middle three, Wed./Sat. the last three'
    P = '; "%s" (p. %s, pdf %d)'
    def rub(pat, after=i0):
        x = bl[idx(bl, pat, after)]; return x, P % (x['t'], S.pnum(x['pg']), x['pg'])
    fi = epi_idx(FB)
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    inv = bl[idx(bl, r'^Invitatorium Christus appáruit', i0)]
    invitatory(day, H, re.sub(r'^Invitatorium\s+', '', inv['t']), [inv['pg']])
    hr, HR = rub(r'^Hymnus Hostis Heródes ímpie, ut in ij Vesperis Festi')
    hi = idx(FB, r'^Hymnus$', fi[9]); he = idx(FB, r'^Amen\.$', hi)
    hl, hp = hymn_lines(FB[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp + [hr['pg']], cite=S.cite(hp + [hr['pg']]) + HR)
    at, ap, _ = cont(bl, idx(bl, r'^Super (Psalmos|Ps\.) sola Ant\.', a, b)); ant = ant_text(re.sub(r'^Super (Psalmos|Ps\.) sola Ant\.\s*', 'Ant. ', at))   # "Super Ps." (p. 366, Quinta die)
    ps, PSR = rub(r'^Psalmi sicut in Festo, excepto Psalmo Veníte')
    ps2 = bl[idx(bl, r'^témus, qui omitti debet', i0)]; PSR = P % (ps['t'] + ' ' + ps2['t'], S.pnum(ps['pg']), ps['pg'])
    _, SPR = rub(r'^Super Psalmos singulis diebus dicatur una Antiphona')
    keys = []
    for k in range(fi[3], fi[4]):
        m = re.match(r'^Psalmus (\d+),?$', FB[k]['t'])
        if m and m.group(1) != '94': keys.append(pkeys(int(m.group(1))))
    if [PS[kk[0]]['psalm'] for kk in keys] != [28, 45, 46, 65, 71, 85, 86, 95, 96]: raise SystemExit('octave Matins psalms %s' % keys)
    super_psalmos(day, H, ant, ap[0], keys, PSR + SPR + '; the psalms printed in full on the feast, pp. 348-355 (pdf 426-433), the text from the Psalter; Rubr. gen. § XII n. 7 (p. [23]): "Psalmi ... sine interruptione dicuntur ... usque ad tertium Versum"')
    # the versicle, the responsories and the benedictions of the feast "secundum ordinem Feriarum" (p. 361)
    _, VR = rub(r'^Versiculus ante Lectiones \(nisi aliter signetur\)')
    _, BR = rub(r'^Benedictiones etiam ante Lectiones erunt dicendæ juxta ordinem Feriarum')
    noct = [idx(FB, r'^IN I NOCTURNO', fi[3]), idx(FB, r'^IN II NOCTURNO', fi[3]), idx(FB, r'^IN III NOCTURNO', fi[3]), fi[4]]
    x, y = noct[order], noct[order + 1]
    heads = [k for k in range(x, y) if re.match(r'^Psalmus (\d+),?$', FB[k]['t']) and not FB[k]['t'].startswith('Psalmus 86')] if order == 2 else \
            [k for k in range(x, y) if re.match(r'^Psalmus (\d+),?$', FB[k]['t'])]
    vi = idx(FB, r'^V\.?\s', idx(FB, r'^Ant\.', heads[-1] + 1, y), y); vt = re.sub(r'^V ', 'V. ', FB[vi]['t'])
    day.add(H, '\n'.join(vr(vt)), [FB[vi]['pg']], cite=S.cite([FB[vi]['pg']]) + '; the versicle of the feast\'s %s Nocturn' % ['I', 'II', 'III'][order] + VR + '; ' + ORD)
    FL = lessons(FB, vi + 1, y)
    LS = lessons(bl, a, b)
    if len(LS) != 3 or len(FL) != 3: raise SystemExit('%s: %d lessons, %d responsories of the feast' % (date, len(LS), len(FL)))
    bset = BEN['n%d' % (order + 1)] if order < 2 else BEN['n3_sine_hom'] + BEN['n3'][1:]
    for j, L in enumerate(LS):
        num = NUMS[j]
        benediction(day, H, bset[j], j, note=BR + '; the %s Nocturn\'s set' % ['I', 'II', 'III'][order] + ('' if order < 2 or j else ', "Si non fuerit Homilia" (no Gospel is read)'))
        add_lesson(day, H, L, num)
        F = FL[j]
        day.add(H, '<h>Responsorium %s</h>\n' % num + '\n'.join(resp_lines(F['resp'])), F['rpg'],
                cite=S.cite(F['rpg']) + '; R. %s of the feast' % NUMS[order * 3 + j] + VR + '; ' + ORD + F.get('rnote', ''))
    td = bl[idx(bl, r'^Dicatur Canticum Te Deum laudámus', i0)]
    te_deum(day, H, td['pg'])
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    va = bl[idx(bl, r'^Ante Laudes V\.', i0)]
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', va['t']))), [va['pg']])
    opening(day, H)
    il = idx(bl, r'^AD LAUDES', i0)
    lt, lp, k = cont(bl, il + 1)
    m = re.match(r'^Super Psalmos sola Ant\.\s*(.*?)\s*(Psalmus Dóminus regnávit cum ceteris, pag\. 11\.)$', lt)
    if not m: raise SystemExit('octave Lauds: ' + lt)
    lant = m.group(1)
    super_psalmos(day, H, lant, lp[0], [[kk] for kk in LAUDS_I], '; "Super Psalmos sola Ant. ... %s" (p. 361, pdf 439); %s' % (m.group(2), LAUDS_RUB))
    ci = idx(bl, r'^Capitulum Isaiæ 60', il); ct, cp, k = cont(bl, ci + 1)
    day.add(H, cap_text(bl[ci]['t'], ct), [bl[ci]['pg']] + cp)
    hi = idx(bl, r'^Hymnus$', k); he = idx(bl, r'^Amen\.$', hi)
    hl, hp = hymn_lines(bl[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    fv = FB[idx(FB, r'^V\. Adoráte Dóminum\. R\. In aula sancta ejus', fi[4])]
    day.add(H, '\n'.join(vr(fv['t'])), [fv['pg']], cite=S.cite([fv['pg']]) + '; the versicle of the feast\'s Lauds (p. 358): the octave\'s page (p. 362, pdf 440) prints none after the hymn, and Rubr. gen. § XII n. 7 (p. [23]) gives "infra Octavas ... ad Laudes ... Capitulum, Hymnus, Versiculus et Antiphona ad Benedictus ... aut ex Proprio, aut de Communi"')
    day.question(H, 'Versiculus', 'Within the octave of the Epiphany the Lauds page (p. 362, pdf 440) prints no versicle after the hymn.', 'Brev. S.O.P. 1924, pp. 358, 362 (pdf 436, 440); Rubr. gen. § XII n. 7 (p. [23])',
                 status='settled', ruling='From the book: § XII n. 7 (p. [23]) requires "Capitulum, Hymnus, Versiculus et Antiphona ad Benedictus" within octaves; the versicle of the feast\'s Lauds (p. 358) is said. Lead to confirm.')
    bt, bp, bi = piece_after(bl, r'^Ad Benedictus vel ad Memoriam in Laudibus Ant', he, he + 4)
    benedictus(day, H, ant_text(re.sub(r'^Ad Benedictus vel ad Memoriam in Laudibus Ant\.\s*', 'Ant. ', bt)), bp[0])
    oi = idx(bl, r'^Oratio$', bi); ot, op, k = cont(bl, oi + 1)
    feast_or = (ot, [bl[oi]['pg']] + op)
    oratio(day, H, ot, feast_or[1])
    mr, MR = rub(r'^¶ Per Octavam Epiphaniæ fiat quotidie Memoria de B\. Maria')
    want = [m_['kind'] for m_ in e['laudes']['memoriae']]
    if want != ['bvmNat'] and want != ['bvm']:
        if [m_.get('title') for m_ in e['laudes']['memoriae']] != ['De B. Maria V.']: raise SystemExit('%s Lauds memoriae %s' % (date, want))
    mi = idx(bl, r'^Ad Memoriam de B\. Maria Virgine in Laudibus Ant', mr and i0)
    mt, mp, k = cont(bl, mi); vi = idx(bl, r'^V\.?\s', k); oi2 = idx(bl, r'^Oratio$', vi); ot2, op2, _ = cont(bl, oi2 + 1)
    memoria(day, H, 'de B. Maria Virgine', ant_text(re.sub(r'^Ad Memoriam de B\. Maria Virgine in Laudibus Ant\.\s*', 'Ant. ', mt)), bl[vi]['t'], ot2,
            mp + [bl[vi]['pg'], bl[oi2]['pg']] + op2)
    day.k[day.h[H][-1][0]] += MR
    conclusion(day, H)
    # ---------------- Prime
    _, HRR = rub(r'^¶ Ad Horas Psalmi de Dominica, ad Primam tamen ut in Festis')
    _, PRC = rub(r'^Preces non dicuntur')
    pa = bl[idx(bl, r'^Ant\. Ante lucíferum', idx(bl, r'^AD PRIMAM', i0))]
    prime(day, ant_text(pa['t']), pa['pg'], pverse='epi', pret_rule=True)
    day.k[day.h['Prima'][2][0]] += HRR + PRC
    # ---------------- Terce, Sext, None: "Omnia ut in Festo Epiphaniæ, pag. 358-359" (p. 362)
    _, OM = rub(r'^Omnia ut in Festo Epiphaniæ, pag\. 358-359')
    fants = numbered_ants(FB, fi[4], end=idx(FB, r'^Capitulum', fi[4]))
    for H, x, y, an in (('Tertia', fi[6], fi[7], 1), ('Sexta', fi[7], fi[8], 2), ('Nona', fi[8], fi[9], 4)):
        ci = idx(FB, r'^Capitulum', x, y); ct, cp, k = cont(FB, ci + 1); cap = (FB[ci]['t'], ct, [FB[ci]['pg']] + cp)
        ri = idx(FB, r'^R\.\s', k, y); rt, rp, k = cont(FB, ri)
        vi = idx(FB, r'^V\.\s', k, y)
        little_hour(day, H, fants[an][0], fants[an][1], cap, (rt, rp), (FB[vi]['t'], [FB[vi]['pg']]), feast_or, resp_cite='; ' + RESP_RUB)
        day.k[day.h[H][2][0]] += OM + HRR
    # ---------------- Vespers
    H = 'Vespera'
    nxt = (datetime.date.fromisoformat(date) + datetime.timedelta(1))
    if e['vesperae']['of'] == 'next':
        # h1: the Vespers of the following day: the I Vespers of the Holy Family (the Saturday before it, p. 367, pdf 445) or of the
        # octave day (12 Jan., p. 376, pdf 454)
        if nxt.weekday() == 6 and 7 <= nxt.day <= 12:
            vespers1_fam(day); return day
        if nxt.day != 13: raise SystemExit('%s: the Vespers of the following day are not built yet' % date)
    opening(day, H)
    if e['vesperae']['of'] == 'next':
        OB = S.blocks(454, 454); o1 = idx(OB, r'^AD I VESPERAS', idx(OB, r'^IN OCTAVA EPIPHANIÆ'))
        x = OB[idx(OB, r'^Psalmus Dixit Dóminus cum ceteris, Ant\. Ante lucíferum', o1)]
        VPR = '; "%s" (p. %s, pdf %d)' % (x['t'], S.pnum(x['pg']), x['pg'])
    else: _, VPR = rub(r'^Psalmi, Antiphona super Psalmos, Capitulum et Hymnus ut in ij Vesperis Festi')
    heads = [k for k in range(fi[9], fi[10]) if re.match(r'^Psalmus (\d+)$', FB[k]['t'])]
    vai = idx(FB, r'^Ant\.', heads[-1], fi[10]); vat, vap, _ = cont(FB, vai)
    super_psalmos(day, H, ant_text(vat), vap[0], [pkeys(int(re.match(r'^Psalmus (\d+)$', FB[k]['t']).group(1))) for k in heads],
                  VPR + '; Psalms 109, 110, 111, 112, 116 as printed on the feast, pp. 359-360 (pdf 437-438), the text from the Psalter')
    ci = idx(FB, r'^Capitulum Isaiæ 60', vai, fi[10]); ct, cp, k = cont(FB, ci + 1)
    day.add(H, cap_text(FB[ci]['t'], ct), [FB[ci]['pg']] + cp, cite=S.cite([FB[ci]['pg']] + cp) + VPR)
    hi = idx(FB, r'^Hymnus$', k, fi[10]); he = idx(FB, r'^Amen\.$', hi, fi[10])
    hl, hp = hymn_lines(FB[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp, cite=S.cite(hp) + VPR)
    if e['vesperae']['of'] == 'next':
        # the octave day's I Vespers: the V. of the feast's II Vespers (p. 360, pdf 438), its own Magnificat and prayer (p. 376); no
        # Memoria: "Omittuntur Preces et Memoria de B. Maria V." (p. 376, pdf 454); the engine gives none
        vv = FB[idx(FB, r'^V\. Reges Tharsis', he, fi[10])]
        day.add(H, '\n'.join(vr(vv['t'])), [vv['pg'], x['pg']], cite=S.cite([vv['pg'], x['pg']]) + VPR)
        mt, mp, mi = piece_after(OB, r'^Ad Magnificat Ant\. Baptízat miles', o1, len(OB))
        magnificat(day, H, ant_text(mt), mp[0])
        oi = idx(OB, r'^Oratio$', mi); ot, op, k = cont(OB, oi + 1)
        if not ot.startswith('Deus, cujus Unigénitus'): raise SystemExit('12 Jan. Vespers: the prayer ' + ot[:20])
        oratio(day, H, ot, [OB[oi]['pg']] + op)
        if e['vesperae']['memoriae']: raise SystemExit('%s Vespers memoriae %s' % (date, e['vesperae']['memoriae']))
        if not OB[k]['t'].startswith('Completorium Octavæ'): raise SystemExit('12 Jan.: Completorium Octavæ')
        conclusion(day, H)
        epi_compline(day)
        return day
    vv = bl[idx(bl, r'^V\.? Reges Tharsis', idx(bl, r'^AD VESPERAS', i0))]
    day.add(H, '\n'.join(vr(re.sub(r'^V ', 'V. ', vv['t']))), [vv['pg']])
    mt, mp, mi = piece_after(bl, r'^Ad Magnificat, vel ad Memoriam in Vesperis Ant', i0, i0 + 80)
    magnificat(day, H, ant_text(re.sub(r'^Ad Magnificat, vel ad Memoriam in Vesperis Ant\.\s*', 'Ant. ', mt)), mp[0])
    oi = idx(bl, r'^Oratio$', mi); ot, op, k = cont(bl, oi + 1)
    oratio(day, H, ot, [bl[oi]['pg']] + op)
    if [m_.get('title') for m_ in e['vesperae']['memoriae']] != ['De B. Maria V.']: raise SystemExit('%s Vespers memoriae' % date)
    mi = idx(bl, r'^Ad Memoriam de B\. Maria Virgine in Vesperis Ant', k)
    mt, mp, k = cont(bl, mi); vi = idx(bl, r'^V\.?\s', k); oi2 = idx(bl, r'^Oratio$', vi); ot2, op2, _ = cont(bl, oi2 + 1)
    memoria(day, H, 'de B. Maria Virgine', ant_text(re.sub(r'^Ad Memoriam de B\. Maria Virgine in Vesperis Ant\.\s*', 'Ant. ', mt)),
            re.sub(r'^V ', 'V. ', bl[vi]['t']), ot2, mp + [bl[vi]['pg'], bl[oi2]['pg']] + op2)
    day.k[day.h[H][-1][0]] += MR
    conclusion(day, H)
    epi_compline(day)
    return day

# ------------------------------------------------------------------ h1 (16 Dec 2026): the Holy Family (pp. 367-376, pdf 445-454) and
# the octave day of the Epiphany (pp. 376-382, pdf 454-460)
FAM = (445, 454)
DOX_FAM = ['Jesu, tuis obédiens', 'Qui factus es paréntibus,', 'Cum Patre summo ac Spíritu', 'Semper tibi sit glória.', 'Amen.']
DOX_FAM_CITE = ('the strophe Jesu, tuis obédiens (pp. 368, 375, pdf 446, 453, read on the page image 16 Dec 2026): "Sic terminantur Hymni ad '
                'Completorium et per Horas" (p. 368, pdf 446, after the hymn of the I Vespers); the Epiphany strophe is said "nisi aliter '
                'notetur" (p. 347, pdf 425)')
FAM_DAYS = ('fam',)
def fam_idx(bl):
    i0 = idx(bl, r'^SANCTÆ FAMILIÆ JESU, MARIÆ, JOSEPH'); iv = idx(bl, r'^AD I VESPERAS', i0); im = idx(bl, r'^AD MATUTINUM', iv)
    il = idx(bl, r'^AD LAUDES', im); i3 = idx(bl, r'^AD TERTIAM', il); i6 = idx(bl, r'^AD SEXTAM', i3); i9 = idx(bl, r'^AD NONAM', i6)
    i2v = idx(bl, r'^AD II VESPERAS', i9); iend = idx(bl, r'^IN OCTAVA EPIPHANIÆ', i2v)
    return i0, iv, im, il, i3, i6, i9, i2v, iend

def strophes(txt, starts):
    """a hymn the reader gives as one block -> one line per strophe, split before each first word of a strophe (read on the page)"""
    out = [txt]
    for s in starts:
        i = out[-1].find(' ' + s)
        if i < 0: raise SystemExit('hymn: strophe "%s" not found' % s)
        out[-1:] = [out[-1][:i], out[-1][i + 1:]]
    return out

def fam_vesp_parts(bl, iv, im):
    """chapter, hymn and versicle of the I Vespers of the Holy Family (pp. 367-368, pdf 445-446), said again at the II Vespers"""
    ci = idx(bl, r'^Capitulum Luc\. 2', iv, im); ct, cp, k = cont(bl, ci + 1)
    hi = idx(bl, r'^Hymnus$', k, im); hb = bl[hi + 1]
    if not hb['t'].startswith('O lux béata cælitum') or not hb['t'].endswith('Semper tibi sit glória. Amen.'): raise SystemExit('Holy Family hymn')
    hl = strophes(hb['t'], ['María, dives grátia', 'Tuque ex vetústis', 'De stirpe Jesse', 'Dum sol redux', 'Qua vestra sedes', 'Jesu, tuis obédiens', 'Amen.'])
    rb = bl[hi + 2]
    if rb['t'] != 'Sic terminantur Hymni ad Completorium et per Horas.': raise SystemExit('Holy Family: ' + rb['t'])
    vi = idx(bl, r'^V\. Beáti qui hábitant', hi, im)
    return (bl[ci]['t'], ct, [bl[ci]['pg']] + cp), (hl, [hb['pg']], rb), (bl[vi]['t'], [bl[vi]['pg']]), k

def fam_compline(day):
    """"Completorium Octavæ" (p. 368, pdf 446; p. 376, pdf 454): the Compline of the octave of the Epiphany, the hymn ending with the
    strophe of the Holy Family"""
    epi_compline(day, dox='fam')

def vespers1_fam(day):
    """the Saturday (9 Jan. 2027): the I Vespers of the Holy Family (pp. 367-368, pdf 445-446) with the Memoria of the octave"""
    bl = S.blocks(*FAM); H = 'Vespera'
    i0, iv, im = fam_idx(bl)[:3]
    opening(day, H)
    at, ap, k = cont(bl, iv + 1); pr = bl[k]
    if not at.startswith('Ant. Jacob autem') or pr['t'] != 'Psalmus Laudáte púeri cum ceteris, pag. 45': raise SystemExit('Holy Family I Vespers: ' + pr['t'])
    pss = [x for x in A.section_psalms(SEC[('dom', 'vesp1td')], 'pa') if not x[0].startswith('C:')]
    if [PS[x[0]]['psalm'] for x in pss] != [112, 116, 145, 146, 147]: raise SystemExit('I Vespers psalms')
    super_psalmos(day, H, ant_text(at), ap[0], [[x[0]] for x in pss],
                  '; the one antiphon and "%s" (p. 367, pdf 445): In totis duplicibus ad I Vesperas, pp. 45-47 (pdf 123-125)' % pr['t'])
    cap, hy, vv, k = fam_vesp_parts(bl, iv, im)
    day.add(H, cap_text(cap[0], cap[1]), cap[2])
    rt, rp, _ = cont(bl, idx(bl, r'^R\. Descéndit Jesus cum Paréntibus', iv, im))
    day.add(H, '<h>Responsorium</h>\n' + '\n'.join(resp_lines(rt)), rp)
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hy[0]) + '\n<n>%s</n>' % hy[2]['t'], hy[1] + [hy[2]['pg']],
            cite=S.cite(hy[1] + [hy[2]['pg']]) + '; one line to a strophe, as printed')
    day.add(H, '\n'.join(vr(vv[0])), vv[1])
    mt, mp, mi = piece_after(bl, r'^Ad Magnif\. Ant\. Verbum caro', iv, im)
    magnificat(day, H, ant_text(mt), mp[0])
    oi = idx(bl, r'^Oratio$', mi, im); ot, op, k = cont(bl, oi + 1)
    m = re.match(r'^(.*?Qui vivis\.)\s*(Deinde fiat Memoria de Octava Epiphaniæ:)$', ot)     # the rubric read into the prayer's block
    if not m: raise SystemExit('Holy Family I Vespers prayer: ' + ot[-60:])
    oratio(day, H, m.group(1), [bl[oi]['pg']] + op[:1])
    want = [(m_['kind'], m_.get('key')) for m_ in day.e['vesperae']['memoriae']]
    if want != [('praecedentis', 'Epi')]: raise SystemExit('%s Vespers memoriae %s' % (day.date, want))
    mi_ = idx(bl, r'^Deinde fiat Memoria de Octava Epiphaniæ:$', oi, im); mr = bl[mi_]
    memoria(day, H, *memoria_printed(bl, mi_, im, 'de Octava Epiphaniæ'))
    day.k[day.h[H][-1][0]] += '; "%s" (p. %s, pdf %d)' % (mr['t'], S.pnum(mr['pg']), mr['pg'])
    co = bl[idx(bl, r'^Completorium Octavæ\.$', mi_, im)]
    conclusion(day, H)
    fam_compline(day)
    li = day.h['Completorium'][0][0]; day.k[li] = (day.k.get(li) or '') + '; "%s" (p. %s, pdf %d)' % (co['t'], S.pnum(co['pg']), co['pg'])

def bvm_common_psalm(n):
    """the verses of psalm n as printed in In Festis B. Mariæ V. (labels, pp. 2*-8*), for the check against the Psalter"""
    x = src24.unit('labels_1924_commune', 'in_festis_b_mariae_virginis'); out = []; on = False
    for lab, t in x['bl']:
        if re.search(r'(^|\s)Psalmus %d$' % n, t.strip()): on = True; continue
        if on and lab == 'mat.psalm': out.append(t)
        elif on and out: break
    return out

def build_fam(date, e):
    """the Sunday within the octave of the Epiphany: the Holy Family, Totum Duplex (pp. 367-376, pdf 445-454)"""
    day = Day(date, e); bl = [dict(x) for x in S.blocks(*FAM)]
    for x in bl:      # the reader's "Lectið vij", "Léctio viij" (pdf 451) for the numbered lessons
        x['t'] = re.sub(r'^(Lectið|Léctio) ([ijvx]+)\b', r'Lectio \2', x['t'])
    i0, iv, im, il, i3, i6, i9, i2v, iend = fam_idx(bl)
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    inv = bl[im + 1]
    if not inv['t'].startswith('Invit. Christum, Dei Fílium'): raise SystemExit('Holy Family invitatory')
    invitatory(day, H, re.sub(r'^Invit\.\s+', '', inv['t']), [inv['pg']])
    hi = idx(bl, r'^Hymnus$', im)
    # the hymn's second column carries, in one block, the end of the hymn and the antiphons, the rubric and the versicle of the
    # I Nocturn (p. 369, pdf 447, read on the page image)
    h2 = bl[hi + 2]['t']; m = re.match(r'^(.*?Flámine regnas\. Amen\.)\s+IN I NOCTURNO\s+(.*)$', bl[hi + 1]['t'] + ' ' + h2)
    if not m: raise SystemExit('Holy Family Matins hymn')
    hl = strophes(m.group(1), ['Num juvet Summo', 'Grátius nobis', 'Nili ab extrémis', 'Arte, qua Joseph', 'Irriget sudor', 'Assidet Nato',
                               'O neque expértes', 'Démite his fastus', 'Sit tibi, Jesu', 'Amen.'])
    hp = [bl[hi + 1]['pg'], bl[hi + 2]['pg']]
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp, cite=S.cite(hp) + '; one line to a strophe, as printed')
    m2 = re.match(r'^(Ant\. Cum indúcerent .*?benedíxit Deum\.)\s+(Psalmi trium Nocturnorum ut in Communi Festorum B\. Mariæ Virg\., pag\. 2\*\.)\s+'
                  r'(Ant\. Ut perfecérunt .*?Názareth\.)\s+(Ant\. Puer autem .*?erat in illo\.)\s+V (Propter nos .*)$', m.group(2))
    if not m2: raise SystemExit('Holy Family I Nocturn: ' + m.group(2)[:80])
    PR = '; "%s" (p. 369, pdf 447)' % m2.group(2)
    n1 = [(ant_text(m2.group(1)), hp[1]), (ant_text(m2.group(3)), hp[1]), (ant_text(m2.group(4)), hp[1])]
    noct = [idx(bl, r'^De Epístola beáti Pauli Apóstoli ad Colossénses', im), idx(bl, r'^IN II NOCTURNO', im), idx(bl, r'^IN III NOCTURNO', im), il]
    PSN = [[8, 18, 23], [44, 45, 86], [95, 96, 97]]
    for nn in range(3):
        a, b = noct[nn], noct[nn + 1]
        if nn == 0: ants = n1; vt, vpg = 'V. ' + m2.group(5), hp[1]; first_l = a
        else:
            ants = []; k = a + 1
            while len(ants) < 3:
                ai = idx(bl, r'^Ant\.', k, b); at, ap, k = cont(bl, ai); ants.append((ant_text(at), ap[0]))
            vi = idx(bl, r'^V\.?\s', k, b); vt, vpg = re.sub(r'^V ', 'V. ', bl[vi]['t']), bl[vi]['pg']; first_l = vi + 1
        for j, n in enumerate(PSN[nn]):
            r = check_printed(n, bvm_common_psalm(n))
            if r < 0.9: raise SystemExit('Ps %d of the Commune B. M. V. differs (%.2f)' % (n, r))
            la, en, pg = prow(pkeys(n), ants[j][0], ants[j][1], printed=[1902])
            hd = '<h>In %s Nocturno</h>\n' % ['I', 'II', 'III'][nn] if j == 0 else ''
            c = S.cite(pg) + '; the psalm of In Festis B. Mariæ V., %s Nocturn (pp. 2*-8*, pdf 1902-1908; the labelled Commune compared with the Psalter), the text from the Psalter' % ['I', 'II', 'III'][nn]
            day.add(H, hd + la, pg, cite=c + (PR if nn == 0 and j == 0 else ''), en=hd + en)
        day.add(H, '\n'.join(vr(vt)), [vpg], cite=S.cite([vpg]) + (' (the reader\'s "V" for "V.")' if nn == 0 else ''))
        LS = lessons(bl, first_l, b)
        if len(LS) != 3: raise SystemExit('Holy Family Nocturn %d: %d lessons' % (nn + 1, len(LS)))
        bset = BEN['n%d' % (nn + 1)] if nn < 2 else BEN['n3']
        for j, L in enumerate(LS):
            num = NUMS[nn * 3 + j]
            if L['n'] != num: raise SystemExit('Holy Family lesson %s read as %s' % (num, L['n']))
            benediction(day, H, bset[j], j)
            add_lesson(day, H, L, num)
            add_resp(day, H, L, num)
    te_deum(day, H)
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    va = idx(bl, r'^Ante Laudes V\.', noct[2], il + 1)
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', bl[va]['t']))), [bl[va]['pg']])
    opening(day, H)
    ph = bl[idx(bl, r'^ET PER HORAS ANTIPHONÆ', il)]; pd = bl[idx(bl, r'^Psalmi de Dominica I loco\.$', il)]
    ants = numbered_ants(bl, il, end=idx(bl, r'^Capitulum', il))
    ants[0] = (re.sub(r'\s*Psalmi de Dominica I loco\.$', '', ants[0][0]), ants[0][1])
    lauds_psalms(day, H, ants, '; "%s" (p. %s, pdf %d); "%s" (p. 374)' % (pd['t'], S.pnum(pd['pg']), pd['pg'], ph['t']))
    ci = idx(bl, r'^Capitulum Luc\. 2', il, i3); ct, cp, k = cont(bl, ci + 1)
    lauds_cap = (bl[ci]['t'], ct, [bl[ci]['pg']] + cp)
    day.add(H, cap_text(*lauds_cap[:2]), lauds_cap[2])
    hi = idx(bl, r'^Hymnus$', k, i3); he = idx(bl, r'^Amen\.$', hi, i3)
    hl, hp = hymn_lines(bl[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vi = idx(bl, r'^V\.\s', he, i3); day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    bt, bp, bi = piece_after(bl, r'^Ad Bened\. Ant', vi, i3)
    benedictus(day, H, ant_text(bt), bp[0])
    oi = idx(bl, r'^Oratio$', bi, i3); ot, op, k = cont(bl, oi + 1)
    feast_or = (ot, [bl[oi]['pg']] + op)
    oratio(day, H, ot, feast_or[1])
    want = [(m_['kind'], m_.get('key')) for m_ in e['laudes']['memoriae']]
    if want != [('octave', 'Epi')]: raise SystemExit('%s Lauds memoriae %s' % (date, want))
    mr = idx(bl, r'^Ad Memoriam Octavæ:$', k, i3)
    ma = list(memoria_printed(bl, mr, i3, 'de Octava Epiphaniæ'))
    m = re.match(r'^(.*?Per eúmdem\.)\s+(Ad Horas Psalmi de Dominica.*)$', ma[3])        # the rubric after it read into the prayer's block
    if not m: raise SystemExit('Holy Family Lauds Memoria: ' + ma[3][-60:])
    ma[3] = m.group(1)
    memoria(day, H, *ma)
    day.k[day.h[H][-1][0]] += '; "Ad Memoriam Octavæ:" (p. 375, pdf 453)'
    conclusion(day, H)
    hr = bl[idx(bl, r'^Ad Horas Psalmi de Dominica, ad Primam tamen ut in Festis; et ad eam in Responsorio V\. Qui Maríæ', k, i3)]
    HR = '; "%s" (p. %s, pdf %d)' % (hr['t'], S.pnum(hr['pg']), hr['pg'])
    # ---------------- Prime
    prime(day, ants[0][0], ants[0][1], nat_dox_on='fam', pverse='fam')
    day.k[day.h['Prima'][2][0]] += HR
    # ---------------- Terce, Sext, None
    for H, x, y, an in (('Tertia', i3, i6, 1), ('Sexta', i6, i9, 2), ('Nona', i9, i2v, 4)):
        ci = idx(bl, r'^Capitulum', x, y); ct, cp, k = cont(bl, ci + 1); cap = (bl[ci]['t'], ct, [bl[ci]['pg']] + cp)
        ri = idx(bl, r'^R\.\s', k, y); rt, rp, k = cont(bl, ri)
        vi = idx(bl, r'^V\.\s', k, y)
        if idx(bl, r'^Oratio', vi, y) is not None: raise SystemExit('Holy Family %s: an Oratio printed' % H)
        little_hour(day, H, ants[an][0], ants[an][1], cap, (rt, rp), (bl[vi]['t'], [bl[vi]['pg']]), feast_or, nat_dox_on='fam', resp_cite='; ' + RESP_RUB)
        day.k[day.h[H][-2][0]] += '; the prayer of Lauds (Rubr. gen. § XII n. 6, p. [23]: "Ad Tertiam, Sextam et Nonam Capitulum, Responsorium breve et Oratio sumuntur ex Proprio")'
        day.k[day.h[H][2][0]] += HR
    # ---------------- II Vespers: "Super Psalmos unius Virginis prima Ant. Laudum. Capitulum et Hymnus ut in I Vesperis." (p. 376)
    H = 'Vespera'
    opening(day, H)
    vr0 = bl[idx(bl, r'^Super Psalmos unius Virginis prima Ant\. Laudum\. Capitulum et Hymnus ut in I Vesperis\.$', i2v, iend)]
    VR0 = '; "%s" (p. %s, pdf %d)' % (vr0['t'], S.pnum(vr0['pg']), vr0['pg'])
    keys = []
    for n in (109, 112, 121, 126, 147):
        r = check_printed(n, commune_verses('commune_unius_virginis_martyris', n, 'v2.psalm'))
        if r < 0.9: raise SystemExit('Ps %d of the Commune of a Virgin differs (%.2f)' % (n, r))
        keys.append(pkeys(n))
    super_psalmos(day, H, ants[0][0], ants[0][1], keys, VR0 + ': the II Vespers of the Commune unius Virginis, p. 110* (pdf 2010), Psalms 109, '
                  '112, 121, 126, 147 (the labelled Commune, compared with the Psalter), the text from the Psalter')
    cap, hy, vv, _ = fam_vesp_parts(bl, iv, im)
    day.add(H, cap_text(cap[0], cap[1]), cap[2] + [vr0['pg']], cite=S.cite(cap[2] + [vr0['pg']]) + VR0)
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hy[0]), hy[1] + [vr0['pg']], cite=S.cite(hy[1] + [vr0['pg']]) + VR0 + '; one line to a strophe, as printed')
    vi = idx(bl, r'^V\. Ponam', vr0 and i2v, iend); day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    mt, mp, mi = piece_after(bl, r'^Ad Magnif\. Ant\. María autem', vi, iend)
    m = re.match(r'^(.*?)\s+(Deinde fiat Memoria Octavæ ut in I Vesperis\.)$', mt)       # the rubric read into the antiphon's block
    if not m: raise SystemExit('Holy Family II Vespers: ' + mt)
    magnificat(day, H, ant_text(m.group(1)), mp[0])
    oratio(day, H, feast_or[0], feast_or[1], cite=S.cite(feast_or[1]) + '; the prayer of the feast (p. 375): none printed at the II Vespers')
    want = [(m_['kind'], m_.get('key')) for m_ in e['vesperae']['memoriae']]
    if want != [('sequentis', 'Epi')]: raise SystemExit('%s Vespers memoriae %s' % (date, want))
    mr = bl[idx(bl, r'^Deinde fiat Memoria Octavæ ut in I Vesperis\.$', mi, iend)]
    memoria(day, H, *memoria_printed(bl, idx(bl, r'^Deinde fiat Memoria de Octava Epiphaniæ:$', iv), im, 'de Octava Epiphaniæ'))
    day.k[day.h[H][-1][0]] += '; the Memoria of the I Vespers, p. 368 (pdf 446)'
    day.k[day.h[H][-1][0]] += '; "%s" (p. %s, pdf %d)' % (mr['t'], S.pnum(mr['pg']), mr['pg'])
    conclusion(day, H)
    fam_compline(day)
    return day

def build_epi_oct8(date, e):
    """13 January: the octave day of the Epiphany, Simplex, nine lessons (pp. 376-382, pdf 454-460)"""
    day = Day(date, e); OB = S.blocks(454, 460); FB = S.blocks(*EPI)
    i0 = idx(OB, r'^IN OCTAVA EPIPHANIÆ'); im = idx(OB, r'^AD MATUTINUM', i0); il = idx(OB, r'^AD LAUDES', im)
    ip = idx(OB, r'^AD PRETIOSA', il); i1 = idx(OB, r'^AD PRIMAM', ip); i3 = idx(OB, r'^AD TERTIAM', i1); i6 = idx(OB, r'^AD SEXTAM', i3)
    i9 = idx(OB, r'^AD NONAM', i6); i2v = idx(OB, r'^AD II VESPERAS', i9); iend = idx(OB, r'^DE HEBDOMADA', i2v)
    fi = epi_idx(FB)
    P = '; "%s" (p. %s, pdf %d)'
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    inv = OB[im + 1]
    if not inv['t'].startswith('Invitatorium Christus appáruit'): raise SystemExit('13 Jan. invitatory')
    invitatory(day, H, re.sub(r'^Invitatorium\s+', '', inv['t']), [inv['pg']])
    hi = idx(OB, r'^Hymnus$', im); he = idx(OB, r'^Amen\.$', hi)
    hl, hp = hymn_lines(OB[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    pr = OB[idx(OB, r'^Psalmi, Antiphonæ et Versiculi trium Nocturnorum ut in Festo, exceptis Psalmo Veníte', he)]
    PR = P % (pr['t'], S.pnum(pr['pg']), pr['pg'])
    fn = [idx(FB, r'^IN I NOCTURNO', fi[3]), idx(FB, r'^IN II NOCTURNO', fi[3]), idx(FB, r'^IN III NOCTURNO', fi[3]), fi[4]]
    on = [idx(OB, r'^IN I NOCTURNO', he), idx(OB, r'^IN II NOCTURNO', he), idx(OB, r'^IN III NOCTURNO', he), idx(OB, r'^Ante Laudes V\.', he)]
    for nn in range(3):
        a, b = fn[nn], fn[nn + 1]
        heads = [k for k in range(a, b) if re.match(r'^Psalmus (\d+),?$', FB[k]['t'])]
        if nn == 2:
            # "loco Psalmi Veníte exsultémus dicatur sequens Psalmus Fundaménta" (p. 354, pdf 432), with its Ant. Homo natus
            heads = [k for k in heads if not FB[k]['t'].startswith('Psalmus 94')]
        nums = [int(re.match(r'^Psalmus (\d+)', FB[k]['t']).group(1)) for k in heads]
        if nums != [[28, 45, 46], [65, 71, 85], [86, 95, 96]][nn]: raise SystemExit('13 Jan. Nocturn %d psalms %s' % (nn + 1, nums))
        for j, k in enumerate(heads):
            ai = idx(FB, r'^Ant\.', k + 1); at, ap, _ = cont(FB, ai)
            if nums[j] == 86 and not at.startswith('Ant. Homo natus est in ea'): raise SystemExit('13 Jan.: Ant. Homo')
            la, en, pg = prow(pkeys(nums[j]), ant_text(at), ap[0], printed=[FB[k]['pg'], pr['pg']])
            c = S.cite(pg) + '; the psalm and antiphon of the feast, %s Nocturn (pp. 348-355, pdf 426-433), the text from the Psalter' % ['I', 'II', 'III'][nn] + \
                (PR if j == 0 else '') + ('; Ps 86 with Ant. Homo in place of Ps 94 (p. 354, pdf 432)' if nums[j] == 86 else '')
            hd = '<h>In %s Nocturno</h>\n' % ['I', 'II', 'III'][nn] if j == 0 else ''
            day.add(H, hd + la, pg, cite=c, en=hd + en)
        ai = idx(FB, r'^Ant\.', heads[-1] + 1, b)
        vi = idx(FB, r'^V\.?\s', ai, b); vt = re.sub(r'^V ', 'V. ', FB[vi]['t'])
        day.add(H, '\n'.join(vr(vt)), [FB[vi]['pg'], pr['pg']], cite=S.cite([FB[vi]['pg'], pr['pg']]) + '; the versicle of the feast\'s %s Nocturn' % ['I', 'II', 'III'][nn] + PR)
        LS = lessons(OB, on[nn] + 1, on[nn + 1])
        if len(LS) != 3: raise SystemExit('13 Jan. Nocturn %d: %d lessons' % (nn + 1, len(LS)))
        bset = BEN['n%d' % (nn + 1)] if nn < 2 else BEN['n3']
        for j, L in enumerate(LS):
            num = NUMS[nn * 3 + j]
            if L['n'] != num: raise SystemExit('13 Jan. lesson %s read as %s' % (num, L['n']))
            benediction(day, H, bset[j], j)
            add_lesson(day, H, L, num)
            add_resp(day, H, L, num)
    te_deum(day, H)
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    va = on[3]
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', OB[va]['t']))), [OB[va]['pg']])
    opening(day, H)
    ph = OB[idx(OB, r'^ET PER HORAS ANTIPHONÆ', il)]
    ants = numbered_ants(OB, il, end=idx(OB, r'^Capitulum', il))
    a1, a1p, _ = cont(OB, idx(OB, r'^(I|1)\. Véterem hóminem', il))
    m = re.search(r'\s(Psalmus Dóminus regnávit, cum ceteris, pag\. )(11|II)\.$', a1)       # the reader's "pag. II." (p. 380: "pag. 11.")
    if not m or len(ants) != 5: raise SystemExit('13 Jan. Lauds antiphons')
    lauds_psalms(day, H, ants, '; "%s11." (p. 380, pdf 458); "%s" (p. 380); the reader\'s "I." for the number 1' % (m.group(1), ph['t']))
    ci = idx(OB, r'^Capitulum Isa\. 60', il, ip); ct, cp, k = cont(OB, ci + 1)
    day.add(H, cap_text(OB[ci]['t'], ct), [OB[ci]['pg']] + cp)
    hi = idx(OB, r'^Hymnus$', k, ip); he = idx(OB, r'^Amen\.$', hi, ip)
    hl, hp = hymn_lines(OB[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vi = idx(OB, r'^V\.\s', he, ip); day.add(H, '\n'.join(vr(OB[vi]['t'])), [OB[vi]['pg']])
    bt, bp, bi = piece_after(OB, r'^Ad Benedictus Ant', vi, ip)
    benedictus(day, H, ant_text(bt), bp[0])
    oi = idx(OB, r'^Oratio$', bi, ip); ot, op, k = cont(OB, oi + 1)
    feast_or = (ot, [OB[oi]['pg']] + op)
    oratio(day, H, ot, feast_or[1])
    if e['laudes']['memoriae']: raise SystemExit('13 Jan. Lauds: the engine gives Memoriae')
    conclusion(day, H)
    pc = OB[idx(OB, r'^¶ Præcedens Oratio dicatur etiam ad Tertiam, Sextam et Nonam', oi, ip)]
    PC = P % (pc['t'], S.pnum(pc['pg']), pc['pg'])
    # ---------------- Prime, Pretiosa with the Gospel printed (p. 381)
    gi = idx(OB, r'^Secúndum Joánnem C\. I$', ip, i1); gt, gp, _ = cont(OB, gi + 1)
    hr = OB[idx(OB, r'^¶ Ad Horas Psalmi Dominicales, ad Primam tamen ut in Festis', gi, i1)]
    pp_ = cont(OB, i1 + 1)[0]
    if pp_ != 'Capitulum Regi sæculórum immortáli, R. Jesu Christe cum V. Qui apparuísti hódie, et Oratio In hac hora.': raise SystemExit('13 Jan. Prime: ' + pp_)
    prime(day, ants[0][0], ants[0][1], pverse='epi', pret_gospel=(OB[gi]['t'], gt, [OB[gi]['pg']] + gp))
    day.k[day.h['Prima'][2][0]] += P % (hr['t'], S.pnum(hr['pg']), hr['pg']) + '; "%s" (p. 381, pdf 459)' % pp_
    # ---------------- Terce, Sext, None
    for H, x, y, an in (('Tertia', i3, i6, 1), ('Sexta', i6, i9, 2), ('Nona', i9, i2v, 4)):
        ci = idx(OB, r'^Capitulum', x, y); ct, cp, k = cont(OB, ci + 1); cap = (OB[ci]['t'], ct, [OB[ci]['pg']] + cp)
        ri = idx(OB, r'^R\.\s', k, y); rt, rp, k = cont(OB, ri)
        vi = idx(OB, r'^V\.\s', k, y)
        little_hour(day, H, ants[an][0], ants[an][1], cap, (rt, rp), (OB[vi]['t'], [OB[vi]['pg']]), (feast_or[0], feast_or[1] + [pc['pg']]), resp_cite='; ' + RESP_RUB)
        day.k[day.h[H][-2][0]] += '; the prayer of Lauds' + PC
        day.k[day.h[H][2][0]] += P % (hr['t'], S.pnum(hr['pg']), hr['pg'])
    # ---------------- II Vespers: "Super Psalmos j Ant. Laudum Véterem hóminem, Psalmi, Capitulum, Hymnus et V. de ij Vesperis Epiphaniæ"
    H = 'Vespera'
    opening(day, H)
    vr0 = OB[idx(OB, r'^Super Psalmos j Ant\. Laudum Véterem hóminem, Psalmi, Capitulum, Hymnus et V\. de ij Vesperis Epiphaniæ', i2v, iend)]
    VR0 = P % (vr0['t'], S.pnum(vr0['pg']), vr0['pg'])
    heads = [k for k in range(fi[9], fi[10]) if re.match(r'^Psalmus (\d+)$', FB[k]['t'])]
    keys = [pkeys(int(re.match(r'^Psalmus (\d+)$', FB[k]['t']).group(1))) for k in heads]
    if [PS[kk[0]]['psalm'] for kk in keys] != [109, 110, 111, 112, 116]: raise SystemExit('13 Jan. II Vespers psalms')
    super_psalmos(day, H, ants[0][0], ants[0][1], keys, VR0 + '; Psalms 109, 110, 111, 112, 116 as printed on the feast, pp. 359-360 (pdf 437-438), the text from the Psalter')
    fv = idx(FB, r'^Ant\.', heads[-1], fi[10])
    ci = idx(FB, r'^Capitulum Isaiæ 60', fv, fi[10]); ct, cp, k = cont(FB, ci + 1)
    day.add(H, cap_text(FB[ci]['t'], ct), [FB[ci]['pg']] + cp + [vr0['pg']], cite=S.cite([FB[ci]['pg']] + cp + [vr0['pg']]) + VR0)
    hi = idx(FB, r'^Hymnus$', k, fi[10]); he = idx(FB, r'^Amen\.$', hi, fi[10])
    hl, hp = hymn_lines(FB[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp + [vr0['pg']], cite=S.cite(hp + [vr0['pg']]) + VR0)
    vv = FB[idx(FB, r'^V\. Reges Tharsis', he, fi[10])]
    day.add(H, '\n'.join(vr(vv['t'])), [vv['pg'], vr0['pg']], cite=S.cite([vv['pg'], vr0['pg']]) + VR0 + '; the same V. printed after the antiphon, p. 382 (pdf 460)')
    mt, mp, mi = piece_after(OB, r'^Ad Magnificat Ant\. Fontes aquárum', vr0 and i2v, iend)
    magnificat(day, H, ant_text(mt), mp[0])
    oi = idx(OB, r'^Oratio$', mi, iend); ot, op, k = cont(OB, oi + 1)
    mb = OB[k]
    m = re.match(r'^(Et fit Memoria S\. Hilarii E\. C\. et S\. Felicis Presb\.)\s+(Completorium Octavæ\.)$', mb['t'])
    if not m or not ot.endswith('Qui tecum vivit.'): raise SystemExit('13 Jan. II Vespers: ' + mb['t'])
    oratio(day, H, ot, [OB[oi]['pg']] + op)
    import sancti24 as SA
    want = [(m_['kind'], m_.get('key') or m_['title']) for m_ in e['vesperae']['memoriae']]
    if want != [('sequentis', 'S0114'), ('memoria', 'S. Felicis Presb. et Mart.')]: raise SystemExit('13 Jan. Vespers memoriae %s' % want)
    n0 = len(day.h[H])
    for it in SA.mem_list(e['vesperae']['memoriae'], date, 'vesp'): SA.memoria_add(day, H, it)
    if len(day.h[H]) != n0 + 2: raise SystemExit('13 Jan. Vespers: %d Memoriae' % (len(day.h[H]) - n0))
    day.k[day.h[H][n0][0]] += '; "%s" (p. 382, pdf 460)' % m.group(1)
    conclusion(day, H)
    epi_compline(day)
    li = day.h['Completorium'][0][0]; day.k[li] = (day.k.get(li) or '') + '; "%s" (p. 382, pdf 460)' % m.group(2)
    return day

def build_vig_epi(date, e):
    """5 January: the Vigil of the Epiphany, privileged, three lessons (pp. 345-346, pdf 423-424); its Vespers are the I Vespers of
    the Epiphany (p. 347)"""
    day = Day(date, e); VB = S.blocks(423, 424); bl = S.blocks(*CIRC)
    i0 = idx(VB, r'^IN VIGILIA EPIPHANIÆ'); im = idx(VB, r'^AD MATUTINUM', i0); il = idx(VB, r'^AD LAUDES', im)
    ip = idx(VB, r'^AD PRETIOSA', il); i1 = idx(VB, r'^AD PRIMAM', ip); i3 = idx(VB, r'^AD TERTIAM', i1)
    c0, civ, cim, cil, ci3, ci6, ci9, ci2v, ciend = circ_idx(bl)
    P = '; "%s" (p. %s, pdf %d)'
    rb = VB[idx(VB, r'^Officium hujus Vigiliæ locum tenet Officii Dominicæ', i0)]
    RB = P % (rb['t'], S.pnum(rb['pg']), rb['pg'])
    # ---------------- Matins: "Invitatorium Christus natus est nobis, et Hymnus Christe Redémptor omnium, ut in Circumcisione, pag. 311."
    H = 'Matutinum'
    opening(day, H)
    ir = VB[im + 1]
    if ir['t'] != 'Invitatorium Christus natus est nobis, et Hymnus Christe Redémptor omnium, ut in Circumcisione, pag. 311.': raise SystemExit('5 Jan. Matins: ' + ir['t'])
    IR = P % (ir['t'], S.pnum(ir['pg']), ir['pg'])
    inv = bl[idx(bl, r'^Invitatorium', cim)]
    invitatory(day, H, re.sub(r'^Invitatorium\s+', '', inv['t']), [inv['pg'], ir['pg']], cite=S.cite([inv['pg'], ir['pg']]) + IR)
    hi = idx(bl, r'^Hymnus$', cim); he = idx(bl, r'^Amen\.$', hi)
    hl, hp = hymn_lines(bl[hi + 1:he + 1])
    if not hl[0].startswith('Christe Redémptor ómnium'): raise SystemExit('5 Jan. hymn ' + hl[0][:30])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp + [ir['pg']], cite=S.cite(hp + [ir['pg']]) + IR)
    at, ap, k = cont(VB, idx(VB, r'^Super Psalmos sola Ant\. Dóminus dixit ad me', im, il))
    m = re.match(r'^Super Psalmos sola (Ant\. .*?)\s+(Psalmus Quare fremuérunt gentes cum octo ceteris ut in Circumcisione, pag\. 312 et sequentibus\.)$', at)
    if not m: raise SystemExit('5 Jan. Nocturn: ' + at)
    keys = []
    for nn, (a, b) in enumerate(zip([idx(bl, r'^IN I NOCTURNO', cim), idx(bl, r'^IN II NOCTURNO', cim), idx(bl, r'^IN III NOCTURNO', cim)],
                                    [idx(bl, r'^IN II NOCTURNO', cim), idx(bl, r'^IN III NOCTURNO', cim), cil])):
        keys += [pkeys(int(re.match(r'^Psalmus (\d+)$', bl[k_]['t']).group(1))) for k_ in range(a, b) if re.match(r'^Psalmus (\d+)$', bl[k_]['t'])]
    if len(keys) != 9 or PS[keys[0][0]]['psalm'] != 2: raise SystemExit('5 Jan.: the psalms of the Circumcision %s' % keys)
    super_psalmos(day, H, ant_text(m.group(1)), ap[0], keys, '; "Super Psalmos sola Ant. ... %s" (p. 345, pdf 423); the nine psalms of the '
                  'Circumcision, pp. 312-318 (pdf 390-396), the text from the Psalter; Rubr. gen. § XII n. 7 (p. [23])' % m.group(2))
    vi = idx(VB, r'^V\. Notum fecit', k, il); day.add(H, '\n'.join(vr(VB[vi]['t'])), [VB[vi]['pg']])
    LS = lessons(VB, vi + 1, il)
    if len(LS) != 3: raise SystemExit('5 Jan.: %d lessons' % len(LS))
    for j, L in enumerate(LS):
        num = NUMS[j]
        if L['n'] != num: raise SystemExit('5 Jan. lesson %s read as %s' % (num, L['n']))
        benediction(day, H, BEN['n3'][j], j, note='; Office of three lessons, the lessons a Homily: the III Nocturn\'s set, ' + A.BEN3_HOM)
        add_lesson(day, H, L, num)
        add_resp(day, H, L, num)
    td = VB[idx(VB, r'^Dicatur Canticum Te Deum laudámus', vi, il)]
    te_deum(day, H, td['pg'])
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    va = VB[idx(VB, r'^Ante Laudes V\.', vi, il)]
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', va['t']))), [va['pg']])
    opening(day, H)
    lt, lp, k = cont(VB, il + 1)
    m = re.match(r'^Super Psalmos sola Ant\.\s*(.*?)\s*(Psalmus Dómi-?\s?nus regnávit cum ceteris, pag\. 11\.)$', lt)
    if not m: raise SystemExit('5 Jan. Lauds: ' + lt)
    lant = m.group(1)
    super_psalmos(day, H, lant, lp[0], [[kk] for kk in LAUDS_I], '; "Super Psalmos sola Ant. ... Psalmus Dóminus regnávit cum ceteris, pag. 11." (p. 346, pdf 424); %s' % LAUDS_RUB)
    cr = VB[idx(VB, r'^Capitulum Multifáriam, Hymnus A solis ortus cárdine, V\. Benedíctus qui venit, ut in Circumcisione, pag\. 320\.$', k)]
    CR = P % (cr['t'], S.pnum(cr['pg']), cr['pg'])
    ci = idx(bl, r'^Capitulum Hebr', cil); ct, cp, k2 = cont(bl, ci + 1)
    day.add(H, cap_text(bl[ci]['t'], ct), [bl[ci]['pg']] + cp + [cr['pg']], cite=S.cite([bl[ci]['pg']] + cp + [cr['pg']]) + CR)
    hi = idx(bl, r'^Hymnus$', k2, ci3); ha = idx(bl, r'^Amen\.\s*X\.\s', hi, ci3)
    hl, hp = hymn_lines(bl[hi + 1:ha])
    if not hl[0].startswith('Asolis ortus'): raise SystemExit('5 Jan. Lauds hymn: ' + hl[0][:20])
    hl[0] = 'A solis ortus' + hl[0][len('Asolis ortus'):]
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl + ['Amen.']), hp + [bl[ha]['pg'], cr['pg']],
            cite=S.cite(hp + [bl[ha]['pg'], cr['pg']]) + ' (the reader\'s "Asolis" is the drop capital A of "A solis")' + CR)
    vt = xv(re.sub(r'^Amen\.\s*', '', bl[ha]['t']))
    if not vt.startswith('V. Benedíctus qui venit'): raise SystemExit('5 Jan. Lauds V.: ' + vt)
    day.add(H, '\n'.join(vr(vt)), [bl[ha]['pg'], cr['pg']], cite=S.cite([bl[ha]['pg'], cr['pg']]) + XNOTE + CR)
    bt, bp, bi = piece_after(VB, r'^Ad Benedictus Ant\. Revértere', cr and k, ip)
    benedictus(day, H, ant_text(bt), bp[0])
    oi = idx(VB, r'^Oratio$', bi, ip); ot, op, k = cont(VB, oi + 1)
    m = re.match(r'^(Corda nostra.*?Per\.)(\s+Non fit Memoria B\. Mariæ V\.)?$', ot)
    if not m: raise SystemExit('5 Jan. prayer: ' + ot)
    vig_or = (m.group(1), [VB[oi]['pg']] + op[:1])
    oratio(day, H, vig_or[0], vig_or[1])
    nm = VB[idx(VB, r'Non fit Memoria B\. Mariæ V\.', oi, ip)]
    if e['laudes']['memoriae']: raise SystemExit('5 Jan. Lauds: the engine gives Memoriae')
    day.k[day.h[H][-1][0]] += '; "Non fit Memoria B. Mariæ V." (p. 346, pdf 424)'
    conclusion(day, H)
    # ---------------- Prime: "Ant. O admirábile commércium, ut in Laudibus. Capitulum Regi sæculórum immortáli, R. Jesu Christe cum V. Qui
    # natus es de Vírgine María. Oratio In hac hora. Nullæ Preces."; Pretiosa: "Legendum est Evangelium Vigiliæ." (p. 346)
    hr = VB[idx(VB, r'^Ad Horas Psalmi de Dominica, ad Primam tamen ut in Festis, pag\. 27\.$', ip, i1)]
    pa = VB[idx(VB, r'^Ant\. O admirábile commércium, ut in Laudibus\.$', i1, i3)]
    pc = VB[idx(VB, r'^Capitulum Regi sæculórum immortáli, R\. Jesu Christe cum V\. Qui natus es de Vírgine María\. Oratio In hac hora\. Nullæ Preces\.$', i1, i3)]
    pe = VB[idx(VB, r'^Legendum est Evangelium Vigiliæ\.$', ip, i1)]
    # the Gospel itself, as the book used at the Pretiosa prints it: Martyrologium S.O.P. 1925, p. 341 (pdf 187), "In Vigilia Epiphaniæ, nisi Dominica fuerit.
    # Secúndum Matthǽum. In illo témpore: Defúncto Heróde ..."; its rule p. 338 (pdf 186): "in Vigilia Epiphaniæ Evangelium de Vigilia legatur" (read on the page
    # images, 21 Dec 2026). "puérum" there is a misprint: "Púerum" in the Breviary of 1924, the same Gospel, p. 345 (pdf 423)
    prime(day, lant, pa['pg'], pret_gospel=('Secúndum Matthǽum.', 'In illo témpore: Defúncto Heróde, ecce Angelus Dómini appáruit in somnis Joseph in Ægýpto, dicens. '
          'Surge, et áccipe púerum, et matrem ejus: et vade in terram Israël. Defúncti sunt enim: qui quærébant ánimam púeri. Tu autem.', [pe['pg']]))
    day.k[day.h['Prima'][2][0]] += P % (hr['t'], S.pnum(hr['pg']), hr['pg']) + P % (pa['t'], S.pnum(pa['pg']), pa['pg']) + P % (pc['t'], S.pnum(pc['pg']), pc['pg'])
    lr = [i for i, r in enumerate(day.h['Prima']) if day.b[r[0]].startswith('<h>Lectio</h>')][0]
    day.k[day.h['Prima'][lr][0]] += '; the Gospel from the Martyrologium S.O.P. 1925, p. 341 (pdf 187), read on the page image; "puérum" there corrected by the Breviary of 1924, p. 345 (pdf 423), "Púerum"' + P % (pe['t'], S.pnum(pe['pg']), pe['pg']) + RB
    # ---------------- Terce, Sext, None: "Antiphonæ, Capitula, R. et V. ut in Circumcisione pag. 321. Oratio Corda nostra, ut supra."
    tr = VB[idx(VB, r'^Antiphonæ, Capitula, R\. et V\. ut in Circumcisione pag\. 321\. Oratio Corda nostra, ut supra\.$', i3)]
    TR = P % (tr['t'], S.pnum(tr['pg']), tr['pg'])
    cants = numbered_ants(bl, cil, end=idx(bl, r'^Capitulum', cil))
    lauds_cap = (bl[ci]['t'], ct, [bl[ci]['pg']] + cp)
    for H, x, y, an in (('Tertia', ci3, ci6, 1), ('Sexta', ci6, ci9, 2), ('Nona', ci9, ci2v, 4)):
        c_ = idx(bl, r'^Capitulum', x, y)
        if re.search(r'ut in Laudibus\.?$', bl[c_]['t']):
            cap = (lauds_cap[0], lauds_cap[1], lauds_cap[2] + [bl[c_]['pg']]); kk = c_ + 1
        else:
            ct_, cp_, kk = cont(bl, c_ + 1); cap = (bl[c_]['t'], ct_, [bl[c_]['pg']] + cp_)
        ri = idx(bl, r'^R\.\s', kk, y); rt, rp, kk = cont(bl, ri)
        vi = idx(bl, r'^X\.\s', kk, y)
        little_hour(day, H, cants[an][0], cants[an][1], (cap[0], cap[1], cap[2] + [tr['pg']]), (xv(rt), rp + [tr['pg']]), (xv(bl[vi]['t']), [bl[vi]['pg'], tr['pg']]),
                    (vig_or[0], vig_or[1] + [tr['pg']]), resp_cite='; the R. of the Circumcision' + XNOTE + TR + '; ' + RESP_RUB)
        day.k[day.h[H][2][0]] += '; the antiphon of the Circumcision' + TR + P % (hr['t'], S.pnum(hr['pg']), hr['pg'])
        day.k[day.h[H][-2][0]] += '; the prayer of the Vigil' + TR
        vrow = [i for i, r in enumerate(day.h[H]) if day.b[r[0]].startswith('<r>℣.</r>')][-1]
        day.k[day.h[H][vrow][0]] = (day.k.get(day.h[H][vrow][0]) or S.cite([bl[vi]['pg'], tr['pg']])) + XNOTE + TR
    # ---------------- Vespers and Compline: the I Vespers of the Epiphany (vespers1_epi)
    vespers1_epi(day)
    return day

def build_innoc8(date, e):
    """4 January: the octave day of the Holy Innocents, three lessons (pp. 341-344, pdf 419-422): "Antiphonæ et Psalmi ad omnes Horas
    et Versiculus unici Nocturni dicuntur de Feria currenti, ut in Psalterio. Benedictiones ad Lectiones sumuntur juxta ordinem
    Feriarum." (p. 341)"""
    import sancti24 as SA
    day = Day(date, e); bl = S.blocks(419, 422)
    f = A.FERIA[datetime.date.fromisoformat(date).weekday()]
    i0 = idx(bl, r'^IN OCTAVA SS\. INNOCENTIUM'); im = idx(bl, r'^AD MATUTINUM', i0); il = idx(bl, r'^AD LAUDES', im)
    ip = idx(bl, r'^AD PRETIOSA', il); i1 = idx(bl, r'^AD PRIMAM', ip); i3 = idx(bl, r'^AD TERTIAM', i1); i6 = idx(bl, r'^AD SEXTAM', i3)
    i9 = idx(bl, r'^AD NONAM', i6); i2v = idx(bl, r'^AD II VESPERAS', i9); ic = idx(bl, r'^AD COMPLETORIUM', i2v); iend = idx(bl, r'^IN VIGILIA EPIPHANIÆ', ic)
    P = '; "%s" (p. %s, pdf %d)'
    rb = bl[idx(bl, r'^¶ Antiphonæ et Psalmi ad omnes Horas et Versiculus unici Nocturni dicuntur de Feria currenti', i0, im)]
    if not rb['t'].endswith('Benedictiones ad Lectiones sumuntur juxta ordinem Feriarum.'): raise SystemExit('4 Jan.: ' + rb['t'])
    RB = P % (rb['t'], S.pnum(rb['pg']), rb['pg'])
    FN = {'f2': 'Feria II', 'f3': 'Feria III', 'f4': 'Feria IV', 'f5': 'Feria V', 'f6': 'Feria VI', 'sab': 'Sabbato'}[f]
    FEW = '; the antiphons and psalms of %s, as in the Psalter (pp. 59-151)' % FN
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    inv = bl[im + 1]
    if not inv['t'].startswith('Invitatorium Veníte adorémus Regem regum'): raise SystemExit('4 Jan. invitatory')
    invitatory(day, H, re.sub(r'^Invitatorium\s+', '', inv['t']), [inv['pg']])
    hi = idx(bl, r'^Hymnus$', im); hb = bl[hi + 1]
    if not hb['t'].startswith('Quæ vox, quæ póterit') or not hb['t'].endswith('Amen.'): raise SystemExit('4 Jan. Matins hymn')
    hl = strophes(hb['t'], ['Rubri nam', 'Te summa Déitas', 'Amen.'])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), [hb['pg']], cite=S.cite([hb['pg']]) + '; one line to a strophe, as printed')
    N = SA.feria_noct(f)
    for nn, (pss, v) in enumerate(N):
        for j, (k, a, apg) in enumerate(pss):
            la, en, pg, r = A.psalm_rows(k, a, apg)
            first_ = nn == 0 and j == 0
            day.add(H, ('<h>Psalmi</h>\n' if first_ else '') + la, pg, en=(('<h>Psalms</h>\n' if first_ else '') + en),
                    cite=S.cite(pg) + (FEW + ' (Psalter, %s ad Matutinum)' % FN + RB + '; Rubr. gen. § XII n. 7 (p. [23]): the nine psalms said "sine interruptione"' if first_ else ''))
    vt = N[2][1]
    day.add(H, '\n'.join(vr(vt['l'][0])), vt['pg'], cite=S.cite(vt['pg']) + '; the versicle of the III Nocturn of the feria, "In feriali Officio per Annum et in Festis" (one Nocturn: Rubr. gen. § XII n. 7, p. [23])' + RB)
    n1 = idx(bl, r'^IN I NOCTURNO', im)
    LS = lessons(bl, n1 + 1, il)
    if len(LS) != 3: raise SystemExit('4 Jan.: %d lessons' % len(LS))
    order = {'f2': 0, 'f5': 0, 'f3': 1, 'f6': 1, 'f4': 2, 'sab': 2}[f]
    bset = BEN['n%d' % (order + 1)] if order < 2 else BEN['n3_sine_hom'] + BEN['n3'][1:]
    ORD = 'Rubr. gen. § IX n. 1 (pp. [20]-[21]): Mon./Thu. the first three, Tue./Fri. the middle three, Wed./Sat. the last three'
    for j, L in enumerate(LS):
        num = NUMS[j]
        if L['n'] != num: raise SystemExit('4 Jan. lesson %s read as %s' % (num, L['n']))
        benediction(day, H, bset[j], j, note=RB + '; the %s Nocturn\'s set; ' % ['I', 'II', 'III'][order] + ORD)
        add_lesson(day, H, L, num)
        add_resp(day, H, L, num)
        rn = re.match(r'^R\.\s*([ijvx]+)\.', L['resp'])
        if rn and rn.group(1) != num: day.k[day.h[H][-1][0]] += '; printed "R. %s." (the %s responsory of Christmas)' % (rn.group(1), {'vij': 'seventh', 'viij': 'eighth'}.get(rn.group(1), rn.group(1)))
    td = bl[idx(bl, r'^Canticum Te Deum laudamus\.$', n1, il)]
    te_deum(day, H, td['pg'])
    lesson_question(day)
    # ---------------- Lauds
    H = 'Laudes'
    va = bl[idx(bl, r'^Ante Laudes V\.', n1, il)]
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^Ante Laudes\s*', '', va['t']))), [va['pg']])
    opening(day, H)
    lp = A.section_psalms(SEC[(f, 'laud1')], 'pa')
    if len(lp) != 5: raise SystemExit('4 Jan. Lauds psalms')
    for n, (k, a, apg) in enumerate(lp):
        la, en, pg, r = A.psalm_rows(k, a, apg)
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en),
                cite=S.cite(pg) + (FEW + ' (Psalter, %s ad Laudes, I loco)' % FN + RB if n == 0 else ''))
    ci = idx(bl, r'^Capitulum Apoc\. 14', il, ip); ct, cp, k = cont(bl, ci + 1)
    day.add(H, cap_text(bl[ci]['t'], ct), [bl[ci]['pg']] + cp)
    hi = idx(bl, r'^Hymnus$', k, ip); he = idx(bl, r'^Amen\.$', hi, ip)
    hl, hp = hymn_lines(bl[hi + 1:he + 1]); day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vi = idx(bl, r'^V\.\s', he, ip); day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    bt, bp, bi = piece_after(bl, r'^Ad Benedictus Ant', vi, ip)
    benedictus(day, H, ant_text(bt), bp[0])
    oi = idx(bl, r'^Oratio$', bi, ip); ot, op, k = cont(bl, oi + 1)
    feast_or = (ot, [bl[oi]['pg']] + op)
    oratio(day, H, ot, feast_or[1])
    if [m_['kind'] for m_ in e['laudes']['memoriae']] != ['bvmNat']: raise SystemExit('4 Jan. Lauds memoriae')
    mi = idx(bl, r'^Memoria de B\. Maria V\.?$', k, ip)
    memoria(day, H, *memoria_printed(bl, mi, ip, 'de B. Maria Virgine'))
    conclusion(day, H)
    # ---------------- Prime ("Preces. Oratio In hac hora."), Pretiosa ("Legendum est de Regula.")
    lr = bl[idx(bl, r'^Legendum est de Regula\.$', ip, i1)]
    pc = bl[idx(bl, r'^Preces\. Oratio In hac hora\.$', i1, i3)]
    prime(day, None, None, feria=f, pret_rule=True, preces=True)
    day.k[day.h['Prima'][2][0]] += FEW + RB
    pr_ = [i for i, r in enumerate(day.h['Prima']) if day.b[r[0]].startswith('<h>Preces</h>')][0]
    day.k[day.h['Prima'][pr_][0]] += P % (pc['t'], S.pnum(pc['pg']), pc['pg'])
    rr_ = [i for i, r in enumerate(day.h['Prima']) if day.b[r[0]].startswith('<h>Lectio de Regula</h>')][0]
    day.k[day.h['Prima'][rr_][0]] += P % (lr['t'], S.pnum(lr['pg']), lr['pg'])
    # ---------------- Terce, Sext, None
    for H, x, y in (('Tertia', i3, i6), ('Sexta', i6, i9), ('Nona', i9, i2v)):
        ci = idx(bl, r'^Capitulum', x, y); ct, cp, k = cont(bl, ci + 1); cap = (bl[ci]['t'], ct, [bl[ci]['pg']] + cp)
        ri = idx(bl, r'^R\.\s', k, y); rt, rp, k = cont(bl, ri)
        vi = idx(bl, r'^V\.\s', k, y)
        little_hour(day, H, None, None, cap, (rt, rp), (bl[vi]['t'], [bl[vi]['pg']]), feast_or, feria=f, resp_cite='; ' + RESP_RUB)
        day.k[day.h[H][2][0]] += RB
        day.k[day.h[H][-2][0]] += '; the prayer of Lauds (Rubr. gen. § XII n. 6, p. [23])'
    # ---------------- II Vespers
    H = 'Vespera'
    opening(day, H)
    vp, vnote = SA.vesp_feria_psalms(f)
    for n, (k, a, apg) in enumerate(vp):
        la, en, pg, r = A.psalm_rows(k, a, apg)
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en),
                cite=S.cite(pg) + (FEW + ' (Psalter, %s ad Vesperas)' % FN + RB if n == 0 else ''))
    ci = idx(bl, r'^Capitulum Apoc\. 14', i2v, ic); ct, cp, k = cont(bl, ci + 1)
    day.add(H, cap_text(bl[ci]['t'], ct), [bl[ci]['pg']] + cp)
    hi = idx(bl, r'^Hymnus$', k, ic); he = idx(bl, r'^Amen\.$', hi, ic)
    hl, hp = hymn_lines(bl[hi + 1:he + 1])
    if len(hl) != 8 or not hl[3].startswith('Te summa Déitas') or hl[-1] != 'Amen.': raise SystemExit('4 Jan. Vespers hymn')
    hl = [' '.join(hl[0:3]), re.sub(r'\s+:', ':', ' '.join(hl[3:7])), 'Amen.']        # the reader's " :" (a thin space before the colon)
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp, cite=S.cite(hp) + '; one line to a strophe, as printed')
    vi = idx(bl, r'^V\.\s', he, ic); day.add(H, '\n'.join(vr(bl[vi]['t'])), [bl[vi]['pg']])
    mt, mp, mi = piece_after(bl, r'^Ad Magnificat Ant\.', vi, ic)
    magnificat(day, H, ant_text(mt), mp[0])
    oi = idx(bl, r'^Oratio$', mi, ic); ot, op, k = cont(bl, oi + 1)
    oratio(day, H, ot, [bl[oi]['pg']] + op)
    if [m_['kind'] for m_ in e['vesperae']['memoriae']] != ['bvmNat']: raise SystemExit('4 Jan. Vespers memoriae')
    mi = idx(bl, r'^Memoria de B\. Maria V\.?$', k, ic)
    memoria(day, H, *memoria_printed(bl, mi, ic, 'de B. Maria Virgine'))
    conclusion(day, H)
    # ---------------- Compline: the Sunday's psalms with the antiphons of Christmas, and the Preces (p. 344)
    a1 = bl[idx(bl, r'^Super Psalmos Dominicæ Ant\.', ic, iend)]; a2 = bl[idx(bl, r'^Ad Nunc dimittis Ant\.', ic, iend)]
    cpr = bl[idx(bl, r'^Preces\.$', ic, iend)]
    compline(day, ant_text(a1['t']), a1['pg'], ant_text(a2['t']), a2['pg'], cite_ant='; the antiphons as printed p. 344 (pdf 422)')
    pr_ = [i for i, r in enumerate(day.h['Completorium']) if day.b[r[0]].startswith('<h>Preces</h>')][0]
    day.k[day.h['Completorium'][pr_][0]] += P % (cpr['t'], S.pnum(cpr['pg']), cpr['pg'])
    return day

# ------------------------------------------------------------------ output
def write(day, to_data, name=None, title=None):
    import sancti24
    sancti24.natalis_day(day)
    t = (title or A.title(day.e, day.date)) + ' ~ ' + day.e['rank']
    out = {'t': [t], 'tv': [t], 'h': day.h, 'b': day.b, 'k': day.k, 'src': 'b24a'}
    p = os.path.join(HERE, 'dry', day.date[:4], (name or day.date[5:]) + '.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if to_data and not name:
        import shutil
        dp = os.path.join(A.DATA, day.date[:4], day.date[5:] + '.json')
        op = os.path.join(HERE, 'orig', day.date[:4], day.date[5:] + '.json')
        if os.path.exists(dp) and not os.path.exists(op):
            os.makedirs(os.path.dirname(op), exist_ok=True); shutil.copy(dp, op)
        shutil.copy(p, dp)
    return p

BUILD = {'01-04': build_innoc8, '01-05': build_vig_epi, '01-10': build_fam, '01-13': build_epi_oct8, '12-25': build_nat, '01-01': build_circ, '01-06': build_epi, '01-07': build_epi_oct, '01-08': build_epi_oct,
         '01-09': build_epi_oct, '01-11': build_epi_oct, '01-12': build_epi_oct, '12-29': build_thomas, '12-30': build_sunday_oct,
         '12-26': lambda d, e: build_feast(d, e, r'^Die 26 Decembris S\. STEPHANI', r'^Die 27 Decembris', 'mart', 'S. Joannis Apostoli et Evangelistæ'),
         '12-27': lambda d, e: build_feast(d, e, r'^Die 27 Decembris', r'^Die 28 Decembris', 'apost', 'SS. Innocentium'),
         '12-28': lambda d, e: build_feast(d, e, r'^Die 28 Decembris', r'^DOMINICA$|^Dominica infra Octavam|^INFRA OCTAVAM NATIVITATIS', 'mart', 'S. Thomæ Episcopi et Martyris')}

def main():
    # assemble24.xcheck() picks the nearest former line with max() over a set: ties follow the string hash, so a fixed hash seed
    # makes xcheck.json the same at every run (the data files are the same without it)
    if os.environ.get('PYTHONHASHSEED') != '0':
        os.execve(sys.executable, [sys.executable] + sys.argv, dict(os.environ, PYTHONHASHSEED='0'))
    args = sys.argv[1:]; to_data = '--data' in args
    E = {}
    XC = os.path.join(HERE, 'xcheck.json'); QF = os.path.join(HERE, 'questions.json')
    xc = json.load(open(XC, encoding='utf-8')) if os.path.exists(XC) else []
    qs = json.load(open(QF, encoding='utf-8')) if os.path.exists(QF) else []
    for a in args:
        m = re.match(r'^(\d{4}-\d\d-\d\d)(v?)$', a)
        if not m: continue
        date, ev = m.group(1), m.group(2)
        y = int(date[:4])
        if y not in E: E[y] = A.engine(y)
        e = E[y][date]
        if ev:
            EVE = {'12-24': (vespers1_nat, 'In Vigilia Nativitatis Domini: I Vesperæ et Completorium Nativitatis'),
                   '12-31': (vespers1_circ, 'S. Silvestri: I Vesperæ et Completorium Circumcisionis Domini'),
                   '01-05': (vespers1_epi, 'In Vigilia Epiphaniæ: I Vesperæ et Completorium Epiphaniæ Domini')}
            if date[5:] not in EVE: raise SystemExit('no evening builder for %s' % date)
            day = Day(date, e); EVE[date[5:]][0](day)
            p = write(day, False, name=date[5:] + '_vespers', title=EVE[date[5:]][1])
            qkey = date + 'v'
        else:
            f = BUILD.get(date[5:])
            if not f: print('%s: no builder yet' % date); continue
            day = f(date, e); p = write(day, to_data); qkey = date
            x = A.xcheck(day); xc = [r for r in xc if r.get('date') != date] + x
        for q in day.q: q['date'] = qkey
        qs = [r for r in qs if r.get('date') != qkey] + day.q
        print('%s: eye %d, machine %d, missing %d; questions %d -> %s' % (a, day.n['eye'], day.n['machine'], day.n['missing'], len(day.q), os.path.relpath(p, A.REPO)))
    json.dump(xc, open(XC, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(qs, open(QF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
