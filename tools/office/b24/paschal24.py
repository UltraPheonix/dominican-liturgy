#!/usr/bin/env python3
"""Paschaltide of the 1954 Office from the Breviarium S.O.P. 1924: the Monday after Low Sunday to the Saturday before Trinity
(17 Dec 2026). The ferias, the Sundays, the Saints and the Memoriae.

    python3 tools/office/b24/paschal24.py DATE ... [--data]

The rules (read on the page images, 17 Dec 2026):
  pp. 623-624 (pdf 701-702) = § XII.10 (p. [23]-[24]): "Per totum Tempus Paschale in omnibus Dominicis, Feriis, Festis et Octavis Psalmos
      feriales poscentibus, ad Matutinum tres Psalmi vel de Dominica vel de Feria currenti respective cum sua Antiphona et Versiculo
      pro Tempore Paschali": the I Nocturn after Low Sunday, the II in the week of Dominica II post Pascha, the III in the next,
      "Et sic similiter in IV Dominica ... ex I Nocturno, et in V Dominica ... ex II ..., et infra VI hebdomadam ex III Nocturno"
  p. 125* (pdf 2025), Commune Sanctorum Tempore Paschali: "In omnibus Festis Apostolorum vel Evangelistarum, in Totis Duplicibus I et
      II classis aliorum Sanctorum, non autem per eorum Octavas, Officium integrum ... dicitur de respectivo Communi, ut infra. Ad
      utrumque Completorium, ad Laudes et Horas minores sumuntur Psalmi Dominicæ, ad Primam tamen Psalmi ut in Festis, pag. 27. In
      reliquis Sanctorum Festis, in Octavis non privilegiatis quibuslibet et in" [pp. 126*-127* missing from the scan]
  p. 128* (pdf 2026): the two last strophes; "Versiculis additur Allelúia"; the Memoriae of Martyrs and Confessors; "De Virginibus et
      non Virginibus fit tam Officium, quam Memoria sicut in alio Tempore cum Allelúia"
  p. 129* (pdf 2027): the antiphons and RR. of the Virgins; the Saints of the Order: "tres Psalmi et V. ante Lectiones pro I Nocturno"
The missing pages 126*-127*: the text of the 1909 Breviary's Paschal Commons (Joseph's ruling, 17 Dec 2026), from the eye-checked
tools/b09/fix/commune1909_eyepass.json.
"""
import datetime, itertools, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import sancti24 as Z
import assemble24 as A
import stream24 as S
import src24
Z.PASCH_UNIT = True
P, add, cite, noted, SEC = Z.P, Z.add, Z.cite, Z.noted, Z.SEC
D = datetime.date
class NH(Exception): pass
def nh(why): raise NH(why)

# ------------------------------------------------------------------ the calendar
def easter(y):
    a = y % 19; b = y // 100; c = y % 100; d = b // 4; e = b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i = c // 4; k = c % 4; l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    n = h + l - 7 * m + 114
    return D(y, n // 31, n % 31 + 1)
def days(date): d = D.fromisoformat(date); return (d - easter(d.year)).days
def week(date): return days(date) // 7                     # 1 = Low Sunday's week ... 6 = the week of the Sunday after the Ascension
def phase(date, late=False):
    """'res' to None of the Vigil of the Ascension, 'asc' from the I Vespers of the Ascension to None before Pentecost's Vespers"""
    n = days(date) + (0.5 if late else 0)
    return 'res' if n < 38.5 else 'asc' if n < 48.5 else 'pent'
WK = {1: 1, 2: 2, 3: 3, 4: 1, 5: 2, 6: 3}                  # week -> Nocturn of the Psalter
WKRUB = ('"Per totum Tempus Paschale in omnibus Dominicis, Feriis, Festis et Octavis Psalmos feriales poscentibus, ad Matutinum tres '
         'Psalmi vel de Dominica vel de Feria currenti respective cum sua Antiphona et Versiculo pro Tempore Paschali secundum sequentem '
         'dispositionem recitantur" (pp. 623-624, pdf 701-702; § XII.10, pp. [23]-[24]): this week from the %s Nocturn')
ROMU = ['', 'I', 'II', 'III']
AL3 = 'Allelúia, allelúia, allelúia.'
S3 = '§ III (p. [18], pdf 38): "in fine Invitatorii et omnium Antiphonarum, Versiculorum et Responsoriorum, additur Alleluia"'
def lc(t): return t[0].lower() + t[1:]

# ------------------------------------------------------------------ Allelúia in Paschaltide
HASAL = re.compile(r'allel[uú][ij]a[.!]?\s*$', re.I)
def tpclean(t):
    """the printed "T. P. Allelúia." -> "Allelúia."; "Extra T. P. ..." (the form of the other time) left out"""
    t = re.sub(r'\s*Extra T\.? ?P\.?.*$', '', t)
    return re.sub(r'\b(T\.? ?P\.?|P\. ?T\.?) ?(?=Allel)', '', t)
def alst(t):
    """a printed Allelúia before the comma of a cue or the colon of a verse has its own stop, and no second one: "Vita fuit, allelúia, Psalmus Dóminus regnávit" (3 May, p. 1260, pdf 1338);
    "in ætérnum pérmanet, allelúia: V. A summo cælo" (13 May, R. ij, p. 671, pdf 749); both page images, 22 Dec 2026"""
    return re.sub(r'(allel[uú][ij]a)\s*[,;:]$', r'\1.', t, flags=re.I)
def al1(t):
    """one sentence (an antiphon, a versicle, a response) ending with Allelúia"""
    t = alst(tpclean(t).strip())
    return t if HASAL.search(t) else re.sub(r'\s*[.,;:]?$', '', t) + ', allelúia.'
def al_V(p):
    t = re.sub(r'\s+', ' ', re.sub(r'^(X|℣)\.?\s', 'V. ', p['l'][0].strip()))
    if ' R. ' not in t and t.count('V. ') == 2: t = t[::-1].replace(' .V', ' .R', 1)[::-1]       # the response's sign read as V.
    m = re.match(r'^((?:Ante Laudes\.?\s*)?V\.?\s*)(.*?)\s*R\.\s*(.*)$', t)
    if not m: raise SystemExit('versicle not read: %r' % t)
    n = '%s%s R. %s' % (m.group(1), al1(m.group(2)), al1(m.group(3)))
    return dict(p, l=[n], note=join(p.get('note'), None if tpclean(t) == n else S3))
def al_ant(p):
    t = re.sub(r'\s+', ' ', p['l'][0].strip()); n = al1(t)
    return dict(p, l=[n], note=join(p.get('note'), None if alst(tpclean(t)) == n else S3))
def al_R(p, last=False):
    """a responsory of Matins or Vespers: "addito semper Allelúia post R. in fine Responsorii. In tertio R. post Glória, omissa
    resumptione, subditur statim Allelúia" (p. 129*, pdf 2027)"""
    t = tpclean(re.sub(r'\s+', ' ', p['l'][0].strip()))
    m = re.match(r'^(.*?)\s+(V\.\s.*)$', t)
    if not m: raise SystemExit('responsory not read: %r' % t[:90])
    body, v = m.groups(); body = alst(body); t = body + ' ' + v; had = bool(HASAL.search(body))
    n = (body if had else re.sub(r'\s*[.,;:]?$', '', body) + ', allelúia.') + ' ' + v
    if last:
        if 'Glória' not in n: n = n.rstrip() + ' — Glória. — Allelúia.'
        else: n = re.sub(r'(—\s*)?Glória(?: Patri)?\..*$', '— Glória. — Allelúia.', n)
    else: n = re.sub(r'\s*(—\s*)?Glória(?: Patri)?\..*$', '', n)
    return dict(p, l=[n], note=join(p.get('note'), None if n == t else '"addito semper Allelúia post R. in fine Responsorii. In tertio R. post Glória, omissa resumptione, subditur statim Allelúia" (p. 129*, pdf 2027)'))
def join(*x): return '; '.join(y for y in x if y) or None
BRN = ('§ III (p. [18], pdf 38): "in Responsoriis Horarum duplex Alleluia apponitur"')
def al_br(p):
    t = re.sub(r'\s+', ' ', p['l'][0].strip())
    if re.search(r'\* ?Allelúia, allelúia\.', t): return p
    if '*' not in t:                     # the asterisk lost by the print ("R. Spécie tua  Et pulchritúdine tua.", p. 125*, pdf 2025, a gap in its place)
        t = re.sub(r'^(R\. \S+ \S+) (Et )', r'\1 * \2', t)
    t = re.sub(r' V (?=[A-Z])', ' V. ', t)
    return Z.ber_piece(dict(p, l=[t]), BRN)

# ------------------------------------------------------------------ the two last strophes of the hymns (p. 622, pdf 700; p. 656, pdf 734)
DOXCUT = re.compile(r'\s*(Laus et perénnis glória|Deo Patri sit glória|Præsta,? Pater|Sit Christe,? [Rr]ex piíssime|Laus,? honor|Deo Patri sit)')
BVMDOX = [False]; DOXB = re.compile(r'\s*María Mater grátiæ')
def strophes(ph):
    if ph == 'res':
        bl = S.blocks(700, 700); q = A.first(bl, r'^Quæsumus,? Auctor'); g = A.first(bl, r'^Glória tibi Dómine,? Qui surrexísti')
        r = A.first(bl, r'^¶ Duæ prædictæ Strophæ')
        return [q['t'], re.sub(r'\s*Amen\.?$', '', g['t']) + ' Amen.'], [700], '"%s" (p. 622, pdf 700)' % r['t'].lstrip('¶ ')
    if ph == 'pent':
        import pent24; a, b, c, d = pent24.strophes()
        return [a['t'], b['t'] + ' Amen.'], [a['pg'], d['pg']], '"%s %s" (pp. 681-682, pdf 759-760)' % (c['t'].lstrip('¶ '), d['t'])
    bl = S.blocks(734, 734); q = A.first(bl, r'^Tu esto nostrum gáudium'); g = A.first(bl, r'^Glória tibi Dómine,? Qui scandis')
    r = A.first(bl, r'^¶ Istæ duæ Strophæ Tu esto')
    if None in (q, g, r): raise SystemExit('the strophes of the Ascension not found (pdf 734)')
    return [q['t'], re.sub(r'\s*Amen\.?$', '', g['t']) + ' Amen.'], [734], '"%s" (p. 656, pdf 734)' % r['t'].lstrip('¶ ')
def syll8(txt): return any(k in txt for k in ('Jam lucis orto', 'Nunc Sancte', 'Nunc sancte', 'Nunc, Sancte', 'Rector potens', 'Rerum Deus', 'Jesu Redémptor ómnium', 'Jesu, Redémptor ómnium',
        'Jesu, coróna vírginum', 'Jesu coróna vírginum', 'Deus tuórum mílitum', 'Martyr Dei', 'Ætérna Christi múnera', 'Exsúltet cælum', 'Pia mater et húmilis', 'O gloriósa Dómina'))
def hy_tp(hy, ph):
    """a hymn of the metre 8.8.8.8 with the two last strophes of the season in place of its doxology ("omissa Stropha Deo Patri",
    p. 622, pdf 700)"""
    txt = '\n'.join(hy['l'])
    if not syll8(txt): return hy
    for x in ('Quæsumus, Auctor', 'Quæsumus Auctor', 'Tu esto nostrum', 'Dudum sacráta'):
        if x in txt: return hy
    if BVMDOX[0] and DOXB.search(txt): txt = txt[:DOXB.search(txt).start()] + '\nDeo Patri sit glória'
    m = None
    for m in DOXCUT.finditer(txt): pass
    if not m: raise SystemExit('hymn without the doxology to be replaced: %r' % txt[-120:])
    st, pg, r = strophes(ph)
    if BVMDOX[0]:
        bl = Z.unit_blocks('03-25'); mm = A.first(bl, r'^María Mater grátiæ'); gt = A.first(bl, r'^Glória tibi Dómine, Qui natus'); rb = A.first(bl, r'^Prædictæ duæ ultimæ Strophæ')
        mi = DOXB.search(txt); m = mi or m
        st = [st[0], re.sub(r'\s+', ' ', mm['t']), re.sub(r'\s*Amen\.?$', '', re.sub(r'\s+', ' ', gt['t'])) + ' Amen.']; pg = pg + [mm['pg'], rb['pg']]; r = '"%s" (%s)' % (re.sub(r'\s+', ' ', rb['t']), cite([rb['pg']], False))
    body = txt[:m.start()].rstrip().split('\n')
    if sum(len(l) for l in body) / len(body) < 45:         # printed verse by verse here: the strophes too
        st = [re.sub(r'(?<=[a-zæœáéíóúý,:;.]) (?=(In|Ab|Tuum|Qui|Sit|Per|Cum|Amen)\b)', '\n', x) for x in st]
    return dict(hy, l=body + '\n'.join(st).split('\n'), pg=sorted(set(hy['pg'] + pg)), note=join(hy.get('note'), r))

# ------------------------------------------------------------------ the Psalter in Paschaltide
def psec(key): return SEC[key]
def tp_ant(sec, rx=r'^Tempore Paschali'):
    b = next((x for x in sec if re.match(rx, x['t']) and 'Ant' in x['t']), None)
    if b is None: raise SystemExit('Tempore Paschali antiphon not found')
    return P([A.ant_text(b['t'][b['t'].index('Ant'):]).rstrip('.') + '.'], [b['pg']])
def keys_of(sec, canticle=True):
    A._used.clear()
    ks = [(k, a, pg) for k, a, pg in A.section_psalms(sec, 'pa')]
    return [k for k, _, _ in ks if canticle or not k.startswith('C:')]
def noct_tp(date):
    """(three psalm keys, antiphon, versicle) of Matins by the week after Easter"""
    f = Z.wd(date); n = WK[week(date)]
    M = SEC[(f, 'mat')]
    idx = [k for k, b in enumerate(M) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])]
    nb = M[idx[n - 1]:idx[n] if n < 3 else len(M)]
    A._used.clear()
    keys = [k for k, _, _ in A.section_psalms(nb, 'pa')]
    if n == 3: keys = keys[:3]           # what follows is the Sunday's Psalm 94 / Wednesday's "de 2 loco" (§ XII.6: "de I Loco")
    i = next((k for k, b in enumerate(nb) if re.match(r'^Te\w* ?\w*\s*Paschali', b['t'])), None)
    if i is None or len(keys) != 3: raise SystemExit('%s: %s, %s Nocturn: Paschal antiphon or psalms not read (%s)' % (date, f, ROMU[n], keys))
    k = i; t = nb[i]['t']
    while 'Ant' not in t: k += 1; t = nb[k]['t']
    v = next(j for j in range(k + 1, len(nb)) if re.match(r'^V', nb[j]['t']))
    at = ' '.join(b['t'] for b in [dict(nb[k], t=t)] + nb[k + 1:v]); vt = nb[v]['t']
    if not re.search(r'\sR\.? ', vt): vt += ' ' + nb[v + 1]['t']
    vt = re.sub(r'^V\.?\s', 'V. ', re.sub(r'\sR ', ' R. ', re.sub(r'\s+', ' ', vt)))
    m = re.match(r'^(V\. .*?allel[uú]ia\. R\. .*?allel[uú]ia\.)', vt)
    if not m: raise SystemExit('%s: Paschal versicle not read: %r' % (date, vt))
    r = WKRUB % ROMU[n]
    return keys, P([A.ant_text(re.sub(r'\s+', ' ', at)[at.index('Ant'):])], [nb[k]['pg']], note=r), P([m.group(1)], [nb[v]['pg']], note=r)
def fer_rule(what): return '§ XII.6 (p. [23]) and the Psalter: "Sola Antiphona Allelúia ... dicitur super omnes Psalmos" (%s)' % what
def seg_res(key, ph='res'):
    """the part "TEMPORE RESURRECTIONIS" of a section of the Psalter"""
    sec = SEC[key] if not (key[1] == 'non' and key[0] == 'f2') else Z.sec_hour('f2', 'non')
    if key == ('f2', 'sext'): sec = Z.sec_hour('f2', 'sext')
    i = next((k for k, b in enumerate(sec) if re.match(r'^(TEMPORE RESURRECTIONIS|A DOMINICA IN ALBIS|AB OCTAVA PASCH)', b['t'])), None)
    if i is None: raise SystemExit('%s: TEMPORE RESURRECTIONIS not found' % (key,))
    j = next((k for k in range(i + 1, len(sec)) if re.match(r'^(A DOMINICA|AB OCTAVA|A FERIA|TEMPORE|IN FESTO|AD MEMORIAM)', sec[k]['t']) and sec[k]['cat'] != 'x' and not re.match(r'^(TEMPORE RESURR)', sec[k]['t'])), len(sec))
    return sec[i:j]

# ------------------------------------------------------------------ the Paschal Commons of 1909 (pp. 126*-127* of 1924 missing)
E9 = json.load(open(os.path.join(HERE, '..', '..', 'b09', 'fix', 'commune1909_eyepass.json'), encoding='utf-8'))
C9K = {'C': 'Commune unius Confessoris Tempore Paschali', 'M': 'Commune unius Martyris Tempore Paschali', 'PM': 'Commune plurimorum Martyrum Tempore Paschali',
       'AP': 'Commune unius seu plurium Apostolorum Tempore Paschali', 'EV': 'Commune unius Evangelistæ Tempore Paschali'}
def cite9(k):
    m = re.match(r'^v(\d) pdf ([\d-]+) \(book pp?\. (.*)\)$', E9['commons'][k]['pages'])
    return '%s, Breviarium O.P. 1909, vol. %s, pp. %s (scan %s); the 1924 pages 126*-127* missing from the scan: text of the 1909 Breviary (Joseph\'s ruling, 17 Dec 2026)' % (k, m.group(1), m.group(3), m.group(2))
_C9 = {}
def C9(fam):
    """the Paschal Common in sancti24's pieces"""
    if fam in _C9: return _C9[fam]
    k = C9K[fam]; e = E9['commons'][k]; n = cite9(k); H9 = E9['hymns']
    if fam == 'EV':          # "Omnia fiant ut in Communi Apostolorum Temporis Paschalis ... præter hæc tria Capitula" (1909, p. 116*); "justítiæ" as on p. 30* (pdf 1930)
        C = dict(C9('AP')); cp = lambda c: P(['<r>%s</r>' % c[0].rstrip('.'), c[1].replace('justitiæ', 'justítiæ')], [], note=n)
        for x in ('v1', 'laud', 'v2'):
            if x + '_cap' in C or x != 'v2': C[x + '_cap'] = cp(e[x]['cap'])
        C['tert'] = dict(C['tert'], cap=C['laud_cap']); C['sext'] = dict(C['sext'], cap=cp(e['sext']['cap'])); C['non'] = dict(C['non'], cap=cp(e['none']['cap']))
        _C9[fam] = C; return C
    p = lambda t: P([t] if isinstance(t, str) else t, [], note=n)
    fixp = lambda t: t.replace('allelúia,. et', 'allelúia, et').replace('Dilectus', 'Diléctus')
    cap = lambda c: p(['<r>%s</r>' % c[0].rstrip('.'), fixp(c[1])])
    vr = lambda v: p('V. %s R. %s' % (v[0], v[1]))
    def hy(h):
        t = H9[h]; out = []
        for st in re.split(r'\n\s*\n', t):
            st = st.strip()
            if st.startswith(('¶', 'Duæ ultimæ')): break
            out += [x.strip() for x in st.split('\n')]
        return [re.sub(r'^(Vita dum præsens vegetávit ejus)\.$', r'\1', x) for x in out]          # no stop: Brev. 1924, p. 75* (pdf 1975, page image 22 Dec 2026)
    def hymn(h):
        ls = hy(h)
        if syll8(' '.join(ls)): ls = ls + ['Deo Patri sit glória']          # the place of the doxology, for hy_tp()
        return p(ls)
    br = lambda r: p('R. %s * %s %s V. %s %s Glória. %s' % (r[0], r[1], r[4], r[2], r[3], r[4]))
    def mr(i):
        r = e['mat']['resp'][str(i)]
        last = r[3][1]
        return p('R. %s. %s * %s V. %s — %s%s' % (Z.ROMN[i], r[0], r[1], ' V. '.join(r[2]), r[3][0], ' — Glória. — ' + last if last else ''))
    C = {'label': n, 'inv': p('Invitatorium ' + e['mat']['invit']), 'v1_ant': p(e['v1']['ants'][0]), 'v1_cap': cap(e['v1']['cap']), 'v1_hymn': hymn(e['v1']['hymn']),
         'v1_V': vr(e['v1']['vr']), 'v1_magn': p(e['v1']['magn']), 'v1_resp': p('R. %s * %s V. %s — %s — Glória. — %s' % tuple(e['v1']['resp'][:5])),
         'mat_ant': p(e['mat']['nants'][0]), 'R': {i: mr(i) for i in (1, 2, 3)}, 'laud_cap': cap(e['laud']['cap']), 'laud_hymn': hymn(e['laud']['hymn']),
         'laud_V': vr(e['laud']['vr']), 'bened': p(fixp(e['laud']['bened'])), 'v2_ant': p(e['v2']['ants'][0]), 'v2_magn': p(e['v2']['magn'])}
    al = next((re.search(r'Ante Laudes ℣\. (.*)$', r) for r in e['rubrics'] if 'Ante Laudes ℣.' in r), None)
    if al: C['ante_laudes'] = p('V. ' + al.group(1).replace('℟.', 'R.'))
    if len(e['laud']['ants']) == 5: C['laud_ants'] = [p(x) for x in e['laud']['ants']]
    for hk, hn in (('tert', 'terce'), ('sext', 'sext'), ('non', 'none')):
        x = e[hn]
        C[hk] = {'cap': cap(x['cap']) if isinstance(x['cap'], list) else C['laud_cap'], 'rbr': br(x['resp']), 'V': vr(x['vr'])}
    _C9[fam] = C
    return C
FAM9 = {'CP': 'C', 'CNP': 'C', 'DOC': 'C', 'ABB': 'C', 'MP': 'M', 'MNP': 'M', 'PM': 'PM', 'AP': 'AP', 'EV': 'EV'}

VRUB = '"De Virginibus et non Virginibus fit tam Officium, quam Memoria sicut in alio Tempore cum Allelúia" (p. 128*, pdf 2026)'
_CV = {}
def CV(fam):
    """the Common of a Virgin, a Virgin Martyr or a Holy Woman (1924) with Allelúia"""
    if fam in _CV: return _CV[fam]
    cm = Z.CM(fam); C0 = cm['C']; n = cm['label'] + ' (pp. %s); ' % cm['pp'] + VRUB
    C = {'label': n}
    for k, v in C0.items():
        if k in ('inv',):
            t = re.sub(r'\s+', ' ', v['l'][0]); C[k] = noted(dict(v, l=[al1(t)]), n)
        elif k in ('v1_V', 'laud_V', 'v2_V', 'ante_laudes'): C[k] = al_V(noted(v, n))
        elif k in ('v1_ant', 'v1_magn', 'v2_ant', 'v2_magn', 'bened'): C[k] = al_ant(noted(v, n))
        elif k in ('v1_cap', 'v2_cap', 'laud_cap', 'v1_hymn', 'v2_hymn', 'mat_hymn', 'laud_hymn'): C[k] = noted(v, n)
        elif k in ('tert', 'sext', 'non'): C[k] = {'cap': noted(v['cap'], n) if v.get('cap') and not v['cap'].get('cue') else None, 'rbr': al_br(noted(v['rbr'], n)), 'V': al_V(noted(v['V'], n))}
    C['R0'] = C0['R']; C['v1_resp'] = al_R(noted(C0['v1_resp'], n), last=True); C['cm'] = cm; C['n'] = n
    for hk in ('tert', 'sext', 'non'):
        if C[hk]['cap'] is None: C[hk]['cap'] = C['laud_cap']
    _CV[fam] = C
    return C
def virg_resps(fam, date):
    C = CV(fam); f = Z.wd(date)
    if fam == 'VNM': n = 2; r = '"RR. ... in Festis autem Virginis non Martyris ex III Nocturno" (p. 129*, pdf 2027)'
    else:
        n = {'f2': 0, 'f5': 0, 'f3': 1, 'f6': 1, 'f4': 2, 'sab': 2, 'dom': 0}[f]
        r = '"RR. in Festis sive Virginis et Martyris, sive nec Virginis nec Martyris ... sumuntur secundum Ferias" (p. 129*, pdf 2027)'
    out = {}
    rs = rr_read(C['cm']['u'].get('n%d' % (n + 1), []))
    if len(rs) != 3: raise SystemExit('%s: %d responsories in the %s Nocturn of the Common %s' % (date, len(rs), ROMU[n + 1], fam))
    for j in (1, 2, 3):
        x = rs[j - 1]
        x = dict(x, l=[re.sub(r'^R\.\s*[ijvxIVX]+[.:]?\s*', 'R. %s. ' % Z.ROMN[j], x['l'][0].strip())])
        out[j] = al_R(noted(x, join(C['n'], r)), last=j == 3)
    return out

# ------------------------------------------------------------------ the Proper of the Time
FEH = {0: r'^FERIA SECUNDA', 1: r'^FERIA TERTIA', 2: r'^FERIA QUARTA', 3: r'^FERIA QUINTA', 4: r'^FERIA SEXTA', 5: r'^SABBATO'}
FPG = {(1, 0): 703, (1, 1): 704, (1, 2): 705, (1, 3): 706, (1, 4): 707, (1, 5): 707, (2, 0): 710, (2, 1): 711, (2, 2): 712, (2, 3): 713, (2, 4): 713, (2, 5): 714,
       (3, 0): 716, (3, 1): 717, (3, 2): 718, (3, 3): 718, (3, 4): 719, (3, 5): 719, (4, 0): 723, (4, 1): 723, (4, 2): 724, (4, 3): 725, (4, 4): 725, (4, 5): 726,
       (5, 0): 729, (5, 1): 730, (5, 2): 732, (5, 4): 741, (5, 5): 742, (6, 0): 746, (6, 1): 747, (6, 2): 748, (6, 4): 750}
SUNP = {1: (698, 702, r'^DOMINICA IN ALBIS'), 2: (708, 710, r'^DOMINICA I$'), 3: (714, 716, r'^DOMINICA II$'), 4: (720, 723, r'^DOMINICA III$'), 5: (727, 729, r'^DOMINICA IV$')}
SUNT = {1: 'Dominica in Albis, Octava Paschæ', 2: 'Dominica I post Octavam Paschæ', 3: 'Dominica II post Octavam Paschæ', 4: 'Dominica III post Octavam Paschæ', 5: 'Dominica IV post Octavam Paschæ',
        6: 'Dominica infra Octavam Ascensionis'}
_T = {}
def feria_bl(w, wd):
    if (w, wd) in _T: return _T[(w, wd)]
    if (w, wd) not in FPG: nh('no feria of the Season printed for week %d, weekday %d' % (w, wd))
    pg = FPG[(w, wd)]
    _T[(w, wd)] = Z.seg(pg, pg + 2, FEH[wd], r'^(FERIA |SABBATO|AD VESPERAS|DOMINICA|IN VIGILIA|IN ASCENS)')
    return _T[(w, wd)]
def sunday_bl(w):
    if w not in SUNP: nh('the Sunday of week %d not set up' % w)
    a, b, rx = SUNP[w]
    return Z.seg(a, b, rx, r'^(PER HEBDOMADAM|FERIA SECUNDA|IN ROGATIONIBUS)')
def scripture(w, wd):
    """(three lessons, three responsories) of a feria; "RR. Feriæ secundæ", "RR. Dominicæ": those of that day"""
    bl = feria_bl(w, wd)
    if (w, wd) >= (5, 4): return asc_j(w, wd, bl)
    L = Z.nlessons([b for b in bl if not re.match(r'^R\.? ?R\.? (Feri|Domin)', b['t'])], 1); R = Z.nresps(bl, 1)
    if sorted(R) == [1, 2, 3]: return L, [R[1], R[2], R[3]]
    c = next((b for b in bl if re.match(r'^R\.? ?R\.? (Feri|Domin)', b['t'])), None)
    if c is None: raise SystemExit('week %d weekday %d: no responsories and no cue' % (w, wd))
    m = re.search(r'(Dominicæ|Feriæ (\w+))', c['t'])
    if m.group(1) == 'Dominicæ': R = Z.nresps(sunday_bl(w), 1); R = [R[1], R[2], R[3]]
    else: R = scripture(w, {'secundæ': 0, 'tertiæ': 1, 'quartæ': 2}[m.group(2)])[1]
    return L, [noted(x, '"%s" (%s)' % (c['t'].rstrip('.'), cite([c['pg']], False))) for x in R]
def asc_j(w, wd, bl):
    """infra Octavam Ascensionis: the first lesson and responsory (a feast falling there reads these only, § XII.10); "R. ut supra in
    Dominica", "Psalmi, V. et R. sicut in præcedenti Feria vj / Sabbato" (pp. 668-670, pdf 746-748, 751)"""
    i = next(k for k, b in enumerate(bl) if re.search(r'Lectio [jJ1]\b', b['t'])); j = next(k for k, b in enumerate(bl) if k > i and re.match(r'^Lectio ij\b', b['t']))
    hd = [b for b in bl[max(0, i - 2):i] if re.match(r'^(Incipit|De Actibus|Cap\.)', b['t'])]; cp = re.sub(r'^Lectio [jJ1]\s*', '', bl[i]['t']).strip()
    body = [b for b in bl[i + 1:j] if not re.match(r'^R\. j', b['t'])]; k = next((k for k, b in enumerate(body) if re.match(r'^V\. ', b['t'])), None); body = body[:k]
    L = P(['<r>%s</r>' % re.sub(r'\s+', ' ', b['t']) for b in hd] + (['<r>%s</r>' % cp] if cp else []) + [Z.join_blocks(body)], [b['pg'] for b in bl[i:j]])
    rs = rr_read(bl)
    if rs: r = rs[0]
    else:
        c = next(b for b in bl if re.search(r'R\. (ut|sicut)', b['t'])); t = re.sub(r'\s+', ' ', c['t'])
        if 'Dominica' in t: r = rr_read(Z.seg(744, 746, r'^DOMINICA INFRA', r'^FERIA SECUNDA'))[0]
        elif re.search(r'Feria vj', t): r = rr_read(feria_bl(5, 4))[0]
        elif re.search(r'Sabbat', t): r = rr_read(feria_bl(5, 5))[0]
        else: raise SystemExit('the responsory cue not read: %r' % t)
        r = noted(r, '"%s" (%s)' % (t.rstrip('.'), cite([c['pg']], False)))
    return [L, None, None], [r, None, None]
def sunday_u(w):
    """the pieces of the Sunday: lessons, RR, antiphons, prayer"""
    bl = sunday_bl(w)
    if w == 1:          # p. 621 (pdf 699): the second responsory ("Angelus Dómini locútus est") read "R. iij."
        n_ = [k for k, b in enumerate(bl) if b['t'].startswith('R. iij. Angelus Dómini locútus est')]
        if len(n_) == 1: bl = bl[:n_[0]] + [dict(bl[n_[0]], t=bl[n_[0]]['t'].replace('R. iij.', 'R. ij.', 1))] + bl[n_[0] + 1:]
    L = Z.nlessons(bl, 1); R = Z.nresps(bl, 1)
    if sorted(R) != [1, 2, 3]: raise SystemExit('Sunday of week %d: RR %s' % (w, sorted(R)))
    b = Z.piece_after(bl, r'^Ad Benedictus'); m = Z.piece_after(bl, r'^Ad Magnificat')
    return {'L': L, 'R': R, 'bened': b, 'magn': m, 'oratio': Z.piece_oratio(bl), 'bl': bl}
def v1_sunday(w):
    """the Saturday's Vespers "AD VESPERAS" before a Sunday: the Magnificat antiphon and the prayer"""
    if w == 1:          # Saturday in the week of Easter, pp. 619-620 (pdf 697-698)
        s_ = Z.seg(697, 698, r'^AD VESPERAS', r'^AD COMPLETORIUM'); return Z.piece_after(s_, r'^Ad Magnificat'), Z.piece_oratio(s_)
    pg = FPG[(w - 1, 5)] if (w - 1, 5) in FPG else None
    if pg is None: nh('the I Vespers of the Sunday of week %d not set up' % w)
    bl = Z.blocks(pg, pg + 1); i = Z.find(bl, r'^SABBATO')
    k = Z.find(bl, r'^AD VESPERAS', i)
    j = Z.find(bl, r'^DOMINICA', k) or len(bl)
    seg = bl[k:j]
    return Z.piece_after(seg, r'^Ad Magnificat'), Z.piece_oratio(seg)
def perheb(w):
    """PER HEBDOMADAM QUANDO DE TEMPORE AGITUR: the week's antiphons ad Benedictus and ad Magnificat"""
    a, b = {1: (702, 702), 2: (710, 710), 3: (716, 716), 4: (722, 723), 5: (729, 729)}[w]
    bl = Z.blocks(a, b); i = Z.find(bl, r'^PER HEBDOMADAM')
    if i is None: nh('week %d: the antiphons of the week not found' % w)
    s = bl[i:]
    return Z.piece_after(s, r'^Ad Benedictus'), Z.piece_after(s, r'^Ad Magnificat')
def sun_collect(w):
    if w == 1:
        o = Z.piece_oratio(Z.seg(699, 700, r'^Ad Benedictus Ant\. Post dies octo', r'^Ad Memoriam de Cruce'))
        return o
    return sunday_u(w)['oratio']

# ------------------------------------------------------------------ the Memoriae
def mem(title, a, v, o, names=None, note=None): return Z.mem(title, a, v, o, names, note)
def cross(hour):
    """p. 72 (pdf 150), p. 19 (pdf 97): at Lauds; p. 44 (pdf 122), p. 623 (pdf 701): at Vespers"""
    bl = S.blocks(700, 700) if hour == 'laud' else S.blocks(701, 701)
    i = next(k for k, b in enumerate(bl) if re.match(r'^Ad Memoriam de Cruce Ant', b['t']))
    v = next(b for b in bl[i:] if re.match(r'^V\. Dícite', b['t'])); o = next(b for b in bl[i:] if re.match(r'^Deus, qui pro nobis', b['t']))
    r = A.first(S.blocks(700, 700), r'^¶ Prædicto modo in Vesperis et in Laudibus')
    return mem('de Cruce', P([A.ant_text(bl[i]['t'][bl[i]['t'].index('Ant.'):])], [bl[i]['pg']]), P([v['t']], [v['pg']]), P([o['t']], [o['pg']]),
               note='"%s" (p. 622, pdf 700)' % re.sub(r'\s+', ' ', r['t'].lstrip('¶ ')))
def bvm_sun(hour):
    m = Z.bvm_sun() if hour == 'laud' else Z.bvm_sun_v()
    m = dict(m, V=dict(m['V'], l=[Z.v_full(m['V'])]))          # the response stands on a line of its own at Vespers (p. 45, pdf 123)
    return tp_mem(m)
def tp_mem(m):
    a = dict(m['ant'], l=[Z.ant_of(m['ant']['l'][0]) if 'Ant' in m['ant']['l'][0][:40] else m['ant']['l'][0]])
    return dict(m, ant=al_ant(a), V=al_V(m['V']))
def bvm_sab(hour):
    """Our Lady's Saturday: the Officium parvum B. M. V. in Paschaltide (p. 146*, pdf 2044), as sancti24.bvm_parvum_annum(True)"""
    m = tp_mem(Z.bvm_parvum_annum(True))
    if hour == 'laud': return m
    # at Friday's Vespers: the Saturday Office's own "Ad Magnificat vel ad Memoriam in Vesperis" (p. 130*, pdf 2028), the V. of its I Vespers (p. 129*, pdf 2027)
    bl = Z.blocks(2027, 2028); i = Z.find(bl, r'^TEMPORE PASCHALI'); a = bl[i + 1]
    t = re.sub(r'\s+', ' ', a['t']); x = re.match(r'^Ad Magnificat vel ad Memoriam in Vesperis Ant\. (Regína cæli .*?allelúia\. Ora pro nobis Deum, allelúia\.)\s*(\(Tempore Ascensionis.*)?$', t)
    v = next(b for b in bl if re.match(r'^V\. Ora pro nobis sancta', b['t'])); o = next(b for b in bl if b['t'].startswith('Concéde nos fámulos tuos, quæsumus'))
    if not x: raise SystemExit('Regína cæli (pdf 2028) not read: %r' % t[:200])
    if CUR[0] and phase(CUR[0], True) != 'res': nh('Our Lady\'s Memoria at Vespers in Ascensiontide')
    return Z.mem('de S. Maria', P([x.group(1)], [a['pg']]), al_V(P([v['t']], [v['pg']])), P([o['t']], [o['pg']]), note='Officium B. Mariæ V. in Sabbato, "Tempore Paschali: Ad Magnificat vel ad Memoriam in Vesperis" (p. 130*, pdf 2028)')

# ------------------------------------------------------------------ the Saints: the printed entry
VFAM = ('VM', 'VNM', 'NVM')
def rr_read(bl, rx=r'^R\.\s*[ijvxIJVX]+[.:]?\s'):
    """the responsories of a part in their printed order, each with the blocks that continue it"""
    out = []
    for k, b in enumerate(bl):
        if not re.match(rx, b['t']): continue
        g = [b]; q = k + 1
        while q < len(bl) and bl[q]['cat'] != 'Section-header' and not re.match(LESS, bl[q]['t']) and not re.match(rx, bl[q]['t']) and not re.match(r'^(\(|Ante Laudes|De |Ex |Sermo|Homil|Hymnus|Ad |AD |Oratio|¶|V\. [A-Z][^.]*\. R\. |Capit|IN )', bl[q]['t']): g.append(bl[q]); q += 1
        t = re.sub(r'\s+', ' ', Z.join_blocks(g)); t = re.sub(r' V (?=[A-Z])', ' V. ', t)
        out.append(P([t], [x['pg'] for x in g]))
    return out
def v_read(bl, rx=r'^V\. '):
    i = Z.find(bl, rx)
    if i is None: return None
    t = re.sub(r'\s+', ' ', bl[i]['t']).strip(); pg = [bl[i]['pg']]
    if not re.search(r'\sR\. ', t) and i + 1 < len(bl) and re.match(r'^R\.? ', bl[i + 1]['t']): t += ' ' + re.sub(r'^R\.? ', 'R. ', re.sub(r'\s+', ' ', bl[i + 1]['t']).strip()); pg.append(bl[i + 1]['pg'])
    return P([t], pg)
PARTS_TP = [(r'^IN NOCTURNO', 'n1'), (r'^(AD|IN) VESPER(AS|IS)', 'v2'), (r'^AD [I1] VESPERAS', 'v1'), (r'^IN I VESPERIS', 'v1'), (r'^AD PRETIOSA', 'pret')] + Z.PARTS
def parts(bl):
    old = Z.PARTS
    try:
        Z.PARTS = PARTS_TP; return Z.parts(bl)
    finally: Z.PARTS = old
LESS = r'^(\(.*\)\s*)?(Lectio|I ectio)\s+[ijvxIJVXl1]+\b'
def relesson(bl, nums):
    """the lessons headed "Lectio ..." in their printed order, numbered nums"""
    idx = [k for k, b in enumerate(bl) if re.match(LESS, b['t'])]
    if len(idx) != len(nums): raise SystemExit('pdf %s: %d lessons, %d expected' % (bl[0]['pg'], len(idx), len(nums)))
    b2 = list(bl)
    for k, n in zip(idx, nums):
        b2[k] = dict(bl[k], t=re.sub(r'^((\(.*\)\s*)?)(?:Lectio|I ectio)\s+[ijvxIJVXl1]+\b\s*\*?', r'\1Lectio ' + Z.ROMN[n] + ' ', bl[k]['t']).strip())
    L = Z.lessons(b2)
    return {n: L[Z.ROMN[n]] for n in nums}
ENT = {}
BLX = {'Pasc2w': (1012, 1017, r'^IN SOLEMNITATE S\. JOSEPH', r'^PER OCTAVAM S', 'CP', 'S. Joseph Sponsi B. M. V. Confessoris'),
       'Asc': (734, 740, r'^IN ASCENSIONE DOMINI', r'^PER OCT\. ASCENS', None, 'Ascensionis Domini')}
M39 = ('Missale O.P. 1939, p. 420: the feast was added after 1924 and the 1962 Breviary does not have it; the Ordo of 1944 (26 April) gives the same prayer for the '
       'Office ("In Oratione B. Hosannae loco passionis Christi dicitur dolorum tuorum ... Qui vivis")')
XTRA = {'S0427b': ('B. Hosannæ de Catharo Virginis O. P.', 'VNM', 'Innova, Dómine, in córdibus nostris amórem tuæ Crucis; ut intercessióne et exémplo beátæ Hosánnæ Vírginis '
                   'pœniténtis, dolórum tuórum partícipes efficiámur et glóriæ. Qui vivis.', M39)}
def entry(key, title, date):
    """the Proper's entry of a Saint for Paschaltide: {'title','fam','names','oratio','L','R','V','ante','ev', ...}"""
    ck = (key, title)
    if key in XTRA and ck not in ENT:
        t_, f_, o_, n_ = XTRA[key]; o = P([o_], [], note=n_)
        ENT[ck] = {'lab': None, 'bl': [], 'u': {}, 'h': {'oratio': o}, 'fam': f_, 'title': t_, 'oratio': o, 'pg': [], 'key': key, 'names': dict(nom='Hosánna', gen='Hosánnæ', dat='Hosánnæ', acc='Hosánnam', voc='Hosánna'), 'Vall': None}
    if key in BLX: ck = (key, '')
    if ck in ENT: return ENT[ck]
    if key in BLX:
        a, b_, rx, ex, fam_, ttl = BLX[key]; bl = Z.seg(a, b_, rx, ex); u = parts(bl)
        o = next((Z.piece_oratio(u[k]) for k in ('laud', 'v1') if k in u and Z.piece_oratio(u[k])), None)
        ENT[ck] = {'lab': 'pdf %d' % a, 'bl': bl, 'u': u, 'h': {'oratio': o}, 'fam': fam_, 'title': ttl, 'oratio': o, 'pg': [a, b_], 'key': key, 'names': None, 'Vall': None}
        return ENT[ck]
    lab = Z.label_of(key, title)
    if not lab:                 # the entry printed on another day than the key's (B. Albertus a Bergomo, 11 Maii)
        sc = sorted(((len(Z._words(Z.full_title(title)) & Z._words(' '.join(b[2] for b in d['blocks'][:4] if b[0] in ('title', 'heading', 'rank')))), n) for n, d in Z.lix().items() if '04-01' <= n[:5] <= '06-30'), reverse=True)
        if sc[0][0] >= 2 and sc[1][0] < sc[0][0]: lab = sc[0][1]
    if not lab: nh('no label of the Proper of the Saints for %s (%s)' % (key, title))
    bl = Z.unit_blocks(lab); pg = Z.lix()[lab]['pages']
    head3 = ' '.join(b[2] for b in Z.lix()[lab]['blocks'][:4])
    hd_ = ' '.join(b[2] for b in Z.lix()[lab]['blocks'][:3])
    fam = Z.fam_of_title(hd_) or Z.fam_of_title(Z.full_title(title)) or ('NVM' if re.search(r'vidu', src24.plain(hd_ + title)) else None)
    u = parts(bl); h = Z.proper_head(u['head'])
    if 'oratio' not in h:
        o = Z.piece_oratio(u['head']) or Z.piece_oratio(u.get('v1', []))
        if o: h['oratio'] = o
    X = {'lab': lab, 'bl': bl, 'u': u, 'h': h, 'fam': fam, 'title': Z.full_title(title), 'oratio': h.get('oratio'), 'pg': pg, 'key': key}
    try: X['names'] = Z.names_of(bl, lab)[0]
    except Z.NotHandled as x: X['names'] = None; X['nameswhy'] = str(x)
    txt = [b for b in bl]
    vb = next((b for b in txt if re.match(r'^In utrisque Vesperis et ante Laudes V\.', b['t'])), None)
    X['Vall'] = al_V(P([re.sub(r'^In utrisque Vesperis et ante Laudes\s*', '', vb['t'])], [vb['pg']], note='"In utrisque Vesperis et ante Laudes"')) if vb else None
    ENT[ck] = X
    return X
def split_star(L):
    """a lesson (or lessons read together) divided by the printed asterisk"""
    body = [l for l in L['l'] if not l.startswith('<r>')]; hd = [l for l in L['l'] if l.startswith('<r>')]
    t = ' '.join(body)
    if t.count('*') != 1: raise SystemExit('bipartite lesson at pdf %s: %d asterisks' % (L['pg'], t.count('*')))
    a, b = [x.strip() for x in t.split('*')]
    return dict(L, l=hd + [a]), dict(L, l=[b])
def saint_lessons(X):
    """{2: ..., 3: ...} (or {3: ...}) by what the entry prints for Paschaltide, and its own responsories"""
    u = X['u']; bl = X['bl']
    if X['key'] in XTRA:          # Joseph's ruling (17 Dec 2026): until the proper lessons are found, those of the Common, with a note
        C_ = Z.CM(X['fam'])['C']; n_ = ('the proper lessons ij and iij of %s (Ordo S.O.P. 1944, 27 April: "Lect. 2-a et 3-a propr.") are in none of our books: the Sermon of the Common of a Virgin not a '
                                        'Martyr (pp. 112*-115*) in their place (Joseph\'s ruling, 17 Dec 2026)' % X['title'])
        X['lrub'] = None
        return {2: noted(C_['L'][4], n_), 3: noted(C_['L'][5], n_)}, {}
    rub = next((b for b in bl if re.match(r'^TEMPORE PASCHALI,? Lecti', b['t'])), None)
    n2 = u.get('n2'); R = {}
    if rub is None and n2 is None:
        src = u.get('n1') or bl
        src = [b for b in src if not re.match(r'^(Lectio j et Lectio|RR?\. ut infra)', b['t'])]
        k = [b for b in src if re.match(LESS, b['t'])]
        if len(k) == 2: L = relesson(src, [2, 3])
        elif len(k) == 1: L = relesson(src, [3])
        elif len(k) == 3: L = relesson(src, [1, 2, 3])
        else: nh('the entry %s prints %d lessons in the Nocturn' % (X['lab'], len(k)))
        rs = [b for b in src if re.match(r'^R\.\s*[ijvx]+\.', b['t'])]
        for n, p in zip([2, 3] if len(rs) == 2 else [1, 2, 3] if len(rs) == 3 else [], [Z.piece_after(src[src.index(b):], r'^R\. ', stop=Z.STOP) for b in rs]):
            R[n] = dict(p, l=[re.sub(r'^R\.\s*[ijvx]+\.', 'R. %s.' % Z.ROMN[n], p['l'][0])])
        X['lrub'] = None
        return L, R
    if rub is None: nh('the entry %s has no rule for Paschaltide' % X['lab'])
    rt = re.sub(r'\s+', ' ', rub['t']); i = bl.index(rub)
    if not rt.endswith('.') and i + 1 < len(bl): rt += ' ' + re.sub(r'\s+', ' ', bl[i + 1]['t'])
    note = '"%s" (%s)' % (rt.rstrip('.'), cite([rub['pg']], False))
    LL = relesson(n2, [4, 5, 6])
    star = lambda p: dict(p, l=[re.sub(r'\s+\*\s+', ' ', l) if not l.startswith('<r>') else l for l in p['l'] if l.strip() not in ('<r>*</r>', '*')])
    m = re.search(r'ij et iij erunt (iv|v|vj) et (v|vj)\b', rt)
    num = {'iv': 4, 'v': 5, 'vj': 6}
    if m: L = {2: star(LL[num[m.group(1)]]), 3: star(LL[num[m.group(2)]])}
    elif re.search(r'tres (Lectiones|suprapositæ)', rt):
        al = P([x for n in (4, 5, 6) for x in LL[n]['l'] if not x.startswith('<r>')], [p for n in (4, 5, 6) for p in LL[n]['pg']])
        ht = [x for x in LL[4]['l'] if x.startswith('<r>')]
        t = ' '.join(al['l'])
        if t.count('*') != 1: raise SystemExit('%s: the three lessons carry %d asterisks' % (X['lab'], t.count('*')))
        a, b = split_star(al); L = {2: dict(a, l=ht + a['l']), 3: b}
    elif re.search(r'prima Lectio de II Nocturno', rt): a, b = split_star(LL[4]); L = {2: a, 3: b}
    else: raise SystemExit('%s: the rule not understood: %s' % (X['lab'], rt))
    return {k: noted(v, note if k == 2 else None) for k, v in L.items()}, R
EVS = {}
def gospel(X):
    """AD PRETIOSA: the Gospel the entry prints; a cue "Evangelium Ego sum vitis vera, ut heri": the one printed there"""
    b = X['u'].get('pret') or []
    if not b:
        i = Z.find(X['bl'], r'^Ad Pretiós[ae],? dicatur hoc Evang')
        b = X['bl'][i + 1:] if i is not None else []
    c = next((x for x in X['bl'] if re.match(r'^(Ad Pretiós[ae] )?Evangelium [A-Z].*, ut (heri|supra)', x['t'])), None)
    if c is not None:
        inc = re.match(r'^(?:Ad Pretiós[ae] )?Evangelium (.*?), ut', c['t']).group(1)
        for lab in sorted(Z.lix()):
            if not '04-09' <= lab[:5] <= '05-18': continue
            for x in Z.unit_blocks(lab):
                if A.plainl(inc) in A.plainl(x['t']) and 'In illo témpore' in x['t']:
                    Y = {'u': parts(Z.unit_blocks(lab)), 'bl': Z.unit_blocks(lab)}
                    g = gospel(Y)
                    if g: return noted(g, '"%s" (%s)' % (c['t'].rstrip('.'), cite([c['pg']], False)))
        raise SystemExit('%s: the Gospel "%s" not found' % (X['lab'], inc))
    t = Z.join_blocks([x for x in b if x['t'].strip() != 'Evangelium'])
    t = re.sub(r'^Evangelium\s*', '', t)
    m = re.match(r'^(Secúndum .*?)\s*(In illo témpore.*)$', t)
    if not m: return None
    return P(['<r>%s</r>' % m.group(1).strip(), re.sub(r'\s*Tu autem\.?( Dómine\.?)?$', ' Tu autem Dómine.', m.group(2))], [x['pg'] for x in b])

def noct_gospel(L, why):
    """the Gospel begun at the first lesson, read at Pretiosa as the book does with the Gospels it prints there (their first verse)"""
    i = next(k for k, x in enumerate(L['l']) if x.startswith('<r>Homil'))
    return P([re.sub(r'\s*Et réliqua\.?$', '', x) for x in L['l'][:i]], L['pg'][:1], note=why)
PRN = '"De Evangelio occurrente legendum est omnibus diebus Dominicis ... semper legatur de Evangelio festi" (p. 395, pdf 473): the Gospel as the Nocturn gives it ("Evangelium ..., ut in Nocturno", p. 667, pdf 745; "ut in Festo", p. 663, pdf 741)'

# ------------------------------------------------------------------ the Office of a Saint from the Common (below Totum Duplex II classis)
def cfam(fam):
    if fam in FAM9: return C9(FAM9[fam])
    if fam in VFAM: return CV(fam)
    nh('no Paschal Common for the quality %s' % fam)
PL = {'04-26': dict(nom='Domínicus et Gregórius')}
R2604 = ('"Cetera de Comm. unius Confessoris Temporis Paschalis præter sequentia ac præter Capitula, VV. et RR. Horarum, quæ sumenda sunt de Communi Plurimorum Martyrum, '
         'pag. 68*" (p. 1243, pdf 1321)')
def own_v1(X):
    """BB. Dominic and Gregory (26 April, pp. 1242-1244): the pieces of I Vespers printed for the two Saints"""
    u = X['bl']; f = lambda rx: next(b for b in u if re.match(rx, b['t'])); one = lambda b: re.sub(r'\s+', ' ', b['t']).strip()
    c = u.index(f(r'^Capitulum Hebr')); r, v, m = f(r'^R\. De ore'), f(r'^V\. Oráte'), f(r'^Ad Magnificat Ant')
    return {'cap': P(['<r>Hebr. 11</r>', one(u[c + 1])], [u[c + 1]['pg']]), 'resp': al_R(P([one(r)], [r['pg']]), last=True), 'V': al_V(P([one(v)], [v['pg']])),
            'magn': al_ant(P([one(m)], [m['pg']]))}
def saint_office(date, e):
    X = entry(e['key'], e['title'], date); w = week(date); f = Z.wd(date)
    fam = X['fam']
    if X['oratio'] is None: nh('no prayer read in the entry %s' % X['lab'])
    C = dict(cfam(fam))
    own = X['u']
    L, R = saint_lessons(X)
    O = {'X': X, 'C': C, 'names': X['names'], 'oratio': X['oratio'], 'questions': []}
    O['noct'] = noct_tp(date); O['inv'] = C['inv']
    O['hymn_mat'] = C.get('mat_hymn') or C['v1_hymn']
    sL, sR = scripture(w, D.fromisoformat(date).weekday()) if not 1 in L else (None, None)
    RS = virg_resps(fam, date) if fam in VFAM else C['R']
    hom = displaced(date)
    O['L'] = dict(L); O['R'] = {}
    if hom and 1 not in L: O['L'][1], O['R'][1] = hom[0], hom[1]; O['hom'] = hom[2]
    elif 1 not in L: O['L'][1] = noted(sL[0], '"Lectio j de Feria currenti": ' + '§ XII.10 (p. [24]): "ex tribus dicendis Lectionibus prima tantum cum suo Responsorio de Feria aut Homilia currenti sumenda sit"'); O['R'][1] = sR[0]
    if 2 not in L: O['L'][2] = sL[1]; O['R'][2] = sR[1]
    for j in (2, 3):
        if j in L: O['R'][j] = al_R(R[j], last=j == 3) if j in R else RS[j]
    vv = X.get('Vall')
    O['ante'] = vv or C['ante_laudes']
    for k in ('laud_cap', 'laud_hymn', 'laud_V', 'bened'): O[k] = C[k]
    O['hours'] = {hk: C[hk] for hk in ('tert', 'sext', 'non')}
    if X['lab'] == '04-26':
        n = R2604; M = json.loads(json.dumps(CV('PM'), ensure_ascii=False, default=str).replace(json.dumps(VRUB, ensure_ascii=False)[1:-1], json.dumps(S3, ensure_ascii=False)[1:-1])); W1 = own_v1(X)
        O['ante'] = noted(W1['V'], '"Ante Laudes V. Oráte pro nobis beáti Domínice et Gregóri" (p. 1244, pdf 1322)'); O['laud_cap'] = noted(M['laud_cap'], n); O['laud_V'] = noted(M['laud_V'], n)
        O['hours'] = {hk: {q: noted(M[hk][q], n) for q in ('cap', 'rbr', 'V')} for hk in ('tert', 'sext', 'non')}
    O['pretiosa'] = gospel(X)
    O['ps'] = 'feria'
    return O
def displaced(date):
    """the Homily of the Sunday or of the Rogations read on this day (§ VII, p. [20]; p. 652, pdf 730): (lesson j, R. j, Gospel)"""
    w = week(date); d = D.fromisoformat(date)
    E = Z.eng
    if w == 5 and d.weekday() == 1:              # p. 652 (pdf 730)
        mon = E((d - datetime.timedelta(days=1)).isoformat())
        if mon['cls'] in ('TD1', 'TD2') and E(date)['cls'] not in ('TD1', 'TD2'):
            bl = feria_bl(5, 0); r = A.first(Z.blocks(730, 730), r'^¶ Si Festum Totum Duplex I et II classis')
            L = Z.nlessons([b for b in bl if not re.match(r'^R\.? ?R\.? ', b['t'])], 1)
            R = scripture(5, 1)[1][0]
            n = '"%s" (p. 652, pdf 730)' % r['t'].lstrip('¶ ')
            return noted(L[0], n), noted(R, n), None
    sun = E((d - datetime.timedelta(days=(d.weekday() + 1) % 7)).isoformat())
    if w in (2, 3, 4) and d.weekday() != 6 and sun['kind'] != 'temporal':
        rank = {'FER': 0, 'BVM': 0, '3L': 1, 'S': 2, 'SD': 3, 'D': 4, 'INOCT': 2, 'OCTD': 5, 'TD': 5, 'TD2': 9, 'TD1': 9}
        best = None; s0 = D.fromisoformat(sun['date'])
        for i in range(1, 7):
            x = E((s0 + datetime.timedelta(days=i)).isoformat())
            if best is None or rank[x['cls']] < best[0]: best = (rank[x['cls']], x['date'])
        if best[1] == date:
            u = sunday_u(w)
            n = ('the Homily of the Sunday impeded by a feast: § VII (p. [20], pdf 40): "ut pro transferenda Homilia dominicali semper dies minus solemnis eligatur '
                 'respectivæ hebdomadæ; in paritate die priore legatur"; n. 3 "Tempore Paschali in Festis I tantum Lectio ... dicuntur de ipsa Homilia"; n. 4 "Homilia '
                 'dominicalis transferenda semper dicatur cum suis propriis Responsoriis"')
            return noted(u['L'][0], n), noted(u['R'][1], n), None
    return None

# ------------------------------------------------------------------ the greater feasts (§ XII.3; p. 125*, pdf 2025)
def season_select(bl, ph):
    """a hymn printed with its two last strophes "Tempore Resurrectionis" and "Tempore Ascensionis": the pair of the season"""
    out = []; cur = None
    for b in bl:
        t = b['t'].strip()
        t = re.sub(r'^(X|℣)\.? (?=[A-Z])', 'V. ', t); t = re.sub(r'^V (?=[A-Z][a-zæ])', 'V. ', t); t = re.sub(r'^AD 1 VESPERAS', 'AD I VESPERAS', t)
        if re.match(r'^¶ Ultima Stropha utroque Tempore', t): cur = None; continue         # SS. Corona Spinea (pp. 1236, 1239): the last strophe said in either time
        m = re.match(r'^¶? ?(?:Penultima Stropha )?Tempore (Resurrectionis|Ascensionis)(?! et ):?\.?\s*(.*)$', t, re.S)
        if m:
            cur = 'res' if m.group(1)[0] == 'R' else 'asc'; t = m.group(2).strip()
            if not t: continue
        elif cur and (b['cat'] == 'Section-header' or re.match(r'^(V\.|Ad |¶|Duæ|Oratio|Ant|R\.)', t)): cur = None
        if cur and cur != ph: continue
        ps = [t]
        if re.search(r'Amen\. V\. ', t): ps = [x for x in re.split(r' (?=V\. [^—]*?R\. )| (?=Ad (?:Benedictus|Magnificat) Ant\.)| (?=Oratio [A-Z])| (?=AD PRETIOSA)|(?<=PRETIOSA) ', t) if x]     # several pieces read into one block (p. 1274, pdf 1352)
        elif re.match(r'^Capitulum .*\but in\b.*\. R\. ', t): ps = re.split(r' (?=R\. )', t, maxsplit=1)
        elif re.match(r'^R\. [^.*—]+\. V\. ', t) and 'Glória' not in t: ps = re.split(r' (?=V\. )', t, maxsplit=1)
        for x in ps:
            if re.match(r'^Oratio [A-Z]', x): out.append(dict(b, t='Oratio', cat='Section-header')); x = x[7:]
            out.append(dict(b, t=x, cat='Section-header' if x == 'AD PRETIOSA' else b['cat']))
    return out
BIGS = {}
NOMS = {}
def big_x(key, title, date, late=False):
    """the pieces the Proper prints for a greater feast, in sancti24's fp form, those missing from the detection found by hand rules"""
    ph = phase(date, late); ck = (key, ph)
    if ck in BIGS: return BIGS[ck]
    X = dict(entry(key, title, date)); base = None
    bl = X['bl']
    rt = next((b for b in bl if re.match(r'^Omnia ut die 1 Aprilis in Impressione', b['t'])), None)
    if rt is not None:          # S. Catharina, 30 April: the Office of 1 April with its own Nocturn
        base = '04-01'; bb = Z.unit_blocks(base)
        X['cue'] = '"%s" (%s)' % (rt['t'].rstrip(' :'), cite([rt['pg']], False))
    def fp_of(blocks_):
        b2 = season_select(blocks_, ph)
        u = parts(b2)
        if 'v1' not in u and any(re.search(r'^Super Psalmos (de Dominica )?Ant', b['t']) for b in u['head']): u['v1'] = u['head']
        h = {}
        o = next((Z.piece_oratio(u[k]) for k in ('laud', 'head', 'v1') if k in u and Z.piece_oratio(u[k])), None)
        if o: h['oratio'] = o
        fp = Z.fp_unit(u, h); fp['u'] = u; fp['bl'] = b2
        if u.get('v1'):
            r1 = rr_read(u['v1'], r'^R\. (?=[A-ZÁÉÍÓÚÆ])'); fp['v1']['resp'] = next((x for x in r1 if re.search(r'\sV\.\s', x['l'][0])), None)
            vb = [b for b in u['v1'] if not (re.match(r'^V\. ', b['t']) and '—' in b['t'])]; fp['v1']['V'] = v_read(vb)
        if u.get('laud'): fp['laud_V'] = v_read(u['laud'])
        if u.get('v2'):
            fp['v2']['V'] = v_read(u['v2']); c_ = fp['v2']['cap']; m_ = re.search(r'\bV\. ([^,]*)', c_['l'][0]) if c_ is not None and c_.get('cue') else None
            if m_ and fp['v2']['V'] is not None and not Z.plainl(fp['v2']['V']['l'][0][3:]).startswith(Z.plainl(m_.group(1))[:12]):      # the V. named with the chapter "ut in j Vesperis"; the next one printed is a Memoria's
                if fp['v1']['V'] is None or not Z.plainl(fp['v1']['V']['l'][0][3:]).startswith(Z.plainl(m_.group(1))[:12]): raise SystemExit('II Vespers: the V. %r not found' % m_.group(1))
                fp['v2']['V'] = fp['v1']['V']
        if u.get('n1'): fp['noct'][0]['V'] = v_read([b for b in u['n1'] if '—' not in b['t']])
        for hk in ('tert', 'sext', 'non'):
            if fp['hours'].get(hk) and u.get(hk): fp['hours'][hk]['V'] = v_read([b for b in u[hk] if not re.search(r'^R\. .*Glória\b|Glória\. ', b['t'])])
        if X['key'] == 'Asc' and Z.find(u['laud'], r'^Act\. I') > Z.find(u['laud'], r'^Oratio\b'):               # p. 660 (pdf 738): the reader set the chapter and the first strophes of the hymn after the prayer
            q = u['laud']; i = next(k for k, b in enumerate(q) if b['t'].startswith('Primum quidem sermónem')); c = next(k for k, b in enumerate(q) if re.match(r'^Act\. I', b['t']))
            fp['laud_cap'] = P(['<r>Act. 1</r>', re.sub(r'\s+', ' ', q[i]['t'])], [738], note='the reader\'s order of the columns set right (p. 660, pdf 738)')
            h1 = next(b for b in q if b['t'].startswith('Tu Christe nostrum')); h2 = next(k for k, b in enumerate(q) if b['t'].startswith('Hinc te precántes')); am = next(k for k in range(h2, len(q)) if re.search(r'Amen\.?$', q[k]['t'].strip()))
            ls, pg_ = A.lines_of([h1] + q[h2:am + 1]); fp['laud_hymn'] = P(ls, [738], note='the reader\'s order of the columns set right (p. 660, pdf 738)')
            fp['oratio'] = Z.piece_oratio(q[:c])
        if fp['ante_laudes'] is None:
            i = next((k for k, b in enumerate(b2) if re.match(r'^Ante Laudes', b['t']) ), None)
            if i is not None: fp['ante_laudes'] = Z.P([Z.join_blocks([b2[i]] + ([b2[i + 1]] if not re.search(r'R\. .*allel', b2[i]['t']) else []))], [b2[i]['pg']])
        if fp['laud_ants'] is None and 'laud' in u:
            q = [dict(b, t=re.sub(r'^([1-5I])\.? (?=[A-ZÁÉ])', r'\1. ', b['t'])) for b in u['laud']]; fp['laud_ants'] = Z.lauds_ants5(q)
        return fp
    if key == 'S0325':
        it = Z.find(bl, r'^TEMPORE PASCHALI, in Annuntiatione'); cut = bl[it:]; bl = bl[:it]; X['cue'] = None
    fp = fp_of(bl)
    if key == 'S0325':
        fp['ln'] = parts([b for b in cut if not b['t'].startswith('Benedictio ')])['n1']; fp['noct'][0]['V'] = v_read(fp['ln'])
        fp['nt'] = '"%s %s" (%s)' % (re.sub(r'\s+', ' ', cut[0]['t']), re.sub(r'\s+', ' ', cut[1]['t'] + ' ' + cut[2]['t']), cite([cut[0]['pg']], False))
        bb_ = [b for b in cut if b['t'].startswith('Benedictio ')]
        fp['bened3'] = [(re.sub(r'^Benedictio\s*|\s*R\. Amen\.$', '', re.sub(r'\s+', ' ', b['t'])), cite([b['pg']])) for b in bb_]
    if base:
        f1 = fp_of(bb)
        for k, v in fp.items():
            if k == 'noct': f1['noct'] = v
            elif k in ('u', 'bl'): pass
            elif v and not (isinstance(v, dict) and not any(v.values())): f1[k] = v
        f1['u1'] = fp['u']; fp = f1
        X['oratio'] = fp['oratio']
    fp['X'] = X; X['oratio'] = X['oratio'] or fp['oratio']
    BIGS[ck] = fp
    return fp
RUBH = r'^(Hic genuflectatur|Prædictæ duæ ultimæ)'
def hyclean(p):
    """a hymn piece without the rubrics read among its strophes; "Hic genuflectatur usque ad ..." kept as a rubric"""
    if p is None or p.get('cue'): return p
    out = []
    for l in p['l']:
        if l.startswith('Prædictæ duæ ultimæ'): continue
        out.append('<n>%s</n>' % l if re.match(RUBH, l) else l)
    return dict(p, l=out)
def tpp(p):
    """a piece printed for either time: "T. P. Allelúia" -> Allelúia"""
    if p is None: return None
    return dict(p, l=[tpclean(l) if not l.startswith('<r>') else l for l in p['l']])
def own_or(p, c, kind):
    """the Proper's piece, with its Allelúia; else the Common's"""
    if p is not None and not p.get('cue'):
        p = tpp(p)
        return al_V(p) if kind == 'V' else al_ant(p) if kind == 'A' else p
    return c
def incipit(c): return Z.plainl(re.sub(r'^(Capitulum|Hymnus|R\.|V\.)\s*', '', re.sub(r',? (et |ut |de |cum ).*$', '', c))).split()[:2]
def cued(p, cands, what):
    """a cue printed in the Proper, filled by the piece it names among cands (the same first words)"""
    t = p['l'][0]; w = incipit(t)
    for c in cands:
        if c is None or c.get('cue'): continue
        body = Z.plainl(re.sub(r'^(<r>[^<]*</r>\s*|(V|R)\.\s*)', '', '\n'.join(l for l in c['l'] if not l.startswith('<r>'))))
        if w and body.startswith(' '.join(w)): return noted(c, '"%s" (%s)' % (re.sub(r'\s+', ' ', t).rstrip('.'), cite(p['pg'], False)))
    raise SystemExit('%s: the cue %r names none of the pieces at hand' % (what, t[:70]))
def fams_of(X):
    f = X['fam']
    if f in FAM9: return C9(FAM9[f]), {'CNP': 'CNP', 'DOC': 'CP', 'ABB': 'CP'}.get(f, f)
    if f in VFAM: return CV(f), f
    return None, None
MATPS = {}
def big_psalms(date, fp):
    """(psalms, antiphons or one antiphon, V) of the one Nocturn"""
    X = fp['X']; C, cf = fams_of(X); u = fp['u']; n0 = fp['noct'][0]; n1 = (fp.get('u1') or u).get('n1', [])
    f = Z.wd(date); note = None
    printed = Z.common_psalms(n1) if any(re.match(r'^Psalmus \d', b['t']) for b in n1) else None
    if X['fam'] in ('AP', 'EV'):
        nn = {'dom': 0, 'f2': 0, 'f5': 0, 'f3': 1, 'f6': 1, 'f4': 2, 'sab': 2}[f]
        keys = [k for k, _, _ in Z.CM('AP')['mat'][nn][0]]; V = al_V(Z.CM('AP')['mat'][nn][1])
        r = next(b for b in X['bl'] if 'tres Psalmi et V' in b['t'])
        note = '"%s" (%s): Dominica, Feria ij and v the I Nocturn, Feria iij and vj the II, Feria iv and Sabbato the III (p. 390, pdf 468; the Paschal Common of 1909)' % (re.search(r'In Nocturno tres Psalmi et V\..*$', re.sub(r'\s+', ' ', r['t'])).group(0).rstrip('.'), cite([r['pg']], False))
        return keys, noted(C['mat_ant'], note), noted(V, note)
    V = own_or(n0['V'], None, 'V') or own_or(v_read([b for b in n1 if '—' not in b['t']]), None, 'V')
    if X['key'] == 'S0325':
        keys = [k for k, _, _ in Z.common_psalms(parts(Z.blocks(1901, 1904))['n1'])]; ants = n0['ants']; V = al_V(tpp(n0['V']))
        note = fp['nt'] + '; the psalms of the I Nocturn "In Festis B. Mariæ Virginis" (pp. 2*-3*, pdf 1902-1903)'
        if len(keys) != 3: raise SystemExit('%s: %d psalms in the I Nocturn of Our Lady' % (date, len(keys)))
    elif printed:
        keys = [k for k, _, _ in printed]; ants = n0['ants'] or [a for _, a, _ in printed]
    else:
        ref = next((b for b in (fp.get('u1') or u).get('n1', []) if re.search(r'Psalm(i|us).*de Communi unius (\w+)|de Communi Confess', re.sub(r'\s+', ' ', b['t']))), None)
        if ref is None: raise SystemExit('%s: the psalms of Matins not named' % date)
        g = re.search(r'Communi (?:unius )?(\w+)', re.sub(r'\s+', ' ', ref['t'])).group(1)[:5]
        keys = [k for k, _, _ in Z.CM({'Marty': 'MP', 'Confe': 'CP', 'Virgi': 'VM'}[g])['mat'][0][0]]; ants = n0['ants']
        note = '"%s" (%s)' % (re.search(r'Psalm.*$', re.sub(r'\s+', ' ', ref['t'])).group(0).rstrip('.'), cite([ref['pg']], False))
    if V is None: raise SystemExit('%s: the versicle of the Nocturn not found' % date)
    if ants and all(ants) and len(ants) == 3: return keys, [noted(al_ant(tpp(a)), note if i == 0 else None) for i, a in enumerate(ants)], V
    one = next((b for b in n1 if re.match(r'^(Super Psalmos )?Ant\.', b['t'])), None)
    if one is None and ants and any(ants): a = next(x for x in ants if x)
    elif one is None: raise SystemExit('%s: no antiphon at Matins' % date)
    else: a = P([re.sub(r'\s*Psalm(us|i) .*$', '', A.ant_text(re.sub(r'^Super Psalmos\s*', '', re.sub(r'\s+', ' ', one['t']))))], [one['pg']])
    return keys, noted(al_ant(tpp(a)), note), V
def big_lessons(fp):
    """the three lessons and responsories in Paschaltide"""
    X = fp['X']; u = fp.get('u1') or fp['u']; bl = X['bl']
    r = next((b for b in bl if re.match(r'^TEMPORE PASCHALI,? ad Matutinum', b['t'])), None)
    if r is not None:
        m = re.search(r'Tres Lectiones erunt j, (iv|v),? et (v|vj)\b.*?cum tribus ultimis RR', re.sub(r'\s+', ' ', r['t']))
        if not m: raise SystemExit('%s: the Paschal rule not read: %r' % (X['lab'], r['t'][:200]))
        num = {'iv': 4, 'v': 5, 'vj': 6}; LL = {**relesson(u['n1'], [1, 2, 3]), **relesson(u['n2'], [4, 5, 6])}
        RR = Z.nresps(u['n3'], 7); n = '"%s" (%s)' % (re.sub(r'\s+', ' ', m.group(0)), cite([r['pg']], False))
        L = {1: noted(LL[1], n), 2: LL[num[m.group(1)]], 3: LL[num[m.group(2)]]}
        return {k: dict(v, l=[x for x in v['l'] if x.strip() not in ('<r>*</r>', '*')]) for k, v in L.items()}, {j: al_R(tpp(RR[6 + j]), last=j == 3) for j in (1, 2, 3)}
    ln = fp.get('ln') or u['n1']
    L = relesson(ln, [1, 2, 3])
    rs = rr_read(ln)
    if len(rs) != 3: raise SystemExit('%s: %d responsories' % (X['lab'], len(rs)))
    R = {j: al_R(tpp(dict(r, l=[re.sub(r'^R\.\s*[ijvxIJVX]+[.:]?', 'R. %s.' % Z.ROMN[j], r['l'][0])])), last=j == 3) for j, r in enumerate(rs, 1)}
    return L, R
def big_pieces(fp, late):
    """capitula, hymns, versicles and antiphons of Lauds and Vespers, the Proper's first"""
    X = fp['X']; C, cf = fams_of(X); C = C or {}
    Q = {}; v1 = fp['v1']
    Q['v1_cap'] = cued(v1['cap'], [fp['laud_cap'], C.get('v1_cap')], 'cap') if v1['cap'] and v1['cap'].get('cue') else v1['cap'] or C.get('v1_cap')
    Q['v1_hymn'] = cued(v1['hymn'], [C.get('v1_hymn')], 'hymn') if v1['hymn'] and v1['hymn'].get('cue') else v1['hymn'] or C.get('v1_hymn')
    Q['v1_resp'] = al_R(tpp(v1['resp']), last=True) if v1['resp'] else C.get('v1_resp')
    vv = v1['V']
    if vv is not None and not re.search(r'\sR\. ', vv['l'][0]): vv = None       # a cue ("V. In omnem terram.", 1 May)
    Q['v1_V'] = own_or(vv, C.get('v1_V'), 'V'); Q['v1_magn'] = own_or(v1['magn'], C.get('v1_magn'), 'A'); Q['v1_ant'] = own_or(v1['ant'], C.get('v1_ant'), 'A')
    lc, lh = fp['laud_cap'], fp['laud_hymn']
    Q['laud_cap'] = cued(lc, [Q['v1_cap'], C.get('laud_cap')], 'cap') if lc and lc.get('cue') else lc or C.get('laud_cap')
    if lh is None and lc and lc.get('cue') and 'Hymnus' in lc['l'][0]: lh = P([lc['l'][0][lc['l'][0].index('Hymnus'):]], lc['pg'], cue=True)
    Q['laud_hymn'] = cued(lh, [Q['v1_hymn'], C.get('laud_hymn')], 'hymn') if lh and lh.get('cue') else lh or C.get('laud_hymn')
    Q['laud_V'] = own_or(fp['laud_V'], C.get('laud_V'), 'V'); Q['bened'] = own_or(fp['bened'], C.get('bened'), 'A')
    hm = fp['hymn_mat']
    Q['hymn_mat'] = cued(hm, [Q['v1_hymn']], 'hymn') if hm and hm.get('cue') else hm or Q['v1_hymn']
    v2 = fp['v2']; c2 = v2['cap']; n2 = '"%s" (%s)' % (re.sub(r'\s+', ' ', c2['l'][0]).rstrip('.'), cite(c2['pg'], False)) if c2 and c2.get('cue') else None
    Q['v2_cap'] = Q['v1_cap'] if c2 is None else noted(Q['v1_cap'], n2) if n2 else c2
    Q['v2_hymn'] = v2['hymn'] if v2['hymn'] and not v2['hymn'].get('cue') else noted(Q['v1_hymn'], n2) if n2 else Q['v1_hymn']
    Q['v2_V'] = own_or(v2['V'] if v2['V'] and re.search(r'\sR\. ', v2['V']['l'][0]) else None, noted(Q['v1_V'], n2) if n2 else Q['v1_V'], 'V')
    Q['v2_magn'] = own_or(v2['magn'], C.get('v2_magn'), 'A'); Q['v2_ant'] = own_or(v2['ant'], C.get('v2_ant'), 'A')
    Q['oratio'] = X['oratio'] or fp['oratio']
    for k in ('v1_hymn', 'v2_hymn', 'laud_hymn', 'hymn_mat'): Q[k] = hyclean(Q[k])
    for k, v in Q.items():
        if v is None: raise SystemExit('%s: no %s' % (X['lab'], k))
    return Q
def big_office(date, e):
    fp = big_x(e['key'], e['title'], date); X = fp['X']; C, cf = fams_of(X); C = C or {}
    Q = big_pieces(fp, False)
    O = {'names': X['names'], 'oratio': Q['oratio'], 'X': X, 'C': C, 'ps': 'festal', 'questions': [], 'bened3': fp.get('bened3')}
    inv = fp['inv']
    O['inv'] = dict(tpp(inv), l=[al1(re.sub(r'\s+', ' ', tpclean(inv['l'][0])))]) if inv else C['inv']
    O['hymn_mat'] = Q['hymn_mat']; O['noct'] = big_psalms(date, fp); O['L'], O['R'] = big_lessons(fp)
    O['ante'] = al_V(tpp(fp['ante_laudes'])) if fp['ante_laudes'] else C['ante_laudes']
    la = fp['laud_ants'] or C.get('laud_ants')
    if not la or len(la) != 5: raise SystemExit('%s: the five antiphons of Lauds not found' % X['lab'])
    O['laud_ants'] = [al_ant(tpp(a)) for a in la]
    O['laud_note'] = 'p. 125* (pdf 2025): "Ad utrumque Completorium, ad Laudes et Horas minores sumuntur Psalmi Dominicæ, ad Primam tamen Psalmi ut in Festis, pag. 27"; § XII.3 (p. [22])'
    for k in ('laud_cap', 'laud_hymn', 'laud_V', 'bened'): O[k] = Q[k]
    H = {}
    for hk in ('tert', 'sext', 'non'):
        hp = fp['hours'].get(hk) or {}; Ch = C.get(hk) or {}
        cap = hp.get('cap'); x = {}
        if cap is not None and cap.get('cue') and not re.search(r'\but\b|de Comm', cap['l'][0]): cap = cap_split(fp['u'][hk])
        x['cap'] = cued(cap, [Q['laud_cap'], Q['v1_cap']] + [Ch.get('cap')], 'cap') if cap is not None and cap.get('cue') else cap or Ch.get('cap') or Q['laud_cap']
        rb = hp.get('rbr')
        if rb is not None and re.search(r'\sV\.\s', rb['l'][0]): x['rbr'] = al_br(tpp(rb))
        elif rb is not None: x['rbr'] = noted(Z.cue_ok(rb['l'][0], Ch['rbr'], 'R. br.'), '"%s" (%s)' % (rb['l'][0], cite(rb['pg'], False)))
        else: x['rbr'] = Ch['rbr']
        vv = hp.get('V')
        x['V'] = al_V(tpp(vv)) if vv is not None and re.search(r'\sR\. ', vv['l'][0]) else Ch['V']
        H[hk] = x
    O['hours'] = H; O['pretiosa'] = gospel({'u': fp['u'], 'bl': fp['bl'], 'lab': X['lab']})
    if O['pretiosa'] is None and any(x.startswith('<r>Homil') for x in O['L'][1]['l']): O['pretiosa'] = noct_gospel(O['L'][1], PRN)
    return O
def cap_split(bl):
    """"Capitulum I Cor. I" | text"""
    i = Z.find(bl, r'^Capitulum'); t = bl[i]['t']; nx = bl[i + 1]
    return P(['<r>%s</r>' % re.sub(r'^Capitulum\s*', '', t).strip(), re.sub(r'\s+', ' ', nx['t'])], [bl[i]['pg'], nx['pg']])
def vo_big(e, which, date, on=None):
    on = on or date; late = True
    fp = big_x(e['key'], e['title'], on, late); X = fp['X']; C, cf = fams_of(X); Q = big_pieces(fp, True)
    VO = {k: Q['%s_%s' % (which, k)] for k in ('cap', 'hymn', 'V', 'magn', 'ant')}
    VO.update(oratio=Q['oratio'], names=X['names'], two=True, fam=X['fam'], X=X, big=True)
    if which == 'v1':
        VO['resp'] = Q['v1_resp']
        keys = [k for k, _, _ in A.section_psalms(SEC[('dom', 'vesp1td')], 'pa') if not k.startswith('C:')]
        if len(keys) != 5: raise SystemExit('I Vespers of a Totum Duplex: %d psalms' % len(keys))
        VO['ps'] = (keys, VO['ant'], TDV1)
    else:
        sp = next((b for b in fp['u'].get('v2', []) if re.search(r'^Super Psalmos Ant', b['t'])), None)
        t = re.sub(r'\s+', ' ', sp['t']) if sp else ''
        n = '"%s" (%s)' % (re.search(r'Psalm(us|i) .*$', t).group(0).rstrip('.'), cite([sp['pg']], False)) if sp and re.search(r'Psalm(us|i) ', t) else 'the psalms of the Common, II Vespers (§ XII.3, p. [22])'
        if re.search(r'ut in Epiphania', t): keys = [Z.ps_keys(x) for x in (109, 110, 111, 112, 116)]
        elif re.search(r'Festo S\. Gabrielis', t): keys = [Z.ps_keys(x) for x in (109, 110, 111, 112, 137)]; n += '; Psalms 109, 110, 111, 112 and 137, printed there (pp. 1179-1181, pdf 1257-1259)'
        else: keys = [k for k, _, _ in Z.CM({'AP': 'AP', 'EV': 'AP', 'M': 'MP', 'C': 'CP'}.get(FAM9.get(X['fam']), 'VM'))['v2']]
        if len(keys) != 5: raise SystemExit('%s II Vespers: %d psalms' % (X['lab'], len(keys)))
        VO['ps'] = (keys, VO['ant'], n)
    return VO

# ------------------------------------------------------------------ the Season
def low_sunday(date, e):
    """the Sunday in Albis, the octave day of Easter (pp. 620-623, pdf 698-701)"""
    import proper24 as PR, season24 as SE
    O = dict(sunday_office(date, e)); bl = sunday_u(1)['bl']; SB = SE.easter_sunday_bl()
    inv = A.first(bl, r'^Invitatorium Allelúia, Surréxit'); it = re.sub(r'\s*Hoc Invitatorium dicatur.*$', '', inv['t'])
    O['inv'] = P([it], [inv['pg']], note='"%s" (p. 620, pdf 698)' % inv['t'][len(it):].strip())
    # Matins: "Psalmi, Antiph. et Versiculus ut in die Paschæ, pag. 593"
    cue = A.first(bl, r'^Psalmi, Antiph\. et Versiculus ut in die Paschæ')
    k0 = Z.find(SB, r'^IN NOCTURNO'); kv = Z.find(SB, r'^V\. Resurréxit Dóminus', k0)
    ants = [b for b in SB[k0:kv] if b['t'].startswith('Ant. ')]; nums = [re.match(r'^Psalmus (\d+|I)$', b['t']) for b in SB[k0:kv]]
    keys = [PR.pkeys(1 if m.group(1) == 'I' else int(m.group(1))) for m in nums if m]
    if len(ants) != 3 or len(keys) != 3: raise SystemExit('%s Matins: %d antiphons, %d psalms' % (date, len(ants), len(keys)))
    O['noct'] = (keys, [P([A.ant_text(b['t'])], [b['pg']]) for b in ants], P([SB[kv]['t']], [SB[kv]['pg']])); O['noct_note'] = '"%s" (p. 620, pdf 698)' % cue['t']
    a5 = Z.lauds_ants5(bl)
    if not a5 or len(a5) != 5: raise SystemExit('%s Lauds: the five antiphons not read' % date)
    O['ps'] = 'own'; O['laud_ants'] = a5; O['laud_note'] = '"AD LAUDES ET PER HORAS ANTIPHONÆ ... Psalmus Dóminus regnávit, cum ceteris, p. 11" (p. 621, pdf 699)'
    return O
def sunday_office(date, e):
    w = week(date); u = sunday_u(w)
    O = {'names': None, 'oratio': u['oratio'], 'noct': noct_tp(date), 'L': dict(enumerate(u['L'], 1)), 'R': u['R'], 'ps': 'feria', 'questions': []}
    bl = Z.blocks(708, 710)
    inv = A.first(bl, r'^Invitatorium Allelúia, Surréxit'); ir = A.first(bl, r'^¶ Prædictum Invitatorium dicitur')
    O['inv'] = P([inv['t']], [inv['pg']], note='"%s" (p. 630, pdf 708)' % ir['t'].lstrip('¶ '))
    O['hymn_mat'] = aurora(); O['ante'] = ante_res()
    LS = SEC[('dom', 'laud1')] if ('dom', 'laud1') in SEC else None
    O['laud_cap'], O['laud_hymn'], O['laud_V'] = laud_res(dom=True)
    O['bened'] = u['bened']; O['hours'] = hours_res(); O['pretiosa'] = noct_gospel(u['L'][0], PRN); O['sunday'] = True
    return O
def feria_office(date, e):
    w = week(date); wd = D.fromisoformat(date).weekday()
    L, R = scripture(w, wd)
    O = {'names': None, 'noct': noct_tp(date), 'L': dict(enumerate(L, 1)), 'R': dict(enumerate(R, 1)), 'ps': 'feria', 'feria': True, 'questions': []}
    bl = S.blocks(702, 703)
    inv = A.first(bl, r'^Invitatorium Allelúia, allelúia'); O['inv'] = P([inv['t']], [inv['pg']])
    O['hymn_mat'] = aurora(); O['ante'] = ante_res()
    O['laud_cap'], O['laud_hymn'], O['laud_V'] = laud_res()
    O['bened'] = perheb(w)[0]
    r = A.first(bl, r'^Ad Benedictus \(exceptis Feriis Rogationum\)')
    O['oratio'] = noted(sun_collect(w), '"Dicitur Oratio Dominicæ, præterquam in Feriis Rogationum" (p. 624, pdf 702)')
    O['hours'] = hours_res(); O['pretiosa'] = 'regula'
    return O
def aurora():
    sg = A.blocks_between(SEC[('f2', 'mat')], r'^Auróra lucis', r'^(¶|Psalmus|Infra)') or A.blocks_between(S.blocks(79, 80), r'^Auróra lucis', r'^¶')
    i = next(k for k, b in enumerate(sg) if re.match(r'^Glória tibi', b['t']))
    ls, pg = A.lines_of(sg[:i + 1])
    if not ls[-1].strip().endswith('Amen.'): ls.append('Amen.')
    return P(ls, pg, note='"Hymnus Auróra lucis rútilat" (p. 624, pdf 702)')
def ante_res():
    b = A.first(S.blocks(702, 702), r'^Ante Laudes V\. In Resurrec')
    return P([b['t']], [b['pg']])
def laud_res(dom=False):
    bl = S.blocks(95, 97) if dom else S.blocks(149, 150)
    i = next(k for k, b in enumerate(bl) if re.match(r'^(Capitulum Rom|TEMPORE RESURRECTIONIS|A DOMINICA IN ALBIS|AB OCTAVA PASCH)', b['t']))
    s = bl[i:]
    cap = Z.cap_of(s); h0 = next(k for k, b in enumerate(s) if 'Sermóne blando' in b['t'])
    g = next(k for k in range(h0, len(s)) if re.match(r'^Glória tibi', s[k]['t']))
    ls, pg = A.lines_of([dict(s[h0], t=re.sub(r'^Hymnus\s*', '', s[h0]['t']))] + s[h0 + 1:g + 1])
    if not ls[-1].strip().endswith('Amen.'): ls.append('Amen.')
    v = next(b for b in s[g:] if re.match(r'^V\.? Gavísi', b['t']))
    return cap, P(ls, pg), P([re.sub(r'^V (?=G)', 'V. ', v['t'])], [v['pg']])
def vesp_res():
    bl = S.blocks(166, 167)
    i = next(k for k, b in enumerate(bl) if re.match(r'^(TEMPORE RESURRECTIONIS|A DOMINICA IN ALBIS|AB OCTAVA PASCH)', b['t']))
    s = bl[i:]
    cap = Z.cap_of(s); h0 = next(k for k, b in enumerate(s) if re.match(r'^(Hymnus )?Ad cenam Agni', b['t']))
    g = next(k for k in range(h0, len(s)) if re.match(r'^Glória tibi', s[k]['t']))
    k = g + 1
    while k < len(s) and not re.match(r'^(V\.|V |Ad Mag|¶)', s[k]['t']) and 'Amen' not in s[k - 1]['t']: k += 1
    ls, pg = A.lines_of(s[h0:k])
    ls = [re.sub(r'^Hymnus ', '', ls[0])] + ls[1:]
    if not ls[-1].strip().endswith('Amen.'): ls.append('Amen.')
    v = next(b for b in s[g:] if re.match(r'^V\.? Mane nobíscum', b['t']))
    return cap, P(ls, pg), P([re.sub(r'^V (?=M)', 'V. ', v['t'])], [v['pg']])
def hours_res():
    """pp. 622-623 (pdf 700-701) = the Psalter pro Tempore Resurrectionis"""
    bl = S.blocks(700, 701); out = {}
    for hk, rx, ex in (('tert', r'^AD TERTIAM', r'^AD SEXTAM'), ('sext', r'^AD SEXTAM', r'^AD NONAM'), ('non', r'^AD NONAM', r'^AD VESPERAS')):
        s = A.blocks_between(bl, rx, ex)
        c = Z.piece_cap(s)
        out[hk] = {'cap': c, 'rbr': Z.piece_after(s, r'^R\. '), 'V': Z.piece_after(s, r'^V\. ')}
    return out

# ------------------------------------------------------------------ the octaves of S. Joseph and of the Ascension, the Sunday in the latter
def joseph_oct(date, e):
    """pp. 943-945 (pdf 1017-1019)"""
    d = D.fromisoformat(date); fx = (easter(d.year) + datetime.timedelta(days=17)).isoformat(); fe = Z.eng(fx)
    O = big_office(fx, fe); f = Z.wd(date); w = week(date); sL, sR = scripture(w, d.weekday())
    bl = Z.blocks(1017, 1019); r0 = A.first(bl, r'^Infra Octavam Antiphonæ et Psalmi')
    n = '"%s" (%s)' % (re.sub(r'\s+', ' ', r0['t']), cite([r0['pg']], False))
    O['ps'] = 'feria'; O['noct'] = noct_tp(date); O['noct'] = (O['noct'][0], noted(O['noct'][1], n), O['noct'][2])
    fR = O['R']; O['questions'] = []
    if e['cls'] == 'OCTD':
        s = Z.seg(1018, 1019, r'^IN OCTAVA S\. JOSEPH', r'^Feria VI post Oct')
        i2 = Z.find(s, r'^Lectio ij$'); i3 = Z.find(s, r'^Lectio iij$')
        hd = ['<r>%s</r>' % b['t'] for b in s[:i2] if re.match(r'^(Sermo|\(Lib)', b['t'])]
        stop = lambda q: [b for b in itertools.takewhile(lambda b: not re.match(r'^(R\. iij Festi|Si vero)', b['t']), q)]
        b2 = stop(s[i2 + 1:i3]); b3 = stop(s[i3 + 1:])
        O['L'] = {1: sL[0], 2: P(hd + [Z.join_blocks(b2)], [b['pg'] for b in b2]), 3: P([Z.join_blocks(b3)], [b['pg'] for b in b3])}
        O['R'] = {1: sR[0], 2: fR[2], 3: fR[3]}
        O['questions'].append(('Matutinum', 'Responsorium ij', 'The octave day of S. Joseph prints "R. iij Festi" after both the second and the third lesson (p. 945, pdf 1019): after the second the second responsory of the feast is given.', 'Brev. S.O.P. 1924, p. 945 (pdf 1019)'))
    else:
        days_ = [x for x in ((easter(d.year) + datetime.timedelta(days=17 + k)).isoformat() for k in range(1, 7)) if Z.eng(x)['cls'] == 'INOCT' and Z.eng(x)['key'] == 'Pasc2w']
        k = days_.index(date); nm = ['PRIMA', 'SECUNDA', 'TERTIA', 'QUARTA'][k]
        i = next(k for k, b in enumerate(bl) if b['t'].startswith(nm + ' DIE')); j = next((k for k in range(i + 1, len(bl)) if re.match(r'^(SECUNDA|TERTIA|QUARTA) DIE|^IN OCTAVA S', bl[k]['t'])), len(bl)); s = bl[i:j]
        l = Z.find(s, r'^Lectio iij$'); hd = ['<r>%s</r>' % re.sub(r'\s+', ' ', b['t']) for b in s[:l] if re.match(r'^(Sermo|\()', b['t'])]
        L3 = P(hd + [Z.join_blocks(s[l + 1:])], [b['pg'] for b in s[l:]], note='"tertia vero una ex infra notatis": the lessons "Prima die ... Quarta die infra Octavam" taken in their order')
        jr = {'f2': 1, 'f5': 1, 'f3': 2, 'f6': 2, 'f4': 3, 'sab': 3}[f]
        O['L'] = {1: sL[0], 2: sL[1], 3: L3}; r = fR[jr]
        O['R'] = {1: sR[0], 2: sR[1], 3: noted(al_R(r, last=True) if jr != 3 else r, '"Ad tertiam Lectionem dicitur unum ex tribus Responsoriis Festi secundum ordinem Feriarum" (p. 943, pdf 1017)')}
    return O
def vo_joseph(which, date):
    d = D.fromisoformat(date); fx = (easter(d.year) + datetime.timedelta(days=17)).isoformat()
    VO = vo_big(Z.eng(fx), which, fx); VO.pop('resp', None)
    VO['ps'] = 'feria'; r = OCTR
    VO['magn'] = noted(VO['magn'], r); return VO
OCTR = ('"In primis Vesperis Octavæ diei, quæ a Capitulo sine Responsorio incipiunt, Officium fiet sicut in aliis ejusdem Octavæ diebus, excepta Antiphona ad Magnificat, quæ sumetur ex '
        'primis Vesperis Festi ...: et similiter fiat pro secundis Vesperis. In Laudibus ad Benedictus Antiphona Festi" (§ XXV.2, p. [29], pdf 49; § XXVI.1)')
def asc_sunday(date, e):
    """Dominica infra Octavam Ascensionis (pp. 666-668, pdf 744-746)"""
    s = Z.seg(744, 746, r'^DOMINICA INFRA', r'^FERIA SECUNDA'); u = parts(s); fx = (easter(int(date[:4])) + datetime.timedelta(days=39)).isoformat()
    O = big_office(fx, Z.eng(fx)); O['questions'] = []
    O['L'] = relesson(u['n1'], [1, 2, 3]); O['R'] = {j: al_R(r, last=j == 3) for j, r in enumerate(rr_read(u['n1']), 1)}
    b = next(k for k, x in enumerate(u['laud']) if x['t'].startswith('Ad Memoriam Octavæ')); l = u['laud'][:b]
    O['laud_V'] = v_read(l); O['bened'] = Z.piece_after(l, r'^Ad Benedictus'); O['oratio'] = Z.piece_oratio(l); O['sunday'] = True
    O['pretiosa'] = noct_gospel(O['L'][1], PRN)
    return O
def asc_oct(date, e):
    """In Octava Ascensionis (pp. 670-672, pdf 748-750)"""
    s = Z.seg(748, 750, r'^IN OCTAVA ASCENSIONIS', r'^POST OCTAVAM'); u = parts(s); fx = (easter(int(date[:4])) + datetime.timedelta(days=39)).isoformat()
    O = big_office(fx, Z.eng(fx)); O['questions'] = []
    O['L'] = relesson(u['n1'], [1, 2, 3]); O['R'] = {j: al_R(r, last=j == 3) for j, r in enumerate(rr_read(u['n1']), 1)}
    return O
def mem_octave(m, date, hour):
    d = D.fromisoformat(date); E_ = easter(d.year)
    if m['key'] == 'Asc':
        s = Z.seg(740, 740, r'^PER OCT\. ASCENS', r'^¶ Infra Octavam'); i = Z.find(s, r'^Ad Memoriam in Laudibus') if hour == 'laud' else Z.find(s, r'^Ad Memoriam in Vesperis'); q = s[i:]
        k = Z.find(q, r'^V\. '); a = A.ant_text(Z.join_blocks(q[:k])[Z.join_blocks(q[:k]).index('Ant.'):]); fp = big_x('Asc', '', (E_ + datetime.timedelta(days=39)).isoformat())
        return Z.mem('Octavæ Ascensionis', P([a], [b['pg'] for b in q[:k]]), v_read(q), fp['oratio'], None, '"Per Octavam Ascensionis: Ad Memoriam in %s ... Oratio Concéde, quæsumus" (p. 662, pdf 740)' % ('Laudibus' if hour == 'laud' else 'Vesperis'))
    if m['key'] == 'Pasc2w':
        fx = (E_ + datetime.timedelta(days=17)).isoformat(); fe = Z.eng(fx); Q = big_pieces(big_x('Pasc2w', '', fx), False)
        w = 'laud' if hour == 'laud' else 'v1' if m['kind'] == 'sequentis' else 'v2'
        a, v = {'v1': (Q['v1_magn'], Q['v1_V']), 'laud': (Q['bened'], Q['laud_V']), 'v2': (Q['v2_magn'], Q['v2_V'])}[w]
        return Z.mem('Octavæ S. Joseph', tant(a), v, Q['oratio'], None, OCTR)
    nh('the Memoria of the octave %s' % m['title'])

# ------------------------------------------------------------------ the Vespers from the chapter on
def vo_season(date):
    """of the feria or Sunday itself (II Vespers)"""
    w = week(date); d = D.fromisoformat(date); cap, hy, v = vesp_res()
    if d.weekday() == 6:
        u = sunday_u(w); return {'cap': cap, 'hymn': hy, 'V': v, 'magn': u['magn'], 'oratio': u['oratio'], 'names': None, 'ps': 'feria', 'two': True, 'fam': None}
    return {'cap': cap, 'hymn': hy, 'V': v, 'magn': perheb(w)[1], 'oratio': sun_collect(w), 'names': None, 'ps': 'feria', 'two': False, 'fam': None}
def vo_sunday1(date):
    """of the following Sunday (the Saturday's Vespers)"""
    w = week(date) + 1; cap, hy, v = vesp_res(); m, o = v1_sunday(w)
    return {'cap': cap, 'hymn': hy, 'V': v, 'magn': m, 'oratio': o, 'names': None, 'ps': 'feria', 'two': True, 'fam': None}
def vo_saint(e, which, date):
    X = entry(e['key'], e['title'], date); C = cfam(X['fam'])
    u = X['u'].get('v1', [])
    VO = {'cap': C.get('v2_cap') if which == 'v2' and C.get('v2_cap') else C['v1_cap'], 'hymn': C['v1_hymn'], 'V': X.get('Vall') or (C.get('v2_V') if which == 'v2' and C.get('v2_V') else C['v1_V']),
          'magn': C['v1_magn'] if which == 'v1' else C['v2_magn'], 'oratio': X['oratio'], 'names': X['names'], 'ps': 'feria', 'two': True, 'fam': X['fam'], 'X': X}
    if which == 'v1': VO['resp'] = C['v1_resp'] if e['cls'] != 'S' else None
    if X['lab'] == '04-26': VO.update(own_v1(X))
    return VO

# ------------------------------------------------------------------ the Memoriae of the Saints
P128 = ('"Ad Memoriam unius vel plurium Martyrum, aut unius vel plurium Confessorum Tempore Paschali dicatur in primis Vesperis Ant. Fíliæ Jerúsalem, in Laudibus Ant. '
        'Lux perpétua, in secundis Vesperis Ant. In civitáte Dómini. Versiculus vero desumatur ex Communi alterius Temporis, addito Allelúia" (p. 128*, pdf 2026)')
P128B = ('"Quod si contingat eodem die fieri Officium de uno vel pluribus Martyribus, aut de uno Confessore, et fieri Memoriam de alio ... ad Magnificat et ad Benedictus dicantur '
         'Antiphonæ de Communi Temporis Paschalis: ad Memoriam vero, exhaustis prius Antiphonis ad Magnificat et Benedictus Temporis Paschalis, dicantur Antiphonæ de Communi '
         'alterius Temporis, cum Allelúia" (p. 128*, pdf 2026)')
TPA = {'v1': 'v1_magn', 'v2': 'v2_magn', 'laud': 'bened'}
def mem_feast(m, date, hour, used):
    """one Memoria of a Saint; used: the antiphons and versicles already said at this Hour"""
    key = m.get('key'); ttl = m['title']
    if ttl.startswith('Impressio SS. Stigmatum S. Cathar'):          # 1 April, her own Office (pp. 1193-1201, pdf 1271-1279), with the "T. P. Allelúia" printed there
        bl = Z.seg(1271, 1279, r'^Die 1 Aprilis', r'^IN NOCTURNO$'); w_ = 'laud' if hour == 'laud' else 'v2' if date[5:] == '04-01' else 'v1'
        i = Z.find(bl, {'laud': r'^AD LAUDES', 'v1': r'^AD I VESPERAS', 'v2': r'^AD II VESPERAS'}[w_]); s_ = bl[i:]
        a = Z.piece_after(s_, r'^Ad Benedictus' if w_ == 'laud' else r'^Ad Magnificat'); v = Z.piece_after(s_, r'^V\. (?:Ora pro nobis|Adducéntur)'); o = Z.piece_oratio(bl)
        a = dict(a, l=[Z.ant_of(a['l'][0])])
        return mem(Z.full_title(ttl), al_ant(a), al_V(v), o, note='her own %s (1 April)' % {'laud': 'Lauds', 'v1': 'I Vespers', 'v2': 'II Vespers'}[w_])
    X = None
    if key:
        try: X = entry(key, ttl, date)
        except NH: X = None
    o = X['oratio'] if X else None; names = X['names'] if X else None; fam = X['fam'] if X else Z.fam_of_title(Z.full_title(ttl)); title = X['title'] if X else Z.full_title(ttl)
    why = None
    if o is None:
        x = printed_mem(ttl, date)
        if x is None: nh('the prayer of %s not found' % ttl)
        o, names, why = x
    if hour == 'laud': hr = 'laud'
    elif m['kind'] == 'praecedentis' or m.get('fromPrev'): hr = 'v2'
    elif m['kind'] in ('sequentis', 'memoria') or m.get('ofNext'): hr = 'v1'
    else: hr = 'v2' if key and key[1:5] == date[5:7] + date[8:10] else 'v1'
    cl = m.get('cls') or (Z.eng(date_key(key, date)) or {}).get('cls') if key else None
    if X and key and cl in ('TD', 'TD1', 'TD2'):
        Q = big_pieces(big_x(key, ttl, date, hour != 'laud'), False)
        a, v = {'v1': (Q['v1_magn'], Q['v1_V']), 'laud': (Q['bened'], Q['laud_V']), 'v2': (Q['v2_magn'], Q['v2_V'])}[hr]; o = Q['oratio']
        X = None
    elif fam in VFAM:
        C = CV(fam); a, v = {'v1': (C['v1_magn'], C['v1_V']), 'laud': (C['bened'], C['laud_V']), 'v2': (C['v2_magn'], C.get('v2_V') or C['v1_V'])}[hr]
    elif fam in FAM9:
        C = C9(FAM9[fam]); n = P128; a = None
        order = ['bened'] if hr == 'laud' else [TPA[hr]] + [x for x in ('v1_magn', 'v2_magn') if x != TPA[hr]]
        for k in order:
            if Z.plainl(Z.ant_of('Ant. ' + C[k]['l'][0])) not in used: a = noted(C[k], n if k == order[0] else P128B); break
        F0 = Z.CM(fam if fam in Z.FAMU else {'ABB': 'CP'}.get(fam, 'CP'))['C']
        if a is None: a = al_ant(noted(dict(F0[{'v1': 'v1_magn', 'v2': 'v2_magn', 'laud': 'bened'}[hr]], l=[Z.ant_of(F0[{'v1': 'v1_magn', 'v2': 'v2_magn', 'laud': 'bened'}[hr]]['l'][0])]), F0['label'] + '; ' + P128B))
        v = al_V(noted({'v1': F0['v1_V'], 'laud': F0['laud_V'], 'v2': F0.get('v2_V') or F0['v1_V']}[hr], F0['label']))
        if Z.plainl(v['l'][0]) in used:
            pf = {'CP': 'CP', 'CNP': 'CP', 'DOC': 'CP', 'ABB': 'CP', 'MP': 'MP', 'MNP': 'MP'}.get(fam)
            if pf:
                fm, part, rx = Z.PLURES[(pf, hr)]
                for a2, v2 in Z.plures(Z.C_part(fm, part), rx, Z.FAM[fm]()):
                    v2 = al_V(v2)
                    if Z.plainl(v2['l'][0]) not in used: v = v2; break
    else: nh('Memoria of %s: quality %s' % (ttl, fam))
    if X and X.get('Vall') and hr != 'laud': v = X['Vall']
    if X and X.get('lab') == '04-26' and hr != 'laud':          # BB. Dominic and Gregory: the V. of their own I Vespers (p. 1243, pdf 1321), "In utrisque Vesperis et ante Laudes" (Antiphonarium S.O.P. 1933, p. 777, pdf 784); both images, 22 Dec 2026
        v = noted(own_v1(X)['V'], '"In utrisque Vesperis et ante Laudes V. Oráte pro nobis, beáti Domínice et Gregóri" (Antiphonarium S.O.P. 1933, p. 777)')
    a = dict(a, l=[Z.ant_of(a['l'][0]) if re.search(r'\bAnt\b', a['l'][0][:40]) else a['l'][0]])
    used.add(Z.plainl(a['l'][0])); used.add(Z.plainl(v['l'][0]))
    return Z.mem(title, a, v, o, names, join({'praecedentis': 'de præcedenti', 'sequentis': 'de sequenti'}.get(m['kind']), why))
def date_key(key, date): return '%s-%s-%s' % (date[:4], key[1:3], key[3:5])
def printed_mem(ttl, date):
    """the prayer of a Memoria printed with another feast ("In j Vesperis et Laudibus Memoria S. ...")"""
    d = D.fromisoformat(date)
    for k in (0, 1):
        x = Z.eng((d + datetime.timedelta(days=k)).isoformat())
        labs = [l for l in Z.lix() if l[:5] == x['date'][5:]]
        if x['kind'] in ('feast', 'tfeast'):
            l = Z.label_of(x['key'], x['title'])
            if l: labs.append(l)
        for lab in labs:
            h = Z.proper_head(parts(Z.unit_blocks(lab))['head'])
            for pm in h['mems'] + parts_mems(lab):
                w1 = Z._words(Z.full_title(pm['title'])) - Z.QUAL; w2 = Z._words(Z.full_title(ttl)) - Z.QUAL
                if w1 and w2 and (w1 & w2):
                    nm = None
                    return pm['oratio'], mem_names(ttl, pm['oratio']), '"%s" (%s)' % (pm['rub']['l'][0].rstrip('.'), cite(pm['rub']['pg'], False))
    for lab in sorted(Z.lix()):          # kept on another day than in 1924: printed with the Saint it then fell with (S. Servatius, 13 May, p. 1290)
        try: hm = Z.proper_head(parts(Z.unit_blocks(lab))['head'])['mems']
        except (Z.NotHandled, SystemExit, KeyError, IndexError): continue
        for pm in hm:
            w1 = Z._words(Z.full_title(pm['title'])) - Z.QUAL
            if w1 and w1 == Z._words(Z.full_title(ttl)) - Z.QUAL: return pm['oratio'], mem_names(ttl, pm['oratio']), '"%s" (%s)' % (pm['rub']['l'][0].rstrip('.'), cite(pm['rub']['pg'], False))
    return None
def parts_mems(lab):
    out = []
    for p, bl in parts(Z.unit_blocks(lab)).items():
        if p != 'head': out += Z.proper_head(bl)['mems']
    return out
def mem_names(ttl, o):
    """the name of a Saint whose Memoria alone is printed, from its prayer ("beáto Vitáli"): only where the antiphon or versicle asks it"""
    return None
def mem_sunday(m, date, hour):
    """"Dominica": its Magnificat or Benedictus antiphon, V. and prayer"""
    w = int(m['key'][4:]); cap, hy, v = vesp_res()
    if w == 6:
        u = parts(Z.seg(744, 746, r'^DOMINICA INFRA', r'^FERIA SECUNDA')); q = u['v2']; q = q[:Z.find(q, r'^Ad Memoriam Octavæ')]
        if hour == 'laud' or m['kind'] == 'sequentis': nh('the Memoria of the Sunday within the octave of the Ascension at this Hour')
        return Z.mem('Dominicæ', tant(Z.piece_after(q, r'^Ad Magnificat')), v_read(q), Z.piece_oratio(q), None, None)
    if hour == 'laud':
        u = sunday_u(w); return Z.mem('Dominicæ', tant(u['bened']), laud_res(True)[2], u['oratio'], None, None)
    if m['kind'] == 'sequentis' or (m['kind'] == 'sunday' and D.fromisoformat(date).weekday() == 5): a, o = v1_sunday(w)
    else: u = sunday_u(w); a, o = u['magn'], u['oratio']
    return Z.mem('Dominicæ', tant(a), v, o, None, None)
def tant(p): return dict(p, l=[Z.ant_of(p['l'][0])])
def mem_feria(m, date, hour):
    """the Rogations and the Vigil of the Ascension: the Memoria as printed (pp. 652-655, pdf 730-733)"""
    d = D.fromisoformat(date); w = week(date)
    if w == 5 and d.weekday() in (0, 1, 2):
        pg = {0: (730, 730), 1: (731, 732), 2: (733, 733)}[d.weekday()]
        bl = Z.blocks(*pg); i = Z.find(bl, r'^¶ Si (vero )?in (hac Feria|Vigilia Ascensionis)')
        s = bl[i:]
        if hour != 'laud': s = s[Z.find(s, r'^In Vesperis Ant'):]
        a = next(b for b in s if 'Ant.' in b['t'] and not b['t'].startswith('¶')); v = next(b for b in s if re.match(r'^V\. ', b['t'])); o = Z.piece_oratio(s)
        return Z.mem('Vigiliæ Ascensionis' if d.weekday() == 2 else 'Feriæ Rogationum', P([A.ant_text(a['t'][a['t'].index('Ant.'):])], [a['pg']]), P([v['t']], [v['pg']]), o,
                     note='"%s" (%s)' % (bl[i]['t'].lstrip('¶ ').rstrip(':'), cite([bl[i]['pg']], False)))
    if w == 6 and d.weekday() == 4:
        bl = Z.blocks(751, 752)
        a = A.first(bl, r'^Ad Benedictus vel ad Memoriam Ant' if hour == 'laud' else r'^Ad Magnificat vel ad Memoriam Ant')
        oi = A.first(bl, r'^Oratio'); o = Z.piece_oratio(bl[bl.index(oi):])
        fx = (easter(d.year) + datetime.timedelta(days=39)).isoformat(); Q = big_pieces(big_x('Asc', '', fx), False)
        r = A.first(bl, r'^Capitulum Primum quidem sermónem, Hymnus') if hour == 'laud' else A.first(bl, r'^Psalmi, Antiphona super Psalmos, Capitulum')
        return Z.mem('Feriæ', P([A.ant_text(re.sub(r'\s+', ' ', a['t'][a['t'].index('Ant.'):]))], [a['pg']]), noted(Q['laud_V'] if hour == 'laud' else Q['v2_V'], '"%s" (%s)' % (re.sub(r'\s+', ' ', r['t']).rstrip('.'), cite([r['pg']], False))), o)
    nh('Memoria of the feria on %s' % date)
CUR = [None]
def memoriae(ms, date, hour, vo=None):
    used = set(); out = []; CUR[0] = date
    if vo is not None:
        for k in ('magn', 'bened', 'V', 'laud_V'):
            if vo.get(k): used.add(Z.plainl(Z.ant_of('Ant. ' + re.sub(r'^Ad (Magnificat|Benedictus) ', '', vo[k]['l'][0])) if k in ('magn', 'bened') else vo[k]['l'][0]))
    for m in ms:
        k = m['kind']
        if k == 'cross': out.append(cross(hour))
        elif k == 'bvm': out.append(bvm_sab(hour))
        elif k == 'bvmSun': out.append(bvm_sun(hour))
        elif k == 'sunday' or (k in ('praecedentis', 'sequentis') and m['title'] == 'Dominica'): out.append(mem_sunday(m, date, hour))
        elif k == 'feria': out.append(mem_feria(m, date, hour))
        elif k == 'octave' or m.get('key') in ('Asc', 'Pasc2w') or (m.get('cls') in ('OCTD', 'INOCT')): out.append(mem_octave(m, date, hour))
        else: out.append(mem_feast(m, date, hour, used))
    return out

# ------------------------------------------------------------------ the Hours
def psalms1(day, H, keys, ant, apg, note=None, head=''):
    """psalms under one antiphon"""
    for n, ks in enumerate(keys):
        ks = ks if isinstance(ks, (tuple, list)) else (ks,)
        la, en, pg = Z.psrow(ks, ant if n == 0 else None, ant if n == len(keys) - 1 else None)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg + (list(apg) if n in (0, len(keys) - 1) else []), note=note if n == 0 else None, en=('<h>Psalms</h>\n' if n == 0 else '') + en)
def conclusion(day, H, two):
    """Lauds and Vespers (p. 595, pdf 673)"""
    bl = S.blocks(673, 673)
    bd = A.first(bl, r'^Benedicámus Dómino, allelúia, allelúia\. R\. Deo grátias, allelúia, allelúia\. ¶ Et sic')
    rub = bd['t'][bd['t'].index('Et sic'):]
    if two: b, r, pg = 'Benedicámus Dómino, allelúia, allelúia.', 'Deo grátias, allelúia, allelúia.', [673]
    else:
        x = A.first(S.blocks(150, 150), r'^Post ultimam Orationem')
        m = re.search(r'(Benedicámus Dómino, allelúia\.) R\. (Deo grátias, allelúia\.)', x['t']); b, r, pg = m.group(1), m.group(2), [150, 673]
    add(day, H, '<h>Conclusio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\n<r>℣.</r> %s\n<r>℟.</r> %s' % (b, r), pg, note='"%s" (p. 595, pdf 673)' % rub)
    day.add(H, '<h>Modus terminandi Horas</h>\n' + A.TERM['p47'], cite=A.TERM['p47_cite'])
    day.add(H, A.TERM['p48'], cite=A.TERM['p48_cite'], eye=True)
def matins(day, O, e):
    H = 'Matutinum'; date = day.date; nm = O.get('names')
    Z.opening(day, H, e, matins=True)
    Z.invitatory(day, O['inv'], nm)
    Z.hymn_add(day, H, hy_tp(O['hymn_mat'], phase(date)))
    keys, ant, V = O['noct']
    if isinstance(ant, list):
        for n, (k, a) in enumerate(zip(keys, ant)):
            ks = k if isinstance(k, (tuple, list)) else (k,)
            la, en, pg = Z.psrow(ks, a['l'][0], a['l'][0])
            add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg + a['pg'], en=('<h>Psalms</h>\n' if n == 0 else '') + en, note=join(a.get('note'), O.get('noct_note') if n == 0 else None))
    else: psalms1(day, H, keys, Z.subst(ant['l'][0], nm), ant['pg'], note=join(ant.get('note'), O.get('noct_note')))
    Z.v_add(day, H, V, nm)
    A.pater_ante_lectionem(day, H)
    is_hom = lambda les: any(re.match(r'^(<r>(Homil|Léctio sancti Evang)|In illo témpore)', l) for l in les['l'])
    B = O.get('bened3') or A.benedictions_three(date, any(is_hom(O['L'][j]) for j in (1, 2, 3)), 'pasch')
    for j in (1, 2, 3):
        bt, bc = B[j - 1]
        add(day, H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if j > 1 else '') + '%s\n<r>℟.</r> Amen.' % re.sub(r'\s*R\. Amen\.$', '', bt), [], note=bc + ('; "Jube domne benedícere omnibus semper præmittitur Benedictionibus" (p. 390, pdf 468)' if j > 1 else ''))
        les = O['L'][j]
        lines, tn = Z.lesson_text(les, nm)
        add(day, H, '<h>Lectio %s</h>\n' % Z.ROMN[j] + '\n'.join(lines), les['pg'], note=join(les.get('note'), tn))
        r = O['R'][j]
        t = re.sub(r'^R\.\s*[ijvxIVX]+[.:]?\s*', 'R. ', Z.subst(r['l'][0], nm))
        add(day, H, '<h>Responsorium %s</h>\n' % Z.ROMN[j] + '\n'.join(A.resp_lines(t)), r['pg'], note=r.get('note'))
    if e['teDeum']:
        la, pg = Z.te_deum(); add(day, H, la, pg, note='Te Deum by the engine (§§ XV-XVI, pp. [25]-[26]; pp. 9, 394, 399)')
def lauds(day, O, e):
    H = 'Laudes'; date = day.date; f = Z.wd(date); nm = O.get('names')
    al = O['ante']
    add(day, H, '<h>Versus ante Laudes</h>\n' + '\n'.join(Z.vlines(Z.subst(re.sub(r'^Ante Laudes\.?\s*', '', al['l'][0]), nm))), al['pg'], note=al.get('note'))
    Z.opening(day, H, e)
    if O.get('laud_sola'): psalms1(day, H, Z.sunday_laud_keys()[0], O['laud_sola']['l'][0], O['laud_sola']['pg'], note=O.get('laud_note'))
    elif O['ps'] == 'feria':
        A._used.clear()
        if f == 'dom': keys = Z.sunday_laud_keys()[0]; a = tp_ant([b for b in SEC[('dom', 'mat')] if b['pg'] >= 87])
        else: sec = SEC[(f, 'laud1')]; keys = [k for k, _, _ in A.section_psalms(sec, 'pa')][:5]; a = tp_ant(sec) if f != 'f5' else P([AL3], [143, 220], note='Feria V: the line "Tempore Paschali" lost by the reader at p. 142 (pdf 220), by the rule of p. 65')
        if len(keys) != 5: raise SystemExit('%s Lauds: %d psalms' % (date, len(keys)))
        psalms1(day, H, keys, a['l'][0], a['pg'], note='"Sola Antiphona Allelúia ... dicitur super omnes Psalmos et Canticum usque ad Capitulum in omnibus Officiis Psalmos feriales poscentibus" (p. 65, pdf 143)' if f != 'dom' else '"Tempore Paschali sub sola Antiphona Allelúia dicitur omnes Psalmi cum Cantico usque ad Capitulum" (pdf 87)')
    else:
        for n, (k, a) in enumerate(zip(Z.sunday_laud_keys()[0], O['laud_ants'])):
            la, en, pg, r = A.psalm_rows(k, a['l'][0], None)
            add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg + a['pg'], en=('<h>Psalms</h>\n' if n == 0 else '') + en, note=join(a.get('note'), O.get('laud_note') if n == 0 else None))
    Z.cap_add(day, H, O['laud_cap'], nm); Z.hymn_add(day, H, hy_tp(O['laud_hymn'], phase(date))); Z.v_add(day, H, O['laud_V'], nm)
    Z.cant_add(day, H, 'B', P(['Ant. ' + Z.ant_of(O['bened']['l'][0]) if re.search(r'\bAnt\b', O['bened']['l'][0][:30]) else 'Ant. ' + O['bened']['l'][0]], O['bened']['pg'], note=O['bened'].get('note')), nm)
    Z.oratio_add(day, H, O)
    for m in memoriae(e['laudes']['memoriae'], date, 'laud', O): Z.memoria_add(day, H, m)
    conclusion(day, H, e['cls'] not in ('FER', '3L'))
PVERS = {'res': ('Qui surrexísti a mórtuis', '"R. Jesu Christe ... V. Qui surrexísti a mórtuis ... ¶ Et sic dicatur usque ad Ascensionem, nisi aliter notetur" (p. 622, pdf 700)')}
def prime(day, O, e):
    H = 'Prima'; date = day.date; f = Z.wd(date); nm = O.get('names')
    Z.opening(day, H, e)
    sec = SEC[(f, 'prim')]; DP = SEC[('dom', 'prim')]
    hb = A.blocks_between(sec, r'^(AD PRIMAM )?Hymnus$', r'^Psalm|^P\w*lmus')
    ae = next((k for k, b in enumerate(hb) if k and re.search(r'Amen\.?$', b['t'])), None)
    if ae is not None: hb = hb[:ae + 1]
    hl, hp = A.lines_of(hb[1:])
    Z.hymn_add(day, H, hy_tp(P(hl, hp), phase(date)))
    if O['ps'] == 'feria' and f != 'dom':
        A._used.clear(); keys = [k for k, _, _ in A.section_psalms(sec, 'pa')][:3]; a = P([AL3], [108, 151]); note = '"Antiphona Allelúia, in hac et aliis Feriis, dicitur ad Primam, Tertiam, Sextam et Nonam a Feria II post Dominicam in Albis, in omnibus Officiis" (p. 73, pdf 151)'
    elif f == 'dom' and O['ps'] == 'feria':
        a = P([AL3], [108]); A._used.clear(); keys = [k for k, _, _ in A.section_psalms(DP, 'pa')][:3]; note = '"Ad Horas Antiphonæ, Capitula, RR. et VV. quæ in Psalterio ad ipsas Horas pro Tempore Resurrectionis respective sunt posita" (p. 632, pdf 710); a minor Sunday: Psalm 117, p. 26 (pdf 104)'
    else: keys = list(Z.FESTAL_PRIME); a = O['laud_ants'][0]; note = Z.FEST
    psalms1(day, H, keys, a['l'][0], a['pg'], note=note)
    if O.get('feria'):
        cap = A.first(DP, r'^Capitulum Zach'); capt = DP[DP.index(cap) + 1]; rub = A.first(DP, r'^¶ Ferialibus vero diebus')
        add(day, H, '<h>Capitulum</h>\n<r>%s</r>\n%s\n<r>℟.</r> Deo grátias.' % (re.sub(r'^Capitulum\s*', '', cap['t']), re.sub(r'\s*R\. Deo grátias\.$', '', capt['t'])), [cap['pg'], capt['pg'], rub['pg']], note='"Capitulum Pacem" (p. 625, pdf 703)')
    else:
        cap = A.first(DP, r'^Capitulum I Tim'); capt = DP[DP.index(cap) + 1]
        add(day, H, '<h>Capitulum</h>\n<r>%s</r>\n%s\n<r>℟.</r> Deo grátias.' % (re.sub(r'^Capitulum\s*', '', cap['t']), re.sub(r'\s*R\. Deo grátias\.$', '', capt['t'])), [cap['pg'], capt['pg']], note='"Capitulum Regi sæculórum dicatur ad Primam omnibus Dominicis et Festis etiam trium Lectionum" (p. 30, pdf 108)')
    rb = prime_resp(date, O)
    add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(rb[0])), rb[1], note=rb[2])
    vx = A.first(S.blocks(700, 700), r'^V\. Exsúrge Dómine')
    add(day, H, '\n'.join(A.vr(vx['t'])), [vx['pg']])
    if e['preces']['prima']:
        pr = A.blocks_between(DP, r'^MODUS DICENDI PRECES AD PRIMAM', r'^¶ Si dictum fuerit')
        pl_, pp = A.lines_of(pr[1:])
        add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Dicto|Deinde)', l) else l for l in pl_), pp)
    else:
        cb = A.blocks_between(DP, r'^Deinde, nisi Preces dicendæ fuerint', r'^¶ Quando autem Frater solus'); L = []
        for b in cb:
            t = b['t']
            if re.match(r'^(Deinde|Chorus|Respondeat|Postea|Quo finito)', t): L.append('<n>%s</n>' % t)
            else: L += [t] if 'R. Amen' not in t else [re.sub(r'\s*R\. Amen\.$', '', t), '<r>℟.</r> Amen.']
        L = [re.sub(r'^<n>Respondeat Prælat\.: Amen\.</n>$', '<r>℟.</r> Amen.', l) for l in L]
        add(day, H, '<h>Confiteor</h>\n' + '\n'.join(L), [b['pg'] for b in cb], note='"Deinde, nisi Preces dicendæ fuerint, subditur a Prælato" (p. 30, pdf 108)')
    if O.get('feria'):
        ob = A.blocks_between(DP, r'^¶ Si vero dictum fuerit Capitulum Pacem', r'^Dóminus vobíscum')
        ol, op = A.lines_of(ob[2:])
        add(day, H, '<h>Oratio</h>\nOrémus.\n' + ' '.join(ol), op + [ob[0]['pg']])
    else:
        ob = A.blocks_between(DP, r'^Orémus Oratio', r'^Dóminus vobíscum'); ol, op = A.lines_of(ob[1:]); r2 = A.first(DP, r'^¶ Si dictum fuerit Capitulum Regi')
        add(day, H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ' '.join(ol), op + [r2['pg']])
    A.conclusion(day, H, terminandi=False)
    pv = O.get('pretiosa')
    if pv == 'regula': A.pretiosa(day, H, A.lectio_regula)
    else: Z.pretiosa(day, {'pretiosa': pv}, e)
    Z.litany(day)
def prime_resp(date, O):
    ph = phase(date)
    b = A.first(S.blocks(700, 700), r'^R\. Jesu Christe Fili Dei vivi')
    if BVMDOX[0]: return re.sub(r'Qui surrexísti a mórtuis', 'Qui natus es de Vírgine María', b['t']), [1266, 700], '"ad eam in Responsorio V. Qui natus es de Vírgine María. — Tempore Paschali RR. Horarum dicuntur cum duplici Allelúia" (p. 1188, pdf 1266)'
    if ph == 'res': return b['t'], [700], PVERS['res'][1]
    if ph == 'pent': x = A.first(S.blocks(766, 766), r'^R\. Jesu Christe'); return x['t'], [766], None
    bl = S.blocks(738, 739); r = A.first(bl, r'^R\. Jesu Christe'); x = A.first(bl, r'^¶ Hic Versus dicatur ad Primam quotidie')
    if x is None: raise SystemExit('Prime in Ascensiontide: the V. not read')
    if r is None:
        i = bl.index(x); r = next(b2 for b2 in reversed(bl[:i]) if 'Jesu Christe' in b2['t'] or 'Qui scandis' in b2['t'])
    m = re.search(r'V\. (Qui scandis[^.]*)\.', r['t'])
    if not m: raise SystemExit('Prime in Ascensiontide: %r' % r['t'][:100])
    t = re.sub(r'Qui surrexísti a mórtuis', m.group(1), b['t'])
    return t, [r['pg'], 700], '"%s" (p. 660, pdf 738)' % re.sub(r'\s+', ' ', x['t'].lstrip('¶ '))
def minor(day, O, e):
    date = day.date; f = Z.wd(date); nm = O.get('names')
    for H, hk, ix in (('Tertia', 'tert', 1), ('Sexta', 'sext', 2), ('Nona', 'non', 4)):
        Z.opening(day, H, e)
        hb = A.blocks_between(SEC[('dom', hk)], r'^(AD \w+ )?Hymnus$', r'(^|\s)Amen\.?$', incl_end=True)
        hl, hp = A.lines_of(hb[1:]); hl[0] = re.sub(r'^R ector\b', 'Rector', hl[0])
        Z.hymn_add(day, H, O['hours'][hk].get('hymn') or hy_tp(P(hl, hp), phase(date)))
        if O['ps'] == 'feria':
            keys = Z.feria_hour(f, hk)[0] if f != 'dom' else Z.sunday_hour_keys(hk)
            a = tp_ant(SEC[('dom', hk)] if f == 'dom' else SEC[('f2', 'tert')])
            psalms1(day, H, keys, a['l'][0], a['pg'], note='"Antiphona Allelúia ... dicitur ad Primam, Tertiam, Sextam et Nonam" (p. 73, pdf 151)' if f != 'dom' else None)
        else: psalms1(day, H, Z.sunday_hour_keys(hk), O['laud_ants'][ix]['l'][0], O['laud_ants'][ix]['pg'], note=Z.FEST)
        h = O['hours'][hk]
        Z.cap_add(day, H, h['cap'], nm)
        add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(Z.subst(h['rbr']['l'][0], nm))), h['rbr']['pg'], note=h['rbr'].get('note'))
        Z.v_add(day, H, h['V'], nm)
        Z.oratio_add(day, H, {'oratio': O.get('hour_oratio') or O['oratio'], 'names': nm})
        A.conclusion(day, H)
TDV1 = '§ XIX.1 (p. [26]-[27]): "ad primas Vesperas dicuntur hi Psalmi: Laudate pueri; Laudate Dominum omnes; Lauda anima mea; Laudate Dominum quoniam; Lauda Jerusalem ... Una sola Antiphona dicitur super Psalmos"'
def vespers(day, VO, e, mems):
    H = 'Vespera'; date = day.date; f = Z.wd(date); nm = VO.get('names')
    Z.opening(day, H, e)
    if VO['ps'] == 'feria':
        sec = SEC[(f, 'vesp')]; A._used.clear()
        keys = [k for k, _, _ in A.section_psalms(sec, 'pa') if not k.startswith('C:')][:5]
        if len(keys) != 5: raise SystemExit('%s Vespers: %d psalms' % (date, len(keys)))
        a = tp_ant(sec)
        psalms1(day, H, keys, a['l'][0], a['pg'], note='"Sola Antiphona Allelúia in hac et aliis Feriis dicitur super omnes Psalmos usque ad Capitulum in omnibus Officiis Psalmos feriales poscentibus" (p. 85, pdf 163)')
    else:
        keys, a, note = VO['ps']
        psalms1(day, H, keys, Z.subst(a['l'][0], nm), a['pg'], note=join(a.get('note'), note))
    Z.cap_add(day, H, VO['cap'], nm)
    if VO.get('resp'):
        t = re.sub(r'^R\.\s*[ijvx]+\.\s*', 'R. ', Z.subst(VO['resp']['l'][0], nm))
        add(day, H, '<h>Responsorium</h>\n' + '\n'.join(A.resp_lines(t)), VO['resp']['pg'], note=VO['resp'].get('note'))
    Z.hymn_add(day, H, hy_tp(VO['hymn'], phase(date, True))); Z.v_add(day, H, VO['V'], nm)
    mg = VO['magn']
    Z.cant_add(day, H, 'M', P(['Ant. ' + (Z.ant_of(mg['l'][0]) if re.search(r'\bAnt\b', mg['l'][0][:30]) else mg['l'][0])], mg['pg'], note=mg.get('note')), nm)
    Z.oratio_add(day, H, VO)
    for m in mems: Z.memoria_add(day, H, m)
    conclusion(day, H, VO['two'])
def compline(day, e):
    """p. 49-50 and "A SABBATO POST PASCHA AD SABBATUM POST PENTECOSTEN" (pp. 54-55, pdf 132-133)"""
    H = 'Completorium'; date = day.date; f = Z.wd(date)
    fc = 'dom' if e['completorium']['psalms'] == 'dom' else f
    tmp = A.Day(date, e); Z.compline24(tmp, e, fc); rows = tmp.h[H]
    T = S.blocks(132, 133); t0 = next(k for k, b in enumerate(T) if b['t'].startswith('A SABBATO POST PASCHA')); T = T[t0:]
    t1 = next(k for k, b in enumerate(T) if b['t'].startswith('Cetera non mutantur')); T = T[:t1 + 1]
    nt = '"%s" (p. 54, pdf 132)' % T[0]['t'].rstrip(' :')
    def keep(r, la=None, k=''):
        t = tmp.b[r[0]] if la is None else la
        if la is None: day.h.setdefault(H, []).append(r); day.b[r[0]] = t; day.b[r[1]] = tmp.b[r[1]]; day.k[r[0]] = tmp.k.get(r[0], '')
        else: day.add(H, la, cite=join(tmp.k.get(r[0], ''), k))
    done = False; ph = phase(date, True)
    for r in rows:
        t = tmp.b[r[0]]
        if t.startswith('<h>Psalmi') or re.match(r'^<r>(Psalmus|Canticum)', t):
            if done: continue
            done = True
            A._used.clear()
            sec = SEC[(fc, 'comp')]
            if fc == 'dom': sec = sec[:next(i for i, b in enumerate(sec) if b['t'].startswith('Capitulum Jer'))]
            keys = [x for x, _, _ in A.section_psalms(sec, 'pa') if not x.startswith('C:')]
            ab = next(b for b in T if b['t'].startswith('Super Psalmos Ant.'))
            if BVMDOX[0]:
                bl = Z.unit_blocks('03-25'); x = A.first(bl, r'^Super Psalmos de Dominica Ant'); ap = al_ant(tpp(P([A.ant_text(re.sub(r'\s+', ' ', x['t'][x['t'].index('Ant.'):]))], [x['pg']])))
                psalms1(day, H, keys, ap['l'][0], ap['pg'], note='"Ad utrumque Completorium" (p. 1183, pdf 1261); "Ant. Allelúia ... (nisi dicatur Completorium de beata Virgine)" (p. 54, pdf 132)'); continue
            psalms1(day, H, keys, AL3, [ab['pg']], note=nt); continue
        if t.startswith('<h>Responsorium breve'):
            rb = next(b for b in T if b['t'].startswith('R. In manus tuas'))
            add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(rb['t'].replace('Gloria.', 'Glória.').replace('Allelúia, Allelúia.', 'Allelúia, allelúia.'))), [rb['pg']], note=nt); continue
        if t.startswith('<h>Hymnus'):
            i = next(k for k, b in enumerate(T) if b['t'].startswith('Jesu nostra redémptio')); j = next(k for k, b in enumerate(T) if k > i and b['t'].startswith('¶ Duæ'))
            ls, pg = A.lines_of(T[i:j])
            rx = {'res': r'^¶ Duæ ultimæ Strophæ ab Octava', 'asc': r'^¶ Duæ ultimæ Strophæ a Vigilia Ascens', 'pent': r'^¶ Duæ ultimæ Strophæ a Vigilia Pentec'}[ph]
            s0 = next(k for k, b in enumerate(T) if re.match(rx, b['t'])); s1 = next(k for k in range(s0 + 1, len(T)) if re.match(r'^(¶|V\.)', T[k]['t']))
            l2, p2 = A.lines_of(T[s0 + 1:s1])
            if BVMDOX[0]:
                bl = Z.unit_blocks('03-25'); rb = A.first(bl, r'^In Hymno, post Stropham'); q = T[s0 + 1]; i_ = bl.index(rb)
                l2 = [re.sub(r'\s+', ' ', q['t']), re.sub(r'\s+', ' ', bl[i_ + 1]['t']), re.sub(r'\s+', ' ', bl[i_ + 2]['t'])]; p2 = [q['pg'], rb['pg']]
                add(day, H, '<h>Hymnus</h>\n' + '\n'.join(ls + l2 + ['Amen.']), pg + p2, note='"%s" (%s)' % (re.sub(r'\s+', ' ', rb['t']), cite([rb['pg']], False))); continue
            ls += l2
            if not ls[-1].endswith('Amen.'): ls.append('Amen.')
            add(day, H, '<h>Hymnus</h>\n' + '\n'.join(ls), pg + p2, note='"%s" (p. 54, pdf 132)' % T[s0]['t'].lstrip('¶ ').rstrip(':')); continue
        if t.startswith('<r>℣.</r> Custódi'):
            vb = next(b for b in T if b['t'].startswith('V. Custódi'))
            la = '\n'.join(re.sub(r'[.,;:]?$', '', l) + ', allelúia.' for l in t.split('\n'))
            keep(r, la, '"%s" (p. 54, pdf 132)' % vb['t']); continue
        if t.startswith('<h>Canticum: Nunc'):
            rx = {'res': r'^¶ Tempore Resurrectionis', 'asc': r'^¶ Tempore Ascensionis', 'pent': r'^¶ In Festo et infra Octavam Pent'}[ph]
            i = next(k for k, b in enumerate(T) if re.match(rx, b['t'])); ab = T[i + 1]; qb = next(b for b in T if b['t'].startswith('¶ Sequentes Antiphonæ'))
            nk = next(x for x, r_ in Z.PS.items() if r_['head'].startswith('Canticum Simeonis'))
            at_, ap_ = A.ant_text(ab['t'][ab['t'].index('Ant.'):]), ab['pg']
            if BVMDOX[0]:
                x = A.first(Z.unit_blocks('03-25'), r'^Ad Nunc dimittis Ant'); at_, ap_ = al1(A.ant_text(re.sub(r'\s+', ' ', x['t'][x['t'].index('Ant.'):]))), x['pg']; qb = {'t': 'Ad utrumque Completorium ... Ad Nunc dimittis Ant.'}
            la, en, pg, _ = A.psalm_rows(nk, at_, ap_)
            add(day, H, '<h>Canticum: Nunc dimittis</h>\n' + la, pg, en='<h>Canticle: Nunc dimittis</h>\n' + en, note='"%s" (p. 55, pdf 133)' % qb['t'].lstrip('¶ ')); continue
        if t.startswith('<h>Salve Regina</h>'):
            keep(r, t if HASAL.search(t) else t.rstrip() + ' Allelúia.', '"addit Allelúia Temp. Pasch." (p. 51, pdf 129)'); continue
        if 'T. P. Allelúia' in t: keep(r, re.sub(r'T\. P\. Allelúia', 'Allelúia', t), '"T. P. Allelúia"'); continue
        keep(r)
    for q in tmp.q if hasattr(tmp, 'q') else []:
        pass

# ------------------------------------------------------------------ the day
BIGDAY = {}
def office(date, e):
    if days(date) == 7: return low_sunday(date, e)
    if not 8 <= days(date) <= 55: nh('outside the Paschaltide built here')
    if e['key'] == 'Pasc6': return asc_sunday(date, e)
    if e['key'] == 'Pasc2w' and e['cls'] != 'TD1': return joseph_oct(date, e)
    if e['key'] == 'Asc' and e['cls'] == 'OCTD': return asc_oct(date, e)
    if e['key'] in BLX: return big_office(date, e)
    if e['kind'] == 'temporal' and e['cls'].startswith('SUN'): return sunday_office(date, e)
    if e['kind'] == 'temporal' and e['cls'] == 'FER': return feria_office(date, e)
    if e['kind'] in ('feast', 'tfeast') and e['cls'] in ('D', 'SD', 'S'): return saint_office(date, e)
    if e['kind'] in ('feast', 'tfeast'): return big_office(date, e)
    nh('%s (%s) not set up' % (e['title'] or e['key'], e['rank']))
def vesp_vo(date, e):
    ve = e['vesperae']
    def oct_(x, which, on):
        if x['key'] == 'Pasc2w': return vo_joseph(which, on) if x['cls'] != 'TD1' else vo_big(x, which, on, date)
        if x['key'] == 'Asc':
            fx = (easter(int(date[:4])) + datetime.timedelta(days=39)).isoformat(); V_ = vo_big(x if x['cls'] == 'TD1' else Z.eng(fx), which, fx, date)
            if x['cls'] != 'TD1': V_.pop('resp', None); V_['oratio'] = big_x('Asc', '', fx)['oratio']; V_['magn'] = noted(V_['magn'], OCTR)
            return V_
    if ve['of'] == 'cur' and e['key'] in BLX: return oct_(e, 'v2', date)
    if ve['of'] != 'cur' and Z.eng(Z.next_date(date))['key'] in BLX:
        nx_ = Z.eng(Z.next_date(date)); V_ = oct_(nx_, 'v1', Z.next_date(date))
        if nx_['cls'] == 'OCTD' and ve['how'] == 'capitulo' and e['cls'] in ('D', 'SD', 'S', '3L', 'FER'):          # 12 May 2027: the psalms are of the Office of the day, that is of the feria
            V_ = dict(V_, ps='feria', cap=noted(V_['cap'], Z.OCTV1)); V_.pop('resp', None)
        return V_
    if ve['of'] == 'cur':
        if e['kind'] == 'temporal' and (e['cls'].startswith('SUN') or e['cls'] == 'FER'): return vo_season(date)
        if e['kind'] in ('feast', 'tfeast') and e['cls'] in ('D', 'SD', 'S'): return vo_saint(e, 'v2', date)
        if e['kind'] in ('feast', 'tfeast'): return vo_big(e, 'v2', date)
        nh('the II Vespers of %s' % (e['title'] or e['key']))
    nd = Z.next_date(date); n = Z.eng(nd)
    if n['kind'] == 'temporal' and n['cls'].startswith('SUN'): return vo_sunday1(date)
    if n['kind'] in ('feast', 'tfeast') and n['cls'] in ('D', 'SD', 'S'): return vo_saint(n, 'v1', nd)
    if n['kind'] in ('feast', 'tfeast'): return vo_big(n, 'v1', nd, date)
    nh('the I Vespers of %s' % (n['title'] or n['key']))
def DAY(date, e):
    A._used.clear()
    if 48 <= days(date) <= 55:
        import pent24; BVMDOX[0] = False
        if e['key'].startswith('Pent0') or e['key'] == 'Pasc6s': Z.TITLE[e['key']] = pent24.TITLES.get(days(date), e['title'])
        return pent24.day(date, e)
    O = office(date, e); VO = vesp_vo(date, e)
    vm = memoriae(e['vesperae']['memoriae'], date, 'vesp', VO)
    day = A.Day(date, e)
    BVMDOX[0] = e['key'] == 'S0325'
    matins(day, O, e); lauds(day, O, e); prime(day, O, e); minor(day, O, e)
    BVMDOX[0] = (VO.get('X') or {}).get('key') == 'S0325'
    vespers(day, VO, e, vm); compline(day, e); BVMDOX[0] = False
    for q in O.get('questions', []): day.question(*q[:4], **(q[4] if len(q) > 4 else {}))
    left = [la for rows in day.h.values() for r in rows for la in [day.b.get(r[0], '')] if Z.NRX.search(la)]
    if left: nh('"N." of the Common left unfilled: %s' % left[0][:80].replace('\n', ' '))
    if e['kind'] == 'temporal':
        w = week(date); d = D.fromisoformat(date)
        Z.TITLE[e['key']] = SUNT.get(w, e['title']) if d.weekday() == 6 else '%s infra Hebdomadam %s' % (['Feria II', 'Feria III', 'Feria IV', 'Feria V', 'Feria VI', 'Sabbatum'][d.weekday()], 'post Octavam Paschæ' if w == 1 else 'Dominicæ %s post Octavam Paschæ' % ROMU[w - 1] if w < 5 else 'Dominicæ IV post Octavam Paschæ')
    Z.en_final(day)
    return day
def main(argv):
    dates = [a for a in argv if re.match(r'^\d{4}-\d\d-\d\d$', a)]; to_data = '--data' in argv; bad = 0
    XC = os.path.join(HERE, 'xcheck.json'); QF = os.path.join(HERE, 'questions.json')
    xc = json.load(open(XC, encoding='utf-8')); qs = json.load(open(QF, encoding='utf-8'))
    for date in dates:
        e = Z.eng(date)
        try: day = DAY(date, e)
        except (NH, Z.NotHandled, SystemExit) if '--strict' in argv else Exception if False else (NH, Z.NotHandled, SystemExit, KeyError, TypeError, AttributeError, ValueError, StopIteration, IndexError) as ex:
            if not isinstance(ex, (NH, Z.NotHandled, SystemExit)): import traceback; ex = 'CRASH ' + ' < '.join(l.strip() for l in traceback.format_exc().split('\n') if l.strip().startswith('File') and 'paschal24' in l)[-150:] + repr(ex)[:80]
            print('%s NOT BUILT: %s' % (date, ex)); bad += 1; continue
        p = Z.write(day, to_data); x = A.xcheck(day)
        xc = [r for r in xc if r.get('date') != date] + x; qs = [r for r in qs if r.get('date') != date] + day.q
        print('%s %s: machine %d, missing %d; xcheck %d -> %s' % (date, A.title(e, date) if not Z.TITLE.get(e['key']) else Z.TITLE[e['key']], day.n['machine'], day.n['missing'], len(x), p))
    json.dump(xc, open(XC, 'w', encoding='utf-8'), ensure_ascii=False, indent=0); json.dump(qs, open(QF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return bad
if __name__ == '__main__': sys.exit(1 if main(sys.argv[1:]) else 0)
