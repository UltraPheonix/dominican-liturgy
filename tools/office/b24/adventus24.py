"""adventus24.py : what the Proper of the Time of Advent gives to every year (Claude, 17 Dec 2026), pp. 209-248 (pdf 287-326): the Sundays with their Saturdays'
Vespers, and the Memoria of the Advent feria in the Offices of the Saints. The weekdays of 17-23 December and the Sunday IV of 2026 stand in assemble24/advent24,
whose pieces (the Advent hymns, chapters, versicles and responsories of the Psalter) are used here.

p. 214 (pdf 292): "Hujus diei Psalmi, Capitula, Hymni, VV. et RR. Horarum dicuntur etiam in reliquis Dominicis Adventus"; "Versus Qui ventúrus es in mundum, dicatur
ad Primam per totum Adventum, etiam in festis Sanctorum, nisi aliter notetur"; p. 216 (pdf 294): "Oratio Dominicæ dicatur ad Laudes, Tertiam, Sextam, Nonam et Vesperas,
quando de Tempore agitur, vel ad Memoriam Feriæ in Laudibus et Vesperis usque ad Vesperas Sabbati exclusive. Idem fiat per totum Adventum, nisi aliter notatum"."""
import datetime, re
import advent24 as V
A = V.A; S = V.S; first = V.first; blocks_between = V.blocks_between; lines_of = V.lines_of; LN = V.LN
SUN = {'Adv1': (287, 293, r'^DOMINICA I ADVENTUS', r'^IN OFFICIO FERIALI', 'Dominica I Adventus'), 'Adv2': (297, 302, r'^DOMINICA II ADVENTUS', r'^FERIA SECUNDA', 'Dominica II Adventus'),
       'Adv3': (306, 310, r'^DOMINICA III ADVENTUS', r'^FERIA SECUNDA', 'Dominica III Adventus'), 'Adv4': (319, 323, r'^DOMINICA IV ADVENTUS', r'^FERIA SECUNDA', 'Dominica IV Adventus')}
SAT = {'Adv1': (287, r'^SABBATO ANTE DOMINICAM I ADVENTUS', r'^DOMINICA I ADVENTUS'), 'Adv2': (297, r'^AD VESPERAS$', r'^DOMINICA II ADVENTUS'), 'Adv3': (305, r'^AD VESPERAS$', r'^DOMINICA III ADVENTUS'),
       'Adv4': (318, r'^SABBATO ANTE|^DOMINICAM IV ADVENTUS', r'^DOMINICA IV ADVENTUS')}
WK = {1: (293, 297), 2: (301, 306), 3: (310, 316), 4: (323, 326)}
FN = ['FERIA SECUNDA', 'FERIA TERTIA', 'FERIA QUARTA', 'FERIA QUINTA', 'FERIA SEXTA', 'SABBATO']
def Z():
    import sancti24; return sancti24
def advent1(y):
    d = datetime.date(y, 11, 27); return d + datetime.timedelta(days=(6 - d.weekday()) % 7)
def week_of(date):
    d = datetime.date.fromisoformat(date); return (d - advent1(d.year)).days // 7 + 1
def unit(key):
    a, b, s, e, _ = SUN[key]; out = []
    for x in blocks_between(S.blocks(a, b), s, e):
        m = re.match(r'^(Incipit .*?|De .*?) (Lectio [ijvx]+\b.*)$', re.sub(r'\s+', ' ', x['t']))          # "Incipit liber Isaíæ Prophétæ Lectio j Cap. I" read as one block (pdf 288)
        out += [dict(x, t=m.group(1), cat='Text'), dict(x, t=m.group(2), cat='Section-header')] if m else [x]
    return out
def oratio(key):
    """the Sunday's prayer, as its Lauds print it"""
    T = unit(key); T = T[next(k for k, b in enumerate(T) if b['t'].startswith('Ad Benedictus')):]; ob = first(T, r'^Oratio$'); ot = T[T.index(ob) + 1]
    return Z().P([ot['t']], [ot['pg']])
def feria_bl(date):
    """the blocks of the Advent feria of a date in the Proper of the Time"""
    w = week_of(date); d = datetime.date.fromisoformat(date).weekday(); a, b = WK[w]; B = S.blocks(a, b)
    i = next(k for k, x in enumerate(B) if x['cat'].startswith('Sect') and re.match(r'^%s\\b' % FN[d] if False else '^' + FN[d] + r'\b', x['t']))
    j = next((k for k in range(i + 1, len(B)) if B[k]['cat'].startswith('Sect') and re.match(r'^(FERIA|SABBATO|DOMINICA)\b', B[k]['t'])), len(B))
    return B[i:j]
def mem_feria(date, hour):
    """the Memoria of the Advent feria in the Office of a Saint: the antiphon of the feria's Benedictus or Magnificat, the V. of Advent, the Sunday's prayer; from 17 December
    at Vespers the O antiphons (p. 1002, pdf 1076: advent24.mem_adventu_vesp)"""
    P = Z().P; d = datetime.date.fromisoformat(date); key = 'Adv%d' % week_of(date)
    if hour == 'vesp' and d.month == 12 and 17 <= d.day <= 23:
        L = V.adv17(); i = V.O_DAY[d.day]; at, ap = L.j([i, i + 1] if d.day == 19 else [i], r'^Die %d\b' % d.day); o, opg = V.excita()
        return {'title': 'de Adventu', 'ant': P([V.ant_text(at)], ap), 'V': P([L.t(9, r'^V\. Roráte')], L.p(9)), 'oratio': P([o], opg), 'names': None,
                'note': 'p. 1002 (pdf 1076): "Memoria de Adventu in Vesperis fiat per unam ex sequentibus Antiphonis"'}
    bl = feria_bl(date); b = first(bl, r'^Ad %s Ant' % ('Benedictus' if hour == 'laud' else 'Magnificat'))
    if b is None: raise SystemExit('%s: the Advent feria\'s antiphon at %s not found' % (date, hour))
    i = bl.index(b); t = b['t']; pg = [b['pg']]
    while i + 1 < len(bl) and bl[i + 1]['cat'] == 'Text' and re.match(r'^[a-zæœáéíóúý]', bl[i + 1]['t']): i += 1; t = A.lines_of([dict(b, t=t), bl[i]])[0][0]; pg.append(bl[i]['pg'])
    t = re.sub(r'\s*Vel Ant\. O\.?$', '', t)          # "Vel Ant. O." (pp. 232-235): from 17 December
    if hour == 'laud':
        adv = blocks_between(V.psec24.sections()[('f2', 'laud2')], r'^IN ADVENTU', r'^AB OCTAVA'); vb = first(adv, r'^V\. Vox clamántis'); vt = re.sub(r'\s*Ad Benedictus.*$', '', vb['t'])
    else: vb = first(S.blocks(292, 292), r'^V\. Roráte'); vt = vb['t']
    own = first(bl, r'^Oratio$'); o = oratio(key)
    if own is not None and hour == 'laud' and re.search('QUATUOR TEMP', bl[0]['t']):          # an Ember day (the Saturday's page has the Oratio of the Vespers of the Sunday too: not that): "¶ Hæc Oratio dicitur ad Laudes tantum. Ad alias autem Horas Oratio Dominicæ" (p. 235, pdf 313), § VI n. 3; Ordo 1944, 20 Dec.: "m. fer. (ant. Missus., Or. Festina.)" (rub54 no. 10, 22 Dec 2026)
        k = bl.index(own); o = P([bl[k + 1]['t']], [bl[k + 1]['pg']], note='"Hæc Oratio dicitur ad Laudes tantum. Ad alias autem Horas Oratio Dominicæ" (p. 235, pdf 313)')
    return {'title': 'de Adventu', 'ant': P([V.ant_text(t)], pg), 'V': P([vt], [vb['pg']]), 'oratio': o, 'names': None, 'ember': own is not None,
            'note': 'p. 216 (pdf 294): "Oratio Dominicæ dicatur ... vel ad Memoriam Feriæ in Laudibus et Vesperis usque ad Vesperas Sabbati exclusive. Idem fiat per totum Adventum"'}
def scripture(date):
    """(three lessons, three responsories) of the Scripture of the Advent feria: "Responsoria Historiæ Dominicalis dicantur etiam in Feriis per Adventum secundum ordinem
    Nocturnorum, præterquam in jejuniis Quatuor Temporum" (pp. 214-215, pdf 292-293)"""
    z = Z(); bl = feria_bl(date); key = 'Adv%d' % week_of(date); d = datetime.date.fromisoformat(date).weekday()
    if re.search('QUATUOR TEMP', bl[0]['t']): raise SystemExit('%s: an Ember day has no Scripture' % date)
    m = re.match(r'^(FERIA \w+|SABBATO)\s+(De .*)$', bl[0]['t'])
    if m: bl = [dict(bl[0], t=m.group(1)), dict(bl[0], t=m.group(2), cat='Text')] + bl[1:]
    RS = resps(unit(key), key); n0 = {0: 0, 3: 0, 1: 3, 4: 3, 2: 6, 5: 6}[d]; out = []
    why = '"Responsoria Historiæ Dominicalis dicantur etiam in Feriis per Adventum secundum ordinem Nocturnorum" (pp. 214-215, pdf 292-293)'
    for n in range(n0, n0 + 3):
        tx, pg = RS[LN[n]][:2]; nt = why
        if key == 'Adv1' and n == 0:
            r = first(S.blocks(288, 288), r'^¶ Quando hoc R\. dicendum erit infra Hebdomadam'); v = first(S.blocks(288, 288), r'^V\. iij\. Excita')
            h = re.sub(r'\s+', ' ', first(S.blocks(288, 288), r'^R\. j\. Aspíciens')['t']); tx = h + ' ' + re.sub(r'^V\. iij\.', 'V.', re.sub(r'\s+', ' ', v['t'])); pg = [288]; nt += '; "%s" (p. 210, pdf 288)' % r['t'].lstrip('¶ ')
        out.append(z.P([tx], pg, note=nt))
    return z.nlessons(bl, 1), out
def chapters():
    """the chapter, hymn and V. of Advent at Vespers (Psalter p. 202, pdf 280; p. 42)"""
    sec = V.psec24.sections(); Q = sec[('dom', 'vesp')]; i = next(k for k, b in enumerate(Q) if re.match(r'^(IN DOMINICIS ADVENTUS|A DOMINICA I ADVENTUS|IN ADVENTU|PER ADVENTUM)', b['t'])); X = Q[i:]
    return X
def vo(key, which, date=None):
    """the Sunday's Vespers from the chapter: which = 'v1' (the Saturday's, with the responsory printed for it) or 'v2'"""
    z = Z(); P = z.P; X = chapters()
    if which == 'v1':
        pg, s, e = SAT[key]; T = blocks_between(S.blocks(pg, pg + 1), s, e)
    else:
        T = unit(key); T = T[next(k for k, b in enumerate(T) if b['t'].startswith('AD VESPERAS')):]
    vb = first(S.blocks(292, 292), r'^V\. Roráte'); VO = {'cap': z.cap_of(X), 'hymn': z.hymn_of_bl(X), 'V': P([vb['t']], [vb['pg']]), 'names': None, 'oratio': oratio(key)}
    m = z.piece_after(T, r'^Ad Magnificat'); VO['magn'] = m
    if date and '12-17' <= date[5:] <= '12-23':          # "Debent sequentes septem Antiphonæ quæ incipiunt per O die 17 Decembris inchoari, et sic consequenter dici ad Magnificat" (p. 238, pdf 316)
        x = mem_feria(date, 'vesp')['ant']; VO['magn'] = P(x['l'], x['pg'], note='"Debent sequentes septem Antiphonæ quæ incipiunt per O die 17 Decembris inchoari, et sic consequenter dici ad Magnificat" (p. 238, pdf 316)')
    if which == 'v1':
        r = next((k for k, b in enumerate(T) if b['t'].startswith('R. ')), None)
        if r is None: raise SystemExit('%s: the responsory of the Saturday not found' % key)
        g = [T[r]]
        while T[r + 1]['cat'] == 'Text' and not re.match(r'^(Hymnus|V\.|Ad Magn)', T[r + 1]['t']) : r += 1; g.append(T[r])
        VO['resp'] = P([z.join_blocks(g)], [b['pg'] for b in g])
    rb = first(T, r'^(Antiphonæ super Psalmos|Psalmi et Antiphonæ)') or first(S.blocks(287 if which == 'v1' else 292, 287 if which == 'v1' else 292), r'^(Antiphonæ super Psalmos|Psalmi et Antiphonæ)')
    VO['ps_note'] = '"%s" (%s)' % (rb['t'].rstrip('.'), V.cite([rb['pg']]).replace('Brev. S.O.P. 1924, ', '').split(' — ')[0])
    return VO
def sunday(date, e):
    """a Sunday of Advent: advent24.build_sunday made general"""
    z = Z(); key = e['key']; day = A.Day(date, e); sec = V.psec24.sections(); T = unit(key); M = sec[('dom', 'mat')]
    li = next(k for k, b in enumerate(M) if b['t'].startswith('DOMINICA AD LAUDES I')); H = 'Matutinum'
    inv = first(T, r'^Invitatorium'); it = re.sub(r'\s*Psalmus Ven[ií]te.*$', '', re.sub(r'^Invitatorium\s+', '', inv['t'])).replace(': 4 ', ': * ').replace('*Qu', '* Qu')
    hb = blocks_between(M, r'^PER ADVENTUM', r'^Amen\.$', incl_end=True); hl, hp = lines_of([b for b in hb[1:] if b['t'] != 'Hymnus']); hr = first(T, r'^Hymnus Verbum sup')
    A._used.clear(); pss = A.section_psalms(M[:li], 'adv')
    if len(pss) != 9: raise SystemExit('%s: %d psalms at Matins' % (date, len(pss)))
    noct = []
    for nn in range(3):
        ab = first(M[:li], re.escape(pss[nn * 3 + 2][1][:30])); vb = M[M.index(ab) + 1]
        if not vb['t'].startswith('V.'): raise SystemExit('%s: the Advent V. of Nocturn %d not found' % (date, nn + 1))
        noct.append(([(k, a, [apg], 'machine') for k, a, apg in pss[nn * 3:nn * 3 + 3]], (vb['t'], [vb['pg']], 'machine')))
    for k, b in enumerate(T):          # the title of the Homily set as a heading after the Gospel (pdf 308): part of Lectio vij, not the end of it
        if b['cat'].startswith('Sect') and re.match(r'^(Homil[ií]a s|Léctio sancti Evang)', b['t']): T[k] = dict(b, cat='Text')          # (and the title of the Gospel, p. 230, pdf 308: 12 Dec. 2027 had lost it; 22 Dec 2026)
    T = [b for b in T if not b['t'].startswith('¶ Et ita per clausulam')]          # p. 210 (pdf 288): a rubric on the ending of the lessons of Isaias, kept in the note of Lectio j
    LS = V.lessons_T(T); RS = resps(T, key)
    les = [(LS[n][0], LS[n][1], LS[n][2], 'machine', ['p. 210 (pdf 288): "per clausulam Hæc dicit Dóminus Deus, loco clausulæ Tu autem Dómine, terminentur deinceps omnes Lectiones de Propheta Isaia, usque ad Matutinum Nativitatis Domini inclusive"'] if n == 'j' and key == 'Adv1' else []) for n in LN]; resp = [(RS[n][0], RS[n][1], 'machine', RS[n][2] if len(RS[n]) > 2 else '') for n in LN]
    nd = first(S.blocks(291, 291), r'^¶ Non dicitur Te Deum, per totum Adventum'); r9 = RS['ix'][0]; r9 = re.sub(r'^R\.\s*ix\.\s*', '', re.sub(r'\s*V\. .*$', '', r9)).strip()
    ps_rub = first(T, r'^Psalmi(, Ant\. et VV\. Nocturnorum| de Dominica, sub Antiphonis)') ; pr_t = re.sub(r'\s+', ' ', ps_rub['t'])
    if key == 'Adv1': pr_t += ' ' + next(b['t'] for b in T if b['t'].startswith('Psalterio pag. 4'))
    V.matins9(day, H, V.invit(it, [inv['pg']], 'machine'), ('<h>Hymnus</h>\n' + '\n'.join(hl), hp + [hr['pg']], 'machine', '"%s"' % hr['t']),
              noct, les, resp, te_deum=False, after9=('<n>%s</n>\n<r>℟.</r> %s' % (nd['t'], r9), [nd['pg']] + RS['ix'][1][:1], 'machine'))
    row = next(r for r in day.h[H] if day.b[r[0]].startswith('<h>Psalmi</h>')); day.k[row[0]] += '; "%s" (%s)' % (pr_t, z.cite([ps_rub['pg']], False))
    # ---------------- Lauds
    H = 'Laudes'; keys, rub = V.sunday_lauds_keys(); i0 = next(k for k, b in enumerate(T) if re.search(r'ANTIPHONÆ', b['t']) and b['cat'].startswith('Sect') or b['t'].startswith('ET PER HORAS')); al, ap_ = [], []
    for b in T[i0:]:
        if re.match(r'^(I|\d)\. ', b['t']): al.append(b['t']); ap_.append(b['pg'])
        elif al and b['cat'] == 'Text' and not re.match(r'^(Capitulum|Ad Benedictus)', b['t']): al[-1] = al[-1][:-1] + b['t'] if re.search(r'\w-$', al[-1]) else al[-1] + ' ' + b['t']
        elif al: break
    ants = V.ants5(al)
    if len(ants) != 5 or len(keys) != 5: raise SystemExit('%s Lauds: %d antiphons, %d psalms' % (date, len(ants), len(keys)))
    adv = blocks_between(sec[('dom', 'laud2')], r'^IN DOMINICIS ADVENTUS', r'^DOMINICIS AB OCTAVA')
    cap = first(adv, r'^Capitulum'); capt = adv[adv.index(cap) + 1]; capt2 = adv[adv.index(cap) + 2]; hy = blocks_between(adv, r'^Hymnus$', r'^V\.'); hyl, hyp = lines_of(hy[1:])
    vb = first(adv, r'^V\. Vox clamántis'); bp = z.piece_after(T, r'^Ad Benedictus'); ante = first(S.blocks(291, 291), r'^Ante Laudes'); ot = oratio(key)
    if bp is None: raise SystemExit('%s: Ad Benedictus' % date)
    V.lauds_feast(day, H, (ante['t'], [ante['pg']], 'machine'), None, [(k, a, [p, rub['pg']], 'machine') for k, a, p in zip(keys, ants, ap_)],
                  (re.sub(r'^Capitulum\s*', '', cap['t']), capt['t'] + ' ' + capt2['t']), [cap['pg'], capt['pg'], capt2['pg']], 'machine', hyl, hyp, 'machine', vb['t'], [vb['pg']], 'machine',
                  z.ant_of(bp['l'][0]), bp['pg'], 'machine', ot['l'][0], ot['pg'], 'machine', [lambda m=m: z.memoria_add(day, 'Laudes', m) for m in z.mem_list(e['laudes']['memoriae'], date, 'laud')])
    # ---------------- Prime and the Hours
    rbA = first(S.blocks(292, 292), r'^R\. Jesu Christe'); pr_rub = first(S.blocks(292, 292), r'^Psalmus Confitémini cum duobus sequentibus')
    V.prime(day, 'Prima', ants[0], ap_[:1], 'machine', ['117:1#1', '118:1', '118:17'], 'p. 214 (pdf 292): "%s"' % pr_rub['t'], e['preces']['prima'], rbA['t'], [rbA['pg']], 'machine',
            note='p. 214 (pdf 292): "Versus Qui ventúrus es in mundum, dicatur ad Primam per totum Adventum"')
    A.pretiosa(day, 'Prima', V.lectio_evangelium_extra)
    for H, hk, n in (('Tertia', 'tert', 1), ('Sexta', 'sext', 2), ('Nona', 'non', 4)):
        ks, (cap_, capp), (rbt, rbp), (vt, vp) = V.sunday_hours(hk)
        V.minor(day, H, hk, ants[n], [ap_[n]], 'machine', ks, cap_, capp, 'machine', rbt, rbp, 'machine', vt, vp, 'machine', ot['l'][0], ot['pg'], 'machine')
    f = z.wd(date)
    if e['vesperae']['of'] == 'cur': VS = ('sun', vo(key, 'v2', date), z.mem_list(e['vesperae']['memoriae'], date, 'vesp'))
    else: VS = z.vesp_of(date, e)
    z.vespers_any(day, e, f, VS)
    z.compline24(day, e, 'dom' if e['completorium']['psalms'] == 'dom' else f)
    return day
def resps(T, key):
    """the nine responsories; the first of the Sunday I with its three versicles ("Aspíciens a longe"), as printed"""
    RS = A.responsories(T)
    if key == 'Adv1':
        i = next(k for k, b in enumerate(T) if b['t'].startswith('R. j. ')); g = [T[i]]; k = i + 1
        while re.match(r'^(V\. (j|ij|iij)\. |Glória Patri)', T[k]['t']): g.append(T[k]); k += 1
        fin = T[k]; tx = ' '.join(re.sub(r'\s+', ' ', b['t']) for b in g).replace('V. ij.', 'V.').replace('V. iij.', 'V.').replace('V. j.', 'V.')
        if not fin['t'].startswith('Finita resumptione'): raise SystemExit('Adv1: R. j')
        RS['j'] = (tx, [b['pg'] for b in g], '"%s" (p. 210, pdf 288)' % fin['t'])
    miss = [n for n in LN if n not in RS]
    for n in miss: raise SystemExit('%s: R. %s not found' % (key, n))
    return RS
