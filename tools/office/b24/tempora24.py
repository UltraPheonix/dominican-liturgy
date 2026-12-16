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
       'XIX', 'XX', 'XXI', 'XXII']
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
        if m and cur and b['pg'] < 958: U['fer'].setdefault((cur, m.group(1)), b['pg'])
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

if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) == 1 and re.match(r'^\d{4}$', a[0]):
        for r in table(int(a[0])):
            print('%s %-6s %-44s | %-45s | %s%s%s' % (r['date'], r['kind'], r.get('week', ''), (r.get('lessons') or r.get('noct', ''))[:45],
                  r.get('RR', '')[:95], ('  UNSETTLED: ' + r['unsettled']) if r.get('unsettled') else '', ('  [' + '; '.join(r['notes']) + ']') if r.get('notes') else ''))
            print('             engine: %s' % r['engine'])
    else:
        for x in a: print(json.dumps(locate(x), ensure_ascii=False, indent=1))
