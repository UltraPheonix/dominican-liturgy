# The Communion of a sick friar or sister by way of Viaticum: the text of both editions, line by line (read by tools/rites/build.py).
# The Latin was read on the page images: Processionarium of 1913, pp. 162-166 (pdf = page + 16), and of 1930, pp. 158-161 (double pages, pdf = (even page + 26) / 2).
# The marks and keys are those explained in anointing.py. More: via (1930 only, its p. 161): viat = by way of Viaticum | ord = a Communion of the sick that is not Viaticum: the priest with one server
#   "omnia peragat, ut supra, omittendo interrogationes": so everything stands as for Viaticum, only the question of faith is left out; what p. 161 gives otherwise (the psalm on the way, what the server does) is said in its place.
# The 15 Gradual Psalms, which the books only name, are in psalms_sick.txt (sick_psalms.py); Psalm 50 is the Processional's own (p. 9). The words that the Anointing has too are taken from anointing.py, so that they stay one text.
import os, re
from anointing import E as A, CONF, MIS, PER_LA, PER_EN, EN_DOM
from sick_psalms import psalm, star
D = os.path.dirname(os.path.abspath(__file__))

SW = [dict(id='via', label='Communion is given', vals=[['viat', 'as Viaticum'], ['ord', 'not as Viaticum']], dflt='viat', ed='1930')]
SICK = '{sick friar|sick sister|sick friars|sick sisters}'
HE, HIM, FRS = '{he|she|they|they}', '{him|her|them|them}', '{friars|sisters|friars|sisters}'
GR = 'The fifteen Gradual Psalms'

E = {}
E['bell'] = ('When a sick man is to receive Communion, let a signal be given by strokes of the bell of the Chapter, or of the one with which the first signal for the Hours is usually rung, but somewhat longer than the first signal for the Hours; '
             'and after a short interval let the same bell be rung again, but a little longer than before.')
E['sacr'] = 'Meanwhile let the Sacristan see to the ministers, and to candles for those who accompany the most holy Sacrament, to the canopy or baldachin, and to the other things that are needed.'
E['alt1'] = ('When the friars have gathered, let the Prelate, or the one to whom it has been entrusted, vested in a camisia and surplice with a stole, go with the community from the sacristy to the church, candle-bearers in surplices going before with lighted candles;')
E['alt2'] = ('and going up to the altar where the Body of Christ is kept, having first knelt, let him reverently take the Body of Christ and put it in a pyx made ready for this, covered with its own lid (or in a chalice covered with a paten) and with a clean cloth;')
E['alt3'] = ('and, having first put on his shoulders a long and fitting veil, taking in both hands the vessel with the most holy Sacrament, covered with the ends of the veil that is on his shoulders, let him go, his head uncovered, under the canopy or baldachin '
             '(which is to be carried by those of higher rank, or by those to whom it has been entrusted), to the sick man, in this order:')
E['ord1'] = ('First let the candle-bearers go, and two other friars without surplices, one of whom is to carry a lantern with a light and a small bell, ringing it, and the other holy water, and cruets with wine and water; then let the community follow, beginning from the juniors; '
             'in the last place the priest carrying the Body of Christ,')
E['ord2'] = 'saying the Gradual Psalms by turns with the community; and around the Sacrament let some friars carry lighted candles.'
E['arr'] = 'When the priest has come to the sick man, let him say in a somewhat raised voice:'
E['resp'] = 'Let the community answer:'
E['pyx'] = ('Then let him set down the pyx with the most holy Sacrament on a corporal spread on a table covered with a clean cloth, on which there are to be two candlesticks with lighted candles and the image of the most holy Crucified between them. '
            'Having genuflected, let the priest, turned towards the sick man, say the antiphon:')
E['asp4'] = 'And let him sprinkle the sick man and the room with holy water.'
E['then'] = 'Then let him say:'
E['his'] = 'When these things are done, let the priest hold the Eucharist before the sick man, and ask him:'
E['back'] = 'Afterwards let them go back to the sacristy in the order in which they came, the lights put out, and without ringing the small bell: unless it should happen that the Body of the Lord is carried back.'
E['o1'] = '¶ In the Communion of the sick which is not given by way of Viaticum, let the priest with one server do everything as above, leaving out the questions.'
E['o2'] = 'On the way to the sick man let him say the Psalm *Have mercy on me*, or others, by turns with the server, who is to carry the light and the small bell,'
E['o3'] = 'to say *I confess*, and to answer the priest.'
E['o4'] = 'Let the holy water and the vessel for the ablution be made ready in the cell of the sick man.'
E['abs1'] = '¶ ' + A['abs1']
# how the Gradual Psalms are said while the Sacrament is carried (Cæremoniale 1869, n. 335, p. 86, seen on the page): each with Glória Patri, without the Réquiem, the versicles and the prayers of the Breviary
E['g'] = 'The said Psalms are also said, without the Versicles and Prayers put in as above, and ending each with *Glory be to the Father*, while the most holy Sacrament is carried by way of Viaticum, and when it happens that it is carried back.'

def verses(name, n):
    """one psalm of the two files of the Penitential Psalms: [[verse, Latin, English]]"""
    out = {}
    for f in (os.path.join(D, name), os.path.join(os.path.dirname(D), 'ashes', 'psalms_en.txt')):
        on = False; out[f] = []
        for l in open(f, encoding='utf-8'):
            l = l.rstrip('\n')
            if l[:1] == '=': on = int(l.split()[1]) == n; continue
            if on and l.strip() and l[0] != '#': out[f].append(l.split('\t'))
    a, b = out.values(); assert [x[0] for x in a] == [x[0] for x in b]
    return [[x[0], x[1], y[1]] for x, y in zip(a, b)]

def rite(a):
    """a: the edition of 1913; else that of 1930"""
    ed = '1913' if a else '1930'
    pg = (lambda n: 'Processionarium 1913, p. %d (pdf %d)' % (n, n + 16)) if a else (lambda n: 'Processionarium 1930, p. %d (pdf %d)' % (n, (n - n % 2 + 26) // 2))
    def pp(p, q):
        x, y = [re.search(r'pdf (\d+)', pg(z)).group(1) for z in (p, q)]
        return re.sub(r'p\. \d+ \(pdf \d+\)', 'pp. %d-%d (pdf %s)' % (p, q, x if x == y else x + '-' + y), pg(p))
    brev = (lambda p, f: 'Breviarium 1909, vol. 1, p%s (pdf %s)' % (p, f)) if a else (lambda p, f: 'Breviarium 1924, p%s (pdf %s)' % (p, f))
    X = lambda x, y: x if a else y
    B = lambda v, o: v if a else '[[via=viat|%s]][[via=ord|%s]]' % (v, o)     # a short rubric in the two ways of 1930
    L = lambda k, la, en, p, **o: dict(k=k, la=la, en=en, src=pg(p) if isinstance(p, int) else p, **o)
    VI, OR = ({}, {}) if a else ({'if': 'via=viat'}, {'if': 'via=ord'})
    amen = lambda p, **o: L('A', 'Amen.', 'Amen.', p, **o)
    orem = lambda p, **o: L('O', X('Orémus.', 'Orémus'), 'Let us pray.', p, **o)
    dom = lambda p, rp, **o: [L('V', 'Dóminus vobíscum.', EN_DOM[0], p, **o), L('A', 'Et cum spíritu tuo.', EN_DOM[1], rp, **dict(o, **({'ref': 1} if rp != p else {})))]
    Pp = []
    part = lambda id, en, lines, **o: Pp.append(dict(id=id, en=en, lines=lines, **o))

    # the Gradual Psalms: the words of the Breviary of the edition, each with Glória Patri (Cæremoniale 1869, n. 335)
    G = GR if a else '[[via=ord|Or others (“vel alia”): for example the fifteen Gradual Psalms]][[via=viat|%s]]' % GR
    H = dict(help=1, fold=G)
    glo = L('T', X('Glória Patri, et Fílio, et Spirítui sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.', 'Glória Patri, et Fílio, et Spirítui Sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.'), A['gp'], brev('. 1', X(87, 77)), ve=1, **H)
    grad = [L('R', 'Prædicti Psalmi etiam dicuntur, absque interjectis Versiculis et Orationibus ut supra, et terminando singulos per *Gloria Patri,* dum defertur SS. Sacramentum per modum Viatici, et quando contigit illud reportari.', E['g'],
              'Cæremoniale 1869, p. 86 (pdf 113)', sh='Each of these psalms ends with *Glória Patri*. They are said without the versicles and prayers of the Breviary, also when the Sacrament is carried back.',
              note='The Processional says only “the Gradual Psalms”. How they are said here is in the Order’s Cæremoniale (1869, n. 335): each with Glória Patri, without the versicles and the prayers. The psalms are those of the Breviary %s, which prints them with the Réquiem, versicles and prayers.' % X('of 1909 (vol. 1, pp. 158*-159*)', 'of 1924 (pp. 139*-140*)'), **dict(H, **VI))]
    for n in range(119, 134): grad += psalm(ed, n, G) + [glo]

    # 1. the signal and the procession
    p2, p3 = X(163, 158), X(163, pp(158, 159))
    ad = [
      L('R', 'Quando communicandus est Infirmus, fiat signum per ictus cum Campana Capituli, vel illa qua solet pulsari primum signum ad Horas, aliqualiter tamen prolixius quam sit primum signum ad Horas; et facto modico intervallo, iterum pulsetur eadem Campana, '
             'sed aliquantulum prolixius quam prius.', E['bell'], X(pp(162, 163), 158),
        sh='When {a sick friar is|a sick sister is|sick friars are|sick sisters are} to receive Communion, a signal is given by strokes of the bell of the Chapter, or of the one with which the first signal for the Hours is usually rung, but somewhat longer than that first signal; and after a short interval the same bell is rung again, but a little longer than before.'),
      L('R', 'Sacrista interim provideat de Ministris, et de cereis pro comitantibus SS. Sacramentum, Umbella, seu Baldachino, et aliis necessariis.', E['sacr'], p2,
        sh='Meanwhile the Sacristan sees to the ministers, and to candles for those who accompany the most holy Sacrament, to the canopy or baldachin, and to the other things that are needed.'),
      L('R', 'Congregatis Fratribus, Prælatus, vel ille cui injunctum fuerit, indutus Camisia et Superpelliceo cum Stola, vadat cum Conventu ex Sacristia ad Ecclesiam, præcedentibus Ceroferariis indutis superpelliceis, et cereis accensis:', E['alt1'], p2,
        sh='When the ' + FRS + ' have gathered, the Prelate, or the one to whom it has been entrusted, vested in a camisia and surplice with a stole, goes with the community from the sacristy to the church. Candle-bearers in surplices go before, with lighted candles.',
        note='The Order’s Cæremoniale says that the camisia with narrow sleeves seems to be the same as the rochet (1869, n. 537). To give Communion outside Mass the stole is to have the colour that agrees with the Mass of the day, and never black (n. 566).'),
      L('R', 'et accedens ad Altare ubi servatur Corpus Christi, prius genua flectens, reverenter assumat Corpus Christi, et reponat in Pyxide ad hoc parata, cooperta proprio suo cooperculo (vel Calice cooperto patena) et mappula munda;', E['alt2'], p2,
        sh='He goes up to the altar where the Body of Christ is kept, first kneels, reverently takes the Body of Christ, and puts it in a pyx made ready for this, covered with its own lid (or in a chalice covered with a paten) and with a clean cloth.'),
      L('R', 'et imposito sibi prius super humeros oblongo velo decenti, accipiens utraque manu Vas cum SS. Sacramento, tectum extremitatibus Veli humeris impositi, procedat capite discooperto sub Umbella, seu Baldachino (a dignioribus, vel quibus commissum fuerit, deferendo), '
             'ad Infirmum hoc ordine:', E['alt3'], p2,
        sh='Having first put a long and fitting veil on his shoulders, he takes in both hands the vessel with the most holy Sacrament, covered with the ends of the veil. With his head uncovered he goes to the ' + SICK + ', under the canopy or baldachin, which is carried by those of higher rank, or by those to whom it has been entrusted. They go in this order:'),
      L('R', 'Primo procedant Ceroferarii, et alii duo Fratres sine Superpelliceis, quorum unus portet laternam cum lumine, et nolam, pulsando eam; et alter Aquam benedictam et ampullas cum vino et aqua; deinde sequatur Conventus, incipiendo a junioribus; ultimo loco '
             'Sacerdos deferens Corpus Christi,', E['ord1'], p3,
        sh='First the candle-bearers; then two other ' + FRS + ' without surplices, one carrying a lantern with a light and a small bell, which {he|she|he|she} rings, the other holy water, and cruets with wine and water; then the community, beginning from the juniors; in the last place the priest, carrying the Body of Christ.'),
      L('R', 'dicens alternatim cum Conventu Psalmos Graduales: et circa Sacramentum aliqui Fratres gestent cereos accensos.', E['ord2'], X(163, 159),
        sh='Around the Sacrament some ' + FRS + ' carry lighted candles.' + B(' The priest says the Gradual Psalms by turns with the community:', ''))]
    if not a:
        ad[0]['fix'] = 'The title in the book reads “De Communioni Infirmi”, a slip of the type for “De Communione Infirmi”.'
        M = 'Psalm 50, Miserére'
        o1, o2 = '¶ In Communione Infirmorum, quæ non fit per modum Viatici, Sacerdos cum uno acolytho omnia peragat, ut supra, omittendo interrogationes.', 'In accessu ad Infirmum recitet Ps. *Miserére,* vel alia, alternatim cum Acolytho, qui portet lumen et nolam,'
        o3 = 'dicat *Confíteor,* et respondeat Sacerdoti. Aqua benedicta et vas pro ablutione in cella Infirmi præparentur.'
        # (the book prints this paragraph after the rite, p. 161; for such a Communion it has to be read first, and stands at the head)
        ad = ([dict(L('R', o1 + ' ' + o2 + ' ' + o3, E['o1'] + ' ' + E['o2'] + ' ' + E['o3'] + ' ' + E['o4'], 161,
                 sh='In a Communion of the sick which is not given by way of Viaticum, the priest with one server does everything as for Viaticum, leaving out the questions. On the way to the ' + SICK + ' he says the Psalm *Miserére*, or others, by turns with the server, who carries the light and the small bell, says the Confiteor, and answers the priest. '
                    'The holy water, and the vessel for the ablution, are made ready in the cell of the ' + SICK + '.',
                 note='The book gives this in these words only, on p. 161, after the rite for Viaticum. “Everything as above” is given here as it stands there.'), **OR)]
              + ad + [dict(L('R', o2, E['o2'], 161, ref=1, sh='On the way to the ' + SICK + ' the priest says the Psalm *Miserére*, or others, by turns with the server, who carries the light and the small bell:'), **OR)]
              + [dict(L('T', star(v[1]), v[2], pp(9, 10), ref=1, fold=M, ve=1, v=v[0]), **OR) for v in verses('psalms1930_la.txt', 50)] + [dict(glo, fold=M, **OR)] + grad)
    else: ad += grad
    part('ad', 'The signal and the procession', ad)

    # 2. in the sickroom
    v1 = X(164, 159)
    part('in', 'In the sickroom', [
      L('R', 'Cum autem Sacerdos pervenerit ad Infirmum, dicat aliquantulum alte:', E['arr'], X(163, 159), sh='When the priest has come to the ' + SICK + ', he says in a somewhat raised voice:'),
      L('V', 'Pax huic dómui.', A['pax'], X(163, 159)),
      L('R', 'Conventus respondeat:', E['resp'], X(163, 159), sh=B('The community answers:', 'The server answers:')),
      L('A', 'Et ómnibus habitántibus in ea.', A['pax2'], X(163, 159)),
      L('R', 'Deinde deponat Pyxidem cum SS. Sacramento super Corporale expansum super mensam coopertam linteo mundo, in qua sint duo candelabra cum cereis accensis, et cum imagine sanctissimi Crucifixi in medio eorum. Facta genuflexione, Sacerdos, conversus ad Infirmum, dicat '
             'Antiphonam:', E['pyx'], X(pp(163, 164), 159), sh='Then he sets down the pyx with the most holy Sacrament on a corporal spread on a table covered with a clean cloth, on which there are two candlesticks with lighted candles, and the image of the most holy Crucified between them. Having genuflected, the priest, turned towards the ' + SICK + ', says the antiphon:'),
      L('T', X('Aspérges me Dómine hyssópo, et mundábor: lavábis me, et super nivem dealbábor.', 'Aspérges me, Dómine, hyssópo, et mundábor: lavábis me, et super nivem dealbábor.'), A['asp3'], v1, lab='Ant.'),
      L('R', 'Et aspergat Infirmum et cubiculum Aqua benedicta.', E['asp4'], v1, sh='And he sprinkles the ' + SICK + ' and the room with holy water.'),
      L('R', 'Deinde dicat:', E['then'], v1, sh=B('Then he says:', 'Then he says, and the server answers:'))] + [
      L(k, la, A['v'][i][j], v1, **o) for k, la, i, j, o in [
        ('V', '{Salvum fac servum tuum|Salvam fac ancíllam tuam|Salvos fac servos tuos|Salvas fac ancíllas tuas},', 0, 0, dict(note='The book prints these versicles and the prayer after them for one friar only. The feminine and the plural are the plain forms of the same words, as the book prints them elsewhere (%s).' % X('pp. 13 and 172', 'pp. 13, 165 and 168'))),
        ('A', 'Deus meus, {sperántem|sperántem|sperántes|sperántes} in te.', 0, 1, {}),
        ('V', X('Mitte {ei|ei|eis|eis} Dómine auxílium de sancto;', 'Mitte {ei|ei|eis|eis}, Dómine, auxílium de sancto;'), 1, 0, {}), ('A', 'Et de Sion tuére {eum|eam|eos|eas}.', 1, 1, {}),
        ('V', 'Nihil profíciat inimícus in {eo|ea|eis|eis}' + X(';', '.'), 2, 0, {}), ('A', 'Et fílius iniquitátis non appónat nocére {ei|ei|eis|eis}.', 2, 1, {}),
        ('V', X('Esto {ei|ei|eis|eis} Dómine turris fortitúdinis,', 'Esto {ei|ei|eis|eis}, Dómine, turris fortitúdinis,'), 3, 0, {}), ('A', 'A fácie inimíci.', 3, 1, {}),
        ('V', 'Dómine, exáudi oratiónem meam;', 4, 0, {}), ('A', 'Et clamor meus ad te véniat.', 4, 1, {})]]
      + dom(v1, v1) + [orem(X(164, 160)),
      L('P', 'Deus, infirmitátis humánæ singuláre præsídium, auxílii tui super {%s nostrum|%s nostram|%s nostros|%s nostras} osténde virtútem: ut ope misericórdiæ tuæ {adjútus|adjúta|adjúti|adjútæ}, Ecclésiæ tuæ sanctæ '
             '{incólumis|incólumis|incólumes|incólumes} repræsentári {mereátur|mereátur|mereántur|mereántur}. Per Christum [+Dóminum nostrum].' % tuple(X('I', 'i') + 'nfírm' + z for z in ('um', 'am', 'os', 'as')), A['c4'], X(164, 160)),
      amen(X(164, 160))])

    # 3. the pardon and the Confiteor
    ask = ('When this prayer is ended, the ' + SICK + ', at a sign from the priest who performs the Office, humbly {asks|asks|ask|ask} the Prelate and the others present that, if ' + HE + ' {has|has|have|have} offended against them in anything, it may be mercifully forgiven ' + HIM + '. When the priest has answered, on behalf of the ' + FRS
           + ', that all is forgiven ' + HIM + ', ' + B(HE + ' {says|says|say|say}:', 'the Confiteor is said (in this Communion the server says it):'))
    c1, c2, c3 = X(164, 160), X(165, 160), X(165, 161)
    FO = 'If the {sick friar is|sick sister is|sick friars include|sick sisters include} the Prelate'
    ven = [
      L('R', 'Hac Oratione finita, Infirmus, ad insinuationem Sacerdotis qui facit Officium, roget humiliter Prælatum, et ceteros adstantes, ut si quid contra eos deliquit, ipsi misericorditer dimittatur; et Sacerdote ex parte Fratrum respondente quod ei totum dimittitur, '
             'Infirmus dicat ' + X('*Confíteor.*;', '*Confíteor;*'), 'When this prayer is ended, ' + A['ask1'], c1, sh=ask),
      L('T', CONF, A['conf'], brev(*X(('. 31', 117), ('. 30', 108))), help=1, note='The Processional prints only “Confíteor”. The words are those of the Breviary, where one says it before the brethren, at Prime. It is printed there for friars (“vobis Fratres”).'),
      L('R', 'vel si illud dicere nequiverit, tundens pectus suum, si commode poterit, dicat', A['ask2'], c1, sh=B('Or, if ' + HE + ' cannot say it, ' + HE, 'Or, if the ' + SICK + ' cannot say it, ' + HE) + ' {strikes|strikes|strike|strike} {his|her|their|their} breast, if ' + HE + ' can do so conveniently, and {says|says|say|say}:', **{'or': 1}),
      L('T', 'Mea culpa de ómnibus peccátis meis.', A['meac'], c1, **{'or': 1}),
      L('R', 'Conventus vero pro ipso dicat *Confíteor.*', A['ask3'], c1, sh=B('and the community says the Confiteor for ' + HIM + '.', 'and the server says the Confiteor.'), **{'or': 1}),
      L('R', X('et Sacerdos dicat', 'Et Sacerdos dicat'), A['mis0'], c1, sh='And the priest says:'),
      L('T', MIS, A['mis'], X(pp(164, 165), 160)),
      L('R', 'Postea Prælatus, sive faciat Officium, sive non, dicat:', A['abs0'], c2, sh='Afterwards the Prelate, whether he performs the Office or not, says what follows. If the Prelate is absent, the priest who performs the Office says it:'),
      L('T', 'Absolutiónem et remissiónem ómnium peccatórum tríbuat {tibi|tibi|vobis|vobis} omnípotens et miséricors Dóminus. Amen.', A['abs'], c2),
      L('R', '¶ Si vero Prælatus absens fuerit, tunc Sacerdos faciens Officium dicat *Absolutiónem,* etc.', E['abs1'], c2, sh=''),
      L('R', '¶ Si Prælatus fuerit communicandus, similiter et ipse roget Fratres ut ei dimittant, si quid circa illos deliquit, et ille, qui facit Officium, respondeat, ut supra. Deinde Prælatus dicat ' +
             X('*Confíteor.*; et Conventus subjungat *Misereátur.* etc.; et faciens Officium dicat *Absolutiónem...*', '*Confíteor;* et Conventus subjungat *Misereátur,* etc.; et faciens Officium dicat *Absolutiónem...*') +
             ' Postmodum pariter Fratres rogent Prælatum ut dimittat eis quidquid contra eum deliquerunt; et illo remittente, petant pariter ab ipso Absolutionem, et dicant ' +
             X('*Confíteor.* etc.; et ipse subjungat *Misereátur vestri.* et *Absolutiónem.* etc.', '*Confíteor,* etc., et ipse subjungat *Misereátur vestri,* et *Absolutiónem,* etc.'), '¶ ' + A['prel1'], c2, fold=FO,
        sh='If the Prelate is to receive Communion, he in like manner asks the ' + FRS + ' to forgive him, if he has offended against them in anything, and the one who performs the Office answers as above. Then the Prelate says the Confiteor, the community adds *Misereátur*, and the one who performs the Office says *Absolutiónem*. '
           'After that the ' + FRS + ' in the same way ask the Prelate to forgive them whatever they have done against him; and when he forgives it, they likewise ask absolution of him and say the Confiteor, and he adds *Misereátur vestri* and *Absolutiónem*.'),
      L('R', 'Si Prælatus infirmitate impediente loqui nequiverit, servetur circa eum id solum quod circa alios superius notatum est.', A['prel2'], c3, fold=FO, sh='If the Prelate is hindered by his sickness and cannot speak, only that is kept with him which has been noted above for the others.')]
    part('ven', 'The asking of pardon, and the Confiteor', ven)

    # 4. Communion
    com = [
      L('R', X('His expeditis, Sacerdos proponat Infirmo Eucharistiam, et quærat ab eo:', 'His expeditis, Sacerdos proponat Infirmo Eucharistiam, [[via=viat|et quærat ab eo:]]'), E['his'] if a else E['his'].replace('and ask him:', '[[via=viat|and ask him:]]'), c3,
        sh='When these things are done, the priest holds the Eucharist before the ' + SICK + B(', and asks ' + HIM + ':', ',')),
      L('T', 'Credis quod hic sit Christus Salvátor mundi?', A['co4'], c3, **VI),
      L('R', X('Et responso *Credo.*, porrigat ei Eucharistiam, dicens:', '[[via=viat|Et responso *Credo,* ]]porrigat ei Eucharistiam, dicens:'), A['co5'] if a else '[[via=viat|And when he has answered *I believe*, ]]let him give him the Eucharist, saying:', c3,
        sh=B('When ' + HE + ' {has|has|have|have} answered *Credo*, the priest gives ' + HIM + ' the Eucharist, saying:', 'and gives ' + HIM + ' the Eucharist, saying:')),
      L('F', 'Corpus Dómini nostri Jesu Christi custódiat te, et perdúcat ad vitam ætérnam. Amen.', A['co6'], c3)]
    part('com', 'Holy Communion', com)
    # 5. the end
    e0 = X(165, 161)
    part('fin', 'Conclusion', [
      L('R', 'Postea abluat digitos in vas ad hoc præparatum, eosque Purificatorio tergat, et det Infirmo ablutionem.', A['co7'], e0, sh='Afterwards he washes his fingers in the vessel made ready for this, dries them with a purificator, and gives the ' + SICK + ' the water of the washing.'),
      L('R', 'Quo facto, dicat:', A['co8'], e0, sh='When this has been done, he says:')] + dom(e0, X(164, 161)) + [orem(e0),
      L('P', 'Exáudi nos, Dómine sancte, Pater omnípotens, ætérne Deus: et míttere dignéris sanctum Angelum tuum de cælis, qui custódiat, fóveat, prótegat, vísitet, atque deféndat omnes habitántes in hoc habitáculo. ' + PER_LA, A['ex'], X(pp(165, 166), 161)),
      amen(X(166, 161)),
      L('R', 'Postea revertantur eo ordine, quo venerunt, ad Sacristiam, ' + X('exstinctis', 'extinctis') + ' luminibus, et sine pulsu nolæ: nisi forte in casu, quo Corpus Domini contingeret reportari.', E['back'], X(166, 161),
        sh='Afterwards they go back to the sacristy in the order in which they came, with the lights put out, and without ringing the small bell, unless it should happen that the Body of the Lord is carried back.',
        note='When the Sacrament is carried back after Viaticum, the Gradual Psalms are said on the way as before (Cæremoniale 1869, n. 335).')])
    return Pp

RITE = dict(id='viaticum', title=dict(la='De Communione Infirmi Fratris, vel Sororis, per modum Viatici', en='Holy Communion for a Sick Friar, as Viaticum'), sub='Holy Viaticum, given in the convent: from the bell to the return, with every rubric.',
  who=dict(m='Friar', f='Sister'), several=1, name=0, sw=SW,
  whonote='The words that are said change as you choose. The rubrics in full keep the book’s words, for a friar. The question of faith and the words of Communion are said to each one, and stay as they are printed.',
  sevnote='The book gives this rite for one sick person and says nothing of several. The plural is the plain plural of the same words; it follows the rule of the Order’s Breviary for visiting the sick: “If there are several sick in the same room, the priest is to use the plural whenever they are mentioned” (1909, p. 236*; 1924, p. 202*).',
  editions={
   '1913': dict(label='1913', era='old', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Hyacinth Cormier, 1913', parts=rite(True)),
   '1930': dict(label='1930', era='new', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Martin Stanislaus Gillet, 1930', parts=rite(False))})
