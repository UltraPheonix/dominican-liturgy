# The Dominican rite of Penance: the text of both editions, line by line (read by tools/rites/build.py; the marks are those of anointing.py).
# 1909: Breviarium juxta ritum S.O.P. (Cormier), vol. 1, pp. 211*-213* (pdf 1517-1519), and, where it has more, the Formularium benedictionum et
#       absolutionum of 1913 (Cormier; double pages, pdf = (even page + 6) / 2), pp. 67-74, 121, 131.
# 1924: Breviarium juxta ritum S.O.P. (Theissling), pp. 180*-181* (pdf 2078-2079). It has no general absolutions.
# (1949_Forma_absolutionis: one typed page without an imprint, made in 2008; its words are those of the common form of both Breviaries. Not a source.)

SW = [
 dict(id='pen', label='The penitent', vals=[['cleric', 'a cleric'], ['lay', 'a layman'], ['woman', 'a woman']], dflt='cleric', g={'woman': 'f'}, short='penitent'),
 dict(id='mensa', label='Given by', vals=[['no', 'the Prelate'], ['yes', 'the Master, a Provincial, their Vicar, or one they commission']], dflt='no'),
 dict(id='occ', label='When', vals=[['feast', 'great feasts'], ['chap', 'Chapters'], ['leo', 'with plenary indulgence'], ['el', 'before an election']], dflt='feast'),
 dict(id='grp', label='General absolution of', vals=[['friars', 'friars'], ['conv', 'lay brothers only'], ['sisters', 'sisters']], dflt='friars', eds=['1909']),
]
B9 = lambda p: 'Breviarium 1909, vol. 1, p. %s* (pdf %d)' % (p, 1306 + p)
B4 = lambda p: 'Breviarium 1924, p. %d* (pdf %d)' % (p, 1898 + p)
def F3(p, q=None):
    pdf = lambda n: (n - n % 2 + 6) // 2
    if not q: return 'Formularium 1913, p. %d (pdf %d)' % (p, pdf(p))
    return 'Formularium 1913, pp. %d-%d (pdf %s)' % (p, q, pdf(p) if pdf(p) == pdf(q) else '%d-%d' % (pdf(p), pdf(q)))
L = lambda k, la, en, src, **o: dict(k=k, la=la, en=en, src=src, **o)
SUSP, SUSPE = '[[pen=cleric|(suspensiónis)]]', '[[pen=cleric|(suspension)]]'
NOM = lambda s, end='': 'In nómine Patris ✠, et Fílii, et Spíritus %s. Amen.' % s
NOME = 'In the name of the Father ✠, and of the Son, and of the Holy Ghost. Amen.'
E = {}
E['si'] = 'If thou art held by any bond of excommunication, ' + SUSPE + ' and interdict, from which I can absolve thee: I absolve thee, and I restore thee to the holy sacraments of the Church, to the communion and unity of the faithful. ' + NOME
E['lay'] = 'If the penitent is a layman, the word *suspension* is left out.'
E['mis'] = 'May almighty God have mercy upon thee, and forgive thee all thy sins, deliver thee from all evil, save and confirm thee in every good work, and bring thee to life everlasting. Amen.'
E['dom'] = ('May our Lord Jesus Christ, Son of the living God, by his most tender mercy absolve thee: and by his authority, which I hold, I absolve thee from all thy sins, that thou mayest be absolved here, and before the judgment seat '
            'of the same our Lord Jesus Christ, and mayest have life everlasting, and live for ever and ever. In the name of the Father ✠, and of the Son ✠, and of the Holy Ghost ✠. Amen.')
E['pas'] = ('May the Passion of our Lord Jesus Christ, and the merits of blessed Mary ever Virgin, and of blessed Dominic our Father, and of all the Saints, and whatever good thou hast done and dost intend to do, or whatever evils thou dost suffer '
            'and shalt suffer, be to thee for the remission of sins, for the increase of grace, and for the reward of life everlasting. ' + NOME)
E['om'] = '*May almighty God have mercy* may be left out, and it will be enough to say:'
E['si2'] = 'If thou art held by any bond of excommunication, ' + SUSPE + ' and interdict, from which I can absolve thee: I absolve thee. ' + NOME
E['item'] = 'Likewise I absolve thee from all thy sins. ' + NOME
E['brev'] = 'I absolve thee from all censures and sins. ' + NOME
E['jub'] = ('If thou art held by any bond, or by any bonds, of excommunication[[pen=cleric|, (suspension)]] and interdict, from which one or from which ones I can absolve thee: by the authority entrusted to me and granted to thee by our most holy Lord the Pope (or by {N}) '
            'I absolve thee, and I restore thee to the holy sacraments of the Church, to the communion and unity of the faithful. ' + NOME)
E['jub2'] = '*May almighty God have mercy upon thee*, etc., *May our Lord Jesus Christ*, etc., as on p. %s.'
E['not'] = ('But if the confessor is certain of an excommunication, and has obtained faculty over it, after what is to be said first let him say this: *I absolve thee from the bond of excommunication, which thou hast incurred for such or such a cause*, etc. '
            'Then let him absolve from sins, as above.')
E['gdic'] = 'When *I confess... and to thee, Father*, etc., and *May almighty God have mercy upon you*, etc., have been said, let the Prelate say:'
E['gsi'] = ('If you are held by any bond of excommunication, suspension, and interdict, so far as the graces and privileges granted to our Order extend, entrusted to me, and granted to you, I absolve you, and I restore you to the most holy sacraments '
            'of the Church, to the communion and unity of the faithful. ' + NOME)
E['gsis'] = E['gsi'].replace('excommunication, suspension, and interdict', 'excommunication and interdict')
E['gead'] = 'By the same authority I dispense you from irregularity, or irregularities, if you have contracted any, one or more, and I make you fit for the exercise of your Orders and offices.'
E['git'] = ('Likewise by the same authority I absolve you from every transgression of the Rule, and of the Constitutions, and of the admonitions of your superiors, and from every penance forgotten and neglected, and most of all from the penalty which is due '
            'for the breaking of silence between two Chapters[[mensa=yes| and at table]], and from all the other things from which '
            'absolution is customarily given [[occ=feast|on the like solemnities]][[occ=chap|in the like Chapters]]: that you may be absolved here, and before the judgment seat of our Lord Jesus Christ, and may have life everlasting, and live for ever and ever. Amen.')
E['gpen'] = 'Afterwards let him enjoin a penance at his discretion.'
# the Formularium of 1913
E['f1'] = ('Friars and Sisters gain the plenary indulgence if, having confessed and been refreshed by Holy Communion, they have received the general Absolution, with the following formula, from the superiors of the Order or from other religious deputed by them '
           '(Sisters from their confessor, or from another priest, even one not approved for hearing their confessions, delegated however by the Ordinary), and have prayed according to the mind of the Supreme Pontiff.')
E['f2'] = ('Religious may receive this Absolution, even privately, on the eve of the feasts to which it is attached; but those who are kept by a lawful hindrance, to be judged of by the superior, from being able to receive it on the day appointed, on one of the '
           'seven days immediately following the feast.')
E['f3'] = ('These are the days: the Nativity of our Lord, the Circumcision, the Epiphany, the Resurrection at Easter, the Ascension, Pentecost, the most holy Trinity, Corpus Christi, the most sacred Heart of Jesus; the Purification of the blessed Virgin Mary, '
           'the Annunciation, the Visitation, the Assumption, the Nativity, the Presentation and the Immaculate Conception of the blessed Virgin Mary; the holy Apostles Peter and Paul, All Saints, the holy Father Dominic, Saint Thomas Aquinas, Saint Catherine of '
           'Siena, All Saints of the Order, each day of Holy Week, and the day on which the canonical visitation is ended (Pius X, 12 August 1908).')
E['f3b'] = 'To the days noted above, p. 68, for the general absolution with plenary indulgence is to be added the feast of the most holy Rosary of the blessed Virgin Mary, by the grant of Benedict XV, now happily reigning, of 11 June 1917.'
E['nerem'] = 'Remember not, O Lord, our offences, nor those of our parents, neither take vengeance of our sins.'
E['d1'] = ('O God, whose property is ever to have mercy and to spare: receive our prayer, that we, and all thy [[grp=friars,conv|servants, whom]] [[grp=sisters|(or handmaids, whom)]] the chain of sins doth bind, may be mercifully set free by the pity '
           'of thy loving kindness.')
E['d2'] = 'Hear, we beseech thee, O Lord, the prayers of thy suppliants, and spare the sins of those who confess to thee: that thou mayest in thy goodness grant us pardon and peace together.'
E['d3'] = 'Graciously show us, O Lord, thy mercy which cannot be told: that thou mayest at once strip us of all our sins, and deliver us from the punishments which we deserve for them.'
E['d4'] = 'O God, who by sin art offended, and by penance appeased: look graciously upon the prayers of thy people who entreat thee, and turn away the scourges of thine anger, which we deserve for our sins. Through Christ our Lord.'
E['leo'] = ('May our Lord Jesus Christ, by the merits of his most sacred Passion, absolve you, and pour his grace into you. And I, by his authority, and by that of the blessed Apostles Peter and Paul and of the Supreme Pontiffs, granted to our Order and to you, and '
            'entrusted to me in this matter, absolve you from every bond of excommunication, greater or less, [[grp=friars|(of suspension)]] and of interdict, if perchance you have incurred any, and I restore you to the union and fellowship of the faithful, and to the '
            'most holy sacraments of the Church. Likewise by the same authority I absolve you from every transgression of your vows and of the rule, of the constitutions, ordinances and admonitions of our superiors, and from all penances forgotten or even neglected, '
            'granting you the remission and pardon of all the sins which you have committed against God and your neighbour through human frailty, ignorance or malice, and which you have already confessed. ' + NOME)
E['leo2'] = '(If the Absolution is given to Sisters, or to lay brothers only, let the word *suspension* be left out.)'
E['leo3'] = ('It is lawful to use the preceding formula of general absolution with plenary indulgence only on the feasts listed above. But since in various cases of another kind those who preside are either commanded to give the friars general absolution, or have been '
             'accustomed to do so from the very beginning of the Order, namely before a canonical election, which must be preceded by absolution from censures (1), in general and provincial Chapters (2), and at certain other times (3), let this formula, confirmed by constant use, be recited:')
E['leo4'] = ('(1) Constitutions of the Order of Preachers, Distinction II, chapter 2, Of the election of a Conventual Prior, Declaration 6, n. 552. — (2) Ibid., Distinction II, chapter 9, Of the solemn celebration of the Chapter, n. 901. (3) Missal of the Order of Preachers, '
             'approved first by Clement IV and then many times by the Roman Pontiffs; Humbert, Works on the Regular Life, ed. Berthier, vol. 2, Of the office of the Master of the Order, pp. 186 and 187.')
E['e1'] = 'When the friars have said *I confess*, let the one who presides say: *May almighty God have mercy upon you, and forgive you all your sins: deliver you from all evil, save and confirm you in every good work, and bring you to life everlasting.*'
E['e2'] = 'When the friars have answered *Amen*, let the one who presides add:'
E['e3'] = 'Likewise by the same authority I dispense you from irregularity, (or irregularities,) if you have contracted any, (or more than one,) and I make you fit for the exercise of your Orders and offices.'
E['e4'] = ('Likewise by the same authority I absolve you from every transgression of the Rule and of the Constitutions and of the admonitions of your superiors, and from every penance forgotten and neglected; and most of all from the penalty which is due for the '
           'breaking of silence between two Chapters[[mensa=yes| (and at table)]], and from all the other things from which absolution is customarily given on the like solemnities, (or Chapters): that you may be absolved here, and before the judgment seat of our Lord Jesus Christ, '
           'and may have life everlasting, and live for ever and ever.')
E['e5'] = ('(The words *and at table* may be said only by the Master of the Order, or by the Vicar General of the Order, or by the Prior Provincial or the Vicar Provincial, or by the Vicar of a Congregation, or by one who has express faculty from them.)')
E['s1'] = 'When *I confess* and *May almighty God have mercy* have been said, as above, let the one who presides add:'
E['s2'] = ('(The words *and at table* may be said only by the Master of the Order, or by the Vicar General of the Order, or by the Prior Provincial, or the Vicar Provincial, or by the Vicar of a Congregation, or by one who has faculty from them, or by the one set over the Sisters.)')

def forms(o):
    """Forms I-IV of the two Breviaries; o: old (1909)"""
    S = 'sancti' if o else 'Sancti'; dot = '.' if o else ''
    B = (lambda i: B9([211, 211, 212, 212][i])) if o else (lambda i: B4([180, 180, 181, 181][i]))
    H = lambda s: s + dot
    si = 'Si tenéris áliquo vínculo excommunicatiónis, ' + SUSP + ' et interdícti, a quo possim te absólvere: ego absólvo te'
    return [
     dict(id='com', la=H('I. Forma communius observanda in confessione sacramentali'), en='I. The form more commonly kept in sacramental confession', src=B(0), lines=[
      L('F', si + ', et restítuo te sanctis sacraméntis Ecclésiæ, communióni et unitáti fidélium. ' + NOM(S), E['si'], B(0)),
      L('R', '¶ Si Pœnitens sit laicus, omittitur verbum *suspensiónis.*', E['lay'], B(0), sh=''),
      L('T', 'Misereátur tui omnípotens Deus, et dimíttat tibi ómnia peccáta tua, líberet te ab omni malo, salvet, et confírmet in omni ópere bono, et perdúcat te ad vitam ætérnam. Amen.', E['mis'], B(0)),
      L('F', 'Dóminus noster Jesus Christus, Fílius Dei vivi, per suam ' + ('piissimam' if o else 'piíssimam') + ' misericórdiam te absólvat: et auctoritáte ipsíus, qua fungor, ego absólvo te ab ómnibus peccátis tuis, ut sis {absolútus|absolúta|absolúti|absolútæ} hic, et ante tribúnal ejúsdem '
             'Dómini nostri Jesu Christi, habeásque vitam ætérnam, et vivas in sæcula sæculórum. In nómine Patris ✠, et Fílii, ✠ et Spíritus %s. ✠ Amen.' % S, E['dom'], B(0)),
      L('T', 'Pássio Dómini nostri Jesu Christi, et mérita beátæ Maríæ semper Vírginis, et beáti Domínici Patris nostri et ómnium Sanctórum, et quidquid boni féceris et inténdis fácere, aut mala quæ sústines et sustinébis, sint tibi in remissiónem peccatórum, '
             'in augméntum grátiæ' + (',' if o else '') + ' et præmium vitæ ætérnæ. ' + NOM(S), E['pas'], B(0))]),
     dict(id='brevior', la=H('II. Forma brevior observanda in reconciliatione, seu in confessionibus frequentioribus et brevioribus'), en='II. The shorter form, to be kept in a reconciliation, or in more frequent and shorter confessions', src=B(1), lines=[
      L('R', 'Omitti poterit ' + ('*Misereátur.*,' if o else '*Misereátur,*') + ' et satis erit dicere:', E['om'], B(1), sh='The *Misereátur* may be left out, and it is enough to say:'),
      L('F', si + '. ' + NOM(S), E['si2'], B(1)),
      L('F', 'Item ego absólvo te ab ómnibus peccátis tuis. ' + NOM(S), E['item'], B9(212) if o else B(1))]),
     dict(id='mortis', la=H('III. Forma brevissima observanda urgente necessitate in mortis periculo'), en='III. The shortest form, to be kept in urgent necessity, in danger of death', src=B(2), lines=[
      L('F', 'Ego absólvo te ab ómnibus censúris et peccátis. ' + NOM(S), E['brev'], B(2))]),
     dict(id='jub', la=H('IV. Forma observanda tempore Jubilæi aut similium gratiarum'), en='IV. The form to be kept in time of Jubilee or of like graces', src=B(3), lines=[
      L('F', 'Si tenéris áliquo vínculo vel alíquibus vínculis excommunicatiónis ' + SUSP + ' et interdícti, a quo vel a quibus ego possim te absólvere: auctoritáte mihi commíssa et tibi concéssa a Sanctíssimo Dómino nostro Papa (vel a {N}) ego absólvo te, et '
             'restítuo te sanctis sacraméntis Ecclésiæ, communióni et unitáti fidélium. In nómine Patris, ✠ et Fílii, et Spíritus %s. Amen.' % S, E['jub'], B(3)),
      L('R', ('*Misereátur tui omnípotens Deus.*, etc. *Dóminus noster Jesus Christus.*, etc., ut pag. 211*.' if o else '*Misereátur tui omnípotens Deus,* etc. *Dóminus noster Jesus Christus,* etc. ut pag. 180*.').replace('211*.', '211⁎.').replace('180*.', '180⁎.'),
        E['jub2'] % ('211⁎' if o else '180⁎'), B(3), sh='Then he says, as in the common form:', go='com')]),
     dict(id='not', la=H('Notandum'), en='Note', src=B(3), aside='If the confessor is certain of an excommunication', lines=[
      L('R', '-', '-', B(3), x='short', sh='If the confessor is certain of an excommunication, and has obtained faculty to absolve from it, he first says:'),
      L('F', 'Absólvo te a vínculo excommunicatiónis, quam incurrísti propter talem, vel talem causam, etc.', 'I absolve thee from the bond of excommunication, which thou hast incurred for such or such a cause, etc.', B(3), x='short'),
      L('R', '-', '-', B(3), x='short', sh='Then he absolves from sins, as above.'),
      L('R', 'At si de excommunicatione Confessarius sit certus, et facultatem super ea obtinuerit, post præmittenda, dicat sic: *Absólvo te a vínculo excommunicatiónis, quam incurrísti propter talem, vel talem causam' + ('.*,' if o else ',*') + ' etc. '
             'Deinde a peccatis absolvat, ut supra.', E['not'], B(3), x='full', sh='')])]

# the Confiteor and the Misereatur, which these rites give only by their first words: Breviary 1909, vol. 1, p. 32, as the choir says them to the Prelate at Prime
CONFP = 'Confíteor Deo omnipoténti, et beátæ Maríæ semper Vírgini, et beáto Domínico Patri nostro, et ómnibus Sanctis, et tibi Pater: quia peccávi nimis cogitatióne, locutióne, ópere et omissióne, mea culpa: precor te oráre pro me.'
CONFPE = 'I confess to almighty God, to blessed Mary ever Virgin, to blessed Dominic our Father, to all the Saints, and to thee, Father, that I have sinned exceedingly in thought, word, deed and omission, through my fault: I beseech thee to pray for me.'
MISV = 'Misereátur vestri omnípotens Deus, et dimíttat vobis ómnia peccáta vestra: líberet vos ab omni malo, salvet, et confírmet in omni ópere bono, et perdúcat vos ad vitam ætérnam.'
MISVE = 'May almighty God have mercy upon you, and forgive you all your sins: deliver you from all evil, save and confirm you in every good work, and bring you to life everlasting.'
P32 = 'Breviarium 1909, vol. 1, p. 32 (pdf 118)'
WHO = '{friars|sisters|friars|sisters}'
def CM(src, note, mis=1, who='The Prelate'):
    return ([L('R', '-', '-', src, x='short', sh='The ' + WHO + ' say the Confiteor:'), L('T', CONFP, CONFPE, P32, help=1, note=note)]
            + ([L('R', '-', '-', src, x='short', sh=who + ' answers:'), L('T', MISV, MISVE, P32, help=1), L('A', 'Amen.', 'Amen.', P32, help=1)] if mis else []))
NCM = 'The book prints only the first words of the Confiteor and of the Misereátur. They stand here as the Breviary of 1909 prints them at Prime, where they are said to the Prelate.'
MENSA = lambda src: L('R', '(Si fuerit Magister Ordinis aut ejus Vicarius, Prior Provincialis aut ejus Vicarius, vel ab eis habuerit specialem commissionem, addat: *et in mensa*)',
  '(If it is the Master of the Order or his Vicar, the Prior Provincial or his Vicar, or one who has a special commission from them, let him add: *and at table*)', src,
  sh='[[mensa=yes|The words *et in mensa* are added only by the Master of the Order, a Prior Provincial, their Vicars, or one who has a special commission from them.]]', note='The book prints this rubric inside the formula, before “et ab ómnibus áliis”.')
GEN = [
 dict(id='genf', la='V. Absolutio generalis fratribus danda in solemnibus festis et capitulis.', en='V. The general absolution to be given to the friars on solemn feasts and in Chapters', src=B9(212), lines=CM(B9(212), NCM) + [
  L('R', 'Dicto *Confíteor... et tibi Pater.*, etc., et *Misereátur vestri.*, etc., dicat Prælatus:', E['gdic'], B9(212), sh='Then the Prelate says:'),
  L('F', 'Si tenémini áliquo vínculo excommunicatiónis, suspensiónis, et interdícti, in quantum se exténdunt grátiæ et privilégia Ordini nostro indúlta, mihi commíssa, et vobis concéssa, ego absólvo vos, et restítuo vos sacrosánctis Sacraméntis Ecclésiæ, communióni et '
         'unitáti fidélium. In nómine Patris, ✠ et Fílii, et Spíritus sancti. Amen.', E['gsi'], B9(212)),
  L('F', 'Eádem auctoritáte ego dispénso vobíscum super irregularitáte, sive irregularitátibus, si quam, vel si quas contraxístis, et habílito vos exsecutióni Ordinum et officiórum vestrórum.', E['gead'], B9(212)),
  MENSA(B9(212)),
  L('F', 'Item eádem auctoritáte absólvo vos ab omni transgressióne Régulæ, et Constitutiónum, et admonitiónum Majórum vestrórum, et ab omni pœniténtia oblíta et neglécta, et máxime a pœna, quæ debétur propter fractiónem siléntii inter duo Capítula[[mensa=yes| et in mensa]], et ab ómnibus áliis, de quibus consuévit fíeri absolútio in consimílibus [[occ=feast|Solemnitátibus]][[occ=chap|Capítulis]]: ut sitis absolúti hic et ante tribúnal Dómini nostri Jesu Christi, habeatísque vitam ætérnam, et vivátis in sæcula sæculórum. Amen.',
    E['git'], 'Breviarium 1909, vol. 1, pp. 212*-213* (pdf 1518-1519)'),
  L('R', 'Postea pœnitentiam injungat ad libitum suum.', E['gpen'], B9(213), sh='Afterwards he gives a penance, as he sees fit.')]),
 dict(id='gens', la='VI. Absolutio generalis sororibus danda in solemnibus festis et capitulis.', en='VI. The general absolution to be given to the sisters on solemn feasts and in Chapters', src=B9(213), lines=CM(B9(213), NCM) + [
  L('R', 'Dicto *Confíteor Deo.... et tibi Pater.*, etc., et *Misereátur vestri.*, etc., dicat Prælatus:', E['gdic'].replace('*I confess...', '*I confess to God....'), B9(213), sh='Then the Prelate says:'),
  L('F', 'Si tenémini áliquo vínculo excommunicatiónis et interdícti, in quantum se exténdunt grátiæ et privilégia Ordini nostro indúlta, mihi commíssa et vobis concéssa, ego absólvo vos, et restítuo vos sacrosánctis sacraméntis Ecclésiæ, communióni et unitáti '
         'fidélium. In nómine Patris, ✠ et Fílii, et Spíritus sancti. Amen.', E['gsis'], B9(213)),
  MENSA(B9(213)),
  L('F', 'Item eádem auctoritáte absólvo vos ab omni transgressióne Régulæ, et Constitutiónum, et admonitiónum Majórum vestrórum, et ab omni pœniténtia oblíta et neglécta, et máxime a pœna, quæ debétur propter fractiónem siléntii inter duo Capítula[[mensa=yes| et in mensa]], et ab ómnibus áliis, de quibus consuévit fíeri absolútio in consimílibus [[occ=feast|Solemnitátibus]][[occ=chap|Capítulis]], ut sitis absolútæ hic, et ante tribúnal Dómini nostri Jesu Christi, habeatísque vitam ætérnam, et vivátis in sæcula sæculórum. Amen.', E['git'], B9(213)),
  L('R', 'Postea pœnitentiam injungat ad libitum suum.', E['gpen'], B9(213), sh='Afterwards he gives a penance, as he sees fit.')])]
IM = '[+Et ne nos indúcas in tentatiónem.]'
FORM = [
 dict(id='frep', la='In reconciliatione, et in casu mortis repentinæ, vel alias imminentis.', en='In a reconciliation, and in the case of sudden death, or of death otherwise at hand', src=F3(121), book='Formularium 1913', lines=[
  L('F', 'Si tenéris áliquo vínculo excommunicatiónis, ' + SUSP + ' et interdícti, a quo possim te absólvere: EGO ABSÓLVO TE. In nómine Patris, etc. Amen.', E['si2'].replace(NOME, 'In the name of the Father, etc. Amen.'), F3(121)),
  L('F', 'Item EGO ABSÓLVO TE ab ómnibus peccátis tuis. In nómine Patris ✠, et Fílii, et Spíritus Sancti. Amen.', E['item'], F3(121))]),
 dict(id='leo', la='Formula absolutionis generalis pro Regularibus, juxta decretum SS. D. N. Leonis Papæ XIII sub die VII. Julii M.DCCCLXXXII.', en='The formula of general absolution for Regulars, by the decree of our most holy Lord Pope Leo XIII of 7 July 1882', src=F3(67), book='Formularium 1913', lines=[
  L('R', 'Fratres et Sorores lucrantur Indulgentiam plenariam, si confessi et S. Communione refecti, adhibita sequenti formula a Superioribus Ordinis vel ab aliis Religiosis ab ipsis deputatis. (Sorores ab earum Confessario, vel ab alio Sacerdote, etiam non approbato ad '
         'earum confessiones audiendas, ab Ordinario tamen delegato) Absolutionem generalem acceperint et juxta mentem Summi Pontificis oraverint.', E['f1'], F3(67), after='(1) Cfr. Acta Capituli generalis an. M.DCCCCX., pag. 132. Decl. 38.', afteren='(1) See the Acts of the General Chapter of 1910, p. 132, Declaration 38.',
    sh='Friars and sisters gain a plenary indulgence if, after confession and Holy Communion, they receive this absolution and pray for the Pope’s intentions.[[grp=sisters| Sisters receive it from their confessor, or from another priest delegated by the Ordinary.]]'),
  L('R', 'Religiosi istam Absolutionem accipere possunt, etiam privatim, in pervigilio festorum, quibus est annexa, illi vero qui legitimo impedimento detinentur, a Superiore dignoscendo, quominus in die assignata illam recipere possint, uno ex septem diebus festum immediate '
         'sequentibus.', E['f2'], F3(67, 68), sh='It may be received, even privately, on the eve of the feast; by those who are lawfully hindered, on one of the seven days after it.'),
  L('R', '-', '-', F3(68), x='short', fold='The days on which it is given', sh='Christmas, the Circumcision, the Epiphany, Easter, the Ascension, Pentecost, the Holy Trinity, Corpus Christi, the Sacred Heart; the Purification, Annunciation, Visitation, Assumption, Nativity, Presentation and Immaculate Conception of our Lady, and (added in 1917) the Rosary; Saints Peter and Paul, All Saints, St Dominic, St Thomas Aquinas, St Catherine of Siena, All Saints of the Order; each day of Holy Week, and the day on which the canonical visitation ends.'),
  L('R', 'Dies isti sunt: Nativitatis Domini, Circumcisionis, Epiphaniæ, Paschatis Resurrectionis, Ascensionis, Pentecostes, Sanctissimæ Trinitatis, Corporis Christi, Sacratissimi Cordis Jesu, Purificationis Beatæ Mariæ Virginis, Annuntiationis Beatæ Mariæ Virginis, '
         'Visitationis Beatæ Mariæ Virginis, Assumptionis Beatæ Mariæ Virginis, Nativitatis Beatæ Mariæ Virginis, Præsentationis Beatæ Mariæ Virginis, Immaculatæ Conceptionis Beatæ Mariæ Virginis, Sanctorum Apostolorum Petri et Pauli, Omnium Sanctorum, Sancti Patris '
         'Dominici, Sancti Thomæ Aquinatis, Sanctæ Catharinæ Senensis, Omnium Sanctorum Ordinis, Singulis diebus hebdomadæ sanctæ, Et die qua terminatur visitatio canonica, (Pius X, 12 Augusti 1908).', E['f3'], F3(68),
    sh='', fold='The days on which it is given'),
  L('R', 'Diebus notatis supra pag. 68 pro absolutione generali cum Indulgentia Plenaria addendus est dies festus SS. Rosarii B. M. V. ex concessione Benedicti XV f. r. sub die 11 Junii 1917.', E['f3b'], F3(131), sh='', fold='The days on which it is given', note='From the appendix added to the book in 1919.'),
  L('R', '-', '-', F3(68), x='short', sh='The antiphon, versicles and prayers:'),
  L('T', 'Ne reminiscáris Dómine delícta nostra vel paréntum nostrórum, neque vindíctam sumas de peccátis nostris.', E['nerem'], F3(68), lab='Ant.'),
  L('T', 'Kyrie eléison. Christe eléison. Kyrie eléison.', 'Lord, have mercy. Christ, have mercy. Lord, have mercy.', F3(68)),
  L('T', 'Pater noster...', 'Our Father...', F3(69)),
  L('V', 'Et ne nos [+indúcas in tentatiónem].', 'And lead us not into temptation.', F3(69), fill=F3(123)), L('A', 'Sed líbera nos a malo.', 'But deliver us from evil.', F3(123), ref=1),
  L('V', 'Osténde nobis Dómine misericórdiam tuam.', 'Show us, O Lord, thy mercy.', F3(69)), L('A', 'Et salutáre tuum da nobis.', 'And grant us thy salvation.', F3(69)),
  L('V', 'Dómine exáudi oratiónem meam.', 'O Lord, hear my prayer.', F3(69)), L('A', 'Et clamor meus ad te véniat.', 'And let my cry come unto thee.', F3(69)),
  L('V', 'Dóminus vobíscum.', 'The Lord be with you.', F3(69)), L('A', 'Et cum spíritu tuo.', 'And with thy spirit.', F3(69)),
  L('O', 'Orémus.', 'Let us pray.', F3(69)),
  L('P', 'Deus, cui próprium est miseréri semper et párcere: súscipe deprecatiónem nostram, ut nos et omnes [[grp=friars,conv|fámulos tuos, quos]] [[grp=sisters|(vel fámulas tuas, quas)]] delictórum caténa constríngit, miserátio tuæ pietátis cleménter absólvat.', E['d1'], F3(69)),
  L('P', 'Exáudi, quæsumus Dómine, súpplicum preces, et confiténtium tibi parce peccátis: ut páriter nobis indulgéntiam tríbuas benígnus et pacem.', E['d2'], F3(69)),
  L('P', 'Ineffábilem nobis Dómine misericórdiam tuam cleménter osténde: ut simul nos et a peccátis ómnibus éxuas, et a pœnis, quas pro his merémur, erípias.', E['d3'], F3(69)),
  L('P', 'Deus, qui culpa offénderis, pœniténtia placáris; preces pópuli tui supplicántis propítius réspice, et flagélla tuæ iracúndiæ, quæ pro peccátis nostris merémur, avérte. Per Christum Dóminum nostrum.', E['d4'], F3(69)), L('A', 'Amen.', 'Amen.', F3(69)),
] + CM(F3(69), NCM.replace('The book prints only the first words of the Confiteor and of the Misereátur.', 'The book prints only “Confíteor.... Misereátur.... Absolutiónem....”.').replace('They stand here', 'The first two stand here'), who='The priest') + [
  L('T', 'Absolutiónem et remissiónem ómnium peccatórum tríbuat vobis omnípotens et miséricors Dóminus. Amen.', 'May the almighty and merciful Lord grant you absolution and remission of all your sins. Amen.', 'Processionarium 1913, p. 165 (pdf 181)', help=1, note='The words are those of the Processionarium of 1913, p. 165, which has them for one person (“tibi”).'),
  L('R', '-', '-', F3(70), x='short', sh='Then he gives the absolution:'),
  L('F', 'Dóminus noster Jesus Christus per mérita suæ sacratíssimæ Passiónis vos absólvat, et grátiam suam vobis infúndat. Et ego, auctoritáte ipsíus, et beatórum Apostolórum Petri et Pauli et Summórum Pontíficum Ordini nostro ac vobis concéssa et mihi in hac parte commíssa, '
         'absólvo vos ab omni vínculo excommunicatiónis majóris vel minóris, [[grp=friars|(suspensiónis)]] et interdícti, si quod forte incurrístis, et restítuo vos unióni et participatióni fidélium, necnon sacrosánctis Ecclésiæ Sacraméntis. Item eádem auctoritáte absólvo vos '
         'ab omni transgressióne votórum et régulæ, constitutiónum, ordinatiónum et admonitiónum majórum nostrórum, ab ómnibus pœniténtiis oblítis, seu étiam negléctis, concédens vobis remissiónem et indulgéntiam ómnium peccatórum, quibus contra Deum et próximum fragilitáte '
         'humána, ignorántia, vel malítia deliquístis, ac de quibus jam [[grp=friars,conv|conféssi]] [[grp=sisters|(vel conféssæ)]] estis. In nómine Patris ✠, et Fílii, et Spíritus sancti. Amen.', E['leo'], F3(70),
    fix='The book has no stop before “Item”.'),
  L('R', '(Si detur Absolutio Sororibus vel solis Fratribus Conversis, omittatur vox *suspensiónis.*)', E['leo2'], F3(70), sh='')]),
 dict(id='elf', la='Formula absolutionis ante electionem canonicam et in aliis quibusdam rerum articulis fratribus impertiendæ.', en='The formula of absolution to be given to the friars before a canonical election and at certain other times', src=F3(71), book='Formularium 1913', lines=[
  L('R', 'Absolutionis generalis cum Indulgentia plenaria præcedentem formulam nonnisi in festivitatibus supra recensitis usurpare licitum est. Cum autem in diversis alterius modi casibus generalem Absolutionem Fratribus dare Præsides jubeantur, aut ab Ordinis ipso primordio '
         'consueverint, nempe ante canonicam electionem, cui Absolutio a censuris præmittenda est (1), in Capitulis generalibus et provincialibus (2) et in quibusdam aliis rerum articulis (3) hæc jugi usu firmata formula recitetur:', E['leo3'], F3(70, 71),
    after='(1) Constitut. Ord. Præd. Dist. ij. cap. ij. De elect. Prioris convent. Decl. vj n. 552. — (2) Ibid. Dist. ij. cap. ix. De solemni celebrat. Capituli n. 901. (3) Missali Ord. Præd. a Clemente IV. primum, deinde a Romanis Pontificibus pluries approbat., HUMBERTI Oper. de Vita regulari Ed. Berthier tom. ij. De officio Magistri Ord. pp. 186 et 187.',
    afteren=E['leo4'], sh='This older formula of the Order is said before a canonical election, in Chapters, and at certain other times. (The formula with plenary indulgence is kept for its own feasts.)'),
  ] + CM(F3(71), NCM.replace('of the Confiteor and of the Misereátur','of the Confiteor').replace('They stand here','The words stand here').replace('they are said','it is said'), 0) + [
  L('R', '-', '-', F3(71), x='short', sh='The one who presides says:'),
  L('T', 'Misereátur vestri omnípotens Deus, et dimíttat vobis ómnia peccáta vestra: líberet vos ab omni malo, salvet et confírmet in omni ópere bono, et perdúcat vos ad vitam ætérnam.', MISVE, F3(71), x='short'),
  L('A', 'Amen.', 'Amen.', F3(71), x='short'),
  L('R', 'Dicto a Fratribus *Confíteor.*, dicat qui præest: *Misereátur vestri omnípotens Deus, et dimíttat vobis ómnia peccáta vestra: líberet vos ab omni malo, salvet et confírmet in omni ópere bono, et perdúcat vos ad vitam ætérnam.*', E['e1'], F3(71), x='full', sh=''),
  L('R', 'Responso a Fratribus *Amen.*, subdat qui præest:', E['e2'], F3(71), sh='Then he goes on:'),
  L('F', 'Si tenémini áliquo vínculo excommunicatiónis, suspensiónis et interdícti, in quantum se exténdunt grátiæ et privilégia Ordini nostro indúlta, mihi commíssa et vobis concéssa, ego absólvo vos, et restítuo vos sacrosánctis Sacraméntis Ecclésiæ, communióni et unitáti '
         'fidélium: In nómine Patris, ✠ et Fílii, et Spíritus Sancti. Amen.', E['gsi'], F3(71, 72)),
  L('F', 'Item eádem auctoritáte ego dispénso vobíscum super irregularitáte, (sive irregularitátibus,) si quam, (vel si quas) contraxístis, et habílito vos exsecutióni Ordinum et officiórum vestrórum.', E['e3'], F3(72)),
  L('R', '-', '-', F3(72), x='short', sh='[[mensa=yes|The words *et in mensa* are said only by the Master of the Order, the Vicar General, a Prior Provincial or his Vicar, the Vicar of a Congregation, or one who has express faculty from them.]]'),
  L('F', 'Item eádem auctoritáte absólvo vos ab omni transgressióne Régulæ et Constitutiónum et admonitiónum Majórum vestrórum, et ab omni pœniténtia oblíta et neglécta; et máxime a pœna, quæ debétur propter fractiónem siléntii inter duo Capítula[[mensa=yes| (et in mensa)]], et ab '
         'ómnibus áliis, de quibus consuévit fíeri absolútio in consimílibus Solemnitátibus, (vel Capítulis) ut sitis absolúti hic, et ante tribúnal Dómini nostri Jesu Christi, habeatísque vitam ætérnam, et vivátis in sæcula sæculórum.', E['e4'], F3(72)),
  L('A', 'Amen.', 'Amen.', F3(72)),
  L('R', '(Verba *et in mensa,* nonnisi a Magistro Ordinis, aut a Vicario Generali Ordinis, aut a Priore Provinciali aut a Vicario Provinciali, aut a Vicario Congregationis aut ab eo qui expressam ab eis facultatem habuerit, dici possunt.)', E['e5'], F3(72),
    sh=''),
  L('R', 'Postea pœnitentiam injungat ad libitum suum.', E['gpen'], F3(72), sh='Afterwards he gives a penance, as he sees fit.')]),
 dict(id='els', la='Formula absolutionis ante electionem canonicam etc. sororibus impertiendæ.', en='The formula of absolution to be given to the sisters before a canonical election, etc.', src=F3(73), book='Formularium 1913', lines=CM(F3(73), NCM, who='The one who presides') + [
  L('R', 'Dicto *Confíteor.* et *Misereátur.*, ut supra, subdat qui præest:', E['s1'], F3(73), sh='Then he goes on:'),
  L('F', 'Si tenémini áliquo vínculo excommunicatiónis et interdícti, in quantum se exténdunt grátiæ et privilégia Ordini nostro indúlta, mihi commíssa et vobis concéssa, ego absólvo vos, et restítuo vos sacrosánctis Sacraméntis Ecclésiæ, communióni et unitáti fidélium. In '
         'nómine Patris, ✠ et Fílii, et Spíritus Sancti. Amen.', E['gsis'], F3(73)),
  L('R', '-', '-', F3(72), x='short', sh='[[mensa=yes|The words *et in mensa* are said only by the Master of the Order, the Vicar General, a Prior Provincial or his Vicar, the Vicar of a Congregation, or one who has faculty from them, or by the one set over the sisters.]]'),
  L('F', 'Item eádem auctoritáte absólvo vos ab omni transgressióne Régulæ et Constitutiónum et admonitiónum Majórum vestrórum, et ab omni pœniténtia oblíta et neglécta, et máxime a pœna, quæ debétur propter fractiónem siléntii inter duo Capítula[[mensa=yes| (et in mensa)]], et ab '
         'ómnibus áliis, de quibus consuévit fíeri absolútio in consimílibus Solemnitátibus (vel Capítulis): ut sitis absolútæ hic, et ante tribúnal Dómini nostri Jesu Christi, habeatísque vitam ætérnam, et vivátis in sæcula sæculórum.', E['e4'], F3(73)),
  L('A', 'Amen.', 'Amen.', F3(73)),
  L('R', '(Verba *et in mensa,* nonnisi a Magistro Ordinis, aut a Vicario Generali Ordinis, aut a Priore Provinciali, aut a Vicario Provinciali, aut a Vicario Congregationis, aut ab eo qui ab eis facultatem habuerit, aut a Sororum Præposito dici possunt.)', E['s2'], F3(73, 74),
    sh=''),
  L('R', 'Postea pœnitentiam injungat ad libitum suum.', E['gpen'], F3(74), sh='Afterwards he gives a penance, as he sees fit.')])]
GROUP = lambda ps, g, gen=None: [dict(p, group=g) for p in ps]
RITE = dict(id='penance', title=dict(la='Absolutiones', en='The Rite of Penance'), sub='The absolutions of the Order: in confession, in danger of death, in time of Jubilee; and the general absolutions.',
  who=None, several=0, name=0, sw=SW,
  intro='The books used here give the words of absolution only. They print no order of confession: nothing here on what the penitent says, on the accusation of sins, the penance, or the act of contrition.',
  caer=[['543', 'the stole'], ['567', 'of violet'], ['571', 'the friar’s cappa']],
  editions={
   '1909': dict(label='1909', era='old', book='Breviarium juxta ritum S. Ordinis Prædicatorum, Master Hyacinth Cormier, 1909, vol. 1; and the Formularium benedictionum et absolutionum of 1913 where it has more',
                parts=GROUP(forms(True), 'Absolution in confession') + GROUP(GEN, 'General absolution') + GROUP(FORM, 'From the Formularium of 1913')),
   '1924': dict(label='1924', era='new', book='Breviarium juxta ritum S. Ordinis Prædicatorum, Master Louis Theissling, 1924',
                note='The Breviary of 1924 no longer prints the general absolutions; for these see the edition of 1909.', parts=GROUP(forms(False), 'Absolution in confession'))})
