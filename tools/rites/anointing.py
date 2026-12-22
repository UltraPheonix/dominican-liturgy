# The Anointing of a sick friar: the text of both editions, line by line (read by tools/rites/build.py).
# The Latin was read on the page images of the Processionarium of 1913 (single pages, pdf = page + 16) and of 1930 (double pages, pdf = (even page + 26) / 2).
import re
# Marks inside a line:  {a|b|c|d}  a word that changes: one friar | one sister | several friars | several sisters
#                       {N}        the name;   [[sw=v|...]]  words that hold only for one case (dimmed in the others, never taken out)
#                       [+...]     words the book gives only by "..." or by a page number, completed;   *...*  words that are said, inside a rubric
# Kinds: H heading · R rubric · V versicle · A response (answer) · P prayer · O Oremus · F formula · T antiphon or other words said · S the seven psalms
# ref=1: the rite sends to this place of the same book ("ut supra, pag. ..."); help=1: not in the rite, from the Breviary of the same edition
# sh: the short rubric (English). ONE rubric stands right before the words it leads to, and says who says or does them; sh='' when the rubric before or after already says it.
# shA: the short rubric when every case is printed together; x='short' a line of the short form only, x='full' of the full form only; or=1 the lines of an alternative ("if he cannot...");
# fold='title' folded away under that title; wh: the place anointed, beside its heading; tm: the forms of the blessing of the dying in which a line stands ('' = only when all are printed);
# first='or' with short rubrics the line opens that section (it is done then); note, fix: numbered notes, never in the middle of the text.

SW = [
 dict(id='priest', label='The sick friar is', vals=[['no', 'not a priest'], ['yes', 'a priest']], dflt='no', m=1),
 dict(id='unct', label='Anointings', vals=[['all', 'all six'], ['one', 'one only, urgent need']], dflt='all'),
 dict(id='comm', label='Holy Communion', vals=[['no', 'not now'], ['yes', 'given now']], dflt='no'),
 dict(id='death', label='Blessing at the hour of death', vals=[['no', 'not given'], ['yes', 'given now']], dflt='no'),
]

EN_DOM = ('The Lord be with you.', 'And with thy spirit.')
PER_LA, PER_EN = 'Per Christum Dóminum nostrum.', 'Through Christ our Lord.'

# ---------------------------------------------------------------- the English shared by both editions (the Latin is given for each apart)
E = {}
E['t'] = 'Of the Sacrament of Extreme Unction'
E['bell'] = 'To anoint a sick friar, let the signals be given with the bell, as was said above for the Communion of the sick, p. %s;'
E['bell2'] = ('let a signal be given by strokes of the bell of the Chapter, or of the one with which the first signal for the Hours is usually rung, but somewhat longer than the first signal '
              'for the Hours; and after a short interval let the same bell be rung again, but a little longer than before.')
E['sacr'] = 'and meanwhile let the Sacristan see to friars who shall carry the holy water, candles, a lantern with a light, and a cross without its staff.'
E['proc'] = ('When the friars have gathered, let the Prelate, or the one to whom it has been entrusted, vested in a surplice with a violet stole, go to the sick man, the holy water going before, and two '
             'candle-bearers in surplices with the candles to be lighted for the Anointing; then the lantern with its light, the cross following: after the cross let the Sacristan follow, who is to carry the holy Oil, '
             'which is always to be kept in the church or the sacristy, and renewed every year.')
E['cotton'] = ('Let him also carry in some vessel cotton wool divided into six little balls, or as many small pieces of linen cloth, to wipe the places anointed; then let the one who does the Office follow with the '
               'book of the Processional; then let the whole community follow in silence, the seniors going first.')
E['arr'] = 'When the one who does the Office has come to the sick man, let him say in a somewhat raised voice:'
E['pax'], E['pax2'] = 'Peace be to this house.', 'And to all who dwell in it.'
E['resp'] = 'And let the community answer:'
E['asp'] = 'Then let him sprinkle the sick man with holy water, as was said above, p. %s;'
E['asp2'] = 'Let the priest, turned towards the sick man, say the antiphon:'
E['asp3'] = 'Thou shalt sprinkle me with hyssop, O Lord, and I shall be cleansed: thou shalt wash me, and I shall be made whiter than snow.'
E['asp4'] = 'And let him sprinkle the sick man and the room with holy water.'
E['then'] = 'then let him say:'
E['o1'] = ('O Lord God, who hast spoken by thine Apostle James, saying: Is any man sick among you? Let him bring in the priests of the Church, and let them pray over him, anointing him with holy Oil in the name of the Lord; '
           'and the prayer of faith shall save the sick man, and the Lord shall raise him up; and if he be in sins, they shall be forgiven him: we beseech thee, O Lord our Redeemer, by the grace of the Holy Ghost, '
           'heal the weaknesses of {this sick man|this sick woman|these sick men|these sick women}, and cure {his|her|their|their} wounds, and forgive {his|her|their|their} sins: drive out from {him|her|them|them} all pains of heart and body, '
           'and in thy mercy give back to {him|her|them|them} full health within and without: that, restored and healed by the help of thy mercy, {he|she|they|they} may be made fit again for {his|her|their|their} former duties. Through Christ our Lord.')
E['ask'] = ('When this prayer is ended, and *Amen* has been answered, let the sick man, as was said above, p. %s, at a sign from the one who does the Office, humbly ask the Prelate and the others who stand by to forgive him, '
            'if he has offended against them in anything, unless this was done before Communion.')
E['askc'] = 'Then let the sick man say *I confess*, etc., as above, p. %s.'
E['ask1'] = ('let the sick man, at a sign from the priest who does the Office, humbly ask the Prelate and the others who stand by that, if he has offended against them in anything, it may be mercifully forgiven him; '
             'and when the priest, on behalf of the friars, has answered that all is forgiven him, let the sick man say *I confess*;')
E['ask2'] = 'or, if he cannot say it, let him strike his breast, if he can do so conveniently, and say:'
E['meac'] = 'Through my fault, for all my sins.'
E['ask3'] = 'And let the community say the *I confess* for him.'
E['conf'] = ('I confess to almighty God, to blessed Mary ever Virgin, to blessed Dominic our Father, to all the Saints, and to you, brethren, that I have sinned exceedingly in thought, word, deed and omission, through my fault: '
             'I beseech you to pray for me.')
E['mis0'] = 'And let the priest say:'
E['mis'] = ('May almighty God have mercy upon {thee|thee|you|you}, forgive {thee all thy|thee all thy|you all your|you all your} sins, deliver {thee|thee|you|you} from all evil, save and confirm {thee|thee|you|you} in every good work, '
            'and bring {thee|thee|you|you} to life everlasting. Amen.')
E['abs0'] = 'Then let the Prelate, whether he does the Office or not, say:'
E['abs'] = 'May the almighty and merciful Lord grant {thee|thee|you|you} absolution and remission of all {thy|thy|your|your} sins. Amen.'
E['abs1'] = 'But if the Prelate is absent, then let the priest who does the Office say *absolution*, etc.'
E['prel1'] = ('If it is the Prelate who is to receive Communion, let him likewise ask the friars to forgive him, if he has offended in anything towards them, and let the one who does the Office answer as above. Then let the Prelate say '
              '*I confess*; and let the community add *May almighty God have mercy*, etc.; and let the one who does the Office say *absolution*... Afterwards let the friars in like manner ask the Prelate to forgive them whatever they have done '
              'against him; and when he forgives it, let them likewise ask him for absolution, and say *I confess*, etc.; and let him add *May almighty God have mercy upon you*, and *absolution*, etc.')
E['prel2'] = 'If the Prelate, hindered by his sickness, cannot speak, let only that be observed with him which was noted above for the others.'
E['cross'] = 'When these things are done, let the one who does the Office offer the cross to the sick man to kiss:'
E['cross2'] = ('when this has been done, and the cross given back, let him begin the antiphon *Let my prayer enter*, and the psalm *O Lord, rebuke me not in thy indignation*; and let the community, standing, go on with it, and with the '
               'other Penitential Psalms, p. 6, ending each with *Glory be to the Father*.')
E['intret0'] = 'Let my prayer enter.'
E['gp'] = 'Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, is now, and ever shall be, world without end. Amen.'
E['un1'] = ('While these psalms are being said, let the priest go to the sick man, and, dipping his right thumb in the holy Oil, anoint the several parts in order in the form of a cross, dividing the words of the form of each Anointing '
            'between the two parts that are anointed;')
E['un2'] = ('first making, with his thumb so dipped, the cross upon the eyes, saying *Through this anointing*, etc.; then upon the ears, upon the nostrils, upon the closed mouth on the outside, upon each hand held open, '
            '[[priest=no|on the inside, if the one to be anointed is not a priest:]] [[priest=yes|for if he is a priest, he is anointed on each open hand on the outside, that is, on the back;]] '
            'he is anointed also upon the upper part of each foot.')
E['un3'] = ('Every time *Through this anointing*, etc., is said, let the place anointed be wiped by a friar to whom the Sacristan makes a sign; and let the little balls of cotton wool, or the cloths, be changed at each wiping; '
            'they are laid in a clean vessel, and the Sacristan is afterwards to burn them and to cast the ashes into the sacrarium.')
E['form'] = 'The Form of the Sacrament of Extreme Unction'
E['parts'] = [('At the eyes', 'by sight.'), ('At the ears', 'by hearing.'), ('At the nostrils', 'by smell.'), ('At the mouth', 'by taste.'), ('At the hands', 'by touch.'), ('At the feet', 'by thy steps.')]
E['per'] = 'Through this anointing, and through his own holy and most tender mercy, may God forgive thee whatever thou hast done amiss '
E['urg'] = 'In a case of urgent and true necessity the following form is enough, with one anointing only, on the forehead or on another part of the body:'
E['urg2'] = 'Through this holy anointing may the Lord forgive thee whatever thou hast done amiss. Amen.'
E['wash'] = ('When the Anointing is finished, let the priest wipe his thumb with salt and bread, and wash his fingers with water in a clean vessel, and dry them with a towel made ready there for this by the Sacristan; and let the water of this '
             'washing be cast into the sacrarium.')
E['fin'] = 'When the psalms are ended, let the antiphon be added:'
E['intret'] = 'Let my prayer enter into thy sight: incline thine ear to our entreaties, O Lord.'
E['pn1'] = 'Then let the priest say, in a somewhat raised voice, without a note, *Our Father*, and let the community say it silently.'
E['pn'] = ('Our Father, who art in heaven, hallowed be thy name; thy kingdom come; thy will be done on earth as it is in heaven. Give us this day our daily bread; and forgive us our trespasses, as we forgive those who trespass against us; '
           'and lead us not into temptation, but deliver us from evil. Amen.')
E['pn2'] = 'When it is ended, let the priest say in a raised voice, as above:'
E['ne'], E['ne2'] = 'And lead us not into temptation.', 'But deliver us from evil.'
E['v'] = [('Save thy {servant|handmaid|servants|handmaids}.', 'That {trusteth|trusteth|trust|trust} in thee, O my God.'),
          ('Send {him|her|them|them} help, O Lord, from the holy place.', 'And defend {him|her|them|them} out of Sion.'),
          ('Let the enemy have no advantage over {him|her|them|them}.', 'Nor the son of iniquity have power to hurt {him|her|them|them}.'),
          ('Be thou unto {him|her|them|them}, O Lord, a tower of strength.', 'From the face of the enemy.'),
          ('O Lord, hear my prayer.', 'And let my cry come unto thee.')]
E['c1'] = 'We beseech thee, almighty God, that, as thou gavest thrice five years more of life to thy servant Ezechias, so by thy power thou wouldst raise up {this thy servant|this thy handmaid|these thy servants|these thy handmaids} also from the bed of sickness unto health. Through Christ our Lord.'
E['c2'] = 'Look, O Lord, upon thy {servant|handmaid|servants|handmaids}, labouring in weakness of body, and refresh the {soul|soul|souls|souls} which thou hast created; that, amended by thy chastisements, {it|it|they|they} may straightway feel {itself|itself|themselves|themselves} saved by thy healing. Through Christ our Lord.'
E['c3'] = 'O God, who dost ever rule thy creatures with tender affection, incline thine ear to our supplications, and look favourably upon thy {servant|handmaid|servants|handmaids}, who {suffereth|suffereth|suffer|suffer} from sickness of body, and visit {him|her|them|them} with thy salvation, and grant {him|her|them|them} the medicine of heavenly grace. Through Christ our Lord.'
E['c4'] = 'O God, the one defence of human weakness, show forth the power of thy help upon our sick {brother|sister|brethren|sisters}: that, aided by the working of thy mercy, {he|she|they|they} may be found worthy to be restored safe and sound to thy holy Church. Through Christ our Lord.'
E['c5'] = 'O God, who hast bestowed upon mankind both the remedy of salvation and the gifts of eternal life: preserve in thy {servant|handmaid|servants|handmaids} the gifts of thy power, and grant that {he|she|they|they} may feel thy healing not only in body, but also in soul. Through Christ our Lord.'
E['c6'] = 'O God of the heavenly powers, who by the might of thy command drivest out from the bodies of men every weakness and every infirmity: be present in thy mercy to {this thy servant|this thy handmaid|these thy servants|these thy handmaids}, that, {his|her|their|their} infirmities being put to flight and {his|her|their|their} strength recovered, {he|she|they|they} may at once be restored to health and bless thy holy name. Through Christ our Lord.'
E['c7'] = 'O holy Lord, almighty Father, eternal God, who dost strengthen the frailty of our human state by pouring into it the bounty of thy power, that by saving remedies our bodies and our members may be quickened: look graciously upon {this thy servant|this thy handmaid|these thy servants|these thy handmaids}, that, every constraint of bodily weakness being taken away, the grace of {his|her|their|their} former health may be perfectly restored in {him|her|them|them}. Through Christ our Lord.'
E['ab0'] = 'Then let the one who does the Office give the Absolution to the sick man in this form:'
E['ab'] = ('The Lord Jesus Christ, who said to his disciples: Whatsoever you shall bind upon earth shall be bound also in heaven; and whatsoever you shall loose upon earth shall be loosed also in heaven: of whose number he hath willed that we, '
           'though unworthy, should be: may he himself absolve {thee|thee|you|you} by our ministry from all {thy|thy|your|your} sins, whatsoever {thou hast|thou hast|you have|you have} carelessly committed in thought, or word, or deed; and may he vouchsafe to lead {thee|thee|you|you}, '
           'set free from the bonds of {thy|thy|your|your} sins, to the kingdom of heaven: Who liveth and reigneth with God the Father in the unity of the Holy Ghost, God, world without end.')
E['end0'] = 'When the prayers are finished and the Absolution has been said, if the sick man is not to receive Communion then, let the priest say:'
E['ex'] = ('Hear us, O holy Lord, almighty Father, eternal God: and vouchsafe to send thy holy Angel from heaven, to guard, cherish, protect, visit and defend all who dwell in this house. Through Christ our Lord.')
E['end1'] = 'Afterwards, when the sick man has been sprinkled with holy water, let the cross be left there, and so placed that the sick man can look upon the crucifix. And so, as the friars go out, let the priest and the ministers return to the sacristy.'
E['co1'] = ('If the sick man is to receive Communion, when the psalms are ended, while the prayers are being said, let a priest to whom the Cantor makes a sign go out, and with two candle-bearers and some friars, one of them carrying a small bell, '
            'bring the Communion.')
E['co2'] = 'And when the Absolution given above has been said, let the one who does the Office of the Anointing, the Eucharist being set before him, give Communion to the sick man in the way noted above, p. %s, for the Communion.'
E['co3'] = 'Let the priest hold the Eucharist before the sick man, and ask him:'
E['co4'] = 'Dost thou believe that this is Christ, the Saviour of the world?'
E['co5'] = 'And when he has answered *I believe*, let him give him the Eucharist, saying:'
E['co6'] = 'The Body of our Lord Jesus Christ keep thee, and bring thee to life everlasting. Amen.'
E['co7'] = 'Then let him wash his fingers in a vessel made ready for this, and dry them with a purificator, and give the sick man the water of the washing.'
E['co8'] = 'When this has been done, let him say:'
E['co9'] = 'Afterwards, when the sick man has been sprinkled with holy water, let the friars go out, as above.'
E['mort'] = ('If it should happen that the friar dies before the Office of the Anointing is ended, as soon as his death is known, all else being broken off, let the Commendation of the soul after the death of a friar be begun, '
             '*Come to his assistance*, as below, p. %s.')
# the blessing at the hour of death
E['adj'], E['adj2'] = 'Our help is in the name of the Lord.', 'Who made heaven and earth.'
E['bant'] = 'Remember not, O Lord, the offences of thy {servant|handmaid|servants|handmaids}, neither take vengeance of {his|her|their|their} sins.'
E['kyr'] = 'Lord, have mercy. Christ, have mercy. Lord, have mercy.'
E['bpr'] = ('Most merciful God, Father of mercies, and God of all consolation, who wouldst have none perish that believeth and hopeth in thee, according to the multitude of thy mercies look graciously upon thy {servant|handmaid|servants|handmaids} {N}, '
            'whom true faith and Christian hope commend to thee. Visit {him|her|them|them} with thy salvation, and by the Passion and Death of thine only-begotten Son mercifully grant {him|her|them|them} remission and pardon of all {his|her|their|their} sins: '
            'that {his soul|her soul|their souls|their souls} in the hour of {its|its|their|their} departure may find thee a Judge appeased, and, washed from every stain in the Blood of the same thy Son, may be found worthy to pass to everlasting life. '
            'Through the same Christ our Lord.')
E['bconf'] = 'Then, when one of those who stand by has said *I confess*, let the priest say *May almighty God have mercy*. Then:'
E['bdom'] = ('May our Lord Jesus Christ, Son of the living God, who gave to his blessed Apostle Peter the power of binding and loosing, by his most tender mercy receive {thy|thy|your|your} confession, and restore to {thee|thee|you|you} the first robe, which {thou didst|thou didst|you did|you did} receive '
             'in Baptism; and I, by the faculty given to me by the Apostolic See, grant {thee|thee|you|you} a plenary indulgence and the remission of all sins. In the name of the Father ✠, and of the Son, and of the Holy Ghost. Amen.')
E['bsac'] = 'Through the most holy mysteries of man’s redemption, may almighty God remit to {thee|thee|you|you} all the pains of the present life and of the life to come, open the gates of Paradise, and bring {thee|thee|you|you} to everlasting joys. Amen.'
E['bben'] = 'May almighty God bless {thee|thee|you|you}, the Father ✠, and the Son, and the Holy Ghost. Amen.'
E['bsi'] = ('If the sick man is so near to death that there is time neither for the general confession to be made nor for the prayers given above to be said, let the priest at once give him the Blessing, saying *Our Lord%s*, as above.')
E['bmors'] = 'And if death presses very near, let him say:'

# ---------------------------------------------------------------- the Latin
# the Confiteor as both Breviaries print it for one who says it before the brethren (1909 vol. 1 p. 31, 1924 p. 30: the same words); the Misereatur of the Processionals (1913 pp. 164-165, 1930 p. 160: the same words)
CONF = 'Confíteor Deo omnipoténti, et beátæ Maríæ semper Vírgini, et beáto Domínico Patri nostro, et ómnibus Sanctis, et vobis Fratres: quia peccávi nimis cogitatióne, locutióne, ópere et omissióne, mea culpa: precor vos oráre pro me.'
MIS = 'Misereátur {tui|tui|vestri|vestri} omnípotens Deus, et dimíttat {tibi ómnia peccáta tua|tibi ómnia peccáta tua|vobis ómnia peccáta vestra|vobis ómnia peccáta vestra}, líberet {te|te|vos|vos} ab omni malo, salvet et confírmet in omni ópere bono, et perdúcat {te|te|vos|vos} ad vitam ætérnam. Amen.'
FT = 'The words of the Confiteor and the Misereátur'
def sicut(c13):
    """the text of 1913 (c13 true) or of 1930; the two are written out apart wherever they differ"""
    a = c13
    pg = (lambda n: 'Processionarium 1913, p. %d (pdf %d)' % (n, n + 16)) if a else (lambda n: 'Processionarium 1930, p. %d (pdf %d)' % (n, (n - n % 2 + 26) // 2))
    pp = lambda p, q: re.sub(r', p\. \d+ ', ', pp. %d-%d ' % (p, q), pg(p)) if pg(p)[-4:] == pg(q)[-4:] else re.sub(r', p\. \d+ \(pdf (\d+)\)', lambda m: ', pp. %d-%d (pdf %s-%s)' % (p, q, m.group(1), re.search(r'pdf (\d+)', pg(q)).group(1)), pg(p))
    brev = (lambda p, f: 'Breviarium 1909, vol. 1, p. %s (pdf %d)' % (p, f)) if a else (lambda p, f: 'Breviarium 1924, p. %s (pdf %d)' % (p, f))
    X = lambda x, y: x if a else y            # the two editions' own spelling
    L = lambda k, la, en, p, **o: dict(k=k, la=la, en=en, src=pg(p) if isinstance(p, int) else p, **o)
    dom = lambda p, rp: [L('V', 'Dóminus vobíscum.', EN_DOM[0], p), L('A', 'Et cum spíritu tuo.', EN_DOM[1], rp, ref=1)]
    amen = lambda p: L('A', 'Amen.', 'Amen.', p)
    orem = lambda p: L('O', X('Orémus.', 'Orémus'), 'Let us pray.', p)
    Pp = []   # parts
    part = lambda id, en, lines, **o: Pp.append(dict(id=id, en=en, lines=lines, **o))   # the titles of the sections are the site's own

    # 1. the signal and the procession
    part('ad', 'The signal and the procession', [
      L('R', 'Ad ungendum ' + X('infirmum', 'Infirmum') + ' Fratrem fiant signa cum Campana, prout superius dictum est ad Communionem Infirmi pag. ' + X('162.;', '158;'), E['bell'] % X(162, 158), X(166, 162),
        sh=''),
      L('R', 'fiat signum per ictus cum Campana Capituli, vel illa qua solet pulsari primum signum ad Horas, aliqualiter tamen prolixius quam sit primum signum ad Horas; et facto modico intervallo, iterum pulsetur eadem Campana, '
             'sed aliquantulum prolixius quam prius.', E['bell2'], X(pp(162, 163), 158), ref=1, sh='The bell of the Chapter, or the one that rings the first signal for the Hours, is rung by strokes, somewhat longer than for the Hours; after a short interval it is rung again, a little longer.'),
      L('R', 'et Sacrista interim provideat de Fratribus, qui Aquam benedictam, cereos, laternam cum lumine, et Crucem sine hasta deferant.', E['sacr'], X(166, 162),
        sh='Meanwhile the Sacristan sees to {friars|sisters|friars|sisters} who will carry the holy water, the candles, a lantern with a light, and a cross without its staff.'),
      L('R', 'Fratribus congregatis, Prælatus, vel ille cui injunctum fuerit, indutus Superpelliceo cum Stola violacea, procedat ad infirmum, præcedente Aqua benedicta, et duobus Ceroferariis in Superpelliceis cum cereis ad '
             'Unctionem accendendis; deinde laterna cum lumine, subsequente Cruce: post Crucem sequatur Sacrista' + X(',', '') + ' qui Oleum sanctum portet, quod semper sit in Ecclesia, vel Sacristia, et annuatim renovetur.', E['proc'], X(166, 162),
        sh='When all have gathered, they go to the {sick friar|sick sister|sick friars|sick sisters} in this order: the holy water; two candle-bearers in surplices; the lantern; the cross; the Sacristan with the holy Oil, and with six balls of cotton wool or pieces of linen in a vessel; the Prelate, or the priest charged with it, in surplice and violet stole, with the Processional; the whole community in silence, the seniors first.'),
      L('R', 'Portet etiam in aliquo vase bombacium, seu gossypium, in sex globulos distinctum; vel tot particulas panni linei ad extergendas uncturas; postea sequatur qui facit Officium cum Libello Processionali; deinde sequatur totus '
             'Conventus in silentio, Senioribus præcedentibus.', E['cotton'], X(166, 162), sh=''),
    ])
    # 2. the arrival
    part('in', 'In the sickroom', [
      L('R', 'Cum autem qui facit Officium pervenerit ad Infirmum, dicat aliquantulum alte:', E['arr'], X(166, 162), sh='On reaching the {sick friar|sick sister|sick friars|sick sisters}, the priest says in a somewhat raised voice, and the community answers:'),
      L('V', 'Pax huic dómui.', E['pax'], X(166, 162)),
      L('R', 'Et Conventus respondeat:', E['resp'], X(166, 162), sh=''),
      L('A', 'Et ómnibus habitántibus in ea.', E['pax2'], X(166, 162)),
      L('R', 'Postea aspergat Infirmum Aqua benedicta, ut supra dictum est, pag. ' + X('164; ', '159; ') , E['asp'] % X(164, 159), X(167, 162), sh=''),
      L('R', 'Sacerdos, conversus ad Infirmum, dicat Antiphonam:', E['asp2'], X(164, 159), ref=1, sh='Turned towards the {sick friar|sick sister|sick friars|sick sisters}, the priest says the antiphon:'),
      L('T', X('Aspérges me Dómine hyssópo, et mundábor: lavábis me, et super nivem dealbábor.', 'Aspérges me, Dómine, hyssópo, et mundábor: lavábis me, et super nivem dealbábor.'), E['asp3'], X(164, 159), ref=1),
      L('R', 'Et aspergat Infirmum et cubiculum Aqua benedicta.', E['asp4'], X(164, 159), ref=1, sh='He sprinkles the {sick friar|sick sister|sick friars|sick sisters} and the room with holy water. Then he says:'),
      L('R', 'deinde dicat:', E['then'], X(167, 162), sh='')]
      + dom(X(167, 162), X(164, 159)) + [
      orem(X(167, 162)),
      L('P', X('Dómine Deus, qui per Apóstolum tuum Jacóbum locútus es dicens: Infirmátur quis in vobis, indúcat Presbyteros Ecclésiæ, et orent super eum, ungéntes eum Oleo sancto in nómine Dómini; et orátio fídei salvábit Infírmum, et '
               'alleviábit eum Dóminus; et si in peccátis sit, dimitténtur ei: quæsumus, Dómine Redémptor noster, grátia Spíritus sancti, cura languóres ',
               'Dómine Deus, qui per Apóstolum tuum Jacóbum locútus es dicens: Infirmátur quis in vobis, indúcat Presbýteros Ecclésiæ, et orent super eum, ungéntes eum Oleo sancto in nómine Dómini; et orátio fídei salvábit Infírmum, et '
               'alleviábit eum Dóminus; et si in peccátis sit, dimitténtur ei: quǽsumus, Dómine Redémptor noster, grátia Spíritus Sancti, cura languóres ')
             + '{istíus Infírmi|istíus Infírmæ|istórum Infirmórum|istárum Infirmárum}, et sana {ejus|ejus|eórum|eárum} vúlnera, ac dimítte peccáta: atque cunctos dolóres cordis et córporis ab {eo|ea|eis|eis} expélle, et plenam {ei|ei|eis|eis} '
             'intérius exteriúsque sanitátem misericórditer redde: ut ope misericórdiæ tuæ {restitútus et sanátus|restitúta et sanáta|restitúti et sanáti|restitútæ et sanátæ}, ad prístina {reparétur|reparétur|reparéntur|reparéntur} offícia. ' + PER_LA,
        E['o1'], X(167, pp(162, 163))),
      amen(X(167, 163)),
    ])
    # 3. the pardon and the Confiteor
    part('ven', 'The asking of pardon, and the Confiteor', [
      L('R', 'Hac Oratione finita, et responso ' + X('*Amen.*,', '*Amen,*') + ' Infirmus, ut supra dictum est, pag. ' + X('164.,', '160,') + ' ad insinuationem illius qui facit Officium, humiliter roget Prælatum, et ceteros qui astant, ut si quid contra eos deliquit, ei '
             'dimittant, nisi hoc factum fuerit ante Communionem.', E['ask'] % X(164, 160), X(167, 163), sh='At a sign from the priest, the {sick friar|sick sister|sick friars|sick sisters} humbly {asks|asks|ask|ask} the Prelate and all present to forgive {him|her|them|them} if {he|she|they|they} {has|has|have|have} offended them in anything, and the priest answers for {the friars|the sisters|the friars|the sisters} that all is forgiven. (This is left out if it was done before Communion.)'),
      L('R', 'Postea dicat Infirmus ' + X('*Confíteor.* etc.,', '*Confíteor,* etc.,') + ' ut supra, pag. ' + X('164.', '160.'), E['askc'] % X(164, 160), X(167, 163), sh=''),
      L('R', 'Infirmus, ad insinuationem Sacerdotis qui facit Officium, roget humiliter Prælatum, et ceteros adstantes, ut si quid contra eos deliquit, ipsi misericorditer dimittatur; et Sacerdote ex parte Fratrum respondente quod ei totum '
             'dimittitur, Infirmus dicat ' + X('*Confíteor.*;', '*Confíteor;*'), E['ask1'], X(164, 160), ref=1, sh='Then the {sick friar|sick sister|sick friars|sick sisters} {says|says|say|say}:'),
      L('T', CONF,
        E['conf'], brev(*X(('31', 117), ('30', 108))), help=1,
        note='The Processional prints only “Confíteor”. The words are those of the Breviary, where one says it before the brethren, at Prime.', notef='It is printed there for friars (“vobis Fratres”).'),
      L('R', 'vel si illud dicere nequiverit, tundens pectus suum, si commode poterit, dicat', E['ask2'], X(164, 160), ref=1, sh='If {he|she|they|they} cannot say it, {he|she|they|they} {strikes|strikes|strike|strike} {his|her|their|their} breast, if {he|she|they|they} can, and {says|says|say|say}:', **{'or': 1}),
      L('T', 'Mea culpa de ómnibus peccátis meis.', E['meac'], X(164, 160), ref=1, **{'or': 1}),
      L('R', 'Conventus vero pro ipso dicat ' + X('*Confíteor.*', '*Confíteor.*'), E['ask3'], X(164, 160), ref=1, sh='and the community says the Confiteor for {him|her|them|them}.', **{'or': 1}),
      L('R', X('et Sacerdos dicat', 'Et Sacerdos dicat'), E['mis0'], X(164, 160), ref=1, sh='Then the priest says:'),
      L('T', MIS, E['mis'], X(pp(164, 165), 160), ref=1),
      L('R', 'Postea Prælatus, sive faciat Officium, sive non, dicat:', E['abs0'], X(165, 160), ref=1, sh='Then the Prelate, whether or not he is the priest of the Anointing, says the following; if he is absent, the priest says it:'),
      L('T', 'Absolutiónem et remissiónem ómnium peccatórum tríbuat {tibi|tibi|vobis|vobis} omnípotens et miséricors Dóminus. Amen.', E['abs'], X(165, 160), ref=1),
      L('R', '¶ Si vero Prælatus absens fuerit, tunc Sacerdos faciens Officium dicat *Absolutiónem,* etc.', E['abs1'], X(165, 160), ref=1, sh=''),
      L('R', '¶ Si Prælatus fuerit communicandus, similiter et ipse roget Fratres ut ei dimittant, si quid circa illos deliquit, et ille, qui facit Officium, respondeat, ut supra. Deinde Prælatus dicat ' +
             X('*Confíteor.*; et Conventus subjungat *Misereátur.* etc.; et faciens Officium dicat *Absolutiónem...*', '*Confíteor;* et Conventus subjungat *Misereátur,* etc.; et faciens Officium dicat *Absolutiónem...*') +
             ' Postmodum pariter Fratres rogent Prælatum ut dimittat eis quidquid contra eum deliquerunt; et illo remittente, petant pariter ab ipso Absolutionem, et dicant ' +
             X('*Confíteor.* etc.; et ipse subjungat *Misereátur vestri.* et *Absolutiónem.* etc.', '*Confíteor,* etc., et ipse subjungat *Misereátur vestri,* et *Absolutiónem,* etc.'), E['prel1'], X(165, 160), ref=1,
        fold='If the {sick friar is|sick sister is|sick friars include|sick sisters include} the Prelate', sh='The Prelate also asks the community for forgiveness, and the priest answers as above. The Prelate says the Confiteor, the community the *Misereátur*, and the priest the *Absolutiónem*. Then the community in turn asks the Prelate to forgive whatever they have done against him; when he has forgiven it, they ask him for absolution and say the Confiteor, and he says the *Misereátur vestri* and the *Absolutiónem*.'),
      L('R', 'Si Prælatus infirmitate impediente loqui nequiverit, servetur circa eum id solum quod circa alios superius notatum est.', E['prel2'], X(165, 161), ref=1, fold='If the {sick friar is|sick sister is|sick friars include|sick sisters include} the Prelate', sh='If sickness keeps the Prelate from speaking, only what is given above for the others is done.'),
    ])
    # 4. the cross and the psalms
    part('ps', 'The kissing of the cross, and the Penitential Psalms', [
      L('R', 'His expeditis, qui facit Officium offerat Infirmo Crucem ad osculandum:', E['cross'], X(167, 163), sh='The priest offers the cross to the {sick friar|sick sister|sick friars|sick sisters} to kiss.'),
      L('R', 'quo facto, et Cruce reddita, incipiat Antiphonam ' + X('*Intret orátio.*', '*Intret orátio,*') + ' et Psalmum ' + X('*Dómine, ne in furóre.*;', '*Dómine, ne in furóre;*') + ' et Conventus stando prosequatur ipsum, et reliquos Psalmos Pœnitentiales, pag. ' +
             X('6.,', '6,') + ' terminando quemlibet per *Glória Patri.*', E['cross2'], X(167, 163), sh='When it has been given back, he begins the antiphon:'),
      L('T', 'Intret orátio.', E['intret0'], X(167, 163), lab='Ant.'),
      L('R', '-', '-', X(167, 163), x='short', sh='and the psalm *Dómine, ne in furóre.* The community, standing, goes on with it and with the other Penitential Psalms, ending each with the *Glória Patri.* Meanwhile the priest anoints, as below.'),
      dict(k='S', ed=X('1913', '1930'), src=pp(6, 13), ref=1),
      L('T', X('Glória Patri, et Fílio, et Spirítui sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.', 'Glória Patri, et Fílio, et Spirítui Sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.'),
        E['gp'], brev('1', X(87, 77)), help=1, gloria=1),
    ])
    # 5. the anointings
    WH = {'Ad os': 'closed, on the outside', 'Ad manus': 'each hand held open, [[priest=no|on the palm]][[priest=yes|on the back, because he is a priest]]', 'Ad pedes': 'on the upper part of each foot'}   # from the rubric "primo faciens"
    part('un', 'The Anointing', [
      L('R', 'Dum autem hi Psalmi dicuntur, accedat ad Infirmum Sacerdos, et intincto dextro pollice, Oleo sancto inungat ordinatim singulas partes in formam Crucis, distribuendo verba formæ cujuscumque Unctionis ad ambas partes quæ unguntur;',
        E['un1'], X(167, 163), sh='While the psalms are being said, the priest goes to the {sick friar|sick sister|sick friars|sick sisters} and dips his right thumb in the holy Oil.[[unct=all| He anoints each place in the form of a cross, dividing the words of each form between the two parts that are anointed.]]'),
      L('R', 'primo faciens, cum dicto pollice intincto, Crucem in oculis, ' + X('dicens: *Per istam unctiónem.* etc.;', 'dicens *Per istam unctiónem,* etc.;') + ' deinde in auribus, in naribus, in ore clauso exterius, in utraque manu expansa, '
             '[[priest=no|interius si ungendus non sit ' + X('Sacerdos:]]', 'Sacerdos;]]') + ' [[priest=yes|nam si Sacerdos est, ungitur in utraque manu expansa, exterius, seu superius;]] inungitur etiam in utroque pede superius.',
        E['un2'], X(pp(167, 168), 163), sh=''),
      L('R', 'Quoties vero ' + X('dicitur: *Per istam unctiónem.* etc.,', 'dicitur *Per istam unctiónem,* etc.,') + ' detergatur unctura ab aliquo Fratre, cui Sacrista innuerit; et mutentur globuli bombacii, seu gossypii, vel panni in qualibet detersione, quos in vase mundo repositos '
             'postea Sacrista comburat, et cineres in piscinam projiciat.', E['un3'], X(168, pp(163, 164)), sh='[[unct=all|After each anointing {a friar|a sister|a friar|a sister} wipes the place with a fresh ball of cotton wool, or a fresh cloth. The Sacristan burns them afterwards and casts the ashes into the sacrarium.]]'),
      L('H', X('Forma Sacramenti Extremæ Unctionis.', 'Forma Sacramenti Extremæ Unctionis'), E['form'], X(168, 164)),
    ] + sum([[L('H2', la + X('.', ''), en, p, **dict({'if': 'unct=all'}, **({'wh': WH[la]} if la in WH else {}))),
              L('F', 'Per istam unctiónem' + X(' ', ', ') + 'et suam sanctam ac piíssimam ' + X('misericórdiam, ', 'misericórdiam ' if la == 'Ad os' else 'misericórdiam, ') + 'indúlgeat tibi Deus quidquid deliquísti ' + fin, E['per'] + ef, p, **{'if': 'unct=all'})]
             for la, fin, (en, ef), p in zip(['Ad oculos', 'Ad aures', 'Ad nares', 'Ad os', 'Ad manus', 'Ad pedes'], ['per visum.', 'per audítum.', 'per odorátum.', 'per gustum.', 'per tactum.', 'per gressum.'], E['parts'],
                                             X([168] * 5 + [169], [164] * 6))], []) + [
      L('R', '¶ In casu urgenti et veræ necessitatis sufficit forma sequens cum una tantum unctione in fronte vel in alia parte corporis:', E['urg'], X(169, 164), sh='In urgent and true necessity one anointing is enough, on the forehead or on another part of the body, with this form:', urg=1, **{'if': 'unct=one'}),
      L('F', 'Per istam sanctam unctiónem indúlgeat tibi Dóminus quidquid deliquísti. Amen.', E['urg2'], X(169, 164), after=X('(S. C. Off. 25. April. 1906.)', '(C. S. Off. 25 Apr. 1906).'), afteren='(Congregation of the Holy Office, 25 April 1906.)', **{'if': 'unct=one'}),
      L('R', 'Peracta Unctione, Sacerdos detergat pollicem cum sale et pane, et abluat digitos aqua in vase mundo, tergatque manutergio ad hoc ibidem a Sacrista præparato, et ipsa ablutio projiciatur in piscinam.', E['wash'], X(169, 165),
        sh='[[unct=one|{A friar|A sister|A friar|A sister} wipes the place with cotton wool or a cloth, which the Sacristan burns afterwards. ]]When the Anointing is finished, the priest wipes his thumb with salt and bread, washes his fingers and dries them. The water is poured into the sacrarium.'),
    ])
    # 6. the versicles and prayers
    ver = [
      ('V', '{Salvum fac servum tuum|Salvam fac ancíllam tuam|Salvos fac servos tuos|Salvas fac ancíllas tuas},', 0, 0),
      ('A', 'Deus meus, {sperántem|sperántem|sperántes|sperántes} in te.', 0, 1),
      ('V', 'Mitte {ei|ei|eis|eis}, Dómine, auxílium de Sancto;', 1, 0),
      ('A', 'Et de Sion tuére {eum|eam|eos|eas}.', 1, 1),
      ('V', 'Nihil profíciat inimícus in {eo|ea|eis|eis};', 2, 0),
      ('A', 'Et fílius iniquitátis non appónat nocére {ei|ei|eis|eis}.', 2, 1),
      ('V', X('Esto {ei|ei|eis|eis} Dómine turris fortitúdinis,', 'Esto {ei|ei|eis|eis}, Dómine, turris fortitúdinis,'), 3, 0),
      ('A', 'A fácie inimíci.', 3, 1),
      ('V', 'Dómine, exáudi oratiónem meam.', 4, 0)]
    vp = X(169, 165)
    lines = [
      L('R', 'Finitis Psalmis, subjungatur Antiphona', E['fin'], vp, sh='When the psalms are ended, the antiphon is added:'),
      L('T', X('Intret orátio mea in conspéctu tuo: inclína aurem tuam ad preces nostras Dómine.', 'Intret orátio mea in conspéctu tuo: inclína aurem tuam ad preces nostras, Dómine.'), E['intret'], vp, lab='Ant.'),
      L('R', 'Postea dicat Sacerdos aliquantulum alte, sine nota, ' + X('*Pater noster.*,', '*Pater noster,*') + ' et Conventus silenter dicat ipsum.', E['pn1'], vp, sh='The priest says the Our Father in a somewhat raised voice, without singing it; the community says it silently.'),
      L('T', 'Pater noster, qui es in cælis, sanctificétur nomen tuum. Advéniat regnum tuum. Fiat volúntas tua, sicut in cælo et in terra. Panem nostrum quotidiánum da nobis hódie. Et dimítte nobis débita nostra, sicut et nos dimíttimus '
             'debitóribus nostris. Et ne nos indúcas in tentatiónem. Sed líbera nos a malo. Amen.', E['pn'], brev('1', X(87, 77)), help=1, note='The Processional prints only “Pater noster”. The words are those of the Breviary.'),
      L('R', 'Quo finito, dicat Sacerdos alte, ut supra,', E['pn2'], vp, sh='Then the priest says aloud, and the community answers:'),
      L('V', 'Et ne nos [+indúcas in tentatiónem].', E['ne'], vp, fill=pg(13)),
      L('A', 'Sed líbera nos a malo.', E['ne2'], 13, ref=1)]
    for k, la, i, j in ver:
        o = {}
        if not a and i == 0 and j == 0: o['note'] = 'The book prints “Salvum fac servum tuum, vel (ancíllam tuam, et sic deinceps.)”: for a sister the feminine is used from here on.'
        if not a and i == 2 and j == 0: o['fix'] = 'From here to “Dómine, exáudi oratiónem meam” the book prints ℣. and ℟. the wrong way round. They are set right from the same versicles on its p. 159.'
        if a and i == 0 and j == 0: o['note'] = 'The book prints these versicles for one friar only. The feminine and the plural follow its own forms on pp. 172 and 13.'
        lines.append(L(k, la, E['v'][i][j], vp, **o))
    lines += [L('A', 'Et clamor meus ad te véniat.', E['v'][4][1], X(164, 159), ref=1)] + dom(vp, X(164, 159))
    f1 = '{fámulum tuum|fámulam tuam|fámulos tuos|fámulas tuas}'; f3 = '{fámulo tuo|fámulæ tuæ|fámulis tuis|famulábus tuis}'
    hunc = '{hunc fámulum tuum|hanc fámulam tuam|hos fámulos tuos|has fámulas tuas}'; lab = '{laborántem|laborántem|laborántes|laborántes}'
    c = [
      (X('Quæsumus', 'Quǽsumus') + ', omnípotens Deus, ut sicut fámulo tuo Ezechíæ ter quinos annos ad vitam donásti, ita et ' + hunc + ' a lecto ægritúdinis tua poténtia érigas ad salútem. ' + PER_LA, 'c1', X(pp(169, 170), 165), X(170, 165)),
      (X('Réspice Dómine ', 'Réspice, Dómine, ') + f1 + ' infirmitáte córporis ' + lab + ', et {ánimam réfove, quam|ánimam réfove, quam|ánimas réfove, quas|ánimas réfove, quas} creásti; ut castigatiónibus {emendáta|emendáta|emendátæ|emendátæ}, contínuo se '
        '{séntiat|séntiat|séntiant|séntiant} tua medicína {salvátam|salvátam|salvátas|salvátas}. ' + PER_LA, 'c2', X(170, 165), X(170, 165)),
      ('Deus, qui factúræ tuæ semper pio domináris afféctu, inclína aurem tuam supplicatiónibus nostris, et ' + f1 + ' ex advérsa valetúdine córporis ' + lab + ' placátus réspice et vísita in salutári tuo, et cæléstis grátiæ præsta {ei|ei|eis|eis} medicínam. '
        'Per Christum [+Dóminum nostrum].', 'c3', X(170, 166), X(170, 166)),
      ('Deus, infirmitátis humánæ singuláre præsídium, auxílii tui super {Infírmum nostrum|Infírmam nostram|Infírmos nostros|Infírmas nostras} osténde virtútem: ut ope misericórdiæ tuæ {adjútus|adjúta|adjúti|adjútæ}, Ecclésiæ tuæ sanctæ '
        '{incólumis|incólumis|incólumes|incólumes} repræsentári {mereátur|mereátur|mereántur|mereántur}. ' + PER_LA, 'c4', X(170, 166), X(170, 166)),
      ('Deus, qui humáno géneri et salútis remédium, et vitæ ætérnæ ' + X('præmia', 'prǽmia') + ' contulísti: consérva ' + f3 + ' tuárum dona virtútum, et concéde ut medélam tuam non solum in córpore, sed étiam in ánima '
        '{séntiat|séntiat|séntiant|séntiant}. ' + PER_LA, 'c5', X(170, 166), X(170, 166)),
      ('Virtútum cæléstium Deus, qui ab humánis corpóribus omnem languórem et omnem infirmitátem præcépti tui potestáte depéllis: adésto propítius {huic fámulo tuo|huic fámulæ tuæ|his fámulis tuis|his famulábus tuis}, ut fugátis infirmitátibus, et víribus '
        'recéptis, nomen sanctum tuum instauráta prótinus sanitáte {benedícat|benedícat|benedícant|benedícant}. ' + PER_LA, 'c6', X(170, 166), X(170, 166)),
      ('Dómine sancte, Pater omnípotens, ætérne Deus, qui fragilitátem humánæ conditiónis infúsa virtútis tuæ dignatióne confírmas, ut salutáribus remédiis córpora nostra et membra vegeténtur: super ' + hunc + ' propítius inténde, ut omni necessitáte '
        'corpóreæ infirmitátis exclúsa, grátia in {eo|ea|eis|eis} prístinæ sanitátis perfécta reparétur. ' + PER_LA, 'c7', X(171, 166), X(171, 166))]
    for i, (la, e, p, pa) in enumerate(c):
        lines += [orem(X(169 if i == 0 else 171 if i == 6 else 170, 165 if i < 2 else 166)), L('P', la, E[e], p), amen(pa)]
    part('or', 'The versicles and prayers', lines)
    # 7. the absolution
    part('abs', 'The Absolution', [
      L('R', 'Deinde qui facit Officium, faciat Absolutionem Infirmo sub hac forma:', E['ab0'], X(171, 167), sh='Then the priest gives the {sick friar|sick sister|sick friars|sick sisters} the Absolution, in this form:'),
      L('F', 'Dóminus Jesus Christus, qui dixit discípulis suis: Quæcúmque ligavéritis super terram, erunt ligáta et in cælis' + X('; et quæcumque', ': et quæcúmque') + ' solvéritis super terram, erunt solúta et in cælis: de quorum número nos, quamvis indígnos, esse '
             'vóluit: ipse {te|te|vos|vos} absólvat per ministérium nostrum ab ómnibus peccátis {tuis|tuis|vestris|vestris}, quæcúmque cogitatióne, vel locutióne, atque operatióne negligénter {egísti|egísti|egístis|egístis}; atque a néxibus peccatórum '
             '{tuórum absolútum|tuórum absolútam|vestrórum absolútos|vestrórum absolútas} perdúcere dignétur ad regna cælórum: Qui vivit et regnat cum Deo Patre in unitáte ' + X('Spíritus sancti Deus, per ómnia sæcula sæculórum.', 'Spíritus Sancti Deus, per ómnia sǽcula sæculórum.'),
        E['ab'], X(171, 167)),
      amen(X(171, 167))])
    # 8. the blessing at the hour of death, where the book prints it
    part('mort', *blessing(a, L, X, dom, orem, amen, pg, pp, brev), **{'if': 'death=yes'})
    # 9. the end, without Communion or with it
    ex = lambda p: [orem(p), L('P', 'Exáudi nos, Dómine sancte, Pater omnípotens, ætérne Deus: et míttere dignéris sanctum Angelum tuum de cælis, qui custódiat, fóveat, prótegat, vísitet, atque deféndat omnes habitántes in hoc habitáculo. ' + PER_LA,
                              E['ex'], X(pp(165, 166), 161), ref=1), L('A', 'Amen.', 'Amen.', X(166, 161), ref=1)]
    e0, e1 = X(173, 169), X(173, 170)
    part('fin', 'Conclusion', [
      L('R', 'Expletis Orationibus, et dicta Absolutione, si tunc non est communicandus Infirmus, dicat Sacerdos:', E['end0'], e0, sh='Then the priest says:', shA='If the {sick friar|sick sister|sick friars|sick sisters} {is|is|are|are} not to receive Communion now, the priest says:')] + dom(e0, X(164, 161)) + ex(e0) + [
      L('R', 'Postmodum asperso Infirmo Aqua benedicta, relinquatur ibi Crux' + X(',', '') + ' et collocetur ita, quod Infirmus possit Crucifixum respicere. Et sic egredientibus Fratribus, Sacerdos et Ministri ad Sacristiam revertantur.', E['end1'], e1,
        sh='The {sick friar|sick sister|sick friars|sick sisters} {is|is|are|are} sprinkled with holy water. The cross is left there, placed so that {he|she|they|they} can look upon the crucifix. The community goes out, and the priest and the ministers return to the sacristy.')], enA='Conclusion, when Communion is not given now', **{'if': 'comm=no'})
    part('com', 'Holy Communion', [
      L('R', '¶ Si Infirmus communicandus fuerit, finitis Psalmis, interim dum Orationes dicuntur, exeat Sacerdos aliquis, cui Cantor innuerit, et cum duobus Ceroferariis et aliquibus Fratribus, uno ex eis deferente nolam, adferat Communionem.', E['co1'], e1,
        first='or', sh='While the following prayers are being said, another priest, at a sign from the Cantor, goes out with two candle-bearers and some {friars|sisters|friars|sisters}, one of them carrying a small bell, and brings Holy Communion.'),
      L('R', 'Et facta Absolutione prædicta' + X('', ',') + ' ille qui facit Unctionis Officium, proposita sibi Eucharistia, communicet Infirmum secundum modum supra, pag. ' + X('164.', '160') + ' notatum in Communione.', E['co2'] % X(164, 160), e1,
        sh=''),
      L('R', 'Sacerdos proponat Infirmo Eucharistiam, et quærat ab eo:', E['co3'], X(165, 161), ref=1, sh='The priest holds the Eucharist before the {sick friar|sick sister|sick friars|sick sisters}, and asks:',
        note='The book sends here to its rite of Communion of the sick. That rite begins with the asking of pardon and the Confiteor, already said above; the book does not say whether they are said again.'),
      L('T', 'Credis quod hic sit Christus Salvátor mundi?', E['co4'], X(165, 161), ref=1),
      L('R', 'Et responso ' + X('*Credo.*,', '*Credo,*') + ' porrigat ei Eucharistiam, dicens:', E['co5'], X(165, 161), ref=1, sh='The {sick friar|sick sister|sick friars|sick sisters} {answers|answers|answer|answer} *Credo.* The priest gives {him|her|them|them} the Eucharist, saying:'),
      L('F', 'Corpus Dómini nostri Jesu Christi custódiat te, et perdúcat ad vitam ætérnam. Amen.', E['co6'], X(165, 161), ref=1),
      L('R', 'Postea abluat digitos in vas ad hoc præparatum, eosque Purificatorio tergat, et det Infirmo ablutionem.', E['co7'], X(165, 161), ref=1, sh='He washes his fingers in the vessel made ready for this, dries them with a purificator, and gives the {sick friar|sick sister|sick friars|sick sisters} the water of the washing. Then he says:'),
      L('R', 'Quo facto, dicat:', E['co8'], e1, sh='')] + dom(e1, X(164, 161)) + ex(e1) + [
      L('R', 'Postmodum asperso Infirmo Aqua benedicta, egrediantur Fratres, ut supra.', E['co9'], X(174, 170), sh='The {sick friar|sick sister|sick friars|sick sisters} {is|is|are|are} sprinkled with holy water. The cross is left there, placed so that {he|she|they|they} can look upon the crucifix. The community goes out, and the priest and the ministers return to the sacristy.')], enA='Holy Communion, when it is given now', **{'if': 'comm=yes'})
    part('obit', 'If death comes before the end', [
      L('R', 'Si, antequam terminetur Officium Unctionis, Fratrem mori contigerit, statim cognita ejus morte, intermissis omnibus, incipiatur Commendatio Animæ, post obitum Fratris ' + X('*Subveníte.*,', '*Subveníte,*') + ' sicut infra, pag. ' + X('182.', '180.'),
        E['mort'] % X(182, 180), X(174, 170), sh='If the {sick friar|sick sister|sick friar|sick sister} dies before the Anointing is ended, everything is broken off as soon as the death is known, and the Commendation of the soul after death is begun: *Subveníte.*',
        note='The Commendation of the soul after death (p. %d) stands under Sacraments + Rites, Commendation of the dying.' % X(182, 180))])
    return Pp

def blessing(a, L, X, dom, orem, amen, pg, pp, brev):
    """The apostolic blessing at the hour of death, printed inside this rite (1913 pp. 171-173, 1930 pp. 167-169)."""
    p1, p2, p3 = X(171, 167), X(172, 168), X(173, 169)
    fam = '{Fámuli tui|Ancíllæ tuæ|Famulórum tuórum|Ancillárum tuárum}' if a else '{fámuli tui|ancíllæ tuæ|famulórum tuórum|ancillárum tuárum}'
    o = []
    if a:
        o += [L('H', 'Formula', 'The Formula', 171, x='full'),
              L('R', 'Benedictionis impertiendæ in articulo mortis constitutis, ab iis qui facultatem habent a Sede apostolica, præscripta a SS. D. N. Benedicto PP. XIV. in Constitutione 5. Aprilis 1747, quæ incipit: *Pia Mater.*',
                'of the Blessing to be given to those who are at the point of death, by those who have the faculty from the Apostolic See, prescribed by our most holy Lord Pope Benedict XIV in the Constitution of 5 April 1747 which begins *Pia Mater*.', 171,
                sh='This Blessing is given by a priest who has the faculty for it from the Apostolic See.'),
              L('R', 'Quæ formula (ex Brevi Apostolico *Quo univérsi.* Leonis Papæ XIII. sub die 7. Julii 1882.) retineri debet quoad omnes, etiam Regulares, Tertiarios.... atque etiam (ex Const. ejusdem *Ubi primum.* sub die 2. Octobris 1898.) quoad Confratres SS. Rosarii.',
                'This formula (by the Apostolic Brief *Quo universi* of Pope Leo XIII, of 7 July 1882) is to be kept for all, even Regulars, Tertiaries..., and also (by his Constitution *Ubi primum*, of 2 October 1898) for the members of the Confraternity of the most holy Rosary.', 171,
                sh='')]
    else:
        o += [L('H', 'Ritus Benedictionis Apostolicæ in articulo mortis', 'The Rite of the Apostolic Blessing at the Hour of Death', 167, x='full'),
              L('H2', 'a Benedicto XIV præscripta', 'prescribed by Benedict XIV', 167, x='full'),
              L('R', 'Sacerdos Infirmi cubiculum ingressus dicat', 'Let the priest, on entering the sick man’s room, say:', 167, sh='On entering the room, the priest says:'),
              L('V', 'Pax huic dómui.', E['pax'], 167), L('A', 'Et ómnibus habitántibus in ea.', E['pax2'], 167),
              L('R', 'Mox Infirmum et lectum ejus et cubiculum aspergat Aqua benedicta, dicens Ant.', 'Then let him sprinkle the sick man, his bed and the room with holy water, saying the antiphon:', 167, sh='He sprinkles the {sick friar|sick sister|sick friars|sick sisters}, {his|her|their|their} {bed|bed|beds|beds} and the room with holy water, saying:'),
              L('T', 'Aspérges me, Dómine, hyssópo, et mundábor: lavábis me, et super nivem dealbábor.', E['asp3'], 167, lab='Ant.'),
              L('R', 'Quod si ægrotus voluerit confiteri, audiat illum, et absolvat.', 'If the sick man wishes to confess, let him hear him and absolve him.', 167, sh='If the {sick friar|sick sister|sick friars|sick sisters} {wishes|wishes|wish|wish} to confess, the priest hears {him|her|them|them} and absolves {him|her|them|them}.'),
              L('R', 'Si confessionem non petat, excitet illum ad eliciendum actum contritionis; de hujus Benedictionis efficacia ac virtute, si tempus ferat, breviter admoneat; tum instruat atque hortetur ut morbi incommoda ac dolores in anteactæ vitæ expiationem '
                     'libenter perferat, Deoque sese paratum offerat ad ultro acceptandum quidquid ei placuerit, et mortem ipsam patienter obeundam in satisfactionem pœnarum, quas peccando promeruit.',
                'If he does not ask to confess, let him move him to make an act of contrition; let him, if there is time, tell him briefly of the efficacy and power of this Blessing; then let him teach and exhort him to bear willingly the troubles and pains of his sickness '
                'in expiation of his past life, and to offer himself to God, ready to accept freely whatever shall please him, and to undergo death itself with patience in satisfaction for the punishments which he has deserved by his sins.', 167,
                sh='If not, the priest moves {him|her|them|them} to make an act of contrition and, if there is time, tells {him|her|them|them} briefly of the power of this Blessing. He exhorts {him|her|them|them} to bear the pains of sickness willingly in expiation of {his|her|their|their} past life, and to accept whatever God pleases, even death itself, in satisfaction for {his|her|their|their} sins.'),
              L('R', 'Tum piis ipsum verbis consoletur, in spem erigens, fore ut ex divinæ munificentiæ largitate eam pœnarum remissionem, et vitam sit consecuturus æternam.',
                'Then let him comfort him with devout words, raising him to the hope that by the bounty of God’s generosity he will obtain that remission of punishment, and life everlasting.', 167, sh='Then he comforts {him|her|them|them} with devout words, and raises {him|her|them|them} to the hope of pardon and of eternal life.'),
              L('R', 'Quando hujusmodi Benedictio Apostolica pluribus simul Infirmis impertitur, omnia dicantur semel ut infra singulari tantum numero in pluralem immutato.',
                'When this Apostolic Blessing is given to several sick people together, let everything be said once, as below, only the singular number being changed into the plural.', 168, sh=''),
              L('R', 'Postea dicat:', 'Afterwards let him say:', 168, sh='Then he says:')]
    o += [L('V', 'Adjutórium nostrum in nómine Dómini.', E['adj'], p1 if a else 168), L('A', 'Qui fecit cælum et terram.', E['adj2'], p2),
          L('T', X('Ne reminiscáris Dómine delícta ', 'Ne reminiscáris, Dómine, delícta ') + fam + ', neque vindíctam sumas de peccátis {ejus|ejus|eórum|eárum}.', E['bant'], p2, lab='Ant.'),
          L('T', X('Kyrie eléison. Christe eléison. Kyrie eléison.', 'Kýrie, eléison. Christe, eléison. Kýrie, eléison.'), E['kyr'], p2),
          L('T', 'Pater noster.', 'Our Father.', p2),
          L('V', 'Et ne nos [+indúcas in tentatiónem].', E['ne'], p2, fill=pg(13)), L('A', 'Sed líbera nos a malo.', E['ne2'], 13, ref=1),
          L('V', X('{Salvum fac Servum tuum|Salvam fac Ancíllam tuam|Salvos fac Servos tuos|Salvas fac Ancíllas tuas}.', '{Salvum fac servum tuum|Salvam fac ancíllam tuam|Salvos fac servos tuos|Salvas fac ancíllas tuas}.'), E['v'][0][0], p2),
          L('A', 'Deus meus, {sperántem|sperántem|sperántes|sperántes} in te.', E['v'][0][1], p2),
          L('V', 'Dómine, exáudi oratiónem meam.', E['v'][4][0], p2), L('A', 'Et clamor meus ad te véniat.', E['v'][4][1], X(164, 159), ref=1)]
    d = dom(p2, X(164, 159))
    if not a: d[0]['fix'] = 'The book prints ℟. before “Dóminus vobíscum” here; it is the priest’s versicle (as on its p. 159).'
    o += d + [orem(p2),
          L('P', X('Clementíssime Deus, Pater misericordiárum, et Deus totíus consolatiónis, qui néminem vis períre in te credéntem atque sperántem, secúndum multitúdinem miseratiónum tuárum réspice propítius '
                   '{Fámulum tuum|Fámulam tuam|Fámulos tuos|Fámulas tuas} {N} {quem|quam|quos|quas} tibi vera Fides et Spes christiána comméndant. Vísita {eum|eam|eos|eas} in salutári tuo, et, per Unigéniti tui Passiónem et Mortem, ómnium {ei|ei|eis|eis} delictórum '
                   'suórum remissiónem et véniam cleménter indúlge, ut {ejus ánima|ejus ánima|eórum ánimæ|eárum ánimæ} in hora éxitus sui te Júdicem propitiátum {invéniat|invéniat|invéniant|invéniant}, et in Sánguine ejúsdem Fílii tui ab omni mácula '
                   '{ablúta|ablúta|ablútæ|ablútæ}, transíre ad vitam {mereátur|mereátur|mereántur|mereántur} perpétuam. Per eúmdem Christum Dóminum nostrum.',
                   'Clementíssime Deus, Pater misericordiárum, et Deus totíus consolatiónis, qui néminem vis períre in te credéntem, atque sperántem: secúndum multitúdinem miseratiónum tuárum réspice propítius '
                   '{fámulum tuum|fámulam tuam|fámulos tuos|fámulas tuas} {N}, {quem|quam|quos|quas} tibi vera fides, et spes christiána comméndant. Vísita {eum|eam|eos|eas} in salutári tuo, et per Unigéniti tui passiónem et mortem, ómnium {ei|ei|eis|eis} delictórum '
                   'suórum remissiónem et véniam cleménter indúlge: ut {ejus ánima|ejus ánima|eórum ánimæ|eárum ánimæ} in hora éxitus sui te júdicem propitiátum {invéniat|invéniat|invéniant|invéniant}, et in sánguine ejúsdem Fílii tui ab omni mácula '
                   '{ablúta|ablúta|ablútæ|ablútæ}, transíre ad vitam {mereátur|mereátur|mereántur|mereántur} perpétuam. Per eúmdem Christum Dóminum nostrum.'), E['bpr'], p2),
          amen(p2),
          L('R', '-', '-', p2, x='short', sh='One of those present says the Confiteor, and the priest the *Misereátur*:'),
          L('T', CONF, E['conf'], brev(*X(('31', 117), ('30', 108))), help=1, fold=FT, note='The book prints only “Confíteor” and “Misereátur”. The words are those said in the Anointing: the Confiteor from the Breviary, as one says it before the brethren; the Misereátur from the Processional, p. %s.' % X('164', '160')),
          L('T', MIS, E['mis'], X(pp(164, 165), 160), ref=1, fold=FT),
          L('R', 'Tum, dicto ab uno ex adstantibus ' + X('*Confíteor.*, Sacerdos dicat *Misereátur.* Deinde:', '*Confíteor,* Sacerdos dicat *Misereátur.* Deinde:'), E['bconf'], p2, sh='Then the priest says:'),
          L('F', X('Dóminus noster Jesus Christus Fílius', 'Dóminus noster Jesus Christus, Fílius') + ' Dei vivi, qui beáto Petro Apóstolo suo dedit potestátem ligándi atque solvéndi, per suam piíssimam misericórdiam recípiat confessiónem '
                 '{tuam, et restítuat tibi|tuam, et restítuat tibi|vestram, et restítuat vobis|vestram, et restítuat vobis} stolam primam, quam in Baptísmate {recepísti|recepísti|recepístis|recepístis}' + X('; ', ': ') + 'et ego, facultáte mihi ab Apostólica Sede tribúta, '
                 'Indulgéntiam plenáriam et remissiónem ómnium peccatórum {tibi|tibi|vobis|vobis} ' + X('concédo: In nómine Patris ✠, et Fílii, et Spíritus sancti. Amen.', 'concédo. In nómine Pa ✠ tris, et Fílii, et Spíritus Sancti. Amen.'),
            E['bdom'], X(172, pp(168, 169)), tm='whole,near'),
          L('F', 'Per sacrosáncta humánæ reparatiónis mystéria remíttat {tibi|tibi|vobis|vobis} omnípotens Deus omnes præséntis et futúræ vitæ pœnas, Paradísi portas apériat, et ad gáudia sempitérna perdúcat. Amen.', E['bsac'], X(pp(172, 173), 169), tm='whole,near'),
          L('F', X('Benedícat {te|te|vos|vos} omnípotens Deus, Pater ✠, et Fílius, et Spíritus sanctus. Amen.', 'Benedícat {te|te|vos|vos} omnípotens Deus, Pa ✠ ter, et Fílius, et Spíritus Sanctus. Amen.'), E['bben'], p3, tm='whole,near'),
          L('R', X('¶ Si Infirmus sit adeo morti proximus, ut neque confessionis generalis faciendæ, neque præmissarum precum recitandarum suppetat tempus, statim Sacerdos Benedictionem ei impertiatur, dicendo: *Dóminus noster Jesus Christus.*, ut supra.',
                   '¶ Si vero Infirmus sit adeo morti proximus, ut neque confessionis generalis faciendæ, neque præmissarum precum recitandarum suppetat tempus, statim Sacerdos benedictionem ei impertiatur, dicendo: *Dóminus noster,* ut supra.'),
            E['bsi'] % X(' Jesus Christ', ''), p3, tm='near', top=1, sh='There is no time for the Confiteor and the prayers. The priest gives the Blessing at once, saying:', shA='If the {sick friar|sick sister|sick friars|sick sisters} {is|is|are|are} so near death that there is no time for the Confiteor and the prayers, the priest gives the Blessing at once, beginning at *Dóminus noster,* as above.'),
          L('R', '¶ Et si mors proxime urgeat, dicat:', E['bmors'], p3, tm='very', sh='Death is very near. The priest says:', shA='If death presses very near, he says:')]
    if a:
        o += [L('F', 'Indulgéntiam plenáriam et remissiónem ómnium peccatórum {tibi|tibi|vobis|vobis} concédo. In nómine ✠ Patris, et Fílii, et Spíritus sancti. Amen.',
                'I grant {thee|thee|you|you} a plenary indulgence and the remission of all sins. In the name ✠ of the Father, and of the Son, and of the Holy Ghost. Amen.', 173, tm='very')]
    else:
        ego = 'I, by the faculty given to me by the Apostolic See, grant {thee|thee|you|you} a plenary indulgence and the remission of all sins%s. In the name of the Father ✠, and of the Son, and of the Holy Ghost. Amen.'
        o += [L('F', 'Ego, facultáte mihi ab Apostólica Sede tribúta, indulgéntiam plenáriam et remissiónem ómnium peccatórum {tibi|tibi|vobis|vobis} concédo. In nómine Pa ✠ tris, et Fílii, et Spíritus Sancti. Amen.', ego % '', 169, tm='very')] + [dict(l, tm='very', noall=1) for l in o if l['la'].startswith('Per sacrosáncta') or l['la'].startswith('Benedícat {te')] + [
              L('R', '*Per sacrosáncta,* etc. ut supra.', '*Through the most holy mysteries*, etc., as above.', 169, tm='', sh='Then *Per sacrosáncta,* as above;'),
              L('R', '*Benedícat te,* etc. ut supra.', '*May almighty God bless thee*, etc., as above.', 169, tm='', sh='and *Benedícat te,* as above.'),
              L('R', 'In casu vero necessitatis sufficit dicere:', 'But in a case of necessity it is enough to say:', 169, tm='need', sh='In necessity it is enough for the priest to say:'),
              L('F', 'Ego, facultáte mihi ab Apostólica Sede tribúta, Indulgéntiam plenáriam et remissiónem ómnium peccatórum {tibi|tibi|vobis|vobis} concédo, et benedíco {te|te|vos|vos}. In nómine Pa ✠ tris, et Fílii, et Spíritus Sancti. Amen.',
                ego % ', and I bless {thee|thee|you|you}', 169, tm='need')]
    return 'The Apostolic Blessing at the hour of death', o

RITE = dict(id='anointing', title=dict(la='De Sacramento Extremæ Unctionis', en='The Anointing of a Sick Friar'), sub='Extreme Unction, given in the convent: from the bell to the end, with every rubric.',
  who=dict(m='Friar', f='Sister'), several=1, name=1, sw=SW,
  whonote='The words that are said change as you choose. The rubrics in full keep the book’s words, for a friar. The forms of the anointings and of Communion are said over each one, and stay as they are printed.',
  sevnote='The book gives this rite for one sick person and says nothing of several (only the blessing of the hour of death has a rule for it, in the edition of 1930). The plural is the plain plural of the same words; it follows the rule of the Order’s Breviary for visiting the sick: “If there are several sick in the same room, the priest is to use the plural whenever they are mentioned” (1909, p. 236*; 1924, p. 202*).',
  editions={
   '1913': dict(label='1913', era='old', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Hyacinth Cormier, 1913', parts=sicut(True)),
   '1930': dict(label='1930', era='new', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Martin Stanislaus Gillet, 1930', parts=sicut(False))})
