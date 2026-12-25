"""text.py: the words of the Little Office of Our Lady in the two Breviaries (build.py). Each line as its book prints it; "ut supra" written out."""
import datetime, re, unicodedata
class B24: pass
class B09: pass
X, Y = B24, B09
PC = 'Per Christum Dóminum nostrum.'
def PD(s): return 'Per %sDóminum nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus %s Deus, per ómnia sæcula sæculórum.'
PDX = 'Per Dóminum nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum.'
PEX = PDX.replace('Per Dóminum', 'Per eúmdem Dóminum')
GP = 'Glória Patri, et Fílio, et Spirítui Sancto.'
# ---------------------------------------------------------------- 1924, pp. 140*-146* (pdf 2038-2044)
X.AVE = ('Ave María grátia plena: Dóminus tecum.', 'Benedícta tu in muliéribus, et benedíctus fructus ventris tui Jesus.'); X.AVE_RUB = None
X.GLORIA = 'Glória Patri, et Fílio, et Spirítui Sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.'
X.INV = ('Regem Vírginis Fílium', 'Veníte adorémus.'); X.HY_M = 'Quem terra, pontus, æthera'
X.A_M = 'Benedícta tu in muliéribus, et benedíctus fructus ventris tui.'
X.V_M = ('Diffúsa est grátia in lábiis tuis.', 'Proptérea benedíxit te Deus in ætérnum.')
X.LES = [
 ('Alma Virgo vírginum intercédat pro nobis ad Dóminum.',
  'Sancta María Virgo vírginum, mater et fília Regis regum ómnium, tuum nobis impénde solátium: ut cæléstis regni per te mereámur habére prǽmium, et cum eléctis Dei regnáre in perpétuum.'.replace('ǽ', 'æ'),
  ('Sancta et immaculáta virgínitas, quibus te láudibus éfferam néscio:', 'Quia quem cæli cápere non póterant, tuo grémio contulísti.', 'Benedícta tu in muliéribus, et benedíctus fructus ventris tui.')),
 ('Sancta Dei Génitrix sit nobis auxiliátrix.',
  'Sancta María, piárum piíssima, intercéde pro nobis sanctárum sanctíssima: per te, Virgo, nostra sumat precámina, qui pro nobis ex te natus regnat super æthera: ut sua caritáte nostra deleántur peccámina.',
  ('Beáta es Virgo María, quæ Dóminum portásti creatórem mundi:', 'Genuísti eum, qui te fecit, et in ætérnum pérmanes virgo.', 'Ave María grátia plena: Dóminus tecum.')),
 ('Nos cum prole pia benedícat Virgo María.',
  'Sancta Dei Génitrix, quæ digne meruísti concípere, quem totus orbis nequit comprehéndere, tuo pio intervéntu culpas nostras áblue: ut redémpti perénnis sedem glóriæ per te valeámus scándere, ubi regnas cum eódem Fílio tuo sine témpore.',
  ('Felix namque es sacra Virgo María, et omni laude digníssima:', 'Quia ex te ortus est sol justítiæ, Christus Deus noster.', 'Ora pro pópulo, intérveni pro clero, intercéde pro devóto femíneo sexu: séntiant omnes tuum juvámen, quicúmque célebrant tuam commemoratiónem.', 'Christus Deus noster.'))]
X.TD_RUB = 'Te Deum dicatur semper, quando dicitur in aliis Matutinis, vel ultimum Responsorium usque ad ℣. exclusive repetendum erit; quando in aliis Matutinis repetitur.'
X.V_AL = ('Ora pro nobis sancta Dei Génitrix.', 'Ut digni efficiámur promissiónibus Christi.')
X.PS_L = ['Psalmus 92', 'Psalmus 99', 'Psalmus 62', 'Canticum trium Puerorum', 'Psalmus 148']
X.A_L = 'Post partum virgo invioláta permansísti: Dei Génitrix intercéde pro nobis.'
X.C_L = 'Ego quasi vitis fructificávi suavitátem odóris: et flores mei fructus honóris et honestátis.'
X.HY_L = 'O gloriósa Dómina'; X.V_L = ('Elégit eam Deus, et præelégit eam.', 'Et habitáre eam facit in tabernáculo suo.')
CONC = 'Concéde nos fámulos tuos, quæsumus Dómine Deus, perpétua mentis et córporis salúte gaudére: et gloriósa beátæ Maríæ semper vírginis intercessióne a præsénti liberári tristítia et ætérna pérfrui lætítia. '
ADV = 'Deus, qui de beátæ Maríæ Vírginis útero Verbum tuum, Angelo nuntiánte, carnem suscípere voluísti: præsta supplícibus tuis, ut qui vere eam genitrícem Dei crédimus, ejus apud te intercessiónibus adjuvémur. '
NAT = 'Deus, qui salútis ætérnæ, beátæ Maríæ virginitáte fecúnda, humáno géneri præmia præstitísti: tríbue quæsumus, ut ipsam pro nobis intercédere sentiámus, per quam merúimus auctórem vitæ suscípere: '
# the first prayer of Vespers and Lauds has the shorter ending, the prayers of the Hours the longer (General rubrics 1924, De modo terminandi Orationes: "Item Oratio prima et Orationes intermediæ in Vesperis et Laudibus Officii parvi ...")
X.ORL = {'a': CONC + PC, 's': CONC + PC, 'p': CONC + PC, 'v': ADV + 'Per eúmdem Christum Dóminum nostrum.', 'n': NAT + 'Christum Dóminum nostrum.'}
QT = 'Dóminum nostrum Jesum Christum Fílium tuum: Qui tecum vivit et regnat in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum.'
X.ORT = {'a': CONC + PDX, 's': CONC + PDX, 'p': CONC + PDX, 'v': ADV + PEX, 'n': NAT + QT}
X.BEN = {'a': 'O gloriósa Dei Génitrix, virgo semper María, quæ Dóminum ómnium meruísti portáre, et Regem Angelórum sola virgo lactáre: nostri, quæsumus, pia memoráre, et pro nobis Christum deprecáre: ut tuis fulti patrocíniis, ad cæléstia regna mereámur perveníre.',
         'v': 'Spíritus Sanctus in te descéndet, María: ne tímeas, habébis in útero Fílium Dei, allelúia.',
         'n': 'Génuit puérpera Regem, cui nomen ætérnum: et gáudia matris habens cum virginitátis honóre, nec primam símilem visa est, nec habére sequéntem.',
         'p': 'Beáta Dei génitrix María, virgo perpétua, templum Dómini, sacrárium Spíritus Sancti, tu sola sine exémplo placuísti Dómino nostro Jesu Christo: ora pro pópulo, intérveni pro clero, intercéde pro devóto femíneo sexu, allelúia, allelúia.'}
RC = 'Regína cæli lætáre, allelúia: quia quem meruísti portáre, allelúia, %s, sicut dixit, allelúia: ora pro nobis Deum, allelúia.'
X.MAG = {'a': 'Sancta María succúrre míseris, juva pusillánimes, réfove flébiles, ora pro pópulo, intérveni pro clero, intercéde pro devóto femíneo sexu.',
         'v': 'O Virgo vírginum, quómodo fiet istud? quia nec primam símilem visa es, nec habére sequéntem. Fíliæ Jerúsalem, quid me admirámini? Divínum est mystérium hoc, quod cérnitis.',
         'n': 'O admirábile commércium! Creátor géneris humáni animátum corpus sumens de Vírgine nasci dignátus est: et procédens homo sine sémine, largítus est nobis suam Deitátem.',
         'p': RC % 'resurréxit', 'c': RC % 'jam ascéndit'}
X.CZ, X.CM, X.CS = 'Canticum Zachariæ. Luc. 1', 'Canticum B. Mariæ V. Lucæ 1', 'Canticum Simeonis. Luc. 2'
O_D = 'Deus, qui Ecclésiam tuam beáti Domínici Confessóris tui, Patris nostri, illumináre dignátus es méritis et doctrínis: concéde, ut ejus intercessióne, temporálibus non destituátur auxíliis, et spirituálibus semper profíciat increméntis. ' + PC
O_S = 'Concéde, quæsumus omnípotens Deus: ut ad meliórem vitam Sanctórum tuórum Ordinis nostri exémpla nos próvocent; quátenus quorum memóriam ágimus, étiam actus imitémur. ' + PC
O_O = 'Tríbue, quæsumus Dómine, omnes Sanctos tuos júgiter pro nobis oráre; et eos cleménter exaudíre dignéris. ' + PC
O_P = 'Deus, a quo sancta desidéria, recta consília, et justa sunt ópera; da servis tuis illam, quam mundus dare non potest, pacem: ut et corda nostra mandátis tuis dédita, et hóstium subláta formídine, témpora sint tua protectióne tranquílla. ' + PDX
MO = ('Memoria de omnibus Sanctis', 'Sancti Dei omnes intercédere dignémini pro nostra omniúmque salúte.', 'Oráte pro nobis omnes Sancti Dei.', 'Ut digni efficiámur promissiónibus Christi.', O_O)
MP = ('Memoria de Pace', 'Da pacem, Dómine, in diébus nostris: quia non est álius, qui pugnet pro nobis, nisi tu Deus noster.', 'Fiat pax in virtúte tua.', 'Et abundántia in túrribus tuis.', O_P)
X.MEM_L = [('Memoria de B. Dominico', 'Benedíctus Redémptor ómnium, qui salúti próvidens hóminum, mundo dedit sanctum Domínicum.', 'Lex Dei ejus in corde ipsíus.', 'Et non supplantabúntur gressus ejus.', O_D),
           ('Memoria de Sanctis Ordinis', 'O quam felix glória semper est Sanctórum, quam præclára mérita sunt Prædicatórum! quorum verbo et ópere mundus decorátur, eorúmque múnere mens consolidátur.', 'Exsultábunt sancti in glória.', 'Lætabúntur in cubílibus suis.', O_S), MO, MP]
X.MEM_V = [('Memoria de B. Dominico', 'Magne Pater sancte Domínice, mortis hora nos tecum súscipe, et hic semper nos pie réspice.', 'Os justi meditábitur sapiéntiam.', 'Et lingua ejus loquétur judícium.', O_D),
           ('Memoria de Sanctis Ordinis', 'Christi pia grátia Sanctos sublimávit, quos Patris Domínici Ordo propagávit: nos eórum méritis pétimus juvári, atque suis précibus Deo commendári.', 'Sapiéntiam sanctórum narrent pópuli.', 'Et laudem eórum núntiet ecclésia.', O_S), MO, MP]
X.HY_H = None
MEM_H = ['Meménto salútis auctor,<br> Quod nostri quondam córporis<br> Ex illibáta Vírgine<br> Nascéndo formam súmpseris.', 'María mater grátiæ,<br> Mater misericórdiæ,<br> Tu nos ab hoste prótege,<br> Et hora mortis súscipe.', 'Glória tibi Dómine,<br> Qui natus es de Vírgine,<br> Cum Patre et Sancto Spíritu,<br> In sempitérna sæcula.\nAmen.']
X.MEMENTO = '\n\n'.join(MEM_H)
X.HOR = {
 'Prima': ('Dignáre me laudáre te Virgo sacráta: da mihi virtútem contra hostes tuos.', ['Psalmus 119', 'Psalmus 120', 'Psalmus 121'],
   'Ab inítio, et ante sæcula creáta sum, et usque ad futúrum sæculum non désinam, et in habitatióne sancta coram ipso ministrávi.',
   ('Post partum virgo', 'Invioláta permansísti.', 'Dei Génitrix intercéde pro nobis.'), ('Benedícta tu in muliéribus.', 'Et benedíctus fructus ventris tui.'),
   'Grátiam tuam, quæsumus Dómine, méntibus nostris infúnde: ut qui, Angelo nuntiánte, Christi Fílii tui incarnatiónem cognóvimus, per passiónem ejus, et crucem, ad resurrectiónis glóriam perducámur. ' + PEX),
 'Tertia': ('Gaude María Virgo, cunctas hæreses sola interemísti in univérso mundo.', ['Psalmus 122', 'Psalmus 123', 'Psalmus 124'],
   'Et sic in Sion firmáta sum, et in civitáte sanctificáta simíliter requiévi, et in Jerúsalem potéstas mea.',
   ('Sancta María mater Christi,', 'Audi rogántes sérvulos.', 'Et impetrátam nobis cælitus tu defer indulgéntiam.'), ('Ora pro nobis sancta Dei Génitrix.', 'Ut digni efficiámur promissiónibus Christi.'), None),
 'Sexta': ('In prole mater, in partu virgo, gaude et lætáre Virgo mater Dómini.', ['Psalmus 125', 'Psalmus 126', 'Psalmus 127'],
   'Et radicávi in pópulo honorificáto, et in parte Dei mei heréditas illíus, et in plenitúdine sanctórum deténtio mea.',
   ('Ora pro nobis', 'Sancta Dei Génitrix.', 'Ut digni efficiámur promissiónibus Christi.'), ('Elégit eam Deus, et præelégit eam.', 'Et habitáre eam facit in tabernáculo suo.'),
   'Prótege Dómine fámulos tuos subsídiis pacis: et beátæ Maríæ semper vírginis patrocíniis confidéntes, a cunctis hóstibus redde secúros. ' + PDX),
 'Nona': ('Beáta mater, et intácta virgo, gloriósa Regína mundi, intercéde pro nobis ad Dóminum.', ['Psalmus 128', 'Psalmus 129', 'Psalmus 130'],
   'Quasi cedrus exaltáta sum in Líbano, et quasi cypréssus in monte Sion: quasi palma exaltáta sum in Cades, et quasi plantátio rosæ in Jéricho.',
   ('Elégit eam Deus,', 'Et præelégit eam.', 'Et habitáre eam facit in tabernáculo suo.'), ('Sancta Dei génitrix, virgo semper María.', 'Intercéde pro nobis ad Dóminum Deum nostrum.'),
   'Famulórum tuórum, quæsumus Dómine, delíctis ignósce: ut qui tibi placére de áctibus nostris non valémus, Genitrícis Fílii tui Dómini nostri intercessióne salvémur. ' + PEX)}
X.A_V = 'Sancta Dei génitrix, virgo semper María, intercéde pro nobis ad Dóminum Deum nostrum.'
X.C_V = 'Sicut cinnamómum et bálsamum aromatízans odórem dedi: quasi myrrha elécta dedi suavitátem odóris.'
X.V_V = X.V_AL
X.A_C = 'Virgo María, non est tibi símilis nata in mundo inter mulíeres, florens ut rosa, fragrans sicut lílium: ora pro nobis sancta Dei Génitrix.'
X.C_C = 'Ego mater pulchræ dilectiónis, et timóris, et agnitiónis, et sanctæ spei.'
X.R_C = ('Intercéde pro nobis sancta Virgo vírginum,', 'Mater Dei María.', 'Ut digni efficiámur promissiónibus Christi.')
X.HY_C = 'Virgo singuláris,<br> Inter omnes mitis,<br> Nos culpis solútos<br> Mites fac et castos.\n\nVitam præsta puram,<br> Iter para tutum:<br> Ut vidéntes Jesum<br> Semper collætémur.\n\nSit laus Deo Patri,<br> Summo Christo decus,<br> Spirítui Sancto,<br> Tribus honor unus.\nAmen.'
X.V_C = ('Post partum Virgo invioláta permansísti.', 'Dei Génitrix intercéde pro nobis.')
X.A_N = 'Sub tuum præsídium confúgimus sancta Dei Génitrix: nostras deprecatiónes ne despícias in necessitátibus; sed a perículis cunctis líbera nos semper Virgo benedícta.'
X.ORC = 'Concéde, miséricors Deus, fragilitáti nostræ præsídium: ut qui sanctæ Dei Genitrícis memóriam ágimus; intercessiónis ejus auxílio, a nostris iniquitátibus resurgámus. ' + PEX
X.C_END = None
# ---------------------------------------------------------------- 1909, vol. 1 pp. 159*-174* (pdf 1465-1480) = vol. 2 (pdf 1273-1288)
def lc(s): return s.replace('Spíritus Sancti Deus', 'Spíritus sancti Deus').replace('Spirítui Sancto', 'Spirítui sancto').replace('Sancto Spíritu', 'sancto Spíritu')
Y.AVE = ('Ave María grátia plena, Dóminus tecum.', X.AVE[1])
Y.AVE_RUB = 'Iste ℣. Ave María cum ℟. Benedícta tu dicatur in principio et in fine Horarum, (præterquam in fine Nocturni, in principio Laudum et in fine Completorii). Si tamen aliqua Hora aliam Horam immediate sequitur, prædictus ℣. nonnisi semel inter utramque dicitur.'
Y.GLORIA = lc(X.GLORIA); Y.INV = X.INV; Y.HY_M = X.HY_M; Y.A_M = X.A_M; Y.V_M = X.V_M
Y.LES = [
 (X.LES[0][0], 'Sancta María Virgo vírginum, mater et fília Regis regum ómnium, tuum nobis impénde solátium: ut cæléstis regni per te mereámur habére præmium, et cum eléctis Dei regnáre in perpétuum.',
  ('Sancta et immaculáta virgínitas, quibus te láudibus éfferam néscio:', 'Quia quem cæli cápere non póterant tuo grémio contulísti.', 'Benedícta tu in muliéribus, et benedíctus fructus ventris tui.')),
 (X.LES[1][0], 'Sancta María, piárum piíssima, intercéde pro nobis sanctárum sanctíssima: per te Virgo nostra sumat precámina qui pro nobis ex te natus regnat super æthera: ut sua caritáte nostra deleántur peccámina.',
  ('Beáta es Virgo María, quæ Dóminum portásti creatórem mundi:', 'Genuísti eum qui te fecit, et in ætérnum pérmanes Virgo.', 'Ave María grátia plena, Dóminus tecum.')),
 ('Nos cum Prole pia benedícat Virgo María.', 'Sancta Dei Génitrix, quæ digne meruísti concípere quem totus orbis nequit comprehéndere, tuo pio intervéntu culpas nostras áblue: ut redémpti perénnis sedem glóriæ per te valeámus scándere, ubi regnas cum eódem Fílio tuo sine témpore.',
  ('Felix namque es sacra Virgo María, et omni laude digníssima:', 'Quia ex te ortus est Sol justítiæ, Christus Deus noster.', X.LES[2][2][2], 'Christus Deus noster.'))]
Y.TD_RUB = 'Canticum Te Deum dicatur semper quando in aliis Matutinis dicitur: vel ultimum ℟. usque ad ℣. exclusive repetendum erit, quando in aliis Matutinis repetitur.'
Y.V_AL = X.V_AL; Y.PS_L = ['Psalmus 92', 'Psalmus 99', 'Psalmus 62+66', 'Canticum trium Puerorum (Dan 3)', 'Psalmus 148+149+150']
Y.A_L = 'Post partum Virgo invioláta permansísti: Dei Génitrix intercéde pro nobis.'; Y.C_L = X.C_L; Y.HY_L = X.HY_L; Y.V_L = X.V_L
CONC9 = 'Concéde nos fámulos tuos, quæsumus Dómine Deus, perpétua mentis et córporis salúte gaudére: et gloriósa beátæ Maríæ semper Vírginis intercessióne a præsénti liberári tristítia, et ætérna pérfrui lætítia. '
ADV9 = 'Deus, qui de beátæ Maríæ Vírginis útero Verbum tuum, Angelo nuntiánte, carnem suscípere voluísti: præsta supplícibus tuis ut qui vere eam Genitrícem Dei crédimus, ejus apud te intercessiónibus adjuvémur. '
NAT9 = 'Deus, qui salútis ætérnæ, beátæ Maríæ virginitáte fecúnda, humáno géneri præmia præstitísti: tríbue, quæsumus, ut ipsam pro nobis intercédere sentiámus, per quam merúimus Auctórem vitæ suscípere '
PD9, PE9 = lc(PDX), lc(PEX)
Y.ORL = {'a': CONC9 + PC, 's': CONC9 + PC, 'p': CONC9 + PC, 'v': ADV9 + 'Per eúmdem Christum Dóminum nostrum.', 'n': NAT9 + 'Christum Dóminum nostrum.'}
Y.ORT = {'a': CONC9 + PD9, 's': CONC9 + PD9, 'p': CONC9 + PD9, 'v': ADV9 + PE9, 'n': NAT9.rstrip() + ': Dóminum nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus sancti Deus, per ómnia sæcula sæculórum.'}
Y.BEN = {'a': 'O gloriósa Dei Génitrix, Virgo semper María, quæ Dóminum ómnium meruísti portáre, et Regem angelórum sola Virgo lactáre: nostri, quæsumus, pia memoráre, et pro nobis Christum deprecáre: ut tuis fulti patrocíniis ad cæléstia regna mereámur perveníre.',
         'v': 'Spíritus sanctus in te descéndet María: ne tímeas, habébis in útero Fílium Dei, allelúia.', 'n': X.BEN['n'],
         'p': 'Beáta Dei Génitrix María, Virgo perpétua, templum Dómini, sacrárium Spíritus sancti, tu sola sine exémplo placuísti Dómino nostro Jesu Christo. Ora pro pópulo, intérveni pro clero, intercéde pro devóto femíneo sexu, allelúia, allelúia.'}
Y.MAG = {'a': X.MAG['a'], 'v': 'O Virgo vírginum quómodo fiet istud? Quia nec primam símilem visa es nec habére sequéntem. Fíliæ Jerúsalem quid me admirámini? Divínum est mystérium hoc quod cérnitis.',
         'n': 'O admirábile commércium! Creátor géneris humáni, animátum corpus sumens, de Vírgine nasci dignátus est: et procédens homo sine sémine largítus est nobis suam Deitátem.', 'p': X.MAG['p'], 'c': X.MAG['c']}
Y.CZ, Y.CM, Y.CS = 'Canticum Zachariæ (Luc 1)', 'Canticum B. Mariæ Virginis (Luc 1)', 'Canticum Simeonis (Luc 2)'
D9 = 'Deus, qui Ecclésiam tuam beáti Domínici Confessóris tui, Patris nostri, illumináre dignátus es méritis et doctrínis: concéde ut ejus intercessióne temporálibus non destituátur auxíliis, et spirituálibus semper profíciat increméntis. ' + PC
S9 = 'Concéde, quæsumus omnípotens Deus, ut ad meliórem vitam Sanctórum Ordinis nostri exémpla nos próvocent: quátenus quorum memóriam ágimus étiam actus imitémur. ' + PC
A9 = 'Tríbue, quæsumus Dómine, omnes Sanctos tuos júgiter pro nobis oráre, et eos cleménter exaudíre dignéris. ' + PC
P9 = 'Deus, a quo sancta desidéria, recta consília, et justa sunt ópera, da servis tuis illam, quam mundus dare non potest, pacem: ut et corda nostra mandátis tuis dédita, et hóstium subláta formídine témpora sint tua protectióne tranquílla. ' + PD9
MO9 = ('Memoria omnium Sanctorum',) + MO[1:4] + (A9,); MP9 = ('Memoria de Pace', 'Da pacem Dómine in diébus nostris, quia non est álius qui pugnet pro nobis, nisi tu Deus noster.') + MP[2:4] + (P9,)
Y.MEM_L = [('Memoria S. P. Dominici', 'Benedíctus Redémptor ómnium, qui salúti próvidens hóminum mundo dedit sanctum Domínicum.') + X.MEM_L[0][2:4] + (D9,),
           ('Memoria Sanctorum Ordinis Prædicatorum', 'O quam felix glória semper est Sanctórum, quam præclára mérita sunt Prædicatórum, quorum verbo et ópere mundus decorátur, eorúmque múnere mens consolidátur!', 'Exsultábunt Sancti in glória.', 'Lætabúntur in cubílibus suis.', S9), MO9, MP9]
Y.MEM_V = [('Memoria S. P. Dominici', 'Magne Pater sancte Domínice mortis hora nos tecum súscipe, et hic semper nos pie réspice.') + X.MEM_V[0][2:4] + (D9,),
           ('Memoria Sanctorum Ordinis Prædicatorum', X.MEM_V[1][1], 'Sapiéntiam Sanctórum narrent pópuli.', 'Et laudem eórum núntiet ecclésia.', S9), MO9, MP9]
Y.HY_H = None; Y.MEMENTO = lc(X.MEMENTO).replace('salútis auctor', 'salútis Auctor')
Y.HOR = {
 'Prima': X.HOR['Prima'][:3] + (('Post partum Virgo', 'Invioláta permansísti.', 'Dei Génitrix intercéde pro nobis.'), X.HOR['Prima'][4],
   'Grátiam tuam, quæsumus Dómine, méntibus nostris infúnde: ut qui, Angelo nuntiánte, Christi Fílii tui Incarnatiónem cognóvimus, per Passiónem ejus et Crucem ad resurrectiónis glóriam perducámur. ' + PE9),
 'Tertia': X.HOR['Tertia'][:3] + (('Sancta María Mater Christi,', 'Audi rogántes sérvulos.', 'Et impetrátam nobis cælitus tu defer indulgéntiam.'), X.HOR['Tertia'][4], None),
 'Sexta': ('In prole Mater, in partu Virgo, gaude et lætáre Virgo Mater Dómini.',) + X.HOR['Sexta'][1:5] + ('Prótege Dómine fámulos tuos subsídiis pacis, et beátæ Maríæ semper Vírginis patrocíniis confidéntes a cunctis hóstibus redde secúros. ' + PD9,),
 'Nona': ('Beáta Mater, et intácta Virgo, gloriósa Regína mundi, intercéde pro nobis ad Dóminum.',) + X.HOR['Nona'][1:4] + (('Sancta Dei Génitrix, Virgo semper María.', 'Intercéde pro nobis ad Dóminum Deum nostrum.'),
   'Famulórum tuórum, quæsumus Dómine, delíctis ignósce: ut qui tibi placére de áctibus nostris non valémus, Genitrícis Fílii tui Dómini nostri intercessióne salvémur: Qui tecum vivit et regnat in unitáte Spíritus sancti Deus, per ómnia sæcula sæculórum.')}
Y.A_V = 'Sancta Dei Génitrix, Virgo semper María, intercéde pro nobis ad Dóminum Deum nostrum.'
Y.C_V = 'Sicut cinnamómum, et bálsamum aromatízans odórem dedi: quasi myrrha elécta dedi suavitátem odóris.'
Y.V_V = X.V_V
Y.A_C = 'Virgo María, non est tibi símilis nata in mundo inter mulíeres: florens ut rosa, fragrans sicut lílium: ora pro nobis sancta Dei Génitrix.'
Y.C_C = X.C_C; Y.R_C = X.R_C; Y.HY_C = lc(X.HY_C); Y.V_C = X.V_C; Y.A_N = X.A_N
Y.ORC = 'Concéde miséricors Deus fragilitáti nostræ præsídium: ut qui sanctæ Dei Genitrícis memóriam ágimus, intercessiónis ejus auxílio a nostris iniquitátibus resurgámus. ' + PE9
Y.C_END = 'Omisso ℣. Ave María, immediate post Benedicámus Dómino sequitur Ant. Salve Regína.'
# ---------------------------------------------------------------- English: only the lines that stand nowhere in the Offices (AI English)
# the Gradual Psalms: both books read on the page images 25 Dec 2026 (1924 pdf 2037-2038, 1909 vol. 1 pdf 1464-1465); the words are the same in both
REQ = 'Réquiem ætérnam dona eis Dómine: * et lux perpétua lúceat eis.'
GRAD = [
 ('Hi quinque Psalmi dicantur sub uno Réquiem.', (119, 120, 121, 122, 123), 'A porta ínferi.', 'Erue Dómine ánimas eórum.',
  'Absólve, quæsumus Dómine, ánimas famulórum famularúmque tuárum ab omni vínculo delictórum: ut in resurrectiónis glória inter Sanctos et eléctos tuos resuscitáti respírent. Per Christum Dóminum nostrum.'),
 ('Hi alii quinque Psalmi dicantur singuli cum Glória Patri.', (124, 125, 126, 127, 128), 'Memor esto congregatiónis tuæ.', 'Quam possedísti ab inítio.',
  'Deus, cui próprium est miseréri semper et párcere, súscipe deprecatiónem nostram: ut quos delictórum caténa constríngit miserátio tuæ pietátis cleménter absólvat. Per Christum Dóminum nostrum.'),
 ('Isti alii quinque Psalmi dicantur singuli cum Glória Patri.', (129, 130, 131, 132, 133), 'Salvos fac servos tuos et ancíllas tuas.', 'Deus meus sperántes in te.',
  'Præténde Dómine fámulis et famulábus tuis déxteram cæléstis auxílii: ut te toto corde perquírant, et quæ digne póstulant assequántur. Per Christum Dóminum nostrum.')]
B24.G_WHEN = 'Psalmi Graduales, qui antea dicebantur, quando Sabbato fiebat Officium votivum B. M. V.'                                         # 1924 p. 139*
B09.G_WHEN = 'Recitandi sunt die Sabbato (a Fratribus stantibus in Dormitorio ante Matutinum diei) quando fit Festum Votivum de B. Maria Virgine hac die assignatum. ⟨333⟩'       # Cæremoniale 1869 n. 333
HEAD = {'<h>%s</h>' % a: '<h>%s</h>' % b for a, b in {
 'In Nocturno': 'At the Nocturn', 'Memoria de B. Dominico': 'Memoria of Blessed Dominic', 'Memoria de Sanctis Ordinis': 'Memoria of the Saints of the Order', 'Memoria de omnibus Sanctis': 'Memoria of All Saints',
 'Memoria de Pace': 'Memoria for Peace', 'Memoria S. P. Dominici': 'Memoria of our holy Father Dominic', 'Memoria Sanctorum Ordinis Prædicatorum': 'Memoria of the Saints of the Order of Preachers',
 'Memoria omnium Sanctorum': 'Memoria of All Saints', 'Quinque primi Psalmi': 'The first five Psalms', 'Alii quinque Psalmi': 'The next five Psalms', 'Ultimi quinque Psalmi': 'The last five Psalms'}.items()}
E1 = "Through %sour Lord Jesus Christ thy Son, who liveth and reigneth with thee in the unity of the Holy Ghost, God, world without end."
EC = "Through Christ our Lord."
EN = {
 '<n>%s</n>' % B24.G_WHEN: '<n>The Gradual Psalms, which were formerly said when the votive Office of the Blessed Virgin Mary was kept on Saturday.</n>',
 '<n>%s</n>' % B09.G_WHEN: '<n>They are to be recited on Saturday (by the Friars standing in the Dormitory before the Matins of the day) when the Votive Feast of the Blessed Virgin Mary assigned to that day is kept. ⟨333⟩</n>',
 '<n>%s</n>' % GRAD[0][0]: '<n>Let these five psalms be said under one Requiem.</n>',
 '<n>%s</n>' % GRAD[1][0]: '<n>Let these other five psalms be said each with Glory be to the Father.</n>',
 '<n>%s</n>' % GRAD[2][0]: '<n>Let these other five psalms be said each with Glory be to the Father.</n>',
 GRAD[2][4]: 'Stretch forth, O Lord, to thy servants and handmaids the right hand of heavenly help: that they may seek thee with their whole heart, and obtain what they worthily ask. Through Christ our Lord.',
 GRAD[0][4]: 'Absolve, we beseech thee, O Lord, the souls of thy servants and handmaids from every bond of their sins: that in the glory of the resurrection, raised up among thy Saints and Elect, they may breathe again. Through Christ our Lord.',
 '<r>Ant.</r> Regem Vírginis Fílium * Veníte adorémus.': '<r>Ant.</r> The King, the Virgin\u2019s Son, * Come, let us adore.',
 '<r>Ant.</r> Regem Vírginis Fílium Veníte adorémus.': '<r>Ant.</r> The King, the Virgin\u2019s Son, come, let us adore.',
 '<r>℟.</r> Benedícta tu in muliéribus, et benedíctus fructus ventris tui Jesus.': '<r>℟.</r> Blessed art thou among women, and blessed is the fruit of thy womb, Jesus.',
 X.LES[0][1] + ' Tu autem Dómine miserére nostri.': 'Holy Mary, Virgin of virgins, mother and daughter of the King of all kings, bestow thy comfort upon us: that through thee we may be found worthy to have the reward of the heavenly kingdom, and to reign with the elect of God for ever. But thou, O Lord, have mercy on us.',
 X.LES[1][1] + ' Tu autem Dómine miserére nostri.': 'Holy Mary, of the loving the most loving, of the holy the most holy, intercede for us: through thee, O Virgin, may he receive our prayers, who for us was born of thee and reigneth above the heavens: that by his charity our sins may be blotted out. But thou, O Lord, have mercy on us.',
 Y.LES[1][1] + ' Tu autem Dómine miserére nostri.': 'Holy Mary, of the loving the most loving, of the holy the most holy, intercede for us: through thee, O Virgin, may he receive our prayers, who for us was born of thee and reigneth above the heavens: that by his charity our sins may be blotted out. But thou, O Lord, have mercy on us.',
 X.LES[2][1] + ' Tu autem Dómine miserére nostri.': 'Holy Mother of God, who wast found worthy to conceive him whom the whole world cannot contain, by thy loving intercession wash away our faults: that, redeemed by thee, we may be able to climb to the seat of everlasting glory, where thou reignest with that same Son of thine, time without end. But thou, O Lord, have mercy on us.',
 Y.LES[2][1] + ' Tu autem Dómine miserére nostri.': 'Holy Mother of God, who wast found worthy to conceive him whom the whole world cannot contain, by thy loving intercession wash away our faults: that, redeemed by thee, we may be able to climb to the seat of everlasting glory, where thou reignest with that same Son of thine, time without end. But thou, O Lord, have mercy on us.',
 '<r>℣.</r> ' + X.LES[2][2][2]: '<r>℣.</r> Pray for the people, plead for the clergy, intercede for the devout sex of women: may all feel thy help, whoever celebrate thy commemoration.',
 '<n>' + X.TD_RUB + '</n>': '<n>The Te Deum is always said when it is said at the other Matins; or the last responsory is to be repeated up to the ℣. exclusive, when it is repeated at the other Matins.</n>',
 '<n>' + Y.TD_RUB + '</n>': '<n>The Canticle Te Deum is always said when it is said at the other Matins; or the last ℟. is to be repeated up to the ℣. exclusive, when it is repeated at the other Matins.</n>',
 '<n>' + Y.AVE_RUB + '</n>': '<n>This ℣. Hail Mary, with the ℟. Blessed art thou, is said at the beginning and at the end of the Hours (except at the end of the Nocturn, at the beginning of Lauds and at the end of Compline). But if one Hour follows another at once, the said ℣. is said only once between the two.</n>',
 '<n>' + Y.C_END + '</n>': '<n>The ℣. Hail Mary is left out, and immediately after Benedicamus Domino follows the Ant. Salve Regina.</n>',
 '<r>℣.</r> Lex Dei ejus in corde ipsíus.': '<r>℣.</r> The law of his God is in his heart.',
 '<r>℟.</r> Et non supplantabúntur gressus ejus.': '<r>℟.</r> And his steps shall not be supplanted.',
 '<r>℣.</r> Benedícta tu in muliéribus.': '<r>℣.</r> Blessed art thou among women.',
 '<r>℟.</r> Et benedíctus fructus ventris tui.': '<r>℟.</r> And blessed is the fruit of thy womb.',
 '<r>℣.</r> Os justi meditábitur sapiéntiam.': '<r>℣.</r> The mouth of the just shall meditate wisdom.',
 '<r>℟.</r> Et lingua ejus loquétur judícium.': '<r>℟.</r> And his tongue shall speak judgment.',
 '<r>℟.</r> Intercéde pro nobis sancta Virgo vírginum, * Mater Dei María.': '<r>℟.</r> Intercede for us, holy Virgin of virgins, * Mary, Mother of God.',
 '<r>℟.</r> Mater Dei María.': '<r>℟.</r> Mary, Mother of God.',
 X.C_C: 'I am the mother of fair love, and of fear, and of knowledge, and of holy hope.',
 X.C_V: 'I gave a sweet smell like cinnamon and aromatical balm: I yielded a sweet odour like the best myrrh.', Y.C_V: 'I gave a sweet smell like cinnamon and aromatical balm: I yielded a sweet odour like the best myrrh.',
 '<r>Ant.</r> ' + MP[1]: '<r>Ant.</r> Give peace in our days, O Lord: for there is none other that fighteth for us, but only thou, our God.',
 '<r>Ant.</r> ' + MP9[1]: '<r>Ant.</r> Give peace in our days, O Lord: for there is none other that fighteth for us, but only thou, our God.',
 '<r>Ant.</r> Sancti Dei omnes intercédere dignémini pro nostra omniúmque salúte.': '<r>Ant.</r> All ye Saints of God, vouchsafe to intercede for our salvation and that of all.',
 '<r>Ant.</r> ' + X.MAG['a']: '<r>Ant.</r> Holy Mary, help the wretched, aid the faint-hearted, comfort the sorrowful, pray for the people, plead for the clergy, intercede for the devout sex of women.',
 '<r>Ant.</r> ' + X.MEM_V[1][1]: '<r>Ant.</r> The loving grace of Christ hath raised on high the Saints whom the Order of our Father Dominic hath brought forth: we beg to be aided by their merits, and by their prayers to be commended to God.',
 '<r>Ant.</r> ' + X.MAG['c']: '<r>Ant.</r> Queen of heaven, rejoice, alleluia: for he whom thou didst merit to bear, alleluia, hath now ascended, as he said, alleluia. Pray for us to God, alleluia.',
}
for q in (X, Y):
    EN['<r>Ant.</r> ' + q.BEN['a']] = '<r>Ant.</r> O glorious Mother of God, Mary ever Virgin, who wast found worthy to bear the Lord of all, and alone, a Virgin, to give suck to the King of Angels: remember us, we beseech thee, in thy kindness, and pray to Christ for us: that, upheld by thy patronage, we may be worthy to come to the heavenly kingdom.'
    EN['<r>Ant.</r> ' + q.MEM_L[1][1]] = '<r>Ant.</r> O how happy is ever the glory of the Saints, how renowned are the merits of the Preachers! by whose word and work the world is adorned, and by whose gift the soul is comforted.'
    EN[q.MEM_L[1][4]] = 'Grant, we beseech thee, almighty God, that the examples of the Saints of our Order may stir us to a better life: that we may also imitate the deeds of those whose memory we keep. ' + EC
    EN[q.MEM_L[2][4]] = 'Grant, we beseech thee, O Lord, that all thy Saints may ever pray for us, and vouchsafe in thy mercy to hear them. ' + EC
    EN[q.MEM_L[3][4]] = 'O God, from whom are holy desires, right counsels and just works, give to thy servants that peace which the world cannot give: that our hearts being devoted to thy commandments, and the fear of our enemies being taken away, our times may be peaceful under thy protection. ' + E1 % ''
    EN[q.ORC] = 'Grant, O merciful God, protection to our weakness: that we who keep the memory of the holy Mother of God may by the help of her intercession rise again from our sins. ' + E1 % 'the same '
EN[X.HOR['Nona'][5]] = 'Forgive, we beseech thee, O Lord, the sins of thy servants: that we, who are not able to please thee by our own deeds, may be saved by the intercession of the Mother of thy Son our Lord. ' + E1 % 'the same '
EN[Y.HOR['Nona'][5]] = 'Forgive, we beseech thee, O Lord, the sins of thy servants: that we, who are not able to please thee by our own deeds, may be saved by the intercession of the Mother of thy Son our Lord: Who liveth and reigneth with thee in the unity of the Holy Ghost, God, world without end.'
# the prayers of the season: one English for Lauds, Vespers and Terce, each with the ending of its Latin
SEAS = {'a': 'Grant us thy servants, we beseech thee, O Lord God, to rejoice in continual health of mind and body: and by the glorious intercession of blessed Mary ever Virgin, to be delivered from present sorrow and to enjoy eternal gladness. ',
        'v': 'O God, who didst will that thy Word should take flesh from the womb of the blessed Virgin Mary at the message of an Angel, grant to thy suppliants: that we who believe her to be truly the Mother of God, may be helped by her intercession with thee. ',
        'n': 'O God, who by the fruitful virginity of blessed Mary hast bestowed upon mankind the rewards of eternal salvation: grant, we beseech thee, that we may feel her intercession for us, through whom we were made worthy to receive the Author of life, '}
for q in (X, Y):
    for z in 'avn':
        EN[q.ORL[z]] = SEAS[z] + {'a': EC, 'v': 'Through the same Christ our Lord.', 'n': 'Christ our Lord.'}[z]
        EN[q.ORT[z]] = SEAS[z] + {'a': E1 % '', 'v': E1 % 'the same ', 'n': 'our Lord Jesus Christ thy Son, who liveth and reigneth with thee in the unity of the Holy Ghost, God, world without end.'}[z]
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower().replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i')
def key(a): return re.sub(r'[^a-z]', '', fold(re.sub(r'<[^>]*>', '', re.sub(r'<r>[^<]*</r>', '', a)))).replace('alleluia', '')
def resign(la, en):
    """the English found under another sign (Ant., ℣., ℟.): with the sign of this line"""
    m = re.match(r'(<r>[^<]*</r> )?', la).group(0); return ('<r>Blessing.</r> ' if m == '<r>Benedictio.</r> ' else m) + re.sub(r'^<r>[^<]*</r> ', '', en)
# The invitatory psalm, the two hymns "Quem terra" and "O gloriosa", "Ave maris stella" and the Te Deum are taken from the Office of 1909 on the site; this book sets some stops
# and capitals of them otherwise here. Read on the page images of vol. 1 pp. 159*, 160*, 162*, 163*, 171* (pdf 1465, 1466, 1468, 1469, 1477), 25 Dec 2026.
X.OWN = []; X.DOM_RUB = ''
Y.DOM_RUB = 'Si in conventu fiat Officium votivum aut Memoria S. P. Dominici, non tamen intermittitur Memoria ejus in Officio quotidiano B. Mariæ V.'          # pp. 164*, 172*
EN['<n>' + Y.DOM_RUB + '</n>'] = '<n>If a votive Office or a Memoria of our holy Father Dominic is made in the convent, his Memoria is nevertheless not left out in the daily Office of the Blessed Virgin Mary.</n>'
Y.OWN = [
 ('Veníte, exsultémus Dómino: jubilémus', 'Veníte, exsultémus Dómino, jubilémus'), ('manus ejus: veníte adorémus, et procidámus ante Deum: plorémus', 'manus ejus. Veníte adorémus, et procidámus ante Deum, plorémus'),
 ('Hódie, si vocem', 'Hódie si vocem'), ('patres vestri, probavérunt, et vidérunt', 'patres vestri, probavérunt et vidérunt'), ('vias meas: quibus jurávi', 'vias meas, quibus jurávi'),
 ('Cui luna, sol et ómnia', 'Cui luna, sol, et ómnia'), ('Beata mater múnere<br>', 'Beáta mater múnere,<br>'), ('Beata cæli núntio,<br> Fecúnda sancto Spíritu:', 'Beáta cæli núntio,<br> Fecúnda sancto Spíritu,'),
 ('Maria, mater grátiæ', 'María mater grátiæ'), ('Maria Mater grátiæ', 'María Mater grátiæ'), ('lumen cæcis:<br> Mala', 'lumen cæcis,<br> Mala'), ('te preces,<br> Qui', 'te preces<br> Qui'),
 ('tibi cæli, et univérsæ Potestátes.', 'tibi cæli et univérsæ Potestátes,'), ('Séraphim, * incessábili', 'Séraphim * incessábili'), ('Dei sedes, * in glória', 'Dei sedes * in glória'),
 ('Dignáre, Dómine, die isto', 'Dignáre Dómine die isto'), ('Miserére nostri, Dómine: *', 'Miserére nostri Dómine: *'), ('misericórdia tua, Dómine, super', 'misericórdia tua Dómine super'), ('In te, Dómine, sperávi', 'In te Dómine sperávi')]
# (the doxology of "Quem terra" has no comma after "Spíritu", p. 160*; that of "O gloriosa" has one, p. 163*)
Y.OWN_M = [('Cum Patre et sancto Spíritu,<br>', 'Cum Patre et sancto Spíritu<br>')]; X.OWN_M = []

def when(DAY, easter):
    """for each day two letters, for Matins to None and for Vespers and Compline: is the daily Office of Our Lady said? (1909: § XXXVII, p. lxiij; § XIV n. 4; § XXI n. 10. Cæremoniale 1869, nn. 316-317.)
    D it is said. Left out, but whoever wishes may say it alone (n. 317): s Sunday, o within a solemn octave or on its day, u Duplex and above, t octave day of three lessons, m feast of Our Lady,
    n from Christmas to the morrow of the octave of the Epiphany, p the octave of Easter. Left out without that word: v the Vigils of Christmas and of the Epiphany, h from Vespers of the Wednesday
    of Holy Week to Holy Saturday, g Our Lady's Saturday (then the Gradual Psalms, n. 333), M the Simplex octaves of Our Lady when the Office is of her."""
    one = datetime.timedelta(1); D = datetime.date; out = {}
    rank = lambda t: t.split('~')[-1].strip()
    high = lambda t: 'Octavam Simplicem' not in t and bool(re.search(r'[Dd]uplex|Solemn|Novem|Octavam', rank(t)) or re.search(r'infra Oct|In Octava|Commemorátio Ómnium', t))
    mary = lambda t: bool(re.search(r'B\. Mar[ií]æ Virg|B\. M\. V|Compassio B\. Mari|Mariæ Virginis in Sabbato', t)) and not re.search('Sponsi B|Matris B|Patris B', t)
    def solemn(d):
        k = (d - easter(d.year)).days; y = d.year; r = D(y, 10, 1)
        while r.weekday() != 6: r += one
        spans = [(D(y, 12, 8), 7), (D(y, 6, 29), 7), (D(y, 8, 4), 7), (D(y, 8, 15), 7), (D(y, 8, 28), 7), (D(y, 10, 4), 7), (D(y, 11, 1), 7), (D(y, 4, 30), 7), (D(y, 3, 7), 7), (D(y, 3, 19), 7), (r, 7)]
        return (any(0 <= (d - a).days <= n for a, n in spans) and not -7 <= k < 0) or 39 <= k <= 67
    def why(t):   # what the Office of that title makes of it, outside octaves
        if 'Mariæ Virginis in Sabbato' in t: return 'g'
        if mary(t): return 'm' if high(t) else 'M'
        if re.search(r'[Dd]uplex|Solemn', rank(t)): return 'u'
        if re.search(r'In Octava', t): return 'o' if 'Solem' in t else 't'
        return 'u' if high(t) else ''
    for x in sorted(DAY):
        d = D.fromisoformat(x); t = DAY[x][0][0]; tv = DAY[x][1][0] if DAY[x][1] else ''; k = (d - easter(d.year)).days; md = (d.month, d.day); sun = d.weekday() == 6
        if md in ((12, 24), (1, 5)): a = 'v'
        elif -3 <= k <= -1: a = 'h'
        elif md >= (12, 25) or md <= (1, 14): a = 'n'
        elif sun: a = 's'
        elif 1 <= k <= 6: a = 'p'
        elif k == 48: a = 'D'
        else: a = why(t) or ('o' if solemn(d) else 'D'); a = 'o' if a == 'g' and solemn(d) else a
        e = tv or t; adv = re.match(r'Dominica', e) and d.weekday() == 5 and (re.search('Adventus', e) or -63 <= k + 1 < 0)
        if -4 <= k <= -1: b = 'h'
        elif md >= (12, 24) or md <= (1, 14): b = 'n'
        elif sun: b = 's'
        elif 1 <= k <= 6: b = 'p'
        elif adv: b = 'D'                                             # the solemnity of the octave is interrupted (n. 317); outside octaves it is said anyway
        else: b = why(e) or ('o' if solemn(d) else 'D')
        out[x] = a + b
    return out
