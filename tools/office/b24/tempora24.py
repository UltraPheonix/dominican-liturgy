#!/usr/bin/env python3
"""LOCATOR for the Office of the Season "per Annum" in the Breviarium S.O.P. 1924 (f1b, 16 Dec 2026): for a Sunday or a feria
after the Octave of Epiphany, after the Octave of Trinity, or in Advent before 17 December, WHERE in the book each part of its
Office stands. It builds nothing: the Office itself is set out by the Sunday-per-annum model that the book names,

    pdf 827 (p. 747), read on the page image: "In Dominicis per Annum dicitur Officium, ut in I Dominica post Oct. Epiphaniæ
    pag. 385 ordinatum est."
    pdf 829 (p. 749): "In Feriis per Annum dicitur Officium sicut I Dominica post Octavam Epiphaniæ pag. 385. et ejus hebdomada
    pag. 398 ordinatum est."

which is sancti24.sunday_office() and its Hour renderers (H2). This module tells that builder which units to read.

Every rule below is quoted from the page (machine text checked on the page image, 16 Dec 2026; the quotes are also in
/tmp/pagequotes.md). Nothing is inferred: a date the rules do not settle is returned with 'unsettled' and the reason.

    python3 tools/office/b24/tempora24.py 2027            the table for every Sunday and feria of the kinds above in 2027
    python3 tools/office/b24/tempora24.py 2027-06-06 ...  single dates (JSON)
"""
import datetime, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
import stream24 as S

D = datetime.date
W = datetime.timedelta(days=7)
ROM = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII', 'XVIII',
       'XIX', 'XX', 'XXI', 'XXII', 'XXIII', 'XXIV', 'XXV', 'XXVI']
MONTH = {8: 'AUGUSTI', 9: 'SEPTEMBRIS', 10: 'OCTOBRIS', 11: 'NOVEMBRIS'}
FER = ['FERIA SECUNDA', 'FERIA TERTIA', 'FERIA QUARTA', 'FERIA QUINTA', 'FERIA SEXTA', 'SABBATO']   # Monday .. Saturday

# ------------------------------------------------------------------ the rules, as printed (page, pdf), each read on the image
R = {
    'model_sun': ('p. 747, pdf 827', 'In Dominicis per Annum dicitur Officium, ut in I Dominica post Oct. Epiphaniæ pag. 385 ordinatum est.'),
    'model_fer': ('p. 749, pdf 829', 'In Feriis per Annum dicitur Officium sicut I Dominica post Octavam Epiphaniæ pag. 385. et ejus hebdomada pag. 398 ordinatum est.'),
    'fer_oratio': ('p. 749, pdf 829', 'In Officio feriali per Annum, excepto Sabbato ad Vesperas, dicitur ad Laudes, Tertiam, Sextam, Nonam et Vesperas Oratio Dominicæ præcedentis, nisi in casibus a Rubr. gen. § VI, num. 2 exceptis.'),
    'first_sunday': ('§ V, pp. [18]-[19], pdf 38-39', 'Dominica illa, quæ incidit in Kalendas mensis, vel quæ propinquior est ipsis Kalendis, seu præcedat, seu subsequatur, ipsa erit Dominica prima mensis. Unde si Kalendæ fuerint in secunda, vel tertia, vel quarta Feria, tunc præcedens Dominica erit prima mensis, et inchoabitur Historia. Si in quinta, vel sexta Feria, vel Sabbato Kalendæ fuerint, tunc sequens Dominica erit prima mensis, in qua et dominicalis Historia inchoabitur.'),
    'advent': ('p. xij, pdf 16', 'Adventus Domini celebratur semper die Dominico, qui propinquior est festo S. Andreæ Apostoli, nempe a die 27 Novembris inclusive, usque ad diem 3 Decembris inclusive'),
    'hist_trin': ('p. 748, pdf 828', 'Hæc Historia. R. R. scilicet Deus ómnium, etc. legi debet in hac Dominica, et in sequentibus usque ad Dominicam primam Augusti exclusive, quando de Dominica agitur.'),
    'hist_ix': ('p. 749, pdf 829', 'In sequentibus omnibus aliis Dominicis, quando de Dominica agitur, postquam Historia dominicalis fuerit semel lecta, loco ix. Responsorii dicatur sequens.'),
    'noct_where': ('p. 755, pdf 835', 'Lectiones de Apostolo pro secundo Nocturno, Homiliæ pro tertio Nocturno, Antiphonæ ad Benedictus, Orationes, Antiphonæ ad Magnificat dicendæ, tam in hac Dominica quam successive in omnibus aliis Dominicis post Octavam Trinitatis, ponuntur inferius ad calcem Hebdomadæ quintæ Novembris.'),
    'fer_rr': ('p. 755, pdf 835', 'RR. præcedentis Hebdomadæ dicuntur ad Lectiones S. Scripturæ currentis usque ad Adventum, sive de Feria, sive de Sancto agatur.'),
    'hist_aug': ('p. 789, pdf 869', 'Hæc Historia In princípio, legatur hodie, et in aliis sequentibus Dominicis, quando de eis agitur, usque ad I Dominicam Septembris.'),
    # aug_v: machine text only (not read on the image); the code does not use it: § V gives the same Sundays
    'aug_v': ('p. 806, pdf 886', 'Si Dominica sequens occurrat a die 29 ad 31 Augusti, tunc, ea cum sua hebdomada prætermissa, ponitur Dominica et hebdomada I Septembris'),
    'hist_sep1': ('p. 811, pdf 891', 'Hæc Historia Si bona, legatur in hac et in sequenti Dominica, cum de illis agitur.'),
    'hist_sep3': ('p. 820, pdf 900', 'Hæc Historia Peto Dómine, dicatur hodie et duabus Dominicis sequentibus, cum de illis agitur.'),
    'sep_four': ('p. 829, pdf 909', 'Si mensis Septembris habuerit quatuor tantum Dominicas, in hac die et duabus sequentibus legantur Lectiones De libro Esther quæ mox infra reperiuntur pro quinta Dominica, et duabus sequentibus Feriis; et sequentes de Judith omittantur.'),
    'hist_oct': ('p. 835, pdf 915', 'Hæc Historia Adapériat Dóminus, legatur hodie, et in aliis sequentibus Dominicis, quando de eis agitur, usque ad primam Dominicam Novembris exclusive.'),
    'hist_nov': ('p. 857, pdf 937', 'Hæc Historia Vidi Dóminum legatur hodie et in aliis sequentibus Dominicis, quando de eis agitur, usque ad Dominicam primam Adventus exclusive.'),
    'nov_four': ('p. 862, pdf 942', 'Si mensis Novembris quinque Dominicas habuerit, omnes Lectiones ut signatæ sunt legantur. Si vero quatuor tantum Dominicas habuerit, Lectiones sequentis Dominicæ et Hebdomadæ de Ezechiele dimittantur, et quæ pro tertia Dominica et Hebdomada notatæ sunt, in Dominica et Hebdomada secunda; et quæ pro quarta, in tertia; et quæ pro quinta, in quarta recitentur.'),
    'n_range': ('p. 919, pdf 997', 'Dominicæ post Octavam Trinitatis usque ad Adventum exclusive non possunt esse pauciores viginti una, nec plures viginti sex. Cum fuerint plures viginti duabus, tunc post vigesimam primam Dominicam resumantur quæ eo anno superfuerunt post Octavam Epiphaniæ, quoad Orationem, Lectiones secundi Nocturni, Homiliam, Antiphonam ad Benedictus et Antiphonam ad Magnificat'),
    'n_last': ('p. 919, pdf 997', 'Et ultimo loco semper ponitur quæ sequitur hic ordine vigesima secunda.'),
    'n_table': ('p. 919, pdf 997', 'Si Dominicæ post Octavam Trinitatis fuerint viginti tres, Dominica vigesima secunda post Octavam Trinitatis erit quæ est quinta post Octavam Epiphaniæ. ¶ Si fuerint viginti quatuor, Dominica vigesima secunda erit quæ est quarta post Octavam Epiphaniæ, et vigesima tertia quæ est quinta. ¶ Si fuerint viginti quinque, Dominica vigesima secunda erit quæ est tertia post Octavam Epiphaniæ; vigesima tertia quæ est quarta, et vigesima quarta quæ est quinta. ¶ Si fuerint viginti sex. Dominica vigesima secunda erit quæ est secunda post Octavam Epiphaniæ: vigesima tertia quæ est tertia; vigesima quarta quæ est quarta; et vigesima quinta quæ est quinta post Octavam Epiphaniæ.'),
    'epi_resume': ('p. 384, pdf 462', 'Si vero a Dominica I post Octavam Epiphaniæ usque ad Septuagesimam Officia quatuor residuarum Dominicarum suis diebus expleri nequeant; tunc illarum Officia eo anno omittuntur, et resumuntur quoad Orationem, Lectiones secundi Nocturni, Homiliam et Ant. ad Benedictus et Magnificat dumtaxat, post Dominicam XXI post Octavam Trinitatis usque ad ultimam exclusive'),
}
# R. ix in place of the Historia's ninth once the Historia has been read (the rubric, and the pdf page where the responsory stands)
IX_ALT = {'trin': ('p. 749, pdf 829', 829), 'aug': ('p. 791, pdf 871', 871), 'sep1': ('p. 812, pdf 892', 892),
          'sep3': ('p. 821, pdf 901', 901), 'oct': ('p. 836, pdf 916', 916), 'nov': ('p. 858, pdf 938', 938)}

# ------------------------------------------------------------------ the calendar
def easter(y):
    """Gregorian computus (anonymous algorithm); p. [iv] (pdf 14) gives the rule of the Council of Nicæa"""
    a = y % 19; b = y // 100; c = y % 100; d = b // 4; e = b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i = c // 4; k = c % 4; l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    mo = (h + l - 7 * m + 114) // 31; da = (h + l - 7 * m + 114) % 31 + 1
    return D(y, mo, da)
def sunday_on_or_before(d): return d - datetime.timedelta(days=(d.weekday() + 1) % 7)
def advent1(y):
    """R['advent']: the Sunday from 27 Nov to 3 Dec inclusive"""
    return next(D(y, 11, 27) + datetime.timedelta(days=i) for i in range(7) if (D(y, 11, 27) + datetime.timedelta(days=i)).weekday() == 6)
def first_sunday(y, m):
    """R['first_sunday']: Kalends on a Sunday: that Sunday; on Feria ij, iij, iv (Mon-Wed): the Sunday before; on Feria v, vj,
    Saturday (Thu-Sat): the Sunday after"""
    k = D(y, m, 1); wd = k.weekday()                       # Monday 0 .. Sunday 6
    if wd == 6: return k
    if wd <= 2: return k - datetime.timedelta(days=wd + 1)
    return k + datetime.timedelta(days=6 - wd)
def trin_sundays(y):
    """the Sundays after the Octave of Trinity up to Advent exclusive (Trinity = Pentecost + 7; its Octave the next Sunday)"""
    p = easter(y) + datetime.timedelta(days=49); s = p + 3 * W; out = []
    while s < advent1(y): out.append(s); s += W
    if not 21 <= len(out) <= 26: raise SystemExit('%d: %d Sundays after the Octave of Trinity (R n_range: 21-26)' % (y, len(out)))
    return out

# ------------------------------------------------------------------ the units of the book, found by their printed headings
_U = None
def units():
    """{'trin': {k: pdf}, 8..11: {j: pdf}, 'noct': {k: pdf}, 'epi': {k: pdf}, 'adv': {w: pdf}, 'fer': {(unitkey, ferial
    heading): pdf}} from the section headings of pdf 827-1000, 462-508, 288-318"""
    global _U
    if _U: return _U
    U = {'trin': {}, 8: {}, 9: {}, 10: {}, 11: {}, 'noct': {}, 'epi': {}, 'adv': {}, 'fer': {}}
    cur = None
    B = S.blocks(827, 1000)
    for i, b in enumerate(B):
        t = b['t'].strip()
        if not b['cat'].startswith('Sect'): continue
        nxt = B[i + 1]['t'].strip() if i + 1 < len(B) else ''
        m = re.match(r'^DOMINICA ([IVX]+)(?: VEL [IVX]+)?\b\s*(.*)$', t)
        if m:
            n = ROM.index(m.group(1)); rest = m.group(2) + ' ' + nxt
            if b['pg'] >= 958:
                cur = None
                if n in U['noct']: raise SystemExit('pdf %d: Nocturn unit %d twice' % (b['pg'], n))
                U['noct'][n] = b['pg']; continue
            mo = next((k for k, v in MONTH.items() if v in rest), None)
            if mo is None and b['pg'] < 869: U['trin'][n] = b['pg']; cur = ('trin', n)
            elif mo: U[mo][n] = b['pg']; cur = (mo, n)
            else: raise SystemExit('pdf %d: unit heading %r not understood' % (b['pg'], t))
            continue
        m = re.match(r'^(FERIA (?:SECUNDA|TERTIA|QUARTA|QUINTA|SEXTA)|SABBATO)\b', t)
        if m and cur and (b['pg'] < 958 or b['pg'] == 958 and b['t'].strip() == 'SABBATO'): U['fer'].setdefault((cur, m.group(1)), b['pg'])
    for i, b in enumerate(S.blocks(462, 508)):
        m = re.match(r'^DOMINICA (I|SECUNDA|TERTIA|QUARTA|QUINTA)\b', b['t'].strip())
        if m and b['cat'].startswith('Sect'): U['epi'][['I', 'SECUNDA', 'TERTIA', 'QUARTA', 'QUINTA'].index(m.group(1)) + 1] = b['pg']
    for b in S.blocks(288, 318):
        m = re.match(r'^DOMINICA (II|III) ADVENTUS', b['t'].strip())
        if m and b['cat'].startswith('Sect'): U['adv'][ROM.index(m.group(1))] = b['pg']
    U['adv'][1] = 288                                          # "Dominica I Adventus" (running head pdf 288; the title block reads as a page head)
    want = {'trin': 9, 8: 5, 9: 5, 10: 5, 11: 5, 'noct': 22, 'epi': 5, 'adv': 3}
    for k, n in want.items():
        if sorted(U[k]) != list(range(1, n + 1)): raise SystemExit('units %s: found %s' % (k, sorted(U[k])))
    _U = U
    return U

# ------------------------------------------------------------------ locating
def _engine(y):
    r = subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), str(y)], capture_output=True, text=True, check=True, cwd=REPO)
    return {x['date']: x for x in json.loads(r.stdout)}
_E = {}
def engine(y):
    if y not in _E: _E[y] = _engine(y)
    return _E[y]
def of_sunday(d):
    """True when the Office of this Sunday is of the Sunday (the engine's rank, js/orank.js)"""
    e = engine(d.year)[d.isoformat()]
    return e['kind'] == 'temporal' and e['cls'].startswith('SUN')

def week_unit(s):
    """the week unit (Sunday s and its week) for a Sunday after the Octave of Trinity: ('trin', k) before the first Sunday of
    August; then (month, j) by the first Sunday of the month (R first_sunday, hist_aug, aug_v); with the September and
    November rules for four Sundays (R sep_four, nov_four) returned as notes"""
    y = s.year; ts = trin_sundays(y)
    if s < first_sunday(y, 8): return ('trin', ts.index(s) + 1), [], 'hist_trin'
    mo = max(m for m in (8, 9, 10, 11) if first_sunday(y, m) <= s)
    j = (s - first_sunday(y, mo)).days // 7 + 1
    nxt = first_sunday(y, mo + 1) if mo < 11 else advent1(y)
    nsun = (nxt - first_sunday(y, mo)).days // 7
    notes = []
    if mo == 8 and j > 5: raise SystemExit('%s: August Sunday %d' % (s, j))
    if mo == 9 and nsun == 4 and j == 4: notes.append(('sep_four', 'Sunday IV of September in a September of four Sundays: its lessons and those of Feria ij and iij are the Esther lessons printed for Sunday V (R sep_four)'))
    lect = j
    if mo == 11 and nsun == 4 and j >= 2:
        lect = j + 1; notes.append(('nov_four', 'November of four Sundays: the lessons of Sunday and week %s are read in week %s (R nov_four)' % (ROM[j + 1], ROM[j])))
    if mo == 11 and nsun not in (4, 5): raise SystemExit('%s: November with %d Sundays' % (s, nsun))
    hist = {8: 'hist_aug', 9: 'hist_sep1' if j <= 2 else 'hist_sep3', 10: 'hist_oct', 11: 'hist_nov'}[mo]
    return (mo, lect), notes, hist

def historia_period(s):
    """the Sundays of the Historia that s belongs to (in order) and its first unit's pdf"""
    y = s.year; U = units(); ts = trin_sundays(y)
    _, _, h = week_unit(s)
    if h == 'hist_trin': ss = [x for x in ts if x < first_sunday(y, 8)]; pdf = U['trin'][1]
    elif h == 'hist_aug': ss = [x for x in ts if first_sunday(y, 8) <= x < first_sunday(y, 9)]; pdf = U[8][1]
    elif h in ('hist_sep1', 'hist_sep3'):
        f9 = first_sunday(y, 9); allsep = [x for x in ts if f9 <= x < first_sunday(y, 10)]
        ss = allsep[:2] if h == 'hist_sep1' else allsep[2:5]; pdf = U[9][1] if h == 'hist_sep1' else U[9][3]
    elif h == 'hist_oct': ss = [x for x in ts if first_sunday(y, 10) <= x < first_sunday(y, 11)]; pdf = U[10][1]
    else: ss = [x for x in ts if first_sunday(y, 11) <= x]; pdf = U[11][1]
    return h, ss, pdf

def noct_unit(s):
    """the unit of the II and III Nocturn, the Antiphons at Benedictus and Magnificat and the Oratio (R noct_where, n_range,
    n_table, n_last, epi_resume): ('noct', k) or ('epi', k post Oct. Epiph.)"""
    ts = trin_sundays(s.year); n = len(ts); k = ts.index(s) + 1
    if k == n: return ('noct', 22), 'n_last'
    if n == 21 and k == 21: return None, 'n=21: the rule of p. 917 (pdf 995) for twenty-one Sundays: not yet read on the image'
    if k <= 21: return ('noct', k), 'noct_where'
    return ('epi', 5 - (n - 1 - k)), 'n_table'

def locate(date):
    """where the parts of the Office of a Sunday or feria per annum stand: a dict (see the module text)"""
    d = D.fromisoformat(date) if isinstance(date, str) else date
    y = d.year; U = units(); out = {'date': d.isoformat()}
    e = engine(y)[d.isoformat()]
    out['engine'] = '%s %s %s' % (e['key'], e['cls'], e['title'] or '')
    ts = trin_sundays(y)
    s = sunday_on_or_before(d)
    if ts[0] <= s < advent1(y) and d < advent1(y):
        wu, notes, hist = week_unit(s)
        out['kind'] = 'sunday' if d.weekday() == 6 else 'feria'
        out['week'] = '%s (pdf %d)' % (('Dominica %s post Oct. Trinitatis' % ROM[wu[1]]) if wu[0] == 'trin' else 'Dominica %s %s' % (ROM[wu[1]], MONTH[wu[0]].capitalize()),
                                       U[wu[0]][wu[1]])
        out['notes'] = [n for _, n in notes]
        nu, nr = noct_unit(s)
        if nu is None: out['unsettled'] = nr; return out
        out['noct'] = ('Dominica %s post Oct. Trinitatis (pdf %d)' % (ROM[nu[1]], U['noct'][nu[1]]) if nu[0] == 'noct'
                       else 'Dominica %s post Oct. Epiphaniæ (pdf %d), resumed: Oratio, II Nocturn, Homily, Ant. Benedictus/Magnificat only' % (ROM[nu[1]], U['epi'][nu[1]]))
        out['rules'] = ['model_sun' if out['kind'] == 'sunday' else 'model_fer', nr]
        if out['kind'] == 'sunday':
            h, ss, hpdf = historia_period(s)
            before = [x for x in ss if x < s and of_sunday(x)]
            out['RR'] = 'Historia of pdf %d (%s, %s)' % (hpdf, R[h][0], h) + ('' if not before else '; R. ix replaced: already read on %s (%s)' % (before[0], IX_ALT[h.replace('hist_', '')][0]))
            out['rules'] += [h] + (['hist_ix'] if before else [])
            out['lessons_I'] = 'the week unit, IN I NOCTURNO' + (' (from Sunday V of September: R sep_four)' if notes and notes[0][0] == 'sep_four' else '')
        else:
            fer = FER[d.weekday()]
            key = (wu, fer) if not (notes and notes[0][0] == 'sep_four' and d.weekday() <= 1) else ((9, 5), fer)
            pdf = U['fer'].get(key)
            if notes and notes[0][0] == 'sep_four' and d.weekday() >= 2:
                out['unsettled'] = 'September of four Sundays, %s of week IV: R sep_four names only Sunday, Feria ij and iij' % fer; return out
            if pdf is None: out['unsettled'] = 'no %s printed in the week unit' % fer; return out
            out['lessons'] = '%s of the week (pdf %d)' % (fer.title(), pdf)
            out['RR'] = 'the responsories of %s in the week after Dom. I post Oct. Trinitatis (pdf %d; R fer_rr)' % (fer.title(), U['fer'][(('trin', 1), fer)])
            out['oratio'] = 'of the preceding Sunday (R fer_oratio), from its Nocturn unit'
            out['rules'] += ['fer_rr', 'fer_oratio']
        return out
    out['kind'] = 'other'
    out['unsettled'] = 'not a Sunday or feria after the Octave of Trinity (this locator covers those first)'
    return out

def table(y):
    """every Sunday after the Octave of Trinity (impeded or not) and every feria per annum of the engine in that time"""
    E = engine(y); ts = trin_sundays(y); rows = []
    d = ts[0]
    while d < advent1(y):
        e = E[d.isoformat()]
        if d.weekday() == 6 or (e['kind'] == 'temporal' and e['cls'] in ('FER',)):
            rows.append(locate(d))
        d += datetime.timedelta(days=1)
    return rows

# ======================================================================== BUILDER (f1c, 16-17 Dec 2026): the located units fed to
# H2's Sunday model, sancti24.sunday_office() ("ut in I Dominica post Oct. Epiphaniæ pag. 385 ordinatum est", R model_sun) and its
# Hour renderers. Only the parts of the Proper change (lessons, responsories, Ant. ad Benedictus / Magnificat, Oratio); everything the
# model takes from the Psalter stays. A day this code cannot settle from the book is not built: the reason is printed.
_S24 = None
def s24():
    """sancti24 (owner H2d): B24_SANCTI = the path of the copy to use, else the sibling file"""
    global _S24
    if _S24 is None:
        import importlib.util
        p = os.environ.get('B24_SANCTI') or os.path.join(HERE, 'sancti24.py')
        spec = importlib.util.spec_from_file_location('sancti24', p); m = importlib.util.module_from_spec(spec)
        sys.modules['sancti24'] = m; spec.loader.exec_module(m); _S24 = m
        import proper24          # its list of the reader's slips stands from the first day built (else the note on a slip depended on the order of the days: 13 Sept., shuffled build of 22 Dec 2026)
    return _S24

class NotHandled(Exception): pass

_UB = None
def ublocks():
    """the blocks of each unit of pdf 827-1000 by its printed headings: ('sun', wu) the Sunday's own part of week unit wu;
    ('fer', wu, 'FERIA ...') a feria of it; ('vesp', wu) the Saturday's Vespers printed after week wu (before the next Sunday);
    ('noct', k) the Nocturn unit of Dom. k post Oct. Trinitatis"""
    global _UB
    if _UB: return _UB
    out = {}; cur = None; wu = None
    B = S.blocks(827, 1000)
    for i, b in enumerate(B):
        t = b['t'].strip(); nxt = B[i + 1]['t'].strip() if i + 1 < len(B) else ''
        if b['cat'].startswith('Sect'):
            m = re.match(r'^DOMINICA ([IVX]+)(?: VEL [IVX]+)?\b\s*(.*)$', t)
            if m:
                n = ROM.index(m.group(1)); rest = m.group(2) + ' ' + nxt
                if b['pg'] >= 958: cur = ('noct', n)
                else:
                    mo = next((k for k, v in MONTH.items() if v in rest), None)
                    wu = ('trin', n) if mo is None else (mo, n); cur = ('sun', wu)
            elif re.match(r'^ORATIONES$|^FESTA MOBILIA', t): cur = None
            elif b['pg'] < 958 and re.match(r'^SABBATO( ANTE DOMINICAM|$)', t) and (t != 'SABBATO' or nxt.startswith('ANTE DOMINICAM')): cur = ('vesp', wu)
            elif (b['pg'] < 958 or b['pg'] == 958 and t == 'SABBATO') and re.match(r'^(FERIA (SECUNDA|TERTIA|QUARTA|QUINTA|SEXTA)|SABBATO)\b', t):          # the last week's Saturday stands on p. 880 (pdf 958), above the ORATIONES
                cur = ('fer', wu, re.match(r'^(FERIA \w+|SABBATO)', t).group(1))
            elif b['pg'] < 958 and t == 'AD VESPERAS' and cur and cur[0] == 'fer' and cur[2] == 'SABBATO': cur = ('vesp', wu)
        if cur: out.setdefault(cur, []).append(b)
    _UB = out
    return out

def epi_blocks(k):
    """the Sunday part of Dominica k post Oct. Epiphaniæ (pdf 462-508), from its heading to its FERIA SECUNDA"""
    U = units(); a = U['epi'][k]
    B = S.blocks(a, a + 8)
    i = next(j for j, b in enumerate(B) if b['pg'] == a and b['cat'].startswith('Sect') and re.match(r'^DOMINICA (I|SECUNDA|TERTIA|QUARTA|QUINTA)\b', b['t']))
    j = next(j for j in range(i + 1, len(B)) if re.match(r'^FERIA SECUNDA$', B[j]['t'].strip()))
    return B[i:j]

LECT = re.compile(r'(?<![\wáéíóú])(Lectio\s+[ijvx]+)\b(\s*Cap\.?\s*[\dIVXL]+\b\.?)?')
def normalize(bl):
    """blocks in which the reader ran a lesson's heading together with its title or its text ("Incipit liber tértius Regum Lectio j
    Cap. 1", pdf 852; "Lectio v Ideo ingrédiens ...", pdf 970) split into title | "Lectio N Cap. X" | text"""
    out = []
    for b in bl:
        t = b['t'].strip(); m = LECT.search(t)
        if not m or (m.start() == 0 and m.end() == len(t)): out.append(b); continue
        pre, head, post = t[:m.start()].strip(), (m.group(1) + (m.group(2) or '')).strip(), t[m.end():].strip()
        if pre: out.append(dict(b, t=pre))
        out.append(dict(b, t=head, cat='Section-header'))
        if post: out += normalize([dict(b, t=post, cat='Text')])
    # "Lectio vij" | "Cap. -" (pdf 982, 985: the chapter on a block of its own) -> one heading
    res = []
    for b in out:
        if res and re.match(r'^Cap\.\s*\S{0,12}$', b['t'].strip()) and re.match(r'^Lectio\s+[ijvx]+$', res[-1]['t'].strip()):
            res[-1] = dict(res[-1], t=res[-1]['t'].strip() + ' ' + b['t'].strip()); continue
        res.append(b)
    return res

def split_noct(bl):
    """{'head', 'n1', 'n2', 'n3'}: the blocks under IN I / II / III NOCTURNO (a heading may share its block with other words)"""
    out = {'head': []}; cur = 'head'
    for b in bl:
        t = b['t'].strip()
        m = re.search(r'(?:^|\s)IN (I|II|III) NOCTURNO\s*(.*)$', t)
        if m and (b['cat'].startswith('Sect') or t.startswith('IN ') or 'POST OCTAVAM' in t or 'DOMINICA' in t):
            cur = 'n%d' % ['I', 'II', 'III'].index(m.group(1)) + 1 if False else 'n%d' % (['I', 'II', 'III'].index(m.group(1)) + 1)
            out[cur] = []
            if m.group(2).strip(): out[cur].append(dict(b, t=m.group(2).strip()))
            continue
        out[cur].append(b)
    return {k: normalize(v) for k, v in out.items()}

def ix_alt(h):
    """the responsory said in place of R. ix once the Historia has been read (R hist_ix and the like): the block after the rubric"""
    key = h.replace('hist_', ''); pg = IX_ALT[key][1]
    B = S.blocks(pg, pg)
    ri = next((j for j, b in enumerate(B) if b['t'].startswith('¶') and re.search(r'loco (il+ius|ix\. Responsorii)', b['t'])), None)
    if ri is None:
        # no rubric of its own on the page (pdf 938): the second R. ix printed, by the general rule R hist_ix (p. 749, pdf 829)
        r9 = [j for j, b in enumerate(B) if re.match(r'^R\.\s*ix\b', b['t'])]
        if len(r9) != 2 or not B[r9[1]]['t'].startswith('R. ix. Honor, virtus'): raise NotHandled('pdf %d: the R. ix to say in place of the ninth not found' % pg)
        grp = [B[r9[1]]]; k = r9[1] + 1
        while k < len(B) and B[k]['cat'] == 'Text' and not re.match(r'^(R\.|¶|Lectio|In |Ad )', B[k]['t']): grp.append(B[k]); k += 1
        return s24().P([s24().join_blocks(grp)], [x['pg'] for x in grp] + [829],
                       note='printed after R. ix (%s); "%s" (%s)' % (S.cite([pg], machine=False)[len('Brev. S.O.P. 1924, '):], R['hist_ix'][1], R['hist_ix'][0]))
    grp = [B[ri + 1]]
    if not grp[0]['t'].startswith('R.'): raise NotHandled('pdf %d: no R. after the rubric' % pg)
    k = ri + 2
    while k < len(B) and B[k]['cat'] == 'Text' and not re.match(r'^(R\.|¶|Lectio|In |Ad )', B[k]['t']) and not B[k]['cat'].startswith('Sect'):
        grp.append(B[k]); k += 1
    t = s24().join_blocks(grp)
    t = re.sub(r'^R\.\s*(ix\.?\s*)?', 'R. ix. ', t)
    return s24().P([t], [x['pg'] for x in grp] + [B[ri]['pg']], note='"%s" (%s)' % (B[ri]['t'].lstrip('¶ ').strip(), IX_ALT[key][0]))

# pages missing from the scan (RULES § 2: the 1909 text, marked "1924 page missing from the scan"; no code pulls it yet)
# (pp. 868-869: fix/t1909.json, 17 Dec 2026)
GAPS = [(1005, 1006, 'pp. 928-929'), (1011, 1012, 'pp. 936-937')]
def gap(bl, what):
    pgs = set(b['pg'] for b in bl)
    for a, b, pp in GAPS:
        if a in pgs and b in pgs:
            raise NotHandled('%s runs over %s, missing from the scan (pdf %d -> %d): the 1909 text is to be used, marked "1924 page missing from the scan" (RULES § 2); no code pulls the 1909 text yet' % (what, pp, a, b))

HOMR = ('§ VII.1-4 (pp. [19]-[20], pdf 38-39): "Quando vero propter aliquod impedimentum dominicalis Homilia non legitur in Dominica, semper infra hebdomadam suam in aliqua die vacante est legenda"; "semper '
        'dies minus solemnis eligatur"; "In Festis novem Lectionum erit tunc Lectio VII, VIII et IX de Homilia dominicali ... In Feriis, quæ propria Homilia careant, omnes tres Lectiones sunt de Homilia '
        'dominicali translata"; "Homilia dominicalis transferenda semper dicatur cum suis propriis Responsoriis" (rub54 no. 7, 22 Dec 2026)')
def displaced(date):
    """the impeded Sunday after the Octave of Trinity whose Homily is read on this day of its week (js/orank.js, resumed), or None"""
    d = D.fromisoformat(date) if isinstance(date, str) else date
    k = engine(d.year)[d.isoformat()].get('resumedSunday'); s = sunday_on_or_before(d)
    return s if k and trin_sundays(d.year)[0] <= s < advent1(d.year) and d.weekday() != 6 and not of_sunday(s) else None
def displaced_homily(date):
    """its Homily in three lessons with the responsories of the III Nocturn of its Historia, the ninth the Historia's own, also when "Honor, virtus" is said on the Sundays: that is said only "in
    sequentibus Dominicis, quando de Dominica agitur" (p. 749, pdf 829; p. 858, pdf 938); Ordo S.O.P. 1944, 9 Aug.: "Hom. Dom. praec. cum RR. III Noct. Dom. 1-ae Aug. (R. IX. Verbum.)", 14 Nov.:
    "(R. IX Laudabilis.)", 15 July: "(R. IX. Factum est.)" """
    s = displaced(date)
    if not s: return None
    u = sunday_units(s); n = 'Dominica %s post Octavam Trinitatis; ' % ROM[trin_sundays(s.year).index(s) + 1] + HOMR
    return [noted(u['L'][k], n if k == 7 else None) for k in (7, 8, 9)], {7: u['RR'][7], 8: u['RR'][8], 9: u['ix_own']}
def historia_read(x):
    """has the ninth responsory of the Historia been said in the week of the Sunday x? On the Sunday itself, unless it is within the octave of Corpus Christi or of the Sacred Heart, whose
    responsories it has (13 June 2027: "Factum est", Ordo 1944, 25 June; part54c A11); or with its Homily on a day of the week: "Hoc R. ix. Laudábilis pópulus, semel lecto, loco illius in
    sequentibus Dominicis dicatur" (p. 858, pdf 938; the like p. 836, pdf 916; both read on the page images 22 Dec 2026): Ordo 1944, 30 Oct. and 5 Nov., 3 and 8 Oct."""
    e = engine(x.year)[x.isoformat()]
    if of_sunday(x): return not any(m.get('kind') == 'octave' and re.search(r'Corp|Cor(d|$| )', str(m.get('title'))) for m in e['laudes']['memoriae'])
    return any(displaced(x + datetime.timedelta(days=j)) for j in range(1, 7))

def sunday_units(d):
    """the located pieces of a Sunday after the Octave of Trinity: lessons j-ix, RR j-ix, Bened., Magn., Oratio (pieces), notes"""
    T = s24(); U = units(); UB = ublocks()
    y = d.year; ts = trin_sundays(y)
    wu, notes, hist = week_unit(d)
    nu, nr = noct_unit(d)
    if nu is None: raise NotHandled(nr)
    # I Nocturn: the week unit (Sunday IV of a September of four Sundays: the Esther lessons printed for Sunday V, R sep_four)
    lu = ((9, 5) if notes and notes[0][0] == 'sep_four' else wu)
    sp = split_noct(UB[('sun', lu)])
    if 'n1' not in sp: raise NotHandled('week unit %s: IN I NOCTURNO not found' % (lu,))
    gap(sp['n1'], 'the I Nocturn of %s' % (lu,))
    L1 = T.nlessons(sp['n1'], 1)
    # RR: the Historia (its first Sunday's unit), R. ix replaced once read
    h, ss, hpdf = historia_period(d)
    first = next(k for k, v in U.items() if isinstance(v, dict) and k in ('trin', 8, 9, 10, 11) and hpdf in v.values())
    fu = (first, next(n for n, p in U[first].items() if p == hpdf))
    hp = split_noct(UB[('sun', fu)])
    RR = {}
    for n, nk in enumerate(('n1', 'n2', 'n3')):
        R_ = T.nresps(hp.get(nk, []), 3 * n + 1)
        for j in range(3):
            if 3 * n + j + 1 not in R_: raise NotHandled('Historia pdf %d: R. %d not found' % (hpdf, 3 * n + j + 1))
            RR[3 * n + j + 1] = R_[3 * n + j + 1]
    before = [x for x in ss if x < d and historia_read(x)]
    ix_own = RR[9]
    if before: RR[9] = ix_alt(h)
    hnote = '%s (%s)' % (R[h][1], R[h][0])
    for k in RR: RR[k] = dict(RR[k], note='; '.join(x for x in (RR[k].get('note'), 'the Historia: "%s"' % hnote if k == 1 else None) if x) or None)
    # II and III Nocturn, Ant. ad Benedictus and Magnificat, Oratio
    if nu[0] == 'noct':
        nb = UB[('noct', nu[1])]; why = '%s (%s)' % (R['noct_where'][1], R['noct_where'][0])
    else:
        nb = epi_blocks(nu[1]); why = '%s (%s); %s (%s)' % (R['n_table'][1][:200] + '...', R['n_table'][0], R['epi_resume'][1], R['epi_resume'][0])
    np_ = split_noct(nb)
    if 'n2' not in np_ or 'n3' not in np_: raise NotHandled('Nocturn unit %s: II/III Nocturn not found' % (nu,))
    gap(np_['n2'] + np_['n3'], 'the II/III Nocturn of %s' % (nu,))
    L2 = T.nlessons(np_['n2'], 4); L3 = T.nlessons(np_['n3'], 7)
    tail = np_['n3']
    bened = T.piece_after(tail, r'^Ad Benedictus')
    magn = T.piece_after(tail, r'^Ad Magnificat')
    ora = T.piece_oratio(np_['head'] + tail)
    if not (bened and magn and ora): raise NotHandled('Nocturn unit %s: Bened. %s, Magn. %s, Oratio %s' % (nu, bool(bened), bool(magn), bool(ora)))
    L = {1: L1[0], 2: L1[1], 3: L1[2], 4: L2[0], 5: L2[1], 6: L2[2], 7: L3[0], 8: L3[1], 9: L3[2]}
    return dict(L=L, RR=RR, bened=bened, magn=magn, oratio=ora, why=why, notes=[n for _, n in notes], wu=wu, nu=nu, hist=h, ix=bool(before), ix_own=ix_own)

MODEL_SUN = '"%s" (%s)' % (R['model_sun'][1], R['model_sun'][0])
def noted(p, note): return dict(p, note='; '.join(x for x in (p.get('note'), note) if x))

def sunday_day(date, e):
    """the Office of a Sunday after the Octave of Trinity: H2's Sunday model (sancti24.sunday_office 'Epi2') with the Proper parts
    replaced by the located units"""
    T = s24(); A = T.A
    d = D.fromisoformat(date)
    u = sunday_units(d)
    A._used.clear()
    O = T.sunday_office(date, e, 'Epi2')
    O['lessons'] = u['L']; O['resp'] = u['RR']
    for k in (4, 7): O['lessons'][k] = noted(O['lessons'][k], u['why'] if k == 4 else None)
    O['bened'] = noted(u['bened'], None); O['oratio'] = u['oratio']
    O['inv_rows'] = (O['inv_rows'][0], O['inv_rows'][1] + [827], MODEL_SUN + '; ' + O['inv_rows'][2])
    O['pretiosa'] = None                       # the Breviary prints the Sunday's Gospel only begun ("Et réliqua"): p. 21's text, see below
    # Vespers: of the Sunday (the model's, from the chapter, with this Sunday's Ant. and Oratio) or of the following Office
    ve = e['vesperae']
    if ve['of'] == 'cur':
        VO = T.vo_sun('Epi2')
        VO['magn'] = u['magn']; VO['oratio'] = u['oratio']; VO['ps_note'] = MODEL_SUN + '; ' + VO['ps_note']
        VESP = ('sun', VO, T.mem_list(ve['memoriae'], date, 'vesp'))
    else:
        VESP = T.vesp_of(date, e)
    T.TITLE[e['key']] = 'Dominica %s post Octavam Trinitatis' % ROM[trin_sundays(d.year).index(d) + 1]
    day = T.build(date, e, O, VESP)
    day = T.finish(day, date, e, O)
    pretiosa_note(day, u)
    if e.get('athanasian'): athanasian(day)
    for k, l in u['L'].items():
        if '<r>Cap. -</r>' in l['l']:
            seen = 982 in l['pg']
            day.question('Matutinum', 'Lectio %s' % T.ROMN[k], 'The book prints "Cap. -" before the lesson (the chapter\'s number not printed), %s%s. Kept as printed (RULES § 2).' % (
                S.cite(l['pg'][:1], machine=False)[len('Brev. S.O.P. 1924, '):], ', seen on the page image (f1c, 17 Dec 2026)' if seen else ' (machine reading)'), S.cite(l['pg'][:1], machine=not seen))
    for n in u['notes']: day.question('Matutinum', 'Lectiones', n, 'Brev. S.O.P. 1924, %s' % (R['sep_four'][0] if 'sep_four' in n else R['nov_four'][0]), status='settled', ruling='the book (rule quoted)')
    T.en_final(day)
    return day

def pretiosa_note(day, u):
    """the Pretiosa's Gospel: the Sunday's Gospel is printed only begun (III Nocturn, "Et réliqua"), so pretiosa() gives the text the
    book prints for this case, p. 21 (pdf 99); its note (written for feasts) is restated for the Sunday"""
    old = '"semper legatur de Evangelio festi" (p. 395, pdf 473); the Gospel of the feast is not printed in the Breviary, so the text the book gives for this case, p. 21 (pdf 99)'
    g = u['L'][7]
    new = ('"De Evangelio occurrente legendum est omnibus diebus Dominicis" (p. 395, pdf 473); the Breviary prints this Sunday\'s Gospel only '
           'begun, at lesson vij (%s: "... Et réliqua"), so the text the book gives for this case, p. 21 (pdf 99): "Fratres qui extra Chorum aut '
           'Capitulum sunt, si Evangelium proprium in promptu non habuerint, dicant: Secúndum Joánnem ..."' % S.cite(g['pg'][:1], machine=False))
    n = 0
    for k, v in list(day.k.items()):
        if old in v: day.k[k] = v.replace(old, new); n += 1
    if n != 1: raise NotHandled('Pretiosa: the Gospel note found %d times' % n)

# the reader's slips in the Quicúmque, seen on the page images (pp. 28-29, pdf 106-107, 300 dpi crops; f1c 17 Dec 2026)
QUIC_EYE = [('tres omnípoténtes', 'tres omnipoténtes'), ('non tres Patres: * unus Fílius', 'non tres Patres: † unus Fílius'),
            ('prius aut postérius, * nihil', 'prius aut postérius, † nihil'), ('conversióne divinitáti in', 'conversióne divinitátis in'),
            ('assumptióne humanitáti in', 'assumptióne humanitátis in'), ('salúte nostra: * descéndit ad inferos', 'salúte nostra: † descéndit ad ínferos'),
            ('ad cælos, * sedet', 'ad cælos, † sedet')]
def athanasian(day):
    """the Symbolum Quicúmque at Sunday Prime after the psalms, before the antiphon (pp. 28-30, pdf 106-108)"""
    T = s24(); A = T.A
    bl = S.blocks(106, 108)
    i = next(j for j, b in enumerate(bl) if b['t'].startswith('Sequens Symbolum dicitur'))
    h = next(j for j, b in enumerate(bl) if b['t'] == 'Symbolum Athanasianum')
    g = next(j for j in range(h, len(bl)) if bl[j]['t'] == 'Glória Patri.')
    x = next(j for j in range(g, len(bl)) if bl[j]['t'].startswith('Expleto Symbolo'))
    om = next(j for j, b in enumerate(bl) if b['t'].startswith('Si Athanasianum Symbolum omittatur'))
    vv = [b['t'] for b in bl[h + 1:g]]
    for j in range(len(vv) - 1, 0, -1):                     # a verse broken over two blocks: "... confiteámur, *" | "quia Dóminus ..."
        if vv[j - 1].endswith('*') or not re.search(r'[.:;,!?]$', vv[j - 1]): vv[j - 1] = vv[j - 1] + ' ' + vv[j]; del vv[j]
    fx = []
    for a, b_ in QUIC_EYE:
        n = sum(v.count(a) for v in vv)
        if n != 1: raise NotHandled('Quicúmque: %r found %d times' % (a, n))
        vv = [v.replace(a, b_) for v in vv]; fx.append('%s → %s' % (a, b_))
    la = '<h>Symbolum Athanasianum</h>\n<n>%s</n>\n' % bl[i]['t'] + '\n'.join(vv) + '\n' + 'Glória Patri.' + '\n<n>%s</n>' % bl[x]['t']
    H = 'Prima'
    rows = day.h[H]
    # the psalm row that ends with the antiphon: the Symbol goes before that antiphon (split the row)
    pi = [k for k, (li, ei) in enumerate(rows) if re.search(r'\n<r>Ant\.</r> [^\n]*$', day.b[li]) and '<r>Psalmus 118' in day.b[li]]
    if len(pi) != 1: raise NotHandled('Prime: the closing antiphon found %d times' % len(pi))
    k = pi[0]; li, ei = rows[k]
    la0 = day.b[li]; m = re.search(r'\n(<r>Ant\.</r> [^\n]*)$', la0)
    if not m: raise NotHandled('Prime: the antiphon does not end the row')
    en0 = day.b[ei]; me = re.search(r'\n([^\n]*)$', en0)
    cite0 = day.k.get(li, '')
    before = len(rows)
    T.add(day, H, la0[:m.start()], [], note=None, en=en0[:me.start()])
    T.add(day, H, la, [b['pg'] for b in bl[i:i + 1] + bl[h:g + 1] + bl[x:x + 1]], en=A.EN_PREP,
          note='"%s" (p. 28, pdf 106); "%s" (p. 28, pdf 106); the engine: Quicúmque today (§ XXXIX.1); the reader\'s slips corrected on the page images (pp. 28-29, pdf 106-107, f1c 17 Dec 2026; the flex printed as a sign, given as †): %s' % (bl[i]['t'], bl[om]['t'], '; '.join(fx)))
    T.add(day, H, m.group(1), [], note=None, en=me.group(1))
    new = rows[before:]; del rows[before:]
    # the first new row keeps the old row's citation
    day.k[new[0][0]] = cite0; day.k.pop(new[2][0], None)
    p108 = S.cite([108], machine=True)
    day.k[new[2][0]] = p108
    rows[k:k + 1] = new
    del day.b[li]; del day.b[ei]; day.k.pop(li, None)

# ------------------------------------------------------------------ the ferias after the Octave of Trinity (R model_fer: "sicut I
# Dominica post Octavam Epiphaniæ pag. 385. et ejus hebdomada pag. 398", pdf 476-479: Matins, Lauds I, Hours and Vespers from the
# Psalter's feria; the three lessons of the week; the RR of the week after Dom. I post Oct. Trin. (R fer_rr); the Sunday's Oratio)
def fer_rr(d):
    """the three RR of the feria (R fer_rr: those of the week after Dom. I post Oct. Trinitatis, by weekday)"""
    T = s24(); fer = FER[d.weekday()]
    bl = normalize(ublocks()[(('trin', 1), fer)] if (('trin', 1), fer) in ublocks() else ublocks()[('fer', ('trin', 1), fer)])
    R_ = T.nresps(bl, 1)
    if sorted(R_) != [1, 2, 3]: raise NotHandled('the RR of %s after Dom. I post Oct. Trin.: %s' % (fer, sorted(R_)))
    return [dict(R_[k], note='"%s" (%s)' % (R['fer_rr'][1], R['fer_rr'][0]) if k == 1 else None) for k in (1, 2, 3)]

def fer_lessons(d, wu):
    T = s24(); fer = FER[d.weekday()]
    k = ('fer', wu, fer)
    if k not in ublocks(): raise NotHandled('no %s printed in the week unit %s' % (fer, wu))
    bl = normalize(ublocks()[k])
    gap(bl, '%s of %s' % (fer, wu))
    return T.nlessons(bl, 1)

# the vigils kept as ferias: "Officium fit de Feria, ut in Psalterio, præter Lectiones quæ dicuntur ut infra, cum Responsoriis tamen de Feria ... Ad Nocturnum vero in Feria
# iv tres ultimæ Antiphonæ cum suis Psalmis et ad Laudes in qualibet Feria Antiphonæ omnes et Psalmi sumuntur de 2 loco; ad Primam additur quartus Psalmus, ut in Psalterio
# notatur; dimittuntur prostrationes et Preces feriales in Nona" (S. Joannis Baptistæ, p. 1347, pdf 1423; the Assumption, p. 1509, pdf 1585); (first page, last page, heading, end, title)
VIG = {'06-23': (1423, 1425, r'^IN VIGILIA S\. JOANNIS', r'^Die 24 Junii', 'In Vigilia S. Joannis Baptistæ'), '08-14': (1585, 1586, r'^Die 14 Augusti IN VIGILIA', r'^In Laudibus Memoria', 'In Vigilia Assumptionis B. M. V.'),
       '11-28': (1035, 1036, r'^Die 29 Novembris', r'^In Laudibus Memoria', 'In Vigilia S. Andreæ Apostoli')}          # (24 Dec 2026) anticipated on the Saturday when the 29th is the first Sunday of Advent (2026): p. 961-962, read on the page image
def vigil(date):
    T = s24(); a, b, st, en, tt = VIG[date[5:]]
    bl = T.seg(a, b, st, en); r = next(x for x in bl if x['t'].startswith('Ad Nocturnum vero in Feria'))
    # "IN NOCTURNO" and the title of the Gospel under it read as one heading (p. 1509, pdf 1585, seen on the page image 22 Dec 2026): 14 Aug. had lost the title
    bl = [y for x in bl for y in ([dict(x, t='IN NOCTURNO'), dict(x, t=x['t'][12:])] if x['t'].startswith('IN NOCTURNO Léctio sancti Evang') else [x])]
    return T.nlessons(bl, 1), r, tt
def feria_day(date, e):
    """the Office of a feria per annum after the Octave of Trinity (adapted from H2's sancti24.feria_sept, the Septuagesima feria)"""
    T = s24(); A = T.A; SEC = T.SEC; P = T.P; add = T.add
    d = D.fromisoformat(date); f = T.wd(date); day = A.Day(date, e)
    s = sunday_on_or_before(d)
    if not (trin_sundays(d.year)[0] <= s < advent1(d.year)): raise NotHandled('not a feria after the Octave of Trinity')
    wu, notes, hist = week_unit(s)
    if notes and notes[0][0] == 'sep_four': raise NotHandled('September of four Sundays: R sep_four (p. 829, pdf 909) for the ferias of week IV not handled yet')
    if notes and notes[0][0] == 'nov_four': wu = (11, wu[1])                 # week_unit already gives the unit to read (R nov_four)
    vg = vigil(date) if e['cls'] == 'VIG' else None
    L = vg[0] if vg else fer_lessons(d, wu); RR = fer_rr(d)
    dh = None if vg else displaced_homily(date)
    if dh: L = dh[0]; RR = [dh[1][k] for k in (7, 8, 9)]
    vn = '"%s" (%s)' % (vg[1]['t'], T.cite([vg[1]['pg']], False)) if vg else None
    su = sunday_units(s)                                                     # the preceding Sunday's Oratio (R fer_oratio)
    col = dict(su['oratio'], note='; '.join(x for x in (su['oratio'].get('note'), 'the Oratio of the preceding Sunday: "%s" (%s)' % (R['fer_oratio'][1], R['fer_oratio'][0])) if x))
    # Matins
    H = 'Matutinum'
    T.opening(day, H, e, matins=True)
    M = SEC[(f, 'mat')]
    inv = A.first(M, r'^Invitatorium'); ir = A.first(M, r'^¶ Prædictum Invitatorium')
    if 'ab Octava Trinitatis' not in ir['t']: raise NotHandled('%s: the Invitatory rubric does not name the time after Trinity' % f)
    T.invitatory(day, P([inv['t']], [inv['pg']], note='"%s" (%s)' % (ir['t'].lstrip('¶ '), T.cite([ir['pg']], False))), None)
    hb = A.blocks_between(SEC[('f2', 'mat')], r'^AB OCTAVA EPIPHANIÆ AD QUADRAGESIMAM ET AB OCTAVA TRINITATIS AD ADVENTUM', r'^A DOMINICA I QUADRAGESIMÆ')
    hy = hb[2] if len(hb) > 2 and hb[1]['t'] == 'Hymnus' else None
    if hy is None or not hy['t'].startswith('Nocte surgéntes'): raise NotHandled('%s: the hymn of Matins not found' % date)
    hl = T.restanza([re.sub(r'\s*A DOMINICA I QUADRAGESIMÆ.*$', '', hy['t'])], ['Nocte surgéntes', 'Ut pio Regi', 'Præstet hoc nobis'])
    om = A.first(M, r'^Omnia ut in Feria II') if f != 'f2' else None
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), [hb[0]['pg'], hy['pg']] + ([om['pg']] if om else []),
        note='"Expleto Psalmo, dicitur Hymnus pro Tempore" (p. 56, pdf 134): "%s" (%s)%s' % (hb[0]['t'].rstrip(':'), T.cite([hb[0]['pg']], False), ('; "%s" (%s)' % (om['t'], T.cite([om['pg']], False))) if om else ''))
    A._used.clear()
    noct = T.feria_noct(f, 2 if vg and f == 'f4' else 1)
    rule = A.first(SEC[('f2', 'mat')], r'^In Officio autem trium Lectionum')
    n = 0
    for nn, (pss, V) in enumerate(noct):
        for k, a, apg in pss:
            la, en, pg, r = A.psalm_rows(k, a, apg)
            add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=('<h>Psalms</h>\n' if n == 0 else '') + en,
                note=('§ XII.7 (p. [23]): "Psalmi ad Matutinum ... sine interruptione dicuntur cum suis novem Antiphonis, extra Tempus Paschale, usque ad tertium Versum inclusive, omissis Versibus primo et secundo"' if n == 0 else None))
            n += 1
        if nn == 2: T.v_add(day, H, T.noted(V, '"%s" (%s)' % (rule['t'][:120] + '...', T.cite([rule['pg']], False))))
    if n != 9: raise NotHandled('%s: %d psalms at Matins' % (date, n))
    A.pater_ante_lectionem(day, H)
    b6, seven, b89 = T.bened9()
    nn = {'f2': 0, 'f5': 0, 'f3': 1, 'f6': 1, 'f4': 2, 'sab': 2}[f]
    hom = any(re.match(r'^(<r>(Homil|Léctio sancti Evang)|In illo témpore)', l) for l in L[0]['l'])
    br = A.first(S.blocks(468, 468), r'^¶ Hæc Benedictio et octo sequentes')
    for j in range(3):
        if hom or nn == 2: bt, bp = (seven[hom] if j == 0 else b89[j - 1])
        else: bt, bp = b6[3 * nn + j]
        add(day, H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if j else '') + '%s\n<r>℟.</r> Amen.' % bt, [bp, br['pg']] + ([468] if j else []),
            note='p. 390 (pdf 468): "Quando autem dicuntur tantum tres Lectiones tunc etiam dicendæ sunt tantum tres Benedictiones juxta ordinem Nocturnorum. Tres namque primæ dicentur Feria ij et Feria v, tres secundæ Feria iij ..."' + ('; "Jube domne benedícere omnibus semper præmittitur Benedictionibus" (p. 390)' if j else ''))
        lines, tnote = T.lesson_text(L[j])
        add(day, H, '<h>Lectio %s</h>\n' % T.ROMN[j + 1] + '\n'.join(lines), L[j]['pg'], note='; '.join(x for x in (L[j].get('note'), tnote, ('the lessons of the week: %s' % S.cite(L[j]['pg'][:1], machine=False)[len('Brev. S.O.P. 1924, '):]) if j == 0 else None) if x) or None)
        add(day, H, '<h>Responsorium %s</h>\n' % T.ROMN[j + 1] + '\n'.join(A.resp_lines(RR[j]['l'][0])), RR[j]['pg'], note=RR[j].get('note'))
    # Lauds (Lauds I: p. 65, pdf 143)
    H = 'Laudes'
    va = T.fer_seg((f, 'vante'), r'^AB OCTAVA EPIPHANIÆ AD QUADRAGESIMAM ET AB OCTAVA TRINITATIS AD ADVENTUM', r'^IN QUADRAGESIMA')
    vb = A.first(va, r'^Ante Laudes')
    vt = va[va.index(vb):]                       # the versicle may run over the page (pdf 196-197)
    if len(vt) > 2 or not re.search(r'\sR\. ', ' '.join(x['t'] for x in vt)): raise NotHandled('%s: the versicle before Lauds not read' % f)
    add(day, H, '<h>Versus ante Laudes</h>\n' + '\n'.join(T.vlines(re.sub(r'^Ante Laudes\.?\s*', '', ' '.join(x['t'] for x in vt)))), [va[0]['pg']] + [x['pg'] for x in vt], note='"%s" (%s)' % (va[0]['t'].rstrip(':'), T.cite([va[0]['pg']], False)))
    T.opening(day, H, e)
    L1 = SEC[(f, 'laud2' if vg else 'laud1')]
    r1 = vg[1] if vg else A.first(L1, r'^In Feriis per Annum,? extra Hebdomadas Septuagesimæ')          # (Friday, p. 162, pdf 240, without the comma)
    if r1 is None: raise NotHandled('%s: the rubric of Lauds I not found' % f)
    A._used.clear()
    lp = A.section_psalms(L1, 'pa'); ants = T.pa_ants(L1)
    if len(lp) != 5 or len(ants) != 5: raise NotHandled('%s Lauds I: %d psalms %d antiphons' % (date, len(lp), len(ants)))
    for n, ((k, _, _), a) in enumerate(zip(lp, ants)):
        la, en, pg, r = A.psalm_rows(k, a['l'][0], None)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg + a['pg'] + ([r1['pg']] if n == 0 else []), en=('<h>Psalms</h>\n' if n == 0 else '') + en,
            note='; '.join(x for x in (('%s: "%s" (%s)' % ('Lauds of the second place' if vg else 'Lauds I', r1['t'], T.cite([r1['pg']], False))) if n == 0 else None, a.get('note')) if x) or None)
    L2 = T.fer_seg(('f2', 'laud2'), r'^AB OCTAVA EPIPHANIÆ AD SEPTUAGESIMAM ET AB OCTAVA TRINITATIS AD ADVENTUM', r'^A SEPTUAG')
    nt_ = '"%s" (%s)' % (L2[0]['t'].rstrip(':'), T.cite([L2[0]['pg']], False))
    if f != 'f2':
        lr = A.first(SEC[(f, 'laud2')], r'^Capitulum(,| et) Hymnus')
        nt_ = '"%s" (%s); ' % (lr['t'], T.cite([lr['pg']], False)) + nt_
    T.cap_add(day, H, T.noted(T.cap_of(L2), nt_))
    hy = A.first(L2, r'^Ecce jam noctis')
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(T.restanza([hy['t']], T.HYST['Ecce jam noctis'])), [hy['pg']], note=nt_)
    T.v_add(day, H, P([A.first(L2, r'^V\. In matutínis')['t']], [L2[0]['pg']], note=nt_))
    LB = SEC[(f, 'laud2')]
    hi = next(k for k, b in enumerate(LB) if re.match(r'^AB OCTAVA EPIPHANIÆ AD (SEPTUAGESIMAM|QUADRAGESIMAM)\s*:?\s*ET AB OCTAVA TRINITATIS', b['t']))
    bi = next(k for k in range(hi, len(LB)) if LB[k]['t'].startswith('Ant. '))
    T.cant_add(day, H, 'B', P([LB[bi]['t']], [LB[hi]['pg'], LB[bi]['pg']], note='"%s" (%s)' % (LB[hi]['t'], T.cite([LB[hi]['pg']], False))))
    if e['preces']['laudes']:
        pr = A.blocks_between(SEC[('f2', 'laud2')], r'^MODUS DICENDI PRECES IN LAUDIBUS', r'^AB OCTAVA PASCH')
        pl_, pp = A.lines_of(pr[1:])
        add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if not l.startswith('Kyrie') else l for l in pl_), pp, note='Preces by the engine (§ XLII, pp. [47]-[48])')
    T.oratio_add(day, H, {'oratio': col})
    for m in T.mem_list(e['laudes']['memoriae'], date, 'laud'): T.memoria_add(day, H, m)
    A.conclusion(day, H)
    # Prime
    H = 'Prima'
    T.opening(day, H, e)
    Pq = SEC[(f, 'prim')]
    hy = A.blocks_between(Pq, r'^(AD PRIMAM )?Hymnus$', r'^Psalm|^P\w*lmus')
    hl, hp = A.lines_of(hy[1:])
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    A._used.clear()
    pss = [k for k, _, _ in A.section_psalms(Pq, 'pa')]
    an = A.first(Pq, r'^Per Annum\W*\s*Ant')
    a = A.ant_text(an['t'])
    if len(pss) != 3: raise NotHandled('%s Prime: psalms %s' % (date, pss))
    if vg:          # "ad Primam additur quartus Psalmus, ut in Psalterio notatur"
        note4 = A.first(Pq, r'Quando ad Laudes dictus fuerit Psalmus 50'); fourth = T.ps_keys(int(re.search(r'subjungitur Psalmus (\d+)', note4['t']).group(1)))
        if len(fourth) != 1: raise NotHandled('%s Prime: the fourth psalm' % date)
        for n, k in enumerate(pss + list(fourth)):
            la, en, pg, r = A.psalm_rows(k)
            if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % a + la, '<h>Psalms</h>\n' + A.english('<r>Ant.</r> ' + a)[0] + '\n' + en
            if n == 3: la = '<n>%s</n>\n' % note4['t'].lstrip('¶ ') + la; en = '<n>%s</n>\n' % A.EN_PREP + en; pg = pg + [note4['pg']]
            if n == 3: la += '\n<r>Ant.</r> ' + a; en += '\n' + A.english('<r>Ant.</r> ' + a)[0]
            add(day, H, la, pg + [an['pg']], en=en, note=vn if n == 3 else None)
    else: T.group_psalms(day, H, pss, a, an['pg'])           # Lauds I: no fourth psalm (that is said "Quando ad Laudes dictus fuerit Psalmus 50")
    D_ = SEC[('dom', 'prim')]
    cap = A.first(D_, r'^Capitulum Zach'); capt = D_[D_.index(cap) + 1]
    rub = A.first(D_, r'^¶ Ferialibus vero diebus')
    T.cap_add(day, H, P(['<r>%s</r>' % re.sub(r'^Capitulum\s*', '', cap['t']), re.sub(r'\s*R\. Deo grátias\.$', '', capt['t'])], [cap['pg'], capt['pg'], rub['pg']], note='"%s" (%s)' % (rub['t'].lstrip('¶ '), T.cite([rub['pg']], False))))
    rr = A.first(D_, r'^R\. Jesu Christe Fili Dei vivi')
    add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(rr['t'])), [rr['pg']])
    vx = A.first(D_, r'^V\. Exsúrge')
    add(day, H, '\n'.join(A.vr(vx['t'])), [vx['pg']])
    if e['preces']['prima']:
        pr = A.blocks_between(D_, r'^MODUS DICENDI PRECES AD PRIMAM', r'^¶ Si dictum fuerit')
        pl_, pp = A.lines_of(pr[1:])
        add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Dicto|Deinde)', l) else l for l in pl_), pp)
        day.question(H, 'Preces', 'Prime: the Preces (p. 31, pdf 109) say "Deinde Confíteor et Misereátur, ut supra": the site shows that line as printed, not the Confiteor written out again.', 'Brev. S.O.P. 1924, p. 31 (pdf 109)', status='settled', ruling='Ruling 16 Dec 2026: the Prime preces "Deinde Confíteor et Misereátur, ut supra" shown as printed')
    else: raise NotHandled('%s: a ferial Prime without Preces (engine) is not set up' % date)
    ob = A.blocks_between(D_, r'^¶ Si vero dictum fuerit Capitulum Pacem', r'^Dóminus vobíscum')
    ol, op = A.lines_of(ob[2:])
    add(day, H, '<h>Oratio</h>\nOrémus.\n' + ' '.join(ol), op + [ob[0]['pg']])
    A.conclusion(day, H, terminandi=False)
    A.pretiosa(day, H, A.lectio_regula); T.anniversary(day)
    # Terce, Sext, None
    HS = {'tert': (('f2', 'tert'), 0), 'sext': (('f2', 'sext'), 0), 'non': (('f2', 'sext'), 1)}
    for H, hk in T.HOURS:
        T.opening(day, H, e)
        hb = A.blocks_between(SEC[('dom', hk)], r'^(AD \w+ )?Hymnus$', r'(^|\s)Amen\.?$', incl_end=True)
        hl, hp = A.lines_of(hb[1:])
        hl[0] = re.sub(r'^R ector\b', 'Rector', hl[0])
        if hl[-1] == 'Amen': hl[-1] = 'Amen.'
        add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
        A._used.clear()
        hp_ = A.section_psalms(T.sec_hour(f, hk), 'pa')
        an = A.first(T.sec_hour(f, hk), r'^Per Annum\W*\s*Ant')
        T.group_psalms(day, H, [k for k, _, _ in hp_], A.ant_text(an['t']), an['pg'])
        key, nth = HS[hk]
        Q = SEC[key] + (SEC.get(('f2', 'non'), []) if key == ('f2', 'sext') else [])          # proper24, when imported, splits None off in SEC itself
        # the heading at Sext, pdf 158, reads "AB OCTAVA EPIPHANIÆ AD CINERES :" in the machine text; the page image shows
        # "AB OCTAVA EPIPHANIÆ AD CINERES: ET AB OCTAVA TRINITATIS AD ADVENTUM:" (f1c, 17 Dec 2026)
        idx = [k for k, b in enumerate(Q) if re.match(r'^AB OCTAVA EPIPHANIÆ AD CINERES\s?:\s*ET AB OCTAVA TRINITATIS AD ADVENTUM', b['t'])
               or (b['pg'] == 158 and re.match(r'^AB OCTAVA EPIPHANIÆ AD CINERES\s?:$', b['t'].strip()))]
        if len(idx) != (1 if key == ('f2', 'tert') else 2): raise NotHandled('%s: the chapters "ab Octava Trinitatis" of the Hours: %d found' % (date, len(idx)))
        seg_ = Q[idx[nth]:]
        seg_ = seg_[:next(k for k in range(1, len(seg_)) if re.match(r'^A FERIA II POST|^A DOMINICA|^AB |^IN ', seg_[k]['t']))]
        T.cap_add(day, H, T.noted(T.cap_of(seg_), '"AB OCTAVA EPIPHANIÆ AD CINERES: ET AB OCTAVA TRINITATIS AD ADVENTUM: Ferialibus diebus" (%s%s)' % (
            T.cite([seg_[0]['pg']], False), ', read on the page image' if seg_[0]['pg'] == 158 else '')))
        ri = T.find(seg_, r'^R\. ')
        rt = re.sub(r'\sV\s', ' V. ', seg_[ri]['t']); rp = [seg_[ri]['pg']]
        if ' V. ' not in rt and seg_[ri + 1]['t'].startswith('V. '): rt += ' ' + seg_[ri + 1]['t']; rp.append(seg_[ri + 1]['pg']); ri += 1
        add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(rt)), rp)
        vb = next(b for b in seg_[ri + 1:] if b['t'].startswith('V. '))
        add(day, H, '\n'.join(A.vr(vb['t'])), [vb['pg']])
        kb = A.first(seg_, r'^Kyrie')
        if e['preces']['nona' if hk == 'non' else 'horae']:
            if kb is None: raise NotHandled('%s: the Preces of %s not found' % (date, hk))
            add(day, H, '<h>Preces</h>\n' + re.sub(r'\s*Dóminus vobíscum\. Orémus\. Oratio Dominicæ\.?$', '', kb['t']), [kb['pg']])
        T.oratio_add(day, H, {'oratio': col})
        A.conclusion(day, H)
    # Vespers and Compline
    ve = e['vesperae']
    if ve['of'] == 'cur': vespers_feria(day, e, f, col, date)
    else:
        VESP = T.vesp_of(date, e)
        T.vespers_any(day, e, f, VESP)
    T.compline24(day, e, 'dom' if e['completorium']['psalms'] == 'dom' else f)
    T.en_final(day)
    return day

def feria_col(date):
    """the prayer of the ferias: the preceding Sunday's (R fer_oratio)"""
    su = sunday_units(sunday_on_or_before(D.fromisoformat(date)))
    return dict(su['oratio'], note='; '.join(x for x in (su['oratio'].get('note'), 'the Oratio of the preceding Sunday: "%s" (%s)' % (R['fer_oratio'][1], R['fer_oratio'][0])) if x))

def vespers_feria(day, e, f, col, date):
    """the feria's own Vespers: the psalms of the feria; Capitulum Dóminus dírigat, Hymnus Lucis Creátor, V. Dirigátur and the Ant.
    ad Magnificat of the Psalter "AB OCTAVA EPIPHANIÆ AD SEPTUAGESIMAM ET AB OCTAVA TRINITATIS AD ADVENTUM" (Feria II, pp. 87-88,
    pdf 165; the other ferias: "Reliqua omnia ut in Feria II ad Vesperas pag. 87 notata sunt, præter sequentem Antiphonam"); the
    Preces by the engine; the Sunday's Oratio (R fer_oratio)"""
    T = s24(); A = T.A; SEC = T.SEC; P = T.P; add = T.add
    H = 'Vespera'
    T.opening(day, H, e)
    A._used.clear()
    pss, pnote = T.vesp_feria_psalms(f)
    for n, (k, a, apg) in enumerate(pss):
        if a is None: raise NotHandled('%s Vespers: psalm %s without its antiphon' % (date, k))
        la, en, pg, r = A.psalm_rows(k, a, apg)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en), note=pnote if n == 0 else None)
    if len(pss) != 5: raise NotHandled('%s Vespers: %d psalms' % (date, len(pss)))
    sg = T.fer_seg(('f2', 'vesp'), r'^AB OCTAVA EPIPHANIÆ AD SEPTUAGESIMAM ET AB OCTAVA TRINITATIS AD ADVENTUM', r'^A SEPTUAG')
    nt_ = '"%s" (%s)' % (sg[0]['t'].rstrip(':'), T.cite([sg[0]['pg']], False))
    if f != 'f2':
        rl = A.first(SEC[(f, 'vesp')], r'^Reliqua omnia ut in Feria II ad Vesperas')
        if rl is None: raise NotHandled('%s Vespers: the reference to Feria II not found' % f)
        nt_ = '"%s" (%s); ' % (rl['t'], T.cite([rl['pg']], False)) + nt_
    cp = T.cap_of(sg)
    if cp['l'][0] == '<r>2. The 3</r>':          # p. 87 (pdf 165) prints the reference damaged, "2. Thes. 3" with broken type
        cp = dict(cp, l=['<r>2 Thess. 3</r>'] + cp['l'][1:], pg=sorted(set(cp['pg'] + [120])))
        nt_ += '; the reference printed with damaged type on p. 87 (pdf 165, "Capitulum 2. Thes· 3", seen on the page image, f1c 17 Dec 2026), given as on p. 42 (pdf 120, seen): "Capitulum 2 Thess. 3"'
    T.cap_add(day, H, T.noted(cp, nt_))
    T.hymn_add(day, H, T.noted(T.hymn_of_bl(sg), nt_.split('; the reference')[0]))
    vb = A.first(sg, r'^V\. Dirigátur')
    T.v_add(day, H, P([vb['t']], [vb['pg']], note=nt_))
    VB = SEC[(f, 'vesp')]
    hi = next(k for k, b in enumerate(VB) if re.match(r'^AB OCTAVA EPIPHANIÆ AD SEPTUAGESIMAM\s*:?\s*ET AB OCTAVA TRINITATIS', b['t']))
    mi = next(k for k in range(hi, len(VB)) if re.match(r'^(Ad Magnificat )?Ant\. ', VB[k]['t']))          # Friday: "Ad Magnificat Ant. Depósuit" in one block (pdf 256)
    T.cant_add(day, H, 'M', P([re.sub(r'^Ad Magnificat (?=Ant)', '', VB[mi]['t'])], [VB[hi]['pg'], VB[mi]['pg']], note='"%s" (%s)' % (VB[hi]['t'], T.cite([VB[hi]['pg']], False))))
    if e['preces']['vesperae']:
        V2 = SEC[('f2', 'vesp')]
        pi = next(k for k, b in enumerate(V2) if b['t'].startswith('MODUS DICENDI PRECES IN VESPERIS'))
        pb = [b for b in V2[pi + 1:pi + 8] if not b['t'].startswith('Finita Oratione')]
        pb = pb[:next(k for k, b in enumerate(pb) if b['t'].startswith('Responso Sed líbera')) + 1]
        pl_, pp = A.lines_of(pb)
        add(day, H, '<h>Preces</h>\n' + '\n'.join(l if l.startswith('Kyrie') else '<n>%s</n>' % l for l in pl_), pp, note='Preces by the engine (§ XLII, pp. [47]-[48])')
    T.oratio_add(day, H, {'oratio': col})
    for m in T.mem_list(e['vesperae']['memoriae'], date, 'vesp'): T.memoria_add(day, H, m)
    A.conclusion(day, H)

# ------------------------------------------------------------------ I Vespers of a Sunday after the Octave of Trinity (on the Saturday),
# for the Saturday's builder: "A SABBATO ANTE DOM. I POST OCTAVAM TRINITATIS AD ADVENTUM: Capitulum Benedíctus, pag. 202; R. proprium
# (si dicendum occurrerit); Hymnus O lux, et V. Vespertína orátio, pag. 202; Antiphona ad Magnificat et Oratio propriæ." (p. 205,
# pdf 283); the psalms of the Saturday (p. 200, pdf 278: "Antiphonæ cum Psalmis ... semper in Sabbato dicuntur pro I Vesperis
# Dominicæ sequentis"); the Oratio of the Sunday (p. 789, pdf 869: "In hoc Sabbato et deinceps in Sabbatis usque ad Adventum dicatur
# in Vesperis Oratio Dominicæ post Octavam Trinitatis quæ in crastinum occurrerit")
def _order():
    """the unit keys of pdf 827-957 in book order"""
    out = []; seen = set()
    for b in S.blocks(827, 957):
        for k, v in ublocks().items():
            if b in v and k not in seen: out.append(k); seen.add(k)
    return out

def sunday_v1(sat):
    """(psal, VO) for the Vespers of Saturday SAT as I Vespers of the following Sunday after the Octave of Trinity; raises NotHandled"""
    T = s24(); A = T.A; SEC = T.SEC; P = T.P
    sd = D.fromisoformat(sat) if isinstance(sat, str) else sat
    s = sd + datetime.timedelta(days=1)
    if s.weekday() != 6 or not (trin_sundays(s.year)[0] <= s < advent1(s.year)): raise NotHandled('%s: not the Saturday before a Sunday after the Octave of Trinity' % sd)
    wu, notes, hist = week_unit(s)
    # in a November of four Sundays the Vespers are those printed before the unit read ("DOMINICA III VEL II", "IV VEL III", "V VEL IV
    # NOVEMBRIS", pp. 867, 869, 874; Ordo S.O.P. 1944, 11 Nov. "ant. Qui caelorum", 18 Nov. "ant. Sustinuimus"); in a September of
    # four only lessons move (R sep_four)
    su = sunday_units(s)
    UB = ublocks()
    if wu == ('trin', 1):
        part = split_noct(UB[('sun', wu)])['head']
    else:
        order = _order(); k = order.index(('sun', wu)); pk = order[k - 1] if k else None
        if pk and pk[0] == 'vesp': part = UB[pk]
        elif pk and pk[0] == 'fer' and pk[2] == 'SABBATO':
            # the Saturday's Vespers printed after its lessons without a heading the reader took as one ("AD VESPERAS" as text, pdf 890;
            # none read, pdf 835): from the Ant. ad Magnificat after the last lesson
            fb = UB[pk]; mi = [j for j, b_ in enumerate(fb) if b_['t'].startswith('Ad Magnificat')]
            if len(mi) != 1: raise NotHandled('%s: no Vespers printed before the unit %s' % (sd, wu))
            part = fb[mi[0] - (1 if fb[mi[0] - 1]['t'].strip() == 'AD VESPERAS' else 0):]
        else: raise NotHandled('%s: no Vespers printed before the unit %s' % (sd, wu))
    rub = A.first(SEC[('sab', 'vesp')], r'^A SABBATO ANTE DOM\. I POST OCTAVAM TRINITATIS AD ADVENTUM')
    rub2 = SEC[('sab', 'vesp')][SEC[('sab', 'vesp')].index(rub) + 1]
    sg = A.blocks_between(SEC[('sab', 'vesp')], r'^A SABBATO POST OCTAVAM EPIPHANIÆ AD SABBATUM ANTE SEPTUAGESIMAM', r'^SABBATIS ANTE SEXAGESIMAM')
    nt_ = '"%s %s" (%s)' % (rub['t'], rub2['t'], T.cite([rub['pg']], False))
    vb = A.first(sg, r'^V\. Vespertína')
    VO = {'cap': T.noted(T.cap_of(sg), nt_), 'hymn': T.noted(T.hymn_of_bl(sg), nt_), 'V': P([vb['t']], [vb['pg']], note=nt_), 'names': None}
    if not VO['hymn']['l'][0].startswith('O lux beáta'): raise NotHandled('the hymn O lux not read (pdf 280)')
    r_ = [j for j, b in enumerate(part) if re.match(r'^R\. ', b['t'])]
    if r_:
        grp = [part[r_[0]]]; j = r_[0] + 1
        while j < len(part) and part[j]['cat'] == 'Text' and not re.match(r'^(Hymnus|V\. |Ad Magnificat|¶|Oratio)', part[j]['t']): grp.append(part[j]); j += 1
        rt = T.join_blocks(grp)
        rt = re.sub(r'\s*Hoc R\. hodie tantum dicatur\.$', '', rt)
        VO['resp'] = P([rt], [x['pg'] for x in grp], note='"R. proprium (si dicendum occurrerit)" (p. 205, pdf 283)')
    mg = T.piece_after(part, r'^Ad Magnificat')
    if not mg: raise NotHandled('%s: the Ant. ad Magnificat not found before the unit %s' % (sd, wu))
    VO['magn'] = T.noted(mg, nt_)
    ora = T.piece_oratio(part)
    if ora and 'diligéntibus te debona' in ora['l'][0] and 839 in ora['pg']:     # the reader's slip; pdf 839 seen on the image (f1c): "te bona"
        ora = dict(ora, l=[ora['l'][0].replace('diligéntibus te debona', 'diligéntibus te bona')])
    sq = lambda t: re.sub(r'\W', '', A.plainl(t))
    if ora and sq(ora['l'][0])[:60] != sq(su['oratio']['l'][0])[:60]: raise NotHandled('%s: the Oratio printed before the unit differs from the Sunday\'s' % sd)
    o869 = '"In hoc Sabbato et deinceps in Sabbatis usque ad Adventum dicatur in Vesperis Oratio Dominicæ post Octavam Trinitatis quæ in crastinum occurrerit" (p. 789, pdf 869)'
    VO['oratio'] = dict(su['oratio'], note='; '.join(x for x in (su['oratio'].get('note'), ('the Sunday\'s Oratio, printed also here: %s' % S.cite(ora['pg'][:1], machine=False)[len('Brev. S.O.P. 1924, '):]) if ora else o869) if x))
    psal = T.vesp_feria_psalms('sab')
    return psal, VO

def DAY(date, e):
    d = D.fromisoformat(date)
    if e['cls'] == 'VIG' and date[5:] in VIG:
        s24().TITLE[e['key']] = VIG[date[5:]][4]
        return feria_day(date, e)
    if e['kind'] == 'temporal' and e['cls'] == 'FER' and d.weekday() != 6:
        T = s24(); s = sunday_on_or_before(d)
        if not (trin_sundays(d.year)[0] <= s < advent1(d.year)): raise NotHandled('not a feria after the Octave of Trinity')
        T.TITLE[e['key']] = '%s infra Hebdomadam %s post Octavam Trinitatis' % (['Feria II', 'Feria III', 'Feria IV', 'Feria V', 'Feria VI', 'Sabbatum'][d.weekday()], ROM[trin_sundays(d.year).index(s) + 1])
        return feria_day(date, e)
    if not (e['kind'] == 'temporal' and e['cls'].startswith('SUN')): raise NotHandled('not of the Sunday (%s %s)' % (e['key'], e['cls']))
    ts = trin_sundays(d.year)
    if not (d.weekday() == 6 and ts[0] <= d < advent1(d.year)): raise NotHandled('not a Sunday after the Octave of Trinity')
    return sunday_day(date, e)

def write(day, to_data, outdir):
    """dry file in OUTDIR/dry (default this directory), and with --data the site's file (the former one kept in orig/ once)"""
    T = s24(); A = T.A; T.natalis_day(day)
    t = T.title(day.e, day.date) + ' ~ ' + day.e['rank']
    out = {'t': [t], 'tv': [t], 'h': day.h, 'b': day.b, 'k': day.k, 'src': 'b24a'}
    p = os.path.join(outdir, 'dry', day.date[:4], day.date[5:] + '.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if to_data:
        dp = os.path.join(A.DATA, day.date[:4], day.date[5:] + '.json')
        op = os.path.join(HERE, 'orig', day.date[:4], day.date[5:] + '.json')
        if os.path.exists(dp) and not os.path.exists(op):
            os.makedirs(os.path.dirname(op), exist_ok=True); A.shutil.copy(dp, op)
        A.shutil.copy(p, dp)
    return p

def build_main(argv):
    """build DATES [--data] [--out DIR]: DIR (default this directory) gets dry/, questions.json and xcheck.json"""
    T = s24(); A = T.A
    dates = [a for a in argv if re.match(r'^\d{4}-\d\d-\d\d$', a)]
    to_data = '--data' in argv
    outdir = argv[argv.index('--out') + 1] if '--out' in argv else HERE
    XC = os.path.join(outdir, 'xcheck.json'); QF = os.path.join(outdir, 'questions.json')
    if outdir != HERE:
        for f in ('xcheck.json', 'questions.json'):
            if not os.path.exists(os.path.join(outdir, f)): A.shutil.copy(os.path.join(HERE, f), os.path.join(outdir, f))
    xc = json.load(open(XC, encoding='utf-8')); qs = json.load(open(QF, encoding='utf-8'))
    E = {}; bad = 0
    for date in dates:
        y = int(date[:4])
        if y not in E: E[y] = A.engine(y)
        e = E[y][date]
        try:
            day = DAY(date, e)
            T_ = s24(); T_.compl_of_vespers(day, date, e); T_.octave_marks(day, date, e); T_.en_final(day)          # the Compline of the following feast of Our Lady, or within an octave
        except (NotHandled, SystemExit, T.NotHandled) as ex:
            print('%s NOT BUILT: %s' % (date, ex)); bad += 1; continue
        p = write(day, to_data, outdir)
        x = A.xcheck(day)
        xc = [r for r in xc if r.get('date') != date] + x
        qs = [r for r in qs if r.get('date') != date] + day.q
        print('%s %s: eye %d, machine %d, missing %d; xcheck %d; questions %d -> %s' % (date, T.title(e, date), day.n['eye'], day.n['machine'], day.n['missing'], len(x), len(day.q), p))
    json.dump(xc, open(XC, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(qs, open(QF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return bad

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'build': sys.exit(1 if build_main(a[1:]) else 0)
    if len(a) == 1 and re.match(r'^\d{4}$', a[0]):
        for r in table(int(a[0])):
            print('%s %-6s %-44s | %-45s | %s%s%s' % (r['date'], r['kind'], r.get('week', ''), (r.get('lessons') or r.get('noct', ''))[:45],
                  r.get('RR', '')[:95], ('  UNSETTLED: ' + r['unsettled']) if r.get('unsettled') else '', ('  [' + '; '.join(r['notes']) + ']') if r.get('notes') else ''))
            print('             engine: %s' % r['engine'])
    else:
        for x in a: print(json.dumps(locate(x), ensure_ascii=False, indent=1))
