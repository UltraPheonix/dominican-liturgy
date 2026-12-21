exec(open('/tmp/f09/edit1.py').read().split('# --- finish24')[0])
B='tools/b09/build.py'
sub(B,[
# A7 / A8 hymns
("HYPAGE9 = {('Verbum supérnum pródiens', '2'): 'A Patre olim'}   # the book's page names which of two hymns with one incipit",
 """HYPAGE9 = {('Verbum supérnum pródiens', '2'): 'A Patre olim',   # the book's page names which of two hymns with one incipit
           ('Verbum supérnum pródiens', '195'): 'A Patre olim'}    # the Vigil of Christmas prints Advent's hymn in full (vol. 1 p. 195, pdf 281), not Corpus Christi's"""),
("""    p_ = hyplain9(spec, abbr_from)
    if p_:
        if dox""","""    p_ = hyplain9(spec, abbr_from)
    if p_ is None and HYM9.get(spec) and not HYMALT9.get(spec):      # the hymn is known, only its last strophe ('etc. ut in j. Vesperis') is not found: never another hymn of the same first words (30 Dec. had All Saints')
        print('hymn: last strophe not found:', spec); return None
    if p_:
        if dox"""),
("""    v1hy = g9(e, 'v1', 'hymn') or g9(VT9.get(e.get('_week_of') or ''), 'v1', 'hymn')
""","""    v1hy = g9(e, 'v1', 'hymn') or g9(VT9.get(e.get('_week_of') or ''), 'v1', 'hymn')
    if kk == 'nat-1230': v1hy = g9(VT9['nat-1225'], 'v1', 'hymn')     # 'Hymnus Christe Redémptor ómnium., ut in Nativitate Domini, pag. 201.' (vol. 1 p. 222, pdf 308), whose last strophe is 'ut in j. Vesperis'
"""),
# A11 psalms of the Vigil of the Epiphany; the Circumcision
("""        ps9 = {'nat-1230': [2, 18, 44, 47, 71, 84, 88, 95, 97], 'nat-0105': [2, 18, 23, None, 47, None, 95, 96, 97]}.get(kk, [28, 45, 46, 65, 71, 85, 86, 95, 96])
        if None in ps9:
            rows.append(P9('<h>In Nocturno</h>\\n' + ('<r>Ant.</r> %s\\n' % a1 if a1 else '') + ph9('Psalmi (Psalmus post Ps. 23 et Psalmus post Ps. 47)') + '\\n<n>Psalmi 2, 18, 23, 47, 95, 96, 97: ut in Circumcisione.</n>'))
        else: rows +=""",
"""        # 5 Jan.: 'Super Psalmos sola Aña. Dóminus dixit ad me ... Psalmus Quare fremuérunt gentes. cum octo ceteris ut in Circumcisione, pag. 230. et
        # sequentibus.' (vol. 1 p. 245, pdf 331): the nine psalms of 1 Jan. (NOC_PS9)
        ps9 = {'nat-1230': [2, 18, 44, 47, 71, 84, 88, 95, 97], 'nat-0105': [p_ for g_ in NOC_PS9['nat-0101'] for p_ in g_]}.get(kk, [28, 45, 46, 65, 71, 85, 86, 95, 96])
        rows +="""),
("'nat-0101': [[2, 18, 23], [None, 47, None], [95, 96, 97]],",
 "'nat-0101': [[2, 18, 23], [44, 47, 86], [95, 96, 97]],     # vol. 1 pp. 230-234: pp. 232-233 (Pss. 44 and 86) are missing from the scan; the two psalms as the Breviarium S.O.P. 1924 prints the same day (note on 1 Jan.)\n          "),
# A6 the eve of the Vigil of Christmas
("""    if animarum9(x): pass
""","""    if animarum9(x): pass
    # the Vigil of Christmas has no I Vespers: its page begins 'AD MATUTINUM' (vol. 1 p. 195, pdf 281); for the concurrence it is a feria of
    # Advent. A Duplex on 23 Dec. keeps its II Vespers with the feria's Memoria (§ XV with § XIV; § XXXII nn. 2-3, vol. 1 pdf 66; Ordo 1913,
    # 23 Dec.: 'In V. m. sequ. (Ana: O Emanuel)')
    elif key9(x) == 'nat-1224': r = {'kind': 'fer'}
"""),
# A4 St Thomas
("""    v = res9(S_.get('vr'), 'vr') if S_.get('vr') else (tuple(cap[3:5]) if cap else None)
    o = res9(S_.get('oratio') or X.get('oratio'), 'or') if (S_.get('oratio') or X.get('oratio')) else week_oratio(d, s)
    L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % (title(d, s, wk, n) or 'De Feria')""",
"""    if where == 'laud' and d.strftime('%m%d') == '1221' and any(c['title'].startswith('S. Thomæ Apóstoli') for c in ECAL.get(d, [])[:1]):
        # 'Ad Memoriam de Adventu, omissa Antiphona Feriæ currentis, dicitur sequens Aña. Nolíte timére: quinta enim die véniet ad vos Dóminus
        # noster. ... Si vero festum S. Thomæ transferatur, dimittatur Aña Nolíte timére., et dicatur Antiphona signata ad Benedictus Feriæ
        # currentis.' (vol. 1 p. 747, pdf 833; the same p. 188, pdf 274)
        a = 'Nolíte timére: quinta enim die véniet ad vos Dóminus noster.'
    v = res9(S_.get('vr'), 'vr') if S_.get('vr') else (tuple(cap[3:5]) if cap else None)
    o = res9(S_.get('oratio') or X.get('oratio'), 'or') if (S_.get('oratio') or X.get('oratio')) else week_oratio(d, s)
    L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % (title(d, s, wk, n) or 'De Feria')"""),
# A5 the verse of Prime in Advent
("""    return 'Qui sedes ad déxteram Patris.' if k < 0 or k > 55 or k >= 49 else None
""","""    # 'Versus Qui ventúrus es in mundum. dicatur ad Primam per totum Adventum, etiam in festis Sanctorum, nisi aliter notetur.' (vol. 1 p. 165, pdf 251)
    if season(d)[0] == 'adv': return 'Qui ventúrus es in mundum.'
    return 'Qui sedes ad déxteram Patris.' if k < 0 or k > 55 or k >= 49 else None
def natalle9(d):
    \"\"\"the short responsories of the Hours with the double Allelúia from Christmas to the octave day of the Epiphany: 'Ab hac die usque in
    crastinum Octavæ Epiphaniæ exclusive, quotidie dicuntur Responsoria Horarum cum Allelúia., excepto festo sanctorum Innocentium' (vol. 1
    p. 214, pdf 300; 'etiam in festis Sanctorum', p. 257, pdf 343); the Innocents: 'Responsoria ad Primam, Tertiam, Sextam et Nonam dicantur
    absque Allelúia., nisi Dominica fuerit' (p. 770, pdf 856): Prime is one of them\"\"\"
    md = d.strftime('%m%d')
    return (md >= '1225' or md <= '0113') and not (md == '1228' and d.weekday() != 6)
"""),
# A2 Prime in Christmastide
("""            if alle: L_.append(rbr9(['Jesu Christe Fili Dei vivi miserére nobis,',""","""            if alle or natalle9(d): L_.append(rbr9(['Jesu Christe Fili Dei vivi miserére nobis,',"""),
# A9 the Gospel printed AD PRETIOSA
("""                    H['Prima'][i] = P9(ordt9('pretiosa_lectio_evang').replace('{GOSPEL}', '⟦c⟧' + ph9('Lectio de Evangelio')))
        if H.get('Prima'):""","""                    H['Prima'][i] = P9(ordt9('pretiosa_lectio_evang').replace('{GOSPEL}', pretgosp9(ent9(d) or {}) or '⟦c⟧' + ph9('Lectio de Evangelio')))
        if H.get('Prima'):"""),
("""def ordpost9(d, H, rkname, vnext):""","""def pretgosp9(e):
    \"\"\"the Gospel a day of the Proper of Time prints under 'AD PRETIOSA. Evangelium.' (Christmas: 'Secúndum Joánnem. Cap. 1. In princípio erat
    Verbum', vol. 1 p. 213, pdf 299, not the first Gospel of its Matins); None when the page prints none (then fill09.py: vol. 1 p. 300)\"\"\"
    for r in e.get('rubrics') or []:
        m = re.match(r'Ad Pretiosa\\. .*?Secúndum (Matth[æǽ]um|Marcum|Lucam|Joánnem)\\. Cap\\. (\\d+)\\. (.+?) Tu autem Dómine\\.?$', r)
        if m: return '⟦c⟧<r>Secúndum %s. Cap. %s.</r>\\n⟦c⟧%s Tu autem Dómine miserére nostri.\\n⟦c⟧<r>℟.</r> Deo grátias.' % (m.group(1), m.group(2), cf9(m.group(3)))
    return None
def ordpost9(d, H, rkname, vnext):"""),
# A12 Psalm 94
("""        if not os.path.isdir(DO):""","""        if key in PSADD9 and key in SH[shard]: pass
        if not os.path.isdir(DO):"""),
])
sub(B,[("""        if key in PSADD9 and key in SH[shard]: pass
""",""),
("""            if key in OLD9[shard]: SH[shard][key] = OLD9[shard][key]; return '§' + key
        SH[shard][key] = '\\n'.join(psalm_lines(num, lang))
""","""            if key in OLD9[shard]: SH[shard][key] = psadd9(key, OLD9[shard][key]); return '§' + key
        SH[shard][key] = psadd9(key, '\\n'.join(psalm_lines(num, lang)))
"""),
("""OLD9 = {}
def psref(num, lang):""","""OLD9 = {}
# a verse the source of the psalms left out: Ps. 94, 6, printed on the Epiphany, In III. Nocturno (vol. 1 p. 252, pdf 338, read on the page):
# 'Veníte adorémus, et procidámus : et plorémus ante Dóminum, qui fecit nos. * Quia ipse est Dóminus Deus noster :'
PSADD9 = {'09.L94': ('<n>94:5</n>', '<n>94:6</n> Veníte adorémus, et procidámus: et plorémus ante Dóminum, qui fecit nos. * Quia ipse est Dóminus Deus noster:'),
          '09.E94': ('<n>94:5</n>', '<n>94:6</n> Come let us adore and fall down: and weep before the Lord that made us. For he is the Lord our God:')}     # Douay-Rheims
def psadd9(key, t):
    if key not in PSADD9 or PSADD9[key][1].split(' ')[0] in t: return t
    a, x = PSADD9[key]; L_ = t.split('\\n'); i = next(k for k, l in enumerate(L_) if l.startswith(a)); return '\\n'.join(L_[:i + 1] + [x] + L_[i + 1:])
def psref(num, lang):"""),
])
