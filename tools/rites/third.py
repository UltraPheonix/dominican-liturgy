# The Third Order, a child in the habit, and the absolution of the Tertiaries (read by tools/rites/build.py). 22 Dec 2026.
# Two books, each by itself: the Cæremoniale of 1869, Part III, article II, §§ VIII-IX (nn. 1812-1819), pp. 541-545, pdf = page + 27;
# and the Formularium benedictionum et absolutionum of 1913, pp. 74-98 and 131, pdf = (even page + 6) / 2 (double pages).
# The Latin was read on the page images. The marks and keys are those explained in anointing.py. More:
#   {Nr} the name in the Order; {Np} the priest's (dative); {Nm} his in whose place he acts (genitive); {Nx} {Ny} {Nl} the Master, the Prior or Prioress and the place of the fraternity (as they are typed)
#   act=hab / prof / both: the clothing, the profession, or some clothed and others professed together; give: the girdle or the scapular; pub: before the Master and the Prior, or privately; dele: the priest is a delegate
#   on=yes / no: the child is clothed, or lays the habit aside; tdo=many / one / papal: the absolution of Tertiaries together, of one in the confessional, the Papal Blessing
#   to: a place of this site where a blessing stands that the rubric asks for
# The Cæremoniale prints of most prayers the first words only, without accents. In cue() the rest is put to them in [+...], from the Formularium, the accents left out as on that page.
import re, unicodedata
from habit import VENI_EN, TE_EN, OUR
import penance


def f4(a, b, c, d): return '{%s|%s|%s|%s}' % (a, b, c, d)   # a brother | a sister | several brothers | several sisters
def n(one, many): return f4(one, one, many, many)
def g(m, f): return f4(m, f, m, f)
def F(p): return 'Formularium 1913, p. %d (pdf %d)' % (p, (p - p % 2 + 6) // 2) if isinstance(p, int) else 'Formularium 1913, pp. %d–%d (pdf %s)' % (p[0], p[1], '%d' % ((p[0] - p[0] % 2 + 6) // 2) if p[0] % 2 == 0 and p[1] == p[0] + 1 else '%d–%d' % ((p[0] - p[0] % 2 + 6) // 2, (p[1] - p[1] % 2 + 6) // 2))
def C(p): return 'Cæremoniale 1869, p. %d (pdf %d)' % (p, p + 27) if isinstance(p, int) else 'Cæremoniale 1869, pp. %d–%d (pdf %d–%d)' % (p[0], p[1], p[0] + 27, p[1] + 27)
def B(p): return 'Breviarium 1909, vol. 1, p. %d (pdf %d)' % (p, p + 86)
def L(k, la, en, s, **o):
    if 'If' in o: o['if'] = o.pop('If')
    return dict(dict(k=k, la=la, en=en, src=s), **o)
def am(s, **o): return L('A', 'Amen.', 'Amen.', s, **o)
def short(sh, s, **o): return L('R', '-', '-', s, x='short', sh=sh, **o)
def bare(s): return unicodedata.normalize('NFC', ''.join(c for c in unicodedata.normalize('NFD', s) if c != '\u0301'))
def cue(words, whole):   # the words the Cæremoniale prints, and the rest from the Formularium
    w, t = words, bare(whole); a = re.sub(r'[^a-zæœ]', '', bare(w).lower()); i = 0; k = ''
    while k != a: k += re.sub(r'[^a-zæœ]', '', t[i].lower()); i += 1; assert a.startswith(k), (words, whole[:80])
    m = re.match(r'[^\w\s✠{]*', t[i:]).group(0)
    i += len(m); w += m if w[-1].isalpha() else ''   # (the stop that follows in the Formularium)
    rest = t[i:].strip(); return w + (' [+' + rest + ']' if rest else '')


ADJ = ('Adjutórium nostrum in nómine Dómini.', 'Our help is in the name of the Lord.', 'Qui fecit cælum et terram.', 'Who made heaven and earth.')
EXA = ('Dómine exáudi oratiónem meam.', 'O Lord, hear my prayer.', 'Et clamor meus ad te véniat.', 'And let my cry come unto thee.')
DOM = ('Dóminus vobíscum.', 'The Lord be with you.', 'Et cum spíritu tuo.', 'And with thy spirit.')
OST = ('Osténde nobis Dómine misericórdiam tuam.', 'Show us, O Lord, thy mercy.', 'Et salutáre tuum da nobis.', 'And grant us thy salvation.')
EMI = ('Emítte Spíritum tuum, et creabúntur.', 'Send forth thy Spirit, and they shall be created.', 'Et renovábis fáciem terræ.', 'And thou shalt renew the face of the earth.')
ORA = ('Ora pro nobis beáte Pater Domínice.', 'Pray for us, blessed Father Dominic.', 'Ut digni efficiámur promissiónibus Christi.', 'That we may be made worthy of the promises of Christ.')
LAE = ('Lætámini in Dómino, et exsultáte justi.', 'Be glad in the Lord, and rejoice, ye just.', 'Et gloriámini omnes recti corde.', 'And glory, all ye right of heart.')
BEN = ('Benedicámus Patrem, et Fílium, cum Sancto Spíritu.', 'Let us bless the Father, and the Son, with the Holy Ghost.', 'Laudémus, et superexaltémus eum in sæcula.', 'Let us praise him, and exalt him above all for ever.')
def vr(x, s, **o): return [L('V', x[0], x[1], s, **o), L('A', x[2], x[3], s, **o)]
def vrc(x, v, a, s, **o): return [L('V', cue(v, x[0]), x[1], s, **o), L('A', cue(a, x[2]), x[3], s, **o)]   # as the Cæremoniale shortens them
def ore(s, **o): return L('O', 'Orémus.', 'Let us pray.', s, **o)
def orc(s, **o): return L('O', 'Oremus.', 'Let us pray.', s, **o)

# ---------------------------------------------------------------- the hymn and the Te Deum, as the Formularium prints them (pp. 76-77, 82-84)
VENI = ['Veni, Creátor Spíritus, / Mentes tuórum vísita: / Imple supérna grátia / Quæ tu creásti péctora.', 'Qui Paráclitus díceris, / Donum Dei altíssimi, / Fons vivus, ignis, cáritas, / Et spiritális únctio.',
        'Tu septifórmis múnere, / Dextræ Dei tu dígitus, / Tu rite promíssum Patris, / Sermóne ditans gúttura.', 'Accénde lumen sénsibus, / Infúnde amórem córdibus, / Infírma nostri córporis / Virtúte firmans pérpeti.',
        'Hostem repéllas lóngius, / Pacémque dones prótinus: / Ductóre sic te prævio, / Vitémus omne nóxium.', 'Per te sciámus da Patrem, / Noscámus atque Fílium, / Te utriúsque Spíritum / Credámus omni témpore.',
        'Sit laus Patri cum Fílio, / Sancto simul Paráclito: / Nobísque mittat Fílius / Charísma Sancti Spíritus. Amen.']
VENIP = [76, 76, 77, 77, 77, 77, 77]
TD = ['Te Deum laudámus: ⁎ te Dóminum confitémur.', 'Te ætérnum Patrem ⁎ omnis terra venerátur.', 'Tibi omnes Angeli, ⁎ tibi cæli et univérsæ potestátes:', 'Tibi Chérubim et Séraphim ⁎ incessábili voce proclámant:', 'Sanctus, Sanctus, Sanctus ⁎ Dóminus Deus Sábaoth.',
      'Pleni sunt cæli et terra ⁎ majestátis glóriæ tuæ.', 'Te gloriósus ⁎ Apostolórum chorus,', 'Te Prophetárum ⁎ laudábilis númerus,', 'Te Mártyrum candidátus ⁎ laudat exércitus.', 'Te per orbem terrárum ⁎ sancta confitétur Ecclésia,',
      'Patrem ⁎ imménsæ majestátis:', 'Venerándum tuum verum ⁎ et únicum Fílium:', 'Sanctum quoque ⁎ Paráclitum Spíritum.', 'Tu Rex glóriæ ⁎ Christe.', 'Tu Patris ⁎ sempitérnus es Fílius.', 'Tu, ad liberándum susceptúrus hóminem, ⁎ non horruísti Vírginis úterum.',
      'Tu, devícto mortis acúleo, ⁎ aperuísti credéntibus regna cælórum.', 'Tu ad déxteram Dei sedes ⁎ in glória Patris.', 'Judex créderis ⁎ esse ventúrus.', 'Te ergo quæsumus, tuis fámulis súbveni, ⁎ quos pretióso Sánguine redemísti.', 'Ætérna fac cum Sanctis tuis ⁎ in glória numerári.',
      'Salvum fac pópulum tuum Dómine, ⁎ et bénedic hereditáti tuæ.', 'Et rege eos, ⁎ et extólle illos usque in ætérnum.', 'Per síngulos dies ⁎ benedícimus te.', 'Et laudámus nomen tuum in sæculum, ⁎ et in sæculum sæculi.', 'Dignáre Dómine die isto ⁎ sine peccáto nos custodíre.',
      'Miserére nostri Dómine, ⁎ miserére nostri.', 'Fiat misericórdia tua Dómine super nos, ⁎ quemádmodum sperávimus in te.', 'In te Dómine sperávi, ⁎ non confúndar in ætérnum.']
TDP = [82] * 4 + [83] * 20 + [84] * 5
def veni(**o): return [L('T', a, b, F(p), hy=1, **o) for a, b, p in zip(VENI, VENI_EN, VENIP)]
def tedeum(**o): return [L('T', a, b, F(p), fold='Te Deum', ve=1, **(o if i else dict(o, fix='The Formularium prints “confitemur” here without its accent.'))) for i, (a, b, p) in enumerate(zip(TD, TE_EN, TDP))]
KYR = 'Kyrie eléison. Christe eléison. Kyrie eléison.'
PAT = ('Pater noster, [+qui es in cælis, sanctificétur nomen tuum. Advéniat regnum tuum. Fiat volúntas tua, sicut in cælo et in terra. Panem nostrum quotidiánum da nobis hódie. Et dimítte nobis débita nostra, sicut et nos dimíttimus debitóribus nostris. '
       'Et ne nos indúcas in tentatiónem. Sed líbera nos a malo. Amen.]')
GLO = ('Glória Patri, [+et Fílio, et Spirítui sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]', 'Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, is now, and ever shall be, world without end. Amen.')
PS112 = [('Laudáte púeri Dóminum, ⁎ laudáte nomen Dómini.', 'Praise the Lord, ye children: ⁎ praise ye the name of the Lord.'), ('Sit nomen Dómini benedíctum, ⁎ ex hoc nunc et usque in sæculum.', 'Blessed be the name of the Lord, ⁎ from henceforth now and for ever.'),
         ('A solis ortu usque ad occásum, ⁎ laudábile nomen Dómini.', 'From the rising of the sun unto the going down of the same, ⁎ the name of the Lord is worthy of praise.'), ('Excélsus super omnes gentes Dóminus, ⁎ et super cælos glória ejus.', 'The Lord is high above all nations; ⁎ and his glory above the heavens.'),
         ('Quis sicut Dóminus Deus noster, qui in altis hábitat, ⁎ et humília réspicit in cælo et in terra?', 'Who is as the Lord our God, who dwelleth on high: ⁎ and looketh down on the low things in heaven and in earth?'), ('Súscitans a terra ínopem, ⁎ et de stércore érigens páuperem:', 'Raising up the needy from the earth, ⁎ and lifting up the poor out of the dunghill:'),
         ('Ut cóllocet eum cum princípibus, ⁎ cum princípibus pópuli sui.', 'That he may place him with princes, ⁎ with the princes of his people.'), ('Qui habitáre facit stérilem in domo, ⁎ matrem filiórum lætántem.', 'Who maketh a barren woman to dwell in a house, ⁎ the joyful mother of children.')]
PS116 = [('Laudáte Dóminum omnes gentes: ⁎ laudáte eum omnes pópuli:', 'O Praise the Lord, all ye nations: ⁎ praise him, all ye people.'), ('Quóniam confirmáta est super nos misericórdia ejus: ⁎ et véritas Dómini manet in ætérnum.', 'For his mercy is confirmed upon us: ⁎ and the truth of the Lord remaineth for ever.')]

# ================================================================ THE THIRD ORDER
SW = [dict(id='act', vals=[['hab', ''], ['prof', ''], ['both', '']]), dict(id='give', vals=[['scap', ''], ['cinct', '']]), dict(id='pub', vals=[['yes', ''], ['no', '']]), dict(id='dele', vals=[['no', ''], ['yes', '']])]
HAB, PROF = {'If': 'act=hab,both'}, {'If': 'act=prof,both'}
FS, FM = f4('servant', 'handmaid', 'servants', 'handmaids'), f4('him', 'her', 'them', 'them')
HE, HIS = f4('he', 'she', 'they', 'they'), f4('his', 'her', 'their', 'their')
# the prayers: name -> (Latin of 1913, English)
P = {
 'teg': ('Dómine Jesu Christe, qui tégimen nostræ mortalitátis indúere dignátus es: obsecrámus imménsæ largitátis tuæ abundántiam, ut hoc genus vestimentórum, quod sancti Patres ad innocéntiæ et humilitátis indícium ferre sanxérunt, ita bene ✠ dícere dignéris, ut '
         + f4('qui hoc usus fúerit te indúere mereátur', 'quæ hoc usa fúerit te indúere mereátur', 'qui hoc usi fúerint te indúere mereántur', 'quæ hoc usæ fúerint te indúere mereántur') + ' Christum Dóminum nostrum.',
         'O Lord Jesus Christ, who didst deign to put on the clothing of our mortality: we beseech the abundance of thy boundless bounty that thou wouldst deign so to bless ✠ this kind of garment, which the holy Fathers ordained to be worn as a sign of innocence and humility, that '
         + f4('he who shall use it', 'she who shall use it', 'they who shall use it', 'they who shall use it') + ' may be worthy to put on thee, Christ our Lord.'),
 'asp1': ('Aspérgat étiam te Dóminus, nostris jam nunc véstibus ' + g('induéndum', 'induéndam') + ' hyssópo, et mundéris: quátenus ' + g('mundátus et super nivem in mente dealbátus', 'mundáta et super nivem in mente dealbáta')
          + ', sic nostra forínsecus gérere váleas induménta, ut bonórum tuórum óperum exémplo, fias ómnibus quibúscum conversáberis odor vitæ in vitam: ne forte per mala ópera tua blasphemétur verbum Dei, et vituperétur ministérium nostrum.',
          'May the Lord sprinkle thee also with hyssop, who art now to be clothed in our garments, and mayest thou be cleansed: that, cleansed, and in mind made whiter than snow, thou mayest so wear our garments outwardly, that by the example of thy good works '
          'thou mayest be to all with whom thou shalt live the odour of life unto life: lest perchance through thy evil works the word of God be blasphemed, and our ministry be blamed.'),
 'aspm': ('Aspérgat étiam vos Dóminus nostris jam nunc véstibus ' + g('induéndos', 'induéndas') + ' hyssópo, et mundémini: quátenus ' + g('mundáti et super nivem in méntibus dealbáti', 'mundátæ et super nivem in méntibus dealbátæ')
          + ', sic nostra forínsecus gérere valeátis induménta, ut bonórum vestrórum óperum exémplo fiátis ómnibus quibúscum conversabímini odor vitæ in vitam: ne forte per mala ópera vestra blasphemétur verbum Dei, et vituperétur ministérium nostrum.',
          'May the Lord sprinkle you also with hyssop, who are now to be clothed in our garments, and may you be cleansed: that, cleansed, and in mind made whiter than snow, you may so wear our garments outwardly, that by the example of your good works '
          'you may be to all with whom you shall live the odour of life unto life: lest perchance through your evil works the word of God be blasphemed, and our ministry be blamed.'),
 'cor': ('Deus, qui corda fidélium Sancti Spíritus illustratióne docuísti: da nobis in eódem Spíritu recta sápere, et de ejus semper consolatióne gaudére.',
         'O God, who hast taught the hearts of the faithful by the light of the Holy Ghost: grant us in the same Spirit to relish what is right, and ever to rejoice in his consolation.'),
 'h1': ('Concéde, quæsumus omnípotens Deus: ut ' + f4('fámulus tuus, qui', 'fámula tua, quæ', 'fámuli tui qui', 'fámulæ tuæ quæ') + ' peccatórum suórum póndere ' + n('prémitur', 'premúntur') + ', his ' + f4('indútus', 'indúta', 'indúti', 'indútæ')
        + ' pœniténtiæ vestiméntis, beáti Domínici Confessóris tui Patris nostri patrocínio ' + n('sublevétur', 'sublevéntur') + '.',
        'Grant, we beseech thee, almighty God: that thy ' + FS + ', bowed down by the weight of ' + HIS + ' sins, clothed in these garments of penance, may be raised up by the patronage of blessed Dominic, thy Confessor, our Father.'),
 'h2': ('Concéde, quæsumus omnípotens Deus: ut ad meliórem vitam Sanctórum Ordinis nostri exémpla ' + f4('hunc fámulum tuum', 'hanc fámulam tuam', 'hos fámulos tuos', 'has fámulas tuas') + ' succúrrant et próvocent: quátenus quorum sacram pœniténtiæ vestem gérere '
        + n('cupit', 'cúpiunt') + ', étiam virtútum actiónes ' + n('imitétur', 'imiténtur') + '.',
        'Grant, we beseech thee, almighty God: that the examples of the Saints of our Order may help and stir up ' + f4('this thy servant', 'this thy handmaid', 'these thy servants', 'these thy handmaids') + ' to a better life: so that ' + HE + ' may also imitate the deeds of virtue of those whose holy garment of penance '
        + f4('he desires', 'she desires', 'they desire', 'they desire') + ' to wear.'),
 'p1': ('Concéde, quæsumus omnípotens Deus: ut ' + f4('fámulus tuus, qui', 'fámula tua, quæ', 'fámuli tui, qui', 'fámulæ tuæ, quæ') + ' peccatórum suórum póndere ' + n('prémitur', 'premúntur') + ', hanc pœniténtiæ Régulam ' + f4('professúrus', 'professúra', 'professúri', 'professúræ')
        + ' beáti Domínici Confessóris tui Patris nostri patrocínio ' + n('sublevétur', 'sublevéntur') + '.',
        'Grant, we beseech thee, almighty God: that thy ' + FS + ', bowed down by the weight of ' + HIS + ' sins, and about to profess this Rule of penance, may be raised up by the patronage of blessed Dominic, thy Confessor, our Father.'),
 'p2': ('Concéde, quæsumus omnípotens Deus: ut ad meliórem vitam Sanctórum Ordinis nostri exémpla ' + f4('hunc fámulum tuum', 'hanc fámulam tuam', 'hos fámulos tuos', 'has fámulas tuas') + ' succúrrant et próvocent: quátenus pœniténtiæ Régulam, quam '
        + f4('professúrus est', 'professúra est', 'professúri sunt', 'professúræ sunt') + ' ' + n('váleat', 'váleant') + ' eórum méritis et intercessiónibus adimplére.',
        'Grant, we beseech thee, almighty God: that the examples of the Saints of our Order may help and stir up ' + f4('this thy servant', 'this thy handmaid', 'these thy servants', 'these thy handmaids') + ' to a better life: so that by their merits and intercession ' + HE + ' may be able to fulfil the Rule of penance which '
        + f4('he is', 'she is', 'they are', 'they are') + ' about to profess.'),
 'pra': ('Præténde Dómine ' + f4('fámulo tuo', 'fámulæ tuæ', 'fámulis tuis', 'famulábus tuis') + ' déxteram cæléstis auxílii: ut te toto corde ' + n('perquírat', 'perquírant') + ', et quæ digne ' + n('póstulat assequátur', 'póstulant assequántur') + '. Per Christum',
         'Stretch forth, O Lord, over thy ' + FS + ' the right hand of thy heavenly help: that ' + HE + ' may seek thee with ' + HIS + ' whole heart, and obtain what ' + f4('he worthily asketh', 'she worthily asketh', 'they worthily ask', 'they worthily ask') + '. Through Christ our Lord. Amen.'),
 'cin': ('Præcíngat te Dóminus zona justítiæ, et cíngulo puritátis, quo váleas multiplicitátes hujus sæculi in uníus Dei amórem collígere, et sub jugo ratiónis, et divínæ voluntátis império vinctos, rebélles afféctus súbditos continére.',
         'May the Lord gird thee with the belt of justice, and with the girdle of purity, that by it thou mayest be able to gather the manifold things of this world into the love of the one God, and to hold thy rebellious affections in subjection, bound under the yoke of reason and the rule of the divine will.'),
 'mis': ('Deus, cujus misericórdiæ non est númerus, et bonitátis infinítus est thesáurus: tuæ piíssimæ majestáti pro collátis pœniténtiæ donis ' + f4('fámulo tuo', 'fámulæ tuæ', 'fámulis tuis', 'famulábus tuis') + ' grátias ágimus, tuam semper cleméntiam exorántes, '
         'ut qui peténtibus postuláta concédis, ' + f4('eúmdem fámulum tuum', 'eámdem fámulam tuam', 'eósdem fámulos tuos', 'eásdem fámulas tuas') + ' non déserens, ad majóra obséquia tibi deferénda dispónas.',
         'O God, whose mercy is without number, and the treasure of whose goodness is infinite: we give thanks to thy most gracious majesty for the gifts of penance bestowed upon thy ' + FS + ', ever beseeching thy clemency, that thou who grantest to those who ask the things they entreat, '
         'mayest not forsake ' + f4('this same thy servant', 'this same thy handmaid', 'these same thy servants', 'these same thy handmaids') + ', but dispose ' + FM + ' to offer thee greater service.'),
 'con': ('Deus, qui ' + f4('fámulum tuum', 'fámulam tuam', 'fámulos tuos', 'fámulas tuas') + ' a sæculi vanitáte ' + f4('convérsum', 'convérsam', 'convérsos', 'convérsas') + ' ad bravíum supérnæ vocatiónis accéndis: grátiam ' + n('ei', 'eis') + ' qua in te ' + n('persevéret', 'persevérent')
         + ' infúnde: ut intercedénte beáto Domínico Patre nostro, cujus hodiérna die pœniténtiæ Régulam animóse ' + f4('ampléxus est', 'ampléxa est', 'ampléxi sunt', 'ampléxæ sunt') + ', sic ejúsdem '
         + f4('assíduus fiat æmulátor', 'assídua fiat æmulátrix', 'assídui fiant æmulatóres', 'assíduæ fiant æmulatríces') + ', ut quod te donánte nunc ' + n('incépit', 'incepérunt') + ', te eódem auxiliánte júgiter in sequéntibus ' + n('váleat', 'váleant') + ' adimplére.',
         'O God, who dost kindle thy ' + FS + ', turned from the vanity of the world, towards the prize of the supernal vocation: pour into ' + FM + ' the grace by which ' + HE + ' may persevere in thee: that, by the intercession of blessed Dominic our Father, whose Rule of penance ' + HE + ' ' + n('has', 'have')
         + ' this day bravely embraced, ' + HE + ' may become so constant ' + n('a follower', 'followers') + ' of him, that what by thy gift ' + HE + ' ' + n('has', 'have') + ' now begun, ' + HE + ' may be able with thy help ever to fulfil in the time to come.'),
 'ind': ('Dómine Jesu Christe, qui pro salúte nostra humánam natúram suscípiens, te vestiménto carnis indúere dignátus es: infúnde, quæsumus, benedictiónem tuam sanctam in ' + f4('hunc fámulum tuum, quem', 'hanc fámulam tuam, quam', 'hos fámulos tuos, quos', 'has fámulas tuas, quas')
         + ' induméntis pœniténtiæ vestívimus, ut tirocíniis ejúsdem pœnitentiális Régulæ felíciter explétis, te promovénte, in mensúram ætátis plenitúdinis tuæ ' + n('gaudens occúrrat', 'gaudéntes occúrrant') + '. Qui vivis et regnas per ómnia sæcula sæculórum.',
         'O Lord Jesus Christ, who, taking our human nature for our salvation, didst deign to clothe thyself with the garment of flesh: pour, we beseech thee, thy holy blessing upon ' + f4('this thy servant, whom', 'this thy handmaid, whom', 'these thy servants, whom', 'these thy handmaids, whom')
         + ' we have clothed with the garments of penance, that, the novitiate of this same penitential Rule being happily fulfilled, ' + HE + ' may, as thou leadest ' + FM + ' forward, meet thee rejoicing unto the measure of the age of thy fulness. Who livest and reignest for ever and ever.'),
 'odo': ('Odórem suavitátis sacrifícii cordis cum gratiárum actiónibus súscipe, quæsumus Dómine: et præsta, ut ' + f4('quem', 'quam', 'quos', 'quas') + ' per annum exaudíre et ' + n('incólumem', 'incólumes') + ' serváre dignátus es, ab omni in pósterum ánimæ et córporis adversitáte '
         + n('custódias, ut', 'custódias: ut') + ' in tuo servítio ' + n('persevérans', 'perseverántes') + ', in tuo amóre ' + n('concréscat', 'concréscant') + '.',
         'Receive, we beseech thee, O Lord, the odour of sweetness of the sacrifice of the heart, with thanksgiving: and grant that, as thou hast deigned through a year to hear ' + FM + ' and to keep ' + FM + ' safe, thou mayest guard ' + FM + ' henceforth from every adversity of soul and body; that, persevering in thy service, '
         + HE + ' may grow in thy love.'),
 'ren': ('Deus, qui renuntiántibus sæculo mansiónes paras in cælo: diláta ' + f4('cor fámuli tui', 'cor fámulæ tuæ', 'corda famulórum tuórum', 'corda famulárum tuárum') + ' cæléstibus bonis: ut intercedénte beáto Domínico Patre nostro, sic concórdet vita '
         + f4('illíus', 'illíus', 'illórum', 'illárum') + ' cum Pœniténtiæ nómine, ut proféssio ' + f4('illíus', 'illíus', 'illórum', 'illárum') + ' semper sentiátur in ópere. Per Christum Dóminum nostrum.',
         'O God, who for those who renounce the world preparest mansions in heaven: enlarge the ' + f4('heart of thy servant', 'heart of thy handmaid', 'hearts of thy servants', 'hearts of thy handmaids') + ' with heavenly goods: that, by the intercession of blessed Dominic our Father, ' + f4('his life', 'her life', 'their life', 'their life')
         + ' may so agree with the name of Penance, that ' + HIS + ' profession may ever be felt in ' + HIS + ' works. Through Christ our Lord.'),
 'bdo': ('Benedíctio Dei omnipoténtis Patris, et Fílii, et Spíritus Sancti descéndat super ' + n('te', 'vos') + ', et máneat semper.', 'May the blessing of almighty God, the Father, and the Son, and the Holy Ghost, descend upon ' + n('thee', 'you') + ', and remain for ever.'),
}
SAL = (f4('Salvum fac servum tuum.', 'Salvam fac ancíllam tuam.', 'Salvos fac servos tuos.', 'Salvas fac ancíllas tuas.'), 'Save thy ' + FS + '.', 'Deus meus, ' + n('sperántem', 'sperántes') + ' in te.', f4('That trusteth', 'That trusteth', 'That trust', 'That trust') + ' in thee, O my God.')
EST = ('Esto ' + n('ei', 'eis') + ' Dómine turris fortitúdinis.', 'Be to ' + FM + ', O Lord, a tower of strength.', 'A fácie inimíci.', 'Against the face of the enemy.')
WHO = f4('The one to be received', 'The one to be received', 'Those to be received', 'Those to be received')
KISS = f4('The priest gives him the kiss of peace.', 'The priest gives her the lower end of his stole, or of his scapular, to kiss.', 'The priest gives each the kiss of peace.', 'The priest gives each the lower end of his stole, or of his scapular, to kiss.')
QUID = [L('T', 'Quid petis?', 'What dost thou ask?', None), L('T', 'Misericórdiam Dei et vestram.', 'The mercy of God, and yours.', None)]
QUIDNOTE = 'The book prints this question for one only, and gives no other form for several.'


def third13():
    pet = [
      L('R', 'Quando extra Fratrum aut Sororum congregationem, fit receptio sive ad habitum sive ad professionem Tertii Ordinis B. P. Dominici, omissis pluribus quæ in ejusdem Tertii Ordinis *Manualibus libris* notantur, potest brevior hæc forma servari.',
        'When a reception, whether to the habit or to profession in the Third Order of our blessed Father Dominic, takes place outside the assembly of the Brothers or Sisters, this shorter form may be kept, leaving out many things which are noted in the *Manuals* of the same Third Order.',
        F(74), sh='This shorter form may be used when the clothing or the profession takes place outside the assembly of the Brothers or Sisters. It leaves out many things that stand in the Manuals of the Third Order.'),
      L('R', 'Facultatem habens qui recipit, sive a Rmo P. Magistro Generali, sive ab A. R. P. Provinciali, induat cappam Ordinis et stolam accedatque ad altare cum Ministro deferente cereum et aquam benedictam. Tunc accendantur duo cerei altaris, et habitus benedicendus ponatur ad cornu Epistolæ.',
        'Let the one who receives, having faculty either from the most Reverend Father Master General or from the very Reverend Father Provincial, put on the cappa of the Order and a stole, and go to the altar with the minister, who carries a candle and holy water. Then let the two candles of the altar be lighted, and the habit to be blessed be laid at the Epistle side.',
        F(74), sh='The priest, who has faculty from the Master General or the Provincial, puts on the cappa of the Order and a stole. He goes to the altar with the server, who carries a candle and holy water. The two altar candles are lighted[[act=hab,both|, and the habit to be blessed is laid at the Epistle side]].'),
      L('R', 'Genuflexo qui recipiendus est ad habitum aut professionem, Sacerdos dicat, (si vult, in vulgari lingua):', 'When the one who is to be received to the habit or to profession has knelt, let the priest say (in the common tongue, if he wishes):', F(74),
        sh=WHO + ' ' + n('kneels', 'kneel') + '. The priest says, in the common tongue if he wishes:'),
      dict(QUID[0], src=F(74), **{'if': 'num=one'}), dict(QUID[0], src=F(74), note=QUIDNOTE, **{'if': 'num=more'}),
      L('R', 'Illo autem respondente,', 'When he answers,', F(74), sh=n('Answer:', 'Each answers:')),
      dict(QUID[1], src=F(74)),
      L('R', 'Sacerdos, si vult, recipiendum pie exhortatur: quo facto, benedicit habitum prout sequitur. (Si vero fiat professio, omissa benedictione habitus, immediate dicatur Hymnus *Veni Creátor.*, ut pag. 76.)',
        'the priest, if he wishes, devoutly exhorts the one to be received: and when this has been done, he blesses the habit, as follows. (But if it is a profession, let the blessing of the habit be left out, and the hymn *Come, Creator* be said at once, as on p. 76.)', (F((74, 75))),
        sh='If he wishes, the priest gives a devout exhortation.[[act=prof| For a profession the blessing of the habit is left out, and the hymn follows at once.]]'),
    ]
    ben = [short('He blesses the habit:', F(75), **HAB)] + vr(OST, F(75), **HAB) + vr(DOM, F(75), **HAB) + [
      ore(F(75), **HAB), L('P', P['teg'][0], P['teg'][1], F(75), **HAB), am(F(75), **HAB),
      L('R', 'Aspergatur habitus aqua benedicta; aspergatur etiam recipiendus, vel aspergantur recipiendi a Sacerdote dicente:', 'Let the habit be sprinkled with holy water; let the one to be received, or those to be received, be sprinkled also by the priest, who says:', F(75),
        sh='He sprinkles the habit with holy water, and then ' + f4('the one to be received', 'the one to be received', 'those to be received', 'those to be received') + ', saying:', **HAB),
      L('P', P['asp1'][0], P['asp1'][1], F((75, 76)), If='act=hab,both&num=one'), L('P', P['aspm'][0], P['aspm'][1], F((75, 76)), If='act=hab,both&num=more'), am(F(76), **HAB),
    ]
    hym = [
      L('R', 'Tunc, ubi usus fuerit, detur recipiendo cereus accensus seu recipiendis dentur cerei accensi. Sacerdos autem versus ad altare dicat cum adstantibus, flexis genibus ad primam stropham, Hymnum seq.',
        'Then, where it is the custom, let a lighted candle be given to the one to be received, or lighted candles to those to be received. And let the priest, turned to the altar, say with those present the following hymn, kneeling at the first strophe.', F(76),
        sh='Where it is the custom, a lighted candle is given to ' + n('the one to be received', 'each') + '. The priest turns to the altar and says the hymn with those present. All kneel at the first strophe.'),
    ] + veni() + [
      L('T', KYR, 'Lord, have mercy. Christ, have mercy. Lord, have mercy.', F(77)), L('T', PAT, OUR, F(77), note='The book prints only “Pater noster... Et ne nos...”. The words are written out here.'),
      L('V', 'Et ne nos [+indúcas in tentatiónem.]', 'And lead us not into temptation.', F(77)), L('A', 'Sed líbera nos a malo.', 'But deliver us from evil.', F(116), ref=1),
    ] + vr(EMI, F(77)) + [L('V', ORA[0], ORA[1], F(77)), L('A', 'Ut digni efficiámur [+promissiónibus Christi.]', ORA[3], F(77))] + vr(LAE, F(77)) + vr(SAL, F((77, 78))) + vr(DOM, F(78))
    ora = [
      ore(F(78)), L('P', P['cor'][0], P['cor'][1], F(78)),
      L('R', 'Duæ sequentes Orationes dicuntur in receptione ad habitum. Ad professionem vero dicantur duæ Orationes infra suo loco notandæ.', 'The two prayers which follow are said at the reception to the habit. But at a profession let the two prayers be said which are to be noted below in their place.', F(78), sh=''),
      L('R', 'Si autem plures personæ, aliæ ad habitum, aliæ ad professionem simul recipiantur, post Orationes, quæ susceptionis habitus propriæ sunt, dicuntur illæ, quæ professionis propriæ sunt. Idem observetur post Hymnum *Te Deum.*',
        'But if several persons are received together, some to the habit and others to profession, then after the prayers which belong to the taking of the habit those are said which belong to profession. Let the same be kept after the hymn *We praise thee, O God*.', F(78),
        sh='[[act=both|Some are clothed and others make profession together: the prayers for the clothing come first, and after them those for the profession.]]'),
      L('R', 'In receptione ad habitum.', 'At the reception to the habit.', F(78), sh='[[act=both|For the clothing:]]', **HAB), ore(F(78), **HAB),
      L('P', P['h1'][0], P['h1'][1], F((78, 79)), **HAB), L('P', P['h2'][0], P['h2'][1], F(79), **HAB),
      L('R', 'Ad professionem.', 'At a profession.', F(79), sh='[[act=both|For the profession:]]', **PROF),
      L('P', P['p1'][0], P['p1'][1], F((79, 80)), **PROF), L('P', P['p2'][0], P['p2'][1], F(80), **PROF),
      L('R', 'Tam in receptione ad habitum quam in receptione ad professionem additur hæc Oratio:', 'Both at the reception to the habit and at the reception to profession this prayer is added:', F(80), sh='[[act=both|And for all:]]'),
      L('P', P['pra'][0] + ' [+Dóminum nostrum. Amen.]', P['pra'][1], F((80, 81))),
    ]
    ves = [
      L('R', 'In receptione ad habitum. Dicta Oratione *Præténde.*, Sacerdos cingit novitium, vel scapulare ei imponit.', 'At the reception to the habit. When the prayer *Stretch forth* has been said, the priest girds the novice, or puts the scapular on him.', F(81), sh=f4('The priest girds the novice, or puts the scapular on him.', 'The priest girds the novice, or puts the scapular on her.', 'The priest girds each novice, or puts the scapular on each.', 'The priest girds each novice, or puts the scapular on each.'), **HAB),
      L('R', 'Dum eum cingit, dicit:', 'While he girds him, he says:', F(81), sh=f4('While he girds him he says:', 'While he girds her he says:', 'While he girds each he says:', 'While he girds each he says:'), If='act=hab,both&give=cinct'),
      L('P', P['cin'][0], P['cin'][1], F(81), If='act=hab,both&give=cinct'), am(F(81), If='act=hab,both&give=cinct'),
      L('R', 'Dum scapulare ei imponit, dicit:', 'While he puts the scapular on him, he says:', F(81), sh=f4('While he puts the scapular on him he says:', 'While he puts the scapular on her he says:', 'While he puts the scapular on each he says:', 'While he puts the scapular on each he says:'), If='act=hab,both&give=scap'),
      L('P', 'Accipe sancti Ordinis nostri Scapuláre, potíssimam prædicatóriæ nostræ vestis partem, matérnum de cælo beatíssimæ Vírginis Maríæ in nos amóris pignus, sub cujus pennis et scápula erit tibi umbráculum ab æstu, et ab ómnibus tam córporis quam ánimæ perículis in vita et in morte propugnáculum et munímen.',
        'Receive the Scapular of our holy Order, the chief part of our Preachers’ garment, a mother’s pledge from heaven of the love of the most blessed Virgin Mary towards us, under whose wings and shoulder thou shalt have a shade from the heat, and against all dangers of body and of soul alike, in life and in death, a bulwark and a defence.',
        F(81), If='act=hab,both&give=scap'), am(F(81), If='act=hab,both&give=scap'),
      L('R', 'Postea Sacerdos recipiat Fratrem ad osculum pacis: Sorori vero tradat inferiorem partem stolæ vel scapularis osculandam.', 'Afterwards let the priest receive a Brother to the kiss of peace; but to a Sister let him give the lower part of the stole or of the scapular to be kissed.', F(81), sh=KISS, **HAB),
    ]
    vow = [
      L('R', 'In receptione ad professionem. Dicta Oratione *Præténde.*, Novitius, coram Sacerdote genuflexus et, ubi usus fuerit, una manu librum Regulæ, cereum vero accensum altera manu gestans, faciat professionem, hoc modo:',
        'At the reception to profession. When the prayer *Stretch forth* has been said, let the novice, kneeling before the priest, and, where it is the custom, holding in one hand the book of the Rule and in the other a lighted candle, make his profession in this way:', F((81, 82)),
        sh=n('The novice kneels', 'Each novice kneels') + ' before the priest, holding, where it is the custom, the book of the Rule in one hand and a lighted candle in the other, and makes the profession in these words:', **PROF),
      L('F', 'Ad honórem Dei omnipoténtis, Patris, et Fílii et Spíritus Sancti, et beátæ Maríæ semper Vírginis, et beáti Domínici, [[pub=yes|ego ' + g('Frater', 'Soror') + ' {Nr} coram vobis {Nx} Magístro et {Ny} ' + g('Prióre Fratrum', 'Prioríssa Sorórum')
        + ' Ordinis de Pœniténtia beáti Domínici {Nl},]][[pub=no|ego {Nr} coram te {Nx}]][[dele=yes| vice {Nm}]][[pub=no|,]] profíteor me velle de cétero vívere secúndum Régulam et formam Fratrum et Sorórum ejúsdem Ordinis de Pœniténtia beáti Domínici usque ad mortem.',
        'To the honour of almighty God, the Father, and the Son, and the Holy Ghost, and of blessed Mary ever Virgin, and of blessed Dominic, [[pub=yes|I, ' + g('Brother', 'Sister') + ' {Nr}, before you, {Nx}, the Master, and {Ny}, the ' + g('Prior of the Brothers', 'Prioress of the Sisters')
        + ' of the Order of Penance of blessed Dominic {Nl},]][[pub=no|I, {Nr}, before thee, {Nx}]][[dele=yes|, in the place of {Nm}]][[pub=no|,]] profess that I will henceforth live according to the Rule and form of the Brothers and Sisters of the same Order of Penance of blessed Dominic until death.', F(82), **PROF),
      L('R', 'Qui aut quæ privatim profitetur, omissa mentione Magistri et Prioris aut Priorissæ, dicit: *Ego N. coram te N.* Et si recipiens delegatus fuerit, addat profitens: *vice N.*',
        'He or she who makes profession privately, leaving out the mention of the Master and of the Prior or Prioress, says: *I, N., before thee, N.* And if the one who receives is a delegate, let the one who makes profession add: *in the place of N.*', F(82),
        sh='[[pub=yes|One who makes profession privately does not name the Master and the ' + g('Prior', 'Prioress') + ', but says: *I, N., before thee, N.* If the one who receives is a delegate, *in the place of N.* is added.]][[pub=no|These are the words for a private profession: the Master and the ' + g('Prior', 'Prioress') + ' are not named. If the one who receives is a delegate, *in the place of N.* is added. (The book prints whole only the words before the Master and the ' + g('Prior', 'Prioress') + ', and gives these changes in a rubric; the words above are put together from it.)]]', **PROF),
      L('R', 'Postea Sacerdos recipiat Fratrem ad osculum pacis; Sorori vero tradat inferiorem partem stolæ vel scapularis osculandam;', 'Afterwards let the priest receive a Brother to the kiss of peace; but to a Sister let him give the lower part of the stole or of the scapular to be kissed;', F(82), sh=KISS, **PROF),
    ]
    tdm = [
      L('R', 'et sive post vestitionem sive post professionem, dicatur alternatim Canticum:', 'and, whether after the clothing or after the profession, let the canticle be said alternately:', F(82), sh='The *Te Deum* is said, verse by verse in turn:'),
    ] + tedeum() + vr(BEN, F(84)) + vr(ORA, F(84)) + vr(EST, F(84)) + vr(DOM, F(84)) + [
      ore(F(84)), L('R', 'Tam post receptionem ad habitum quam post receptionem ad professionem.', 'Both after the reception to the habit and after the reception to profession.', F(84), sh=''),
      L('P', P['mis'][0], P['mis'][1], F((84, 85))),
      L('R', 'Post receptionem ad habitum. Dicta Oratione *Deus cujus misericórdiæ.*, ut supra, dicuntur a Sacerdote sequentia:', 'After the reception to the habit. When the prayer *O God, whose mercy* has been said, as above, the following are said by the priest:', F(85), sh='[[act=both|For the clothing:]]', **HAB),
      L('P', P['con'][0], P['con'][1], F((85, 86)), **HAB), L('P', P['ind'][0], P['ind'][1], F((86, 87)), **HAB), am(F(87), **HAB),
      L('R', 'Post professionem. Dicta Oratione *Deus, cujus misericórdiæ.*, ut pag. 84, dicuntur a Sacerdote sequentia:', 'After the profession. When the prayer *O God, whose mercy* has been said, as on p. 84, the following are said by the priest:', F(87), sh='[[act=both|For the profession:]]', **PROF),
      L('P', P['odo'][0], P['odo'][1], F((87, 88)), **PROF), L('P', P['ren'][0], P['ren'][1], F(88), **PROF), am(F(88), **PROF),
    ]
    fin = [
      L('R', 'Deinde Sacerdos receptum seu receptos ad habitum aspergat aqua benedicta, dicens:', 'Then let the priest sprinkle with holy water the one or those received to the habit, saying:', F(87), sh='[[act=hab|The priest sprinkles ' + FM + ' with holy water, saying:]][[act=both|The priest sprinkles the newly clothed with holy water, saying:]]', **HAB),
      L('P', P['bdo'][0], P['bdo'][1], F(87), **HAB), am(F(87), **HAB),
      L('R', 'Postea Sacerdos noviter professum seu professos aspergat aqua benedicta, dicens:', 'Afterwards let the priest sprinkle with holy water the one or those newly professed, saying:', F(88), sh='[[act=prof|The priest sprinkles ' + FM + ' with holy water, saying:]][[act=both|He sprinkles the newly professed with holy water also, saying:]]', **PROF),
      L('P', P['bdo'][0], P['bdo'][1], F(89), **PROF), am(F(89), **PROF),
      L('R', 'Postea Novitio seu unicuique Novitiorum, si voluerit nomen novum imponat, aliqua exhortationis verba subjungat, versusque ad altare dicat:', 'Afterwards let him, if he wishes, give a new name to the novice, or to each of the novices, add some words of exhortation, and, turned to the altar, say:', F(87),
        sh='If he wishes, he gives ' + n('the novice', 'each novice') + ' a new name, and adds some words of exhortation. Then he turns to the altar and says:', **HAB),
      L('R', 'Postea, si voluerit, aliqua exhortationis verba subjungat, versusque ad Altare dicat:', 'Afterwards let him, if he wishes, add some words of exhortation, and, turned to the altar, say:', F(89), sh='If he wishes, he adds some words of exhortation. Then he turns to the altar and says:', If='act=prof'),
      ] + vr(ADJ, F(87), **HAB) + vr(ADJ, F(89), If='act=prof') + [
      L('R', 'Scribatur professio in libro ad hoc deputato, et detur Fratri instrumentum suæ professionis.', 'Let the profession be written in the book appointed for this, and let the Brother be given the document of his profession.', F(89),
        sh='The profession is written in the book kept for this, and ' + n('the newly professed', 'each of them') + ' is given the document of the profession.', **PROF)]
    return [dict(id='pet', la='', en='The petition', lines=pet), dict(id='ben', la='Benedictio habitus', en='The blessing of the habit', lines=ben), dict(id='hym', la='', en='Veni Creator', lines=hym), dict(id='ora', la='', en='The prayers', lines=ora),
            dict(id='ves', la='', en='The clothing', lines=ves), dict(id='vow', la='', en='The profession', lines=vow), dict(id='tdm', la='', en='The thanksgiving', lines=tdm), dict(id='fin', la='', en='The blessing', lines=fin)]


JAN = 'The Cæremoniale prints only the first words. It takes this rite from the Manual of the Third Order by Master Jandel, of which we have no copy. The rest stands here as the Formularium of 1913 has it.'
CUT = '(The Cæremoniale prints most of the texts by their first words only. The rest is supplied here from the Formularium of 1913.)'


def third69():
    def pr(words, k, p, src, **o): return L('P', cue(words, P[k][0]), P[k][1], C(p), **o)
    pet = [short(CUT, C(541)),
      L('R', 'Quando in privato, extra Fraternitatis Congregationem, fit receptio, sive ad habitum sive ad professionem, serventur ea quæ sequuntur.', 'When a reception, whether to the habit or to profession, takes place in private, outside the assembly of the Fraternity, let these things be kept which follow.', C(541), after='n. 1812; note 1: Ex Manuali auctore R.mo Fr. Alex. V. Jandel Magistro Ordinis.', afteren='n. 1812; note 1: From the Manual by the most Reverend Brother Alexander Vincent Jandel, Master of the Order.',
        sh='This form is for a clothing or a profession in private, outside the assembly of the Fraternity.'),
      L('R', 'Si autem facienda sit receptio solemnis coram cæteris Fratribus congregatis, serventur quæ in libro manuali habentur, pro consuetudine locorum.', 'But if a solemn reception is to be made before the other Brothers assembled, let those things be kept which are found in the Manual, according to the custom of the places.', C(544), after='n. 1816, in fine', afteren='n. 1816, at the end',
        sh='For a solemn reception before the assembled Brothers, the book sends to the Manual of the Third Order and to local custom.'),
      L('R', 'Facultatem habens qui recipit, sive a R.mo P. Magistro Generali, sive ab A. R. P. Provinciali, induat Cappam Ordinis, et Stolam competentis coloris, accedatque ad Altare cum Ministro deferente cereum et Aquam benedictam. Tunc accendantur duo cerei Altaris, et habitus benedicendus ponatur in cornu Epistolæ.',
        'Let the one who receives, having faculty either from the most Reverend Father Master General or from the very Reverend Father Provincial, put on the cappa of the Order and a stole of the fitting colour, and go to the altar with the minister, who carries a candle and holy water. Then let the two candles of the altar be lighted, and the habit to be blessed be laid at the Epistle side.', C(542),
        sh='The priest, who has faculty from the Master General or the Provincial, puts on the cappa of the Order and a stole of the fitting colour. He goes to the altar with the server, who carries a candle and holy water. The two altar candles are lighted[[act=hab,both|, and the habit to be blessed is laid at the Epistle side]].'),
      L('R', 'Genuflexo, qui recipiendus est, Sacerdos dicat (si vult) in vulgari lingua:', 'When the one who is to be received has knelt, let the priest say (if he wishes) in the common tongue:', C(542), sh=WHO + ' ' + n('kneels', 'kneel') + '. The priest says, in the common tongue if he wishes:'),
      L('T', 'Quid petis?', 'What dost thou ask?', C(542), If='num=one'), L('T', 'Quid petis?', 'What dost thou ask?', C(542), note=QUIDNOTE, If='num=more'),
      L('R', 'Illo autem respondente:', 'When he answers:', C(542), sh=n('Answer:', 'Each answers:')),
      L('T', 'Misericordiam Dei et vestram.', 'The mercy of God, and yours.', C(542)),
      L('R', 'Sacerdos, si vult, recipiendum pie exhortatur. Quo facto, benedicit habitum prout sequitur: (si vero fiat professio, omissa benedictione habitus, immediate dicat Hymnum: *Veni Creator*).',
        'the priest, if he wishes, devoutly exhorts the one to be received. When this has been done, he blesses the habit, as follows: (but if it is a profession, let him leave out the blessing of the habit, and say at once the hymn *Come, Creator*).', C(542),
        sh='If he wishes, the priest gives a devout exhortation.[[act=prof| For a profession the blessing of the habit is left out, and the hymn follows at once.]]'),
    ]
    ben = [short('He blesses the habit:', C(542), **HAB)] + vrc(OST, 'Ostende nobis', 'Et salutare', C(542), **HAB) + vrc(DOM, 'Dominus vobiscum.', 'Et cum spiritu tuo.', C(542), **HAB) + [
      orc(C(542), **HAB), pr('Domine Jesu Christe, qui tegimen', 'teg', 542, 0, note=JAN, **HAB), am(F(75), ref=1, **HAB),
      L('R', 'Aspergatur habitus Aqua benedicta; aspergatur etiam recipiendus a Sacerdote dicente:', 'Let the habit be sprinkled with holy water; let the one to be received be sprinkled also by the priest, who says:', C(542),
        sh='He sprinkles the habit with holy water, and then ' + n('the one to be received', 'those to be received') + ', saying:', **HAB),
      pr('Aspergat etiam te Dominus', 'asp1', 542, 0, If='act=hab,both&num=one'), L('P', '[+' + bare(P['aspm'][0]) + ']', P['aspm'][1], C(542), note='The Cæremoniale has the first words for one only (“Aspergat etiam te Dominus”). For several the prayer stands here as in the Formularium of 1913.', If='act=hab,both&num=more'), L('A', 'Amen.', 'Amen.', C(542), **HAB),
    ]
    hym = [
      L('R', 'Tunc detur recipiendo cereus accensus; Sacerdos vero versus ad Altare dicat cum Ministro, flexis genibus ad primam Strophem, Hymnum *Veni, Creator...* etc. cum Versiculis seq.',
        'Then let a lighted candle be given to the one to be received; and let the priest, turned to the altar, say with the minister the hymn *Come, Creator*, etc., kneeling at the first strophe, with the versicles which follow.', C(542), after='n. 1813',
        sh='A lighted candle is given to ' + n('the one to be received', 'each') + '. The priest turns to the altar and says the hymn with the server, kneeling at the first strophe.'),
    ] + veni(ref=1) + vrc(EMI, 'Emitte Spiritum', 'Et renovabis', C(542)) + [L('V', 'Ora pro nobis, Beate Pater Dominice.', ORA[1], C(542)), L('A', cue('Ut digni', ORA[2]), ORA[3], C(542))] + vrc(LAE, 'Lætamini', 'Et gloriamini', C(542)) + [
      L('V', bare(SAL[0]), SAL[1], C(542)), L('A', 'Deus [+meus, ' + n('sperantem', 'sperantes') + ' in te.]', SAL[3], C(542))] + vrc(DOM, 'Dominus vobiscum.', 'Et cum spiritu tuo.', C(542))
    ora = [
      L('R', 'Quatuor Orationes dicuntur, sive ad vestitionem, sive ad professionem, videlicet: prima *Deus qui corda,* et ultima *Prætende,* etc., cum duabus intermediis *Concede,* etc., et iterum *Concede* quæ variantur secundum casus.',
        'Four prayers are said, whether at a clothing or at a profession, namely: the first *O God, who hast taught*, and the last *Stretch forth*, etc., with two between them, *Grant*, etc., and again *Grant*, which vary according to the case.', C(542), sh='Four prayers are said, the two in the middle according to the case:'),
      L('R', 'Si autem plures personæ, aliæ ad habitum, aliæ ad professionem simul recipiantur, post Orationes, quæ susceptionis habitus propriæ sunt, dicuntur illæ, quæ professionis propriæ sunt. Idem observetur post *Te Deum.*',
        'But if several persons are received together, some to the habit and others to profession, then after the prayers which belong to the taking of the habit those are said which belong to profession. Let the same be kept after the *We praise thee, O God*.', C((542, 543)),
        sh='[[act=both|Some are clothed and others make profession together: the prayers for the clothing come first, and after them those for the profession.]]'),
      L('O', '[+Oremus.]', 'Let us pray.', C(542)), pr('Deus qui corda', 'cor', 542, 0), pr('Concede', 'h1', 542, 0, **HAB), pr('Concede', 'h2', 542, 0, **HAB),
      short('[[act=both|For the profession:]]', C(543), If='act=both'), pr('Concede', 'p1', 542, 0, **PROF), pr('Concede', 'p2', 542, 0, **PROF), short('[[act=both|And for all:]]', C(543), If='act=both'),
      L('P', cue('Prætende', P['pra'][0] + ' Dóminum nostrum. Amen.'), P['pra'][1], C(542)),
    ]
    ves = [L('R', 'Ad habitum. Orationibus finitis, Sacerdos cingat Novitium dicens:', 'To the habit. The prayers being ended, let the priest gird the novice, saying:', C(543), after='n. 1814', sh=n('The priest girds the novice, saying:', 'The priest girds each novice, saying:'), **HAB),
           L('P', bare(P['cin'][0]).replace('vinctos, rebelles', 'vinctos rebelles'), P['cin'][1], C(543), **HAB), L('A', 'Amen.', 'Amen.', C(543), **HAB)]
    vow = [
      L('R', 'Ad professionem. Orationibus finitis, Novitius faciat professionem, stante ante illum Sacerdote, hoc modo:', 'To profession. The prayers being ended, let the novice make his profession, the priest standing before him, in this way:', C(543), after='n. 1815',
        sh='The priest stands before the novice, who makes the profession in these words:', **PROF),
      L('F', 'Ad honorem Dei omnipotentis, Patris, et Filii, et Spiritus Sancti, et Beatæ Virginis Mariæ, et sancti Dominici, tibi Patri {Np} [[dele=yes|(vice Reverendissimi Patris {Nm})]] facio professionem, et promitto vivere secundum Regulam Tertii Ordinis Fratrum, et Sororum de Pœnitentia sancti Dominici usque ad mortem.',
        'To the honour of almighty God, the Father, and the Son, and the Holy Ghost, and of the blessed Virgin Mary, and of Saint Dominic, to thee, Father {Np}[[dele=yes| (in the place of the most Reverend Father {Nm})]], I make profession, and promise to live according to the Rule of the Third Order of the Brothers and Sisters of Penance of Saint Dominic until death.',
        C(543), fix='The book prints “vice R.mi Matris N...” (“of the most Reverend Mother N.”). “Patris” is our correction: “R.mi” is said of a man, and the same book has “vice Reverendissimi Patris Fratris N. Magistri Ordinis” in the profession of a friar (p. 535).', **PROF)]
    pax = [
      L('R', 'Postea Sacerdos recipiat Fratrem ad osculum pacis; Sorori vero tradat inferiorem partem Stolæ, vel Scapularis osculandam; deinde vertens se ad Altare dicat cum Ministro alternatim Canticum *Te Deum...* etc. cum Versiculis et Orationibus.',
        'Afterwards let the priest receive a Brother to the kiss of peace; but to a Sister let him give the lower part of the stole, or of the scapular, to be kissed; then, turning to the altar, let him say alternately with the minister the canticle *We praise thee, O God*, etc., with the versicles and prayers.', C(543), after='n. 1816',
        sh=KISS + ' Then he turns to the altar and says the *Te Deum* with the server, verse by verse in turn:'),
    ] + tedeum(ref=1) + vrc(BEN, 'Benedicamus Patrem', 'Laudemus', C(543)) + [L('V', 'Ora pro nobis, Beate Pater Dominice.', ORA[1], C(543)), L('A', cue('Ut digni', ORA[2]), ORA[3], C(543)),
      L('V', 'Esto ' + n('ei', 'eis') + ', Domine, turris fortitudinis.', EST[1], C(543)), L('A', cue('A facie', EST[2]), EST[3], C(543))] + vrc(DOM, 'Dominus vobiscum.', 'Et cum spiritu tuo.', C(543)) + [
      orc(C(543)), pr('Deus, cujus misericordiæ', 'mis', 543, 0), pr('Deus qui', 'con', 543, 0, **HAB), pr('Domine Jesu Christe', 'ind', 543, 0, **HAB), am(F(87), ref=1, **HAB),
      L('R', 'Ad professionem vero 2ª Oratio *Odorem,* 3ª *Deus qui renuntiantibus...*', 'But at a profession the second prayer is *Receive the odour*, the third *O God, who for those who renounce*...', C(543), sh='[[act=both|For the profession:]]', **PROF),
      pr('Odorem', 'odo', 543, 0, **PROF), pr('Deus qui renuntiantibus', 'ren', 543, 0, **PROF), am(F(88), ref=1, **PROF)]
    fin = [
      L('R', 'Deinde receptum aspergat Aqua benedicta in modum Crucis, dicens:', 'Then let him sprinkle the one received with holy water in the form of a cross, saying:', C(543), sh='The priest sprinkles [[act=hab,prof|' + FM + ']][[act=both|each of those received]] with holy water in the form of a cross, saying:'),
      pr('Benedictio Dei omnipotentis', 'bdo', 543, 0), am(F(87), ref=1),
      L('R', 'Postea novitio nomen novum imponat, et si voluerit, aliqua verba exhortationis subjungat, versusque ad Altare dicat:', 'Afterwards let him give the novice a new name, and, if he wishes, add some words of exhortation, and, turned to the altar, say:', C(543),
        sh='He gives ' + n('the novice', 'each novice') + ' a new name, and, if he wishes, adds some words of exhortation. Then he turns to the altar and says:')] + [L('V', cue('Adjutorium', ADJ[0]), ADJ[1], C(543)), L('A', '[+Qui fecit cælum et terram.]', ADJ[3], C(543)),
      L('R', 'Scribatur professio in libro ad hoc deputato, et detur Fratri instrumentum professionis suæ.', 'Let the profession be written in the book appointed for this, and let the Brother be given the document of his profession.', C(543),
        sh='The profession is written in the book kept for this, and ' + n('the newly professed', 'each of them') + ' is given the document of the profession.', **PROF)]
    return [dict(id='pet', la='', en='The petition', lines=pet), dict(id='ben', la='', en='The blessing of the habit', lines=ben), dict(id='hym', la='', en='Veni Creator', lines=hym), dict(id='ora', la='', en='The prayers', lines=ora),
            dict(id='ves', la='', en='The girding', lines=ves), dict(id='vow', la='', en='The profession', lines=vow), dict(id='tdm', la='', en='The kiss of peace and the thanksgiving', lines=pax), dict(id='fin', la='', en='The blessing', lines=fin)]


B69 = 'Cæremoniale juxta ritum S. Ordinis Prædicatorum, Master Alexander Vincent Jandel, 1869'
B13 = 'Formularium benedictionum et absolutionum ad usum FF. Ordinis Prædicatorum, Master Hyacinth Cormier, 5th edition, approved in 1912'
CHANTNOTE = ['Chant', 'Neither book prints notes here, and in private the hymn and the Te Deum are said. The notes offered with them are those of the Processionary of 1913 (pp. 120–123 and 148).']
SHORTS = ['What the book shortens', 'The Cæremoniale gives most prayers by their first words only, without accents. The hymn and the Te Deum stand here whole, as in the Formularium of 1913; the rest of each prayer is that of the Formularium of 1913, its accents left out as on the pages of 1869. With the rubrics in full, what is supplied stands in square brackets. The words of Master Jandel’s Manual, of which we have no copy, may have differed.']
THIRD = dict(id='third', sw=SW + [dict(id='num', vals=[['one', ''], ['more', '']])], editions={
    '1869': dict(label='Cæremoniale, 1869', era='old', book=B69 + ', Part III, article II, § VIII', la='Ritus servandus communiter in receptione ad habitum et professionem in Tertio Ordine de Pœnitentia B. P. N. Dominici', about=[SHORTS, CHANTNOTE], parts=third69()),
    '1913': dict(label='Formularium, 1913', era='new', book=B13, la='Forma brevior recipiendi ad habitum et ad professionem in Tertio Ordine B. Patris nostri Dominici', about=[CHANTNOTE], parts=third13())})

# ================================================================ A CHILD IN THE HABIT
SWC = [dict(id='on', vals=[['yes', ''], ['no', '']])]
ON, OFF = {'If': 'on=yes'}, {'If': 'on=no'}
CH, CHE = g('him', 'her'), g('he', 'she')
K = {
 'ves': ('Dómine Jesu Christe, qui pro salúte nostra humánam natúram suscípiens, te vestiménto carnis indúere dignátus es: benedictióne tua sancta béne ✠ dic induménta ista, quæ pro grátiis tibi exsolvéndis cum devotióne sanctóque voto, ac veneratióne beatíssimæ Maríæ semper vírginis et beáti Domínici Patris nostri, '
         + g('párvulus iste', 'párvula ista') + ' super se ' + g('susceptúrus', 'susceptúra') + ' est: infúnde in ' + g('eum', 'eam') + ' quæsumus, tuam benedictiónem, ut cum primum indúerit hoc vestiméntum religióni símile, intercedénte beáto Domínico Patre nostro, descéndat super ' + g('eum', 'eam')
         + ' grátia tua, quæ ' + g('illum', 'illam') + ' prótegat ab omni malo mentis et córporis. Qui vivis et regnas per ómnia sæcula sæculórum.',
         'O Lord Jesus Christ, who, taking our human nature for our salvation, didst deign to clothe thyself with the garment of flesh: bless ✠ with thy holy blessing these garments, which, to render thanks to thee, with devotion and a holy vow, and in veneration of the most blessed Mary ever Virgin and of blessed Dominic our Father, this little '
         + g('boy', 'girl') + ' is about to take upon ' + g('himself', 'herself') + ': pour upon ' + CH + ', we beseech thee, thy blessing, that as soon as ' + CHE + ' shall have put on this garment, like that of religion, by the intercession of blessed Dominic our Father thy grace may come down upon ' + CH + ', to protect ' + CH + ' from every evil of mind and body. Who livest and reignest for ever and ever.'),
 'eri': ('Erípiat Deus de corde tuo sæculi pompas, quibus abrenuntiásti, dum baptísmum suscíperes.', 'May God pluck out of thy heart the pomps of the world, which thou didst renounce when thou didst receive baptism.'),
 'imm': ('Immíttat in te Dóminus sanctum religiónis amórem, sanctóque fervóre succendáris, et árdeas cæléstium bonórum desidério.', 'May the Lord send into thee the holy love of religion, and mayest thou be kindled with a holy fervour, and burn with the desire of heavenly goods.'),
 'cin': ('Præcíngat te Dóminus zona justítiæ, ut immaculáta consérves ómnia mandáta ejus.', 'May the Lord gird thee with the belt of justice, that thou mayest keep all his commandments undefiled.'),
 'sca': ('Induat te Dóminus vestiméntis salútis, quæ per grátiam suam munda et immaculáta custódi: ut iis ' + g('dignus', 'digna') + ' exsístas, qui secum ambulábunt in albis in regno cælórum.',
         'May the Lord clothe thee with the garments of salvation, which do thou by his grace keep clean and undefiled: that thou mayest be worthy of those who shall walk with him in white in the kingdom of heaven.'),
 'cap': ('Induat te Dóminus Jesus Christus vestiménto salútis, et induménto justítiæ circumdet te.', 'May the Lord Jesus Christ clothe thee with the garment of salvation, and with the robe of justice may he cover thee.'),
 'teg': ('Dómine Jesu Christe, Fili Dei vivi, qui tégimen nostræ mortalitátis indúere dignátus es: obsecrámus imménsæ largitátis tuæ abundántiam, quátenus ' + g('púerum istum quem', 'puéllam istam quam') + ' hábitu sanctæ religiónis ad honórem tuum et beatíssimæ Vírginis Maríæ et beáti Patris nostri Domínici vestívimus, '
         'ita tua grátia et benignitáte illustráre dignéris, quátenus te indúere mereátur: Qui cum Patre et Spíritu Sancto vivis et regnas per ómnia sæcula sæculórum.',
         'O Lord Jesus Christ, Son of the living God, who didst deign to put on the clothing of our mortality: we beseech the abundance of thy boundless bounty, that this ' + g('boy', 'girl') + ', whom to thy honour, and to that of the most blessed Virgin Mary and of our blessed Father Dominic, we have clothed with the habit of holy religion, '
         'thou wouldst deign so to enlighten by thy grace and kindness, that ' + CHE + ' may be worthy to put on thee: Who with the Father and the Holy Ghost livest and reignest for ever and ever.'),
 'cof': ('Confírma hoc Deus in ' + g('púero isto', 'puélla ista') + ' quod in ' + g('eo', 'ea') + ' operári cœpísti a templo sancto tuo. Dedúcat ' + g('eum', 'eam') + ' Spíritus sanctus in viam rectam, et benedíctio tua sit super ' + g('eum', 'eam') + ' semper.',
         'Confirm, O God, in this ' + g('boy', 'girl') + ' that which thou hast begun to work in ' + CH + ', from thy holy temple. May the Holy Ghost lead ' + CH + ' into the right way, and may thy blessing be ever upon ' + CH + '.'),
 'pro': ('Prótege Dómine ' + g('fámulum tuum', 'fámulam tuam') + ' subsídiis pacis: et beátæ Maríæ semper Vírginis patrocíniis confidéntem a cunctis hóstibus redde ' + g('secúrum', 'secúram') + '.',
         'Protect, O Lord, thy ' + g('servant', 'handmaid') + ' with the helps of peace: and make ' + CH + ', trusting in the patronage of blessed Mary ever Virgin, safe from all enemies.'),
 'dms': ('Concéde, quæsumus omnípotens Deus: ut qui peccatórum nostrórum póndere prémimur, beáti Domínici Confessóris tui, Patris nostri, patrocínio sublevémur. [+Per Christum Dóminum nostrum. Amen.]',
         'Grant, we beseech thee, almighty God, that we who are bowed down by the weight of our sins may be raised up by the patronage of blessed Dominic, thy Confessor, our Father. Through Christ our Lord. Amen.'),
 'bdo': ('Benedíctio Dei omnipoténtis Patris ✠, et Fílii, et Spíritus Sancti descéndat super vos, et máneat semper.', 'May the blessing of almighty God, the Father ✠, and the Son, and the Holy Ghost, descend upon you, and remain for ever.'),
 'red': ('Réddite vota vestra Deo cum gratiárum actiónibus. Vovéte et réddite Dómino Deo vestro omnes, qui in circúitu ejus affértis múnera.', 'Pay your vows to God with thanksgiving. Vow ye, and pay to the Lord your God, all you that round about him bring presents.'),
 'san': ('Dómine sancte, Pater omnípotens, ætérne Deus, a quo omne bonum descéndit, tibi grátias reférimus, et expléta vota réddimus: súscipe vota nostra cum gratiárum actiónibus, et intercedénte beatíssima Fílii tui Dómini nostri Jesu Christi Genitríce María et beáto Domínico Patre nostro, huic ' + g('púero', 'puéllæ')
         + ' de cétero mentis et córporis præsta salútem, ut te Creatórem recta fide colat, in te Redemptóre spem suam confírmet, te bonum super ómnia díligat, ac sanctis mandátis tuis semper obédiat. Per eúmdem Dóminum nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum.',
         'Holy Lord, Father almighty, eternal God, from whom every good thing comes down, we return thee thanks, and pay our fulfilled vows: receive our vows with thanksgiving, and by the intercession of Mary, the most blessed Mother of thy Son our Lord Jesus Christ, and of blessed Dominic our Father, grant henceforth to this ' + g('boy', 'girl')
         + ' health of mind and body, that ' + CHE + ' may worship thee, the Creator, with right faith, establish ' + g('his', 'her') + ' hope in thee, the Redeemer, love thee, the good, above all things, and ever obey thy holy commandments. Through the same our Lord Jesus Christ thy Son, who liveth and reigneth with thee in the unity of the Holy Ghost, God, world without end.'),
}
PROT = ('The Formularium names the prayer of our Lady by its first words (“Prótege Dómine fámulum tuum (vel fámulam tuam)”), and gives no words for that of Saint Dominic. Both stand here from the Breviary of 1909, which has them one after the other (p. 147); there the first is for several (“fámulos tuos ... confidéntes ... secúros”), and it is put here for one. The ending “Per Christum” stands there only after a third prayer.')
BX = g('a boy', 'a girl'); BY = g('boy', 'girl')


def psalm(rows, src, name, gsrc, **o): return [L('T', a, b, src, ve=1, fold=name, **o) for a, b in rows] + [L('T', GLO[0], GLO[1], gsrc, ve=1, fold=name, **o)]


def child13():
    on = [
      L('H', 'Benedictio vestimentorum.', 'The blessing of the clothes', F(94), **ON),
      L('R', 'Sacerdos cum stola accedens ad altare, adstante puero, vel puella, benedicat vestimenta hoc modo:', 'Let the priest, wearing a stole, go to the altar, the boy or girl standing by, and bless the clothes in this way:', F(94), sh='The priest, wearing a stole, goes to the altar, the ' + BY + ' standing by, and blesses the clothes:', **ON),
    ] + vr(ADJ, F(94), **ON) + vr(EXA, F(94), **ON) + vr(DOM, F(94), **ON) + [ore(F(94), **ON), L('P', *K['ves'], F((94, 95)), **ON), am(F(95), **ON),
      L('R', 'Deinde aspergat Sacerdos vestimenta, et puerum vel puellam aqua benedicta: postea eum vel eam exuens vestimentis sæcularibus dicat:', 'Then let the priest sprinkle the clothes, and the boy or girl, with holy water: afterwards, taking off the secular clothes, let him say:', F(95), sh='He sprinkles the clothes and the ' + BY + ' with holy water. Then he takes off ' + g('his', 'her') + ' secular clothes, saying:', **ON),
      L('P', *K['eri'], F(95), **ON),
      L('R', 'Postea induat eum vel eam tunica, et dicat:', 'Afterwards let him put the tunic on him or her, and say:', F(95), sh='He puts the tunic on ' + CH + ', and says:', **ON), L('P', *K['imm'], F(95), **ON),
      L('R', 'Postmodum cingat eum vel eam dicendo:', 'After that let him gird him or her, saying:', F(95), sh='He girds ' + CH + ', saying:', **ON), L('P', *K['cin'], F(95), **ON),
      L('R', 'Postea ponat ei scapulare, et dicat:', 'Afterwards let him put on the scapular, and say:', F(95), sh='He puts the scapular on ' + CH + ', and says:', **ON), L('P', *K['sca'], F(95), **ON),
      L('R', 'Deinde vestiens eum vel eam cappa, dicat:', 'Then, putting the cappa on him or her, let him say:', F(95), sh='He puts the cappa on ' + CH + ', and says:', **ON), L('P', *K['cap'], F(95), **ON),
      L('R', 'Postea det ei candelam accensam in manibus, et dicat Ps. *Laudáte púeri* etc.', 'Afterwards let him put a lighted candle in his or her hands, and say the psalm *Praise the Lord, ye children*, etc.', F((95, 96)), sh='He puts a lighted candle in ' + g('his', 'her') + ' hands, and says Psalm 112:', **ON),
    ] + psalm(PS112, F(100), 'Psalm 112, Laudáte púeri', F(100), ref=1, **ON) + vr(OST, F(96), **ON) + vr(DOM, F(96), **ON) + [ore(F(96), **ON), L('P', *K['teg'], F(96), **ON), am(F(96), **ON),
      L('R', 'Hac Oratione finita, puerum vel puellam ad altare offerat, et dicat:', 'This prayer ended, let him offer the boy or girl at the altar, and say:', F(96), sh='When this prayer is ended he offers the ' + BY + ' at the altar, and says:', **ON), L('P', *K['cof'], F(96), **ON),
      L('R', 'Poterit deinde dicere Orationem de B. Virgine: *Prótege Dómine fámulum tuum (vel fámulam tuam).* et Orationem de sancto Patre nostro Dominico.', 'He may then say the prayer of the blessed Virgin: *Protect, O Lord, thy servant (or thy handmaid)*, and the prayer of our holy Father Dominic.', F(96),
        sh='He may then say the prayer of our Lady and that of our Father Saint Dominic. (The book gives the first words of the one, and no words of the other; they stand here from the Breviary of 1909.)', **ON),
      L('P', K['pro'][0].replace(' subsídiis', ' [+subsídiis') + ']', K['pro'][1], F(96), note=PROT, **ON), L('P', *K['dms'], B(147), ref=1, **ON),
      L('R', 'Postea benedicat circumstantes dicendo:', 'Afterwards let him bless those standing about, saying:', F(97), sh='He blesses those standing about, saying:', **ON), L('P', *K['bdo'], F(97), **ON), am(F(97), **ON)]
    off = [
      L('R', 'Ordo ad exuendum puerum, vel puellam, cum per annum, vel plus portaverit habitum præfatum ex voto, vel devotione.', 'The order for taking off the habit of a boy or girl, when he or she has worn the aforesaid habit for a year or more, from a vow or from devotion.', F(97), sh='The ' + BY + ' has worn the habit for a year or more, from a vow or from devotion.', **OFF),
      L('R', 'Sacerdos cum stola veniens ad altare, præsentatum sibi puerum vel puellam a parentibus accipiens, eum vel eam exuendo habitu Ordinis, dicat:', 'Let the priest, wearing a stole, come to the altar, receive the boy or girl presented to him by the parents, and, taking off the habit of the Order, say:', F(97),
        sh='The priest, wearing a stole, comes to the altar and receives the ' + BY + ' from the parents. He takes off the habit of the Order, saying:', **OFF),
      L('P', *K['red'], F(97), **OFF), L('R', 'Psalmus: *Laudáte Dóminum omnes gentes,* etc.', 'The psalm: *O praise the Lord, all ye nations*, etc.', F(97), sh='He says Psalm 116:', **OFF),
    ] + psalm(PS116, B(131), 'Psalm 116, Laudáte Dóminum omnes gentes', B(131), ref=1, **OFF) + [
      L('R', 'Postea deponat habitum super altare vel donet parentibus, si voluerit, et dicat:', 'Afterwards let him lay the habit upon the altar, or give it to the parents if he wishes, and say:', F(97), sh='He lays the habit on the altar, or gives it to the parents if he wishes, and says:', **OFF),
    ] + vr(ADJ, F(97), **OFF) + vr(('Dómine, exáudi oratiónem meam.',) + EXA[1:], F(97), **OFF) + vr(DOM, F(97), **OFF) + [ore(F(97), **OFF), L('P', *K['san'], F((97, 98)), **OFF), am(F(98), **OFF),
      L('R', 'Deinde omnibus benedicat, dicens:', 'Then let him bless all, saying:', F(98), sh='Then he blesses all, saying:', **OFF), L('P', *K['bdo'], F(98), **OFF), am(F(98), **OFF),
      L('R', 'Postea aspergat eos aqua benedicta, et dimittat in pace.', 'Afterwards let him sprinkle them with holy water, and send them away in peace.', F(98), sh='He sprinkles them with holy water, and sends them away in peace.', **OFF)]
    return [dict(id='on', la='Ritus induendi puerum, vel puellam, ex devotione, vel voto, habitu Ordinis nostri', en='The clothing', lines=on), dict(id='off', la='Ordo ad exuendum puerum, vel puellam', en='Laying aside the habit', lines=off)]


def child69():
    def pr(words, k, p, **o): return L('P', cue(words, K[k][0]), K[k][1], C(p), **o)
    MI = 'The Cæremoniale prints only the first words, and sends to the Missal for the rest (“Miss. loc. pr.”). The rest stands here as the Formularium of 1913 has it.'
    on = [short(CUT, C(544), **ON), L('R', 'Sacerdos cum Stola, accedens ad Altare, astante puero (vel puella) benedicat vestimenta hoc modo:', 'Let the priest, wearing a stole, go to the altar, the boy (or girl) standing by, and bless the clothes in this way:', C(544), after='n. 1817', sh='The priest, wearing a stole, goes to the altar, the ' + BY + ' standing by, and blesses the clothes:', **ON),
      L('V', cue('Adjutorium', ADJ[0]), ADJ[1], C(544), note=MI, **ON), L('A', '[+Qui fecit cælum et terram.]', ADJ[3], C(544), **ON), L('V', cue('Domine exaudi', EXA[0]), EXA[1], C(544), **ON), L('A', '[+Et clamor meus ad te veniat.]', EXA[3], C(544), **ON),
      L('R', 'Oratio.', 'Prayer.', C(544), sh='', **ON), pr('Domine Jesu Christe', 'ves', 544, **ON), am(F(95), ref=1, **ON),
      L('R', 'Deinde Sacerdos aspergat vestimenta et puerum (vel puellam) Aqua benedicta; postea eum exuens vestimentis sæcularibus dicat:', 'Then let the priest sprinkle the clothes and the boy (or girl) with holy water; afterwards, taking off the secular clothes, let him say:', C(544), sh='He sprinkles the clothes and the ' + BY + ' with holy water. Then he takes off ' + g('his', 'her') + ' secular clothes, saying:', **ON),
      pr('Eripiat', 'eri', 544, **ON), L('R', 'Postea induat eum tunica et dicat:', 'Afterwards let him put the tunic on him, and say:', C(544), sh='He puts the tunic on ' + CH + ', and says:', **ON),
      L('P', 'Immittat tibi [+' + bare(K['imm'][0])[len('Immittat in te '):] + ']', K['imm'][1], C(544), note='The Cæremoniale prints “Immittat tibi, etc.”; the Formularium of 1913, from which the rest stands here, has “Immíttat in te Dóminus”.', **ON),
      L('R', 'Postmodum cingat eum dicendo:', 'After that let him gird him, saying:', C(544), sh='He girds ' + CH + ', saying:', **ON), pr('Præcingat te Dominus', 'cin', 544, **ON),
      L('R', 'Postea ponat ei Scapulare et dicat:', 'Afterwards let him put on the scapular, and say:', C(544), sh='He puts the scapular on ' + CH + ', and says:', **ON), pr('Induat te Dominus', 'sca', 544, **ON),
      L('R', 'Deinde vestiens eum Cappa, dicat:', 'Then, putting the cappa on him, let him say:', C(544), sh='He puts the cappa on ' + CH + ', and says:', **ON), pr('Induat te', 'cap', 544, **ON),
      L('R', 'Postea dat ei candelam accensam in manibus et dicat Psalmum *Laudate pueri Dominum,* Versiculum *Ostende; Dominus vobiscum,* et Orationem *Domine Jesu Christe.*', 'Afterwards he puts a lighted candle in his hands; and let him say the psalm *Praise the Lord, ye children*, the versicle *Show us, O Lord*, *The Lord be with you*, and the prayer *O Lord Jesus Christ*.', C(544),
        sh='He puts a lighted candle in ' + g('his', 'her') + ' hands, and says Psalm 112, the versicles and the prayer:', **ON),
    ] + psalm(PS112, F(100), 'Psalm 112, Laudáte púeri', F(100), ref=1, **ON) + [L('V', cue('Ostende', OST[0]), OST[1], C(544), **ON), L('A', '[+Et salutare tuum da nobis.]', OST[3], C(544), **ON), L('V', 'Dominus vobiscum.', DOM[1], C(544), **ON), L('A', '[+Et cum spiritu tuo.]', DOM[3], C(544), **ON), L('O', '[+Oremus.]', 'Let us pray.', C(544), **ON),
      pr('Domine Jesu Christe', 'teg', 544, **ON), am(F(96), ref=1, **ON),
      L('R', 'Qua finita puerum ad Altare offerat et dicat:', 'This prayer ended, let him offer the boy at the altar, and say:', C(544), after='n. 1818', sh='When this prayer is ended he offers the ' + BY + ' at the altar, and says:', **ON), pr('Confirma', 'cof', 544, **ON),
      L('R', 'Poterit deinde dicere Orationem de Beata Virgine et Orationem de B. P. N. Dominico.', 'He may then say the prayer of the blessed Virgin and the prayer of our blessed Father Dominic.', C(544), sh='He may then say the prayer of our Lady and that of our Father Saint Dominic. (The book gives no words for them; these are from the Breviary of 1909.)', **ON),
      L('P', K['pro'][0], K['pro'][1], B(147), ref=1, note='The Cæremoniale does not say which prayers. ' + PROT, **ON), L('P', *K['dms'], B(147), ref=1, **ON),
      L('R', 'Postea benedicat circumstantes dicens:', 'Afterwards let him bless those standing about, saying:', C(544), sh='He blesses those standing about, saying:', **ON), pr('Benedictio Dei omnipotentis', 'bdo', 544, **ON), am(F(97), ref=1, **ON)]
    off = [short(CUT, C(544), **OFF),
      L('R', 'Ordo ad exuendum puerum (vel puellam), cum per annum vel plus portaverit habitum præfatum ex voto vel devotione, talis est: Sacerdos cum Stola veniens ad Altare, præsentatum sibi puerum a parentibus accipiens, eum exuendo habitu Ordinis dicat:',
        'The order for taking off the habit of a boy (or girl), when he has worn the aforesaid habit for a year or more, from a vow or from devotion, is this: Let the priest, wearing a stole, come to the altar, receive the boy presented to him by the parents, and, taking off the habit of the Order, say:', C(544), after='n. 1819',
        sh='The ' + BY + ' has worn the habit for a year or more, from a vow or from devotion. The priest, wearing a stole, comes to the altar and receives ' + CH + ' from the parents. He takes off the habit of the Order, saying:', **OFF),
      pr('Reddite vota vestra', 'red', 544, note=MI, **OFF), L('R', 'Deinde Psalmum *Laudate Dominum omnes gentes* integrum.', 'Then the whole psalm *O praise the Lord, all ye nations*.', C(544), sh='He says the whole of Psalm 116:', **OFF),
    ] + psalm(PS116, B(131), 'Psalm 116, Laudáte Dóminum omnes gentes', B(131), ref=1, **OFF) + [
      L('R', 'Postea deponet habitum super Altare, vel donet parentibus si voluerit, et dicat:', 'Afterwards he shall lay the habit upon the altar, or give it to the parents if he wishes, and let him say:', C(544), sh='He lays the habit on the altar, or gives it to the parents if he wishes, and says:', **OFF),
      L('V', cue('Adjutorium', ADJ[0]), ADJ[1], C(544), **OFF), L('A', '[+Qui fecit cælum et terram.]', ADJ[3], C(544), **OFF), L('V', cue('Domine exaudi', EXA[0]), EXA[1], C(544), **OFF), L('A', '[+Et clamor meus ad te veniat.]', EXA[3], C(544), **OFF),
      L('V', 'Dominus vobiscum.', DOM[1], C(544), **OFF), L('A', '[+Et cum spiritu tuo.]', DOM[3], C(544), **OFF), orc(C(544), **OFF), pr('Domine Sancte Pater', 'san', 544, **OFF), am(F(98), ref=1, **OFF),
      L('R', 'Deinde omnibus benedicat dicens: *Benedictio,* ut supra.', 'Then let him bless all, saying: *May the blessing*, as above.', C((544, 545)), sh='Then he blesses all, saying:', **OFF), pr('Benedictio', 'bdo', 545, **OFF), am(F(98), ref=1, **OFF),
      L('R', 'Postea aspergat eos Aqua benedicta, et eant in pace.', 'Afterwards let him sprinkle them with holy water, and let them go in peace.', C(545), after='(Miss. loc. pr.)', afteren='(Missal, in its own place)', sh='He sprinkles them with holy water, and they go in peace.', **OFF)]
    return [dict(id='on', la='', en='The clothing', lines=on), dict(id='off', la='', en='Laying aside the habit', lines=off)]


SHORTC = ['What the book shortens', 'The Cæremoniale gives the prayers by their first words only, without accents, and sends for them to the Missal. The psalms stand here whole, from the books named beside them; the rest of each prayer is that of the Formularium of 1913, its accents left out as on the pages of 1869. With the rubrics in full, what is supplied stands in square brackets. The Missal itself we have not compared.']
CHILD = dict(id='child', sw=SWC, editions={
    '1869': dict(label='Cæremoniale, 1869', era='old', book=B69 + ', Part III, article II, § IX', la='De ritu induendi puerum vel puellam ex devotione vel voto habitu Ordinis', about=[SHORTC], parts=child69()),
    '1913': dict(label='Formularium, 1913', era='new', book=B13, la='Ritus induendi puerum, vel puellam, ex devotione, vel voto, habitu Ordinis nostri', about=[], parts=child13())})

# ================================================================ THE ABSOLUTION OF THE TERTIARIES, AND THE PAPAL BLESSING (1913)
SWT = [dict(id='tdo', vals=[['many', ''], ['one', ''], ['papal', '']])]
MANY, ONE, PAP = {'If': 'tdo=many'}, {'If': 'tdo=one'}, {'If': 'tdo=papal'}
CONF = [dict(l, **{'if': 'tdo=many'}) for p in penance.RITE['editions']['1909']['parts'] if p['id'] == 'leo' for l in p['lines'] if l.get('help')]
assert len(CONF) == 4, len(CONF)
CONF[0]['note'] = 'The Formularium prints only “Confíteor etc., Misereátur etc., (Indulgéntiam,) Absolutiónem etc.”. The first two stand here as the Breviary of 1909 prints them at Prime, where they are said to the Prelate.'
ABS1, ABSM = 'May our Lord Jesus Christ, who gave to the blessed Apostle Peter the power of binding and loosing, himself absolve ', ' from every bond of sins, that '
PERE = 'By the most sacred Passion and death of our Lord Jesus Christ, by the prayers and merits of the most blessed Mary ever Virgin, of the blessed Apostles Peter and Paul, of our blessed Father Dominic and of all the Saints, by the authority entrusted to me by the Supreme Pontiffs, I grant '
PERL = 'Per sacratíssimam Passiónem et mortem Dómini Nostri Jesu Christi, précibus et méritis beatíssimæ semper Vírginis Maríæ, beatórum Apostolórum Petri et Pauli, beáti Patris nostri Domínici et ómnium Sanctórum, auctoritáte a Summis Pontifícibus mihi commíssa, plenáriam Indulgéntiam ómnium peccatórum '
SERV = g('servants', 'handmaids')
abso = [
  L('R', 'Tertiarii Ordinis S. P. Dominici possunt consequi Indulgentiam plenariam per modum Absolutionis Generalis diebus istis, Nativitatis D. N. J. C., Paschatis, Pentecostes, SS. Corporis Christi, Immaculatæ Conceptionis, Annuntiationis, Assumptionis et Rosarii beatæ Mariæ V., S. P. Dominici, et S. Catharinæ Senensis.',
    'The Tertiaries of the Order of our holy Father Dominic can gain a plenary indulgence by way of General Absolution on these days: the Nativity of our Lord Jesus Christ, Easter, Pentecost, Corpus Christi, the Immaculate Conception, Annunciation, Assumption and Rosary of the blessed Virgin Mary, our holy Father Dominic, and Saint Catherine of Siena.', F(89),
    sh='The Tertiaries of the Order can gain a plenary indulgence by way of General Absolution on Christmas, Easter, Pentecost, Corpus Christi, the Immaculate Conception, the Annunciation, the Assumption, the Rosary, St Dominic and St Catherine of Siena.', If='tdo=many,one'),
  L('R', 'Sub pœna nullitatis formula adhibenda hæc est:', 'Under pain of nullity, this is the formula to be used:', F(89), sh='This formula must be used, or the absolution is null:', **MANY),
  L('T', 'Intret orátio mea in conspéctu tuo Dómine; inclína aurem tuam ad preces nostras; parce Dómine, parce pópulo tuo, quem redemísti Sánguine tuo pretióso: ne in ætérnum irascáris nobis.',
    'Let my prayer come in before thee, O Lord; incline thy ear to our prayers: spare, O Lord, spare thy people, whom thou hast redeemed with thy precious Blood: be not angry with us for ever.', F(89), lab='Ant.', **MANY),
  L('T', KYR, 'Lord, have mercy. Christ, have mercy. Lord, have mercy.', F(90), **MANY), L('T', PAT, OUR, F(90), note='The book prints only “Pater noster... Et ne nos...”. The words are written out here.', **MANY),
  L('V', 'Et ne nos [+indúcas in tentatiónem.]', 'And lead us not into temptation.', F(90), **MANY), L('A', 'Sed líbera nos a malo.', 'But deliver us from evil.', F(116), ref=1, **MANY),
  L('V', g('Salvos fac servos tuos.', 'Salvas fac ancíllas tuas.'), 'Save thy ' + SERV + '.', F(90), **MANY), L('A', 'Deus meus sperántes in te.', 'Who hope in thee, O my God.', F(90), **MANY),
  L('V', 'Mitte eis Dómine auxílium de sancto.', 'Send them help, O Lord, from the sanctuary.', F(90), **MANY), L('A', 'Et de Sion tuére ' + g('eos', 'eas') + '.', 'And defend them out of Sion.', F(90), **MANY),
  L('V', 'Esto eis Dómine turris fortitúdinis.', 'Be to them, O Lord, a tower of strength.', F(90), **MANY), L('A', 'A fácie inimíci.', 'Against the face of the enemy.', F(90), **MANY),
  L('V', 'Nihil profíciat inimícus in nobis.', 'Let the enemy have no advantage over us.', F(90), **MANY), L('A', 'Et fílius iniquitátis non appónat nocére nobis.', 'Nor the son of iniquity have power to hurt us.', F(90), **MANY),
] + vr(EXA, F(90), **MANY) + vr(DOM, F(90), **MANY) + [ore(F(90), **MANY),
  L('P', 'Deus, cui próprium est miseréri semper et párcere, súscipe deprecatiónem nostram: ut nos et omnes ' + g('fámulos tuos, quos', 'fámulas tuas, quas') + ' delictórum caténa constríngit, miserátio tuæ pietátis cleménter absólvat.',
    'O God, whose property is ever to have mercy and to spare: receive our prayer, that we, and all thy ' + SERV + ' whom the chain of sins doth bind, may be mercifully set free by the pity of thy loving kindness.', F(90), **MANY),
  L('P', 'Exáudi, quæsumus Dómine, súpplicum preces, et confiténtium tibi parce peccátis, ut páriter nobis indulgéntiam tríbuas benígnus et pacem.', 'Hear, we beseech thee, O Lord, the prayers of thy suppliants, and spare the sins of those who confess to thee: that in thy kindness thou mayest grant us both pardon and peace.', F(90), **MANY),
  L('P', 'Ineffábilem nobis Dómine misericórdiam tuam cleménter osténde: ut simul nos et a peccátis ómnibus éxuas, et a pœnis, quas pro his merémur, erípias.', 'Show us in thy clemency, O Lord, thy unspeakable mercy: that thou mayest both strip us of all our sins, and snatch us from the punishments which we deserve for them.', F(90), **MANY),
  L('P', 'Deus, qui culpa offénderis, pœniténtia placáris: preces pópuli tui supplicántis propítius réspice, et flagélla tuæ iracúndiæ, quæ pro peccátis nostris merémur, avérte. Per Christum Dóminum nostrum.',
    'O God, who art offended by sin and appeased by penance: look graciously upon the prayers of thy suppliant people, and turn away the scourges of thy anger, which we deserve for our sins. Through Christ our Lord.', F(91), **MANY), am(F(91), **MANY),
  L('R', 'Dicto deinde *Confíteor* etc., *Misereátur* etc., (*Indulgéntiam,*) *Absolutiónem* etc., Sacerdos prosequitur:', 'Then, when *I confess*, etc., *May almighty God have mercy*, etc., (*Pardon*,) *Absolution*, etc., have been said, the priest goes on:', F(91),
    sh='The Confiteor is said, and the priest answers with *Misereátur* and *(Indulgéntiam,) Absolutiónem*:', **MANY)] + CONF + [
  short('Then the priest goes on:', F(91), **MANY),
  L('F', 'Dóminus noster Jesus Christus, qui beáto Petro Apóstolo dedit potestátem ligándi atque solvéndi, ille vos absólvat ab omni vínculo delictórum, ut habeátis vitam ætérnam et vivátis in sæcula sæculórum.', ABS1 + 'you' + ABSM + 'you may have life everlasting, and live for ever and ever.', F(91), **MANY), am(F(91), **MANY),
  L('F', PERL + 'vestrórum vobis impértior. In nómine Patris ✠, et Fílii, et Spíritus Sancti.', PERE + 'you a plenary indulgence of all your sins. In the name of the Father ✠, and of the Son, and of the Holy Ghost.', F(91), **MANY), am(F(91), **MANY),
  L('R', 'Cum Absolutio datur in Confessionali (et potest dari a quolibet Confessario) formula est hæc:', 'When the absolution is given in the confessional (and it can be given by any confessor), the formula is this:', F(91), sh='In the confessional any confessor can give it, with these words:', **ONE),
  L('F', 'Dóminus noster Jesus Christus, qui beáto Petro Apóstolo dedit potestátem ligándi atque solvéndi, ille te absólvat ab omni vínculo delictórum, ut hábeas vitam ætérnam et vivas in sæcula sæculórum.', ABS1 + 'thee' + ABSM + 'thou mayest have life everlasting, and live for ever and ever.', F((91, 92)), **ONE), am(F(92), **ONE),
  L('F', PERL + 'tuórum tibi impértior. In nómine Patris ✠, et Fílii, et Spíritus Sancti.', PERE + 'thee a plenary indulgence of all thy sins. In the name of the Father ✠, and of the Son, and of the Holy Ghost.', F(92), **ONE), am(F(92), **ONE),
]
papal = [
  L('R', 'Benedictio Papalis cum Indulgentia plenaria, de qua agitur supra pag. 92, non potest amplius impertiri ut antea fiebat Tertiariis sæcularibus O. N., cum de ea nulla fiat mentio in Summario Indulgentiarum Privilegiorum et Indultorum Tertii Ordinis S. P. Dominici a S. Congregat. Indulgentiis Sacrisque Reliquiis præposita die 13 Junii 1906 approbato.',
    'The Papal Blessing with plenary indulgence, which is treated of above, p. 92, can no longer be given, as was done before, to the secular Tertiaries of our Order, since no mention of it is made in the Summary of the Indulgences, Privileges and Indults of the Third Order of our holy Father Dominic, approved on 13 June 1906 by the Sacred Congregation set over Indulgences and holy Relics.', F(131),
    sh='This blessing with its plenary indulgence can no longer be given to the secular Tertiaries of the Order as it was before: the summary of their indulgences, privileges and indults, approved by the Congregation of Indulgences on 13 June 1906, does not mention it.', note='This is said in the appendix which Master Louis Theissling added to the book in 1919. The rite stands here as the book of 1913 has it.', **PAP),
  L('R', 'Præter Absolutiones generales dari potest Tertiariis nostris bis in anno Benedictio Papalis cum Indulgentia plenaria, diebus magnæ solemnitatis ad arbitrium Directoris designandis, dummodo non eodem die et in eodem loco ubi Episcopus, eam impertiat.',
    'Besides the general absolutions, the Papal Blessing with plenary indulgence can be given to our Tertiaries twice a year, on days of great solemnity to be appointed as the Director judges, provided that he does not give it on the same day and in the same place where the Bishop does.', F(92),
    sh='Besides the general absolutions, the book of 1913 allowed it twice a year, on days of great solemnity chosen by the Director, but not on the same day and in the same place as the Bishop gives it.', **PAP),
  L('R', 'Non tamen singulis Tertiariis privatim, sed adunatæ congregationi publice impertienda est; et in locis ubi nulla adest Tertiariorum congregatio, loco Benedictionis Papalis, concessa est Tertiariis facultas duas alias Absolutiones generales privatim recipiendi.',
    'It is not however to be given to single Tertiaries in private, but in public to the congregation gathered together; and in places where there is no congregation of Tertiaries, in place of the Papal Blessing, the Tertiaries have been granted the faculty of receiving in private two other general absolutions.', F(92),
    sh='It was given in public to the assembled congregation, never to one alone in private. Where there was no congregation, the Tertiaries might instead receive two more general absolutions in private.', **PAP),
  L('R', 'Pro Benedictione Papali, Sacerdos, nullis circumstantibus ministris, cum cappa Ordinis, et stola alba (vel superpelliceo et stola si sit Sacerdos sæcularis) ante altare genuflexus, dicat:',
    'For the Papal Blessing, let the priest, with no ministers standing about, wearing the cappa of the Order and a white stole (or a surplice and stole, if he is a secular priest), kneeling before the altar, say:', F((92, 93)),
    sh='The priest, with no servers standing by, in the cappa of the Order and a white stole (a secular priest in surplice and stole), kneels before the altar and says:', **PAP),
] + vr(ADJ, F(93), **PAP) + [L('V', 'Salvum fac pópulum tuum Dómine.', 'Save thy people, O Lord.', F(93), **PAP), L('A', 'Et bénedic hereditáti tuæ.', 'And bless thine inheritance.', F(93), **PAP)] + vr(DOM, F(93), **PAP) + [ore(F(93), **PAP),
  L('P', 'Omnípotens et miséricors Deus, da nobis auxílium de Sancto, et vota pópuli hujus in humilitáte cordis véniam peccatórum poscéntis, tuámque benedictiónem præstolántis et grátiam, cleménter exáudi: déxteram tuam super eum benígnus exténde, ac plenitúdinem divínæ benedictiónis effúnde, qua bonis ómnibus cumulátus felicitátem et vitam consequátur ætérnam. Per Christum Dóminum nostrum.',
    'Almighty and merciful God, grant us help from the sanctuary, and mercifully hear the desires of this people, who in lowliness of heart ask pardon for their sins, and await thy blessing and grace: stretch out over them in kindness thy right hand, and pour forth the fulness of the divine blessing, that, enriched by it with all good things, they may obtain happiness and life everlasting. Through Christ our Lord.', F(93), **PAP), am(F(93), **PAP),
  L('R', 'Postea ad cornu Epistolæ accedat, et unico signo crucis dicat alta voce:', 'Afterwards let him go to the Epistle side, and with a single sign of the cross say aloud:', F(93), sh='Then he goes to the Epistle side, and, making the sign of the cross once only, says aloud:', **PAP),
  L('P', 'Benedícat vos omnípotens Deus, Pater ✠, et Fílius, et Spíritus Sanctus.', 'May almighty God bless you, the Father ✠, and the Son, and the Holy Ghost.', F(93), **PAP), am(F(93), **PAP)]
TERT = dict(id='tertiaries', sw=SWT, editions={'1913': dict(label='Formularium, 1913', era='new', book=B13, la='Formula absolutionis generalis pro Tertiariis O. N.', about=[
    ['In the Breviaries', 'The Breviaries of 1909 and 1924 have the same absolution, with small differences, as a “Blessing with plenary indulgence”: it stands among the Blessings, under “Lay Dominicans”.'], ['In 1869', 'The Cæremoniale (n. 1859, p. 558) says only that the absolution of the Brothers and Sisters of the Third Order has a special form, for which it sends to the Manual.']], parts=[
    dict(id='abs', la='Formula absolutionis generalis pro Tertiariis O. N.', en='The general absolution', lines=abso), dict(id='pap', la='De Benedictione Papali', en='The Papal Blessing', lines=papal)])})
