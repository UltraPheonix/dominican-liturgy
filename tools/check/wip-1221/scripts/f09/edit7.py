import re
p='/tmp/wt-f09/tools/b09/build.py'; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# item 7
rep("""    \"\"\"the season used for a feast's Office on a day whose Tempore is wholly proper but admits feasts\"\"\"
""","""    \"\"\"the season used for a feast's Office on a day whose Tempore is wholly proper but admits feasts\"\"\"
    # B. Gundisalvi within the octave of the Epiphany is not in Paschal time: Compline has Te lucis with the strophe 'Glória tibi Dómine, qui
    # apparuísti', 'in fine omnium Hymnorum ejusdem metri, etiam de Sanctis per Octavam Epiphaniæ' (vol. 1 p. 247, pdf 333)
    if s == 'nat': return 'nat'
""")
rep("    if s in ('pent', 'tri', 'nat'): return 'pasch' if (d - easter(d.year)).days < 49 else 'pt'","    if s in ('pent', 'tri'): return 'pasch' if (d - easter(d.year)).days < 49 else 'pt'")
# item 6
rep("quicumque=((w == 0 and kk not in NATSS9) or kk == 'pent56')","quicumque=((w == 0 and kk not in NATSS9 + TOTUM9) or kk == 'pent56')")
rep("""    pal = alle9(d)
    H['Prima'] = prime9(""","""    pal = alle9(d)
    # 'in omnibus Dominicis, nisi festum Totum Duplex evenerit, dicatur Symbolum sancti Athanasii' (vol. 1 p. 29, pdf 115); 'Si in die Dominica de eo
    # fiat Officium, in Prima dimittitur Symbolum S. Athanasii : excepto festo SS. Trinitatis, in quo dicitur' (§ XVI n. 2, pdf 51): not on the
    # Finding of our Lord nor at Pentecost (Ordo 1913, 12 Jan. and 11 May: no 'Q.')
    H['Prima'] = prime9(""")
# item 5
rep("""    if w != 0 and (kk in NATOCT9 or kk == 'nat-0105'): preces_put9(H, compl=kk != 'nat-0105')""","""    # the octave of the Epiphany is a Simplex one ('Ad Primam et Completorium dicuntur Preces', § XXI n. 3, pdf 54). Prime: 'Preces et Oratio In hac hora'
    # (vol. 1 p. 260, pdf 346); the octave day: 'Preces (nisi Dominica fuerit)' (p. 286, pdf 372; Ordo 1913, 13 Jan.: 'In Prim. preces'). Compline: 'Si in
    # Vesperis Officium fuerit de Octava, dicantur Preces in Completorio, finita post Canticum Nunc dimittis. Aña Allelúia, Omnes de Saba vénient.'
    # (p. 261, pdf 347); the eve of the octave day: 'Finita post Canticum Nunc dimíttis Antiphona, dicantur Preces' (p. 281); its own evening:
    # 'Omittantur Preces' (p. 287, pdf 373). Not when the evening is of tomorrow's feast (the Inventio, B. Gundisalvi)
    if w != 0 and (kk in OCTEP9 or kk == 'nat-0113'):
        preces_put9(H, compl=kk in OCTEP9 and (eve9(d) or ('nat-0113',))[0] == 'nat-0113' and off9(d + datetime.timedelta(days=1))['kind'] != 'feast')
    if w != 0 and (kk in NATOCT9 or kk == 'nat-0105'): preces_put9(H, compl=kk != 'nat-0105')""")
rep("""or md >= (12, 25) or (1, 6) <= md <= (1, 13) or md == (1, 1)
""","""or md >= (12, 25) or md in ((1, 1), (1, 6), (1, 13))
    # the octave of the Epiphany is Simplex: 'in die Octava Octavæ Simplicis, non vero infra Octavam Simplicem'; its own page: 'AD PRETIOSA. Legendum est de
    # Constitutionibus.' (vol. 1 p. 260, pdf 346; Ordo 1913, 7 Jan.: 'Constit. et Preces in Prima ... Ita fit per tot. oct., cum de ea agitur')
""")
rep("if r[0] == const and (gospel9(d, None) or","if r[0] == const and (gospel9(d, 'Totum Duplex' if key9(d) in TOTUM9 else None) or")
# item 3 (A3)
rep("""def prime9(d, s, e, ant, oratio=None, quicumque=False, hymn=True, dox=None, alle=False):
    \"\"\"Prime of a proper day: the chapter Regi sæculórum, ℟. Jesu Christe with the verse the files print, then as in the psalter\"\"\"
""","""def horalle9(d, E=None, kk=None):
    \"\"\"the short responsories of the Hours with the double Allelúia outside Paschal time. Totum Duplex: 'Responsoria Horarum, etiam extra tempus
    Paschale, dicuntur cum duplici ALLELUIA, præterquam a Septuagesima usque ad Pascha' (§ XVI n. 2, vol. 1 pdf 51). Solemn Octaves: 'dicuntur quotidie
    (extra Septuagesimam tamen) cum ALLELUIA; quod etiam servetur in festis Duplicibus, et in Octavis aut festis Simplicibus, infra Octavas Solemnes
    occurrentibus' (§ XXII n. 2, pdf 55; an Advent Sunday in them is of the Sunday, § XXII n. 5). 'R℟. de Communi Sanctorum ad Horas cum duplici
    Allelúia. dicantur in festis Totis Duplicibus et infra Octavas Solemnes extra Septuagesimam' (p. 33*, pdf 1339). Christmas to the Epiphany's octave
    day: natalle9. Prime is one of the Hours ('Responsoria ad Primam, Tertiam, Sextam et Nonam', p. 770, pdf 856).
    E: the feast's Office (_rk 4 also for a day of a solemn Octave), kk: the key of a day of the Proper of Time\"\"\"
    n = (easter(d.year) - d).days
    if natalle9(d): return True
    if 1 <= n <= 63: return False       # from Septuagesima
    return bool(E and (E['_rk'] >= 4 or in_solemn_oct9(d))) or kk in TOTUM9 + CCOCT9
def allresp9(r):
    \"\"\"a short responsory of the Common in that form, as the book prints it: 'R. Reges Tharsis et ínsulæ múnera ófferent, * Allelúia, allelúia. Reges
    Tharsis. V. Reges Arabum et Saba dona addúcent. Allelúia. Glória. Reges Tharsis.' (vol. 1 p. 257, pdf 343)\"\"\"
    if not isinstance(r, (list, tuple)) or len(r) < 5 or not all(isinstance(x, str) for x in r) or re.search('allel', ' '.join(r[:2]), re.I): return r
    return [r[0].rstrip() + ' ' + lc1(r[1].strip()).rstrip(' .,:;') + ',', 'Allelúia, allelúia.', r[2], 'Allelúia.', r[4]]
def prime9(d, s, e, ant, oratio=None, quicumque=False, hymn=True, dox=None, alle=False, dbl=False):
    \"\"\"Prime of a proper day: the chapter Regi sæculórum, ℟. Jesu Christe with the verse the files print, then as in the psalter\"\"\"
""")
rep("if alle or natalle9(d): L_.append(","if alle or dbl or natalle9(d): L_.append(")
rep("or kk == 'pent56'), dox=dox, alle=pal)","or kk == 'pent56'), dox=dox, alle=pal, dbl=horalle9(d, kk=kk))")
rep("quicumque=d.weekday() == 6 and E.get('_rank') == 'Duplex')","quicumque=d.weekday() == 6 and E.get('_rank') == 'Duplex', dbl=horalle9(d, E))")
rep("""        X['resp'] = [m.group(1), m.group(2), m.group(3), '', m.group(4) or ''] if m else None
""","""        X['resp'] = [m.group(1), m.group(2), m.group(3), '', m.group(4) or ''] if m else None
    if not tp and horalle9(d, E): X['resp'] = allresp9(X.get('resp'))
""")
rep("""ALLE2_9 = '℟℟. ad Horas cum duplici Allelúia dicantur in festis Totis Duplicibus et infra Octavas Solemnes extra Septuagesimam.'   # Commune Apostolorum, p. 26*""",
"""ALLE2_9 = '℟℟. de Communi Sanctorum ad Horas cum duplici Allelúia. dicantur in festis Totis Duplicibus et infra Octavas Solemnes extra Septuagesimam.'   # Commune Apostolorum, vol. 1 p. 33* (pdf 1339, seen)""")
s=s.replace("'R℟. de Communi","'R. R. de Communi")
open(p,'w',encoding='utf-8').write(s)
p='/tmp/wt-f09/tools/b09/fix/tempora_nat3.json'; t=open(p,encoding='utf-8').read()
i=t.index('"title": "S. Thomæ Ep. et Mart."'); j=t.index('"Totum Duplex"',i); assert j-i<300,(j-i); t=t[:j]+'"Simplex"'+t[j+len('"Totum Duplex"'):]; open(p,'w',encoding='utf-8').write(t)
p='/tmp/wt-f09/tools/b09/pasch_read/nat2.py'; t=open(p,encoding='utf-8').read(); a="mk('1229','S. Thomæ Ep. et Mart.','S. Thomæ Ep. et Mart.','Totum Duplex'"; assert t.count(a)==1; open(p,'w',encoding='utf-8').write(t.replace(a,a.replace('Totum Duplex','Simplex')))
