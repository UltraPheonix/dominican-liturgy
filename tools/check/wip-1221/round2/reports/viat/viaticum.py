# The Communion of a sick friar or sister by way of Viaticum: the text of both editions, line by line (read by tools/rites/build.py).
# The Latin was read on the page images: Processionarium of 1913, pp. 162-166 (pdf = page + 16), and of 1930, pp. 158-161 (double pages, pdf = (even page + 26) / 2).
# The marks and keys are those explained in anointing.py. More: via (1930 only, its p. 161): viat = by way of Viaticum | ord = a Communion of the sick that is not Viaticum, by the priest with one server.
# The 15 Gradual Psalms, which the books only name, are in psalms_sick.txt (sick_psalms.py); Psalm 50 is the Processional's own (p. 9). The words that the Anointing has too are taken from anointing.py, so that they stay one text.
import os, re
from anointing import E as A, CONF, MIS, PER_LA, PER_EN, EN_DOM
from sick_psalms import psalm, star
D = os.path.dirname(os.path.abspath(__file__))

SW = [dict(id='via', label='Communion is given', vals=[['viat', 'as Viaticum'], ['ord', 'not as Viaticum']], dflt='viat', ed='1930')]
SICK = '{sick friar|sick sister|sick friars|sick sisters}'
HE, HIM = '{he|she|they|they}', '{him|her|them|them}'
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
# the prayers after each five of the Gradual Psalms (Breviary 1909, vol. 1, pp. 158*-159*; 1924, pp. 139*-140*)
E['g1'] = 'Absolve, we beseech thee, O Lord, the souls of thy servants and handmaids from every bond of their sins: that in the glory of the resurrection they may be raised up among thy Saints and elect, and breathe anew. ' + PER_EN
E['g2'] = 'O God, whose property is always to have mercy and to spare, receive our petition: that those whom the chain of sins doth bind, the compassion of thy goodness may mercifully set free. ' + PER_EN
E['g3'] = 'Stretch forth, O Lord, to thy servants and handmaids the right hand of heavenly help: that they may seek thee with their whole heart, and obtain what they worthily ask. ' + PER_EN
KYR = lambda a: 'Kyrie eléison. Christe eléison. Kyrie eléison.'
PATER = ('Pater noster, qui es in cælis, sanctificétur nomen tuum. Advéniat regnum tuum. Fiat volúntas tua, sicut in cælo et in terra. Panem nostrum quotidiánum da nobis hódie. Et dimítte nobis débita nostra, sicut et nos dimíttimus debitóribus nostris. '
         'Et ne nos indúcas in tentatiónem. Sed líbera nos a malo. Amen.')
REQ = ('Réquiem ætérnam dona eis Dómine: * et lux perpétua lúceat eis.', 'Eternal rest give to them, O Lord; and let perpetual light shine upon them.')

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

    # the Gradual Psalms, as the Breviary of the edition sets them out
    g0, g1 = X(brev('. 158*', 1464), brev('. 139*', 2037)), X(brev('. 159*', 1465), brev('. 140*', 2038)); H = dict(help=1, fold=GR)
    glo = L('T', X('Glória Patri, et Fílio, et Spirítui sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.', 'Glória Patri, et Fílio, et Spirítui Sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.'), A['gp'], brev('. 1', X(87, 77)), ve=1, **H)
    pater = lambda whole, p: L('T', PATER if whole else 'Pater noster.', A['pn'] if whole else 'Our Father.', brev('. 1', X(87, 77)) if whole else p, **H)
    ne = lambda p: [L('V', 'Et ne nos indúcas in tentatiónem.', A['ne'], p, **H), L('A', 'Sed líbera nos a malo.', A['ne2'], p, **H)]
    grad = [L('R', 'Hi quinque Psalmi dicantur sub uno ' + X('*Réquiem.*', '*Réquiem:*'), 'Let these five Psalms be said with one *Eternal rest*:', g0, sh='The first five are said with one *Réquiem*, at the end of the fifth.',
              note='The Processional says only “the Gradual Psalms”. They stand here as the Breviary %s sets them out, with the versicles and the prayer after every five; the Processional does not say whether these too are said on the way.' % X('of 1909 (vol. 1, pp. 158*-159*)', 'of 1924 (pp. 139*-140*)'), **H)]
    for n in range(119, 124): grad += psalm(ed, n, GR)
    grad += [L('T', star(REQ[0]), REQ[1], brev(X('. 175*', '. 147*'), X(1481, 2045)), ve=1, **H), pater(1, g0)] + ne(g0) + [L('V', 'A porta ínferi.', 'From the gate of hell.', g0, **H), L('A', 'Erue Dómine ánimas eórum.', 'Deliver their souls, O Lord.', g0, **H)] + dom(g0, g0, **H) + [orem(g0, **H),
             L('P', 'Absólve, quæsumus Dómine, ánimas famulórum famularúmque tuárum ab omni vínculo delictórum: ut in resurrectiónis glória inter Sanctos et eléctos tuos resuscitáti respírent. Per Christum [+Dóminum nostrum].', E['g1'], g0, **H), amen(g0, **H),
             L('R', 'Hi alii quinque Psalmi dicantur singuli cum ' + X('*Glória Patri.*', '*Glória Patri:*'), 'Let these other five Psalms be said each with *Glory be to the Father*:', g0, sh='The next five are said each with its *Glória Patri*.', **H)]
    for n in range(124, 129): grad += psalm(ed, n, GR) + [glo]
    kyr = L('T', KYR(a), A['kyr'], g0, **H)
    grad += [kyr, pater(0, g0)] + ne(g0) + [L('V', 'Memor esto congregatiónis tuæ.', 'Remember thy congregation.', g0, **H), L('A', 'Quam possedísti ab inítio.', 'Which thou hast possessed from the beginning.', g0, **H)] + dom(g0, g0, **H) + [orem(g0, **H),
             L('P', 'Deus, cui próprium est miseréri semper et párcere, súscipe deprecatiónem nostram: ut quos delictórum caténa constríngit miserátio tuæ pietátis cleménter absólvat. Per Christum [+Dóminum nostrum].', E['g2'], g0, **H), amen(g0, **H),
             L('R', 'Isti alii quinque Psalmi dicantur singuli cum ' + X('*Glória Patri.*', '*Glória Patri:*'), 'Let these other five Psalms be said each with *Glory be to the Father*:', g0, sh='The last five are said in the same way.', **H)]
    for n in range(129, 134): grad += psalm(ed, n, GR) + [glo]
    k1 = X(g1, g0)
    grad += [dict(kyr, src=k1), pater(0, k1)] + ne(k1) + [L('V', 'Salvos fac servos tuos et ancíllas tuas.', 'Save thy servants and thy handmaids.', k1, **H), L('A', 'Deus meus sperántes in te.', 'That trust in thee, O my God.', k1, **H)] + dom(k1, k1, **H) + [orem(g1, **H),
             L('P', 'Præténde Dómine fámulis et famulábus tuis déxteram cæléstis auxílii: ut te toto corde perquírant, et quæ digne póstulant assequántur. Per Christum [+Dóminum nostrum].', E['g3'], g1, **H), amen(g1, **H)]
    if not a: grad = [dict(l, **VI) for l in grad]

    # 1. the signal and the procession
    p2, p3 = X(163, 158), X(163, pp(158, 159))
    ad = [
      L('R', 'Quando communicandus est Infirmus, fiat signum per ictus cum Campana Capituli, vel illa qua solet pulsari primum signum ad Horas, aliqualiter tamen prolixius quam sit primum signum ad Horas; et facto modico intervallo, iterum pulsetur eadem Campana, '
             'sed aliquantulum prolixius quam prius.', E['bell'], X(pp(162, 163), 158),
        sh='The bell of the Chapter, or the one that rings the first signal for the Hours, is rung by strokes, somewhat longer than for the Hours; after a short interval it is rung again, a little longer.', **VI),
      L('R', 'Sacrista interim provideat de Ministris, et de cereis pro comitantibus SS. Sacramentum, Umbella, seu Baldachino, et aliis necessariis.', E['sacr'], p2,
        sh='Meanwhile the Sacristan sees to the ministers, to candles for those who walk with the Blessed Sacrament, to the canopy, and to whatever else is needed.', **VI),
      L('R', 'Congregatis Fratribus, Prælatus, vel ille cui injunctum fuerit, indutus Camisia et Superpelliceo cum Stola, vadat cum Conventu ex Sacristia ad Ecclesiam, præcedentibus Ceroferariis indutis superpelliceis, et cereis accensis:', E['alt1'], p2,
        sh='When all have gathered, the Prelate, or the priest charged with it, in camisia, surplice and stole, goes with the community from the sacristy to the church. Candle-bearers in surplices go before them with lighted candles.',
        note='The camisia is a linen garment with narrow sleeves, much the same as a rochet (Cæremoniale 1869, n. 537). The book does not give the colour of the stole.', **VI),
      L('R', 'et accedens ad Altare ubi servatur Corpus Christi, prius genua flectens, reverenter assumat Corpus Christi, et reponat in Pyxide ad hoc parata, cooperta proprio suo cooperculo (vel Calice cooperto patena) et mappula munda;', E['alt2'], p2,
        sh='At the altar where the Body of Christ is kept he kneels, takes it with reverence, and puts it in a pyx closed with its lid (or in a chalice covered with a paten), with a clean cloth over it.'),
      L('R', 'et imposito sibi prius super humeros oblongo velo decenti, accipiens utraque manu Vas cum SS. Sacramento, tectum extremitatibus Veli humeris impositi, procedat capite discooperto sub Umbella, seu Baldachino (a dignioribus, vel quibus commissum fuerit, deferendo), '
             'ad Infirmum hoc ordine:', E['alt3'], p2,
        sh='He puts the long veil on his shoulders, takes the vessel in both hands, covered with the ends of the veil, and goes to the ' + SICK + ' with his head uncovered' + B(', under the canopy, which those of highest rank carry, or those charged with it.', '.')),
      L('R', 'Primo procedant Ceroferarii, et alii duo Fratres sine Superpelliceis, quorum unus portet laternam cum lumine, et nolam, pulsando eam; et alter Aquam benedictam et ampullas cum vino et aqua; deinde sequatur Conventus, incipiendo a junioribus; ultimo loco '
             'Sacerdos deferens Corpus Christi,', E['ord1'], p3,
        sh='They go in this order: the candle-bearers; {a friar|a sister|a friar|a sister} without surplice, with a lantern and a small bell, which {he|she|he|she} rings; another, with holy water and with cruets of wine and water; the community, the juniors first; last, the priest with the '
           'Body of Christ, and around it some {friars|sisters|friars|sisters} with lighted candles.', **VI),
      L('R', 'dicens alternatim cum Conventu Psalmos Graduales: et circa Sacramentum aliqui Fratres gestent cereos accensos.', E['ord2'], X(163, 159), sh='On the way the priest says the Gradual Psalms by turns with the community:', **VI)]
    if not a:
        ad[0]['fix'] = 'The title in the book reads “De Communioni Infirmi”, a slip of the type for “De Communione Infirmi”.'
        M = 'Psalm 50, Miserére'
        N = 'The book gives this form in three lines (p. 161): the priest does everything “as above”, leaves out the questions, and the server says the Confiteor and answers. It does not say whether the asking of pardon is kept when the community is not there.'
        ad = ([dict(L('R', '-', '-', 161, x='short', note=N, sh='This is for a Communion of the sick that is not Viaticum. The priest, in camisia, surplice and stole, gives it with one server. Everything is done as for Viaticum, but the question of faith is left out.'), **OR),
               dict(L('R', '-', '-', 161, x='short', sh='Holy water, and a vessel for washing the fingers, are made ready in the cell of the ' + SICK + '.'), **OR)] + ad + grad
              + [L('R', '¶ In Communione Infirmorum, quæ non fit per modum Viatici, Sacerdos cum uno acolytho omnia peragat, ut supra, omittendo interrogationes.', E['o1'], 161, sh='', x='full', note=N, **OR),
                 L('R', 'In accessu ad Infirmum recitet Ps. *Miserére,* vel alia, alternatim cum Acolytho, qui portet lumen et nolam,', E['o2'], 161, sh='On the way he says the Psalm *Miserére*, or others, by turns with the server, who carries the light and the small bell:', **OR)]
              + [dict(L('T', star(v[1]), v[2], pp(9, 10), ref=1, fold=M, ve=1, v=v[0]), **OR) for v in verses('psalms1930_la.txt', 50)] + [dict(glo, fold=M, **OR)]
              + [L('R', 'dicat *Confíteor,* et respondeat Sacerdoti. Aqua benedicta et vas pro ablutione in cella Infirmi præparentur.', E['o3'] + ' ' + E['o4'], 161, sh='', **OR)])
    else: ad += grad
    part('ad', 'The signal and the procession' if a else 'The procession', ad)

    # 2. in the sickroom
    v1 = X(164, 159)
    part('in', 'In the sickroom', [
      L('R', 'Cum autem Sacerdos pervenerit ad Infirmum, dicat aliquantulum alte:', E['arr'], X(163, 159), sh='On reaching the ' + SICK + ', the priest says in a somewhat raised voice, and ' + B('the community answers:', 'the server answers:')),
      L('V', 'Pax huic dómui.', A['pax'], X(163, 159)),
      L('R', 'Conventus respondeat:', E['resp'], X(163, 159), sh=''),
      L('A', 'Et ómnibus habitántibus in ea.', A['pax2'], X(163, 159)),
      L('R', 'Deinde deponat Pyxidem cum SS. Sacramento super Corporale expansum super mensam coopertam linteo mundo, in qua sint duo candelabra cum cereis accensis, et cum imagine sanctissimi Crucifixi in medio eorum. Facta genuflexione, Sacerdos, conversus ad Infirmum, dicat '
             'Antiphonam:', E['pyx'], X(pp(163, 164), 159), sh='He sets the pyx on a corporal, on a table covered with a clean cloth, where two candles are burning and a crucifix stands between them. He genuflects and, turned towards the ' + SICK + ', says the antiphon:'),
      L('T', X('Aspérges me Dómine hyssópo, et mundábor: lavábis me, et super nivem dealbábor.', 'Aspérges me, Dómine, hyssópo, et mundábor: lavábis me, et super nivem dealbábor.'), A['asp3'], v1, lab='Ant.'),
      L('R', 'Et aspergat Infirmum et cubiculum Aqua benedicta.', E['asp4'], v1, sh='He sprinkles the ' + SICK + ' and the room with holy water. Then he says, and ' + B('the community answers:', 'the server answers:')),
      L('R', 'Deinde dicat:', E['then'], v1, sh='')] + [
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
    ask = B('At a sign from the priest, the ' + SICK + ' humbly {asks|asks|ask|ask} the Prelate and all present to forgive ' + HIM + ' if ' + HE + ' {has|has|have|have} offended them in anything, and the priest answers for {the friars|the sisters|the friars|the sisters} that all is forgiven. '
            'Then ' + HE + ' {says|says|say|say}:',
            'At a sign from the priest, the ' + SICK + ' humbly {asks|asks|ask|ask} those present to forgive ' + HIM + ' if ' + HE + ' {has|has|have|have} offended them in anything, and the priest answers that all is forgiven. Then the server says:')
    c1, c2, c3 = X(164, 160), X(165, 160), X(165, 161)
    FO = 'If the {sick friar is|sick sister is|sick friars include|sick sisters include} the Prelate'
    ven = [
      L('R', 'Hac Oratione finita, Infirmus, ad insinuationem Sacerdotis qui facit Officium, roget humiliter Prælatum, et ceteros adstantes, ut si quid contra eos deliquit, ipsi misericorditer dimittatur; et Sacerdote ex parte Fratrum respondente quod ei totum dimittitur, '
             'Infirmus dicat ' + X('*Confíteor.*;', '*Confíteor;*'), 'When this prayer is ended, ' + A['ask1'], c1, sh=ask),
      L('T', CONF, A['conf'], brev(*X(('. 31', 117), ('. 30', 108))), help=1, note='The Processional prints only “Confíteor”. The words are those of the Breviary, where one says it before the brethren, at Prime. It is printed there for friars (“vobis Fratres”).'),
      L('R', 'vel si illud dicere nequiverit, tundens pectus suum, si commode poterit, dicat', A['ask2'], c1, sh='If ' + HE + ' cannot say it, ' + HE + ' {strikes|strikes|strike|strike} {his|her|their|their} breast, if ' + HE + ' can, and {says|says|say|say}:', **dict(VI, **{'or': 1})),
      L('T', 'Mea culpa de ómnibus peccátis meis.', A['meac'], c1, **dict(VI, **{'or': 1})),
      L('R', 'Conventus vero pro ipso dicat *Confíteor.*', A['ask3'], c1, sh='and the community says the Confiteor for ' + HIM + '.', **dict(VI, **{'or': 1})),
      L('R', X('et Sacerdos dicat', 'Et Sacerdos dicat'), A['mis0'], c1, sh='Then the priest says:'),
      L('T', MIS, A['mis'], X(pp(164, 165), 160)),
      L('R', 'Postea Prælatus, sive faciat Officium, sive non, dicat:', A['abs0'], c2, sh=B('Then the Prelate, whether or not he is the priest who gives Communion, says the following; if he is absent, the priest says it:', 'Then the Prelate says the following; if he is absent, the priest says it:')),
      L('T', 'Absolutiónem et remissiónem ómnium peccatórum tríbuat {tibi|tibi|vobis|vobis} omnípotens et miséricors Dóminus. Amen.', A['abs'], c2),
      L('R', '¶ Si vero Prælatus absens fuerit, tunc Sacerdos faciens Officium dicat *Absolutiónem,* etc.', E['abs1'], c2, sh=''),
      L('R', '¶ Si Prælatus fuerit communicandus, similiter et ipse roget Fratres ut ei dimittant, si quid circa illos deliquit, et ille, qui facit Officium, respondeat, ut supra. Deinde Prælatus dicat ' +
             X('*Confíteor.*; et Conventus subjungat *Misereátur.* etc.; et faciens Officium dicat *Absolutiónem...*', '*Confíteor;* et Conventus subjungat *Misereátur,* etc.; et faciens Officium dicat *Absolutiónem...*') +
             ' Postmodum pariter Fratres rogent Prælatum ut dimittat eis quidquid contra eum deliquerunt; et illo remittente, petant pariter ab ipso Absolutionem, et dicant ' +
             X('*Confíteor.* etc.; et ipse subjungat *Misereátur vestri.* et *Absolutiónem.* etc.', '*Confíteor,* etc., et ipse subjungat *Misereátur vestri,* et *Absolutiónem,* etc.'), '¶ ' + A['prel1'], c2, fold=FO,
        sh='The Prelate also asks the community for forgiveness, and the priest answers as above. The Prelate says the Confiteor, the community the *Misereátur*, and the priest the *Absolutiónem*. Then the community in turn asks the Prelate to forgive whatever they have done against him; when he has '
           'forgiven it, they ask him for absolution and say the Confiteor, and he says the *Misereátur vestri* and the *Absolutiónem*.', **VI),
      L('R', 'Si Prælatus infirmitate impediente loqui nequiverit, servetur circa eum id solum quod circa alios superius notatum est.', A['prel2'], c3, fold=FO, sh='If sickness keeps the Prelate from speaking, only what is given above for the others is done.', **VI)]
    part('ven', 'The asking of pardon, and the Confiteor', ven)

    # 4. Communion
    his = dict(VI)
    com = [
      L('R', 'His expeditis, Sacerdos proponat Infirmo Eucharistiam, et quærat ab eo:', E['his'], c3, sh='The priest holds the Eucharist before the ' + SICK + ', and asks:', **his),
      L('T', 'Credis quod hic sit Christus Salvátor mundi?', A['co4'], c3, **his),
      L('R', X('Et responso *Credo.*, porrigat ei Eucharistiam, dicens:', '[[via=viat|Et responso *Credo,* ]]porrigat ei Eucharistiam, dicens:'), A['co5'] if a else '[[via=viat|And when he has answered *I believe*, ]]let him give him the Eucharist, saying:', c3,
        sh=B('The ' + SICK + ' {answers|answers|answer|answer} *Credo.* The priest gives ' + HIM + ' the Eucharist, saying:', 'The priest gives the ' + SICK + ' the Eucharist, saying:')),
      L('F', 'Corpus Dómini nostri Jesu Christi custódiat te, et perdúcat ad vitam ætérnam. Amen.', A['co6'], c3)]
    part('com', 'Holy Communion', com)
    # 5. the end
    e0 = X(165, 161)
    part('fin', 'Conclusion', [
      L('R', 'Postea abluat digitos in vas ad hoc præparatum, eosque Purificatorio tergat, et det Infirmo ablutionem.', A['co7'], e0, sh='He washes his fingers in the vessel made ready for this, dries them with a purificator, and gives the ' + SICK + ' the water of the washing. Then he says:'),
      L('R', 'Quo facto, dicat:', A['co8'], e0, sh='')] + dom(e0, X(164, 161)) + [orem(e0),
      L('P', 'Exáudi nos, Dómine sancte, Pater omnípotens, ætérne Deus: et míttere dignéris sanctum Angelum tuum de cælis, qui custódiat, fóveat, prótegat, vísitet, atque deféndat omnes habitántes in hoc habitáculo. ' + PER_LA, A['ex'], X(pp(165, 166), 161)),
      amen(X(166, 161)),
      L('R', 'Postea revertantur eo ordine, quo venerunt, ad Sacristiam, ' + X('exstinctis', 'extinctis') + ' luminibus, et sine pulsu nolæ: nisi forte in casu, quo Corpus Domini contingeret reportari.', E['back'], X(166, 161),
        sh='They go back to the sacristy ' + B('in the order in which they came, ', '') + 'with the lights put out and without ringing the bell, unless the Body of the Lord is being carried back.')])
    return Pp

RITE = dict(id='viaticum', title=dict(la='De Communione Infirmi Fratris, vel Sororis, per modum Viatici', en='Holy Communion for a Sick Friar, as Viaticum'), sub='Holy Viaticum, given in the convent: from the bell to the return, with every rubric.',
  who=dict(m='Friar', f='Sister'), several=1, name=0, sw=SW,
  whonote='The words that are said change as you choose. The rubrics in full keep the book’s words, for a friar. The question of faith and the words of Communion are said to each one, and stay as they are printed.',
  sevnote='The book gives this rite for one sick person and says nothing of several. The plural is the plain plural of the same words; it follows the rule of the Order’s Breviary for visiting the sick: “If there are several sick in the same room, the priest is to use the plural whenever they are mentioned” (1909, p. 236*; 1924, p. 202*).',
  editions={
   '1913': dict(label='1913', era='old', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Hyacinth Cormier, 1913', parts=rite(True)),
   '1930': dict(label='1930', era='new', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Martin Stanislaus Gillet, 1930', parts=rite(False))})
