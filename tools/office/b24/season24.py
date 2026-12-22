#!/usr/bin/env python3
"""The 1954 Office of the Proper of the Season from Septuagesima to the Pentecost octave (Lent, Passiontide, Holy Week,
Paschaltide, Ascension, Pentecost, Trinity, Corpus Christi, the Sacred Heart), built ENTIRELY from the Breviarium S.O.P. 1924
(Theissling), Hour by Hour (helper S3, 16-17 Dec 2026). A library on top of assemble24.py and sancti24.py (imported, never
changed here): the same Day, the same English rule, the same marks, the same Hour renderers and helpers, the same day-file
format, questions.json and xcheck.json rows.

Which Office a date has: js/orank.js. How it is said: the rubrics printed on the day's own pages (Proper of Time pdf 527 on),
the Psalter (pdf 77-287) and the Rubricae generales, each cited with its page. Nothing is guessed: what the book does not
settle stops the build of that day with the page named (SystemExit), and the day is listed, not built.

Built so far (kind by kind):
  - the ferias of Lent, weeks I-IV (Feria major), when their Vespers are of the feria.

python3 tools/office/b24/season24.py 2027-02-26 [...] [--data]   (default: tools/office/b24/dry/)
"""
import json, os, re, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import assemble24 as A
import stream24 as S, psec24
import sancti24 as Z
import proper24 as PR24       # its import splits the Psalter's Monday Sext/None in psec24's shared sections (proper24.py, line 23)
from sancti24 import P, noted, add, cite, blocks, find, run_on, join_blocks, piece_after, cap_of, vlines, hymn_add, cap_add, v_add, \
    cant_add, oratio_add, opening, invitatory, lesson_text, bened9, memoria_add, mem, ROMN, SEC

PS = A.PS
# the reader's slips in these pages, each read on the page image (S3, 17 Dec 2026), applied (with a note) by assemble24.Day.add as
# proper24 does: p. 81 (pdf 159) "sánguinum"; p. 486 (pdf 564) "prote-|ctióne"
# p. 3 (pdf 79) and p. 57 (pdf 135), 300 dpi: "Pange lingua gloriósi Prœlium certáminis ... Dic triúmphum nóbilem"
for _s in [('cum viris ságuinum vitam', 'cum viris sánguinum vitam'), ('mereátur protectionióne deféndi', 'mereátur protectióne deféndi'),
           ('lingua gloriósi Prælium certáminis', 'lingua gloriósi Prœlium certáminis'), ('Dic triúmphum nóilem', 'Dic triúmphum nóbilem'),
           ('cum viris sanguinum vitam', 'cum viris sánguinum vitam'),         # p. 9 (pdf 85), 300 dpi
           ('Pretiósa est in conspèctu Dómini', 'Pretiósa est in conspéctu Dómini'),   # p. 554 (pdf 632), 300 dpi
           ('latro de cruce clamábat, dicens: Meménto mei', 'latro de cruce clamábat, dicens: * Meménto mei')]:   # p. 562 (pdf 640)
    if _s not in A.SLIPS: A.SLIPS.append(_s)
FERIA_N = {'f2': 'Feria II', 'f3': 'Feria III', 'f4': 'Feria IV', 'f5': 'Feria V', 'f6': 'Feria VI', 'sab': 'Sabbatum'}
FER_HEAD = {'f2': 'FERIA SECUNDA', 'f3': 'FERIA TERTIA', 'f4': 'FERIA QUARTA', 'f5': 'FERIA QUINTA', 'f6': 'FERIA SEXTA', 'sab': 'SABBATO'}
Q469 = 'p. 469 (pdf 547, read on the page image 16 Dec 2026)'
Q470 = 'p. 470 (pdf 548, read on the page image 16 Dec 2026)'
Q468 = 'p. 468 (pdf 546, read on the page image 16 Dec 2026)'
Q517 = 'p. 517 (pdf 595, read on the page image 17 Dec 2026)'
Q596 = '"¶ Psalmi de Feria currenti. Ant. et reliqua diebus Profestis usque ad Cenam Domini ad Horas ante Orationem dicenda ponuntur in Psalterio, Feria II" (p. 518, pdf 596)'
RGP = '¶ Et ab hac die usque ad Pascha exclusive, cum de Tempore agitur, in nullo R. dicitur Glória Patri, nec ad Matutinum, nec ad alias Horas: sed loco Glória Patri, repetatur Responsórium, festis Sanctorum exceptis.'

def psec(key, start, end, nth=0):
    """a season's part of a Psalter section, from its heading (the nth) to the next heading matching end"""
    Q = SEC[key]
    idx = [k for k, b in enumerate(Q) if re.match(start, b['t'])]
    if len(idx) <= nth: raise SystemExit('Psalter %s: /%s/ not found' % (key, start))
    i = idx[nth]
    j = next((k for k in range(i + 1, len(Q)) if re.match(end, Q[k]['t'])), len(Q))
    return Q[i:j]

def orationes(bl):
    """the prayers printed in full in a unit, in order ("Oratio" | text, or "Oratio text"); references ("ut in Laudibus") skipped"""
    out = []
    for i, b in enumerate(bl):
        t = b['t'].strip()
        if t in ('Oratio', 'Orémus Oratio'):
            rb = run_on(bl, i + 1); out.append(P([join_blocks(rb)], [b['pg']] + [x['pg'] for x in rb]))
        elif re.match(r'^Oratio\s+\S', t) and not re.search(r'\bpag\.|ut in Laudibus|ut supra', t):
            rb = run_on(bl, i); rb = [dict(rb[0], t=re.sub(r'^Oratio\s*', '', rb[0]['t']))] + rb[1:]
            out.append(P([join_blocks(rb)], [x['pg'] for x in rb]))
    return out

def easter(y):
    a = y % 19; b = y // 100; c = y % 100; d = b // 4; e = b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i = c // 4; k = c % 4; l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451; mo = (h + l - 7 * m + 114) // 31; da = ((h + l - 7 * m + 114) % 31) + 1
    return datetime.date(y, mo, da)

# ------------------------------------------------------------------ Lent: the weeks in the Proper of Time (pdf 541-589)
LENT = {1: (541, 553, r'^DOM\. I QUADRAGESIMÆ'), 2: (553, 566, r'^DOM\. II QUADRAGESIMÆ'), 3: (566, 577, r'^DOM\. III QUADRAGESIMÆ'),
        4: (577, 589, r'^DOM\. IV QUADRAGESIMÆ'), 5: (588, 601, r'^DOMINICA IN PASSIONE AD MATUTINUM'), 6: (607, 613, r'^FERIA SECUNDA$')}
NEXT_SUN = {1: r'^DOM\. II QUADRAGESIMÆ', 2: r'^DOM\. III QUADRAGESIMÆ', 3: r'^DOM\. IV QUADRAGESIMÆ', 4: r'^DOMINICA IN PASSIONE',
            5: r'^IN RAMIS PALMARUM', 6: r'^FERIA V IN CENA DOMINI'}
_W = {}
def lent_week(w):
    if w not in _W:
        a, b, rx = LENT[w]
        bl = []
        for x in S.blocks(a, b + 1):       # "Ad Benedictus Ant." / "Ad Magnificat Ant." read inside the block before it (pdf 572) taken apart
            q = re.split(r'(?<=[.?!]) (?=Ad (?:Benedictus|Magnificat) Ant\. )', x['t']) if not x['t'].startswith('¶') else [x['t']]
            bl += [dict(x, t=t) for t in q] if len(q) > 1 else [x]
        if w == 3: bl = [dict(x, t='Cap. 4') if x['pg'] == 570 and x['t'] == 'Cap. 1' else x for x in bl]      # Monday of the third week, S. Luke: "Lectio j   Cap. 4" (p. 492, pdf 570, seen on the page image 22 Dec 2026), the 4 read as 1
        if w == 6:      # Holy Week: "FERIA QUARTA IN NOCTURNO" read as one heading; "Cap. 12" read before "Lectio j" (pdf 608); "I Fáciem meam" without its stop
            b2 = []
            for x in bl:
                if x['t'] == 'FERIA QUARTA IN NOCTURNO': b2 += [dict(x, t='FERIA QUARTA'), dict(x, t='IN NOCTURNO')]; continue
                if x['t'] == 'Lectio j' and b2 and re.match(r'^Cap\. \d+$', b2[-1]['t']): b2[-1] = dict(x, t='Lectio j ' + b2[-1]['t']); continue
                b2.append(dict(x, t=re.sub(r'^I (?=Fáciem meam)', '1. ', x['t'])))
            bl = b2
        i = find(bl, rx); j = find(bl, NEXT_SUN[w], i)
        if i is None or j is None: raise SystemExit('Lent week %d: headings not found in pdf %d-%d' % (w, a, b + 1))
        _W[w] = bl[i:j]
    return _W[w]

def lent_sunday(w):
    bl = lent_week(w)
    return bl[:find(bl, r'^FERIA SECUNDA')]

def lent_feria(w, f):
    """the feria's blocks, from its heading to the next feria's"""
    bl = lent_week(w)
    i = find(bl, r'^%s(\s+AD MATUTINUM)?$' % FER_HEAD[f])
    if i is None: raise SystemExit('Lent week %d: %s not found' % (w, FER_HEAD[f]))
    j = next((k for k in range(i + 1, len(bl)) if re.match(r'^(FERIA (SECUNDA|TERTIA|QUARTA|QUINTA|SEXTA)|SABBATO)(\s+AD MATUTINUM)?$', bl[k]['t'])), len(bl))
    return bl[i:j]

def lent_unit(date):
    """(week, feria) of a date in Lent weeks I-IV"""
    d = datetime.date.fromisoformat(date)
    w = (d - (easter(d.year) - datetime.timedelta(days=42))).days // 7 + 1
    return w, A.FERIA[d.weekday()]

def sunday_resps(bl):
    """{1..9: piece} of the Sunday's Matins responsories, nocturn by nocturn, in their printed order"""
    idx = [k for k, b in enumerate(bl) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])]
    if len(idx) != 3: raise SystemExit('Sunday at pdf %d: %d nocturns' % (bl[0]['pg'], len(idx)))
    out = {}
    for n in range(3):
        nb = bl[idx[n]:(idx[n + 1] if n + 1 < len(idx) else len(bl))]
        ri = [i for i, b in enumerate(nb) if re.match(r'^R\.\s*[ijvxIVX]+[.:]?\s', b['t'])]
        if len(ri) != 3: raise SystemExit('Sunday at pdf %d, nocturn %d: %d responsories' % (bl[0]['pg'], n + 1, len(ri)))
        for j, i in enumerate(ri):
            grp = [nb[i]]; k = i + 1
            while k < len(nb) and nb[k]['cat'] == 'Text' and (not re.match(A.STRUCT, nb[k]['t']) or re.match(r'^V\. (?![ijv]+\.)', nb[k]['t'])):
                grp.append(nb[k]); k += 1
            t = join_blocks(grp)
            if '*' not in t: raise SystemExit('Sunday at pdf %d: R. %d printed as a cue: %r' % (bl[0]['pg'], 3 * n + j + 1, t[:60]))
            out[3 * n + j + 1] = P([re.sub(r'^R\.\s*[ijvxIVX]+[.:]?\s*', 'R. ', t)], [x['pg'] for x in grp])
    return out

def feria_lessons(T):
    """the three lessons of a feria (Gospel and Homily): sancti24.nlessons; "Cap. N" printed on a line of its own after
    "Lectio j" (pdf 537) is taken as the lesson's reference, as when printed on the same line"""
    T2 = []
    for k, b in enumerate(T):
        if b['t'] == 'Lectio j' and T2 and re.match(r'^Cap\.\s*\d+\.?$', T2[-1]['t']):          # "Lectio j   Cap. 8" on one line, the two read in the other order (p. 498, pdf 576, seen on the page image 22 Dec 2026): 6 March 2027 had lost the title of the Gospel
            T2[-1] = dict(b, t='Lectio j ' + T2[-1]['t']); continue
        if re.match(r'^Cap\.\s*\d+\.?$', b['t']) and T2 and re.match(r'^Lectio j$', T2[-1]['t']):
            T2[-1] = dict(T2[-1], t=T2[-1]['t'] + ' ' + b['t']); continue
        T2.append(b)
    return Z.nlessons(T2, 1)

# ------------------------------------------------------------------ Memoriae
def bvm_friday_lent():
    """the Memoria of Our Lady at Friday Vespers (the I Vespers of her Saturday Office), from the Purification to Palm Sunday:
    Officium B. M. V. in Sabbato, pp. 129*-130* (pdf 2027-2028): "A FESTO PURIFICATIONIS AD RAMOS PALMARUM: Ad Magnificat vel ad
    Memoriam in Vesperis Ant. Alma Redemptóris Mater ... Oratio Concéde nos fámulos tuos"; the V. of those Vespers (p. 129*)"""
    bl = blocks(2027, 2028)
    i = find(bl, r'^A FESTO PURIFICATIONIS AD RAMOS PALMARUM')
    a = piece_after(bl, r'^Ad Magnificat vel ad Memoriam in Vesperis Ant\. Alma')
    oi = find(bl, r'^Oratio$', i)
    rb = run_on(bl, oi + 1)
    o = P([join_blocks(rb)], [bl[oi]['pg']] + [x['pg'] for x in rb])
    v = A.first(bl, r'^V\. Ora pro nobis sancta Dei Génitrix')
    hd = bl[i]
    return mem('de S. Maria', P([a['l'][0]], a['pg'] + [hd['pg']]), P([v['t']], [v['pg']]), o,
               note='"%s Ad Magnificat vel ad Memoriam in Vesperis Ant." (%s): the antiphon and prayer; the V. of the Vespers of that Office (%s); the engine (js/orank.js): Memoria of the Saturday Office at Friday Vespers (Joseph, 16 Dec 2026: "her Memoria at Friday Vespers too unless Friday is Duplex or higher")' % (
                   hd['t'], cite([hd['pg']], False), cite([v['pg']], False)))

def memoriae(date, ms, hour):
    out = []
    for m in ms:
        if m['kind'] == 'bvm' and hour == 'vesp' and Z.wd(date) == 'f6':
            out.append(bvm_friday_lent()); continue
        out += Z.mem_list([m], date, hour)
    return out

# ------------------------------------------------------------------ Compline in Lent (Psalter pp. 49-54, pdf 127-132)
def compline_lent(day, e, f, pas=False):
    """Compline of a feria in Lent: the shared assemble24.compline(sept=True) (p. 49, pdf 127: "A Septuagesima vero ad Cenam
    Domini, omisso Allelúia, dicitur Laus tibi Dómine, Rex ætérnæ glóriæ"), then the Lent parts of the Psalter, "A SABBATO POST
    CINERES AD SABBATUM ANTE DOMINICAM IN PASSIONE" (p. 52, pdf 130): R. In pace only on Saturdays, Sundays, Duplex and Totum
    Duplex feasts, else R. In manus (kept); the hymn Christe, qui lux es (p. 52) for Te lucis; at the Nunc dimittis Ant. Evígila
    to the Saturday before the III Sunday exclusive (p. 53, pdf 131)"""
    H = 'Completorium'
    d = datetime.date.fromisoformat(day.date)
    if not pas and (f == 'sab' or d.weekday() == 6): raise SystemExit('%s: Compline of Saturday/Sunday in Lent (R. In pace) not yet built' % day.date)
    if not pas and d >= easter(d.year) - datetime.timedelta(days=29):
        raise SystemExit('%s: Compline Ant. Média vita with its V. (p. 53, pdf 131) not yet built' % day.date)
    n0 = len(day.h.get(H, []))
    if f == 'dom':      # as sancti24.compline24: the Sunday's section only to Ps 133, so that the Nunc dimittis is not counted a psalm
        C = SEC[('dom', 'comp')]
        k = next(i for i, b in enumerate(C) if b['t'].startswith('Capitulum Jer'))
        sec2 = dict(SEC); sec2[('domc', 'comp')] = C[:k]
        A.compline(day, sec2, e, 'domc', sept=True)
    else:
        A.compline(day, SEC, e, f, sept=True)
    rows = day.h[H][n0:]
    L = psec(('dom', 'comp'), r'^A SABBATO POST CINERES', r'^A SABBATO ANTE DOMINICAM IN PASSIONE')
    rr = A.first(L, r'^¶ Sequens R\. In pace dicatur tantum')
    LP = psec(('dom', 'comp'), r'^A SABBATO ANTE DOMINICAM IN PASSIONE AD CENAM', r'^A SABBATO POST PASCHA')
    if pas:
        rub = A.first(LP, r'^¶\s*Sequens Antiphona dicatur ad Nunc dimittis quotidie, exceptis')
        ab = A.first(LP, r'^Ant\. O Rex glorióse')
        om = A.first(LP, r'^Omisso R\. In pace'); rp = A.first(LP, r'^R\. In manus tuas')
        mm = re.match(r'^R\. (In manus tuas Dómine \* Comméndo spíritum meum\. In manus\.) V\. (Redemísti me Dómine, Deus veritátis\. Comméndo\.) (Et omisso Glória Patri\.?,? reincipitur R\. In manus\.) \((In Festis tamen Sanctorum dicitur R\. In manus\s?cum Glória Patri)\)\.?$', rp['t'])
        if not mm: raise SystemExit('Compline, Passiontide R. In manus not read as expected: %r' % rp['t'])
        rla = '<h>Responsorium breve</h>\n<n>%s</n>\n<r>℟.</r> %s\n<r>℣.</r> %s\n<n>%s</n>\n<r>℟.</r> In manus.' % (om['t'], mm.group(1), mm.group(2), mm.group(3))          # p. 510 (pdf 588): "Comméndo spíritum meum. In manus tuas."; part54a B9, 22 Dec 2026
        hcue = A.first(LP, r'^Hymnus Christe qui lux es')
    hi = find(L, r'^Hymnus$')
    he = next(k for k in range(hi + 1, len(L)) if re.search(r'^Amen\.?$', L[k]['t']))
    hl, hp = A.lines_of(L[hi + 1:he + 1])
    if hl[-1] == 'Amen': hl[-1] = 'Amen.'
    hr = A.first(S.blocks(541, 541), r'^¶ Hymnus Christe, qui lux es')
    nk = next(k for k, r in PS.items() if r['head'].startswith('Canticum Simeonis'))
    done = set()
    for r in rows:
        la = day.b[r[0]]
        if la.startswith('<h>Responsorium breve</h>') and 'In manus tuas' in la:
            if pas: swap(day, H, r, rla, cite([om['pg'], rp['pg']]) + '; p. 53 (pdf 131, read on the page image 17 Dec 2026): "Et omisso Glória Patri., reincipitur R. In manus" (printed so); "(In Festis tamen Sanctorum dicitur R. In manus cum Glória Patri)" not applicable')
            else: day.k[r[0]] += '; "%s" (p. 52, pdf 130)' % rr['t'].lstrip('¶ ')
            done.add('R')
        elif la.startswith('<h>Hymnus</h>') and 'Te lucis' in la:
            nla = '<h>Hymnus</h>\n' + '\n'.join(hl)
            c = cite(hp + [L[hi]['pg']]) + ('; "%s" (p. 463, pdf 541)' % hr['t'].lstrip('¶ ') if hr else '') + (('; "%s" (p. 53, pdf 131)' % hcue['t']) if pas else '')
            swap(day, H, r, nla, c); done.add('hymn')
        elif la.startswith('<h>Canticum: Nunc dimittis</h>'):
            if pas: ab_, rub_ = ab, rub
            else: ab_, rub_ = A.first(L, r'^Ant\. Evígila'), A.first(L, r'^¶\s*Sequens Antiphona dicatur ad Nunc dimittis quotidie usque ad Sabbatum ante Dominicam iij')
            ll, en, pg, _ = A.psalm_rows(nk, A.ant_text(ab_['t']), ab_['pg'])
            swap(day, H, r, '<h>Canticum: Nunc dimittis</h>\n' + ll, cite(pg + [rub_['pg']]) + '; "%s" (p. 53, pdf 131)' % rub_['t'].lstrip('¶ '),
                 en='<h>Canticle: Nunc dimittis</h>\n' + en); done.add('nunc')
    if done != {'R', 'hymn', 'nunc'}: raise SystemExit('%s Compline: Lent parts placed: %s' % (day.date, sorted(done)))

def swap(day, H, r, la, c, en=None):
    """replace a row's Latin (and English) with a new text and citation (same place in the Hour)"""
    la = A.slips24.fix(A.slips24.rubrics(A.slips24.signs(la)[0])[0])[0]          # the same corrections as Day.add
    del day.b[r[0]]; day.k.pop(r[0], None)
    li = A.hid(day.date + H + la); day.b[li] = la; day.k[li] = c
    if en is None: en = A.english(la)[0]
    del day.b[r[1]]
    ei = A.hid(day.date + H + 'en' + en); day.b[ei] = en
    r[0], r[1] = li, ei

# ------------------------------------------------------------------ a feria of Lent, weeks I-IV
# short responsories the Psalter prints without the asterisk, read on the page image (S3, 17 Dec 2026): kept as printed
NOSTAR = [(155, 'R. Bonum mihi Dómine quod humiliásti me: ', 'printed without the asterisk, a gap in its place (p. 77, pdf 155, read on the page image 17 Dec 2026): the star supplied before the words repeated after the V.'),
          (162, 'R. Sépties in die laudem dixi tibi Dómine Deus meus: Ne perdas me.', 'printed without the asterisk, "Ne perdas me." beginning a new line (p. 84, pdf 162, read on the page image 17 Dec 2026): the star supplied before the words repeated after the V.'),
          (162, 'R. Declára super nos Deus Tuam misericórdiam.', 'printed without the asterisk (p. 84, pdf 162, read on the page image 17 Dec 2026): the star supplied before the words repeated after the V.'),
          (162, 'R. Príncipes persecúti sunt me gratis', 'printed without the asterisk (p. 84, pdf 162, read on the page image 17 Dec 2026): the star supplied before the words repeated after the V.'),
          (156, 'R. Erue a frámea Deus ánimam meam: Et de manu', 'printed without the asterisk (p. 78, pdf 156, read on the page image 17 Dec 2026): the star supplied before the words repeated after the V.')]

def hour_sec(f, hk):
    """the Psalter's section of a minor Hour of the feria; Monday's None is read inside Monday's Sext section (psec24 does not cut at
    "AD NONAM Hymnus", p. 82, pdf 159): Sext before that heading, None from it"""
    if f != 'f2' or hk not in ('sext', 'non') or ('f2', 'non') in SEC: return SEC[(f, hk)]     # proper24 (imported) splits it in SEC itself
    Q = SEC[('f2', 'sext')]
    i = find(Q, r'^AD NONAM')
    if i is None: raise SystemExit('Psalter: Monday None not where expected')
    return Q[:i] if hk == 'sext' else Q[i:]

def invitatory_passion(day, inv, rub):
    """Passiontide, ferias: "Invitatorium Adorémus Dóminum, * Qui nos redémit per crucem. ¶ Hoc Invitatorium deinceps quotidie dicatur
    usque ad Cenam Domini ferialibus diebus: et in fine Psalmi Veníte bis ex integro repetatur, prætermisso Glória Patri" (p. 517,
    pdf 595, read on the page image); Psalm 94 with its repetitions as set out pp. 56-57 (pdf 134-135) to the last verse, then the
    Invitatory twice in full (as set out for Passion Sunday, p. 511, pdf 589: "Non dicatur Glória Patri sed post ultimum Versum bis
    ex integro repetatur Invitatorium")"""
    it = re.sub(r'^Invitatorium,?\s+', '', inv['t']).strip()
    full, part = it.replace('* ', '').replace('*', ''), it.split('*')[-1].strip()
    ps94 = PS['94:1']
    L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + it]
    for kind, l in ps94['lines']:
        if kind == 'v' and l.startswith('Glória Patri'): break
        if kind == 'v': L.append(l)
        elif 'integrum' in l: L.append('<r>Ant.</r> ' + full)
        elif 'altera' in l: L.append('<r>Ant.</r> ' + part[0].upper() + part[1:])
    if not L[-1].startswith('<r>Ant.</r> ' + full): raise SystemExit('%s: Psalm 94 does not end with the whole Invitatory before Glória Patri' % day.date)
    L.append('<n>%s</n>' % rub['t'].lstrip('¶ '))
    L.append('<r>Ant.</r> ' + full)
    add(day, 'Matutinum', '\n'.join(L), [inv['pg'], rub['pg']] + ps94['pages'],
        note='p. 517 (pdf 595, read on the page image 17 Dec 2026); the Invitatory after the last verse "bis ex integro": the whole Invitatory after the verse Quadragínta annis (pp. 56-57) and once more, Glória Patri left out; as set out p. 511 (pdf 589)')

def build_lent_feria(date, e):
    w, f = lent_unit(date)
    if not 1 <= w <= 5 and not (w == 6 and f in ('f2', 'f3', 'f4')): raise SystemExit('%s: not in Lent weeks I-IV, Passion week or Monday to Wednesday of Holy Week' % date)
    hol = w == 6; T2 = lent_feria(6, 'f2') if hol else None; OH = '"Ordo hujus Feriæ servetur usque ad Vesperas proximæ Feriæ IV exclusive præter ea quæ propriis locis notantur" (p. 532, pdf 610)'
    pas = w >= 5                     # Passion week: the Psalter's parts "A DOMINICA (FERIA II POST DOMINICAM) IN PASSIONE AD CENAM DOMINI"
    ve = e['vesperae']
    day = A.Day(date, e)
    T = lent_feria(w, f)
    OR = orationes(T)
    if len(OR) != 2: raise SystemExit('%s: %d prayers printed with the feria' % (date, len(OR)))      # on Saturday the second is the Sunday's, in its I Vespers
    or_laud, or_vesp = OR
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H, e, matins=True)
    M = SEC[(f, 'mat')]
    if pas:
        T1 = lent_feria(5, 'f2'); inv = A.first(T1, r'^Invitatorium Adorémus'); ir = A.first(T1, r'^¶ Hoc Invitatorium deinceps')
        invitatory_passion(day, inv, ir)
        hb = psec(('f2', 'mat'), r'^A DOMINICA IN PASSIONE AD CENAM', r'^AB OCTAVA PASCHÆ')
        he = next(k for k in range(1, len(hb)) if re.search(r'Amen\.?$', hb[k]['t']))
        hl, hp = A.lines_of([b for b in hb[1:he + 1] if b['t'] != 'Hymnus'])
        hl = [re.sub(r'^P ange lingua', 'Pange lingua', l) for l in hl]       # the drop capital read apart
        hl = Z.restanza(hl, ['Pange lingua', 'De paréntis', 'Hoc opus', 'Quando venit', 'Vagit infans', 'Glória et honor'])
        hymn_add(day, H, P(hl, [hb[0]['pg']] + hp, note='"%s" (%s); the Hymn for Passiontide (p. 511, pdf 589: "Hymnus Pange lingua gloriósi, pag. 3" on the Sunday)' % (hb[0]['t'].rstrip(':'), cite([hb[0]['pg']], False))))
    else:
        inv = A.first(M, r'^Invitatorium'); ir = A.first(M, r'^¶ Prædictum Invitatorium')
        invitatory(day, P([inv['t']], [inv['pg']], note='"%s" (%s); "Invitatorium Feriæ per Annum" (%s)' % (ir['t'].lstrip('¶ '), cite([ir['pg']], False), Q469)), None)
        hb = psec(('f2', 'mat'), r'^A DOMINICA I QUADRAGESIMÆ AD DOMINICAM IN PASSIONE', r'^A DOMINICA IN PASSIONE')
        he = next(k for k in range(1, len(hb)) if re.search(r'Amen\.?$', hb[k]['t']))
        hl, hp = A.lines_of(hb[1:he + 1])
        hl = Z.restanza(hl, ['Summi largítor præmii', 'Nostra te consciéntia', 'Si rénuis', 'Ergo nunc', 'Summa nobis'])     # the layout by stanzas
        hymn_add(day, H, P(hl, [hb[0]['pg']] + hp, note='"Hymnus Summi largítor pag. 57" (%s)' % Q469))
    A._used.clear()
    Mi = [k for k, b in enumerate(M) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])]
    if len(Mi) == 4:          # Wednesday: "Feria IV etiam tres ultimi ad Matutinum, dicuntur de 2 loco, ac inde etiam sumuntur Antiphonæ, et V." (p. 438, pdf 516): the second "IN III NOCTURNO" (p. 117, pdf 195)
        if f != 'f4': raise SystemExit('%s: four Nocturn headings' % date)
        M = M[:Mi[2]] + M[Mi[3]:]; Mi = Mi[:3]
    if len(Mi) != 3: raise SystemExit('%s: %d Nocturns in the Psalter' % (date, len(Mi)))
    n = 0
    for nn in range(3):
        for k, a, apg in A.section_psalms(M[Mi[nn]:(Mi[nn + 1] if nn < 2 else len(M))], 'pa'):
            la, en, pg, r = A.psalm_rows(k, a, apg)
            add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=('<h>Psalms</h>\n' if n == 0 else '') + en,
                note=('§ XII.7 (p. [23]): "Psalmi ad Matutinum ... sine interruptione dicuntur cum suis novem Antiphonis, extra Tempus Paschale, usque ad tertium Versum inclusive, omissis Versibus primo et secundo"; "Antiphonæ et Psalmi de Feria" (%s)' % (Q517 if pas else Q469)) if n == 0 else None)
            n += 1
    if n != 9: raise SystemExit('%s: %d psalms at Matins' % (date, n))
    vi = A.first(M, r'^In feriali Officio Tempo ?re Passionis' if pas else r'^In feriali Officio Quadragesimæ'); vb = M[M.index(vi) + 1]
    if ' R. ' not in vb['t']: vb = dict(vb, t=vb['t'] + ' ' + M[M.index(vb) + 1]['t'])          # the R. read in a block of its own (pdf 196)
    v_add(day, H, P([vb['t']], [vi['pg'], vb['pg']], note='"%s" (%s): %s' % (vi['t'].rstrip(':').replace('Tempo re', 'Tempore'), cite([vi['pg']], False),
          ('"cum Versiculo proprio de Tempore Passionis, ut in Psalterio" (%s)' % Q517) if pas else ('"cum V. de Tempore Quadragesimæ ut in Psalterio" (%s)' % Q469))))
    A.pater_ante_lectionem(day, H)
    LES = feria_lessons(T)
    hom = any(re.match(r'^<r>Homil', l) for l in LES[0]['l'])
    if not hom and not hol: raise SystemExit('%s: the first lesson has no Homily' % date)
    b6, seven, b89 = bened9()
    if hol:             # the responsories printed with the feria (those of Palm Sunday); on Tuesday the reader numbered them iij, iij and set the third after Lauds (pdf 611)
        RH = [P([re.sub(r'\sV (?=[A-Z])', ' V. ', re.sub(r'^R\.\s*[ijvx]+[.:]?\s*', 'R. ', b['t']))], [b['pg']]) for b in T if re.match(r'^R\. ?[ij]+', b['t']) and '*' in b['t']]
        if len(RH) != 3 or any(' V. ' not in r['l'][0] for r in RH): raise SystemExit('%s: %d responsories printed with the feria' % (date, len(RH)))
    RS = sunday_resps(lent_sunday(w)) if not hol else None
    rnum = {'f2': (1, 2, 3), 'f5': (1, 2, 3), 'f3': (4, 5, 6), 'f6': (4, 5, 6), 'f4': (7, 8, 9), 'sab': (7, 8, 9)}[f]
    rcite = '§ IX.1 (pp. [20]-[21]): "a Septuagesima usque ad Cœnam Domini, Responsoria dominicalis Historiæ repetuntur per hebdomadam, quando de Feria agitur, hoc ordine: In secunda et quinta Feria tria prima: in tertia et sexta Feria, tria media: in quarta Feria et Sabbato, tria ultima"'
    br = A.first(S.blocks(468, 468), r'^¶ Hæc Benedictio et octo sequentes')
    for j in range(3):
        bt, bp = seven[True] if j == 0 else b89[j - 1]
        if hol and f == 'f3': bt, bp = b6[3 + j]
        if hol and f == 'f4' and j == 0: bt, bp = seven[False]
        hb_ = A.first(T, r'^Ante Lectiones dantur Benedictiones') if hol and f != 'f2' else None
        add(day, H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if j else '') + '%s\n<r>℟.</r> Amen.' % bt, [bp, br['pg']] + ([468] if j else []),
            note='"%s" (%s)' % (hb_['t'], cite([hb_['pg']], False)) if hb_ else 'three lessons with a Homily: the benedictions of the III Nocturn (RULES § 4; p. 390, pdf 468; p. 392, pdf 470: "Si autem sequatur Homilia")' + ('; "Jube domne benedícere omnibus semper præmittitur Benedictionibus" (p. 390)' if j else ''))
        lines, tnote = lesson_text(LES[j])
        add(day, H, '<h>Lectio %s</h>\n' % ROMN[j + 1] + '\n'.join(lines), LES[j]['pg'], note='; '.join(x for x in (LES[j].get('note'), tnote) if x) or None)
        r = RH[j] if hol else RS[rnum[j]]
        add(day, H, '<h>Responsorium %s</h>\n' % ROMN[j + 1] + '\n'.join(A.resp_lines(r['l'][0])), r['pg'],
            note='printed with the feria' if hol else 'R. %s of the Sunday (%s) by %s' % (ROMN[rnum[j]], cite(r['pg'], False), rcite))
    # ---------------- Lauds
    H = 'Laudes'
    va = psec((f, 'vante'), r'^(TEMPORE PASSIONIS|FERIA \w+ POST DOMINICAM IN PASSIONE|SABBATO POST DOMINICAM IN PASSIONE)' if pas else r'^IN QUADRAGESIMA',
              r'^(AB |A |IN |TEMPORE|FERIA|SABBATO|DOMINIC)')
    vb = A.first(va, r'^Ante Laudes')
    if hol: vb = A.first(T2, r'^Ante Laudes'); va = [dict(vb, t='printed with Monday')]
    add(day, H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vlines(re.sub(r'^Ante Laudes\.?\s*', '', vb['t']))), [va[0]['pg'], vb['pg']],
        note=OH if hol else '"%s" (%s)' % (va[0]['t'].rstrip(':'), cite([va[0]['pg']], False)))
    opening(day, H, e)
    A._used.clear()
    lp = [x for x in A.section_psalms(SEC[(f, 'laud2')], 'pa') if not x[0].startswith('C:canticum_zachariae')]   # the Benedictus printed in full on Monday
    ants = Z.pa_ants(SEC[(f, 'laud2')]) if not hol else Z.laud_ants(T)
    rub2 = A.first(S.blocks(516, 516), r'^In hac et sequentibus Feriis')
    if len(lp) != 5 or len(ants) != 5: raise SystemExit('%s Lauds: %d psalms %d antiphons' % (date, len(lp), len(ants)))
    for n, ((k, _, _), a) in enumerate(zip(lp, ants)):
        la, en, pg, r = A.psalm_rows(k, a['l'][0], None)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg + a['pg'] + ([rub2['pg'], 548] if n == 0 else []), en=('<h>Psalms</h>\n' if n == 0 else '') + en,
            note='; '.join(x for x in (('Lauds of the second place: "%s ..." (p. 438, pdf 516); "Psalmi Laudum ut in Psalterio ... Super Psalmos Antiphonæ ut in Psalterio" (%s)' % (rub2['t'][:110].rstrip(), Q470)) if n == 0 else None, a.get('note')) if x) or None)
    if pas:
        LL = psec(('f2', 'laud2'), r'^A DOMINICA IN PASSIONE AD CENAM', r'^MODUS DICENDI')
        nt = '"%s" (%s)' % (LL[0]['t'].rstrip(':'), cite([LL[0]['pg']], False))
        cap_add(day, H, noted(cap_of(LL), nt))
        hi = find(LL, r'^Hymnus$'); vi_ = find(LL, r'^V\.?\s')
        hl, hp = A.lines_of(LL[hi + 1:vi_])
        hymn_add(day, H, P(hl, [LL[hi]['pg']] + hp, note=nt))
        vs = LL[vi_]
        v_add(day, H, P([re.sub(r'^V\s', 'V. ', vs['t'])], [vs['pg']], note=nt))
    else:
        LL = psec(('f2', 'laud2'), r'^A DOMINICA I QUADRAG', r'^A DOMINICA IN PASSIONE')
        nt = '"Capitulum Convertímini, et Hymnus Jam Christe, pag. 70. V. Scuto circúmdabit" (%s)' % Q470
        cap_add(day, H, noted(cap_of(LL), nt))
        hi = find(LL, r'^Hymnus$'); hy = LL[hi + 1]
        hymn_add(day, H, P(Z.restanza([hy['t']], ['Jam, Christe sol justítiæ', 'Da tempus acceptábile', 'Quiddámque pœniténtiæ', 'Dies venit', 'Te rerum univérsitas']), [LL[hi]['pg'], hy['pg']], note=nt))
        vs = A.first(LL, r'^V\. Scuto')
        v_add(day, H, P([vs['t']], [vs['pg']], note=nt))
    cant_add(day, H, 'B', piece_after(T, r'^Ad Benedictus'))
    day.preces_major(e)
    if e['preces']['laudes']:
        pr = A.blocks_between(SEC[('f2', 'laud2')], r'^MODUS DICENDI PRECES IN LAUDIBUS', r'^AB OCTAVA PASCH')
        pl_, pp = A.lines_of(pr[1:])
        add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if not l.startswith('Kyrie') else l for l in pl_), pp, note='Preces by the engine (§ XLII, pp. [47]-[48])')
    oratio_add(day, H, {'oratio': noted(or_laud, 'the prayer printed with the feria')})
    for m in memoriae(date, e['laudes']['memoriae'], 'laud'): memoria_add(day, H, m)
    A.conclusion(day, H)
    # ---------------- Prime
    H = 'Prima'
    opening(day, H, e)
    Pq = SEC[(f, 'prim')]
    hy = A.blocks_between(Pq, r'^(AD PRIMAM )?Hymnus$', r'^Psalm|^P\w*lmus')
    ae = next((k for k, b in enumerate(hy) if k and re.search(r'Amen\.?$', b['t'])), None)
    if ae is not None: hy = hy[:ae + 1]
    hl, hp = A.lines_of(hy[1:])
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    A._used.clear()
    pss = [k for k, _, _ in A.section_psalms(Pq, 'pa')]
    PL = psec(('f2', 'prim'), r'^A FERIA II POST DOMINICAM IN PASSION', r'^(TEMPORE|AB |A )') if pas else \
        psec(('f2', 'prim'), r'^A FERIA II POST DOMINICAM I QUADRAG', r'^A FERIA II POST DOMINICAM IN PASSION')
    an = A.first(PL, r'^Ant\.')
    if hol: an = A.first(T2, r'^Ant\. Animæ impiórum')
    note4 = A.first(Pq, r'Quando ad Laudes d\W*\s*i?ctus fuerit Psalmus 50')
    if note4 is None: raise SystemExit('%s Prime: the note on the fourth psalm not found' % date)
    if 'Laudes d: ctus' in note4['t']: note4 = dict(note4, t=note4['t'].replace('Laudes d: ctus', 'Laudes dictus'))     # pdf 248 read "d: ctus" (as assemble24)
    pv = A.first(Pq, r'^¶ Antiphonæ pro Temporum varietate inveniuntur Feria II ad Primam')
    m = re.search(r'subjungitur Psalmus (\d+)', note4['t'])
    fourth = list(Z.ps_keys(int(m.group(1))))
    if len(pss) != 3 or len(fourth) != 1: raise SystemExit('%s Prime: psalms %s + %s' % (date, pss, fourth))
    antn = ('"%s" (%s); ' % (pv['t'].lstrip('¶ '), cite([pv['pg']], False)) if pv else '') + '"%s ... Ferialibus diebus Ant." (%s); "Ad Horas diei Psalmi de Feria currenti. Ant., Capitula et RR. in Profestis diebus dicenda usque ad Dominicam in Passione ponuntur in Psalterio Feria II" (%s)' % (PL[0]['t'].rstrip(':'), cite([an['pg']], False), Q470)
    a = A.ant_text(an['t'])
    for n, k in enumerate(pss + fourth):
        la, en, pg, r = A.psalm_rows(k)
        if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % a + la, '<h>Psalms</h>\n' + A.english('<r>Ant.</r> ' + a)[0] + '\n' + en
        if n == 3:
            la = '<n>%s</n>\n' % note4['t'].lstrip('¶ ') + la + '\n<r>Ant.</r> ' + a
            en = '<n>%s</n>\n' % A.EN_PREP + en + '\n' + A.english('<r>Ant.</r> ' + a)[0]; pg = pg + [note4['pg']]
        add(day, H, la, pg + [an['pg']], en=en, note=antn if n == 0 else None)
    D = SEC[('dom', 'prim')]
    cap = A.first(D, r'^Capitulum Zach'); capt = D[D.index(cap) + 1]
    cap_add(day, H, P(['<r>%s</r>' % re.sub(r'^Capitulum\s*', '', cap['t']), re.sub(r'\s*R\. Deo grátias\.$', '', capt['t'])], [cap['pg'], capt['pg']]))
    vx = A.first(D, r'^V\. Exsúrge')
    if pas:      # p. 515 (pdf 593, read on the page image): no R. Jesu Christe; V. Exsúrge immediately after the chapter
        pr_ = A.first(S.blocks(593, 593), r'^¶ Ab hac die usque ad Dominicam in Albis exclusive, non dicatur ad Primam')
        add(day, H, '<n>%s</n>\n' % re.sub(r'\s*V\. Exsúrge.*$', '', pr_['t'].lstrip('¶ ')) + '\n'.join(A.vr(vx['t'])), [pr_['pg'], vx['pg']],
            note='p. 515 (pdf 593, read on the page image 17 Dec 2026)')
    else:
        rr = A.first(D, r'^R\. Jesu Christe Fili Dei vivi')
        add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(rr['t'])), [rr['pg']])
        add(day, H, '\n'.join(A.vr(vx['t'])), [vx['pg']])
    if e['preces']['prima']:
        pr = A.blocks_between(D, r'^MODUS DICENDI PRECES AD PRIMAM', r'^¶ Si dictum fuerit')
        pl_, pp = A.lines_of(pr[1:])
        add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Dicto|Deinde)', l) else l for l in pl_), pp)
        day.question(H, 'Preces', 'Prime: the Preces (p. 31, pdf 109) say "Deinde Confíteor et Misereátur, ut supra": the site shows that line as printed, not the Confiteor written out again.', 'Brev. S.O.P. 1924, p. 31 (pdf 109)', status='settled', ruling='Ruling 16 Dec 2026: the Prime preces "Deinde Confíteor et Misereátur, ut supra" shown as printed')
    if not e['preces']['prima']: Z.confiteor_prime(day, H)
    ob = A.blocks_between(D, r'^¶ Si vero dictum fuerit Capitulum Pacem', r'^Dóminus vobíscum')
    ol, op = A.lines_of(ob[2:])
    add(day, H, '<h>Oratio</h>\nOrémus.\n' + ' '.join(ol), op + [ob[0]['pg']])
    A.conclusion(day, H, terminandi=False)
    def lectio(day, H, PR):
        reg = A.first(PR, r'^¶ Si vero de Regula')
        add(day, H, '<n>%s</n>' % reg['t'], [reg['pg']], note='"Ceteris vero diebus legendum est de Regula" (p. 395, pdf 473)')
        A.pretiosa_regula(day, H)                         # SHARED: the six texts of the Rule, p. 400 (pdf 478-479)
    A.pretiosa(day, H, lectio)
    # ---------------- Terce, Sext, None
    HS = {'tert': (('f2', 'tert'), 0), 'sext': (('f2', 'sext'), 0), 'non': (('f2', 'non'), 0) if ('f2', 'non') in SEC else (('f2', 'sext'), 1)}
    wk = 'Infra I et II Hebdomadam' if w <= 2 else 'Infra III et IV Hebdomadam' if w <= 4 else None
    oa = A.first(S.blocks(535, 535), r'^¶ Ab hac die et deinceps usque ad Cenam Domini exclusive, Orationes')
    pn = A.first(S.blocks(536, 536), r'^¶ Ab hac die usque ad Feriam iv ante Cenam Domini')
    for H, hk in Z.HOURS:
        opening(day, H, e)
        hb = A.blocks_between(SEC[('dom', hk)], r'^(AD \w+ )?Hymnus$', r'(^|\s)Amen\.?$', incl_end=True)
        hl, hp = A.lines_of(hb[1:])
        hl[0] = re.sub(r'^R ector\b', 'Rector', hl[0])
        if hl[-1] == 'Amen': hl[-1] = 'Amen.'
        add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
        Q = psec(HS[hk][0], r'^A FERIA II POST DOMINICAM IN PASSION', r'^(TEMPORE|AB |A )', HS[hk][1]) if pas else \
            psec(HS[hk][0], r'^A FERIA II POST DOMINICAM I QUADRAG', r'^A FERIA II POST DOMINICAM IN PASSION', HS[hk][1])
        an = A.first(Q, r'^Ant\.')
        A._used.clear()
        keys = [k for k, _, _ in A.section_psalms(hour_sec(f, hk), 'pa')]
        Z.group_psalms(day, H, keys, A.ant_text(an['t']), an['pg'], note='"%s ... Ferialibus diebus Ant." (%s); %s' % (Q[0]['t'].rstrip(' :'), cite([an['pg']], False), Q596 if pas else Q470))
        cap_add(day, H, cap_of(Q))
        wi = find(Q, r'^' + wk) if wk else 0
        ri = find(Q, r'^R\. ', wi)
        grp = run_on(Q, ri, stop=r'^(V\.\s|Infra|Kyrie)')
        rt = join_blocks(grp)
        if ' V. ' not in rt and Q[ri + len(grp)]['t'].startswith('V. ') and 'Glória' in Q[ri + len(grp)]['t']:      # the V. read in a block of its own (pdf 156)
            grp = grp + run_on(Q, ri + len(grp), stop=r'^(V\.\s|Infra|Kyrie)'); rt = join_blocks(grp)
        if ' V. ' not in rt: raise SystemExit('%s %s: the short responsory %r' % (date, H, rt[:60]))
        if grp[0]['pg'] == 159 and rt.startswith('R. Servus tuus ego sum: Da mihi'): rt = rt.replace('sum: Da', 'sum: * Da', 1)      # the asterisk is there, faint (p. 81, pdf 159, read on the page image 17 Dec 2026)
        eyen = next((x for x in NOSTAR if x[0] == grp[0]['pg'] and rt.startswith(x[1])), None)
        if '*' not in rt and not eyen: raise SystemExit('%s %s: the short responsory printed without its asterisk (to read on the image): %r' % (date, H, rt[:80]))
        add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(rt)), [b['pg'] for b in grp] + [Q[wi]['pg']],
            note=(('"%s" (%s); the Responsoria of the Hours by the week: %s' % (Q[wi]['t'].rstrip(':'), cite([Q[wi]['pg']], False), Q469)) if wk else
                  ('"%s" (p. 510, pdf 588)' % RGP)) + (('; ' + eyen[2]) if eyen else ''))
        vi2 = next(k for k in range(ri + len(grp), len(Q)) if Q[k]['t'].startswith('V. '))
        vg = run_on(Q, vi2, stop=r'^(Kyrie|R\.|V\.|Infra|¶|Ferialibus)')        # a V. broken over two blocks (pdf 159)
        v_add(day, H, P([join_blocks(vg)], [b['pg'] for b in vg]))
        kb = A.first(Q, r'^Kyrie')
        if e['preces']['nona' if hk == 'non' else 'horae']:
            add(day, H, '<h>Preces</h>\n' + re.sub(r'\s*Dóminus vobíscum\. Orémus\.? Oratio Feriæ\.?$', '', kb['t']), [kb['pg']] + ([pn['pg']] if hk == 'non' else []),
                note=('"%s" (p. 458, pdf 536)' % pn['t'].lstrip('¶ ')) if hk == 'non' else None)
        oratio_add(day, H, {'oratio': noted(or_laud, '"%s" (p. 457, pdf 535); "Oratio Feriæ" (%s)' % (oa['t'].lstrip('¶ '), cite([kb['pg']], False)))})
        A.conclusion(day, H)
    if ve['of'] != 'cur':
        vesp_next(day, date, e, f)
        Z.compline24(day, e, 'dom' if e['completorium']['psalms'] == 'dom' else f); Z.compline_sept(day, date); Z.compline_quad(day, date, e)
        return day
    # ---------------- Vespers (of the feria)
    H = 'Vespera'
    opening(day, H, e)
    A._used.clear()
    vp = [x for x in A.section_psalms(SEC[(f, 'vesp')], 'pa') if not x[0].startswith('C:')]
    if len(vp) != 5 or any(a is None for _, a, _ in vp): raise SystemExit('%s Vespers psalms: %s' % (date, vp))
    for n, (k, a, apg) in enumerate(vp):
        la, en, pg, r = A.psalm_rows(k, a, apg)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg + ([548] if n == 0 else []), en=('<h>Psalms</h>\n' if n == 0 else '') + en,
            note=('"Psalmi Vesperarum cum suis Antiphonis ut in Psalterio; et sic in Feriis usque ad Cenam Domini" (%s)' % Q470) if n == 0 else None)
    if pas:
        VL = psec(('f2', 'vesp'), r'^A FERIA II POST DOMINICAM IN PASSION', r'^(TEMPORE|AB |A |MODUS)')
        nt = '"%s" (%s)' % (VL[0]['t'].rstrip(':'), cite([VL[0]['pg']], False))
    else:
        VL = psec(('f2', 'vesp'), r'^A FERIA II POST DOMINICAM I QUADRAG', r'^A FERIA II POST DOMINICAM IN PASSION')
        nt = '"Capitulum Convertímini, et Hymnus Audi benígne, pag. 88. V. Angelis suis" (%s)' % Q470
    cap_add(day, H, noted(cap_of(VL), nt))
    hi = find(VL, r'^Hymnus$')
    he = next(k for k in range(hi + 1, len(VL)) if re.search(r'Amen\.$', VL[k]['t']))
    hl, hp = A.lines_of(VL[hi + 1:he + 1])
    hl = [('<n>%s</n>' % l) if l.startswith('Hic genuflectitur') else l for l in hl]
    hymn_add(day, H, P(hl, [VL[hi]['pg']] + hp, note=nt))
    vb = A.first(VL, r'^V\. (Eripe me Dómine ab hómine|Angelis suis)')
    v_add(day, H, P([vb['t']], [vb['pg']], note=nt))
    cant_add(day, H, 'M', piece_after(T, r'^Ad Magnificat'))
    rp = A.first(VL, r'^Ad Magnificat Antiphona propria\. Et dicuntur Preces cum Oratione Feriæ')
    if e['preces']['vesperae']:
        pv = A.blocks_between(SEC[('f2', 'vesp')], r'^MODUS DICENDI PRECES IN VESPERIS', r'^(AD |A |AB |IN |FERIA )')
        pl_, pp = A.lines_of(pv[1:])
        add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if not l.startswith('Kyrie') else l for l in pl_), pp + [rp['pg']],
            note='"%s" (%s); Preces by the engine (§ XLII, pp. [47]-[48])' % (rp['t'], cite([rp['pg']], False)))
    if e['key'] == 'Quad6w': add(day, H, '<n>Non dicantur Preces.</n>', [614], eye=True)
    oratio_add(day, H, {'oratio': noted(or_vesp, 'the Vespers prayer printed with the feria: "ad Vesperas autem dicantur propriæ per singulas Ferias notatæ" (p. 457, pdf 535)')})
    if e['key'] == 'Quad6w': add(day, H, '<n>Non fiat aliqua Memoria.</n>', [614], eye=True)
    for m in memoriae(date, ve['memoriae'], 'vesp'): memoria_add(day, H, m)
    A.conclusion(day, H)
    if not pas and d_(date) >= easter(int(date[:4])) - datetime.timedelta(days=29):
        Z.compline24(day, e, f); Z.compline_sept(day, date); Z.compline_quad(day, date, e)
    else: compline_lent(day, e, f, pas)
    if hol and f == 'f4':          # p. 536 (pdf 614): no Salve Regina after the Compline of Wednesday in Holy Week
        H = 'Completorium'; b_ = S.blocks(614, 614); x = A.first(b_, r'^Completorium de Feria more solito absque Prostrationibus')
        rows = day.h[H]; n_ = len(rows)
        day.h[H] = [r for r in rows if not (day.b[r[0]].startswith('<h>Salve Regina') or day.b[r[0]].startswith('<n>Data Benedictione ut supra') or 'Dignáre me laudáre te Virgo' in day.b[r[0]])]
        if n_ - len(day.h[H]) != 3 or x is None: raise SystemExit('%s: Compline without the Salve Regina: %d rows left out' % (date, n_ - len(day.h[H])))
        add(day, H, '<n>%s</n>' % x['t'], [x['pg']])
    return day
def d_(date): return datetime.date.fromisoformat(date)

# ------------------------------------------------------------------ rows: remove / replace (same place in the Hour)
def drop_row(day, H, pred):
    rows = day.h[H]
    i = next(k for k, r in enumerate(rows) if pred(day.b[r[0]]))
    r = rows.pop(i)
    for x in r: day.b.pop(x, None); day.k.pop(x, None)
    return i

def pdom_hymn(key, start, stanzas, end=r'^(V\.?\s|Ad Magnificat)'):
    """a hymn of a Psalter section by its heading, set out by stanzas; a rubric line ("Hic genuflectitur ...") kept as a rubric"""
    Q = SEC[key]
    i = find(Q, start)
    hi = find(Q, r'(^|\s)Hymn\w*$', i - 1)
    j = next(k for k in range(hi + 1, len(Q)) if re.match(end, Q[k]['t']) or re.search(r'(^|\s)Amen\.$', Q[k - 1]['t']) and k > hi + 1)
    hl, hp = A.lines_of(Q[hi + 1:j])
    hl = [l for l in hl if l.strip()]
    rub = [l for l in hl if l.startswith('Hic genuflectitur')]
    hl = Z.restanza([l for l in hl if not l.startswith('Hic genuflectitur')], stanzas)
    if rub:
        k = next(n for n, l in enumerate(hl) if l.startswith('O Crux ave'))
        hl.insert(k, '<n>%s</n>' % rub[0])
    return P(hl, [Q[i]['pg']] + hp, note='"%s" (%s)' % (Q[i]['t'].rstrip(' :'), cite([Q[i]['pg']], False)))

def bvm_sun_vesp():
    """the Memoria of Our Lady at the II Vespers of a Sunday as printed in the Psalter, p. 45 (pdf 123), "DE B. MARIA V. IN DOMINICIS":
    Ant. Regáli, V. Ora pro nobis, R. Ut digni, Oratio Prótege; "T. P. Allelúia" (printed after each) left out outside Paschaltide"""
    V = SEC[('dom', 'vesp')]
    hd = A.first(V, r'^DE B\. MARIA V\. IN DOMINICIS'); rb = A.first(V, r'^In omnibus Dominicis per totum annum')
    a = A.first(V, r'^Ant\. Regáli'); v = A.first(V, r'^V\. Ora pro nobis'); r = A.first(V, r'^R\. Ut digni')
    o = V[V.index(A.first(V, r'^Oratio$', )) + 1] if False else None
    oi = next(k for k in range(V.index(r) + 1, len(V)) if V[k]['t'] == 'Oratio')
    o = V[oi + 1]
    tp = lambda t: re.sub(r'\s*T\. P\. Allelúia\.?$', '', t)
    return mem('de S. Maria', P([tp(a['t'])], [a['pg']]), P([tp(v['t']) + ' ' + tp(r['t'])], [v['pg'], r['pg']]), P([o['t']], [V[oi]['pg'], o['pg']]),
               note='"%s %s" (%s); "T. P. Allelúia" printed after the antiphon, V. and R. left out outside Paschaltide' % (hd['t'], rb['t'][:150] + '...', cite([hd['pg']], False)))

def bvm_sun_laud():
    """the Memoria of Our Lady at Sunday Lauds, p. 20 (pdf 98), as sancti24.bvm_sun(), with "T. P. Allelúia" (printed after the antiphon,
    read "T P. Allelúia") left out outside Paschaltide as sancti24 already does for the V."""
    m = Z.bvm_sun()
    a = dict(m['ant']); a['l'] = [re.sub(r'\s*T\.? ?P\. Allelúia\.?$', '', a['l'][0])]
    a['note'] = (a.get('note') + '; ' if a.get('note') else '') + '"T. P. Allelúia" of the antiphon omitted outside Paschaltide'
    return dict(m, ant=a)

def tp_out(day, H):
    """outside Paschaltide the antiphon of a Memoria printed with "T. P. Allelúia." (Ant. Regáli, p. 45, pdf 123) is said without it, as
    sancti24.bvm_sun_v() already does for its V. ("T. P. Allelúia" omitted outside Paschaltide)"""
    for r in day.h[H]:
        t = day.b[r[0]]
        if t.startswith('<h>Memoria') and ' T. P. Allelúia.' in t.split('\n')[1]:
            ls = t.split('\n'); ls[1] = ls[1].replace(' T. P. Allelúia.', '')
            swap(day, H, r, '\n'.join(ls), day.k[r[0]] + '; "T. P. Allelúia" of the antiphon omitted outside Paschaltide')

def lent_sunday_v1(date):
    """I Vespers of a Sunday of Lent or Passiontide as printed at the end of the Saturday before it: its R., antiphon and prayer, with
    the chapter, hymn and versicle of those Vespers (pp. 462-463, pdf 540-541: "Capitulum Hortámur vos ... R. Emendémus ... Hymnus Audi
    benígne, pag. 203. V. Angelis suis"; on the other Saturdays the Psalter's "A DOMINICA I QUADRAGESIMÆ AD DOMINICAM IN PASSIONE", p. 43)"""
    d = datetime.date.fromisoformat(date); w = (d - (easter(d.year) - datetime.timedelta(days=42))).days // 7 + 1 if (easter(d.year) - d).days < 43 else 0
    if w == 0: T = Z.seg(540, 541, r'^AD VESPERAS', r'^AD COMPLETORIUM')
    else:
        T = lent_feria(w, 'sab'); T = T[next(k for k, b in enumerate(T) if re.match(r'^AD VESPERAS', b['t'])):]
        j = next((k for k, b in enumerate(T) if re.match(r'^(IN|AD) COMPLETORIO', b['t'])), len(T)); T = T[:j]
    if w >= 4:           # Passion and Palm Sunday (p. 510, pdf 588; p. 523, pdf 601)
        ri = find(T, r'^R\. '); rb = run_on(T, ri, stop=r'^(¶|Hymnus)'); rt = join_blocks(rb)
        rt = re.sub(r'\s*Non dicatur Glória Patri, sed repetatur R\. (Multiplicáti sunt), usque ad V\. Nequándo, exclusive\..*$', r' R. \1.', rt)          # said again whole in place of the Glória Patri (p. 510, pdf 588; part54a B10, 22 Dec 2026), as p. 523 (pdf 601) prints it: "— Sed tu. R. Circumdedérunt."
        rt = re.sub(r'\s*Non dicatur Glória Patri.*$', '', rt); oi = find(T, r'^Oratio$'); vb = A.first(T, r'^V\. Eripe me'); hc = A.first(T, r'^Hymnus Vexílla')
        hy = pdom_hymn(('dom', 'vesp'), r'^DOMINICIS IN PASSIONE ET IN RAMIS', ['Vexílla Regis', 'Quo vulnerátus', 'Impléta sunt', 'Arbor decóra', 'Beáta, cujus', 'O Crux ave', 'Te summa'])
        cp = cap_of(T); cp = dict(cp, l=[re.sub('Dómine defénson', 'Dómine defénsor', x) for x in cp['l']])
        return {'cap': cp, 'resp': P([rt.replace('defénson', 'defénsor')], [b['pg'] for b in rb], note='"Non dicatur Glória Patri" (p. 510, pdf 588)'), 'hymn': noted(hy, '"%s" (%s)' % (hc['t'], cite([hc['pg']], False))), 'V': P([vb['t']], [vb['pg']]),
                'magn': piece_after(T, r'^Ad Magnificat'), 'oratio': P([join_blocks(run_on(T, oi + 1, stop=r'^DOMINICA'))], [T[oi]['pg']]), 'names': None}
    ri = find(T, r'^R\. '); R = P([join_blocks(run_on(T, ri))], [b['pg'] for b in run_on(T, ri)])
    VS = psec(('dom', 'vesp'), r'^A DOMINICA I QUADRAGESIMÆ AD DOMINICAM IN PASSIONE', r'^(Ad Memoriam|¶|DOMINIC|A |AB |[A-Z]{6,} [A-Z]{3,})')
    nt = '"%s" (%s)' % (VS[0]['t'].rstrip(' :'), cite([VS[0]['pg']], False)); vb = A.first(VS, r'^V\. Angelis suis')
    oi = find(T, r'^Oratio$')
    return {'cap': noted(cap_of(VS), nt), 'resp': R, 'hymn': lent_vesp_hymn(nt), 'V': P([vb['t']], [vb['pg']], note=nt), 'magn': piece_after(T, r'^Ad Magnificat'),
            'oratio': P([join_blocks(run_on(T, oi + 1))], [T[oi]['pg']] + [b['pg'] for b in run_on(T, oi + 1)]), 'names': None}
def lent_vesp_hymn(nt):
    VL = psec(('f2', 'vesp'), r'^A FERIA II POST DOMINICAM I QUADRAG', r'^A FERIA II POST DOMINICAM IN PASSION')
    VS = psec(('dom', 'vesp'), r'^A DOMINICA I QUADRAGESIMÆ AD DOMINICAM IN PASSIONE', r'^(Ad Memoriam|¶|DOMINIC|A |AB |[A-Z]{6,} [A-Z]{3,})')
    hi = find(VS, r'(^|\s)Hymn\w*$'); he = next(k for k in range(hi + 1, len(VS)) if re.search(r'Amen\.?$', VS[k]['t']))
    hl, hp = A.lines_of(VS[hi + 1:he + 1]); return P(hl, [VS[hi]['pg']] + hp, note=nt)

def build_lent_sunday(date, e):
    """Dominica I-IV Quadragesimæ (pp. 463-504, pdf 541-582): the Proper, with the Psalter's Sunday: "Psalmi et Antiphonæ de Dominica cum VV.
    Nocturnorum de Tempore Quadragesimæ, ut in Psalterio"; hymn "Summi largítor præmii, pag. 3"; Lauds II with the antiphons of the Proper,
    "Capitulum Hortámur vos, et Hymnus Jam Christe, pag. 17"; Vespers "Antiphonæ super Psalmos et Psalmi ut in Dominicis per Annum, pag. 39.
    Capitulum Hortámur vos, et Hymnus Audi benígne Cónditor, pag. 43" """
    f = 'dom'; w = int(e['key'][4]); bl = [dict(x, t=re.sub(r'^Lecto (?=[ijv]+$)', 'Lectio ', x['t'])) for x in lent_sunday(w)]      # "Lecto iv" (pdf 542): printed so
    b2 = []
    for x in bl:             # "Lectio vij" | "Cap. 4" on two lines (pdf 544)
        if re.match(r'^Cap\.\s*\d+\.?$', x['t']) and b2 and re.match(r'^Lectio [ijvx]+$', b2[-1]['t']): b2[-1] = dict(b2[-1], t=b2[-1]['t'] + ' ' + x['t'])
        else: b2.append(x)
    bl = b2
    if not any(x['t'] == 'AD MATUTINUM' for x in bl): bl = [bl[0], dict(bl[0], t='AD MATUTINUM')] + bl[1:]
    iv = next(k for k, x in enumerate(bl) if re.match(r'^AD VESPERAS$', x['t']))
    u = Z.parts(bl[:iv]); u['vesp'] = bl[iv:]; O = {'names': None}; mat = u['mat']
    ii = find(mat, r'^Invitatorium'); ib = run_on(mat, ii, stop=r'^(Psalm|Hymnus|Ps\.)'); it = re.sub(r'^Invitatorium\s*', '', join_blocks(ib))
    if w == 2:            # Psalm 94 set out on the Sunday itself (p. 476, pdf 554): the invitatory is a part of the psalm
        full, part = it.replace('* ', ''), it.split('* ')[-1]
        i0 = mat.index(A.first(mat, r'^Psalmus 94')); i1 = mat.index(A.first(mat, r'^Hymnus Summi'))
        L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + it]; i = i0 + 1
        while i < i1:
            t = mat[i]['t'].strip()
            if t.startswith('V. ') and i + 1 < i1 and not re.match(r'^(V\.|Et Rex|Quóniam Deus|Quo dicto)', mat[i + 1]['t']): i += 1; t = join_blocks([mat[i - 1], mat[i]])
            q = Z.plainl(t)
            if q in (Z.plainl(full), Z.plainl(part)): L.append('<r>Ant.</r> ' + t)
            elif re.match(r'^Quo dicto', t): L.append('<n>%s</n>' % t)
            elif re.match(r'^V\. Glória Patri', t): G, gp = A.gloria(); L += G
            else: L.append(re.sub(r'^V\.\s*', '', t))
            i += 1
        O['inv_rows'] = ('\n'.join(L), [b['pg'] for b in ib] + [b['pg'] for b in mat[i0:i1]], 'Psalm 94 as printed for this Sunday, p. 476 (pdf 554)')
    else: O['inv'] = P([it], [b['pg'] for b in ib])
    hc = A.first(mat, r'^Hymnus Summi')
    M = SEC[('dom', 'mat')]; hi = find(M, r'^Summi largítor'); he = next(k for k in range(hi, len(M)) if re.search(r'Amen\.?$', M[k]['t']))
    hl, hp = A.lines_of(M[hi:he + 1])
    O['hymn_mat'] = P(Z.restanza(hl, ['Summi largítor præmii', 'Nostra te consciéntia', 'Si rénuis', 'Ergo nunc', 'Summa nobis']), hp, note='"%s" (%s)' % (hc['t'], cite([hc['pg']], False)))
    noct = Z.sunday_noct(); idx = [k for k, b in enumerate(M) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])] + [find(M, r'^Canticum SS\. Ambrosii')]
    pc = A.first(mat, r'^(Psalm\w*|Ps\.) et Ant.*Quadragesim')
    O['noct'] = []
    for n in range(3):
        nb = M[idx[n]:idx[n + 1]]; li = find(nb, r'^In Quadragesima'); vb = nb[li + 1]
        O['noct'].append((noct[n][0], P([vb['t']], [nb[li]['pg'], vb['pg']], note='"%s" (%s); "%s" (%s)' % (nb[li]['t'].rstrip(':.'), cite([nb[li]['pg']], False), pc['t'], cite([pc['pg']], False)))))
    O['noct_note'] = 'the Sunday\'s psalms and antiphons "Per Annum", Psalter pp. 4-9 (pdf 80-85): "%s" (%s)' % (pc['t'], cite([pc['pg']], False))
    O['lessons'] = {}; O['resp'] = {}; RS = sunday_resps(lent_sunday(w))
    for n, nk in enumerate(('n1', 'n2', 'n3')):
        Ls = Z.nlessons(u[nk], 3 * n + 1)
        for j in range(3): O['lessons'][3 * n + j + 1] = Ls[j]; O['resp'][3 * n + j + 1] = RS[3 * n + j + 1]
    nd = A.first(S.blocks(513, 513), r'^¶ Non dicatur Te Deum')
    O['ix_repeat'] = (nd['t'].lstrip('¶ '), [nd['pg']], '"%s" (p. 435, pdf 513)' % nd['t'].lstrip('¶ '))
    O['ante_laudes'] = piece_after(bl, r'^Ante Laudes'); A._used.clear()
    keys = [k for k, _, _ in A.section_psalms(SEC[('dom', 'laud2')], 'pa')]; ants = Z.laud_ants(u['laud'])
    if len(ants) != 5 or len(keys) != 5: raise SystemExit('%s Lauds: %d antiphons, %d psalms' % (date, len(ants), len(keys)))
    rub = A.first(SEC[('dom', 'laud2')], r'^In Dominicis a Septuagesima')
    O['laud_items'] = [(k, re.sub(r'\s*Psalmus .*$', '', a['l'][0]), a['pg'], None) for k, a in zip(keys, ants)]
    O['laud_note'] = 'Lauds II of the Psalter, pp. 13-16 (pdf 91-94): "%s"; the antiphons of the Proper (%s)' % (rub['t'], cite(ants[0]['pg'], False))
    LS = psec(('dom', 'laud2'), r'^DOMINICA I QUADRAGESIMÆ ET SEQUENTIBUS', r'^(MODUS|DOMINIC|[A-Z]{6,} [A-Z]{3,})')
    lc = A.first(u['laud'], r'^Capitulum Hortámur'); nt = '"%s" (%s); "%s" (%s)' % (LS[0]['t'].rstrip(' :'), cite([LS[0]['pg']], False), lc['t'], cite([lc['pg']], False))
    O['laud_cap'] = noted(cap_of(LS), nt); hi = find(LS, r'(^|\s)Hymnus$'); vi_ = find(LS, r'^V\.?\s'); hl, hp = A.lines_of(LS[hi + 1:vi_])
    O['laud_hymn'] = P(Z.restanza(hl, ['Jam, Christe sol justítiæ', 'Da tempus acceptábile', 'Quiddámque pœniténtiæ', 'Dies venit', 'Te rerum univérsitas']), [LS[hi]['pg']] + hp, note=nt)
    O['laud_V'] = P([LS[vi_]['t']], [LS[vi_]['pg']], note=nt)
    O['bened'] = piece_after(u['laud'], r'^Ad Benedictus'); O['oratio'] = Z.piece_oratio(u['laud'])
    O['mem_laud'] = lent_mems(date, e['laudes']['memoriae'], 'laud')
    A._used.clear(); pk = [k for k, _, _ in A.section_psalms(SEC[('dom', 'prim')], 'pa')]
    if pk[3:7] != ['92:1#1', '99:2#1', '118:1#1', '118:17#1']: raise SystemExit('%s Prime: psalms %s' % (date, pk))
    pa = piece_after(u['prim'], r'^Ant\.'); rb = A.first(SEC[('dom', 'prim')], r'^¶ A Septuagesima usque ad Dominicam Palmarum')
    O['prime_psalms'] = (pk[3:7], re.sub(r'\s*Psalmus .*$', '', Z.ant_of(pa['l'][0])), pa['pg']); O['prime_note'] = '"%s" (p. 25, pdf 103)' % rb['t'].lstrip('¶ ')
    g = O['lessons'][7]; gi = next(k for k, l in enumerate(g['l']) if l.startswith('<r>Homil'))
    O['pretiosa'] = P(g['l'][:gi], g['pg'][:1], note='the Gospel of the Sunday as printed at lesson vij (%s), before the Homily: "De Evangelio occurrente legendum est omnibus diebus Dominicis" (p. 395, pdf 473)' % cite(g['pg'][:1], False))
    O['hours'] = {}; O['hour_psalms'] = {}
    u1 = Z.parts(lent_sunday(1)[:next(k for k, x in enumerate(lent_sunday(1)) if x['t'] == 'AD VESPERAS')]) if w != 1 else u
    for hk in ('tert', 'sext', 'non'):
        A._used.clear(); hps = A.section_psalms(SEC[('dom', hk)], 'pa'); hb = u[hk]; a = piece_after(hb, r'^Ant\.?\s')
        ri = find(hb, r'^R\. '); vv = [b for b in hb if b['t'].startswith('V. ')]; rn = None
        if ri is None:
            ri = find(u1[hk], r'^R\. '); hr_ = u1[hk]; rn = 'the responsory of the I Sunday'
            if w != 2: raise SystemExit('%s %s: no short responsory' % (date, hk))
        else: hr_ = hb
        rb_ = run_on(hr_, ri, stop=r'^(V\. (Dicet|Ipse|Scápulis)|¶)')
        rt = join_blocks(rb_)
        if '*' not in rt and rb_[0]['pg'] == 558 and rt.startswith('R. Partícipem'): rn = 'printed without the asterisk, a gap in its place (p. 480, pdf 558, read on the page image 17 Dec 2026): kept as printed'
        if ' V. ' not in rt or ('*' not in rt and not rn): raise SystemExit('%s %s: the short responsory %r' % (date, hk, rt[:60]))
        O['hours'][hk] = {'cap': Z.cap_of(hb), 'rbr': P([rt], [b['pg'] for b in rb_], note=rn), 'V': P([vv[-1]['t']], [vv[-1]['pg']])}
        O['hour_psalms'][hk] = ([k for k, _, _ in hps], re.sub(r'^Ant\.?\s*', '', a['l'][0]), a['pg'])
    day = A.Day(date, e)
    Z.matins(day, O, e); Z.lauds(day, O, e, f); Z.prime(day, O, e, f); Z.minor(day, O, e, f)
    if e['vesperae']['of'] == 'cur':
        VS = psec(('dom', 'vesp'), r'^A DOMINICA I QUADRAGESIMÆ AD DOMINICAM IN PASSIONE', r'^(Ad Memoriam|¶|DOMINIC|A |AB |[A-Z]{6,} [A-Z]{3,})')
        vc = A.first(u['vesp'], r'^Capitulum Hort'); vnt = '"%s" (%s)' % (vc['t'], cite([vc['pg']], False)); vb_ = A.first(VS, r'^V\. Angelis suis'); psn = A.first(u['vesp'], r'^Antiphonæ super Psalmos')
        VO = {'cap': noted(Z.cap_of(VS), vnt), 'hymn': lent_vesp_hymn(vnt), 'V': P([vb_['t']], [vb_['pg']], note=vnt), 'magn': piece_after(u['vesp'], r'^Ad Magnificat'), 'oratio': O['oratio'], 'names': None,
              'ps_note': '"%s" (%s)' % (psn['t'].rstrip('.'), cite([psn['pg']], False))}
        Z.vespers_sunday(day, e, VO, lent_mems(date, e['vesperae']['memoriae'], 'vesp'))
    else: vesp_next(day, date, e, f)
    Z.compline24(day, e, 'dom' if e['completorium']['psalms'] == 'dom' else f); Z.compline_sept(day, date); Z.compline_quad(day, date, e)
    return day
def lent_sunday_mem(date, hour, m):
    """the Memoria of a Sunday of Lent: at its Lauds or II Vespers its own antiphon, the versicle of the Hour (V. Scuto circúmdabit, V. Angelis
    suis) and its prayer; at the Saturday's Vespers those of its I Vespers"""
    d = datetime.date.fromisoformat(date)
    if d.weekday() == 5:
        V = lent_sunday_v1(date); return {'title': 'Dominicæ', 'own': (V['magn'], V['V']), 'oratio': V['oratio'], 'hour': hour}
    w = (d - (easter(d.year) - datetime.timedelta(days=42))).days // 7 + 1
    if d.weekday() != 6 or not 1 <= w <= 4: return None
    bl = lent_sunday(w); iv = next(k for k, x in enumerate(bl) if x['t'] == 'AD VESPERAS'); u = Z.parts(bl[:iv]); o = Z.piece_oratio(u['laud'])
    if hour == 'laud':
        LS = psec(('dom', 'laud2'), r'^DOMINICA I QUADRAGESIMÆ ET SEQUENTIBUS', r'^(MODUS|DOMINIC|[A-Z]{6,} [A-Z]{3,})'); vb = A.first(LS, r'^V\.?\s'); a = piece_after(u['laud'], r'^Ad Benedictus')
    else: vb = A.first(bl[iv:], r'^V\. Angelis suis'); a = piece_after(bl[iv:], r'^Ad Magnificat')
    return {'title': 'Dominicæ', 'own': (a, P([vb['t']], [vb['pg']])), 'oratio': o, 'hour': hour}
def lent_mems(date, ms, hour):
    """Our Lady's Memoria on Sundays by the Psalter (pp. 20, 45), the others by sancti24.mem_list, in the engine's order"""
    out = Z.mem_list([m for m in ms if m['kind'] != 'bvmSun'], date, hour)
    if any(m['kind'] == 'bvmSun' for m in ms): out.append(bvm_sun_laud() if hour == 'laud' else bvm_sun_vesp())
    return out
def vesp_next(day, date, e, f):
    """the Vespers of the following Office, by sancti24"""
    V = Z.vesp_of(date, e)
    if V[0] == 'big': Z.vespers_big(day, e, V[1], V[2])
    elif V[0] == 'sun': Z.vespers_sunday(day, e, V[1], V[2])
    else: Z.vespers_any(day, e, f, V)

# ------------------------------------------------------------------ Passion Sunday (pp. 511-516, pdf 589-594)
PASS_SUN = (589, 595, r'^DOMINICA IN PASSIONE AD MATUTINUM', r'^FERIA SECUNDA')
PALM_SUN = (601, 607, r'^IN RAMIS PALMARUM', r'^FERIA SECUNDA')
def sun_mems(date, ms, hour):
    """the engine's Memoriae: those of Saints by sancti24.mem_list (H2d), Our Lady's by the Psalter (pp. 20, 45); a Memoria sancti24 does
    not yet build stops the day"""
    sa = [m for m in ms if m['kind'] != 'bvmSun']
    out = Z.mem_list(sa, date, hour) if sa else []          # together, so that no antiphon of a Common is given twice
    if any(m['kind'] == 'bvmSun' for m in ms): out.append(bvm_sun_laud() if hour == 'laud' else bvm_sun_vesp())
    return out

def invitatory_palm(mat):
    """Palm Sunday (p. 523-524, pdf 601-602): "Invitatorium Ipsi vero non cognovérunt vias meas: * Quibus jurávi in ira mea: Si
    introíbunt in réquiem meam. Dicto ultimo Versu Psalmi Veníte exsultémus, usque ad verba Semper hi errant corde, inclusive,
    prætermisso Glória Patri, bis ex integro repetatur Invitatorium: ..." ; Psalm 94 with its repetitions as set out pp. 56-57"""
    i0 = find(mat, r'^Invitatorium Ipsi vero'); b1 = mat[i0 + 1]; rb = A.first(mat, r'^Dicto ultimo Versu Psalmi')
    it = re.sub(r'^Invitatorium\s*', '', mat[i0]['t']) + ' ' + b1['t']
    full, part = it.replace('* ', ''), it.split('* ')[-1]
    m = re.match(r'^(Dicto ultimo Versu .*? bis ex integro repetatur Invitatorium:)\s*(.*)$', rb['t'])
    if not m: raise SystemExit('Palm Sunday: the invitatory rubric not read: %r' % rb['t'])
    ps94 = PS['94:1']
    L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + it]
    vs = [l for k, l in ps94['lines'] if k == 'v']
    for kind, l in ps94['lines']:
        if kind == 'v' and l.startswith('Quadragínta annis'):
            cut = l.index('Semper hi errant corde') + len('Semper hi errant corde')
            L.append(l[:cut]); break
        if kind == 'v': L.append(l)
        elif 'integrum' in l: L.append('<r>Ant.</r> ' + full)
        elif 'altera' in l: L.append('<r>Ant.</r> ' + part[0].upper() + part[1:])
    tw = re.sub(r'\s*Ipsi vero\.\.\.$', '', m.group(2))          # "bis ex integro": whole, and whole again where the page has its cue "Ipsi vero..." (p. 524, pdf 602; part54a B11, 22 Dec 2026)
    L += ['<n>%s</n>' % m.group(1), '<r>Ant.</r> ' + tw, '<r>Ant.</r> ' + tw]
    return '\n'.join(L), [mat[i0]['pg'], b1['pg'], rb['pg']] + ps94['pages'], '"%s" (%s), the Invitatory as there printed with its cue; Psalm 94 with the repetitions as set out pp. 56-57 (pdf 134-135), its last verse said "usque ad verba Semper hi errant corde, inclusive"' % (m.group(1), cite([rb['pg']], False))

def build_pass_sunday(date, e, palm=False):
    """Dominica in Passione: the Proper pp. 511-516 (pdf 589-594); the Psalter's Sunday with its parts "DOMINICIS IN PASSIONE ET IN
    RAMIS PALMARUM" (Hymn p. 3, Lauds p. 18, Vespers p. 43) and the Nocturns' versicles "Tempore Passionis" (pp. 6-9); the Hours
    of sancti24 (matins, lauds, prime, minor, vespers_sunday) render the Office"""
    if e['vesperae']['of'] != 'cur': raise SystemExit('%s: Vespers of the following Office: not built here' % date)
    f = 'dom'
    bl = Z.seg(*(PALM_SUN if palm else PASS_SUN))
    if not any(x['t'] == 'AD MATUTINUM' for x in bl):
        bl = [dict(bl[0], t='DOMINICA IN PASSIONE'), dict(bl[0], t='AD MATUTINUM')] + bl[1:]
    iv = next(k for k, x in enumerate(bl) if re.match(r'^AD VESPERAS$', x['t']))
    u = Z.parts(bl[:iv]); u['vesp'] = bl[iv:]
    O = {'names': None}
    mat = u['mat']
    if palm: O['inv_rows'] = invitatory_palm(mat)
    # Invitatory and Psalm 94 as printed on the Sunday (p. 511, pdf 589)
    ib = A.first(mat, r'^Invitatorium Hódie') if not palm else None
    if not palm:
      it = re.sub(r'^Invitatorium\s*', '', ib['t']); it = re.sub(r',\*', ', *', it)
      full, part = it.replace('* ', ''), it.split('* ')[-1]
      i0 = mat.index(A.first(mat, r'^Psalmus 94')); i1 = mat.index(A.first(mat, r'^Hymnus Pange'))
      L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + it]
      for b in mat[i0 + 1:i1]:
          t = b['t'].strip()
          if re.match(r'^V\.\s', t): L.append(re.sub(r'^V\.\s*', '', t))
          elif t.startswith(full.split(',')[0]) and t.endswith('Hódie...'): L += ['<r>Ant.</r> ' + re.sub(r'\s*Hódie\.\.\.$', '', t)] * 2          # "bis ex integro" (part54a B11, 22 Dec 2026)
          elif Z.plainl(t) in (Z.plainl(full), Z.plainl(part)): L.append('<r>Ant.</r> ' + t)
          elif re.match(r'^(Quo dicto|Non dicatur Glória)', t): L.append('<n>%s</n>' % t)
          else: L.append(t)                                  # the first verse, printed without "V."
      O['inv_rows'] = ('\n'.join(L), [ib['pg']] + [b['pg'] for b in mat[i0:i1]], 'Psalm 94 as printed for this Sunday, p. 511 (pdf 589): "Non dicatur Glória Patri sed post ultimum Versum bis ex integro repetatur Invitatorium" (the second time printed by its cue "Hódie...")')
    hc = A.first(mat, r'^Hymnus Pange')
    O['hymn_mat'] = noted(pdom_hymn(('dom', 'mat'), r'^DOMINICIS IN PASSIONE ET IN RAMIS PALMARUM: Hymn', ['Pange lingua', 'De paréntis', 'Hoc opus', 'Quando venit', 'Vagit infans', 'Glória et honor'], end=r'^(DOMINICA|DOMINICIS)'),
                          '"%s" (%s)' % (hc['t'], cite([hc['pg']], False)))
    # the Sunday's psalms and antiphons, with the versicles "Tempore Passionis" (Psalter pp. 6-9, pdf 82-85)
    noct = Z.sunday_noct()
    M = SEC[('dom', 'mat')]
    idx = [k for k, b in enumerate(M) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])] + [find(M, r'^Canticum SS\. Ambrosii')]
    pc = A.first(mat, r'^Ps\. et Ant\. de Dom\. cum VV\. Noct\. de Tempore Passionis')
    O['noct'] = []
    for n in range(3):
        nb = M[idx[n]:idx[n + 1]]
        li = find(nb, r'^Tempore\s+\S*\s*\S*sionis')
        vb = nb[li + 1]
        if not vb['t'].startswith('V.'): raise SystemExit('%s: the Passiontide versicle of Nocturn %d not found' % (date, n + 1))
        O['noct'].append((noct[n][0], P([vb['t']], [nb[li]['pg'], vb['pg']], note='"%s" (%s); "%s" (%s)' % (nb[li]['t'].rstrip(':.'), cite([nb[li]['pg']], False), pc['t'], cite([pc['pg']], False)))))
    O['noct_note'] = 'the Sunday\'s psalms and antiphons "Per Annum", Psalter pp. 4-9 (pdf 80-85): "%s" (%s)' % (pc['t'], cite([pc['pg']], False))
    O['lessons'] = {}; O['resp'] = {}
    for n, nk in enumerate(('n1', 'n2', 'n3')):
        Ls = Z.nlessons(u[nk], 3 * n + 1); Rs = Z.nresps(u[nk], 3 * n + 1)
        for j in range(3):
            num = 3 * n + j + 1
            O['lessons'][num] = Ls[j]
            r = Rs.get(num)
            if r is None or '*' not in r['l'][0]: raise SystemExit('%s: R. %d not found or printed as a cue' % (date, num))
            O['resp'][num] = noted(r, '"%s" (p. 510, pdf 588)' % RGP.lstrip('¶ ')) if num in (3, 6, 9) else r
    if e['teDeum']: raise SystemExit('%s: Te Deum expected not to be said (p. 435, pdf 513)' % date)
    nd = A.first(S.blocks(513, 513), r'^¶ Non dicatur Te Deum')
    O['ix_repeat'] = (nd['t'].lstrip('¶ '), [nd['pg']], '"%s" (p. 435, pdf 513)' % nd['t'].lstrip('¶ '))
    # Lauds
    O['ante_laudes'] = piece_after(bl, r'^Ante Laudes')
    A._used.clear()
    keys = [k for k, _, _ in A.section_psalms(SEC[('dom', 'laud2')], 'pa')]
    ants = Z.laud_ants(u['laud'])
    if len(ants) != 5 or len(keys) != 5: raise SystemExit('%s Lauds: %d antiphons, %d psalms' % (date, len(ants), len(keys)))
    rub = A.first(SEC[('dom', 'laud2')], r'^In Dominicis a Septuagesima')
    O['laud_items'] = [(k, a['l'][0], a['pg'], None) for k, a in zip(keys, ants)]
    O['laud_note'] = 'Lauds II of the Psalter, pp. 13-16 (pdf 91-94): "%s"; the antiphons of the Proper (%s)' % (rub['t'], cite(ants[0]['pg'], False))
    LS = psec(('dom', 'laud2'), r'^DOMINICIS IN PASSIONE ET IN RAMIS', r'^(MODUS|DOMINIC|[A-Z]{6,} [A-Z]{3,})')
    lc = A.first(u['laud'], r'^Capitulum Tu autem')
    nt = '"%s" (%s); "%s" (%s)' % (LS[0]['t'].rstrip(' :'), cite([LS[0]['pg']], False), lc['t'], cite([lc['pg']], False))
    O['laud_cap'] = noted(cap_of(LS), nt)
    hi = find(LS, r'^Hymnus$'); vi_ = find(LS, r'^V\.?\s')
    hl, hp = A.lines_of(LS[hi + 1:vi_])
    O['laud_hymn'] = P(Z.restanza(hl, ['Lustris sex', 'Hic acétum', 'Crux fidélis', 'Flecte ramos', 'Sola digna', 'Glória et honor']), [LS[hi]['pg']] + hp, note=nt)
    O['laud_V'] = P([LS[vi_]['t']], [LS[vi_]['pg']], note=nt)
    O['bened'] = piece_after(u['laud'], r'^Ad Benedictus')
    O['oratio'] = Z.piece_oratio(u['laud'])
    O['mem_laud'] = sun_mems(date, e['laudes']['memoriae'], 'laud')
    # Prime: the Sunday's psalms from Septuagesima (p. 25), the antiphon of the Proper
    A._used.clear()
    pk = [k for k, _, _ in A.section_psalms(SEC[('dom', 'prim')], 'pa')]
    if pk[3:7] != ['92:1#1', '99:2#1', '118:1#1', '118:17#1']: raise SystemExit('%s Prime: psalms %s' % (date, pk))
    pa = piece_after(u['prim'], r'^Ant\.')
    rb = A.first(SEC[('dom', 'prim')], r'^¶ A Septuagesima usque ad Dominicam Palmarum')
    O['prime_psalms'] = (pk[3:7], re.sub(r'\s*Psalmus .*$', '', Z.ant_of(pa['l'][0])), pa['pg'])
    O['prime_note'] = '"%s" (p. 25, pdf 103)' % rb['t'].lstrip('¶ ')
    # the Gospel at Pretiosa: "De Evangelio occurrente legendum est omnibus diebus Dominicis" (p. 395, pdf 473): the Sunday's Gospel as
    # printed before the Homily of lesson vij (p. 514, pdf 592)
    ev = A.first(bl, r'^Evangelium$')
    if ev:      # printed "AD PRETIOSA Evangelium" (Palm Sunday, p. 528, pdf 606)
        i = bl.index(ev); sj = bl[i + 1]; tx = run_on(bl, i + 2)
        O['pretiosa'] = P(['<r>%s</r>' % sj['t'], join_blocks(tx)], [ev['pg'], sj['pg']] + [b['pg'] for b in tx])
    else:
        g = O['lessons'][7]
        gi = next(k for k, l in enumerate(g['l']) if l.startswith('<r>Homil'))
        O['pretiosa'] = P(g['l'][:gi], g['pg'][:1], note='the Gospel of the Sunday as printed at lesson vij (%s), before the Homily: "De Evangelio occurrente legendum est omnibus diebus Dominicis" (p. 395, pdf 473)' % cite(g['pg'][:1], False))
    # Terce, Sext, None: the Proper (pp. 515-516, pdf 593-594)
    O['hours'] = {}; O['hour_psalms'] = {}
    for hk in ('tert', 'sext', 'non'):
        A._used.clear()
        hps = A.section_psalms(SEC[('dom', hk)], 'pa')
        hb = u[hk]
        a = piece_after(hb, r'^Ant\.?\s')
        rb_ = A.first(hb, r'^R\. ')
        vv = [b for b in hb if b['t'].startswith('V. ')]
        if ' V. ' not in rb_['t'] or '*' not in rb_['t']: raise SystemExit('%s %s: the short responsory %r' % (date, hk, rb_['t'][:60]))
        O['hours'][hk] = {'cap': Z.cap_of(hb), 'rbr': P([rb_['t']], [rb_['pg']], note='"%s" (p. 510, pdf 588)' % RGP.lstrip('¶ ')), 'V': P([vv[-1]['t']], [vv[-1]['pg']])}
        O['hour_psalms'][hk] = ([k for k, _, _ in hps], re.sub(r'^Ant\.?\s*', '', a['l'][0]), a['pg'])
    pr = A.first(u['non'], r'^¶ Prædicta Capitula')
    # Vespers (p. 516, pdf 594): "Antiphonæ super Psalmos et Psalmi ut in Dominicis per annum, pag. 39. Capitulum Tu autem Dómine Sábaoth,
    # et Hymnus Vexílla Regis pródeunt, pagina 43"
    VS = psec(('dom', 'vesp'), r'^DOMINICIS IN PASSIONE ET IN RAMIS', r'^(Ad Memoriam|¶|DOMINIC|[A-Z]{6,} [A-Z]{3,})')
    vc = A.first(u['vesp'], r'^Capitulum Tu autem')
    vnt = '"%s" (%s)' % (vc['t'], cite([vc['pg']], False))
    vh = pdom_hymn(('dom', 'vesp'), r'^DOMINICIS IN PASSIONE ET IN RAMIS', ['Vexílla Regis', 'Quo vulnerátus', 'Impléta sunt', 'Arbor decóra', 'Beáta, cujus', 'O Crux ave', 'Te summa'])
    vb_ = A.first(VS, r'^V\. Eripe me')
    psn = A.first(u['vesp'], r'^Antiphonæ super Psalmos et Psalmi ut in Dominicis')
    VO = {'cap': noted(Z.cap_of(VS), vnt), 'hymn': noted(vh, vnt), 'V': P([vb_['t']], [vb_['pg']], note=vnt), 'magn': piece_after(u['vesp'], r'^Ad Magnificat'),
          'oratio': O['oratio'], 'names': None, 'ps_note': '"%s" (%s)' % (psn['t'].rstrip('.'), cite([psn['pg']], False))}
    mems = sun_mems(date, e['vesperae']['memoriae'], 'vesp')
    # render
    day = A.Day(date, e)
    Z.matins(day, O, e)
    Z.lauds(day, O, e, f)
    Z.prime(day, O, e, f)
    # p. 515 (pdf 593, read on the page image): no R. Jesu Christe at Prime from this day; V. Exsúrge immediately after the chapter
    i = drop_row(day, 'Prima', lambda t: t.startswith('<h>Responsorium breve</h>') and 'Jesu Christe' in t)
    r = day.h['Prima'][i]
    if 'Exsúrge' not in day.b[r[0]]: raise SystemExit('%s Prime: V. Exsúrge not after the chapter' % date)
    pr_ = A.first(S.blocks(593, 593), r'^¶ Ab hac die usque ad Dominicam in Albis exclusive, non dicatur ad Primam')
    pp_ = A.first(u['prim'], r'^Post Capitulum Regi sæculórum, omisso R\. Jesu Christe') if palm else None
    swap(day, 'Prima', r, '<n>%s</n>\n' % (pp_['t'] if pp_ else re.sub(r'\s*V\. Exsúrge.*$', '', pr_['t'].lstrip('¶ '))) + day.b[r[0]],
         day.k[r[0]] + '; ' + cite([pr_['pg']], False) + ', read on the page image 17 Dec 2026' + ('; "%s" (%s)' % (pp_['t'], cite([pp_['pg']], False)) if pp_ else ''))
    Z.minor(day, O, e, f)
    Z.vespers_sunday(day, e, VO, mems)
    compline_lent(day, e, 'dom', pas=True)
    return day

# ------------------------------------------------------------------ the Triduum (pp. 536-592, pdf 614-670): every Hour printed in the Proper
TRID = {'Quad6h': (614, 637, r'^FERIA V IN CENA DOMINI', r'^FERIA VI IN PARASCEVE'), 'Quad6f': (636, 655, r'^FERIA VI IN PARASCEVE', r'^SABBATO SANCTO'),
        'Quad6s': (654, 671, r'^SABBATO SANCTO', r'^IN DIE SANCTO PASCHÆ')}
TPART = [(r'^AD MATUTINUM', 'mat'), (r'^IN I NOCTURNO', 'n1'), (r'^IN II NOCTURNO', 'n2'), (r'^IN III NOCTURNO', 'n3'), (r'^AD LAUDES', 'laud'),
         (r'^AD PRIMAM', 'prim'), (r'^AD PRETIOSA', 'pret'), (r'^AD TERTIAM,? SEXTAM ET NONAM', 'hor'), (r'^AD TERTIAM$', 'hor'), (r'^SEXTAM ET NONAM$', 'hor'), (r'^AD VESPERAS', 'vesp'), (r'^AD COMPLETORIUM', 'comp')]
RUBRX = re.compile(r'^(¶|Non subjungatur Fidélium|Officium celebratur|Dicto |Dicta |Deinde|Item Fratres|Finita|Finito|Interim|Non dicatur|Non dicitur|Non additur|Capitulum non dicitur|Hic V\. Deus|Hic genuflectitur|Hodie|'
                   r'Completorium voce|distincteque|Absque|Benedictio non datur|Confíteor non dicatur|Pronuntiatis|logio pronuntianda|Super Psalmos|Sic Vesperæ|Ubi Vesperæ|'
                   r'Si Vesperæ|Et ita|Hac die|Usque|Antiphonæ vero|nisi in Vesperis|Kyrie eléison\. Et Choro|mine miserére\. Et Chorus|Oratio absque Orémus|'
                   r'et hoc etiam fiat|Omittatur|Prædicto|Facto signo|Fratres prostrati|Pater noster, secreto|Pater noster, et Credo in Deum, secreto|'
                   r'Pretiósa dicatur|Repetita post|Et statim cantetur|Et dicto iterum|Post hæc sequitur|Detur Benedictio|Dicantur tres Psalmi|Sine intervallo)')
CANT = {'Cant. Moysis': 'C:canticum_moysis', 'Cant. Habacuc': 'C:canticum_habacuc', 'Canticum Ezechiæ': 'C:canticum_ezechiae', 'Canticum B. Mariæ': None, 'Cant. Zachariæ': 'C:canticum_zachariae_luc_i', 'Cant. B. Mariæ': None, 'Canticum Zachari': 'C:canticum_zachariae_luc_i'}

def tparts(bl):
    out = {'head': []}; cur = 'head'
    for b in bl:
        hit = next((k for rx, k in TPART if re.match(rx, b['t'].strip()) and len(b['t']) < 40), None)
        if hit and hit == cur == 'hor': continue                      # "AD TERTIAM" | "SEXTAM ET NONAM" (pdf 653): one part
        if hit: cur = hit; out[cur] = []; continue
        out[cur].append(b)
    return out

def psalm_unit(bl, i):
    """a psalm or canticle printed in full: its heading at i, its verses; -> (keys, heading, verses, next index)"""
    h = bl[i]['t'].strip()
    j = i + 1; vs = []
    while j < len(bl) and not (RUBRX.match(bl[j]['t']) and '*' not in bl[j]['t']) and not re.match(r'^(Ant\.|V\.\s|R\.\s|Psalmus\s|Cant\.|Lectio|Oratio|Orémus|Incipit|Kyrie)', bl[j]['t']) and bl[j]['cat'] != 'Section-header':
        if vs and re.search(r'\w-$', vs[-1]) and bl[j]['t'][:1].islower(): vs[-1] = vs[-1][:-1] + bl[j]['t']
        elif vs and not re.search(r'[.:;!?]$', vs[-1]): vs[-1] += ' ' + bl[j]['t']
        else: vs.append(bl[j]['t'])
        j += 1
    m = re.match(r'^Psalmus (\d+)$', h)
    if not m and re.match(r'^Psalmus [IVXL]+$', h) and vs:
        # the number misread as a Roman numeral ("Psalmus I" for 1, pdf 670; "Psalmus III" for 111, pdf 675): the psalm whose first verse
        # is the one printed
        import difflib
        best = max(((difflib.SequenceMatcher(None, Z.plainl(vs[0])[:60], Z.plainl(r['verses'][0])[:60]).ratio(), r['psalm']) for k_, r in PS.items()
                    if not k_.startswith('C:') and r.get('verses') and '#' not in k_ and r.get('psalm')), key=lambda x_: x_[0], default=(0, None))
        if best[0] < 0.9: raise SystemExit('psalm %r: first verse not found in the Psalter' % h)
        m = re.match(r'^(\d+)$', str(best[1])); h = 'Psalmus %d' % best[1]
    if m:
        keys = PR24.pkeys(int(m.group(1)))
    else:
        ck = next((v for k, v in CANT.items() if h.startswith(k)), 'X')
        if ck is None: ck = Z.magn()
        if ck == 'X' or ck not in PS: raise SystemExit('Triduum: canticle %r not mapped' % h)
        keys = [ck]
    a = Z.plainl(' '.join(vs)); b = Z.plainl(' '.join(v for k in keys for v in PS[k]['verses']))
    import difflib
    ratio = difflib.SequenceMatcher(None, a, b, autojunk=False).ratio()
    return keys, h, vs, j, ratio


def cont_word(bl, i):
    """block i and the blocks that only finish its last word or sentence (a lower-case start after a hyphen or an unfinished line)"""
    out = [bl[i]]; k = i + 1
    while k < len(bl) and bl[k]['cat'] == 'Text' and bl[k]['t'][:1].islower() and not re.search(r'[.!?]$', out[-1]['t']):
        out.append(bl[k]); k += 1
    return out

def walk(day, H, bl, e, nogl, lesson_rule=None, ant_note=None, first=None):
    """render the blocks of an Hour of the Triduum in their printed order; first: the number of the Nocturn's first lesson (lessons and
    responsories numbered by their place, the reader misreads numerals: "Lectio iij", "R. iij." for ij, p. 562, pdf 640)"""
    i = 0; pend_rub = []; nl = [0, 0]; last_rub = ['']
    def num(kind, printed):
        if first is None: return printed, None
        n = first + nl[kind]; nl[kind] += 1
        r = ROMN[n]
        return r, (None if r == printed else 'numbered by its place in the Nocturn (the machine reading gives "%s")' % printed)
    def flush():
        if pend_rub:
            mg = []
            for t_, p_ in pend_rub:      # a block that only continues the one before ("et Credo" | "in Deum, facto signo ...")
                if mg and t_[:1].islower(): mg[-1] = (join_blocks([{'t': mg[-1][0]}, {'t': t_}]), mg[-1][1] + [p_])
                else: mg.append((t_, [p_]))
            x = re.match(r'^(.*dicat Psalmum 50 Miserére mei Deus, pag\. \d+\.) — (Deinde, absque),? (Dóminus vobíscum, et absque Orémus, dicatur)$', mg[-1][0])          # Good Friday, Vespers, p. 576 (pdf 654): one paragraph
            if x: mg[-1:] = [(x.group(1), mg[-1][1]), (x.group(2) + ' ' + x.group(3), mg[-1][1])]
            ps50 = [t_ for t_, _ in mg if re.search(r'dicat Psalmum 50\.? Miserére mei Deus, pag\. (\d+)', t_)]
            # what follows the psalm stands after it: "... dicat Psalmum 50. Miserére mei Deus, pag. 548. Deinde, absque Dóminus vobíscum, et absque Orémus, dicatur. Oratio" (p. 553, pdf 631; pp.
            # 554, 574, 576, 589, 590, pdf 632, 652, 654, 667, 668; page images 22 Dec 2026; rev54b no. 6)
            after = mg[-1:] if ps50 and re.match(r'^Deinde, absque Dóminus vobíscum, et absque Orémus, dicatur\.?$', mg[-1][0]) else []
            if after: mg = mg[:-1]
            add(day, H, '\n'.join('<n>%s</n>' % t_ if RUBRX.match(t_) else t_ for t_, _ in mg), [p for _, ps in mg for p in ps])
            last_rub[0] = mg[-1][0]
            pend_rub.clear()
            if ps50:
                pg_ = re.search(r'pag\. (\d+)', ps50[0]).group(1)
                la, en, pgs = PR24.prow(PR24.pkeys(50), None, None, nogloria=nogl, head='<r>Psalmus 50</r>')
                add(day, H, la, pgs, en=en, note='the psalm the rubric names ("dicat Psalmum 50 Miserére mei Deus, pag. %s"), said from the Psalter\'s text, without Glória Patri (p. 553, pdf 631: "nec Glória Patri in fine Psalmorum")' % pg_)
            for t_, p_ in after: add(day, H, '<n>%s</n>' % t_, p_); last_rub[0] = t_
    while i < len(bl):
        b = bl[i]; t = b['t'].strip()
        if re.match(r'^(Psalmus \d+|Cant\. |Canticum (Zachari|Ezechiæ|B\. Mariæ))', t) and not re.search(r'pag\.|cum ceteris', t):
            flush()
            keys, h, vs, j, ratio = psalm_unit(bl, i)
            if ratio < 0.85: raise SystemExit('%s %s: %s as printed differs from the Psalter (ratio %.2f)' % (day.date, H, h, ratio))
            k2 = j; rubs = []
            while k2 < len(bl) and bl[k2]['t'].startswith('¶ Non dicatur Glória Patri'): rubs.append(bl[k2]); k2 += 1
            ab = bl[k2] if k2 < len(bl) and bl[k2]['t'].startswith('Ant.') else None
            ant = A.ant_text(join_blocks(cont_word(bl, k2))) if ab else None
            ma = re.search(r'dicatur ante Psalmum tota sequens Antiphona: (.*)$', last_rub[0]) if (not ab and last_rub) else None
            if ma: ant = ma.group(1)          # Holy Saturday, Vespers (p. 590, pdf 668): the antiphon named in the rubric before the psalm
            ck = keys[0] if keys[0].startswith('C:') else None
            la, en, pg = PR24.prow(keys, ant, ab['pg'] if ab else None, printed=[b['pg']] + [x['pg'] for x in bl[i + 1:j]], nogloria=nogl,
                                   head=A.psalm_head(ck) if ck else '<r>%s</r>' % h)
            ch = {'C:canticum_zachariae_luc_i': 'Benedictus', Z.magn(): 'Magnificat'}.get(ck)
            if ch: la, en = '<h>Canticum: %s</h>\n' % ch + la, '<h>Canticle: %s</h>\n' % ch + en
            add(day, H, la, pg + [r['pg'] for r in rubs], en=en,
                note='; '.join(x for x in ('the psalm as printed in the Proper (%s), said from the Psalter\'s text (machine readings agree, ratio %.2f)' % (cite([b['pg']], False), ratio),
                                           (ant_note if ant else None)) if x))
            i = (k2 + len(cont_word(bl, k2))) if ab else k2
            continue
        if t.startswith('Ant.'):
            flush(); rb = cont_word(bl, i)
            add(day, H, '<r>Ant.</r> ' + A.ant_text(join_blocks(rb)), [x['pg'] for x in rb]); i += len(rb); continue
        if re.match(r'^V\.?\s(?=[A-ZÁÉÍÓÚ])', t):
            flush(); t = re.sub(r'^V\s', 'V. ', t)
            mp = re.match(r'^(.*?)\s+(Pater noster, secreto\.)$', t)
            add(day, H, '\n'.join(vlines(mp.group(1) if mp else t)) + ('\n<n>%s</n>' % mp.group(2) if mp else ''), [b['pg']]); i += 1; continue
        mc = re.match(r'^Ad (Benedictus|Magnificat) Ant\.\s*(.*)$', t)
        if mc:          # the canticle named, not printed (pdf 652, 654)
            flush(); rb = cont_word(bl, i)
            ant = A.ant_text(join_blocks(rb)); ck = 'C:canticum_zachariae_luc_i' if mc.group(1) == 'Benedictus' else Z.magn()
            la, en, pg = PR24.prow([ck], ant, b['pg'], nogloria=nogl, head=A.psalm_head(ck))
            add(day, H, '<h>Canticum: %s</h>\n' % mc.group(1) + la, pg, en='<h>Canticle: %s</h>\n' % mc.group(1) + en, note=ant_note)
            i += len(rb); continue
        if re.match(r'^(Dóminus vobíscum\. R\. Et cum spíritu tuo|Benedicámus Dómino\. R\. Deo grátias)\.$', t):
            flush(); add(day, H, '\n'.join(vlines('V. ' + t)), [b['pg']]); i += 1; continue
        me = re.match(r'^Evangelium\s+(Secúndum .*)$', t)
        if me:
            flush(); tx = cont_word(bl, i + 1)
            lt = join_blocks(tx); lines = ['<h>Evangelium</h>', '<r>%s</r>' % me.group(1)]
            mm = re.match(r'^(.*?) (Tu autem Dómine miserére nostri\.) R\. (Deo grátias\.)$', lt)
            lines += [mm.group(1) + ' ' + mm.group(2), '<r>℟.</r> ' + mm.group(3)] if mm else [lt]
            add(day, H, '\n'.join(lines), [b['pg']] + [x['pg'] for x in tx]); i += 1 + len(tx); continue
        m = re.match(r'^R\.\s*([ijvx]+)\.?\s', t)
        if m:
            flush(); rb = [b]; k = i + 1
            while k < len(bl) and bl[k]['cat'] == 'Text' and (
                    (bl[k]['t'].startswith('V. ') and ' V. ' not in join_blocks(rb)) or
                    ((bl[k]['t'].startswith('*') or not re.match(A.STRUCT, bl[k]['t'])) and
                     not re.match(r'^(Ant\.|Psalmus|Pater noster|Lectio|V\.\s|¶)', bl[k]['t']) and not RUBRX.match(bl[k]['t']))):
                rb.append(bl[k]); k += 1          # a responsory continued in blocks of its own (its verse too, pdf 647)
            rn, rnote = num(1, m.group(1))
            rt = re.sub(r'\sV\s(?=[A-ZÁÉÍÓÚ])', ' V. ', join_blocks(rb))         # "V Deduc" (pdf 656): the sign printed without its stop
            add(day, H, '<h>Responsorium %s</h>\n' % rn + '\n'.join(A.resp_lines(rt)), [x['pg'] for x in rb], note=rnote); i = k; continue
        m = re.match(r'^Lectio ([ijvx]+)\b\s*(.*)$', t)
        if m:
            pre = []
            while pend_rub and re.match(r'^(Incipit|De |Sermo|Tractatus|Homil|Ex |Léctio|\()', pend_rub[-1][0]): pre.insert(0, pend_rub.pop())
            flush()
            k = i + 1; body = []
            while k < len(bl) and not re.match(r'^(R\.\s*[ijvx]+|¶)', bl[k]['t']) and bl[k]['cat'] != 'Section-header': body.append(bl[k]); k += 1
            lines = ['<r>%s</r>' % x for x, _ in pre] + (['<r>%s</r>' % m.group(2)] if m.group(2) else [])
            for x in body:
                xt = re.sub(r'\s+', ' ', x['t'])
                if re.match(r'^\(', xt): lines.append('<r>%s</r>' % xt); continue
                ms = re.match(r'^(Sine intervallo sequitur)\s+(Orátio Jeremíæ Prophétæ)$', xt)
                if ms: lines += ['<n>%s</n>' % ms.group(1), '<r>%s</r>' % ms.group(2)]; continue
                if lines and not lines[-1].startswith('<r>') and re.search(r'\w-$', lines[-1]) and xt[:1].islower(): lines[-1] = lines[-1][:-1] + xt
                elif lines and not lines[-1].startswith('<r>') and not re.search(r'[.:;!?]$', lines[-1]): lines[-1] += ' ' + xt
                else: lines.append(xt)
            ln, lnote = num(0, m.group(1))
            add(day, H, '<h>Lectio %s</h>\n' % ln + '\n'.join(lines), [p for _, p in pre] + [b['pg']] + [x['pg'] for x in body],
                note='; '.join(x for x in (lesson_rule, lnote) if x) or None)
            i = k; continue
        if t in ('Oratio', 'Orémus Oratio', 'Oratio absque Orémus', 'Orémus Postcommunio'):
            flush(); rb = cont_word(bl, i + 1)
            ot = re.sub(r'\s*R\. Amen\.$', '\n<r>℟.</r> Amen.', join_blocks(rb))
            add(day, H, '<h>Oratio</h>\n' + ('<n>%s</n>\n' % t if t != 'Oratio' else '') + ot, [b['pg']] + [x['pg'] for x in rb]); i += 1 + len(rb); continue
        pend_rub.append((t, b['pg'])); i += 1
    flush()

def triduum_unit(key):
    a, b_, s0, s1 = TRID[key]
    bl = blocks(a, b_)
    i = find(bl, s0); j = find(bl, s1, i)
    return tparts(bl[i + 1:j])

def build_triduum(date, e):
    U = triduum_unit(e['key'])
    UT = triduum_unit('Quad6h')                               # Maundy Thursday, which Good Friday refers to ("ut heri", "ut in die Cenæ")
    day = A.Day(date, e)
    nrub = A.first(UT['n1'], r'^¶ Non dicatur Glória Patri in fine Psalmorum')
    nogl = (nrub['t'].lstrip('¶ '), nrub['pg'])
    an = 'the antiphon, printed after the psalm, also before it: the ruling of 16 Dec 2026 ("antiphons in full before and after")'
    lr = 'pp. 539-540 (pdf 617-618): "Jube domne, et Tu autem, non dicantur, sed finita Lectione sive Lamentatione, immediate inchoëtur Responsorium"; p. 390 (pdf 468): "Per hanc clausulam Tu autem, terminantur semper Lectiones, nisi in triduo ante Pascha"'
    H = 'Matutinum'
    walk(day, H, U['mat'], e, nogl)
    for nk in ('n1', 'n2', 'n3'):
        add(day, H, '<h>Nocturnus %s</h>' % {'n1': 'I', 'n2': 'II', 'n3': 'III'}[nk], [U[nk][0]['pg']])
        walk(day, H, U[nk], e, nogl, lesson_rule=lr, ant_note=an, first={'n1': 1, 'n2': 4, 'n3': 7}[nk])
    walk(day, 'Laudes', U['laud'], e, nogl, ant_note=an)
    # Prime: "dicantur tres Psalmi Deus in nómine tuo, etc., pag. 27, absque Glória Patri. Super Psalmos Ant. Christus factus est"
    P1 = U['prim']
    k = find(P1, r'^Super Psalmos Ant')
    walk(day, 'Prima', P1[:k], e, nogl)
    named_psalms(day, 'Prima', list(Z.FESTAL_PRIME), P1[k], P1[k - 1], nogl, an)
    walk(day, 'Prima', P1[k + 1:], e, nogl)
    if e['key'] == 'Quad6h':
        walk(day, 'Prima', U['pret'], e, nogl)
    elif e['key'] == 'Quad6s':
        # "Pretiósa dicatur ut in die Cenæ, pag. 554, notatum est. cum sequenti tamen Evangelio: Secúndum Matthæum Cap. 28 ..." (p. 589, pdf 667)
        PT = UT['pret']; PF = U['pret']
        walk(day, 'Prima', PF[:1], e, nogl)
        kp = find(PT, r'^V\. Pretiósa'); kev = find(PT, r'^Evangelium'); kc = find(PT, r'^Commemorátio Fratrum')
        walk(day, 'Prima', PT[kp:kev], e, nogl)
        sj = PF[1]; cp = PF[2]; tx = PF[3]
        mt = re.match(r'^(.*?) Tu autem Dómine\.$', tx['t'])
        if not (sj['t'].startswith('Secúndum') and cp['t'].startswith('Cap.') and mt): raise SystemExit('%s Pretiosa: the Gospel not read as expected' % date)
        add(day, 'Prima', '<h>Evangelium</h>\n<r>%s %s</r>\n%s %s\n<r>℟.</r> Deo grátias.' % (sj['t'], cp['t'], mt.group(1), A.TU), [sj['pg'], cp['pg'], tx['pg']],
            note='"Tu autem Dómine." written out as printed for this reading on Maundy Thursday (p. 554, pdf 632: "Tu autem Dómine miserére nostri. R. Deo grátias.")')
        walk(day, 'Prima', PT[kc:], e, nogl)
    else:
        # "Pretiósa dicatur ut in die Cenæ, pag. 554 notatum est, cum Lectione tamen sequenti de Regula, præmissa Benedictione: Reguláribus
        # disciplínis ínstruat nos Magíster cæléstis. R. Amen." (p. 575, pdf 653): Thursday's Pretiosa to the Gospel's blessing, the
        # blessing and lesson of the Rule printed here, Thursday's Pretiosa from the Commemoration of the dead on
        PT = UT['pret']; PF = U['pret']
        walk(day, 'Prima', PF[:1], e, nogl)
        kj = find(PT, r'^Jube domne benedícere\.$'); kc = find(PT, r'^Commemorátio Fratrum'); kp = find(PT, r'^V\. Pretiósa')
        walk(day, 'Prima', PT[kp:kj], e, nogl)
        rb = PF[0]['t']; mb = re.search(r'(Reguláribus disciplínis ínstruat nos Magíster cæléstis\.) R\. Amen\.$', rb)
        if not mb: raise SystemExit('%s Pretiosa: the blessing of the Rule not read' % date)
        kl = find(PF, r'^Lectio$'); tx = PF[kl + 1:]
        lt = join_blocks(tx)
        ml = re.match(r'^(Séquitur in Régula Beáti Augustíni Epíscopi\.)\s*(.*?) (Tu autem Dómine miserére nostri\.) R\. (Deo grátias\.)$', lt)
        if not ml: raise SystemExit('%s Pretiosa: the lesson of the Rule not read: %r' % (date, lt[:80]))
        add(day, 'Prima', 'Jube domne benedícere.\n%s\n<r>℟.</r> Amen.\n<h>Lectio de Regula</h>\n%s\n%s %s\n<r>℟.</r> %s' % (mb.group(1), ml.group(1), ml.group(2), ml.group(3), ml.group(4)),
            [PT[kj]['pg'], PF[0]['pg']] + [x['pg'] for x in PF[kl:]], note='p. 575 (pdf 653): the blessing and the lesson of the Rule as printed for this day')
        walk(day, 'Prima', PT[kc:], e, nogl)
    # Terce, Sext, None: "dicantur Psalmi de Dominica, absque Glória Patri. Super Psalmos Ant Christus factus est ..."
    HB = U['hor']
    k = find(HB, r'^Super Psalmos Ant'); kh = find(HB, r'^Hodie finita Nona')
    tail = HB[k + 1:kh] if kh else HB[k + 1:]
    for H, hk in Z.HOURS:
        walk(day, H, HB[:k], e, nogl)
        A._used.clear()
        named_psalms(day, H, [x for x, _, _ in A.section_psalms(SEC[('dom', hk)], 'pa')], HB[k], HB[k - 1], nogl, an)
        walk(day, H, tail, e, nogl)
        if hk == 'non' and kh: walk(day, H, HB[kh:], e, nogl)
    if e['key'] == 'Quad6h':
        walk(day, 'Vespera', U['vesp'], e, nogl, ant_note=an)
    elif e['key'] == 'Quad6s':
        walk(day, 'Vespera', U['vesp'], e, None, ant_note='the antiphon before and after the psalm, as the rubrics print it (p. 590, pdf 668)')
    else:
        # "Psalmus Crédidi, et ceteri cum suis Antiphonis ut heri, pag. 555" (p. 576, pdf 654): Thursday's psalms and antiphons
        V = U['vesp']; VT = UT['vesp']
        walk(day, 'Vespera', V[:1], e, nogl)
        a0 = find(VT, r'^Psalmus 115'); a1 = find(VT, r'^Finita quinta Antiphona')
        walk(day, 'Vespera', VT[a0:a1], e, nogl, ant_note=an + '; the psalms and antiphons of Maundy Thursday: "%s" (p. 576, pdf 654)' % V[0]['t'][:140])
        walk(day, 'Vespera', V[1:], e, nogl, ant_note=an)
    if e['key'] == 'Quad6s':
        compline_hsat(day, e, U['comp'])
        day.question('Matutinum', 'Antiphonæ', 'In the Triduum the book prints each antiphon only after its psalm (e.g. p. 537, pdf 615: Psalmus 68 with no antiphon before it; "Ant. Zelus domus tuæ" after it, p. 538, pdf 616). By the ruling of 16 Dec 2026 ("antiphons in full before and after") it is shown before and after. Confirm for the Triduum.', 'Brev. S.O.P. 1924, pp. 537-538 (pdf 615-616)')
        return day
    # Compline: the Sunday's psalms, the Nunc dimittis, then Ant. Christus factus est (no antiphon before the psalms: as printed)
    C = U['comp']
    k = find(C, r'Psalm(os|i) de Dominica')
    walk(day, 'Completorium', C[:k + 1], e, nogl)
    kf = find(C, r'^Finito Psalmo Ecce nunc')
    if kf != k + 1: raise SystemExit('%s Compline: the blocks are not in the order expected' % date)
    A._used.clear()
    ck = [x for x, _, _ in A.section_psalms(SEC[('dom', 'comp')], 'pa') if not x.startswith('C:')]
    if [PS[x]['psalm'] for x in ck] != [4, 90, 133]: raise SystemExit('%s Compline: Sunday psalms %s' % (date, ck))
    nk = next(x for x, r in PS.items() if r['head'].startswith('Canticum Simeonis'))
    for n, x in enumerate(ck + [nk]):
        la, en, pg = PR24.prow([x], None, None, nogloria=nogl, head=A.psalm_head(x))
        hd = '<h>Psalmi</h>\n' if n == 0 else ('<h>Canticum: Nunc dimittis</h>\n' if x == nk else '')
        add(day, 'Completorium', hd + la, pg, en=hd.replace('Psalmi', 'Psalms').replace('Canticum', 'Canticle') + en,
            note='"%s" (%s)' % (C[k]['t'], cite([C[k]['pg']], False)) if n == 0 else None)
    mm = re.match(r'^(.*?(?:deinde|, et)) (?:Ant\. )?(Christus factus est.*)$', C[kf]['t'])
    if not mm: raise SystemExit('%s Compline: the rubric of the antiphon not read: %r' % (date, C[kf]['t']))
    add(day, 'Completorium', '<n>%s</n>\n<r>Ant.</r> %s' % (mm.group(1), mm.group(2)), [C[kf]['pg']],
        note='the antiphon after the Nunc dimittis only, as the rubric prints it (%s)' % cite([C[kf]['pg']], False))
    walk(day, 'Completorium', C[kf + 1:], e, nogl)
    day.question('Laudes', 'Christus factus est', 'Lauds of the Triduum: the rite after the Benedictus (Kyrie eléison, Dómine miserére, Christus Dóminus factus est obédiens ..., the verses, Mortem autem crucis) is printed as rubrics with the sung words inside them; the site shows each block as printed, as a rubric line. Set the sung words out as text lines?', 'Brev. S.O.P. 1924, pp. 552-553, 574 (pdf 630-631, 652)')
    day.question('Matutinum', 'Antiphonæ', 'In the Triduum the book prints each antiphon only after its psalm (e.g. p. 537, pdf 615: Psalmus 68 with no antiphon before it; "Ant. Zelus domus tuæ" after it, p. 538, pdf 616). By the ruling of 16 Dec 2026 ("antiphons in full before and after") it is shown before and after. Confirm for the Triduum.', 'Brev. S.O.P. 1924, pp. 537-538 (pdf 615-616)')
    return day

def compline_hsat(day, e, C):
    """Holy Saturday, Compline (p. 591, pdf 669): "Jube domne, Benedictio Noctem quiétam, Lectio Fratres sóbrii... V. Adjutórium... Pater
    noster... Confíteor... Misereátur... V. Convérte nos... V. Deus in adjutórium... Glória Patri... Sicut erat... Allelúia" (the ordinary of
    Compline, pp. 49-50, written out by the shared assemble24.compline()); "Dicantur tres Psalmi de Dominica terminando quemlibet cum Glória
    Patri, deinde immediate Canticum Nunc dimíttis, cum Glória Patri. Ant. Allelúia, allelúia, allelúia, allelúia. Post hæc sequitur:
    Dóminus vobíscum ... Orémus Oratio Spíritum nobis ... Dóminus vobíscum. Benedicámus Dómino. Detur Benedictio, et dicatur Ant. Salve
    Regína, superaddendo Allelúia, in fine, sicut et post Versiculum Dignáre; ac more solito terminetur Completorium."""
    H = 'Completorium'
    Cc = SEC[('dom', 'comp')]
    kk = next(i for i, b in enumerate(Cc) if b['t'].startswith('Capitulum Jer'))
    sec2 = dict(SEC); sec2[('domc', 'comp')] = Cc[:kk]
    tmp = A.Day(day.date, e)
    A.compline(tmp, sec2, e, 'domc')
    rows = tmp.h[H]
    inc, cv = rows[0], rows[1]
    if not tmp.b[inc[0]].startswith('<h>Incipit</h>') or not tmp.b[cv[0]].rstrip().endswith('Allelúia.'): raise SystemExit('%s Compline: the ordinary not as expected' % day.date)
    cue = C[0]
    add(day, H, '<n>%s</n>' % cue['t'], [cue['pg']], note='the ordinary of Compline written out below from pp. 49-50 (pdf 127-128)')
    for r in (inc, cv):
        day.h.setdefault(H, []).append(r); day.b[r[0]] = tmp.b[r[0]]; day.b[r[1]] = tmp.b[r[1]]; day.k[r[0]] = tmp.k.get(r[0], '')
    k = find(C, r'^Dicantur tres Psalmi de Dominica')
    add(day, H, '<n>%s</n>' % C[k]['t'], [C[k]['pg']])
    A._used.clear()
    ck = [x for x, _, _ in A.section_psalms(SEC[('dom', 'comp')], 'pa') if not x.startswith('C:')]
    if [PS[x]['psalm'] for x in ck] != [4, 90, 133]: raise SystemExit('%s Compline: Sunday psalms %s' % (day.date, ck))
    nk = next(x for x, r in PS.items() if r['head'].startswith('Canticum Simeonis'))
    for n, x in enumerate(ck + [nk]):
        la, en, pg = PR24.prow([x], None, None, head=A.psalm_head(x))
        hd = '<h>Psalmi</h>\n' if n == 0 else ('<h>Canticum: Nunc dimittis</h>\n' if x == nk else '')
        add(day, H, hd + la, pg, en=hd.replace('Psalmi', 'Psalms').replace('Canticum', 'Canticle') + en)
    walk(day, H, C[k + 1:], e, None)
    # the Benedictio, Salve Regína and Dignáre of the ordinary (pp. 51, 47, 52), "superaddendo Allelúia, in fine"
    for r in rows:
        t = tmp.b[r[0]]
        if t.startswith('<h>Benedictio</h>'):
            ls = [l for l in t.split('\n') if not re.search(r'Benedicámus Dómino|Deo grátias', l)]
            add(day, H, '\n'.join(ls), [], note=tmp.k.get(r[0], '') + '; Benedicámus Dómino printed above for this day')
        elif t.startswith('<h>Salve Regina</h>'):
            add(day, H, t.rstrip() + ' Allelúia.', [], note=tmp.k.get(r[0], '') + '; "superaddendo Allelúia, in fine" (p. 591, pdf 669)')
        elif t.startswith('<r>℣.</r> Dignáre'):
            day.h[H].append(r); day.b[r[0]] = t; day.b[r[1]] = tmp.b[r[1]]; day.k[r[0]] = tmp.k.get(r[0], '') + '; "sicut et post Versiculum Dignáre" (p. 591, pdf 669): the V. and R. printed with "T. P. Allelúia"'

def named_psalms(day, H, keys, ab, rb, nogl, an):
    """psalms the Proper names (not printed) said under one antiphon without Glória Patri"""
    if not keys: raise SystemExit('%s %s: psalms not found' % (day.date, H))
    ant = A.ant_text(re.sub(r'^Super Psalmos\s*', '', ab['t']))
    for n, x in enumerate(keys):
        la, en, pg = PR24.prow([x], None, None, nogloria=nogl, head=A.psalm_head(x))
        if n == 0: la = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % ant + la; en = '<h>Psalms</h>\n' + A.english('<r>Ant.</r> ' + ant)[0] + '\n' + en
        if n == len(keys) - 1: la += '\n<r>Ant.</r> ' + ant; en += '\n' + A.english('<r>Ant.</r> ' + ant)[0]
        add(day, H, la, pg + [ab['pg'], rb['pg']], en=en, note=('"%s" (%s); "%s" (%s); %s' % (rb['t'][:160], cite([rb['pg']], False), ab['t'], cite([ab['pg']], False), an)) if n == 0 else None)

# ------------------------------------------------------------------ Easter Sunday (pp. 592-599, pdf 670-677)
def conclusion_alleluia(day, H, bd, extra=()):
    """Lauds and Vespers in Paschaltide: "Dóminus vobíscum. R. Et cum spíritu tuo. Benedicámus Dómino, allelúia, allelúia. R. Deo grátias,
    allelúia, allelúia." as printed (p. 595, pdf 673), then the ending of the Hours (pp. 47-48) as assemble24.conclusion() gives it"""
    m = re.match(r'^(Benedicámus Dómino, allelúia, allelúia\.) R\. (Deo grátias, allelúia, allelúia\.)(.*)$', bd['t'])
    if not m: raise SystemExit('%s %s: Benedicámus with Allelúia not read: %r' % (day.date, H, bd['t'][:80]))
    la = '<h>Conclusio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\n<r>℣.</r> %s\n<r>℟.</r> %s' % (m.group(1), m.group(2))
    if m.group(3).strip(): la += '\n<n>%s</n>' % m.group(3).strip().lstrip('¶ ')
    for x in extra: la += '\n<n>%s</n>' % x['t'].lstrip('¶ ')
    add(day, H, la, [bd['pg']] + [x['pg'] for x in extra])
    day.add(H, '<h>Modus terminandi Horas</h>\n' + A.TERM['p47'], cite=A.TERM['p47_cite'])
    day.add(H, A.TERM['p48'], cite=A.TERM['p48_cite'], eye=True)

def printed_psalms(day, H, bl, i0, i1, ant_note):
    """psalms printed in full in the Proper (blocks i0..i1): [(keys, heading, pages)] and the antiphon printed after the last"""
    out = []; i = i0; ab = None
    while i < i1:
        if re.match(r'^Psalmus ', bl[i]['t']):
            keys, h, vs, j, ratio = psalm_unit(bl, i)
            if ratio < 0.85: raise SystemExit('%s %s: %s as printed differs from the Psalter (ratio %.2f)' % (day.date, H, h, ratio))
            out.append((keys, h, [bl[i]['pg']] + [x['pg'] for x in bl[i + 1:j]], ratio)); i = j; continue
        if bl[i]['t'].startswith('Ant.'): ab = bl[i]; out.append(('ANT', ab)); i += 1; continue
        i += 1
    return out

def build_easter(date, e):
    if e['key'] != 'Pasc0': raise SystemExit('%s: the Easter octave days not yet built' % date)
    bl = blocks(670, 677)
    i0 = find(bl, r'^IN DIE SANCTO PASCHÆ'); i1 = find(bl, r'^FERIA SECUNDA', i0)
    bl = bl[i0:i1]
    f_ = lambda rx, after=-1: find(bl, rx, after)
    B = lambda rx, after=-1: bl[f_(rx, after)]
    day = A.Day(date, e)
    an = 'the antiphon in full before and after the psalm(s): the ruling of 16 Dec 2026'
    # ---------------- Matins
    H = 'Matutinum'
    A.opening(day, H)
    li = day.h[H][-1][0]; day.k[li] = day.k[li].replace('Brev. S.O.P. 1924, pdf 77;', 'Brev. S.O.P. 1924, p. 1 (pdf 77);') + '; "Pater noster, et Credo in Deum. V. Dómine lábia ... V. Deus in adjutórium ... Glória Patri... Sicut erat... Allelúia." (p. 592, pdf 670)'
    inv = B(r'^Invitatorium Allelúia')
    invitatory(day, P([inv['t']], [inv['pg']], note='p. 592 (pdf 670)'), None)
    hr = B(r'^¶ Hac die, et per totam Hebdomadam')
    add(day, H, '<n>%s</n>' % hr['t'].lstrip('¶ '), [hr['pg']])
    k0 = f_(r'^IN NOCTURNO'); kv = f_(r'^V\. Resurréxit Dóminus', k0)
    items = printed_psalms(day, H, bl, k0, kv, an)
    pss = [x for x in items if x[0] != 'ANT']; ants = [x[1] for x in items if x[0] == 'ANT']
    if len(pss) != 3 or len(ants) != 3: raise SystemExit('%s Matins: %d psalms, %d antiphons' % (date, len(pss), len(ants)))
    for n, ((keys, h, pg, ratio), ab) in enumerate(zip(pss, ants)):
        a = A.ant_text(ab['t'])
        la, en, pgs = PR24.prow(keys, a, ab['pg'], printed=pg, head='<r>%s</r>' % h)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pgs, en=('<h>Psalms</h>\n' if n == 0 else '') + en,
            note='the psalm as printed in the Proper (%s), said from the Psalter\'s text (ratio %.2f); %s' % (cite(pg[:1], False), ratio, an))
    vb = bl[kv]
    add(day, H, '\n'.join(vlines(vb['t'])), [vb['pg']])
    A.pater_ante_lectionem(day, H)
    LES = Z.nlessons(bl[kv:f_(r'^Canticum Te Deum')], 1)
    RS = Z.nresps(bl[kv:f_(r'^Canticum Te Deum')], 1)
    b6, seven, b89 = bened9()
    br = A.first(S.blocks(468, 468), r'^¶ Hæc Benedictio et octo sequentes')
    for j in range(3):
        bt, bp = seven[True] if j == 0 else b89[j - 1]
        add(day, H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if j else '') + '%s\n<r>℟.</r> Amen.' % bt, [bp, br['pg']] + ([468] if j else []),
            note='three lessons with a Homily: the benedictions of the III Nocturn (RULES § 4; p. 390, pdf 468; p. 392, pdf 470: "Si autem sequatur Homilia")' + ('; "Jube domne benedícere omnibus semper præmittitur Benedictionibus" (p. 390)' if j else ''))
        lines, tnote = lesson_text(LES[j])
        add(day, H, '<h>Lectio %s</h>\n' % ROMN[j + 1] + '\n'.join(lines), LES[j]['pg'], note=tnote)
        r = RS.get(j + 1)
        if r is None: raise SystemExit('%s: R. %d not found' % (date, j + 1))
        add(day, H, '<h>Responsorium %s</h>\n' % ROMN[j + 1] + '\n'.join(A.resp_lines(r['l'][0])), r['pg'])
    td = B(r'^Canticum Te Deum')
    la, pg = Z.te_deum()
    add(day, H, la, pg + [td['pg']], note='"%s" (p. 595, pdf 673)' % td['t'])
    # ---------------- Lauds
    H = 'Laudes'
    al = B(r'^Ante Laudes V\.'); ar = B(r'^¶ Hic V\. dicatur ante Laudes')
    add(day, H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vlines(re.sub(r'^Ante Laudes\s*', '', al['t']))) + '\n<n>%s</n>' % ar['t'].lstrip('¶ '), [al['pg'], ar['pg']])
    A.opening(day, H)
    ka = f_(r'^AD LAUDES ET PER HORAS ANTIPHONÆ')
    LA = Z.laud_ants(bl[ka + 1:f_(r'^¶ Hac die et per totam Hebdomadam', ka)])
    if len(LA) != 5: raise SystemExit('%s Lauds: %d antiphons' % (date, len(LA)))
    ps1 = bl[ka + 1]
    for n, (k, a) in enumerate(zip(PR24.LAUDS_I, LA)):
        la, en, pg, r = A.psalm_rows(k, a['l'][0], None)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg + a['pg'], en=('<h>Psalms</h>\n' if n == 0 else '') + en,
            note=('"Psalmus Dóminus regnávit, cum ceteris, pag. 11" (%s): Lauds I of the Sunday, pp. 10-13 (pdf 86-91); %s' % (cite([ps1['pg']], False), an)) if n == 0 else None)
    hn = B(r'^¶ Hac die et per totam Hebdomadam usque ad Vesperas Sabbati')
    add(day, H, '<n>%s</n>' % hn['t'].lstrip('¶ '), [hn['pg']])
    pq = f_(r'^Post quintam Antiphonam Laudum'); pq2 = bl[pq + 1]
    rub = join_blocks([bl[pq], pq2])
    m = re.match(r'^(Post quintam Antiphonam Laudum Respóndens autem, ut supra, statim dicatur ad Benedictus tota) Ant\. (.*?) (Repetita post Benedictus Antiphona, sequitur:)$', rub)
    if not m: raise SystemExit('%s Lauds: the Benedictus rubric not read: %r' % (date, rub[:100]))
    la, en, pg, r = A.psalm_rows(Z.zach(), m.group(2), None)
    add(day, H, '<n>%s</n>\n<h>Canticum: Benedictus</h>\n' % m.group(1) + la + '\n<n>%s</n>' % m.group(3), pg + [bl[pq]['pg'], pq2['pg']],
        en='<n>%s</n>\n<h>Canticle: Benedictus</h>\n' % A.EN_PREP + en + '\n<n>%s</n>' % A.EN_PREP)
    oi = f_(r'^Orémus Oratio'); orr = bl[oi + 1]
    oratio_add(day, H, {'oratio': P([orr['t']], [bl[oi]['pg'], orr['pg']])})
    bd = B(r'^Benedicámus Dómino, allelúia, allelúia\. R\. Deo grátias, allelúia, allelúia\. ¶ Et sic')
    conclusion_alleluia(day, H, bd, extra=[B(r'^Ad ceteras autem Horas Benedicámus')])
    COL = P([orr['t']], [orr['pg']])
    # ---------------- Prime
    H = 'Prima'
    A.opening(day, H)
    pr = f_(r'^AD PRIMAM'); prb = bl[pr + 1]
    add(day, H, '<n>%s</n>' % prb['t'], [prb['pg']])
    a1 = LA[0]['l'][0]
    named_psalms(day, H, list(Z.FESTAL_PRIME), {'t': 'Super Psalmos Ant. ' + a1, 'pg': LA[0]['pg'][0]}, prb, None, an + '; "sub Antiphona j Laudum" (p. 595, pdf 673)')
    def haec(after):
        hd = B(r'^R\. Hæc dies,? quam fecit', after)
        return '<r>℟.</r> ' + re.sub(r'^R\.\s*', '', hd['t']), hd['pg']
    ht, hp = haec(pr)
    add(day, H, ht, [hp])
    cf = B(r'^Finito R\. Hæc dies, dicatur Confíteor', pr)
    D = SEC[('dom', 'prim')]
    cb = A.blocks_between(D, r'^Deinde, nisi Preces dicendæ fuerint', r'^¶ Quando autem Frater solus')
    L = ['<n>%s</n>' % cf['t']]
    for b in cb[1:]:
        t = b['t']
        if re.match(r'^(Deinde|Chorus|Respondeat|Postea|Quo finito)', t): L.append('<n>%s</n>' % t)
        else: L += [t] if 'R. Amen' not in t else [re.sub(r'\s*R\. Amen\.$', '', t), '<r>℟.</r> Amen.']
    add(day, H, '<h>Confiteor</h>\n' + '\n'.join(L), [cf['pg']] + [b['pg'] for b in cb[1:]], note='the Confíteor and Misereátur as printed in the Psalter, pp. 30-31 (pdf 108-109)')
    oratio_add(day, H, {'oratio': noted(COL, 'printed again at Prime (p. 596, pdf 674)')})
    A.conclusion(day, H, terminandi=False)
    g = LES[0]
    gi = next(k for k, l in enumerate(g['l']) if l.startswith('<r>Homil'))
    Z.pretiosa(day, {'pretiosa': P(g['l'][:gi], g['pg'][:1], note='the Gospel of the day as printed at lesson j (%s), before the Homily: "De Evangelio occurrente legendum est omnibus diebus Dominicis, et festis Simplicibus et supra" (p. 395, pdf 473)' % cite(g['pg'][:1], False))}, e)
    # ---------------- Terce, Sext, None: "Psalmi de Dominica. Dicta post Psalmos Antiphona, statim sequitur R. Hæc dies" (p. 596, pdf 674);
    # the antiphon of Lauds by the Psalter: Terce "Antiphona propria, scilicet ij. Laudum" (p. 34, pdf 112), Sext "iij. Laudum" (p. 36, pdf
    # 114), None "v. Laudum" (p. 39, pdf 117)
    kt = f_(r'^AD TERTIAM'); ps_ = B(r'^Psalmi de Dominica', kt); dp = B(r'^Dicta post Psalmos Antiphona, statim sequitur', kt)
    for H, hk, ix in (('Tertia', 'tert', 1), ('Sexta', 'sext', 2), ('Nona', 'non', 4)):
        A.opening(day, H)
        A._used.clear()
        keys = [x for x, _, _ in A.section_psalms(SEC[('dom', hk)], 'pa')]
        apb = A.first(SEC[('dom', hk)], r'^Antiphona propria,? scilicet')
        a = LA[ix]['l'][0]
        Z.group_psalms(day, H, keys, a, LA[ix]['pg'], note='"%s" (%s); "%s" (%s)' % (ps_['t'], cite([ps_['pg']], False), apb['t'], cite([apb['pg']], False)))
        ht, hp = haec(kt)
        add(day, H, '<n>%s</n>\n' % dp['t'] + ht, [dp['pg'], hp])
        oratio_add(day, H, {'oratio': COL})
        A.conclusion(day, H)
    easter_vespers(day, e, bl, None, None, an)
    easter_compline(day, e, bl, an)
    return day

def easter_vespers(day, e, bl, mg_day, or_day, an, cue=None):
    """the Vespers of Easter Sunday (pp. 596-598, pdf 674-676) and of the days of the octave that say them so ("Prædicti tres tantum
    Psalmi, prædicta Antiphona et R. Hæc dies dicantur quotidie ad Vesperas usque ad sequens Sabbatum exclusive", p. 597, pdf 675; "Postea
    sequitur R. Christus resúrgens, et cetera ut in die Paschæ, pag. 598"); mg_day, or_day: the day's own Magnificat antiphon and prayer"""
    f_ = lambda rx, after=-1: find(bl, rx, after)
    B = lambda rx, after=-1: bl[f_(rx, after)]
    date = day.date
    def haec(after):
        hd = B(r'^R\. Hæc dies,? quam fecit', after)
        return '<r>℟.</r> ' + re.sub(r'^R\.\s*', '', hd['t']), hd['pg']
    # ---------------- Vespers (pp. 596-598, pdf 674-676)
    H = 'Vespera'
    A.opening(day, H)
    kv0 = f_(r'^AD VESPERAS'); kf = f_(r'^Finita Antiphona post Psalmos', kv0)
    items = printed_psalms(day, H, bl, kv0, kf, an)
    pss = [x for x in items if x[0] != 'ANT']; ants = [x[1] for x in items if x[0] == 'ANT']
    if len(pss) != 3 or len(ants) != 1: raise SystemExit('%s Vespers: %d psalms, %d antiphons' % (date, len(pss), len(ants)))
    a = A.ant_text(ants[0]['t'])
    for n, (keys, h, pg, ratio) in enumerate(pss):
        la, en, pgs = PR24.prow(keys, None, None, printed=pg, head='<r>%s</r>' % h)
        if n == 0: la = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % a + la; en = '<h>Psalms</h>\n' + A.english('<r>Ant.</r> ' + a)[0] + '\n' + en
        if n == 2: la += '\n<r>Ant.</r> ' + a; en += '\n' + A.english('<r>Ant.</r> ' + a)[0]
        add(day, H, la, pgs + [ants[0]['pg']], en=en, note='the psalm as printed in the Proper (%s), said from the Psalter\'s text (ratio %.2f)%s' % (cite(pg[:1], False), ratio, ('; ' + an) if n == 0 else ''))
    ht, hp = haec(kf)
    add(day, H, '<n>%s</n>\n' % bl[kf]['t'] + ht, [bl[kf]['pg'], hp])
    pt = B(r'^¶ Prædicti tres tantum Psalmi')
    add(day, H, '<n>%s</n>' % pt['t'].lstrip('¶ '), [pt['pg']])
    mg = mg_day or B(r'^Ad Magnificat Ant\.', kv0); rp = B(r'^Repetita post Magnificat Antiphona', kv0)
    la, en, pg, r = A.psalm_rows(Z.magn(), A.ant_text(mg['t']), mg['pg'])
    add(day, H, '<h>Canticum: Magnificat</h>\n' + la + '\n<n>%s</n>' % rp['t'], pg + [rp['pg']], en='<h>Canticle: Magnificat</h>\n' + en + '\n<n>%s</n>' % A.EN_PREP)
    if or_day: oratio_add(day, H, {'oratio': or_day})
    else:
        vo = f_(r'^Oratio$', kv0); vot = bl[vo + 1]
        oratio_add(day, H, {'oratio': P([vot['t']], [bl[vo]['pg'], vot['pg']])})
    # the Memoriae "hoc triduo" (p. 598, pdf 676, read on the page image 17 Dec 2026): of the Cross by R. Christus resúrgens, V. Dícite in
    # natiónibus, Oratio Deus, qui pro nobis; then of Our Lady by Ant. Regína cæli, V. Ora pro nobis, Oratio Grátiam tuam
    import paschal24 as PA
    fm = PA.memoriae([m for m in e['vesperae']['memoriae'] if m['kind'] not in ('cross', 'bvm', 'bvmSun', 'bvmPasch')], date, 'vesp')          # the feasts first: p. 606 (pdf 684) "Post Mem. seq. Festi impediti sequitur R. Christus resúrgens"
    for m in fm: Z.memoria_add(day, H, m)
    if e['key'] in EOCT_LATE:          # p. 609-610 (pdf 687-688); "Omittatur Memoria de B. Maria Virgine"
        W = blocks(687, 688); i = find(W, r'^Ad Memoriam de Cruce Ant\. Christus resúrgens'); om = W[find(W, r'^Omittatur Memoria de B\. Maria', i)]
        at = re.sub(r'\s*\(Omittatur Versus.*$', '', join_blocks(W[i:i + 2])); vb_ = W[find(W, r'^V\. Dícite in natiónibus', i)]; ob_ = W[find(W, r'^Oratio$', i) + 1]
        Z.memoria_add(day, H, Z.mem('de Cruce', P([A.ant_text(at)], [687, 688]), P([vb_['t']], [vb_['pg']]), P([ob_['t']], [ob_['pg']]), note='"%s" (p. 610, pdf 688)' % om['t'] + ('' if e['key'] == 'Pasc0w' else '; "Postea fiat Memoria de Cruce, ut Feria quarta, p. 609"')))
        bd2 = B(r'^Benedicámus Dómino, allelúia, allelúia\. R\. Deo grátias, allelúia, allelúia\. ¶ Et sic')
        conclusion_alleluia(day, H, bd2, extra=[])
        return
    ht_ = B(r'^¶ Hoc triduo terminata ad Vesperas Oratione')
    rc = B(r'^R\. Christus resúrgens'); vc = B(r'^V\. Dícite in natiónibus'); oc = bl[f_(r'^Oratio$', f_(r'^V\. Dícite in natiónibus')) + 1]
    add(day, H, '<h>Memoria de Cruce</h>\n<n>%s</n>\n' % ht_['t'].lstrip('¶ ') + '\n'.join(A.resp_lines(rc['t'])) + '\n' + '\n'.join(vlines(vc['t'])) + '\nOrémus.\n' + oc['t'],
        [ht_['pg'], rc['pg'], vc['pg'], oc['pg']], note='p. 598 (pdf 676), read on the page image 17 Dec 2026')
    ra = B(r'^Deinde dicatur Ant\. Regína cæli'); rv = B(r'^V\. Ora pro nobis sancta Dei Génitrix, allelúia'); g1 = B(r'^Grátiam tuam, quæsumus'); g2 = B(r'^Crucem ad Resurrectiónis glóriam')
    mra = re.match(r'^(Deinde dicatur) Ant\. (.*)$', ra['t'])
    add(day, H, '<h>Memoria de S. Maria</h>\n<n>%s</n>\n<r>Ant.</r> %s\n' % (mra.group(1), mra.group(2)) + '\n'.join(vlines(rv['t'])) + '\nOrémus.\n' + join_blocks([g1, g2]),
        [ra['pg'], rv['pg'], g1['pg'], g2['pg']], note='p. 598 (pdf 676), read on the page image 17 Dec 2026: the prayer "Grátiam tuam ... per Passiónem ejus et | Crucem ad Resurrectiónis glóriam perducámur. Per eúmdem Dóminum." runs from the foot of the left column to the head of the right (the machine reading gives the two parts apart)')
    bd2 = B(r'^Benedicámus Dómino, allelúia, allelúia\. R\. Deo grátias, allelúia, allelúia\.$', f_(r'^Deinde Dóminus vobíscum'))
    conclusion_alleluia(day, H, bd2, extra=[B(r'^¶ Et hoc modo his tribus diebus Vesperæ')])

def easter_compline(day, e, bl, an):
    """Compline of Easter Sunday (pp. 598-599, pdf 676-677); "Idem modus dicendi Completorium servetur usque ad Sabbatum subsequens
    exclusive, nisi quod Oratio Spíritum nobis, duobus tantum diebus sequentibus dicetur" (p. 599, pdf 677)"""
    f_ = lambda rx, after=-1: find(bl, rx, after)
    B = lambda rx, after=-1: bl[f_(rx, after)]
    date = day.date
    def haec(after):
        hd = B(r'^R\. Hæc dies,? quam fecit', after)
        return '<r>℟.</r> ' + re.sub(r'^R\.\s*', '', hd['t']), hd['pg']
    # ---------------- Compline (pp. 598-599, pdf 676-677)
    H = 'Completorium'
    kc = f_(r'^AD COMPLETORIUM'); cue = bl[kc + 1]
    Cc = SEC[('dom', 'comp')]
    kk = next(i for i, b in enumerate(Cc) if b['t'].startswith('Capitulum Jer'))
    sec2 = dict(SEC); sec2[('domc', 'comp')] = Cc[:kk]
    tmp = A.Day(date, e)
    A.compline(tmp, sec2, e, 'domc')
    rows = tmp.h[H]
    add(day, H, '<n>%s</n>' % cue['t'], [cue['pg']], note='the ordinary of Compline written out below from pp. 49-50 (pdf 127-128)')
    for r in rows[:2]:
        day.h.setdefault(H, []).append(r); day.b[r[0]] = tmp.b[r[0]]; day.b[r[1]] = tmp.b[r[1]]; day.k[r[0]] = tmp.k.get(r[0], '')
    sp = B(r'^Super Psalmos Ant\. Allelúia', kc); dt = B(r'^Dicantur tres Psalmi de Dominica', kc)
    A._used.clear()
    ck = [x for x, _, _ in A.section_psalms(SEC[('dom', 'comp')], 'pa') if not x.startswith('C:')]
    if [PS[x]['psalm'] for x in ck] != [4, 90, 133]: raise SystemExit('%s Compline: Sunday psalms %s' % (date, ck))
    Z.group_psalms(day, H, ck, A.ant_text(re.sub(r'^Super Psalmos\s*', '', sp['t'])), sp['pg'], note='"%s" (%s); %s' % (dt['t'], cite([dt['pg']], False), an))
    fp = B(r'^Finita post Psalmos Antiphona', kc); ht, hp = haec(kc)
    add(day, H, '<n>%s</n>\n' % fp['t'] + ht, [fp['pg'], hp])
    dn = B(r'^Deinde Canticum Nunc dimittis', kc); na = B(r'^Ad Nunc dimittis Ant\.', kc)
    nk = next(x for x, r in PS.items() if r['head'].startswith('Canticum Simeonis'))
    la, en, pg, r = A.psalm_rows(nk, A.ant_text(na['t']), na['pg'])
    add(day, H, '<n>%s</n>\n<h>Canticum: Nunc dimittis</h>\n' % dn['t'] + la, pg + [dn['pg']], en='<n>%s</n>\n<h>Canticle: Nunc dimittis</h>\n' % A.EN_PREP + en, note=an)
    sn = B(r'^Spíritum nobis Dómine', kc)
    if e['key'] in EOCT_LATE:          # p. 610 (pdf 688): "Post Antiphonam ad Nunc dimittis, subjungatur consueta Oratio Vísita, quæsumus, quod etiam fiat aliis sequentibus diebus"
        cu = blocks(688, 688); cu = cu[find(cu, r'^Post Antiphonam ad Nunc dimittis, subjungatur consueta Oratio Vísita')]
        vr_ = next(r for r in rows if 'Vísita, quæsumus' in tmp.b[r[0]]); t_ = tmp.b[vr_[0]]; t_ = t_[t_.index('Vísita, quæsumus'):]
        t_ = re.sub(r'\s*Dóminus vobíscum\..*$', '', t_, flags=re.S)
        add(day, H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + t_, [cu['pg'], 130], note='"%s"' % cu['t'])
    else: add(day, H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + sn['t'], [sn['pg']], note='p. 598 (pdf 676), read on the page image: the one prayer of Compline "Spíritum nobis"')
    # "Dóminus vobíscum. R. Et cum spíritu tuo. Benedicámus Dómino. R. Deo grátias." (p. 598, pdf 676), then the Blessing, once, before the rubric "Data Benedictione" (p. 599, pdf 677): the
    # ordinary's row, which finish24 opens with the Dóminus vobíscum (both pages seen on the image; before, it stood twice, 28 March - 2 April 2027; part54a B12, 22 Dec 2026)
    br_ = next(r for r in rows if tmp.b[r[0]].startswith('<h>Benedictio</h>')); day.h[H].append(br_); day.b[br_[0]], day.b[br_[1]] = tmp.b[br_[0]], tmp.b[br_[1]]
    day.k[br_[0]] = tmp.k.get(br_[0], '') + '; "Dóminus vobíscum. R. Et cum spíritu tuo. Benedicámus Dómino. R. Deo grátias." (%s)' % cite([sn['pg']], False)
    db = B(r'^Data Benedictione, Ant\. Salve Regína'); im = B(r'^¶ Idem modus dicendi Completorium')
    add(day, H, '<n>%s</n>\n<n>%s</n>' % (db['t'], im['t'].lstrip('¶ ')), [db['pg'], im['pg']])
    for r in rows:
        t = tmp.b[r[0]]
        if t.startswith('<h>Salve Regina</h>'):
            add(day, H, t.rstrip() + ' Allelúia.', [], note=tmp.k.get(r[0], '') + '; "addito suis locis Allelúia" (p. 599, pdf 677); "addit Allelúia Temp. Pasch." (p. 51, pdf 129)')
        elif t.startswith('<r>℣.</r> Dignáre'):
            day.h[H].append(r); day.b[r[0]] = t; day.b[r[1]] = tmp.b[r[1]]; day.k[r[0]] = tmp.k.get(r[0], '')

EOCT = {'Pasc0m': (677, 681, r'^FERIA SECUNDA Totum Duplex', r'^FERIA TERTIA'), 'Pasc0t': (681, 685, r'^FERIA TERTIA', r'^FERIA QUARTA'),
        'Pasc0w': (685, 688, r'^FERIA QUARTA$', r'^FERIA QUINTA$'), 'Pasc0h': (688, 691, r'^FERIA QUINTA$', r'^FERIA SEXTA$'), 'Pasc0f': (691, 694, r'^FERIA SEXTA$', r'^SABBATO$'),
        'Pasc0s': (694, 698, r'^SABBATO$', r'^DOMINICA IN ALBIS')}
EOCT_LATE = ('Pasc0w', 'Pasc0h', 'Pasc0f', 'Pasc0s')          # Wednesday to Saturday: what differs is printed on those days (pp. 609-620, pdf 687-698)
def easter_sunday_bl():
    bl = blocks(670, 677)
    i0 = find(bl, r'^IN DIE SANCTO PASCHÆ'); i1 = find(bl, r'^FERIA SECUNDA', i0)
    return bl[i0:i1]

def sat_haec(day, H, bl):
    """Saturday in the week of Easter, p. 619 (pdf 697): "Hac die ad Primam, Tertiam, Sextam et Nonam, post Antiphonam super Psalmos, loco
    Responsorii, dicatur semel: Allelúia. Deinde V. Hæc dies ... Post Versum non repetatur Allelúia." """
    i = find(bl, r'^Hac die ad Primam, Tertiam, Sextam et Nonam'); s = join_blocks(bl[i + 1:i + 3])
    m = re.match(r'^(Allelúia\.) Deinde V\. (Hæc dies, quam fecit Dóminus: exsultémus, et lætémur in ea\.) (Post Versum non repetatur Allelúia\.)$', s)
    if not m: raise SystemExit('Easter Saturday: the Allelúia of the Hours not read: %r' % s[:160])
    add(day, H, '<r>℟.</r> %s\n<r>℣.</r> %s' % (m.group(1), m.group(2)), [bl[i]['pg']], note='"%s ... %s"' % (bl[i]['t'], m.group(3)))
def build_easter_oct(date, e):
    """Monday and Tuesday of the Easter octave (pp. 599-607, pdf 677-685): their own Matins, Lauds antiphon, Benedictus antiphon and
    prayer; Prime, Terce, Sext and None as printed on the Monday ("Hoc modo dicatur Prima per totam Hebdomadam"; "Sequentibus Hebdomadæ
    diebus, Tertia, Sexta et Nona dicantur ut supra in hac Feria secunda notatum est, nisi quod singulis diebus dicatur Oratio ut in
    Laudibus Feriæ", p. 603, pdf 681); Vespers and Compline as on Easter Sunday (pp. 597-599)"""
    a, b_, s0, s1 = EOCT[e['key']]
    bl0 = blocks(a, b_ + 1)
    i0 = find(bl0, s0); i1 = find(bl0, s1, i0)
    bl = bl0[i0:i1]
    SB = easter_sunday_bl()
    m0 = blocks(677, 681); mi = find(m0, EOCT['Pasc0m'][2]); MB = m0[mi:find(m0, EOCT['Pasc0m'][3], mi)]   # Monday
    f_ = lambda bb, rx, after=-1: find(bb, rx, after)
    B = lambda bb, rx, after=-1: bb[f_(bb, rx, after)]
    day = A.Day(date, e)
    an = 'the antiphon in full before and after the psalm(s): the ruling of 16 Dec 2026'
    # ---------------- Matins
    H = 'Matutinum'
    A.opening(day, H)
    li = day.h[H][-1][0]; day.k[li] = day.k[li].replace('Brev. S.O.P. 1924, pdf 77;', 'Brev. S.O.P. 1924, p. 1 (pdf 77);')
    inv = B(bl, r'^Invitatorium Surréxit')
    invitatory(day, P([inv['t']], [inv['pg']]), None)
    hr = B(SB, r'^¶ Hac die, et per totam Hebdomadam')
    add(day, H, '<n>%s</n>' % hr['t'].lstrip('¶ '), [hr['pg']], note='printed on Easter Sunday (p. 592, pdf 670) for the whole week')
    bl2 = [dict(x, t=re.sub(r'^IN NOCTURNO\s+', '', x['t'])) if x['t'].startswith('IN NOCTURNO Psalmus') else x for x in bl]
    bl2 = [dict(x, t=re.sub(r'^V (?=Surréxit|Resurréxit)', 'V. ', x['t'])) for x in bl2]
    k0 = f_(bl2, r'^Psalmus (\d|II$)'); kv = f_(bl2, r'^V\. (Resurréxit|Surréxit) Dóminus', k0)
    items = printed_psalms(day, H, bl2, k0, kv, an)
    pss = [x for x in items if x[0] != 'ANT']; ants = [x[1] for x in items if x[0] == 'ANT']
    if len(pss) != 3 or len(ants) != 1: raise SystemExit('%s Matins: %d psalms, %d antiphons' % (date, len(pss), len(ants)))
    a = A.ant_text(ants[0]['t'])
    for n, (keys, h, pg, ratio) in enumerate(pss):
        la, en, pgs = PR24.prow(keys, None, None, printed=pg, head='<r>%s</r>' % h)
        if n == 0: la = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % a + la; en = '<h>Psalms</h>\n' + A.english('<r>Ant.</r> ' + a)[0] + '\n' + en
        if n == 2: la += '\n<r>Ant.</r> ' + a; en += '\n' + A.english('<r>Ant.</r> ' + a)[0]
        add(day, H, la, pgs + [ants[0]['pg']], en=en, note='the psalm as printed in the Proper (%s), said from the Psalter\'s text (ratio %.2f); one antiphon, printed after the third psalm (p. 599-600, pdf 677-678, read on the page image)%s' % (cite(pg[:1], False), ratio, ('; ' + an) if n == 0 else ''))
    vb = bl2[kv]
    add(day, H, '\n'.join(vlines(vb['t'])), [vb['pg']])
    A.pater_ante_lectionem(day, H)
    ka = f_(bl2, r'^Ante Laudes')
    LES = Z.nlessons(bl2[kv:ka], 1); RS = Z.nresps(bl2[kv:ka], 1)
    b6, seven, b89 = bened9()
    br = A.first(S.blocks(468, 468), r'^¶ Hæc Benedictio et octo sequentes')
    for j in range(3):
        bt, bp = seven[True] if j == 0 else b89[j - 1]
        add(day, H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if j else '') + '%s\n<r>℟.</r> Amen.' % bt, [bp, br['pg']] + ([468] if j else []),
            note='three lessons with a Homily: the benedictions of the III Nocturn (RULES § 4; p. 390, pdf 468; p. 392, pdf 470: "Si autem sequatur Homilia")' + ('; "Jube domne benedícere omnibus semper præmittitur Benedictionibus" (p. 390)' if j else ''))
        lines, tnote = lesson_text(LES[j])
        add(day, H, '<h>Lectio %s</h>\n' % ROMN[j + 1] + '\n'.join(lines), LES[j]['pg'], note=tnote)
        r = RS.get(j + 1)
        if r is None or '*' not in r['l'][0]: raise SystemExit('%s: R. %d not found or without its asterisk' % (date, j + 1))
        add(day, H, '<h>Responsorium %s</h>\n' % ROMN[j + 1] + '\n'.join(A.resp_lines(r['l'][0])), r['pg'])
    td = B(SB, r'^Canticum Te Deum')
    la, pg = Z.te_deum()
    add(day, H, la, pg + [td['pg']], note='"%s" (p. 595, pdf 673)' % td['t'])
    # ---------------- Lauds
    H = 'Laudes'
    al = B(SB, r'^Ante Laudes V\.'); ar = B(SB, r'^¶ Hic V\. dicatur ante Laudes')
    add(day, H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vlines(re.sub(r'^Ante Laudes\s*', '', al['t']))) + '\n<n>%s</n>' % ar['t'].lstrip('¶ '), [al['pg'], ar['pg'], bl2[ka]['pg']],
        note='as printed on Easter Sunday (p. 595, pdf 673): "Hic V. dicatur ante Laudes usque ad Ascensionem, dum agitur de Tempore"; the day prints it again (%s)' % cite([bl2[ka]['pg']], False))
    A.opening(day, H)
    ks = f_(bl, r'^Super Psalmos sola Ant\.')
    st = join_blocks([bl[ks]] + [x for x in bl[ks + 1:ks + 3] if x['t'][:1].islower()])
    ms = re.match(r'^Super Psalmos sola Ant\. (.*?allelúia, allelúia\.) Psalm[ou]s Dóminus regnávit, cum ceteris, pa?g?\. (II|11)\.$', st)
    if not ms: raise SystemExit('%s Lauds: the antiphon not read: %r' % (date, st[:160]))
    a = ms.group(1)
    for n, k in enumerate(PR24.LAUDS_I):
        la, en, pg, r = A.psalm_rows(k)
        if n == 0: la = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % a + la; en = '<h>Psalms</h>\n' + A.english('<r>Ant.</r> ' + a)[0] + '\n' + en
        if n == 4: la += '\n<r>Ant.</r> ' + a; en += '\n' + A.english('<r>Ant.</r> ' + a)[0]
        add(day, H, la, pg + [bl[ks]['pg']], en=en, note=('"Super Psalmos sola Ant. ... Psalmus Dóminus regnávit, cum ceteris, pag. 11" (%s): Lauds I of the Sunday; %s' % (cite([bl[ks]['pg']], False), an)) if n == 0 else None)
    kb = f_(bl, r'(statim sequitur ad Benedictus tota Ant\.|^Ad Benedictus Ant\.)')
    btx = join_blocks([bl[kb]] + [x for x in bl[kb + 1:kb + 3] if x['t'][:1].islower()])
    mb = re.match(r'^(Dicta post Psalmos Ant\. Angelus, statim sequitur ad Benedictus tota) Ant\. (.*)$', btx) or re.match(r'^(Ad Benedictus) Ant\. (.*)$', btx)
    if not mb: raise SystemExit('%s Lauds: the Benedictus antiphon not read: %r' % (date, btx[:120]))
    la, en, pg, r = A.psalm_rows(Z.zach(), mb.group(2), None)
    add(day, H, '<h>Canticum: Benedictus</h>\n' + la, pg + [bl[kb]['pg']], en='<h>Canticle: Benedictus</h>\n' + en, note=an)
    oi = f_(bl, r'^Oratio$', kb); orr = bl[oi + 1]
    COL = P([orr['t']], [bl[oi]['pg'], orr['pg']])
    oratio_add(day, H, {'oratio': COL})
    import paschal24 as PA
    for m in PA.memoriae(e['laudes']['memoriae'], date, 'laud'): Z.memoria_add(day, H, m)
    bd = B(SB, r'^Benedicámus Dómino, allelúia, allelúia\. R\. Deo grátias, allelúia, allelúia\. ¶ Et sic')
    conclusion_alleluia(day, H, bd, extra=[B(SB, r'^Ad ceteras autem Horas Benedicámus')])
    # ---------------- Prime, as printed on the Monday (p. 602, pdf 680)
    H = 'Prima'
    A.opening(day, H)
    kp = f_(MB, r'^AD PRIMAM')
    pa = B(MB, r'^Ant\. Angelus autem Dómini', kp)
    mpa = re.match(r'^Ant\. (.*?allelúia, allelúia\.) (Tres Psalmi Deus in nómine tuo, etc\. pag\. 27\.)$', pa['t'])
    if not mpa: raise SystemExit('%s Prime: %r' % (date, pa['t'][:120]))
    named_psalms(day, H, list(Z.FESTAL_PRIME), {'t': 'Super Psalmos Ant. ' + mpa.group(1), 'pg': pa['pg']}, {'t': mpa.group(2), 'pg': pa['pg']}, None, an)
    fp = B(MB, r'^Finita post Psalmos Antiphona', kp); hd = B(MB, r'^R\. Hæc dies', kp)
    if e['key'] == 'Pasc0s': sat_haec(day, H, bl)
    else: add(day, H, '<n>%s</n>\n<r>℟.</r> %s' % (fp['t'], re.sub(r'^R\.\s*', '', hd['t'])), [fp['pg'], hd['pg']])
    cf = B(MB, r'^Deinde dicatur Confíteor', kp)
    D = SEC[('dom', 'prim')]
    cb = A.blocks_between(D, r'^Deinde, nisi Preces dicendæ fuerint', r'^¶ Quando autem Frater solus')
    L = ['<n>%s</n>' % cf['t']]
    for b in cb[1:]:
        t = b['t']
        if re.match(r'^(Deinde|Chorus|Respondeat|Postea|Quo finito)', t): L.append('<n>%s</n>' % t)
        else: L += [t] if 'R. Amen' not in t else [re.sub(r'\s*R\. Amen\.$', '', t), '<r>℟.</r> Amen.']
    add(day, H, '<h>Confiteor</h>\n' + '\n'.join(L), [cf['pg']] + [b['pg'] for b in cb[1:]], note='the Confíteor and Misereátur as printed in the Psalter, pp. 30-31 (pdf 108-109)')
    po = f_(MB, r'^Oratio$', kp); pot = MB[po + 1]
    hm = B(MB, r'^¶ Hoc modo dicatur Prima per totam Hebdomadam')
    if e['key'] in EOCT_LATE:          # p. 609 (pdf 687): "Post Confíteor, et Misereátur, subjungatur consueta Oratio In hac hora, quod etiam fiat sequentibus aliis diebus"
        cu = B(blocks(687, 687), r'^Post Confíteor, et Misereátur, subjungatur consueta Oratio In hac hora')
        ob = A.blocks_between(D, r'^Orémus Oratio', r'^Dóminus vobíscum'); ol, op = A.lines_of(ob[1:])
        add(day, H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ' '.join(ol), op + [cu['pg']], note='"%s" (p. 609, pdf 687)' % cu['t'])
    else: oratio_add(day, H, {'oratio': P([pot['t']], [MB[po]['pg'], pot['pg']], note='the prayer of Prime as printed on the Monday (p. 602, pdf 680); "%s" (p. 602, pdf 680)' % hm['t'].lstrip('¶ '))})
    A.conclusion(day, H, terminandi=False)
    g = LES[0]
    gi = next(k for k, l in enumerate(g['l']) if l.startswith('<r>Homil'))
    Z.pretiosa(day, {'pretiosa': P(g['l'][:gi], g['pg'][:1], note='the Gospel of the day as printed at lesson j (%s), before the Homily: "De Evangelio occurrente legendum est omnibus diebus Dominicis, et festis Simplicibus et supra" (p. 395, pdf 473)' % cite(g['pg'][:1], False))}, e)
    # ---------------- Terce, Sext, None as printed on the Monday (pp. 602-603, pdf 680-681), the prayer of the day's Lauds
    sq = B(MB, r'^¶ Sequentibus Hebdomadæ diebus, Tertia, Sexta et Nona')
    for H, hx in (('Tertia', r'^AD TERTIAM'), ('Sexta', r'^AD SEXTAM'), ('Nona', r'^AD NONAM')):
        A.opening(day, H)
        kh = f_(MB, hx); ah = MB[kh + 2]
        mh = re.match(r'^Ant\. (.*?) (Tres Psal(?:mi|\.) de Dominica\.)$', ah['t'])
        if not mh: raise SystemExit('%s %s: the antiphon not read: %r' % (date, H, ah['t'][:120]))
        hk = {'Tertia': 'tert', 'Sexta': 'sext', 'Nona': 'non'}[H]
        A._used.clear()
        keys = [x for x, _, _ in A.section_psalms(SEC[('dom', hk)], 'pa')]
        Z.group_psalms(day, H, keys, mh.group(1), ah['pg'], note='"%s" (%s); %s' % (mh.group(2), cite([ah['pg']], False), an))
        fp = MB[kh + 3]; hd = MB[kh + 4]
        if not hd['t'].startswith('R. Hæc dies'): raise SystemExit('%s %s: R. Hæc dies not found' % (date, H))
        if e['key'] == 'Pasc0s': sat_haec(day, H, bl)
        else: add(day, H, '<n>%s</n>\n<r>℟.</r> %s' % (fp['t'], re.sub(r'^R\.\s*', '', hd['t'])), [fp['pg'], hd['pg']])
        ol = MB[kh + 5]
        oratio_add(day, H, {'oratio': noted(COL, '"%s" (%s)' % (ol['t'], cite([ol['pg']], False)) + ('' if e['key'] == 'Pasc0m' else '; "%s" (p. 603, pdf 681)' % sq['t'].lstrip('¶ ')[:200]))})
        A.conclusion(day, H)
    if e['key'] == 'Pasc0s':          # Saturday: the Vespers printed there (p. 619, pdf 697) and the Compline of Paschaltide (p. 620, pdf 698)
        PA.vespers(day, PA.vesp_vo(date, e), e, PA.memoriae(e['vesperae']['memoriae'], date, 'vesp')); PA.compline(day, e)
        return day
    # ---------------- Vespers and Compline as on Easter Sunday
    kvv = f_(bl, r'^IN VESPERIS')
    mg = B(bl, r'^Ad Magnif(icat|\.) Ant\.', kvv)
    easter_vespers(day, e, SB, dict(mg, t=re.sub(r'^Ad Magnif\.', 'Ad Magnificat', mg['t'])), noted(COL, 'the prayer of Lauds: "Usque ad Vesperas Sabbati exclusive, Oratio quæ dicta fuerit in Laudibus dicatur etiam ad Tertiam, Sextam, Nonam et Vesperas" (p. 602, pdf 680)'), an)
    easter_compline(day, e, SB, an)
    return day

# ------------------------------------------------------------------ output (the conventions of assemble24 / sancti24)
def title(e, date):
    if e['title']: return e['title']
    if e['key'] == '5aw': return 'Feria IV Cinerum'
    if e['key'] == 'Quad5' and e['cls'].startswith('SUN'): return 'Dominica in Passione'
    if re.match(r'^Quad[1-4]$', e['key']) and e['cls'].startswith('SUN'): return 'Dominica %s Quadragesimæ' % ['I', 'II', 'III', 'IV'][int(e['key'][4]) - 1]
    if e['key'] in EOCT: return {'Pasc0m': 'Feria II infra Octavam Paschæ', 'Pasc0t': 'Feria III infra Octavam Paschæ', 'Pasc0w': 'Feria IV infra Octavam Paschæ', 'Pasc0h': 'Feria V infra Octavam Paschæ', 'Pasc0f': 'Feria VI infra Octavam Paschæ', 'Pasc0s': 'Sabbatum infra Octavam Paschæ'}[e['key']]
    if e['key'] in ('Quad6h', 'Quad6f', 'Quad6s'): return {'Quad6h': 'Feria V in Cena Domini', 'Quad6f': 'Feria VI in Parasceve', 'Quad6s': 'Sabbato Sancto'}[e['key']]
    if e['key'] == 'Quad6' and e['cls'].startswith('SUN'): return 'Dominica in Ramis Palmarum'
    if e['key'].startswith('Quad') and e['cls'] in ('FERM', 'FERP'):
        w, f = lent_unit(date)
        if e['key'] in ('Quad1w', 'Quad1f', 'Quad1s'):
            return '%s Quatuor Temporum Quadragesimæ' % {'f4': 'Feria IV', 'f6': 'Feria VI', 'sab': 'Sabbatum'}[f]
        if w == 5: return '%s infra Hebdomadam Passionis' % FERIA_N[f]
        if w == 6: return '%s Majoris Hebdomadæ' % FERIA_N[f]
        return '%s infra Hebdomadam %s Quadragesimæ' % (FERIA_N[f], ['I', 'II', 'III', 'IV'][w - 1])
    return e['key']

def write(day, to_data):
    import sancti24
    sancti24.natalis_day(day)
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

def handles(e):
    """the kinds of day this module builds (a day of the kind may still stop with the reason, e.g. Vespers of the next feast)"""
    if e['kind'] == 'temporal' and e['key'] in ('Quad6m', 'Quad6t', 'Quad6w'): return True
    return e['kind'] == 'temporal' and e['season'] in ('quad', 'pass') and e['cls'] == 'FERM' and e['key'][:5] in ('Quad1', 'Quad2', 'Quad3', 'Quad4', 'Quad5')

def DAY(date, e):
    if e['key'] in TRID: return build_triduum(date, e)
    if e['key'] == 'Pasc0': return build_easter(date, e)
    if e['key'] in EOCT: return build_easter_oct(date, e)
    if e['key'] == 'Quad5' and e['cls'].startswith('SUN'): return build_pass_sunday(date, e)
    if e['key'] == 'Quad6' and e['cls'].startswith('SUN'): return build_pass_sunday(date, e, palm=True)
    if re.match(r'^Quad[1-4]$', e['key']) and e['cls'].startswith('SUN'): return build_lent_sunday(date, e)
    if handles(e): return build_lent_feria(date, e)
    raise SystemExit('%s: no builder in season24 for %s (%s)' % (date, e['key'], e['rank']))

def main(argv):
    """build each date; a date the module cannot build is reported (with the reason) and skipped, the others still built"""
    dates = [a for a in argv if re.match(r'^\d{4}-\d\d-\d\d$', a)]
    to_data = '--data' in argv
    E = {}
    XC = os.path.join(HERE, 'xcheck.json'); QF = os.path.join(HERE, 'questions.json')
    xc = json.load(open(XC, encoding='utf-8')) if os.path.exists(XC) else []
    qs = json.load(open(QF, encoding='utf-8')) if os.path.exists(QF) else []
    skipped = []
    for date in dates:
        y = int(date[:4])
        if y not in E: E[y] = A.engine(y)
        e = E[y][date]
        try:
            day = DAY(date, e)
        except SystemExit as ex:
            skipped.append((date, str(ex))); print('%s NOT BUILT: %s' % (date, ex)); continue
        p = write(day, to_data)
        x = A.xcheck(day)
        xc = [r for r in xc if r.get('date') != date] + x
        qs = [r for r in qs if r.get('date') != date] + day.q
        print('%s %s: eye %d, machine %d, missing %d; xcheck %d; questions %d -> %s' % (date, title(e, date), day.n['eye'], day.n['machine'], day.n['missing'], len(x), len(day.q), os.path.relpath(p, A.REPO)))
    json.dump(xc, open(XC, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(qs, open(QF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if skipped: print('not built: %d' % len(skipped))

if __name__ == '__main__':
    main(sys.argv[1:])
