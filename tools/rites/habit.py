# The reception of novices to the habit, and the profession: the text of both editions, line by line (read by tools/rites/build.py).
# The Latin was read on the page images: Processionarium of 1913, pp. 146-152, the Appendix pp. 441-443 (several novices) and pp. 120-123 (Te Deum), pdf = page + 16;
# Processionarium of 1930, pp. 149-158 and 120-124 (double pages, pdf = (even page + 26) / 2). The marks and keys are those explained in anointing.py. More:
#   {Nw} {Nr} the names in the world and in the Order; {Np} the Prior's; {Nc} the convent; {Nm} the Master of the Order's
#   nov=one / nov=more: the words the books print for one novice, and those they print for several; lay: a lay brother; prof: temporary or solemn (1930)
# The books print the addresses without accents, because they are read and not sung: they stand so here.


def n(one, many):   # one novice | several
    return '{%s|%s|%s|%s}' % (one, one, many, many)


SW = [dict(id='nov', vals=[['one', ''], ['more', '']]), dict(id='lay', vals=[['no', ''], ['yes', '']])]
SWP = [dict(id='prof', vals=[['temp', ''], ['sol', '']]), dict(id='term', vals=[['three', ''], ['age', '']]), dict(id='rec', vals=[['prior', ''], ['sub', '']])]

# ---------------------------------------------------------------- the address on the austerities: for one, for several (Latin of 1913 | 1930 only where they differ), English
AUST = [
  (('Fili carissime, in ista petitione tua duo petis, scilicet misericordiam Dei et nostram: sed misericordiam Dei tibi dare non possumus, bene tamen credimus te fuisse eam consecutum, quia Dominus Deus te inspiravit ad ingressum hujus religionis. '
    'Nostram autem misericordiam tibi dare non possumus sine quibusdam conditionibus, quas si non haberes, aut non proponeres observare, non posses habere misericordiam nostram. Non enim sufficit te nullo impedimento canonico innodari, '
    'sed insuper oportet quod intelligas quæ habeas observare in religione: ne postea dicas te fuisse deceptum, vel non credidisse tot ardua esse in ea. Imprimis oportet te servare tria vota principalia Religionis, scilicet: obedientiam, paupertatem et castitatem.',
    (146, 147), (149, 150)),
   ('Filii carissimi, in ista petitione vestra duo petitis, scilicet misericordiam Dei et nostram: sed misericordiam Dei vobis dare non possumus, bene tamen credimus vos fuisse eam consecutos, quia Dominus Deus vos inspiravit ad ingressum hujus religionis. '
    'Nostram autem misericordiam vobis dare non possumus sine quibusdam conditionibus, quas si non haberetis, aut non proponeretis observare, non possetis habere misericordiam nostram. Non enim sufficit vos nullo impedimento canonico innodari, '
    'sed insuper oportet quod intelligatis quæ habeatis observare in religione: ne postea dicatis vos fuisse deceptos, vel non credidisse tot ardua esse in ea. Imprimis oportet vos servare tria vota principalia Religionis, scilicet: obedientiam, paupertatem et castitatem.',
    441, 151),
   'Dearest son, in this petition of thine thou askest two things, namely the mercy of God and ours: but the mercy of God we cannot give thee; yet we well believe that thou hast obtained it, because the Lord God has inspired thee to enter this religious life. '
   'Our own mercy, however, we cannot give thee without certain conditions; and if thou hadst them not, or didst not purpose to observe them, thou couldst not have our mercy. For it is not enough that thou art bound by no canonical impediment; '
   'thou must also understand what thou wilt have to observe in the religious life, lest thou say afterwards that thou wast deceived, or that thou didst not believe there were so many hard things in it. First of all thou must keep the three principal vows of Religion, namely obedience, poverty and chastity.',
   'Dearest sons, in this petition of yours you ask two things, namely the mercy of God and ours: but the mercy of God we cannot give you; yet we well believe that you have obtained it, because the Lord God has inspired you to enter this religious life. '
   'Our own mercy, however, we cannot give you without certain conditions; and if you had them not, or did not purpose to observe them, you could not have our mercy. For it is not enough that you are bound by no canonical impediment; '
   'you must also understand what you will have to observe in the religious life, lest you say afterwards that you were deceived, or that you did not believe there were so many hard things in it. First of all you must keep the three principal vows of Religion, namely obedience, poverty and chastity.'),
  (('Quantum ad obedientiam, scias, quod eris obligatus servare Regulam, et Constitutiones nostras, et obedientias majorum tuorum, ita quod non existimes te habere ullam libertatem, sed totaliter esse subjectum et privatum propria voluntate. '
    'Nam non poteris manducare, vel bibere sine licentia, nec ad aliquem locum accedere, nec tibi aliqua placita facere sine voluntate tui Prælati. Et si velles stare in aliquo Conventu et tui Superiores voluerint quod stes in alio, teneberis obedire eis, et non tibi complacere.',
    147, 150),
   (('Quantum ad obedientiam, sciatis, quod eritis obligati servare Regulam, et Constitutiones nostras, et obedientias majorum vestrorum, ita quod non existimetis vos habere ullam libertatem, sed totaliter esse subjectos et privatos propria voluntate. '
     'Nam non poteritis manducare, vel bibere sine licentia, nec ad aliquem locum accedere, nec vobis aliqua placita facere sine voluntate vestri Prælati. Et si velletis stare in aliquo Conventu et vestri Superiores voluerint quod stetis in alio, tenebimini obedire eis, et non vobis complacere.'),
    441, 152),
   'As to obedience, know that thou wilt be bound to keep our Rule and Constitutions, and the commands of thy superiors, so that thou mayest not think thou hast any liberty, but art wholly subject and stripped of thine own will. '
   'For thou wilt not be able to eat or drink without leave, nor to go to any place, nor to do anything that pleases thee, without the will of thy Prelate. And if thou shouldst wish to live in one convent, and thy Superiors should wish thee to live in another, thou wilt be bound to obey them, and not to please thyself.',
   'As to obedience, know that you will be bound to keep our Rule and Constitutions, and the commands of your superiors, so that you may not think you have any liberty, but are wholly subject and stripped of your own will. '
   'For you will not be able to eat or drink without leave, nor to go to any place, nor to do anything that pleases you, without the will of your Prelate. And if you should wish to live in one convent, and your Superiors should wish you to live in another, you will be bound to obey them, and not to please yourselves.'),
  (('Quantum ad paupertatem, similiter non poteris habere aliquid quantumcumque modicum, quod possit dici tuum, vel quod tu possis dicere, hoc meum est, sed ea, quæ tibi fuerunt concessa, erunt subjecta voluntati Prælati tui, qui ea tibi auferre poterit quotiescumque voluerit, '
    'et tu non habebis contra eum jus aliquod. Nec poteris tenere pecunias, et si tibi datæ fuerint non poteris eas expendere, nec aliquid de tibi concessis donare, alienare, vel commutare sine licentia Prælati tui, quantumcumque minimum sit; '
    'et necesse erit tibi etiam aliquando portare vestes laceras et viles, et pati multa incommoda.', 147, 150),
   ('Quantum ad paupertatem, similiter non poteritis habere aliquid quantumcumque modicum, quod possit dici vestrum, vel quod vos possitis dicere, hoc meum est, sed ea, quæ vobis fuerunt concessa, erunt subjecta voluntati Prælati vestri, qui ea vobis auferre poterit quotiescumque voluerit, '
    'et vos non habebitis contra eum jus aliquod. Nec poteritis tenere pecunias, et si vobis datæ fuerint non poteritis eas expendere, nec aliquid de vobis concessis donare, alienare, vel commutare sine licentia Prælati vestri, quantumcumque minimum sit; '
    'et necesse erit vobis etiam aliquando portare vestes laceras et viles, et pati multa incommoda.', (441, 442), 152),
   'As to poverty, in like manner thou wilt not be able to have anything, however small, that can be called thine, or of which thou canst say, this is mine; but the things granted to thee will be subject to the will of thy Prelate, who can take them from thee as often as he wishes, '
   'and thou wilt have no right against him. Nor wilt thou be able to keep money; and if any is given thee, thou wilt not be able to spend it, nor to give away, part with or exchange any of the things granted to thee without the leave of thy Prelate, however little it be; '
   'and thou wilt also sometimes have to wear torn and poor clothes, and to suffer many discomforts.',
   'As to poverty, in like manner you will not be able to have anything, however small, that can be called yours, or of which you can say, this is mine; but the things granted to you will be subject to the will of your Prelate, who can take them from you as often as he wishes, '
   'and you will have no right against him. Nor will you be able to keep money; and if any is given you, you will not be able to spend it, nor to give away, part with or exchange any of the things granted to you without the leave of your Prelate, however little it be; '
   'and you will also sometimes have to wear torn and poor clothes, and to suffer many discomforts.'),
  (('Circa castitatem teneberis non solum servare castitatem corporis, sed etiam mentis; id est, quod non cogites de rebus inhonestis, nec delecteris in illis; et ita te existimes in hoc tanquam non esses homo, sed lapis, vel lignum.', 147, 150),
   ('Circa castitatem tenebimini non solum servare castitatem corporis, sed etiam mentis; id est, quod non cogitetis de rebus inhonestis, nec delectemini in illis; et ita vos existimetis in hoc tanquam non essetis homines, sed lapis, vel lignum.', 442, 152),
   'As to chastity, thou wilt be bound to keep not only chastity of body, but also of mind: that is, not to think of unseemly things, nor to take delight in them; and in this thou art to think of thyself as if thou wert not a man, but a stone, or wood.',
   'As to chastity, you will be bound to keep not only chastity of body, but also of mind: that is, not to think of unseemly things, nor to take delight in them; and in this you are to think of yourselves as if you were not men, but a stone, or wood.'),
  (('Et ad melius servanda ista Regula et Constitutiones ordinaverunt aliqua ad corporis macerationem, scilicet vigilias: quia quando placebit tibi dormire, tunc oportebit te surgere ad Matutinas, vel ad faciendas alias obedientias. '
    'Item jejunia: quia ultra omnia jejunia Ecclesiæ teneberis jejunare a festo Sanctæ Crucis usque ad Pascha, exceptis diebus Dominicis, et etiam in omnibus Feriis sextis totius anni. Et non poteris comedere carnes unquam sine necessitate, infirmitate vel licentia. '
    'Et quia Religio est discreta et non vult a religioso nisi id quod potest, scias, quod accedente aliqua necessitate, Prior, vel Prælatus poterit dispensare tecum in hujusmodi austeritatibus aliquando, maxime in vigiliis et jejuniis.', (147, 148), (150, 151)),
   ('Et ad melius servanda ista, Regula et Constitutiones ordinaverunt aliqua ad corporis macerationem, scilicet vigilias: quia quando placebit vobis dormire, tunc oportebit vos surgere ad Matutinas, vel ad faciendas alias obedientias. '
    'Item jejunia: quia, ultra omnia jejunia Ecclesiæ, tenebimini jejunare a festo Sanctæ Crucis usque ad Pascha, exceptis diebus Dominicis, et etiam in omnibus Feriis sextis totius anni. Et non poteritis comedere carnes unquam sine necessitate, infirmitate vel licentia. '
    'Et quia Religio est discreta et non vult a religioso nisi id quod potest, sciatis, quod accedente aliqua necessitate, Prior, vel Prælatus poterit dispensare vobiscum in hujusmodi austeritatibus aliquando, maxime in vigiliis et jejuniis.', 442, (152, 153)),
   'And that these things may be the better kept, the Rule and the Constitutions have ordained certain things for the mortifying of the body, namely vigils: for when it pleases thee to sleep, then thou wilt have to rise for Matins, or to do other things laid upon thee by obedience. '
   'Likewise fasts: for besides all the fasts of the Church thou wilt be bound to fast from the feast of the Holy Cross until Easter, except on Sundays, and also on all the Fridays of the whole year. And thou wilt never be able to eat meat without necessity, sickness or leave. '
   'And because Religion is discreet, and asks of a religious only what he can do, know that, if any necessity arises, the Prior, or the Prelate, will be able at times to dispense thee in such austerities, above all in vigils and fasts.',
   'And that these things may be the better kept, the Rule and the Constitutions have ordained certain things for the mortifying of the body, namely vigils: for when it pleases you to sleep, then you will have to rise for Matins, or to do other things laid upon you by obedience. '
   'Likewise fasts: for besides all the fasts of the Church you will be bound to fast from the feast of the Holy Cross until Easter, except on Sundays, and also on all the Fridays of the whole year. And you will never be able to eat meat without necessity, sickness or leave. '
   'And because Religion is discreet, and asks of a religious only what he can do, know that, if any necessity arises, the Prior, or the Prelate, will be able at times to dispense you in such austerities, above all in vigils and fasts.'),
  (('Et quando ista feceris, adhuc habebis tribulationes, et reprehensiones, et vilificationes, quas omnes oportet te ferre patienter: quæ si graves sint, habent tamen magnam mercedem, scilicet vitam æternam, quam tibi ex parte Dei firmiter promitto, si prædicta observaveris.', 148, 151),
   ('Et quando ista feceritis, adhuc habebitis tribulationes, et reprehensiones, et vilificationes, quas omnes oportet vos ferre patienter: quæ si graves sint, habent tamen magnam mercedem, scilicet vitam æternam, quam vobis ex parte Dei firmiter promitto, si prædicta observaveritis.', 442, 153),
   'And when thou hast done these things, thou wilt still have tribulations, and reproofs, and humiliations, all of which thou must bear patiently; and heavy as they may be, they have yet a great reward, namely eternal life, which I firmly promise thee on the part of God, if thou keepest what has been said.',
   'And when you have done these things, you will still have tribulations, and reproofs, and humiliations, all of which you must bear patiently; and heavy as they may be, they have yet a great reward, namely eternal life, which I firmly promise you on the part of God, if you keep what has been said.'),
]
VIS = (('Vis ergo observare omnia prædicta pro posse tuo?', 148, 151), ('Vultis ergo observare omnia prædicta pro posse vestro?', (442, 443), 153),
       'Wilt thou then keep all that has been said, as far as thou canst?', 'Will you then keep all that has been said, as far as you can?')
ECCE = (('Ecce, fili, tu recepisti misericordiam nostram ex parte, quia dedimus tibi habitum nostrum ad probationem: restat tibi facere professionem, ut ipsam misericordiam nostram possis habere complete. Et quia forte mores Religionis non placebunt tibi, aut mores tui non placebunt nobis: '
         'ideo auctoritate Ecclesiæ et Ordinis tibi concedo unum annum, ut tu possis probare mores nostros, et nos mores tuos. Et si tibi placebit nobiscum vivere, et nobis placebit conversatio tua, recipiemus te ad professionem: alias et nos et tu erimus in libertate. '
         'Conare ergo jugum hoc pro amore Dei libenter ferre, et Magistro tuo in omnibus obedire tamquam mihi.', 150, 155),
        ('Ecce, filii, vos recepistis misericordiam nostram ex parte, quia dedimus vobis habitum nostrum ad probationem: restat vobis facere professionem, ut ipsam misericordiam nostram possitis habere complete. Et quia forte mores Religionis non placebunt vobis, aut mores vestri non placebunt nobis: '
         'ideo auctoritate Ecclesiæ et Ordinis vobis concedo unum annum, ut vos possitis probare mores nostros, et nos mores vestros. Et si vobis placebit nobiscum vivere, et nobis placebit conversatio vestra, recipiemus vos ad professionem: alias et nos et vos erimus in libertate. '
         'Conamini ergo jugum hoc pro amore Dei libenter ferre, et Magistro vestro in omnibus obedire tamquam mihi.', 443, (155, 156)),
        'See, son, thou hast received our mercy in part, because we have given thee our habit for a time of probation: it remains for thee to make profession, that thou mayest have this mercy of ours in full. And because perhaps the ways of Religion will not please thee, or thy ways will not please us, '
        'therefore by the authority of the Church and of the Order I grant thee one year, that thou mayest try our ways, and we thine. And if it pleases thee to live with us, and thy way of life pleases us, we will receive thee to profession: otherwise both we and thou shall be free. '
        'Strive then to bear this yoke willingly for the love of God, and to obey thy Master in all things as thou wouldst me.',
        'See, sons, you have received our mercy in part, because we have given you our habit for a time of probation: it remains for you to make profession, that you may have this mercy of ours in full. And because perhaps the ways of Religion will not please you, or your ways will not please us, '
        'therefore by the authority of the Church and of the Order I grant you one year, that you may try our ways, and we yours. And if it pleases you to live with us, and your way of life pleases us, we will receive you to profession: otherwise both we and you shall be free. '
        'Strive then to bear this yoke willingly for the love of God, and to obey your Master in all things as you would me.')

VENI_EN = ['Come, Creator Spirit, visit the minds of thine own; fill with grace from on high the hearts which thou hast created.',
  'Thou who art called the Paraclete, gift of God most high, living fountain, fire, charity, and spiritual anointing.',
  'Thou sevenfold in thy gift, thou finger of the right hand of God, thou the solemn promise of the Father, enriching tongues with speech.',
  'Kindle a light in our senses, pour love into our hearts, strengthening the weakness of our body with lasting power.',
  'Drive the enemy far away, and grant us peace forthwith: so, with thee as our guide going before, may we shun all that is harmful.',
  'Grant that through thee we may know the Father, and know also the Son, and that we may believe at all times in thee, the Spirit of both.',
  'Praise be to the Father with the Son, and with the Holy Paraclete together: and may the Son send us the gift of the Holy Ghost. Amen.']
# the English of the Te Deum is that of the Office on this site
TE_EN = ['We praise thee, O God, we acknowledge thee to be the Lord.', 'All the earth doth worship thee, the Father everlasting.', 'To thee all Angels cry aloud, the Heavens, and all the Powers therein.', 'To thee Cherubim and Seraphim continually do cry.',
  'Holy, Holy, Holy, Lord God of Sabaoth.', 'Heaven and earth are full of the Majesty of thy glory.', 'The glorious company of the Apostles praise thee.', 'The goodly fellowship of the Prophets praise thee.', 'The noble army of Martyrs praise thee.',
  'The holy Church throughout all the world doth acknowledge thee;', 'The Father, of an infinite Majesty.', 'Thine honourable, true, and only Son;', 'Also the Holy Ghost, the Comforter.', 'Thou art the King of Glory, O Christ.', 'Thou art the everlasting Son of the Father.',
  'When thou tookest upon thee to deliver man, thou didst not abhor the Virgin’s womb.', 'When thou hadst overcome the sharpness of death, thou didst open the Kingdom of Heaven to all believers.', 'Thou sittest at the right hand of God, in the glory of the Father.',
  'We believe that thou shalt come to be our Judge.', 'We therefore pray thee, help thy servants, whom thou hast redeemed with thy precious blood.', 'Make them to be numbered with thy Saints, in glory everlasting.', 'O Lord, save thy people, and bless thine heritage.',
  'Govern them, and lift them up for ever.', 'Day by day we magnify thee;', 'And we praise thy Name for ever, world without end.', 'Vouchsafe, O Lord, to keep us this day without sin.', 'O Lord, have mercy upon us, have mercy upon us.',
  'O Lord, let thy mercy lighten upon us, as our trust is in thee.', 'O Lord, in thee have I trusted, let me never be confounded.']
OUR = ('Our Father, who art in heaven, hallowed be thy name; thy kingdom come; thy will be done on earth as it is in heaven. Give us this day our daily bread; and forgive us our trespasses, as we forgive those who trespass against us; '
       'and lead us not into temptation, but deliver us from evil. Amen.')


def edition(a):   # a: the book of 1913 (else 1930). -> the parts of the reception, the parts of the profession
    X = lambda x, y: x if a else y
    def src(x, y):
        p = X(x, y)
        if isinstance(p, tuple): return ('Processionarium 1913, pp. %d–%d (pdf %d–%d)' % (p[0], p[1], p[0] + 16, p[1] + 16)) if a else 'Processionarium 1930, pp. %d–%d (pdf %d%s)' % (p[0], p[1], (p[0] - p[0] % 2 + 26) // 2, '' if p[0] % 2 == 0 and p[1] == p[0] + 1 else '–%d' % ((p[1] - p[1] % 2 + 26) // 2))
        return 'Processionarium 1913, p. %d (pdf %d)' % (p, p + 16) if a else 'Processionarium 1930, p. %d (pdf %d)' % (p, (p - p % 2 + 26) // 2)
    def L(k, la, en, s, **o): return dict(dict(k=k, la=la, en=en, src=s), **o)
    BR = X('Breviarium 1909, vol. 1, p. 203* (pdf 1509)', 'Breviarium 1924, p. 177* (pdf 2075)')
    BRN = X('the Breviary of 1909 (vol. 1, p. 203*)', 'the Breviary of 1924 (p. 177*)')
    one, more = {'if': 'nov=one'}, {'if': 'nov=more'}

    def address(ref=0, only=None):   # the address on the austerities, in the words for one and in those for several
        o = []
        for i, (s, m, e1, e2) in enumerate(AUST):
            kw = dict(ref=1) if ref else {}
            o.append(L('T', s[0], e1, src(s[1], s[2]), **dict(kw, **({} if only else one))))
            if only: continue
            la = m[0] if a or i != 1 else m[0].replace('manducare, vel bibere', 'manducare vel bibere')
            fx = {}
            if i == 2: fx = dict(fix='The book prints “quod possitis dici vestrum”; the sense, and the same words for one novice (“quod possit dici tuum”), need “possit”.')
            if i == 5 and not a: fx = dict(fix='The book prints “Ut quando”; the edition of 1913 has “Et quando” (p. 442), as both have for one novice.')
            o.append(L('T', la, e2, src(m[1], m[2]), **dict(fx, **more)))
        return o
    vfix = dict(fix='The book prints “pro posse suo”; the edition of 1930 has “tuo”.') if a else {}

    # ------------------------------------------------------------ 1. the Chapter
    cap = [
      L('R', 'Si vero recipiendus sit laicus, poterunt omnia supradicta in Capitulo compleri sine cantu, omissa Processione, nisi forte propter excellentiam Recipiendi Prælato aliquando aliud videatur.',
        'If the one to be received is a lay brother, all the above may be done in the Chapter without chant, the procession being left out, unless perhaps, because of the high standing of the one to be received, the Prelate should at some time judge otherwise.',
        src(150, 156), sh='For a lay brother everything may be done in the Chapter, without chant and without the procession, unless the Prelate judges otherwise because of the high standing of the one received.', x='short', **{'if': 'lay=yes'}),
      L('R', 'Cum aliquis habitu Ordinis erit induendus, Magister Novitiorum eum ducat usque ad medium Capituli, et ostendat ei locum veniæ faciendæ. Qui toto corpore in terram prostratus, et manibus in modum crucis extensis, Priori petenti:',
        'When anyone is to be clothed in the habit of the Order, let the Master of Novices lead him to the middle of the Chapter, and show him the place for making the prostration. Prostrate with his whole body upon the ground, and with his hands stretched out in the form of a cross, when the Prior asks him:',
        src(146, 149), sh='The Master of Novices leads ' + n('the novice', 'the novices') + ' to the middle of the Chapter, and shows ' + n('him', 'them') + ' where to make the prostration. ' + n('He lies', 'They lie') + ' face down at full length, arms stretched out in the form of a cross. The Prior asks:'),
      L('T', 'Quid quæris?', 'What dost thou seek?', src(146, 149), **one),
      L('T', 'Quid quæris?', 'What dost thou seek?', src(146, 149), note='The book prints this question for one novice only, and gives no other form for several.', **more),
      L('R', 'respondeat:', 'let him answer:', src(146, 149), sh=n('He answers:', 'The answer is:')),
      L('T', 'Misericórdiam Dei et vestram.', 'The mercy of God, and yours.', src(146, 149)),
      L('R', 'Tunc Prior faciat eum surgere, et voluntatem ejus requirens ei exponat austeritates Ordinis hoc modo, vel alio, prout ei placuerit:',
        'Then let the Prior make him rise, and, asking what is his will, set before him the austerities of the Order in this way, or in another, as he pleases:', src(146, 149),
        sh='The Prior tells ' + n('him', 'them') + ' to rise, asks what ' + n('he wishes', 'they wish') + ', and sets out the austerities of the Order, in these words or in others, as he pleases:'),
      L('R', 'Modus exponendi austeritates Ordinis, si plures sint induendi:', 'How the austerities of the Order are set out, if there are several to be clothed:', src(441, 151), sh='', **more),
    ] + address() + [
      L('T', VIS[0][0], VIS[2], src(*VIS[0][1:]), **dict(vfix, **one)),
      L('T', VIS[1][0], VIS[3], src(*VIS[1][1:]), **more),
      L('R', 'Quo respondente', 'When he answers', src(148, 151), sh='He answers:', **one),
      L('T', 'Volo.', 'I will.', src(148, 151), **one),
      L('R', 'dicat Prior', 'let the Prior say', src(148, 151), sh='The Prior says:', **one),
      L('R', 'Quibus respondentibus quod sic, dicat Prior' + X(':', ''), 'When they answer that they will, let the Prior say' + X(':', ''), src(443, 153), sh='They answer that they will. The Prior says:', **more),
      L('F', X('Dóminus qui incœpit, ipse perfíciat.', 'Dóminus qui incépit, ipse perfíciat.'), 'May the Lord, who has begun it, himself bring it to perfection.', src(148, 151), **one),
      L('F', X('Dominus qui incœpit, ipse perficiat.', 'Dóminus qui incépit, ipse perfíciat.'), 'May the Lord, who has begun it, himself bring it to perfection.', src(443, 153), **more),
      L('R', 'Et conventus respondeat' + X(':', ''), 'And let the community answer' + X(':', ''), src(148, 151), sh='The community answers:'),
      L('A', 'Amen.', 'Amen.', src(148, 151)),
    ]
    # ------------------------------------------------------------ 2. the clothing
    VENI = [X('Veni Creátor Spíritus, / Mentes tuórum vísita, / Imple supérna grátia / Quæ tu creásti péctora.', 'Veni, Creátor Spíritus, / Mentes tuórum vísita, / Imple supérna grátia / Quæ tu creásti péctora.'),
      'Qui Paráclitus díceris, / Donum Dei altíssimi, / Fons vivus, ignis, cáritas, / Et spiritális únctio.', 'Tu septifórmis múnere, / Dextræ Dei tu dígitus, / Tu rite promíssum Patris, / Sermóne ditans gúttura.',
      'Accénde lumen sénsibus, / Infúnde amórem córdibus, / Infírma nostri córporis, / Virtúte firmans pérpeti.', 'Hostem repéllas lóngius, / Pacémque dones prótinus: / Ductóre sic te ' + X('prævio', 'prǽvio') + ', / Vitémus omne nóxium.',
      'Per te sciámus da Patrem, / Noscámus atque Fílium, / Te utriúsque Spíritum, / Credámus omni témpore.', 'Sit laus Patri cum Fílio, / Sancto simul Paráclito: / Nobísque mittat Fílius / Charísma ' + X('sancti', 'Sancti') + ' Spíritus. Amen.']
    ves = [
      L('R', 'Tunc Magister Novitiorum ducat ' + X('eum', 'quemque illorum') + ' ad Priorem, et faciat eum genuflectere coram eo; et Vestiarius portans vestes præparatas, eas Priori porrigat; et Prior, adjuvante Magistro Novitiorum, remotis primo vestibus sæcularibus, eum induat vestibus religiosis.',
        'Then let the Master of Novices lead ' + X('him', 'each of them') + ' to the Prior, and make him kneel before him; and let the Vestiarius, carrying the clothes made ready, hand them to the Prior; and let the Prior, with the help of the Master of Novices, having first taken off the secular clothes, clothe him in the religious ones.',
        src(148, 153), sh='The Master of Novices leads ' + n('the novice', 'each novice') + ' to the Prior, and has him kneel before him. The Vestiarius hands the Prior the clothes made ready. The Prior, helped by the Master of Novices, takes off the secular clothes and puts the religious ones on him.'),
      L('R', 'Cum Prælatus incipit induere Novitium, omnes ' + X('genuaflectant', 'genua flectant') + ', et Cantor incipiat Hymnum:', 'When the Prelate begins to clothe the novice, let all kneel, and let the Cantor begin the hymn:', src(148, 153),
        sh='As the clothing begins, all kneel, and the Cantor begins the hymn[[lay=yes| (it may be said without chant)]]:'),
    ] + [L('T', la, en, src(X(148, 153) if i == 0 else 149, 153 if i < 4 else 154), hy=1) for i, (la, en) in enumerate(zip(VENI, VENI_EN))]
    # ------------------------------------------------------------ 3. in the church
    ecc = [
      L('R', 'Et cum indutus fuerit, egrediatur Conventus processionaliter ad Ecclesiam, junioribus præcedentibus, Magistro Novitiorum ultimo ducente Novitium usque ad gradum Altaris, ibique Novitius se prosternat.',
        'And when he has been clothed, let the community go out in procession to the church, the juniors first, the Master of Novices last, leading the novice as far as the step of the altar; and there let the novice prostrate himself.', src(149, 154),
        sh='When ' + n('he has', 'they have') + ' been clothed, the community goes in procession to the church, the juniors first. The Master of Novices comes last, and leads ' + n('the novice', 'the novices') + ' to the step of the altar, where ' + n('he prostrates himself.', 'they prostrate themselves.') , **{'if': 'lay=no'}),
      L('R', '-', '-', src(150, 156), x='short', sh='The procession may be left out. ' + n('The novice prostrates himself', 'The novices prostrate themselves') + ' in the Chapter.', note='The book says that for a lay brother “everything above” may be done in the Chapter, without chant and without the procession. It takes away nothing else, and the prayers end with the Master of Novices raising the novice.', **{'if': 'lay=yes'}),
      L('R', 'Et cum indutus fuerit, egrediatur Conventus processionaliter ad Ecclesiam, junioribus præcedentibus, Magistro Novitiorum ultimo ducente Novitium usque ad gradum Altaris, ibique Novitius se prosternat.',
        'And when he has been clothed, let the community go out in procession to the church, the juniors first, the Master of Novices last, leading the novice as far as the step of the altar; and there let the novice prostrate himself.', src(149, 154), x='full', sh='', **{'if': 'lay=yes'}),
      L('R', 'Finito Hymno, et dicto ' + X('*Kyrie eléison.* et *Pater noster.*', '*Kýrie, eléison,* et *Pater noster,*') + ' dicat, qui recepit Novitium:', 'The hymn being ended, and *Lord, have mercy* and *Our Father* said, let the one who received the novice say:', src(149, 154),
        sh='When the hymn is ended, these are said:'),
      L('T', X('Kyrie eléison. [+Christe eléison. Kyrie eléison.]', 'Kýrie, eléison. [+Christe, eléison. Kýrie, eléison.]'), 'Lord, have mercy. Christ, have mercy. Lord, have mercy.', src(149, 154),
        note='The Processional prints only “' + X('Kyrie eléison', 'Kýrie, eléison') + '” and “Pater noster”. ' + BRN[0].upper() + BRN[1:] + ' has the threefold *Kyrie* before the same versicles, and says there that the Our Father is said silently. The words of the Our Father are written out here.'.replace('*', '')),
      L('T', 'Pater noster, [+qui es in cælis, sanctificétur nomen tuum. Advéniat regnum tuum. Fiat volúntas tua, sicut in cælo et in terra. Panem nostrum quotidiánum da nobis hódie. Et dimítte nobis débita nostra, sicut et nos dimíttimus debitóribus nostris. '
        'Et ne nos indúcas in tentatiónem. Sed líbera nos a malo. Amen.]', OUR, src(149, 154)),
      L('R', '-', '-', src(149, 154), x='short', sh='The one who received ' + n('the novice', 'the novices') + ' says:'),
      L('V', 'Et ne nos indúcas in tentatiónem.', 'And lead us not into temptation.', src(149, 154)),
      L('A', 'Sed líbera nos a malo.', 'But deliver us from evil.', BR, help=1, note='The Processional prints only the versicles here. The answers are those of ' + BRN + ', which has the same versicles before the same prayer.'),
      L('V', 'Emítte Spíritum tuum, et creabúntur.', 'Send forth thy Spirit, and they shall be created.', src(149, 154)),
      L('A', 'Et renovábis fáciem terræ.', 'And thou shalt renew the face of the earth.', BR, help=1),
      L('V', n('Salvum fac servum tuum.', 'Salvos fac servos tuos.'), n('Save thy servant.', 'Save thy servants.'), src(149, 154)),
      L('R', 'vel si plures sint: *Salvos fac servos tuos.*', 'or, if there are several: *Save thy servants.*', src(149, 154), x='full', sh='', **one),
      L('A', 'Deus meus, sperántem in te.', 'That trusteth in thee, O my God.', src(164, 159), ref=1, note='This answer, for one, is printed in the same Processional at the Communion of the sick, p. ' + X('164', '159') + '.', **one),
      L('A', 'Deus meus sperántes in te.', 'That trust in thee, O my God.', BR, help=1, **more),
      L('V', 'Dóminus vobíscum.', 'The Lord be with you.', src(149, 154)),
      L('A', 'Et cum spíritu tuo.', 'And with thy spirit.', BR, help=1),
      L('R', 'Et præmisso *Orémus* dicat sequentes duas Orationes eo modo quo dicuntur ad Horas diei, et terminentur sub uno *Per Christum.*',
        'And, *Let us pray* being said first, let him say the two following prayers in the way in which they are said at the Hours of the day, and let them be ended under one *Through Christ*.', src(149, 154), sh='He says two prayers under one ending, as at the Hours of the day:'),
      L('O', 'Orémus.', 'Let us pray.', src(149, 154)),
      L('P', 'Deus, qui corda fidélium sancti Spíritus illustratióne docuísti: da nobis in eódem Spíritu recta sápere, et de ejus semper consolatióne gaudére:',
        'O God, who hast taught the hearts of the faithful by the light of the Holy Ghost: grant us in the same Spirit to relish what is right, and ever to rejoice in his consolation:', src(149, 154)),
      L('P', 'Præténde, Dómine, ' + n('fámulo tuo,', 'fámulis tuis') + ' déxteram cæléstis auxílii: ut te toto corde ' + n('perquírat', 'perquírant') + ', et quæ digne ' + n('póstulat', 'póstulant') + ', ' + n('assequátur:', 'assequántur.') + ' Per Christum Dóminum nostrum.',
        'Stretch forth, O Lord, over thy ' + n('servant', 'servants') + ' the right hand of thy heavenly help: that ' + n('he', 'they') + ' may seek thee with ' + n('his', 'their') + ' whole heart, and obtain what ' + n('he worthily asketh:', 'they worthily ask.') + ' Through Christ our Lord.', src(149, 154)),
      L('A', 'Amen.', 'Amen.', src(149, 154)),
    ]
    # ------------------------------------------------------------ 4. the kiss of peace, and the Te Deum
    TE = ['Te Deum laudámus: te Dóminum confitémur.', 'Te ætérnum Patrem omnis terra venerátur.', 'Tibi omnes Angeli, tibi cæli et univérsæ Potestátes,', 'Tibi Chérubim et Séraphim incessábili voce proclámant:', 'Sanctus, Sanctus, Sanctus, Dóminus Deus Sábaoth.',
      'Pleni sunt cæli et terra majestátis glóriæ tuæ.', 'Te gloriósus Apostolórum Chorus,', 'Te Prophetárum laudábilis númerus,', 'Te Mártyrum candidátus laudat exércitus.', 'Te per orbem terrárum sancta confitétur Ecclésia:', 'Patrem imménsæ majestátis,',
      'Venerándum tuum verum et únicum Fílium,', 'Sanctum quoque Paráclitum Spíritum.', 'Tu Rex glóriæ, Christe.', 'Tu Patris sempitérnus es Fílius.', 'Tu, ad liberándum susceptúrus hóminem, non horruísti Vírginis úterum.', 'Tu devícto mortis acúleo, aperuísti credéntibus regna cælórum.',
      'Tu ad déxteram Dei sedes in glória Patris.', 'Judex créderis esse ventúrus.', 'Te ergo ' + X('quæsumus', 'quǽsumus') + ', tuis fámulis súbveni, quos pretióso sánguine redemísti.', 'Ætérna fac cum Sanctis tuis in glória numerári.',
      'Salvum fac pópulum tuum' + X('', ',') + ' Dómine, et bénedic hereditáti tuæ.', 'Et rege eos, et extólle illos usque in ætérnum.', 'Per síngulos dies benedícimus te.', X('Et laudámus nomen tuum in sæculum, et in sæculum sæculi.', 'Et laudámus nomen tuum in sǽculum, et in sǽculum sǽculi.'),
      'Dignáre, Dómine, die isto sine peccáto nos custodíre.', 'Miserére nostri, Dómine: miserére nostri.', 'Fiat misericórdia tua, Dómine' + X('', ',') + ' super nos, quemádmodum sperávimus in te.', 'In te, Dómine, sperávi: non confúndar in ætérnum.']
    assert len(TE) == len(TE_EN) == 29
    tp = lambda i: X(120 if i < 8 else (120, 121) if i == 8 else 121 if i < 17 else (121, 122) if i == 17 else 122 if i < 25 else (122, 123) if i == 25 else 123,
                     120 if i < 2 else 121 if i < 9 else (121, 122) if i == 9 else 122 if i < 18 else (122, 123) if i == 18 else 123 if i < 25 else (123, 124) if i == 25 else 124)
    te = []
    for i, (la, en) in enumerate(zip(TE, TE_EN)):
        if i == 19: te.append(L('R', 'Hic genuflectitur' + X('.', ''), 'Here all kneel.', src(122, 123), ref=1, fold='Te Deum', sh='Here all kneel.'))
        fx = dict(fix='The book prints “subvéni”; the Breviary of 1924 has “súbveni” (p. 10).') if i == 19 and not a else {}
        if i == 28 and a: fx = dict(fix='The book prints “speravi” without its accent (p. 123).')
        te.append(L('T', la, en, src(tp(i), tp(i)), ref=1, fold='Te Deum', ve=1, **fx))
    pax = [
      L('R', 'Finitis Orationibus Magister Novitiorum elevet Novitium, et stans prope eum ducat illum ad Receptorem, qui amoto caputio de capite Novitii coram se flectentis, aspergat eum Aqua benedicta, Sacrista ei aspersorium deferente; et postea recipiat Novitium ad osculum pacis. '
        'Similiter faciant omnes Fratres sequentes Priorem in Choro suo, postea alii de alio Choro eodem ordine. Et si plures fuerint Novitii, vadat unus post alium, dando pacem; et dum ad hoc osculum pacis recipiuntur, cantetur' + X(': *Te Deum,*', ' *Te Deum,*') + ' pag. 120.',
        'The prayers being ended, let the Master of Novices raise the novice, and, standing beside him, lead him to the one who receives him; who, having moved the hood back from the head of the novice as he kneels before him, is to sprinkle him with holy water, the Sacristan bringing him the sprinkler; and afterwards let him receive the novice to the kiss of peace. '
        'Let all the friars who follow the Prior on his side of the choir do likewise, and afterwards the others, of the other side, in the same order. And if there are several novices, let them go one after another, giving the peace; and while they are being received to this kiss of peace, let the *Te Deum* be sung, p. 120.',
        src(150, (154, 155)), sh='The Master of Novices raises ' + n('the novice and leads him', 'the novices and leads them') + ' to the one who received ' + n('him', 'them') + ', and ' + n('he kneels', 'each kneels') + ' before him. He draws back the novice’s hood, sprinkles him with holy water, which the Sacristan brings, and gives him the kiss of peace. '
        'All the friars of the Prior’s side of the choir do the same after him, then those of the other side in the same order.[[nov=more| The novices go one after another, giving the peace.]] Meanwhile the *Te Deum* is sung[[lay=yes| (or said without chant)]]:'),
    ] + te
    # ------------------------------------------------------------ 5. the name and the year of probation
    pro = [
      L('R', 'Quo finito, Novitius iterum ducatur a Magistro Novitiorum ad Prælatum, qui eum curæ ejusdem Magistri' + X(',', '') + ' destinabit, assignabit tempus probationis ut ipse austeritates Ordinis, et Fratres ejus mores experiantur, et etiam aliud nomen poterit Novitio imponere quod verbis sequentibus, vel aliis potest fieri:',
        'When this is ended, let the novice be led again by the Master of Novices to the Prelate, who will entrust him to the care of the same Master, and assign him the time of probation, that he may try the austerities of the Order, and the friars his ways; and he may also give the novice another name, which can be done in the following words, or in others:', src(150, 155),
        sh='After the *Te Deum* the Master of Novices leads ' + n('the novice', 'each novice') + ' back to the Prelate, who puts him in the care of the Master and assigns the time of probation. He may also give him a new name, in these words or in others:'),
      L('F', 'In sæculo erat nomen tuum {Nw}, in Ordine vocaberis {Nr}.', 'In the world thy name was {Nw}; in the Order thou shalt be called {Nr}.', src(150, 155)),
      L('R', '-', '-', src(150, 155), x='short', sh='Then he says:', **one),
    ] + ([L('R', 'Post Hymnum Te Deum, dicat Prior:', 'After the hymn Te Deum let the Prior say:', src(443, 155), sh='Then he says to them all:', **more)] if a else [L('R', 'Si plures sint, sic dicatur:', 'If there are several, let it be said thus:', src(443, 155), sh='Then he says to them all:', **more)]) + [
      L('T', ECCE[0][0], ECCE[2], src(*ECCE[0][1:]), **dict(one, **(dict(fix='The book prints “tibi concede unum annum”; the edition of 1930 has “concedo” (p. 155).') if a else {}))),
      L('T', ECCE[1][0].replace('ferre, et Magistro vestro', X('ferre, et Magistro vestro', 'ferre et Magistro vestro')), ECCE[3], src(*ECCE[1][1:]), **dict(more, **(dict(fix='The book prints “vobis concede unum annum”; the edition of 1930 has “concedo” (p. 155).') if a else {}))),
      L('R', 'Quibus omnibus expletis, Prior dicat' + X('', ':'), 'When all these things are finished, let the Prior say' + X('', ':'), src(150, 156), sh='At the end the Prior says:'),
      L('V', 'Adjutórium nostrum in nómine Dómini.', 'Our help is in the name of the Lord.', src(150, 156)),
      L('A', X('Qui fecit [+cælum et terram].', 'Qui fecit cælum et terram.'), 'Who made heaven and earth.', src(150, 156)),
      L('R', cap[0]['la'], cap[0]['en'], src(150, 156), fold='If he is a lay brother', sh='Everything may be done in the Chapter, without chant and without the procession, unless the Prelate judges otherwise because of the high standing of the one received. (In the Settings, choose “As a lay brother”.)', **{'if': 'lay=no'}),
      L('R', cap[0]['la'], cap[0]['en'], src(150, 156), sh='', x='full', **{'if': 'lay=yes'}),
    ]
    habit = [dict(id='cap', la='', en='In the Chapter', lines=cap), dict(id='ves', la='', en='The clothing', lines=ves), dict(id='ecc', la='', en='The prayers', lines=ecc),
             dict(id='pax', la='', en='The kiss of peace', lines=pax), dict(id='pro', la='', en='The new name and the year of probation', lines=pro)]

    # ================================================================ the profession
    # (the headings of 1930, "A) Professionem temporaneam", "B) Professionem solemnem", stand in the title of the page: js/rites.js)
    sol = {'if': 'prof=sol'}; temp = {'if': 'prof=temp'} if not a else {}
    q = [
      L('R', 'Idem est ac pro temporaria Professione, ut supra, excepto quod non benedicitur Scapulare, et verba Professionis proferuntur prout hic subnectuntur:',
        'It is the same as for the temporary profession, as above, except that the scapular is not blessed, and the words of the profession are pronounced as they are given here:', src(157, 157),
        sh='The solemn profession is made like the temporary one, but the scapular is not blessed, and the words of the vow are for life.', **sol)] if not a else []
    q += [
      L('R', 'Anno probationis expleto, præmissis etiam quæ secundum jura et statuta Ordinis præmittenda sunt, Magister Novitiorum ducat Novitium in Capitulum ante Priorem, et facta prostratione, et petita misericordia Dei et Ordinis,',
        'When the year of probation is completed, and what is to go before according to the law and the statutes of the Order has gone before, let the Master of Novices lead the novice into the Chapter before the Prior; and, the prostration having been made, and the mercy of God and of the Order asked for,',
        src(151, 156), sh=X('The year of probation is complete, and all', '[[prof=temp|The year of probation is complete, and all]][[prof=sol|All]]') + ' that the law and the statutes of the Order require beforehand has been done. The Master of Novices leads the novice into the Chapter before the Prior. The novice prostrates himself, as at his clothing, and the Prior asks:'),
      L('T', 'Quid quæris?', 'What dost thou seek?', src(146, 149), ref=1, note='The rite of profession says only that the mercy of God and of the Order is asked for, and the austerities set out, “as was noted above in the Reception of Novices”. The words are those of that rite.'),
      L('R', '-', '-', src(146, 149), x='short', ref=1, sh='He answers:'),
      L('T', 'Misericórdiam Dei et vestram.', 'The mercy of God, and yours.', src(146, 149), ref=1),
      L('R', 'et expositis per Priorem austeritatibus Ordinis, ut supra in Receptione Novitiorum notatum est,', 'and the austerities of the Order having been set out by the Prior, as was noted above in the Reception of Novices,', src(151, 156), sh='The Prior tells him to rise, and sets out the austerities of the Order, as at the clothing, in these words or in others:'),
    ] + [dict(l, fold='The address on the austerities') for l in address(1, True)] + [
      L('T', VIS[0][0], VIS[2], src(*VIS[0][1:]), ref=1, **vfix),
      L('R', 'et Novitio promittente se illas servare velle,', 'and the novice promising that he is willing to keep them,', src(151, 156), sh='He answers:'),
      L('T', 'Volo.', 'I will.', src(148, 151), ref=1),
      L('R', 'Prior dicat', 'let the Prior say', src(151, 156), sh='The Prior says:'),
      L('F', 'Dóminus qui incépit, ipse perfíciat.', 'May the Lord, who has begun it, himself bring it to perfection.', src(151, 156)),
      L('A', 'Amen.', 'Amen.', src(151, 156)),
    ]
    EGO = ('Ego Frater {Nr} fácio Professiónem, et promítto obediéntiam Deo, et beátæ Maríæ, et ' + X('B.', 'beáto') + ' Domínico, et tibi ' + X('admodum', 'ádmodum') + ' Reveréndo Patri Fratri {Np} [[rec=prior|Prióri]][[rec=sub|Supprióri]], hujus Convéntus ' + X('({Nc})', '{Nc}') +
           ' vice Reverendíssimi Patris Fratris {Nm} Magístri Ordinis Fratrum Prædicatórum, et Successórum ejus: secúndum Régulam beáti Augustíni, et Institutiónes Fratrum Prædicatórum; quod ero obédiens tibi, tuísque Successóribus ')
    EGE = ('I, Brother {Nr}, make profession, and promise obedience to God, and to blessed Mary, and to blessed Dominic, and to thee, the Very Reverend Father Brother {Np}, [[rec=prior|Prior]][[rec=sub|Subprior]] of this Convent of {Nc}, in the stead of the Most Reverend Father Brother {Nm}, '
           'Master of the Order of Friars Preachers, and of his Successors: according to the Rule of blessed Augustine, and the Institutions of the Friars Preachers; that I will be obedient to thee, and to thy Successors, ')
    vow = [
      L('R', 'Tunc accedens Novitius genuflectat ante Priorem, et Prior accipiat manus Novitii inter manus suas, et liber Constitutionum super manus utriusque ponatur, et ille qui facit professionem clara et intelligibili voce proferet verba professionis, prout hic subnectuntur:',
        'Then let the novice come up and kneel before the Prior, and let the Prior take the hands of the novice between his own, and let the book of the Constitutions be laid upon the hands of both, and the one who makes profession shall pronounce, in a clear and distinct voice, the words of the profession, as they are given here:',
        src(151, 156), sh='He kneels before the Prior, who takes his hands between his own; the book of the Constitutions is laid on the hands of both. He says, in a clear and distinct voice:')]
    if a: vow += [L('F', EGO + 'usque ad mortem.', EGE + 'until death.', src(151, 151))]
    else: vow += [
      L('F', EGO + '[[term=three|usque ad triénnium]][[term=age|usque ad complétum ætátis annum vigésimum primum]].', EGE + '[[term=three|for three years]][[term=age|until the twenty-first year of my age is completed]].', src(156, (156, 157)), **temp),
      L('F', EGO.replace('tibi, tuísque', 'tibi tuísque') + 'usque ad mortem.', EGE + 'until death.', src(157, (157, 158)), **sol)]
    vow += [
      L('R', 'Si tempore quo quis profitetur Ordo Magistrum non habuerit, talis profitens obedientiam Præsidenti promittat vice Magistri Ordinis absque expressione nominis cujuscumque, videlicet dicendo: *' + X('Et tibi N. Priori talis Conventus, vice Magistri Ordinis Fratrum Prædicatorum.', 'Et tibi N. Prióri talis Convéntus, vice Magístri Ordinis Fratrum Prædicatórum.') + '*',
        'If at the time when anyone makes profession the Order has no Master, let the one who so makes profession promise obedience to the one who presides, in the stead of the Master of the Order, without naming anyone, saying, that is: *And to thee, N., Prior of such a Convent, in the stead of the Master of the Order of Friars Preachers.*',
        src(151, 157), fold='If the Order has no Master at the time', sh='He promises obedience to the one who presides, in the stead of the Master of the Order, without naming any Master: *' + X('Et tibi N. Priori talis Conventus, vice Magistri Ordinis Fratrum Prædicatorum.', 'Et tibi N. Prióri talis Convéntus, vice Magístri Ordinis Fratrum Prædicatórum.') + '*')]
    sca = [
      L('R', 'Postea surgat Prælatus, et benedicat Scapulare novum, quod super caput ipsius Profitentis debet esse positum, dicendo:', 'Afterwards let the Prelate rise, and bless the new scapular, which should be lying upon the head of the one who makes profession, saying:', src(151, 157),
        sh='The Prelate rises. The new scapular lies on the head of the newly professed. The Prelate blesses it, saying:', **temp),
      L('V', 'Osténde nobis, Dómine, misericórdiam tuam.', 'Show us, O Lord, thy mercy.', src(151, 157), **temp), L('A', 'Et salutáre tuum da nobis.', 'And grant us thy salvation.', src(151, 157), **temp),
      L('V', 'Dóminus vobíscum.', 'The Lord be with you.', src(151, 157), **temp), L('A', 'Et cum spíritu tuo.', 'And with thy spirit.', src(151, 157), **temp),
      L('O', 'Orémus.', 'Let us pray.', src(152, 157), **temp),
      L('P', 'Dómine Jesu Christe, qui tégimen nostræ mortalitátis indúere dignátus es: obsecrámus imménsæ largitátis tuæ abundántiam, ut hoc genus vestimentórum, quod sancti Patres ad innocéntiæ et humilitátis indícium ferre sanxérunt, ita bene ✠ dícere dignéris: ut qui hoc usus fúerit, te indúere '
        + X('mereátur, Christum Dóminum nostrum.', 'mereátur. Per Christum Dóminum nostrum.'),
        'O Lord Jesus Christ, who didst vouchsafe to put on the garment of our mortality: we beseech the abundance of thy measureless bounty, so to vouchsafe to bless ✠ this kind of clothing, which the holy Fathers ordained to be worn as a sign of innocence and humility, that he who shall use it may be found worthy to put on thee'
        + X(', Christ our Lord.', '. Through Christ our Lord.'), src(152, 157), **temp),
      L('A', 'Amen.', 'Amen.', src(152, 157), **temp)]
    fin = [
      L('R', 'Postmodum aspergatur Aqua benedicta. Solus autem Prælatus recipiat Professum ad osculum pacis.', 'Afterwards let there be a sprinkling with holy water. But let the Prelate alone receive the newly professed to the kiss of peace.', src(152, 157),
        sh='Holy water is sprinkled. Only the Prelate gives the newly professed the kiss of peace.', note='The Latin says “Postmodum aspergatur Aqua benedicta” and does not say who or what is sprinkled: the newly professed, or the scapular just blessed.')]
    fin += [L('R', 'Simili modo profitentur Moniales nostri Ordinis, in lingua tamen vulgari.', 'The nuns of our Order make profession in the same way, but in the vernacular.', src(152, 152), fold='The nuns of the Order', sh='The nuns make profession in the same way, but in their own language.')] if a else [
            L('R', 'Officium et Ritus Vestitionis et Professionis Monialium et Religiosarum Ordinis Prædicatorum habetur in libello cujus titulus: *Cæremoniale de Receptione ad habitum et Professione pro Monialibus et Sororibus ejusdem Ordinis.*',
              'The Office and Rite of the clothing and profession of the nuns and sisters of the Order of Preachers is found in the booklet entitled: *Ceremonial of the Reception to the habit and of the Profession, for the Nuns and Sisters of the same Order.*', src(158, 158),
              fold='The nuns and sisters of the Order', sh='Their clothing and profession have a book of their own, the *Cæremoniale de Receptione ad habitum et Professione pro Monialibus et Sororibus ejusdem Ordinis.* It is not on this site yet.')]
    prof = [dict(id='cap', la='', en='In the Chapter', lines=q), dict(id='vow', la='', en='The words of the profession', lines=vow), dict(id='sca', la='', en='The blessing of the scapular', lines=sca), dict(id='fin', la='', en='The kiss of peace', lines=fin)]
    return habit, prof


A, B = edition(True), edition(False)
BOOK = {'1913': 'Processionarium juxta ritum S. Ordinis Prædicatorum, Master Hyacinth Cormier, 1913', '1930': 'Processionarium juxta ritum S. Ordinis Prædicatorum, Master Martin Stanislaus Gillet, 1930'}


def rite(i, id, la, en, sw):
    return dict(id=id, title=dict(la=la, en=en), sw=sw, editions={
        '1913': dict(label='1913', era='old', book=BOOK['1913'], parts=A[i]),
        '1930': dict(label='1930', era='new', book=BOOK['1930'], parts=B[i])})


HABIT = rite(0, 'habit', 'De receptione Novitiorum ad Habitum', 'The Reception of Novices to the Habit', SW)
PROFESSION = rite(1, 'profession', 'Modus faciendi Professionem', 'The Profession', SWP)
