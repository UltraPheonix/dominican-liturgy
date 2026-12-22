# applies my corrections to orig/burial.py -> burial.py ; every replacement must hit as often as stated
import re
s=open('orig/burial.py',encoding='utf-8').read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# 1. the washing and vesting stands in the Commendation, where the book has it
i=s.index("    # 1 ------------------------------------------------------------ the washing and vesting"); j=s.index("    # 2 ------------------------------------------------------------ the carrying to the church")
s=s[:i]+"    # 1: the washing and vesting of the body stands in the Commendation of the soul (commendation.py), where the books have it (1913 pp. 185-186, 1930 p. 183)\n\n"+s[j:]
r("          sh='When the body lies on the bier, the community gathers about it. The psalm that is being said is ended with *Réquiem ætérnam,* and the Psalter stops.'),",
  "          sh='When the body lies on the bier, the community gathers about it. The psalm that is being said is ended with *Réquiem ætérnam,* and the Psalter stops.',\n"
  "          note='The washing and the clothing of the body come before this. They stand in the Commendation of the soul, where the book has them (‹pp. 185–186¦p. 183›).'),")
r("sub='From the washing and vesting of the body to the grave, the return, and the days after.'","sub='From the carrying of the body to the church to the grave, the return, and the days after.'")
# 2. the Líbera me at the carrying of a friar: in 1913 with the verse Creátor and the responsory again, as the Breviary of 1909 prints it for this procession
r("""    two = (' The rubric says “with its verses”, and does not say which. These two always belong to it; the others are marked in the book for All Souls’ Day, for the weekly procession, for the burial of lay people and for the exequies at a grave (‹pp. 286–288¦pp. 284–286›).')""",
  """    two = (' The rubric says “with its verses”, and does not say which. The Breviary of 1909 prints them for this same procession (vol. 1, pp. 247*–248*): Dies illa, Tremens and Creátor, and then the responsory again; so they are given here.' if a else
           ' The rubric says “with its verses”, and does not say which. These two always belong to it; the others are marked in the book for All Souls’ Day, for the weekly procession, for the burial of lay people and for the exequies at a grave (pp. 284–286). '
           'The Breviary of 1924 does not have this procession; the older one of 1909 adds the verse Creátor here (in this book, pp. 284–285), and repeats the responsory.')
    CREA = lambda **o: T('Creátor ómnium rerum Deus, qui me de limo terræ formásti, et mirabíliter próprio sánguine redemísti, corpúsque meum licet modo putréscat de sepúlcro fácies in die judícii resuscitári: exáudi, exáudi me, ut ánimam meam in sinu Abrahæ Patriárchæ tui júbeas collocári.',
          'O God, Creator of all things, who didst form me of the slime of the earth, and wonderfully redeem me with thine own blood, and wilt raise my body from the grave on the day of judgment, though now it decay: hear me, O hear me, and bid my soul be laid in the bosom of Abraham, thy patriarch.', B((287, 288), (284, 285)), ref=1, lab='℣.', **o)
    TOTUM = lambda **o: R('℟. *Líbera me.* totum ex integro usque ad ℣. ‹*Dies illa.* repetatur.¦*Dies illa,* repetatur.›', 'Let the ℟. *Deliver me* be repeated whole, as far as the ℣. *That day.*', B(288, 285), ref=1, sh='Then the whole responsory *Líbera me* is repeated, as far as the verse *Dies illa.*', **o)""")
r("        lib(more=two), dies(), resu(), trem(),\n","        lib(more=two), dies(), resu(), trem()] + ([CREA(), TOTUM()] if a else []) + [\n")
i=s.index("        T('Creátor ómnium rerum Deus, qui me de limo terræ formásti", s.index("part('exs'")); j=s.index("        R('Alioquin cantata resumptione",i)
s=s[:i]+"        CREA(fold=CR), TOTUM(fold=CR),\n"+s[j:]
# 3. Orémus after the rubric of its own case, as the book has it
r("""        if rub: out.append(R({1: 'Si ‹Frater¦frater› defunctus fuerit Sacerdos, vel Episcopus, dicatur hæc Oratio:',""","""        own = (lambda q, z: [orem(q, z, **o)]) if form == 1 else (lambda q, z: [])   # (each of the three prayers has its own “Orémus” after its rubric)
        if rub: out.append(R({1: 'Si %s defunctus fuerit Sacerdos, vel Episcopus, dicatur hæc Oratio:' % ('Frater' if a or p[0] == 302 else 'frater'),""")
r("form], p[0], cc(PB), sh='', **o))\n","form], p[0], cc(PB), sh='', **o))\n        out += own(B(189, p[1]), cc(PB))\n")
r("form], p[2], cc(MA), sh='', **o))\n","form], p[2], cc(MA), sh='', **o))\n        out += own(p[2], cc(MA))\n")
r("form], p[4], cc(FE), sh='', **o))\n","form], p[4], cc(FE), sh='', **o))\n        out += own(p[4], cc(FE))\n")
r("        + porta(B(189, 187), com=0) + dom(B(189, 187)) + [orem(B((189, 190), (187, 188)))]\n","        + porta(B(189, 187), com=0) + dom(B(189, 187))\n")
r("            + porta(302) + dom(302) + [orem(302)] + person(","            + porta(302) + dom(302) + person(")
# 4. accents that the print has dropped, set right with a note (the same words have them elsewhere in the same book)
r("beatitúdine ‹perfruátur¦perfruatur›, '","beatitúdine perfruátur, '")
r("note='The book prints “servi tui” only. For a sister the words are “ancíllæ tuæ”, after the “ancílla tua” of its prayers on pp. 193 and 196.' if a else None),",
  "note='The book prints “servi tui” only. For a sister the words are “ancíllæ tuæ”, after the “ancílla tua” of its prayers on pp. 193 and 196.' if a else None, fix=None if a else 'The book prints “perfruatur”, without the accent.'),")
r("('‹Fuérunt¦Fuerunt› mihi lácrimæ","('Fuérunt mihi lácrimæ"); r("me de ‹útero¦utero› matris","me de útero matris")
r("    if not a: next(l for l in PS41 if 'ínvocat' in l['la'])['fix'] = 'The book prints “invócat”.'",
  "    if not a:\n        next(l for l in PS41 if 'ínvocat' in l['la'])['fix'] = 'The book prints “invócat”.'\n        next(l for l in PS41 if 'Fuérunt' in l['la'])['fix'] = 'The book prints “Fuerunt”, without the accent.'")
r("te súpplices ‹deprecámur¦deprecamur›: ut","te súpplices deprecámur: ut")
r("miserátio tua ‹sóciet¦societ› Angélicis","miserátio tua sóciet Angélicis")
r("sinum Abrahæ eam ‹collocet¦cóllocet›.","sinum Abrahæ eam cóllocet.")
r("Sanctórum ómnium cœtibus {aggregátus","Sanctórum ómnium ‹cœtibus¦cœ́tibus› {aggregátus")
# 5. small things of the page
r("R('In Anniversario pro ‹pluribus¦pluribus:›', 'On the anniversary of several‹¦:›'","R('In Anniversario pro pluribus:', 'On the anniversary of several:'")
r("part('exs', 'De Exsequiis faciendis post Missam conventualem supra Sepulcra Defunctorum',","part('exs', 'De Exsequiis faciendis post Missam conventualem‹, supra Sepulcra Defunctorum, in eorum Anniversario, vel in die VII. aut XXX.¦ supra Sepulcra Defunctorum in eorum Anniversario vel in die VII aut XXX› ab eorum depositione',")
r("P.append(dict(id=id, la=la, en=en, lines=lines))","P.append(dict(id=id, la=pick(la), en=en, lines=lines))")
r("note='The Gradual Psalms are not written out here. The Breviary lists them on p. ‹158* (1909, vol. 1)¦139* (1924)›.'","note='The Gradual Psalms are not written out here; they stand in the rite of Viaticum on this site. The versicles and prayers which the Breviary puts in after every five (‹1909, vol. 1, pp. 158*–159*¦1924, pp. 139*–140*›) are left out at a burial (Cæremoniale 1869, n. 335).'")
# 6. the same English for the same Latin (the Commendation, the Office)
r("Eternal rest give unto","Eternal rest give to",7)
r("ye Saints of God; meet {him|her}, ye Angels","ye Saints of God, come to meet {him|her}, ye Angels")
# 7. Psalm 148 or 150 in 1930: the evidence
r("""But the Lauds of the Dead of this edition have only Psalm 150 in that place (p. 268), and Psalm 148 stands nowhere in the book. '
                              'Its words here are those of the Breviary of 1924, p. 13. Which of the two psalms is meant the book does not make clear; Psalm 150 is given below.')""",
  """But the Lauds of the Dead of this edition have only Psalm 150 under this antiphon (p. 268), as the Breviary of 1924 has (p. 163*), and Psalm 148 stands nowhere in the book. '
                              'The rubric is that of 1913, whose Lauds of the Dead still had Psalms 148, 149 and 150 there; in the burial of a child the edition of 1930 changed the same rubric to the first words of Psalm 150 (p. 226), and left this one as it was. '
                              'So Psalm 150 may well be meant; the page itself says 148. The words of Psalm 148 here are those of the Breviary of 1924, p. 13; Psalm 150 is given below.')""")
r("in the bosom of Abraham. ⁎ In the sight of the Most High.', B(194, 192), lab='℣.'),","in the bosom of Abraham. ⁎ In the sight of the Most High.', B(194, 192), lab='℣.', fix='The book prints “collocet”, without the accent.' if a else None),")
r("' + XTE, B((194, 195), (192, 193))),","' + XTE, B((194, 195), (192, 193)), fix=None if a else 'The book prints “deprecamur”, without the accent.'),")
r("with the choirs of Angels. ' + XTE, B(196, 194)),","with the choirs of Angels. ' + XTE, B(196, 194), fix=None if a else 'The book prints “societ”, without the accent.'),")
r("    PS41 = psalm(41, end='')\n","    PS41, PS138 = psalm(41, end=''), psalm(138, end='')\n")
r("        + psalm(138, end='') + [","        + PS138 + [")
r("'The book prints “Fuerunt”, without the accent.'","'The book prints “Fuerunt”, without the accent.'\n        next(l for l in PS138 if 'útero' in l['la'])['fix'] = 'The book prints “utero”, without the accent.'\n        next(l for l in ps117 if 'tu, exaltábo' in l['la'])['note'] = 'The book has no “et” before “exaltábo te” here; its edition of 1913 has it (p. 199), and so has the Breviary of 1924 (p. 24).'")
open('burial.py','w',encoding='utf-8').write(s)
