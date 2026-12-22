# The Commendation of the soul of a dying friar or sister, and what is said when the soul has departed: the text of both editions, line by line (read by tools/rites/build.py).
# The Latin was read on the page images: Processionarium of 1913, pp. 174-188 (pdf = page + 16), and of 1930, pp. 170-186 (double pages, pdf = (even page + 26) / 2);
# the chapter for seculars, whole: 1913 pp. 212-221, 1930 pp. 210-219 (its Protestations and prayers may be read to a dying friar or sister too: 1913 p. 178, 1930 p. 174).
# It ends where the books say "Et hic Commendationis finitur Officium"; the carrying of the body to the church follows there (the burial).
# The marks and keys are those explained in anointing.py. More: dyp = who is dying, rel (a friar or a sister) | sec (a lay person: the books' chapter "De Commendatione Animæ pro sæcularibus personis");
#   prot = the Protestations and the long prayers, yes or no; {N} the name in the accusative, {Ng} in the genitive, {Nn} in the nominative (all of the dying person); ⁎ = the middle of a psalm verse.
#   The rite is for one person: a token has the forms {friar|sister|lay man|lay woman}. For a lay person js/rites.js puts the parts in the order of the book's chapter: que, prot, ago, bmv, then lit, lor, pro ... ("ut supra").
# The psalms are in psalms_sick.txt (sick_psalms.py): Psalm 113 as the Processionals print it; Psalms 114-118, which they only name, from the Breviary of the same edition.
import re
from anointing import E as A, PER_EN, EN_DOM
from sick_psalms import PS, psalm, star

SW = [dict(id='dyp', label='The dying person is', vals=[['rel', 'a friar or a sister'], ['sec', 'a lay person']], dflt='rel'),
      dict(id='prot', label='Protestations and prayers', vals=[['no', 'not read'], ['yes', 'read']], dflt='yes')]
def m(a, b): return '{%s|%s|%s|%s}' % (a, b, a, b)
FR, HE, HIM, HIS = '{friar|sister|man|woman}', m('he', 'she'), m('him', 'her'), m('his', 'her')
FRS, PRI = '{friars|sisters|friars|friars}', '{the Prior|the Prioress|the Prior|the Prior}'   # the community: of a lay person, the friars

# ---------------------------------------------------------------- the long Latin texts, each edition by itself: key: (page or pages, text)
T13 = {
 'r0': (174, (
   'Cum Frater penitus morti appropinquaverit, crebris ictibus pulsetur tabella in Claustro, et in aliis locis, si necesse fuerit. Et statim Fratres, ubicumque fuerint, accurrant omnes ad morientem, '
   'dicentes: *Credo in Deum.* etc., et prosequantur totum, tam alte ut possit audiri, repetendo quousque ad Infirmum pervenerint. Et si nox fuerit, provideat Sacrista quod candelæ accendantur in via qua '
   'itur ad Infirmariam: Custodes tamen remaneant in Ecclesia, in Dormitorio et in Claustro, si necesse fuerit. Sacrista autem deferat Prælato Stolam et Collectarium; et mittat Fratres qui deferant '
   'Crucem, si ibi non fuerit, et Aquam benedictam.')),
 'r1': ((174, 175), (
   'Si Fratres ad refectionem sederint, et fuerint in principio refectionis, vel in medio, audito signo, velociter exeant omnes, et non dicatur: *Tu autem...,* Refectorario ad custodiam Refectorii '
   'remanente. Si vero sint circa finem refectionis, innuente Priore dicatur: *Tu autem.* Et dicto breviter Versu *Confiteántur.*, vel *Memóriam.*, subjungente Hebdomadario *Agimus tibi grátias.*, vel '
   '*Benedíctus Deus in donis.*, etc., absque Psalmo, statim exeant dicentes: *Credo in Deum.*, ut supra. Si autem in Oratorio fuerint ad Missam, vel canonicas Horas, prius exeant illi quibus ipse Prior '
   'innuerit: ceteri vero, complentes inceptum, sequantur illos. Qui autem primi ad morientem venerint, statim incipiant Litanias: quas legat Sacerdos cum Stola, et ceteri respondeant, hoc modo:')),
 'conserv': ((177, 178), (
   'Omnípotens sempitérne Deus, conservátor animárum, qui quos díligis, córripis, et quos récipis, pie ad emendatiónem coérces: te invocámus, Dómine, ut {Fámulo tuo, qui|Fámulæ tuæ, quæ|Fámulo tuo, '
   'qui|Fámulæ tuæ, quæ} in córpore pátitur membrórum debilitátem, grátiam tuam conférre dignéris, ut in hora éxitus sui de córpore, absque mortális peccáti mácula, tibi Datóri próprio per manus sanctórum '
   'Angelórum tuórum ejus ánima repræsentári mereátur. Per Christum Dóminum[+ nostrum].')),
 'r2': (178, (
   'Finitis Litaniis, si Frater vel Soror adhuc vixerit, poterunt ei a Patre Sacerdote legi Protestationes, quæ habentur inferius, in Commendatione animæ sæcularium personarum, et recitari ab eodem '
   'Orationes, quæ similiter sunt notatæ infra una cum Passionibus Domini, vel omnes, vel aliquæ illarum sicut necesse fuerit; et cum viderit Infirmum signis evidentibus morti proximum, intermittens '
   'Passiones, dicat sequentem Commendationem animæ, quæ est secundum usum Romanæ Ecclesiæ; et si moriens femina fuerit, mutentur masculina verba in feminina, ubi de ea mentio occurrerit.')),
 'prof': (178, (
   'Proficíscere, ánima christiána, de hoc mundo: In nómine Dei Patris ✠ omnipoténtis, qui te creávit. In nómine Jesu ✠ Christi Fílii Dei vivi, qui pro te passus est. In nómine Spíritus ✠ sancti, qui in '
   'te effúsus est. In nómine Angelórum et Archangelórum. In nómine Thronórum et Dominatiónum. In nómine Principátuum et Potestátum. In nómine Chérubim et Séraphim. In nómine Patriarchárum et Prophetárum. '
   'In nómine sanctórum Apostolórum et Evangelistárum. In nómine sanctórum Mártyrum et Confessórum. In nómine sanctórum Monachórum et Eremitárum. In nómine sanctárum Vírginum, et ómnium Sanctórum et '
   'Sanctárum Dei. Hódie sit in pace locus tuus, et habitátio tua in sancta Sion. Per eúmdem Christum Dóminum nostrum.')),
 'miser': ((178, 179), (
   'Deus miséricors, Deus clemens, Deus qui secúndum multitúdinem miseratiónum tuárum peccáta pœniténtium deles, et præteritórum críminum culpas vénia remissiónis evácuas: réspice propítius super {hunc '
   'fámulum tuum|hanc fámulam tuam|hunc fámulum tuum|hanc fámulam tuam} {N}, et remissiónem ómnium peccatórum suórum tota cordis confessióne poscéntem, deprecátus exáudi. Rénova in {eo|ea|eo|ea}, piíssime '
   'Pater, quidquid terréna fragilitáte corrúptum, vel quidquid diabólica fraude violátum est, et unitáti córporis Ecclésiæ membrum redemptiónis annécte. Miserére, Dómine, gemítuum, miserére lacrimárum '
   'ejus; et non habéntem fidúciam, nisi in tua misericórdia, ad tuæ sacraméntum reconciliatiónis admítte. Per Christum Dóminum[+ nostrum].')),
 'comm': ((179, 180), (
   'Comméndo te omnipoténti Deo, {caríssime Frater|caríssima Soror|caríssime Frater|caríssima Soror}, et ei, cujus es creatúra, commítto: ut cum humanitátis débitum morte interveniénte persólveris, ad '
   'Auctórem tuum, qui te de limo terræ formáverat, revertáris. Egrediénti ítaque ánimæ tuæ de córpore spléndidus Angelórum cœtus occúrrat: judex Apostolórum tibi senátus advéniat: candidatórum tibi '
   'Mártyrum triumphátor exércitus óbviet, liliáta rutilántium te Confessórum turma circúmdet: jubilántium te Vírginum chorus excípiat, et beátæ quiétis in sinu Patriarchárum te compléxus astríngat: mitis '
   'atque festívus Christi Jesu tibi aspéctus appáreat, qui te inter assisténtes sibi júgiter interésse decérnat. Ignóres omne quod horret in ténebris, quod stridet in flammis, quod crúciat in torméntis. '
   'Cedat tibi tetérrimus Sátanas cum satellítibus suis: in advéntu tuo, te comitántibus Angelis, contremíscat, atque in ætérnæ noctis chaos immáne diffúgiat. Exsúrgat Deus, et dissipéntur inimíci ejus: '
   'et fúgiant qui odérunt eum a fácie ejus. Sicut déficit fumus, defíciant: sicut fluit cera a fácie ignis, sic péreant peccatóres a fácie Dei; et justi epuléntur, et exsúltent in conspéctu Dei. '
   'Confundántur ígitur, et erubéscant omnes tartáreæ legiónes, et minístri Sátanæ iter tuum impedíre non áudeant. Líberet te a cruciátu Christus, qui pro te crucifíxus est. Líberet te ab ætérna morte '
   'Christus, qui pro te mori dignátus est. Constítuat te Christus Fílius Dei vivi intra Paradísi sui semper amœna viréntia, et inter oves suas te verus ille Pastor agnóscat. Ille ab ómnibus peccátis tuis '
   'te absólvat, atque ad déxteram suam in electórum suórum te sorte constítuat. Redemptórem tuum fácie ad fáciem vídeas, et præsens semper assístens, manifestíssimam beátis óculis aspícias veritátem. '
   '{Constitútus|Constitúta|Constitútus|Constitúta} ígitur inter ágmina beatórum, contemplatiónis divínæ dulcédine potiáris in sæcula sæculórum.')),
 'susc': (180, (
   'Súscipe Dómine {servum tuum|ancíllam tuam|servum tuum|ancíllam tuam} in locum sperándæ sibi salvatiónis a misericórdia tua.')),
 'comtibi': (181, (
   'Commendámus tibi Dómine ánimam {fámuli tui|fámulæ tuæ|fámuli tui|fámulæ tuæ} {Ng} precamúrque te Dómine Jesu Christe, Salvátor mundi, ut propter quam ad terram misericórditer descendísti, '
   'Patriarchárum tuórum sínibus insinuáre non rénuas. Agnósce Dómine creatúram tuam, non a diis aliénis creátam, sed a te solo Deo vivo et vero: quia non est álius Deus præter te, et non est secúndum '
   'ópera tua. Lætífica Dómine ánimam ejus in conspéctu tuo, et ne memíneris iniquitátum et ebrietátum, quas suscitávit furor, sive fervor mali desidérii. Licet enim peccáverit, tamen Patrem, et Fílium, '
   'et Spíritum sanctum non negávit, sed crédidit, et zelum Dei in se hábuit, et Deum, qui fecit ómnia, fidéliter adorávit.')),
 'del': ((181, 182), (
   'Delícta juventútis et ignorántias ejus, quæsumus, ne memíneris Dómine, sed secúndum magnam misericórdiam tuam memor esto illíus in glória claritátis tuæ. Aperiántur ei cæli, collæténtur illi Angeli. '
   'In regnum tuum Dómine {servum tuum|ancíllam tuam|servum tuum|ancíllam tuam} súscipe. Suscípiat {eum|eam|eum|eam} sanctus Míchael Archángelus Dei, qui milítiæ cæléstis méruit principátum. Véniant illi '
   'óbviam sancti Angeli Dei, et perdúcant {eum|eam|eum|eam} in civitátem cæléstem Jerúsalem. Suscípiat {eum|eam|eum|eam} beátus Petrus Apóstolus, cui a Deo claves regni cæléstis tráditæ sunt. Adjuvet '
   '{eum|eam|eum|eam} sanctus Paulus Apóstolus, qui dignus fuit esse vas electiónis. Intercédat pro {eo|ea|eo|ea} sanctus Joánnes eléctus Dei Apóstolus, cui reveláta sunt secréta cæléstia. Orent pro '
   '{eo|ea|eo|ea} omnes sancti Apóstoli, quibus a Dómino data est potéstas ligándi atque solvéndi. Intercédant pro {eo|ea|eo|ea} omnes Sancti et Elécti Dei, qui pro Christi nómine torménta in hoc sæculo '
   'sustinuérunt; ut vínculis carnis {exútus|exúta|exútus|exúta}, perveníre mereátur ad glóriam Regni cæléstis: præstánte Dómino nostro Jesu Christo: Qui cum Patre et Spíritu sancto vivit et regnat per '
   'ómnia sæcula sæculórum.')),
 'r3': (182, (
   'Si anxiatur adhuc anima, dicantur hi Psalmi, videlicet: Psalm. 117. *Confitémini Dómino.* et totus Psalm. 118., *Beáti immaculáti.* per Horas distributus, sine *Glória Patri.* Si autem, expletis his '
   'omnibus, nondum obierit, recedant, relinquentes ibi Crucem, et Aquam benedictam. Et Prior de aliquibus Fratribus provideat, qui remaneant ibidem, et dicant Psalterium sine *Glória Patri.* Qui cum '
   'certo signo viderint Fratrem in proximo moriturum, iterum percussa Tabella, advocent Fratres; et repetant Commendationem animæ, ut supra.')),
 'r4': (182, (
   'Egressa anima immediate, terminent Fratres Psalmos, quos dicebant, per *Réquiem,* et fiat Commendatio a Sacerdote cum Stola incipiente ℟. *Subveníte,* et ℣. seq. sine cantu, et aliis Fratribus ipsum '
   'prosequentibus. Totum autem Commendationis Officium dicatur legendo distincte, quoadusque inchoandum fuerit a Cantore. ℟. *Líbera.* de quo agitur pag. 189.')),
 'tibi': (183, (
   'Tibi, Dómine, commendámus ánimam {fámuli tui|fámulæ tuæ|fámuli tui|fámulæ tuæ} ut {defúnctus|defúncta|defúnctus|defúncta} sæculo, tibi vivat; et quæ per fragilitátem humánæ conversatiónis peccáta '
   'commísit, tu vénia misericordíssimæ pietátis abstérge: Per Christum[+ Dóminum nostrum].')),
 'mtuam': ((183, 184), (
   'Misericórdiam tuam Dómine sancte, Pater omnípotens, ætérne Deus, pietátis afféctu pro áliis rogáre cógimur, qui pro nostris supplicáre peccátis nequáquam suffícimus; tamen, de tua confísi gratúita '
   'pietáte et sólita benignitáte, cleméntiam tuam depóscimus, ut ánimam {servi tui|ancíllæ tuæ|servi tui|ancíllæ tuæ} ad te reverténtem cum pietáte suscípias; adsit ei Angelus testaménti tui, Míchael; et '
   'per manus sanctórum Angelórum inter Sanctos et Eléctos tuos in sínibus Abrahæ, Isaac et Jacob Patriarchárum tuórum, eam collocáre dignéris: quátenus liberáta de princípibus tenebrárum et de locis '
   'pœnárum, nullis jam primævæ nativitátis, vel ignorántiæ, aut própriæ iniquitátis, seu fragilitátis confundátur erróribus; sed pótius agnoscátur a tuis, et sanctæ beatitúdinis réquie perfruátur: atque '
   'cum magni judícii dies advénerit, inter Sanctos et Eléctos tuos {resuscitátus|resuscitáta|resuscitátus|resuscitáta}, glória maniféstæ contemplatiónis tuæ perpétuo satiétur. Per Christum[+ Dóminum '
   'nostrum].')),
 'r5': (185, (
   'Interim Prælatus provideat, quomodo Corpus involvatur: et si necesse fuerit, ab aliquibus in secreto lavetur.')),
 'r6': ((185, 186), (
   'Est autem sepeliendus Frater cum Tunicella, Caligis, Soccis, Tunica, Cingulo, Scapulari, Cappa, et Caputio, decenter aptatis; adhibita cautela circa prædicta, ne defluant, vel nimis stricte circa '
   'Corpus applicentur: manibus in modum Crucis dispositis. Est etiam habendum proprium Feretrum, honestum, sed humile, Corporis capax, eique commensuratum, habensque Crucem signatam in parte superiori '
   'coopertorii quo Corpus tegitur. Cum autem Corpus involvitur, Fratres seorsum a defuncto ordinati, prout locus permiserit, Commendationis Officium prosequantur. Sacrista vero provideat de Thuribulo et '
   'Cereis; et Cantor provideat de Fratribus qui hæc, et Aquam Benedictam et Crucem deferant.')),
 'omnh': (186, (
   'Omnípotens sempitérne Deus, qui humáno córpori ánimam ad similitúdinem tuam inspiráre dignátus es: dum te jubénte pulvis in púlverem revértitur, tu imáginem tuam, cum Sanctis et Eléctis tuis, ætérnis '
   'sédibus præcípias sociári, eámque de Ægypti pártibus ad te reverténtem blande lenitérque suscípias: et Angelos tuos sanctos ei óbviam mittas, viámque illi justítiæ demonstráre et portas Glóriæ tuæ '
   'aperíre dignéris. Repélle, quæsumus, Dómine, ab ea omnes príncipes tenebrárum, et agnósce depósitum fidéle quod tuum est: súscipe, Dómine, creatúram tuam, non a diis aliénis creátam, sed a te solo Deo '
   'vivo et vero, quia non est álius Deus præter te, Dómine, et non est secúndum ópera tua. Lætífica, clementíssime Deus, ánimam {servi tui|ancíllæ tuæ|servi tui|ancíllæ tuæ}, et clarífica eam in '
   'multitúdine misericórdiæ tuæ: ne memíneris, quæsumus, iniquitátum ejus antiquárum et ebrietátum ejus, quas suscitávit furor, mali desidérii: licet enim peccáverit, tamen te non negávit, sed signo '
   'Fídei {insignítus|insigníta|insignítus|insigníta}, te, qui ómnia et {eum|eam|eum|eam} inter ómnia fecísti, fidéliter adorávit: Qui vivis et regnas Deus per ómnia sæcula sæculórum.')),
 'r7': (186, (
   'Deinde incipiat Sacerdos Antiphonam *Chorus Angelórum.* et Psalm. *Diléxi, quóniam.*, quem prosequatur Conventus sicut et alios hic notatos. In fine ómnium dicatur ℣. *Réquiem.*')),
 'r8': (187, (
   'Finitis Psalmis, stent Fratres, et subjungant Antiphonam: Chorus Angelórum eum suscípiat, et in sinu Abrahæ eum cóllocet: ut cum Lázaro quondam páupere ætérnam hábeat réquiem.')),
 'diri': (187, (
   'Diri vúlneris novitáte percússi, et quodámmodo córdibus sauciáti, misericórdiam tuam, mundi Redémptor, flebílibus vócibus implorámus, ut {Fratris nostri|Soróris nostræ|Fratris nostri|Soróris nostræ} '
   'ánimam ad tuam cleméntiam, qui fons pietátis es, reverténtem, blande lenitérque suscípias; et quas illa ex carnáli commoratióne contráxit máculas, tu Deus, sólita benignitáte cleménter déleas, pie '
   'indúlgeas, oblivióni in perpétuum tradas, atque hanc, laudem tibi cum ceteris redditúram, et ad corpus quandóque reversúram, Sanctórum tuórum cœtibus aggregári præcípias: Qui vivis et regnas Deus per '
   'ómnia sæcula sæculórum.')),
 'partem': ((187, 188), (
   'Partem beátæ resurrectiónis obtíneat, vitámque ætérnam habére mereátur in cælis: Per te, Jesu Christe Salvátor mundi, qui cum Patre et Spíritu Sancto vivis et regnas Deus, per ómnia sæcula sæculórum.')),
 'soli': (188, (
   'Deus, cui soli cómpetit medicínam præstáre post mortem, præsta, quæsumus, ut ánima {fámuli tui|fámulæ tuæ|fámuli tui|fámulæ tuæ}, terrénis exúta contágiis in tuæ redemptiónis parte numerétur. Per '
   'Christum[+ Dóminum nostrum].')),
 'fid': (188, (
   'Fidélium Deus ómnium Cónditor et Redémptor, animábus Famulórum Famularúmque tuárum remissiónem cunctórum tríbue peccatórum: ut indulgéntiam, quam semper optavérunt, piis supplicatiónibus consequántur: '
   'Qui vivis et regnas cum Deo Patre[+ in unitáte Spíritus sancti Deus, per ómnia sæcula sæculórum].')),
 'r9': (188, (
   'Et hic Commendationis finitur Officium: quo completo, dicant Horas Canonicas, si dicendæ fuerint: quibus dictis, vel si dicendæ non fuerint, statim incipiatur Psalterium.')),
 'p0': (214, (
   '¶ Poterit etiam Infirmus facere sequentes protestationes, contra diabolicas tentationes utilissimas, si integro adhuc est judicio.')),
 'p1': (214, (
   'In nómine sanctíssimæ Trinitátis Patris ✠, et Fílii, ✠, et Spíritus ✠ Sancti. Ego {Nn} protéstor coram te, sanctíssime Angele Dei, divína pietáte, ex útero matris mihi commísso, et coram te, Patre meo '
   'N., et coram ómnibus vobis circumstántibus, quod in ea vera Fide Cathólica, quam Sancta Romána et Apostólica profitétur Ecclésia, et in qua omnes decessérunt Sancti, mori desídero et volo: nec ad '
   'moméntum témporis diútius vívere affécto, nisi quantum divínæ placúerit pietáti, cui in ómnibus confórmiter meam subjício voluntátem.')),
 'p2': (215, (
   'Item protéstor quod sub tua Angélica protectióne et adjutório divínæ grátiæ discédam, et sic mori inténdo absque omni desperatióne et Fídei dubitatióne: ita quod neque magnitúdo, nec númerus meórum '
   'peccáminum in bárathrum desperatiónis me immérgere debent: cum sciam, et veráciter credam unam Deífici sui Sánguinis guttam, in ara Crucis effúsam, suffecísse in redemptiónem totíus humáni géneris, si '
   'ita plácitum fuísset divínæ pietáti.')),
 'p3': (215, (
   'Protéstor quod in casu, quo ex pusillanimitáte spíritus propter treméndum divínum judícium, cui astáre debébo, aut dæmonis tentatióne, seu debilitáte ratiónis (quod Deus avértat), in áliquam incíderem '
   'desperatiónem, aut Fídei dubitatiónem; hoc ipsum pro nunc, sana mente exístens, révoco, casso, et pro non tali facto habére volo; eo quod non ánimo sano et deliberáto hoc ipsum evéniet, submíttens me '
   'totáliter divínæ pietáti.')),
 'p4': (215, (
   'Protéstor étiam quod, cum divína misericórdia nulli peccatóri contríto et confésso, eámque desideránti in remissiónem suórum peccáminum denegétur, eámdem misericórdiam et remissiónem mihi impartíri '
   'velit, quam toto corde desídero, et peto illam cónsequi per mérita amaríssimæ mortis Christi, et per virtútem pretiosíssimi Sánguinis sui pro me effúsi in ligno sanctíssimæ Crucis suæ, et per mérita '
   'et preces sanctíssimæ suæ Matris, et ómnium sanctórum Angelórum et Electórum.')),
 'p5': ((215, 216), (
   'Protéstor étiam super hanc petitiónem húmili prece porréctam: ut divína píetas me suscípere velit in númerum eórum hóminum quos ab ætérno præordinávit, in extrémo judício esse salvándos; si, et in '
   'quantum pro meis peccátis exigéntibus, tam diu pœnas Purgatórii sustinére débeam, dúmmodo in ætérnum non seclúdar a sua pietáte.')),
 'p6': (216, (
   'His protestatiónibus præmíssis, sanctíssime Angele Dei, tibi extrémam meam voluntátem et affectiónem pro testaménto ánimæ meæ comméndo, ut tria mihi ex testaménto Salvatóris impartíri dignéris: Primo, '
   'unum lacrymósum intúitum, et dolorósum suspírium ex innúmeris dolóribus, quos in Cruce pendens tribus horis vivus hábuit, ad mitigándum dolóres meos, singúltus, gémitus et suspíria, quibus nunc '
   'premor: et ut ipsa Mater omnis grátiæ mecum condivídere velit únicum cordis sui virgínei gémitum, dolorosúmque suspírium, ac lacrymósum intúitum, ex innúmeris, quos, sub Cruce, stando, suspíriis et '
   'lácrymis hábuit, Fílium, Redemptórem humáni géneris intuéndo, suscipiéndo me in númerum eórum peccatórum, qui véniam et salútem a Dómino in extrémo judício per sua sanctíssima mérita et preces '
   'consequúntur.')),
 'p6b': (216, (
   'Secúndo, succúrrat tua angélica píetas, ut quando míserum cor meum scindétur et ánima mea mísera a córpore separábitur, tunc invéniam placábilem Júdicem, intúitu illíus divínæ caritátis, in qua '
   'amorósum cor suum scindebátur in Cruce pro salúte mundi, et sua diviníssima ánima a diviníssimo córpore separabátur.')),
 'p6c': (216, (
   'Ultimo, sanctíssime Angele Dei, comméndo tibi extrémam horam vitæ meæ et éxitum ánimæ meæ, gubernándo et ab hóstibus salútis me protegéndo; et ut super has protestatiónes velis esse, ubi et quóties '
   'opus fúerit, contra ómnia perícula salútis fidélis testis et protéctor.')),
 'o1': (217, (
   'Dómine Jesu Christe, per agoníam et oratiónem tuam sanctíssimam, qua orásti pro nobis in monte Olivéti, quando factus est sudor sicut guttæ sánguinis decurréntis in terram: óbsecro te, ut multitúdinem '
   'sudóris tui sanguínei, quem præ timóris tui angústia copiosíssime pro nobis effudísti, offérre et osténdere dignéris Deo Patri omnipoténti, contra multitúdinem ómnium peccatórum hujus {Fámuli '
   'tui|Fámulæ tuæ|Fámuli tui|Fámulæ tuæ}, et líbera {eum|eam|eum|eam} in hac hora mortis suæ ab ómnibus angústiis suis, quas pro peccátis suis se timet meruísse: Qui cum Patre et Spíritu sancto vivis et '
   'regnas Deus per[+ ómnia sæcula sæculórum. Amen].')),
 'o2': (217, (
   'Dómine Jesu Christe, qui pro nobis mori dignátus es in Cruce: óbsecro te, ut omnes amaritúdines passiónum et pœnárum tuárum, quas pro nobis míseris peccatóribus sustinuísti in Cruce, et máxime in illa '
   'hora, quando sanctíssima ánima tua egréssa est de córpore tuo sanctíssimo, offérre et osténdere dignéris Deo Patri omnipoténti pro ánima hujus {Fámuli tui|Fámulæ tuæ|Fámuli tui|Fámulæ tuæ}, et líbera '
   'eam in hac hora mortis ab ómnibus peccátis et passiónibus, quas pro peccátis suis se timet meruísse: Qui cum Patre et Spíritu sancto vivis et regnas Deus per ómnia sæcula sæculórum. Amen.')),
 'o3': ((217, 218), (
   'Dómine Jesu Christe, qui per os Prophétæ dixísti: In caritáte perpétua diléxi te, ídeo attráxi te, míserans tui: óbsecro te, ut eámdem caritátem tuam, quæ de Cælo ad terram, ad tolerándas ómnium '
   'passiónum tuárum amaritúdines, te attráxit, offérre et osténdere dignéris Deo Patri omnipoténti pro ánima hujus {Fámuli tui|Fámulæ tuæ|Fámuli tui|Fámulæ tuæ}, et líbera eam ab ómnibus passiónibus et '
   'pœnis, quas pro peccátis suis timet se meruísse, et salva ánimam ejus in hac hora éxitus sui in glória ætérna: et tu, piíssime Dómine Jesu Christe, qui redemísti nos pretiosíssimo Sánguine tuo, '
   'miserére ánimæ hujus {Fámuli tui|Fámulæ tuæ|Fámuli tui|Fámulæ tuæ}, et eam introdúcere dignéris ad semper viréntia et amœna loca Paradísi, ut vivat tibi amóre invisíbili, qui a te, et ab Eléctis tuis, '
   'separári nunquam potest: Qui cum Patre et Spíritu sancto vivis et regnas Deus per ómnia sæcula sæculórum. Amen.')),
 'm1': (218, (
   'Mediátrix Dei et hóminum, et fons misericórdiæ, indesinénter effúndens rivos copiósæ grátiæ, María: te rogo, dulcíssima Mater Dómini nostri Jesu Christi, per illam perturbatiónem quam habuísti in '
   'corde tuo piíssimo, tunc et deínceps, cum Símeon sanctus et senex prophetándo díceret: Tuam ipsíus ánimam pertransíbit gládius; ut petas, quátenus idem benedíctus Fílius tuus de largíssima cleméntia '
   'sua donet huic {Fámulo tuo|Fámulæ tuæ|Fámulo tuo|Fámulæ tuæ}, per eámdem perturbatiónem tuam, indulgéntiam ómnium peccatórum suórum: et ut me, et {eum|eam|eum|eam} líberet ab ómnibus malis prætéritis, '
   'præséntibus et futúris. Amen.')),
 'm2': ((218, 219), (
   'Auxiliátrix Dei et hóminum, et pacis ætérnæ condiméntum, María: te interpéllo, speciosíssima Regína Cæli, per illam dolorósam perturbatiónem quam habuísti in corde tuo benigníssimo, pro eo quod Fílium '
   'tuum amantíssimum per tríduum amíseras: ut roges eum, quátenus ipse, propter eámdem turbatiónem tuam, huic {Fámulo tuo|Fámulæ tuæ|Fámulo tuo|Fámulæ tuæ} dignétur dare plenam cognitiónem, perféctam '
   'contritiónem, puram confessiónem, spem firmam, certam securitátem a Deo nunquam separándi, et ita perféctum et verum amórem, ut cum illo amóre tantam mereátur mercédem in cælo acquírere, ac si ex '
   'multis annis cum perfectióne sanctíssimæ vitæ diligéntius servísset. Amen.')),
 'm3': (219, (
   'Reparátrix debílium et vulnerátæ ánimæ efficacíssima medicína, María: te peto, gloriósa Dómina, per illam perturbatiónem quam habuísti in corde tuo clementíssimo, pro eo quod pérfidi Judæi '
   'captivavérunt et detinuérunt desiderábilem unigénitum úteri tui Fílium, de quo cognovísti in spíritu, quod volébat et quod pati debébat pro salúte humáni géneris, quátenus deprecéris eúmdem Fílium '
   'propitiatórem sæculi, ut ipse, propter eámdem turbatiónem tuam, de omni captivitáte, et ab omni tribulatióne córporis, et ánimæ angústiis, et perículis, et tentatiónibus dæmonum, {Fámulum tuum|Fámulam '
   'tuam|Fámulum tuum|Fámulam tuam} cleménter erípiat, et ab ómnibus malis in perpétuum tueátur. Amen.')),
 'm4': ((219, 220), (
   'Illuminátrix cæcórum, et lucérna salutíferæ grátiæ, María: te flágito, dulcíssima bona Mater Dei, per illam turbatiónem tuam quam habuísti in corde tuo piíssimo, pro eo quod amantíssimus Fílius tuus a '
   'Judæis crudelíssimis in conspéctu tuo cum clavis acutíssimis, absque ulla miseratióne, vivíficæ Crucis patíbulo fuit affíxus: ut póstules ab eódem Fílio tuo, quátenus per eámdem turbatiónem tuam ignem '
   'veri amóris, per ignem amóris et Passiónis suæ in corde hujus {Fámuli tui|Fámulæ tuæ|Fámuli tui|Fámulæ tuæ} accéndat: qua ipse summus Sacérdos ligno Crucis {ipsum|ipsam|ipsum|ipsam} subjíciat, '
   'nútriat, et in altári cordis ejus júgiter árdeat et flamméscat, in commemoratióne suæ sanctíssimæ Passiónis, et mortis: ut ejúsdem sacratíssimæ Passiónis suæ nunquam obliviscátur. Et si ex infirmitáte '
   'válida, vel ex ália causa quacúmque impediénte, memor esse nequíverit, per eúmdem acérbæ Passiónis suæ dolórem, in hora mortis suæ, ex multíplici misericórdia sua, tantam mercédem in cælis percípere '
   'mereátur, ac si omnes dies suos consumpsísset in memória suæ sacratíssimæ Passiónis. Amen.')),
 'm5': (220, (
   'Advocátrix ómnium peccatórum, quos damnabíliter moles vitiórum déprimit, finísque nostræ misériæ, María: te déprecor, venerabilíssima mundi Dómina, per illam intolerábilem turbatiónem quam habuísti in '
   'corde tuo benigníssimo, in illa hora, cum Fílius tuus cunctis desiderátus géntibus, ac ómnibus vere amábilis, de Cruce depósitus, cum recéntibus vulnéribus, et próprio sánguine rubricátus, datus fuit '
   'a Joseph in sinum tuum, qui est coróna jucunditátis ómnium beatórum in cæli sólio, ut propter eámdem perturbatiónem tuam ipse {Fámulum suum|Fámulam suam|Fámulum suum|Fámulam suam} præveníre dignétur '
   'abundántia gratiárum suárum et copiósæ misericórdiæ suæ; ut det corpus suum et ánimam suam in potestátem tuam, et sinum piíssimæ misericórdiæ tuæ, quem cunctis devóte postulántibus cleménter áperis, '
   'in ætérnum. Et ad illum sinum gemebúndum sic {eum|eam|eum|eam} récipi affectuosíssime déprecor, propter illum dulcíssimum Infántulum tuum cándidum et rubicúndum, eléctum ex míllibus, qui thesáurus '
   'totíus felicitátis tuæ éxstitit et est, quem in sinu tuo delicatíssimo própriis lactásti ubéribus: ut in præsénti vita, et præcípue in extrémis suis, te vidére mereátur cum gáudio et tuæ miseratióni '
   'regratiári váleat in sæcula sæculórum. Amen.')),
}
T30 = {
 'r0': ((170, 171), (
   'Cum Frater penitus morti appropinquaverit, crebris ictibus pulsetur tabella in Claustro, et in aliis locis, si necesse fuerit. Et statim Fratres, ubicumque fuerint, accurrant omnes ad morientem, '
   'dicentes: *Credo in Deum,* etc., et prosequantur totum, tam alte ut possit audiri, repetendo quousque ad Infirmum pervenerint. Et si nox fuerit, provideat Sacrista quod candelæ accendantur in via qua '
   'itur ad Infirmariam: Custodes tamen remaneant in Ecclesia, in Dormitorio et in Claustro, si necesse fuerit. Sacrista autem deferat Prælato Stolam violaceam et Collectarium; et mittat Fratres qui '
   'deferant Crucem, si ibi non fuerit, et Aquam benedictam.')),
 'r1': (171, (
   'Si Fratres ad refectionem sederint, et fuerint in principio refectionis, vel in medio, audito signo, velociter exeant omnes, et non dicatur *Tu autem,* Refectorario ad custodiam Refectorii remanente. '
   'Si vero sint circa finem refectionis, innuente Priore dicatur *Tu autem.* Et dicto breviter Versu *Confiteántur,* vel *Memóriam,* subjungente Hebdomadario *Agimus tibi grátias,* vel *Benedíctus Deus '
   'in donis,* etc., absque Psalmo, statim exeant dicentes *Credo in Deum,* ut supra. Si autem in Oratorio fuerint ad Missam, vel canonicas Horas, prius exeant illi quibus ipse Prior innuerit: ceteri '
   'vero, complentes inceptum, sequantur illos. Qui autem primi ad morientem venerint, statim incipiant Litanias quas legat Sacerdos cum Stola, et ceteri respondeant, hoc modo:')),
 'conserv': (174, (
   'Omnípotens sempitérne Deus, conservátor animárum, qui, quos díligis, córripis, et quos récipis, pie ad emendatiónem coërces: te invocámus, Dómine, ut {fámulo tuo, qui|fámulæ tuæ, quæ|fámulo tuo, '
   'qui|fámulæ tuæ, quæ} in córpore pátitur membrórum debilitátem, grátiam tuam conférre dignéris, ut in hora éxitus sui de córpore, absque mortális peccáti mácula, tibi Datóri próprio per manus sanctórum '
   'Angelórum tuórum ejus ánima repræsentári mereátur. Per Christum[+ Dóminum nostrum].')),
 'r2': ((174, 175), (
   'Finitis Litaniis, si Frater vel Soror adhuc vixerit, poterunt ei a Patre Sacerdote legi Protestationes, quæ habentur inferius, in Commendatione animæ sæcularium personarum, et recitari ab eodem '
   'Orationes, quæ similiter sunt notatæ infra una cum Passionibus Domini, vel omnes, vel aliquæ illarum sicut necesse fuerit; et cum viderit Infirmum signis evidentibus morti proximum, intermittens '
   'Passiones, dicat sequentem Commendationem animæ, quæ est secundum usum Romanæ Ecclesiæ; et si moriens femina fuerit, mutentur masculina verba in feminina, ubi de ea mentio occurrerit.')),
 'prof': (175, (
   'Proficíscere, ánima christiána, de hoc mundo, in nómine Dei Patris ✠ omnipoténtis, qui te creávit: in nómine Jesu ✠ Christi Fílii Dei vivi, qui pro te passus est: in nómine Spíritus ✠ Sancti, qui in '
   'te effúsus est: in nómine gloriósæ et sanctæ Dei Genitrícis Vírginis Maríæ: in nómine beáti Joseph, ínclyti ejúsdem Vírginis Sponsi: in nómine Angelórum et Archangelórum: in nómine Thronórum et '
   'Dominatiónum: in nómine Principátuum et Potestátum: in nómine Virtútum, Chérubim et Séraphim: in nómine Patriarchárum et Prophetárum: in nómine sanctórum Apostolórum et Evangelistárum: in nómine '
   'sanctórum Mártyrum et Confessórum: in nómine sanctórum Monachórum et Eremitárum: in nómine sanctárum Vírginum, et ómnium Sanctórum et Sanctárum Dei. Hódie sit in pace locus tuus, et habitátio tua in '
   'sancta Sion. Per eúmdem Christum[+ Dóminum nostrum].')),
 'miser': (175, (
   'Deus miséricors, Deus clemens, Deus, qui secúndum multitúdinem miseratiónum tuárum peccáta pœniténtium deles, et præteritórum críminum culpas vénia remissiónis evácuas: réspice propítius super {hunc '
   'fámulum tuum|hanc ancíllam tuam|hunc fámulum tuum|hanc ancíllam tuam} {N}, et remissiónem ómnium peccatórum suórum, tota cordis confessióne poscéntem, deprecátus exáudi. Rénova in {eo|ea|eo|ea}, '
   'piíssime Pater, quidquid terréna fragilitáte corrúptum, vel quidquid diabólica fraude violátum est: et unitáti córporis Ecclésiæ membrum redemptiónis annécte. Miserére, Dómine, gemítuum, miserére '
   'lacrimárum ejus: et non habéntem fidúciam, nisi in tua misericórdia, ad tuæ Sacraméntum reconciliatiónis admítte. Per Christum Dóminum nostrum.')),
 'comm': (176, (
   'Comméndo te omnipoténti Deo, {caríssime Frater|caríssima Soror|caríssime Frater|caríssima Soror} et ei, cujus es creatúra, commítto: ut, cum humanitátis débitum morte interveniénte persólveris, ad '
   'auctórem tuum, qui te de limo terræ formáverat, revertáris. Egrediénti ítaque ánimæ tuæ de córpore spléndidus Angelórum cœtus occúrrat: judex Apostolórum tibi senátus advéniat: candidatórum tibi '
   'Mártyrum triumphátor exércitus óbviet: liliáta rutilántium te Confessórum turma circúmdet: jubilántium te Vírginum chorus excípiat: et beátæ quiétis in sinu Patriarchárum te compléxus astríngat: '
   'sanctus Joseph, moriéntium Patrónus dulcíssimus, in magnam spem te érigat: sancta Dei Génitrix Virgo María suos benígna óculos ad te convértat: mitis, atque festívus Christi Jesu tibi aspéctus '
   'appáreat, qui te inter assisténtes sibi júgiter interésse decérnat. Ignóres omne, quod horret in ténebris, quod stridet in flammis, quod crúciat in torméntis. Cedat tibi tetérrimus Sátanas cum '
   'satellítibus suis: in advéntu tuo te comitántibus Angelis contremíscat, atque in ætérnæ noctis chaos immáne diffúgiat. Exsúrgat Deus, et dissipéntur inimíci ejus: et fúgiant qui odérunt eum, a fácie '
   'ejus. Sicut déficit fumus, defíciant: sicut fluit cera a fácie ignis, sic péreant peccatóres a fácie Dei: et justi epuléntur, et exsúltent in conspéctu Dei. Confundántur ígitur et erubéscant omnes '
   'tartáreæ legiónes, et minístri Sátanæ iter tuum impedíre non áudeant. Líberet te a cruciátu Christus, qui pro te crucifíxus est. Líberet te ab ætérna morte Christus, qui pro te mori dignátus est. '
   'Constítuat te Christus Fílius Dei vivi intra paradísi sui semper amœ́na viréntia, et inter oves suas te verus ille Pastor agnóscat. Ille ab ómnibus peccátis tuis te absólvat, atque ad déxteram suam in '
   'electórum suórum te sorte constítuat. Redemptórem tuum fácie ad fáciem vídeas, et præsens semper assístens, manifestíssimam beátis óculis aspícias veritátem. '
   '{Constitútus|Constitúta|Constitútus|Constitúta} ígitur inter ágmina beatórum contemplatiónis divínæ dulcédine potiáris in sǽcula sæculórum.')),
 'susc': (177, (
   'Súscipe, Dómine, {servum tuum|ancíllam tuam|servum tuum|ancíllam tuam} in locum sperándæ sibi salvatiónis a misericórdia tua.')),
 'comtibi': (178, (
   'Commendámus tibi, Dómine, ánimam {fámuli tui|ancíllæ tuæ|fámuli tui|ancíllæ tuæ} {Ng} precamúrque te, Dómine, Jesu Christe, Salvátor mundi, ut propter quam ad terram misericórditer descendísti, '
   'Patriarchárum tuórum sínibus insinuáre non rénuas. Agnósce, Dómine, creatúram tuam, non a diis aliénis creátam, sed a te solo Deo vivo et vero: quia non est álius Deus præter te, et non est secúndum '
   'ópera tua. Lætífica, Dómine, ánimam ejus in conspéctu tuo, et ne memíneris iniquitátum et ebrietátum, quas suscitávit furor, sive fervor mali desidérii. Licet enim peccáverit, tamen Patrem, et Fílium, '
   'et Spíritum Sanctum non negávit, sed crédidit, et zelum Dei in se hábuit, et Deum, qui fecit ómnia, fidéliter adorávit.')),
 'del': ((178, 179), (
   'Delícta juventútis et ignorántias ejus, quǽsumus, ne memíneris, Dómine, sed secúndum magnam misericórdiam tuam memor esto illíus in glória claritátis tuæ. Aperiántur ei cæli, collæténtur illi Angeli. '
   'In regnum tuum, Dómine, {servum tuum|ancíllam tuam|servum tuum|ancíllam tuam} súscipe. Suscípiat {eum|eam|eum|eam} sanctus Míchaël Archángelus Dei, qui milítiæ cæléstis méruit principátum. Véniant '
   'illi óbviam sancti Angeli Dei, et perdúcant {eum|eam|eum|eam} in civitátem cæléstem Jerúsalem. Suscípiat {eum|eam|eum|eam} beátus Petrus Apóstolus, cui a Deo claves regni cæléstis tráditæ sunt. '
   'Adjuvet {eum|eam|eum|eam} sanctus Paulus Apóstolus, qui dignus fuit esse vas electiónis. Intercédat pro {eo|ea|eo|ea} sanctus Joánnes eléctus Dei Apóstolus, cui reveláta sunt secréta cæléstia. Orent '
   'pro {eo|ea|eo|ea} omnes sancti Apóstoli, quibus a Dómino data est potéstas ligándi, atque solvéndi. Intercédant pro {eo|ea|eo|ea} omnes Sancti et Elécti Dei, qui pro Christi nómine torménta in hoc '
   'sǽculo sustinuérunt: ut, vínculis carnis {exútus|exúta|exútus|exúta}, perveníre mereátur ad glóriam regni cæléstis, præstánte Dómino nostro Jesu Christo: Qui cum Patre et Spíritu Sancto vivit et '
   'regnat in sǽcula sæculórum.')),
 'clem': (179, (
   'Clementíssima Virgo Dei Génitrix María, mæréntium piíssima consolátrix, {fámuli|ancíllæ|fámuli|ancíllæ} {Ng} spíritum Fílio suo comméndet, ut, hoc matérno intervéntu, terróres mortis non tímeat; sed '
   'desiderátam cæléstis pátriæ mansiónem, ea cómite, {lætus|læta|lætus|læta} ádeat.')),
 'conf': (179, (
   'Ad te confúgio, sancte Joseph, Patróne moriéntium, tibíque, in cujus beáto tránsitu vígiles adstitérunt Jesus et María, per hoc utrúmque caríssimum pignus, ánimam hujus {fámuli|ancíllæ|fámuli|ancíllæ} '
   '{Ng}, in extrémo agóne laborántem, eníxe comméndo, ut ab insídiis diáboli, et a morte perpétua, te protegénte, liberétur, et ad gáudia ætérna perveníre mereátur. Per eúmdem Christum Dóminum nostrum.')),
 'r3': (180, (
   'Si anxiatur adhuc anima, dicantur hi Psalmi, videlicet: Psalm. 117 *Confitémini Dómino,* et totus Psalm. 118, *Beáti immaculáti,* per Horas distributus, sine *Glória Patri.* Si autem, expletis his '
   'omnibus, nondum obierit, recedant, relinquentes ibi Crucem, et Aquam benedictam. Et Prior de aliquibus Fratribus provideat, qui remaneant ibidem, et dicant Psalterium sine *Glória Patri.* Qui cum '
   'certo signo viderint Fratrem in proximo moriturum, iterum percussa Tabella, advocent Fratres; et repetant Commendationem animæ, ut supra.')),
 'r4': (180, (
   'Egressa anima immediate, terminent Fratres Psalmos, quos dicebant, per *Réquiem,* et fiat Commendatio a Sacerdote cum Stola nigra incipiente ℟. *Subveníte,* et ℣. seq. sine cantu, et aliis Fratribus '
   'ipsum prosequentibus. Totum autem Commendationis Officium dicatur legendo distincte, quoadusque inchoandum fuerit a Cantore. ℟. *Líbera,* de quo agitur pag. 187.')),
 'tibi': (181, (
   'Tibi, Dómine, commendámus ánimam {fámuli tui|ancíllæ tuæ|fámuli tui|ancíllæ tuæ} ut {defúnctus|defúncta|defúnctus|defúncta} sǽculo, tibi vivat; et quæ per fragilitátem humánæ conversatiónis peccáta '
   'commísit, tu vénia misericordíssimæ pietátis abstérge: Per Christum[+ Dóminum nostrum].')),
 'mtuam': (181, (
   'Misericórdiam tuam, Dómine sancte, Pater omnípotens, ætérne Deus, pietátis afféctu pro áliis rogáre cógimur, qui pro nostris supplicáre peccátis nequáquam suffícimus; tamen, de tua confísi gratúita '
   'pietáte et sólita benignitáte, cleméntiam tuam depóscimus, ut ánimam {servi tui|ancíllæ tuæ|servi tui|ancíllæ tuæ} ad te reverténtem cum pietáte suscípias; adsit ei Angelus testaménti tui, Míchaël; et '
   'per manus sanctórum Angelórum inter Sanctos et Eléctos tuos in sínibus Abrahæ, Isaac et Jacob Patriarchárum tuórum, eam collocáre dignéris: quátenus liberáta de princípibus tenebrárum et de locis '
   'pœnárum, nullis jam primǽvæ nativitátis, vel ignorántiæ, aut própriæ iniquitátis, seu fragilitátis confundátur erróribus; sed pótius agnoscátur a tuis, et sanctæ beatitúdinis réquie perfruátur: atque '
   'cum magni judícii dies advénerit, inter Sanctos, et Eléctos tuos {resuscitátus|resuscitáta|resuscitátus|resuscitáta}, glória maniféstæ contemplatiónis tuæ perpétuo satiétur. Per Christum[+ Dóminum '
   'nostrum].')),
 'r5': (183, (
   'Interim Prælatus provideat, quomodo Corpus involvatur: et si necesse fuerit, ab aliquibus in secreto lavetur.')),
 'r6': (183, (
   'Est autem sepeliendus Frater cum Tunicella, Caligis, Soccis, Tunica, Cingulo, Scapulari, Cappa, et Caputio, decenter aptatis; adhibita cautela circa prædicta, ne defluant, vel nimis stricte circa '
   'Corpus applicentur: manibus in modum Crucis dispositis. Est etiam habendum proprium Feretrum, honestum, sed humile, Corporis capax, eique commensuratum, habensque Crucem signatam in parte superiori '
   'coopertorii quo Corpus tegitur. Cum autem Corpus involvitur, Fratres seorsum a defuncto ordinati, prout locus permiserit, Commendationis Officium prosequantur. Sacrista vero provideat de Thuribulo et '
   'Cereis; et Cantor provideat de Fratribus qui hæc, et Aquam Benedictam et Crucem deferant.')),
 'omnh': (184, (
   'Omnípotens sempitérne Deus, qui humáno córpori ánimam ad similitúdinem tuam inspiráre dignátus es: dum te jubénte pulvis in púlverem revértitur, tu imáginem tuam, cum Sanctis et Eléctis tuis, ætérnis '
   'sédibus præcípias sociári, eámque de Ægýpti pártibus ad te reverténtem blande lenitérque suscípias; et Angelos tuos sanctos ei óbviam mittas, viámque illi justítiæ demonstráre et portas Glóriæ tuæ '
   'aperíre dignéris. Repélle, quǽsumus, Dómine, ab ea omnes príncipes tenebrárum, et agnósce, depósitum quod tuum est: súscipe, Dómine, creatúram tuam, non a diis aliénis creátam, sed a te solo Deo vivo '
   'et vero, quia non est álius Deus præter te, Dómine, et non est secúndum ópera tua. Lætífica, clementíssime Deus, ánimam {servi tui|ancíllæ tuæ|servi tui|ancíllæ tuæ}, et clarífica eam in multitúdine '
   'misericórdiæ tuæ: ne memíneris, quǽsumus, iniquitátum ejus antiquárum et ebrietátum ejus, quas suscitávit furor, mali desidérii: licet enim peccáverit, tamen te non negávit, sed signo Fídei '
   '{insignítus|insigníta|insignítus|insigníta}, te, qui ómnia et {eum|eam|eum|eam} inter ómnia fecísti, fidéliter adorávit: Qui vivis et regnas, Deus, per ómnia sǽcula sæculórum.')),
 'r7': (184, (
   'Deinde incipiat Sacerdos Antiphonam *Chorus Angelórum,* et Psalmum *Diléxi, quóniam,* quem prosequatur Conventus sicut et alios hic notatos. In fine omnium dicatur ℣. *Réquiem.*')),
 'r8': (185, (
   'Finitis Psalmis, stent Fratres, et subjungant Antiphonam: Chorus Angelórum eum (eam) suscípiat, et in sinu Abrahæ eum (eam) cóllocet: ut cum Lázaro quondam páupere ætérnam hábeat réquiem.')),
 'diri': (185, (
   'Diri vúlneris novitáte percússi, et quodámmodo córdibus sauciáti, misericórdiam tuam, mundi Redémptor, flebílibus vócibus implorámus, ut {Fratris nostri|Soróris nostræ|Fratris nostri|Soróris nostræ} '
   'ánimam ad tuam cleméntiam, qui fons pietátis es, reverténtem, blande lenitérque suscípias; et quas illa ex carnáli commoratióne contráxit máculas, tu Deus, sólita benignitáte cleménter déleas, pie '
   'indúlgeas, oblivióni in perpétuum tradas, atque hanc, laudem tibi cum céteris redditúram, et ad corpus quandóque reversúram, Sanctórum tuórum cœ́tibus aggregári præcípias: Qui vivis et regnas Deus per '
   'ómnia sǽcula sæculórum.')),
 'partem': (185, (
   'Partem beátæ resurrectiónis obtíneat, vitámque ætérnam habére mereátur in cælis: Per te, Jesu Christe, Salvátor mundi, qui cum Patre et Spíritu Sancto vivis et regnas Deus, per ómnia sǽcula sæculórum.')),
 'soli': (186, (
   'Deus, cui soli cómpetit medicínam præstáre post mortem, præsta, quǽsumus, ut ánima {fámuli tui|fámulæ tuæ|fámuli tui|fámulæ tuæ} terrénis exúta contágiis in tuæ redemptiónis parte numerétur. Per '
   'Christum[+ Dóminum nostrum].')),
 'fid': (186, (
   'Fidélium Deus ómnium Cónditor et Redémptor, animábus Famulórum Famularúmque tuárum remissiónem cunctórum tríbue peccatórum: ut indulgéntiam, quam semper optavérunt, piis supplicatiónibus consequántur: '
   'Qui vivis et regnas cum Deo Patre[+ in unitáte Spíritus Sancti Deus, per ómnia sæcula sæculórum].')),
 'r9': (186, (
   'Et hic Commendationis finitur Officium: quo completo, dicant Horas Canonicas, si dicendæ fuerint: quibus dictis, vel si dicendæ non fuerint, statim incipiatur Psalterium.')),
 'p0': (213, (
   '¶ Poterit etiam Infirmus facere sequentes protestationes, contra diabolicas tentationes utilissimas, si integro adhuc est judicio.')),
 'p1': (213, (
   'In nómine sanctíssimæ Trinitátis Patris ✠, et Fílii, ✠, et Spíritus ✠ Sancti. Ego {Nn} protéstor coram te, sanctíssime Angele Dei, divína pietáte, ex útero matris mihi commísso, et coram te, Patre meo '
   'N., et coram ómnibus vobis circumstántibus, quod in ea vera Fide Cathólica, quam Sancta Romána et Apostólica profitétur Ecclésia, et in qua omnes decessérunt Sancti, mori desídero et volo: nec ad '
   'moméntum témporis diútius vívere affécto, nisi quantum divínæ placúerit pietáti, cui in ómnibus confórmiter meam subjício voluntátem.')),
 'p2': (213, (
   'Item protéstor quod sub tua Angélica protectióne et adjutório divínæ grátiæ discédam, et sic mori inténdo absque omni desperatióne et Fídei dubitatióne: ita quod neque magnitúdo, nec númerus meórum '
   'peccáminum in bárathrum desperatiónis me immérgere debent: cum sciam, et veráciter credam unam Deífici sui Sánguinis guttam, in ara Crucis effúsam, suffecísse in redemptiónem totíus humáni géneris, si '
   'ita plácitum fuísset divínæ pietáti.')),
 'p3': (213, (
   'Protéstor quod in casu, quo ex pusillanimitáte spíritus propter treméndum divínum judícium, cui astáre debébo, aut dǽmonis tentatióne, seu debilitáte ratiónis (quod Deus avértat), in áliquam incíderem '
   'desperatiónem, aut Fídei dubitatiónem; hoc ipsum pro nunc, sana mente exístens, révoco, casso, et pro non tali facto habére volo; eo quod non ánimo sano et deliberáto hoc ipsum evéniet, submíttens me '
   'totáliter divínæ pietáti.')),
 'p4': (214, (
   'Protéstor étiam quod, cum divína misericórdia nulli peccatóri contríto et confésso, eámque desideránti in remissiónem suórum peccáminum denegétur, eámdem misericórdiam et remissiónem mihi impartíri '
   'velit, quam toto corde desídero, et peto illam cónsequi per mérita amaríssimæ mortis Christi, et per virtútem pretiosíssimi Sánguinis sui pro me effúsi in ligno sanctíssimæ Crucis suæ, et per mérita '
   'et preces sanctíssimæ suæ Matris, et ómnium sanctórum Angelórum et Electórum.')),
 'p5': (214, (
   'Protéstor étiam super hanc petitiónem húmili prece porréctam: ut divína píetas me suscípere velit in númerum eórum hóminum quos ab ætérno præordinávit, in extrémo judício esse salvándos; si, et in '
   'quantum pro meis peccátis exigéntibus, tam diu pœnas Purgatórii sustinére débeam, dúmmodo in ætérnum non seclúdar a sua pietáte.')),
 'p6': (214, (
   'His protestatiónibus præmíssis, sanctíssime Angele Dei, tibi extrémam meam voluntátem et affectiónem pro testaménto ánimæ meæ comméndo, ut tria mihi ex testaménto Salvatóris impartíri dignéris: Primo, '
   'unum lacrymósum intúitum, et dolorósum suspírium ex innúmeris dolóribus, quos in Cruce pendens tribus horis vivus hábuit, ad mitigándum dolóres meos, singúltus, gémitus et suspíria, quibus nunc '
   'premor: et ut ipsa Mater omnis grátiæ mecum condivídere velit únicum cordis sui virgínei gémitum, dolorosúmque suspírium, ac lacrymósum intúitum, ex innúmeris, quos, sub Cruce, stando, suspíriis et '
   'lácrymis hábuit, Fílium, Redemptórem humáni géneris intuéndo, suscipiéndo me in númerum eórum peccatórum, qui véniam et salútem a Dómino in extrémo judício per sua sanctíssima mérita et preces '
   'consequéntur.')),
 'p6b': (215, (
   'Secúndo, succúrrat tua angélica píetas, ut quando míserum cor meum scindétur et ánima mea mísera a córpore separábitur, tunc invéniam placábilem Júdicem, intúitu illíus divínæ caritátis, in qua '
   'amorósum cor suum scindebátur in Cruce pro salúte mundi, et sua diviníssima ánima a diviníssimo córpore separabátur.')),
 'p6c': (215, (
   'Ultimo, sanctíssime Angele Dei, comméndo tibi extrémam horam vitæ meæ et éxitum ánimæ meæ, gubernándo et ab hóstibus salútis me protegéndo; et ut super has protestatiónes velis esse, ubi et quóties '
   'opus fúerit, contra ómnia perícula salútis fidélis testis et protéctor.')),
 'o1': (215, (
   'Dómine Jesu Christe, per agoníam et oratiónem tuam sanctíssimam, qua orásti pro nobis in monte Olivéti, quando factus est sudor tuus sicut guttæ sánguinis decurréntis in terram: óbsecro te, ut '
   'multitúdinem sudóris tui sanguínei, quem præ timóris tui angústia copiosíssime pro nobis effudísti, offérre et osténdere dignéris Deo Patri omnipoténti, contra multitúdinem ómnium peccatórum hujus '
   '{fámuli tui|fámulæ tuæ|fámuli tui|fámulæ tuæ}, et líbera {eum|eam|eum|eam} in hac hora mortis suæ ab ómnibus angústiis suis, quas pro peccátis suis se timet meruísse: Qui cum Patre et Spíritu Sancto '
   'vivis et regnas Deus per[+ ómnia sǽcula sæculórum. Amen].')),
 'o2': ((215, 216), (
   'Dómine Jesu Christe, qui pro nobis mori dignátus es in Cruce: óbsecro te, ut omnes amaritúdines passiónum et pœnárum tuárum, quas pro nobis míseris peccatóribus sustinuísti in Cruce, et máxime in illa '
   'hora, quando sanctíssima ánima tua egréssa est de córpore tuo sanctíssimo, offérre et osténdere dignéris Deo Patri omnipoténti pro ánima hujus {fámuli tui|fámulæ tuæ|fámuli tui|fámulæ tuæ}, et líbera '
   'eam in hac hora mortis ab ómnibus peccátis et passiónibus, quas pro peccátis suis se timet meruísse: Qui cum Patre et Spíritu Sancto vivis et regnas Deus per ómnia sǽcula sæculórum. Amen.')),
 'o3': (216, (
   'Dómine Jesu Christe, qui per os Prophétæ dixísti: In caritáte perpétua diléxi te, ídeo attráxi te, míserans tui: óbsecro te, ut eámdem caritátem tuam, quæ de Cælo ad terram, ad tolerándas ómnium '
   'passiónum tuárum amaritúdines, te attráxit, offérre et osténdere dignéris Deo Patri omnipoténti pro ánima hujus {fámuli tui|fámulæ tuæ|fámuli tui|fámulæ tuæ}, et líbera eam ab ómnibus passiónibus et '
   'pœnis, quas pro peccátis suis timet se meruísse, et salva ánimam ejus in hac hora éxitus sui in glória ætérna: et tu, piíssime Dómine Jesu Christe, qui redemísti nos pretiosíssimo Sánguine tuo, '
   'miserére ánimæ hujus {fámuli tui|fámulæ tuæ|fámuli tui|fámulæ tuæ}, et eam introdúcere dignéris ad semper viréntia et amœ́na loca Paradísi, ut vivat tibi amóre invisíbili, qui a te, et ab Eléctis '
   'tuis, separári nunquam potest: Qui cum Patre et Spíritu Sancto vivis et regnas Deus per ómnia sǽcula sæculórum. Amen.')),
 'm1': ((216, 217), (
   'Mediátrix Dei et hóminum, et fons misericórdiæ, indesinénter effúndens rivos copiósæ grátiæ, María: te rogo, dulcíssima Mater Dómini nostri Jesu Christi, per illam perturbatiónem quam habuísti in '
   'corde tuo piíssimo, tunc et deínceps, cum Símeon sanctus et senex prophetándo díceret: Tuam ipsíus ánimam pertransíbit gládius; ut petas, quátenus idem benedíctus Fílius tuus de largíssima cleméntia '
   'sua donet huic {fámulo tuo|fámulæ tuæ|fámulo tuo|fámulæ tuæ}, per eámdem perturbatiónem tuam, indulgéntiam ómnium peccatórum suórum: et ut me, et {eum|eam|eum|eam} líberet ab ómnibus malis prætéritis, '
   'præséntibus et futúris. Amen.')),
 'm2': (217, (
   'Auxiliátrix Dei et hóminum, et pacis ætérnæ condiméntum, María: te interpéllo, speciosíssima Regína Cæli, per illam dolorósam perturbatiónem quam habuísti in corde tuo benigníssimo, pro eo quod Fílium '
   'tuum amantíssimum per tríduum amíseras: ut roges eum, quátenus ipse, propter eámdem turbatiónem tuam, huic {fámulo tuo|fámulæ tuæ|fámulo tuo|fámulæ tuæ} dignétur dare plenam cognitiónem, perféctam '
   'contritiónem, puram confessiónem, spem firmam, certam securitátem a Deo nunquam separándi, et ita perféctum et verum amórem, ut cum illo amóre tantam mereátur mercédem in cælo acquírere, ac si ex '
   'multis annis cum perfectióne sanctíssimæ vitæ diligéntius servísset. Amen.')),
 'm3': (217, (
   'Reparátrix debílium et vulnerátæ ánimæ efficacíssima medicína, María: te peto, gloriósa Dómina, per illam perturbatiónem quam habuísti in corde tuo clementíssimo, pro eo quod pérfidi Judǽi '
   'captivavérunt et detinuérunt desiderábilem unigénitum úteri tui Fílium, de quo cognovísti in spíritu, quod volébat et quod pati debébat pro salúte humáni géneris, quátenus deprecéris eúmdem Fílium '
   'propitiatórem sǽculi, ut ipse, propter eámdem turbatiónem tuam, de omni captivitáte, et ab omni tribulatióne córporis, et ánimæ angústiis, et perículis, et tentatiónibus dǽmonum, {fámulum tuum|fámulam '
   'tuam|fámulum tuum|fámulam tuam} cleménter erípiat, et ab ómnibus malis in perpétuum tueátur. Amen.')),
 'm4': (218, (
   'Illuminátrix cæcórum, et lucérna salutíferæ grátiæ, María: te flágito, dulcíssima bona Mater Dei, per illam turbatiónem tuam quam habuísti in corde tuo piíssimo, pro eo quod amantíssimus Fílius tuus a '
   'Judǽis crudelíssimis in conspéctu tuo cum clavis acutíssimis, absque ulla miseratióne, vivíficæ Crucis patíbulo fuit affíxus: ut póstules ab eódem Fílio tuo, quátenus per eámdem turbatiónem tuam ignem '
   'veri amóris, per ignem amóris et Passiónis suæ in corde hujus {fámuli tui|fámulæ tuæ|fámuli tui|fámulæ tuæ} accéndat: qua ipse summus Sacérdos ligno Crucis {ipsum|ipsam|ipsum|ipsam} subjíciat, '
   'nútriat, et in altári cordis ejus júgiter árdeat et flamméscat, in commemoratióne suæ sanctíssimæ Passiónis, et mortis: ut ejúsdem sacratíssimæ Passiónis suæ nunquam obliviscátur. Et si ex infirmitáte '
   'válida, vel ex ália causa quacúmque impediénte, memor esse nequíverit, per eúmdem acérbæ Passiónis suæ dolórem, in hora mortis suæ, ex multíplici misericórdia sua, tantam mercédem in cælis percípere '
   'mereátur, ac si omnes dies suos consumpsísset in memória suæ sacratíssimæ Passiónis. Amen.')),
 'm5': ((218, 219), (
   'Advocátrix ómnium peccatórum, quos damnabíliter moles vitiórum déprimit, finísque nostræ misériæ, María: te déprecor, venerabilíssima mundi Dómina, per illam intolerábilem turbatiónem quam habuísti in '
   'corde tuo benigníssimo, in illa hora, cum Fílius tuus cunctis desiderátus géntibus, ac ómnibus vere amábilis, de Cruce depósitus, cum recéntibus vulnéribus, et próprio sánguine rubricátus, datus fuit '
   'a Joseph in sinum tuum, qui est coróna jucunditátis ómnium beatórum in cæli sólio, ut propter eámdem perturbatiónem tuam ipse {fámulum suum|fámulam suam|fámulum suum|fámulam suam} præveníre dignétur '
   'abundántia gratiárum suárum et copiósæ misericórdiæ suæ; ut det corpus suum et ánimam suam in potestátem tuam, et sinum piíssimæ misericórdiæ tuæ, quem cunctis devóte postulántibus cleménter áperis, '
   'in ætérnum. Et ad illum sinum gemebúndum sic {eum|eam|eum|eam} récipi affectuosíssime déprecor, propter illum dulcíssimum Infántulum tuum cándidum et rubicúndum, eléctum ex míllibus, qui thesáurus '
   'totíus felicitátis tuæ éxstitit et est, quem in sinu tuo delicatíssimo própriis lactásti ubéribus: ut in præsénti vita, et præcípue in extrémis suis, te vidére mereátur cum gáudio et tuæ miseratióni '
   'regratiári váleat in sǽcula sæculórum. Amen.')),
}

# ---------------------------------------------------------------- the chapter for seculars: its first rubrics (1913 p. 212, 1930 p. 210), and the questions: (page 1913, page 1930, Latin, English, the answer, English)
SEC = [
 ('Solent frequenter a Personis sæcularibus ex devotione advocari Fratres, ut assistant morientibus. Ideoque Fratres taliter advocati poterunt in tali tempore infrascriptam formam servare, vel aliam, ut eis visum fuerit.',
  'The friars are often called in by lay people, out of devotion, to assist the dying. Friars so called may therefore at such a time keep the form written below, or another, as shall seem good to them.',
  'Lay people often call in the friars, out of devotion, to assist the dying. Friars so called may at such a time keep this form, or another, as seems good to them.'),
 ('Et primo ingredientes cameram Infirmi, dicant:', 'And first, as they enter the room of the sick man, let them say:', 'First, as they enter the room of the sick ' + FR + ', they say:'),
 ('Postea accedentes ad Infirmum, eum benigne salutent et consolentur.', 'Then, going up to the sick man, let them greet him kindly and comfort him.', 'Then they go up to the sick ' + FR + ', greet ' + HIM + ' kindly and comfort ' + HIM + '.'),
 ('Et si viderint eum morti proximum, si adhuc sit capax rationis, hortentur eum ad plenam subjectionem sui ipsius divinæ bonitati et voluntati.',
  'And if they see that he is near to death, and he is still capable of reason, let them exhort him to submit himself fully to the goodness and the will of God.',
  'If they see that ' + HE + ' is near to death, and ' + HE + ' is still capable of reason, they exhort ' + HIM + ' to submit ' + m('himself', 'herself') + ' fully to the goodness and the will of God.'),
 ('Et cum viderint eum paratum ad moriendum, unus eorum, qui fuerit Sacerdos, petat ab eo infrascriptas petitiones per ordinem, morose et distincte, ut eas Infirmus percipere possit; videlicet, dicat Sacerdos:',
  'And when they see that he is ready to die, let one of them who is a priest ask him the questions written below, in their order, slowly and distinctly, so that the sick man can take them in; that is, let the priest say:',
  'When they see that ' + HE + ' is ready to die, one of them who is a priest asks ' + HIM + ' these questions in their order, slowly and distinctly, so that ' + HE + ' can take them in. The priest says:')]
QU = [
 (212, 210, 'Credis, {Frater charíssime|Soror charíssima|Frater charíssime|Soror charíssima}, omnes artículos Fídei et totam sacram Scriptúram secúndum expositiónem sanctórum Doctórum et Catholicórum?',
  'Dost thou believe, {dearest Brother|dearest Sister|dearest Brother|dearest Sister}, all the articles of the Faith, and the whole of holy Scripture according to the exposition of the holy Doctors and Catholics?', 'Credo.', 'I believe.'),
 (212, 210, 'Detestáris tu et réprobas omnes hæreses et superstitiónes a sancta Matre Ecclésia Cathólica damnátas et reprobátas?',
  'Dost thou detest and reject all the heresies and superstitions condemned and rejected by our holy Mother the Catholic Church?', 'Réprobo.', 'I reject them.'),
 (212, 210, 'Gaudes mori in Fide Dómini nostri Jesu Christi?', 'Art thou glad to die in the Faith of our Lord Jesus Christ?', 'Gáudeo.', 'I am glad.'),
 (212, 210, 'Cognóscis te multum offendísse Dóminum Deum Creatórem tuum, a quo tanta benefícia recepísti, et a quo habes quidquid boni habes?',
  'Dost thou acknowledge that thou hast greatly offended the Lord God thy Creator, from whom thou hast received such great benefits, and from whom thou hast whatever good thou hast?', 'Cognósco.', 'I acknowledge it.'),
 (212, 211, 'Doles ex corde de omni offénsa contra Dóminum Deum, et teípsum, et próximum tuum qualitercúmque commíssa?',
  'Art thou sorry from thy heart for every offence in any way committed against the Lord God, against thyself, and against thy neighbour?', 'Dóleo.', 'I am sorry.'),
 ((212, 213), 211, 'Doles de omni negligéntia et omissióne bene operándi, et de contémptu gratiárum a Dómino Deo tibi datárum?',
  'Art thou sorry for all thy negligence, and for leaving good undone, and for thy contempt of the graces given to thee by the Lord God?', 'Dóleo.', 'I am sorry.'),
 (213, 211, 'Doles de hoc, non timóre mortis, vel cujuscúmque pœnæ, sed solum ex consideratióne offénsæ divínæ Bonitátis, quam offendísti?',
  'Art thou sorry for this, not from fear of death or of any punishment, but only at the thought of the offence against the divine Goodness, which thou hast offended?', 'Dóleo.', 'I am sorry.'),
 (213, 211, 'Desíderas recordári ómnium peccatórum tuórum oblitórum, ut de ipsis habére possis speciálem contritiónem, dolórem et pœniténtiam?',
  'Dost thou desire to remember all the sins which thou hast forgotten, that thou mayest have a special contrition, sorrow and repentance for them?', 'Desídero.', 'I desire it.'),
 (213, 211, 'Propónis de cétero, si Deo placúerit te de hac ægritúdine sanáre, deínceps toto témpore vitæ tuæ cavére a peccátis mortálibus et vitam tuam mutáre; et pótius quodcúmque damnum temporále et corporálem mortem sustinére, quam de cétero Deum per peccátum mortále offéndere?',
  'Dost thou resolve, if it please God to heal thee of this sickness, to keep from mortal sins from then on for all the rest of thy life, and to change thy life; and to suffer any temporal loss whatever, and the death of the body, rather than offend God again by mortal sin?', 'Propóno.', 'I do so resolve.'),
 (213, 211, 'Rogas Deum, ut te in hoc sancto propósito consérvet?', 'Dost thou ask God to keep thee in this holy resolve?', 'Rogo.', 'I ask it.'),
 (213, 211, 'Parcis ómnibus inimícis tuis, qui verbo, vel facto tibi, vel tuis in áliquo nocuérunt, amóre Dei tui, a quo étiam tu véniam tuórum peccatórum petis; et hoc non solum verbo, sed corde et firma voluntáte?',
  'Dost thou forgive all thine enemies, who by word or deed have harmed thee or thine in anything, for the love of thy God, from whom thou too askest pardon for thy sins; and this not in word only, but with thy heart and a firm will?', 'Parco.', 'I forgive.'),
 (213, 211, 'Vis ómnia íntegre restitúere illis a quibus acquisivísses, recepísses, vel habuísses, per te, vel per álios injúste et indébito modo: et pro hoc totam facultátem tuam, si áliter satisfácere non posses, expónere, et eídem renuntiáre?',
  'Wilt thou restore everything in full to those from whom thou hast acquired, received or had it, by thyself or through others, unjustly and in an undue way: and for this, if thou couldst not otherwise make satisfaction, lay out all thy substance, and renounce it?',
  'Volo, et {parátus|paráta|parátus|paráta} sum.', 'I will, and I am ready.'),
 (213, 212, 'Credis, non própriis méritis, sed Passiónis Dómini nostri Jesu Christi virtúte et mérito, ad glóriam perveníre?',
  'Dost thou believe that thou comest to glory, not by thine own merits, but by the power and the merit of the Passion of our Lord Jesus Christ?', 'Credo.', 'I believe.'),
 (213, 212, 'Credis quod Dóminus noster Jesus Christus pro nostra salúte mórtuus sit; et quod ex própriis méritis, vel álio modo nullus possit salvári, nisi in mérito Passiónis ejus?',
  'Dost thou believe that our Lord Jesus Christ died for our salvation; and that by his own merits, or in any other way, no man can be saved, except in the merit of his Passion?', 'Credo.', 'I believe.'),
 (213, 212, 'Redde ei grátias toto corde, quantum potes, et te ipsíus Passióni recomménda; et ipsam corde cógita, et ore, quantum potes, nómina.',
  'Give him thanks with thy whole heart, as much as thou canst, and commend thyself to his Passion; and think of it in thy heart, and name it with thy lips, as much as thou canst.', 'Reddo.', 'I give him thanks.'),
 ((213, 214), 212, 'Doles quod non potes recordári de ómnibus peccátis tuis, quibus Deum offendísti in quocúmque loco et cum qualicúmque persóna: quæ, si recordaréris, confiteréris integráliter?',
  'Art thou sorry that thou canst not remember all thy sins, by which thou hast offended God in any place whatever and with any person whatever: which, if thou didst remember them, thou wouldst confess in full?', 'Dóleo.', 'I am sorry.'),
 (214, 212, 'Doles quod, postquam véniam de peccátis tuis a Dómino Deo {consecútus|consecúta|consecútus|consecúta} es, et recidívans {revérsus|revérsa|revérsus|revérsa} es ad éadem, vel simília, vel majóra peccáta?',
  'Art thou sorry that, after thou hadst obtained pardon of thy sins from the Lord God, thou didst fall back and return to the same sins, or to like ones, or to greater?', 'Dóleo.', 'I am sorry.'),
 (214, 212, 'Si occúrrerit tibi Diábolus, ei semper oppóne mérita Passiónis Christi.', 'If the Devil comes to meet thee, always set against him the merits of the Passion of Christ.', 'Oppónam.', 'I will set them against him.'),
 (214, 212, 'Si te tentáverit de Fide, dicas: te ómnia crédere et confitéri, quæ credit et confitétur Sancta, Cathólica et Apostólica Ecclésia.',
  'If he tempts thee concerning the Faith, say that thou believest and confessest all things which the Holy, Catholic and Apostolic Church believeth and confesseth.', 'Dicam.', 'I will say it.'),
 (214, (212, 213), 'Si Dóminus Deus volúerit te secúndum tua peccáta judicáre, dicas: Dómine Deus, ego pono mortem Dómini mei Jesu Christi inter me et judícium tuum; et quamvis merúerim ætérnam mortem propter peccáta mea, interpóno tamen méritum Passiónis ejúsdem loco mériti, quod ego {miser|mísera|miser|mísera} debérem habére et non hábeo. '
  'Item: Dómine, pono eámdem Passiónem et mortem Dómini mei Jesu Christi inter me et iram tuam, et in manus tuas, Dómine, comméndo spíritum meum.',
  'If the Lord God wills to judge thee according to thy sins, say: Lord God, I set the death of my Lord Jesus Christ between me and thy judgment; and though I have deserved eternal death for my sins, yet I set the merit of the same Passion in the place of the merit which I, poor wretch, ought to have, and have not. '
  'Likewise: Lord, I set the same Passion and death of my Lord Jesus Christ between me and thy wrath, and into thy hands, O Lord, I commend my spirit.', 'Dicam.', 'I will say it.')]

# ---------------------------------------------------------------- the English (the same for both editions; what only one has is in E13 or E30)
E = {}
HISO = m('his', 'her')
E['conserv'] = ('Almighty everlasting God, preserver of souls, who dost chastise those whom thou lovest, and dost lovingly constrain unto amendment those whom thou receivest: we call upon thee, O Lord, that thou wouldst vouchsafe to bestow thy grace upon thy '
  + m('servant, who', 'handmaid, who') + ' suffereth weakness of the members in ' + HIS + ' body: that in the hour of ' + HIS + ' departure from the body, ' + HIS + ' soul may be found worthy to be presented, without stain of mortal sin, to thee, its own Giver, by the hands of thy holy Angels. ' + PER_EN)
E['miser'] = ('O merciful God, O gracious God, O God, who according to the multitude of thy mercies dost blot out the sins of the penitent, and by the pardon of thy forgiveness dost make void the guilt of past crimes: look favourably upon ' + m('this thy servant', 'this thy handmaid')
  + ' {N}, and, being entreated, hear ' + HIM + ', who with the confession of ' + HIS + ' whole heart asketh remission of all ' + HIS + ' sins. Renew in ' + HIM + ', O most loving Father, whatever hath been corrupted by earthly frailty, or violated by the deceit of the devil: and join ' + HIM
  + ' to the unity of the body of the Church as a member redeemed. Have pity, O Lord, on ' + HIS + ' groans, have pity on ' + HIS + ' tears; and as ' + HE + ' hath no trust but in thy mercy, admit ' + HIM + ' to the sacrament of thy reconciliation. ' + PER_EN)
COMM = ['I commend thee to almighty God, ' + m('dearest Brother', 'dearest Sister') + ', and entrust thee to him whose creature thou art: that, when by the coming of death thou hast paid the debt of mankind, thou mayest return to thy Maker, who had formed thee from the slime of the earth. '
  'As thy soul goeth forth from the body, may the shining company of the Angels come to meet thee: may the court of the Apostles, thy judges, come to thee: may the triumphant army of white-robed Martyrs go out to thee: may the lily-bearing throng of shining Confessors surround thee: '
  'may the choir of rejoicing Virgins receive thee: and may the Patriarchs fold thee in the embrace of blessed rest in their bosom: ',
  'may Saint Joseph, most sweet Patron of the dying, lift thee up to great hope: may the holy Mother of God, the Virgin Mary, in her kindness turn her eyes upon thee: ',
  'may the face of Christ Jesus appear to thee gentle and joyful, and may he decree that thou be for ever among those who stand before him. Mayest thou know nothing of all that is dreadful in darkness, that hisseth in flames, that tormenteth in punishments. '
  'May most foul Satan with his followers give way to thee: as thou comest with the Angels at thy side, may he tremble, and flee into the monstrous void of everlasting night. Let God arise, and let his enemies be scattered: and let them that hate him flee from before his face. '
  'As smoke vanisheth, so let them vanish away: as wax melteth before the fire, so let the wicked perish at the presence of God: and let the just feast, and rejoice before God. Let all the legions of hell therefore be confounded and put to shame, and let not the ministers of Satan dare to hinder thy way. '
  'May Christ, who was crucified for thee, deliver thee from torment. May Christ, who vouchsafed to die for thee, deliver thee from eternal death. May Christ, the Son of the living God, set thee in the ever pleasant green places of his Paradise, and may he, the true Shepherd, know thee among his sheep. '
  'May he absolve thee from all thy sins, and set thee at his right hand in the lot of his elect. Mayest thou see thy Redeemer face to face, and, standing ever in his presence, behold with blessed eyes the Truth made most manifest. '
  'And so, set among the companies of the blessed, mayest thou enjoy the sweetness of the contemplation of God for ever and ever.']
E['susc'] = 'Receive, O Lord, thy ' + m('servant', 'handmaid') + ' into the place of salvation, which ' + HE + ' may hope for from thy mercy.'
E['comtibi'] = ('We commend to thee, O Lord, the soul of thy ' + m('servant', 'handmaid') + ' {Ng}, and we pray thee, O Lord Jesus Christ, Saviour of the world, that thou wouldst not refuse to place in the bosom of thy Patriarchs the soul for which in thy mercy thou didst come down to earth. '
  'Acknowledge, O Lord, thy creature, not made by strange gods, but by thee, the only living and true God: for there is no other God beside thee, and there is none according to thy works. Gladden, O Lord, ' + HIS + ' soul in thy presence, and remember not the iniquities and the drunkenness '
  'which the fury, or the heat, of evil desire hath stirred up. For though ' + HE + ' hath sinned, yet ' + HE + ' hath not denied the Father, and the Son, and the Holy Ghost, but hath believed, and hath had in ' + m('him', 'her') + ' a zeal for God, and hath faithfully adored God, who made all things.')
E['del'] = ('Remember not, we beseech thee, O Lord, the sins of ' + HIS + ' youth and ' + HIS + ' ignorances, but according to thy great mercy be mindful of ' + HIM + ' in the glory of thy brightness. May the heavens be opened to ' + HIM + ', may the Angels rejoice with ' + HIM + '. Receive, O Lord, thy '
  + m('servant', 'handmaid') + ' into thy kingdom. May Saint Michael, the Archangel of God, who was found worthy to be the leader of the heavenly host, receive ' + HIM + '. May the holy Angels of God come to meet ' + HIM + ', and bring ' + HIM + ' into the heavenly city Jerusalem. May blessed Peter the Apostle, '
  'to whom God gave the keys of the kingdom of heaven, receive ' + HIM + '. May Saint Paul the Apostle, who was worthy to be a vessel of election, help ' + HIM + '. May Saint John, the chosen Apostle of God, to whom the secrets of heaven were revealed, intercede for ' + HIM + '. '
  'May all the holy Apostles, to whom the Lord gave the power of binding and loosing, pray for ' + HIM + '. May all the Saints and Elect of God, who in this world have borne torments for the name of Christ, intercede for ' + HIM + ': that, set free from the bonds of the flesh, ' + HE
  + ' may be found worthy to come to the glory of the kingdom of heaven, by the gift of our Lord Jesus Christ: Who with the Father and the Holy Ghost liveth and reigneth world without end.')
E['clem'] = ('May the most merciful Virgin Mary, Mother of God, most loving comforter of those who mourn, commend to her Son the spirit of ' + m('his servant', 'his handmaid') + ' {Ng}: that by this motherly intercession ' + HE + ' may not fear the terrors of death, but, with her for companion, '
  'may joyfully enter the longed-for dwelling of the heavenly fatherland.')
E['conf'] = ('To thee I flee, Saint Joseph, Patron of the dying, and to thee, at whose blessed passing Jesus and Mary stood watching, I earnestly commend, by both those dearest pledges, the soul of this ' + m('servant', 'handmaid') + ' {Ng}, labouring in the last agony: that under thy protection '
  'it may be delivered from the snares of the devil and from everlasting death, and be found worthy to come to eternal joys. Through the same Christ our Lord.')
E['tibi'] = ('To thee, O Lord, we commend the soul of thy ' + m('servant', 'handmaid') + ', that, dead to the world, ' + HE + ' may live to thee: and whatever sins ' + HE + ' hath committed through the frailty of ' + HIS + ' life among men, do thou wipe away by the pardon of thy most merciful goodness. ' + PER_EN)
E['mtuam'] = ('By the affection of pity we are constrained, O holy Lord, almighty Father, eternal God, to ask thy mercy for others, we who are in no way sufficient to make supplication for our own sins; yet, trusting in thy free goodness and thy wonted kindness, we beg thy clemency, that thou wouldst receive with pity '
  'the soul of thy ' + m('servant', 'handmaid') + ', returning to thee. May Michael, the Angel of thy covenant, be with ' + HIM + '; and vouchsafe to place ' + HIS + ' soul, by the hands of the holy Angels, among thy Saints and Elect in the bosom of Abraham, Isaac and Jacob, thy Patriarchs: that, delivered from the princes of darkness '
  'and from the places of punishment, it may no longer be confounded by any errors of its first birth, or of ignorance, or of its own iniquity or frailty; but rather may be acknowledged by thine own, and enjoy the rest of holy blessedness: and when the day of the great judgment shall come, ' + HE + ' may be raised up '
  'among thy Saints and Elect, and be filled for ever with the glory of the open vision of thee. ' + PER_EN)
E['omnh'] = ('Almighty everlasting God, who didst vouchsafe to breathe into the human body a soul after thy likeness: while at thy bidding dust returneth to dust, do thou command that thine image be joined with thy Saints and Elect in the everlasting dwellings; and as it returneth to thee from the land of Egypt, receive it gently and tenderly; '
  'and vouchsafe to send thy holy Angels to meet it, and to show it the way of justice, and to open the gates of thy glory. Drive away from it, we beseech thee, O Lord, all the princes of darkness, and acknowledge the %s which is thine: receive, O Lord, thy creature, not made by strange gods, but by thee, the only living and true God; '
  'for there is no other God beside thee, O Lord, and there is none according to thy works. Gladden, O most merciful God, the soul of thy ' + m('servant', 'handmaid') + ', and glorify it in the multitude of thy mercy: remember not, we beseech thee, ' + HIS + ' former iniquities, nor ' + HIS + ' drunkenness, which the fury of evil desire hath stirred up: '
  'for though ' + HE + ' hath sinned, yet ' + HE + ' hath not denied thee, but, marked with the sign of Faith, hath faithfully adored thee, who hast made all things, and ' + HIM + ' among them all: Who livest and reignest, God, world without end.')
E['diri'] = ('Struck by the newness of this cruel wound, and as it were pierced to the heart, we implore thy mercy with tearful voices, O Redeemer of the world, that thou wouldst gently and tenderly receive the soul of our ' + m('Brother', 'Sister') + ' as it returneth to thy clemency, who art the fountain of pity; and whatever stains it hath '
  'contracted from its dwelling in the flesh, do thou, O God, with thy wonted kindness, mercifully blot out, lovingly forgive, and give over to everlasting forgetfulness; and command that this soul, which is to give thee praise with the rest, and one day to return to its body, be numbered with the companies of thy Saints: '
  'Who livest and reignest, God, world without end.')
E['partem'] = 'May ' + HE + ' obtain a share in the blessed resurrection, and be found worthy to have eternal life in heaven: Through thee, O Jesus Christ, Saviour of the world, who with the Father and the Holy Ghost livest and reignest, God, world without end.'
E['soli'] = 'O God, to whom alone it belongeth to give healing after death, grant, we beseech thee, that the soul of thy ' + m('servant', 'handmaid') + ', stripped of the defilements of earth, may be numbered in the portion of thy redemption. ' + PER_EN
E['fid'] = ('O God, the Creator and Redeemer of all the faithful, grant to the souls of thy servants and handmaids the remission of all their sins: that through devout supplications they may obtain the pardon which they have always desired: '
  'Who livest and reignest with God the Father in the unity of the Holy Ghost, God, world without end.')
# the prayer "Proficiscere": the two editions name different choirs of heaven
PROF13 = ('Go forth, Christian soul, out of this world: In the name of God the Father ✠ almighty, who created thee. In the name of Jesus ✠ Christ, the Son of the living God, who suffered for thee. In the name of the Holy ✠ Ghost, who was poured forth upon thee. In the name of the Angels and Archangels. '
  'In the name of the Thrones and Dominations. In the name of the Principalities and Powers. In the name of the Cherubim and Seraphim. In the name of the Patriarchs and Prophets. In the name of the holy Apostles and Evangelists. In the name of the holy Martyrs and Confessors. '
  'In the name of the holy Monks and Hermits. In the name of the holy Virgins, and of all the Saints of God, men and women. This day may thy place be in peace, and thy dwelling in holy Sion. Through the same Christ our Lord.')
PROF30 = ('Go forth, Christian soul, out of this world, in the name of God the Father ✠ almighty, who created thee: in the name of Jesus ✠ Christ, the Son of the living God, who suffered for thee: in the name of the Holy ✠ Ghost, who was poured forth upon thee: in the name of the glorious and holy Mother of God, the Virgin Mary: '
  'in the name of blessed Joseph, the renowned Spouse of the same Virgin: in the name of the Angels and Archangels: in the name of the Thrones and Dominations: in the name of the Principalities and Powers: in the name of the Virtues, the Cherubim and the Seraphim: in the name of the Patriarchs and Prophets: '
  'in the name of the holy Apostles and Evangelists: in the name of the holy Martyrs and Confessors: in the name of the holy Monks and Hermits: in the name of the holy Virgins, and of all the Saints of God, men and women. This day may thy place be in peace, and thy dwelling in holy Sion. Through the same Christ our Lord.')
# the protestations
E['p1'] = ('In the name of the most holy Trinity, of the Father ✠, and of the Son ✠, and of the Holy ✠ Ghost. I, {Nn}, protest before thee, most holy Angel of God, to whom by the goodness of God I was entrusted from my mother’s womb, and before thee, my Father N., and before all of you who stand here, that I desire and will to die '
  'in that true Catholic Faith which the Holy, Roman and Apostolic Church professeth, and in which all the Saints have departed; and that I do not wish to live a moment longer than shall please the goodness of God, to whom in all things I submit my will in conformity with his.')
E['p2'] = ('Likewise I protest that under thine angelic protection, and with the help of the grace of God, I will depart, and that so I mean to die, without any despair or doubt of Faith: so that neither the greatness nor the number of my sins ought to plunge me into the pit of despair; for I know, and truly believe, that a single drop '
  'of his divine Blood, shed upon the altar of the Cross, would have been enough for the redemption of the whole human race, if it had so pleased the goodness of God.')
E['p3'] = ('I protest that if, from faintness of spirit before the dreadful judgment of God in which I shall have to stand, or by the temptation of the devil, or from weakness of reason (which God forbid), I should fall into any despair or doubt of Faith, I now, being of sound mind, revoke and annul that very thing, and will to have it as not done; '
  'for it will not come of a sound and deliberate mind; and I submit myself wholly to the goodness of God.')
E['p4'] = ('I protest also that, since the mercy of God is denied to no sinner who is contrite and hath confessed, and who desireth it for the remission of his sins, I ask that he would grant me the same mercy and remission. I desire it with my whole heart, and beg to obtain it by the merits of the most bitter death of Christ, '
  'and by the power of his most precious Blood, shed for me on the wood of his most holy Cross, and by the merits and prayers of his most holy Mother, and of all the holy Angels and Elect.')
E['p5'] = ('I protest also upon this petition, which I offer in humble prayer: that the goodness of God would receive me into the number of those men whom from eternity he hath preordained to be saved in the last judgment; even though, and however long, my sins should require that I bear the pains of Purgatory, '
  'if only I be not shut out from his goodness for ever.')
E['p6'] = ('Having made these protestations, most holy Angel of God, I commend to thee my last will and desire as the testament of my soul, that thou wouldst vouchsafe to impart to me three things from the testament of the Saviour. First, one tearful look and one sorrowful sigh out of the countless sorrows which he had as he hung alive '
  'for three hours upon the Cross, to soften the pains, sobs, groans and sighs by which I am now pressed; and that the Mother of all grace herself would share with me a single groan of her virginal heart, one sorrowful sigh and one tearful look, out of the countless sighs and tears which she had, standing beneath the Cross '
  'and gazing upon her Son, the Redeemer of the human race; receiving me into the number of those sinners who %s pardon and salvation from the Lord in the last judgment through her most holy merits and prayers.')
E['p6b'] = ('Secondly, may thine angelic goodness come to my help, that when my wretched heart shall be rent, and my wretched soul be parted from my body, I may then find a gracious Judge, for the sake of that divine charity in which his loving heart was rent on the Cross for the salvation of the world, '
  'and his most divine soul was parted from his most divine body.')
E['p6c'] = ('Lastly, most holy Angel of God, I commend to thee the last hour of my life and the going forth of my soul, that thou mayest guide me, and protect me from the enemies of my salvation; and that over these protestations thou wouldst be, wherever and as often as there shall be need, a faithful witness and protector against all dangers to my salvation.')
# the prayers in the agony
MER = ' feareth that ' + HE + ' hath deserved for ' + HIS + ' sins'
E['o1'] = ('O Lord Jesus Christ, by thine agony and thy most holy prayer, which thou didst pray for us on the Mount of Olives, when thy sweat became as drops of blood trickling down upon the ground: I beseech thee to vouchsafe to offer and show to God the Father almighty the abundance of thy bloody sweat, which in the anguish of thy fear '
  'thou didst pour out so plentifully for us, against the multitude of all the sins of this thy ' + m('servant', 'handmaid') + '; and deliver ' + HIM + ' in this hour of ' + HIS + ' death from all ' + HIS + ' anguish, which ' + HE + MER + ': Who with the Father and the Holy Ghost livest and reignest, God, world without end. Amen.')
E['o2'] = ('O Lord Jesus Christ, who didst vouchsafe to die for us on the Cross: I beseech thee to vouchsafe to offer and show to God the Father almighty, for the soul of this thy ' + m('servant', 'handmaid') + ', all the bitterness of thy sufferings and pains, which for us wretched sinners thou didst bear upon the Cross, '
  'and most of all in that hour when thy most holy soul went forth from thy most holy body; and deliver ' + m('his', 'her') + ' soul in this hour of death from all sins and sufferings, which ' + HE + MER + ': Who with the Father and the Holy Ghost livest and reignest, God, world without end. Amen.')
E['o3'] = ('O Lord Jesus Christ, who hast said by the mouth of the Prophet: I have loved thee with an everlasting love, therefore have I drawn thee, taking pity on thee: I beseech thee to vouchsafe to offer and show to God the Father almighty, for the soul of this thy ' + m('servant', 'handmaid') + ', that same charity of thine '
  'which drew thee from heaven to earth, to bear the bitterness of all thy sufferings; and deliver it from all the sufferings and pains which ' + HE + MER + ', and save ' + HIS + ' soul, in this hour of ' + HIS + ' departure, in eternal glory: and thou, most loving Lord Jesus Christ, who hast redeemed us '
  'with thy most precious Blood, have mercy on the soul of this thy ' + m('servant', 'handmaid') + ', and vouchsafe to lead it into the ever green and pleasant places of Paradise, that it may live to thee with an unseen love, which can never be parted from thee and from thine Elect: Who with the Father and the Holy Ghost livest and reignest, God, world without end. Amen.')
# the prayers to our Lady
E['m1'] = ('Mediatrix between God and men, and fountain of mercy, unceasingly pouring forth streams of abundant grace, O Mary: I ask thee, most sweet Mother of our Lord Jesus Christ, by that anguish which thou hadst in thy most loving heart, then and ever after, when Simeon, holy and aged, said in prophecy: '
  'Thine own soul a sword shall pierce: to pray that the same thy blessed Son, of his most bountiful clemency, may give to ' + m('this thy servant', 'this thy handmaid') + ', by that same anguish of thine, pardon of all ' + HIS + ' sins, and may deliver both me and ' + HIM + ' from all evils, past, present and to come. Amen.')
E['m2'] = ('Helper with God and men, and savour of everlasting peace, O Mary: I call upon thee, most beautiful Queen of Heaven, by that sorrowful anguish which thou hadst in thy most kind heart, because thou hadst lost thy most loving Son for three days: to ask him that, for the sake of that same anguish of thine, he would vouchsafe '
  'to give to ' + m('this thy servant', 'this thy handmaid') + ' full knowledge, perfect contrition, a pure confession, firm hope, sure confidence of never being parted from God, and a love so perfect and true that by that love ' + HE + ' may be found worthy to gain as great a reward in heaven as if ' + HE + ' had served '
  'more diligently for many years in the perfection of a most holy life. Amen.')
E['m3'] = ('Restorer of the weak, and most powerful medicine of the wounded soul, O Mary: I beg thee, glorious Lady, by that anguish which thou hadst in thy most merciful heart, because the perfidious Jews took and held captive the desired only Son of thy womb, of whom thou knewest in spirit that he was willing, and was bound, '
  'to suffer for the salvation of the human race: to entreat the same thy Son, the propitiation for the world, that for the sake of that same anguish of thine he may mercifully rescue ' + m('thy servant', 'thy handmaid') + ' from all captivity, and from all tribulation of body, and from anguish of soul, and from dangers, '
  'and from the temptations of the devils, and keep ' + HIM + ' from all evils for ever. Amen.')
E['m4'] = ('Light of the blind, and lamp of saving grace, O Mary: I entreat thee, most sweet and good Mother of God, by that anguish which thou hadst in thy most loving heart, because thy most beloved Son was fastened in thy sight, with the sharpest nails and without any pity, to the gibbet of the life-giving Cross '
  'by the most cruel Jews: to ask of the same thy Son that by that same anguish of thine he would kindle in the heart of this thy ' + m('servant', 'handmaid') + ' the fire of true love, through the fire of his love and of his Passion; whereby the same High Priest may lay ' + HIM + ' beneath the wood of the Cross and nourish ' + HIM + ', '
  'and may burn and glow without ceasing on the altar of ' + HIS + ' heart, in remembrance of his most holy Passion and death: so that ' + HE + ' may never forget his most sacred Passion. And if through great weakness, or through any other hindrance, ' + HE + ' should not be able to remember it, may ' + HE
  + ', by the sorrow of that same bitter Passion, be found worthy in the hour of ' + HIS + ' death to receive of his manifold mercy as great a reward in heaven as if ' + HE + ' had spent all ' + HIS + ' days in the memory of his most sacred Passion. Amen.')
E['m5'] = ('Advocate of all sinners whom the weight of their vices presseth down to damnation, and end of our misery, O Mary: I entreat thee, most venerable Lady of the world, by that anguish past bearing which thou hadst in thy most kind heart, in that hour when thy Son, the desired of all nations, and truly lovable to all, '
  'was taken down from the Cross with his wounds fresh, and red with his own blood, and was given by Joseph into thy bosom, he who is the crown of gladness of all the blessed on the throne of heaven: that for the sake of that same anguish of thine he may vouchsafe to go before ' + m('his servant', 'his handmaid') + ' with the abundance of his graces '
  'and of his plentiful mercy, and may give ' + HIS + ' body and ' + HIS + ' soul for ever into thy power, and into the bosom of thy most loving mercy, which thou dost graciously open to all who devoutly ask. And with deepest love I entreat that ' + HE + ' may be so received into that bosom full of groaning, for the sake of that most sweet little Child of thine, '
  'white and ruddy, chosen out of thousands, who was and is the treasure of all thy happiness, whom thou didst nurse at thine own breasts in thy most tender bosom: that in this present life, and above all in ' + HIS + ' last moments, ' + HE + ' may be found worthy to see thee with joy, and may have strength to give thanks to thy mercy for ever and ever. Amen.')

# ---------------------------------------------------------------- the Litany: (1913, 1930 where it differs, English, the answer: e = miserére, o = ora, p = oráte, l = líbera, r = te rogámus)
LIT = [
 ('Sancta María,', 0, 'Holy Mary,', 'o'), ('Sancta Dei Génitrix,', 0, 'Holy Mother of God,', 'o'), ('Sancta Virgo Vírginum,', 'Sancta Virgo vírginum,', 'Holy Virgin of virgins,', 'o'),
 ('Sancte Míchael,', 'Sancte Míchaël,', 'Saint Michael,', 'o'), ('Sancte Gábriel,', 0, 'Saint Gabriel,', 'o'), ('Sancte Ráphael,', 'Sancte Ráphaël,', 'Saint Raphael,', 'o'),
 ('Omnes sancti Angeli et Archángeli,', 0, 'All ye holy Angels and Archangels,', 'p'), ('Omnes sancti beatórum Spirítuum órdines,', 0, 'All ye holy orders of blessed Spirits,', 'p'),
 ('Sancte Joánnes Baptísta,', 0, 'Saint John the Baptist,', 'o'), ('Sancte Joseph,', 0, 'Saint Joseph,', 'o'), ('Omnes sancti Patriárchæ et Prophétæ,', 0, 'All ye holy Patriarchs and Prophets,', 'p'),
 ('Sancte Petre,', 0, 'Saint Peter,', 'o'), ('Sancte Paule,', 0, 'Saint Paul,', 'o'), ('Sancte Andréa,', 0, 'Saint Andrew,', 'o'), ('Sancte Jacóbe,', 0, 'Saint James,', 'o'), ('Sancte Joánnes,', 0, 'Saint John,', 'o'),
 ('Sancte Thoma,', 0, 'Saint Thomas,', 'o'), ('Sancte Jacóbe,', 0, 'Saint James,', 'o'), ('Sancte Philíppe,', 0, 'Saint Philip,', 'o'), ('Sancte Bartholomæe,', 'Sancte Bartholomǽe,', 'Saint Bartholomew,', 'o'),
 ('Sancte Matthæe,', 'Sancte Matthǽe,', 'Saint Matthew,', 'o'), ('Sancte Simon,', 0, 'Saint Simon,', 'o'), ('Sancte Thaddæe,', 'Sancte Thaddǽe,', 'Saint Thaddeus,', 'o'), ('Sancte Mathía,', 'Sancte Matthía,', 'Saint Matthias,', 'o'),
 ('Sancte Bárnaba,', 0, 'Saint Barnabas,', 'o'), ('Sancte Marce,', 0, 'Saint Mark,', 'o'), ('Sancte Luca,', 0, 'Saint Luke,', 'o'), ('Omnes sancti Discípuli Dómini,', 0, 'All ye holy Disciples of the Lord,', 'p'),
 ('Omnes sancti Innocéntes,', 0, 'All ye holy Innocents,', 'p'), ('Sancte Stéphane,', 0, 'Saint Stephen,', 'o'), ('Sancte Clemens,', 0, 'Saint Clement,', 'o'), ('Sancte Cornéli,', 0, 'Saint Cornelius,', 'o'),
 ('Sancte Cypriáne,', 0, 'Saint Cyprian,', 'o'), ('Sancte Laurénti,', 0, 'Saint Lawrence,', 'o'), ('Sancte Vincénti,', 0, 'Saint Vincent,', 'o'), ('Sancte Diónysi cum sóciis tuis,', 0, 'Saint Denis, with thy companions,', 'o'),
 ('Sancte Mauríti cum sóciis tuis,', 0, 'Saint Maurice, with thy companions,', 'o'), ('Sancte Januári cum sóciis tuis,', 0, 'Saint Januarius, with thy companions,', 'o'), ('Sancti Fabiáne et Sebastiáne,', 0, 'Saints Fabian and Sebastian,', 'p'),
 ('Sancti Cosma et Damiáne,', 0, 'Saints Cosmas and Damian,', 'p'), ('Sancte Thoma,', 0, 'Saint Thomas,', 'o'), ('Sancte Petre,', 0, 'Saint Peter,', 'o'), ('Sancte Joánnes cum sóciis tuis,', 0, 'Saint John, with thy companions,', 'o'),
 ('Omnes sancti Mártyres,', 0, 'All ye holy Martyrs,', 'p'), ('Sancte Sylvéster,', 0, 'Saint Sylvester,', 'o'), ('Sancte Gregóri,', 0, 'Saint Gregory,', 'o'), ('Sancte Pie,', 0, 'Saint Pius,', 'o'), ('Sancte Ambrósi,', 0, 'Saint Ambrose,', 'o'),
 ('Sancte Augustíne,', 0, 'Saint Augustine,', 'o'), ('Sancte Hierónyme,', 0, 'Saint Jerome,', 'o'), ('Sancte Hilári,', 0, 'Saint Hilary,', 'o'), ('Sancte Martíne,', 0, 'Saint Martin,', 'o'), ('Sancte Nicoláe,', 0, 'Saint Nicholas,', 'o'),
 ('Sancte Antoníne,', 0, 'Saint Antoninus,', 'o'), ('Sancte Pater Domínice,', 0, 'Holy Father Dominic,', 'o'), ('Sancte Pater Domínice,', 0, 'Holy Father Dominic,', 'o'), ('Sancte Thoma,', 0, 'Saint Thomas,', 'o'),
 ('Sancte Vincénti,', 0, 'Saint Vincent,', 'o'), ('Sancte Hyacínthe,', 0, 'Saint Hyacinth,', 'o'), ('Sancte Raymúnde,', 0, 'Saint Raymond,', 'o'), ('Sancte Ludovíce,', 0, 'Saint Louis,', 'o'), ('Sancte Antóni,', 0, 'Saint Anthony,', 'o'),
 ('Sancte Benedícte,', 0, 'Saint Benedict,', 'o'), ('Sancte Bernárde,', 0, 'Saint Bernard,', 'o'), ('Sancte Francísce,', 0, 'Saint Francis,', 'o'), ('Omnes sancti Confessóres,', 0, 'All ye holy Confessors,', 'p'),
 ('Sancta Anna,', 0, 'Saint Anne,', 'o'), ('Sancta María Magdaléna,', 0, 'Saint Mary Magdalene,', 'o'), ('Sancta Martha,', 0, 'Saint Martha,', 'o'), ('Sancta Felícitas,', 0, 'Saint Felicity,', 'o'), ('Sancta Perpétua,', 0, 'Saint Perpetua,', 'o'),
 ('Sancta Agatha,', 0, 'Saint Agatha,', 'o'), ('Sancta Lucía,', 'Sancta Lúcia,', 'Saint Lucy,', 'o'), ('Sancta Agnes,', 0, 'Saint Agnes,', 'o'), ('Sancta Cæcília,', 0, 'Saint Cecilia,', 'o'), ('Sancta Catharína,', 0, 'Saint Catherine,', 'o'),
 ('Sancta Margaríta,', 0, 'Saint Margaret,', 'o'), ('Sancta Ursula cum sodálibus tuis,', 0, 'Saint Ursula, with thy companions,', 'o'), ('Sancta Catharína,', 0, 'Saint Catherine,', 'o'), ('Sancta Rosa,', 0, 'Saint Rose,', 'o'),
 ('Sancta Agnes,', 0, 'Saint Agnes,', 'o'), ('Sancta Catharína,', 0, 'Saint Catherine,', 'o'), ('Omnes sanctæ Vírgines,', 'Omnes sanctæ Vírgines et Víduæ,', ('All ye holy Virgins,', 'All ye holy Virgins and Widows,'), 'p'), ('Omnes Sancti,', 0, 'All ye Saints,', 'p'),
 ('Propítius esto,', 0, 'Be merciful,', 'l'), ('A damnatióne perpétua,', 0, 'From everlasting damnation,', 'l'), ('A subitánea et improvísa morte,', 0, 'From sudden and unprovided death,', 'l'),
 ('Ab imminéntibus peccatórum suórum perículis,', 0, 'From the dangers of ' + HIS + ' sins that threaten ' + HIM + ',', 'l'), ('Ab infestatiónibus dæmonum,', 'Ab infestatiónibus dǽmonum,', 'From the assaults of the devils,', 'l'),
 ('Per mystérium sanctæ Incarnatiónis tuæ,', 0, 'Through the mystery of thy holy Incarnation,', 'l'), ('Per Passiónem et Crucem tuam,', 0, 'Through thy Passion and Cross,', 'l'), ('Per gloriósam Resurrectiónem tuam,', 0, 'Through thy glorious Resurrection,', 'l'),
 ('Per admirábilem Ascensiónem tuam,', 0, 'Through thy wonderful Ascension,', 'l'), ('Per grátiam sancti Spíritus Parácliti,', 'Per grátiam Sancti Spíritus Parácliti,', 'Through the grace of the Holy Ghost, the Paraclete,', 'l'), ('In die Judícii,', 0, 'In the day of Judgment,', 'l'),
 ('Peccatóres,', 0, 'We sinners,', 'r'), ('Ut iracúndiæ tuæ flagélla ab ' + m('eo', 'ea') + ' amóveas,', 0, 'That thou wouldst remove from ' + HIM + ' the scourges of thy wrath,', 'r'),
 ('Ut ejus spíritum a loco angústiæ líberes,', 0, 'That thou wouldst deliver ' + HIS + ' spirit from the place of anguish,', 'r'),
 ('Ut ' + m('eum', 'eam') + ' in regióne vivórum ætérnis gáudiis confovéri júbeas,', 0, 'That thou wouldst command that ' + HE + ' be cherished with eternal joys in the land of the living,', 'r'),
 ('Ut nos exaudíre dignéris,', 0, 'That thou wouldst vouchsafe to hear us,', 'r'), ('Fili Dei,', 0, 'Son of God,', 'r')]
P13 = {0: 175, 35: 176, 90: 177}; P30 = {0: 171, 10: 172, 68: 173}   # the page on which each invocation (counted from 0) begins
# where the books have more than "ora.", "oráte.", "líbera.", "te rogámus.": the whole answer, as printed
FULL13 = {0: 'Ora', 1: 'ora', 2: 'ora', 8: 'ora', 35: 'ora', 84: 'Líbera', 85: 'líbera', 86: 'líbera', 95: 'Te'}
FULL30 = {0: 'ora', 10: 'oráte', 38: 'oráte', 68: 'ora', 77: 'ora', 84: 'líbera', 95: 'te'}
MARKED = {0, 84, 95}   # the first of each kind, where the books print the ℟.

LIBERA = [('ex ómnibus perículis inférni, et de láqueis pœnárum, et ex ómnibus tribulatiónibus.', 0, 'from all the dangers of hell, and from the snares of punishment, and from all tribulations.'),
 ('Henoch et Elíam de commúni morte mundi.', 0, 'Henoch and Elias from the common death of the world.'), ('Noë de dilúvio.', 0, 'Noe from the flood.'), ('Abraham de Ur Chaldæórum.', 0, 'Abraham from Ur of the Chaldees.'), ('Job de passiónibus suis.', 0, 'Job from his sufferings.'),
 ('Isaac de hóstia, et de manu patris sui Abrahæ.', 0, 'Isaac from being sacrificed, and from the hand of his father Abraham.'), ('Lot de Sódomis, et de flamma ignis.', 0, 'Lot from Sodom, and from the flame of fire.'),
 ('Móysen de manu Pharaónis, regis Ægyptiórum.', 'Móysen de manu Pharaónis regis Ægyptiórum.', 'Moses from the hand of Pharao, king of the Egyptians.'), ('Daniélem de lacu leónum.', 0, 'Daniel from the den of lions.'),
 ('tres Púeros de camíno ignis ardéntis, et de manu regis iníqui.', 0, 'the three Children from the furnace of burning fire, and from the hand of the wicked king.'), ('Susánnam de falso crímine.', 0, 'Susanna from a false charge.'),
 ('David de manu regis Saul, et de manu Góliæ.', 'David de manu regis Saul, et de manu Golíæ.', 'David from the hand of king Saul, and from the hand of Goliath.'), ('Petrum et Paulum de carcéribus.', 0, 'Peter and Paul from their prisons.')]
L13 = [180] * 10 + [181] * 3; L30 = [177] * 9 + [178] * 4

CREDO13 = ('Credo in Deum Patrem omnipoténtem, Creatórem cæli et terræ, Et in Jesum Christum Fílium ejus únicum, Dóminum nostrum, Qui concéptus est de Spíritu sancto, natus ex María Vírgine, Passus sub Póntio Piláto, crucifíxus, mórtuus et sepúltus; Descéndit ad ínferos, tértia die resurréxit a mórtuis: '
  'Ascéndit ad cælos, sedet ad déxteram Dei Patris omnipoténtis: Inde ventúrus est judicáre vivos et mórtuos. Credo in Spíritum sanctum, Sanctam Ecclésiam cathólicam, sanctórum communiónem, Remissiónem peccatórum, Carnis resurrectiónem, Vitam ætérnam. Amen.')
CREDO30 = CREDO13.replace('cæli et', 'cœli et').replace('Spíritum sanctum', 'Spíritum Sanctum')
CREDOEN = ('I believe in God, the Father almighty, Creator of heaven and earth: and in Jesus Christ, his only Son, our Lord: who was conceived by the Holy Ghost, born of the Virgin Mary, suffered under Pontius Pilate, was crucified, dead, and buried. He descended into hell; the third day he rose again from the dead: '
  'he ascended into heaven, sitteth at the right hand of God the Father almighty: from thence he shall come to judge the living and the dead. I believe in the Holy Ghost, the holy Catholic Church, the communion of Saints, the forgiveness of sins, the resurrection of the body, and life everlasting. Amen.')
PATER = ('Pater noster[+, qui es in cælis, sanctificétur nomen tuum. Advéniat regnum tuum. Fiat volúntas tua, sicut in cælo et in terra. Panem nostrum quotidiánum da nobis hódie. Et dimítte nobis débita nostra, sicut et nos dimíttimus debitóribus nostris. '
         'Et ne nos indúcas in tentatiónem. Sed líbera nos a malo. Amen].')
AVE13 = 'Ave María[+ grátia plena, Dóminus tecum, benedícta tu in muliéribus, et benedíctus fructus ventris tui Jesus. Sancta María Mater Dei ora pro nobis peccatóribus, nunc et in hora mortis nostræ. Amen].'
AVE30 = 'Ave, María[+ grátia plena, Dóminus tecum, benedícta tu in muliéribus, et benedíctus fructus ventris tui, Jesus. Sancta María Mater Dei ora pro nobis peccatóribus, nunc et in hora mortis nostræ. Amen].'
AVEEN = 'Hail Mary, full of grace, the Lord is with thee: blessed art thou among women, and blessed is the fruit of thy womb, Jesus. Holy Mary, Mother of God, pray for us sinners, now and at the hour of our death. Amen.'
REST = 'Eternal rest give to ' + HIM + ', O Lord; and let perpetual light shine upon ' + HIM + '.'
RESTS = 'Eternal rest give to them, O Lord; and let perpetual light shine upon them.'   # at the end of the psalms
WRAP = re.compile(r'(?<![\w{|])(ejus|ei|illi|suórum|suis|sibi|sui|suæ|obtíneat|Requiéscat)(?![\w|}])')

def rite(a):
    """a: the edition of 1913; else that of 1930"""
    ed, T = ('1913', T13) if a else ('1930', T30)
    pg = (lambda n: 'Processionarium 1913, p. %d (pdf %d)' % (n, n + 16)) if a else (lambda n: 'Processionarium 1930, p. %d (pdf %d)' % (n, (n - n % 2 + 26) // 2))
    def pp(p, q):
        x, y = [re.search(r'pdf (\d+)', pg(z)).group(1) for z in (p, q)]
        return re.sub(r'p\. \d+ \(pdf \d+\)', 'pp. %d-%d (pdf %s)' % (p, q, x if x == y else x + '-' + y), pg(p))
    brev = (lambda p, f: 'Breviarium 1909, vol. 1, p. %s (pdf %s)' % (p, f)) if a else (lambda p, f: 'Breviarium 1924, p. %s (pdf %s)' % (p, f))
    X = lambda x, y: x if a else y
    def L(k, la, en, p, **o):
        if re.search(r'\{[^N]', en) and not re.search(r'\{[^N]', la): la, c = WRAP.subn(lambda q: m(q.group(1), q.group(1)), la, count=1)   # (a Latin word that serves both, where the English has "his" or "her")
        return dict(k=k, la=la, en=en, src=pg(p) if isinstance(p, int) else pp(*p) if isinstance(p, tuple) else p, **o)
    def t(k, kind='P', **o): return L(kind, T[k][1], o.pop('en', None) or E[k], T[k][0], **o)
    amen = lambda p, **o: L('A', 'Amen.', 'Amen.', p, **o)
    orem = lambda p, **o: L('O', X('Orémus.', 'Orémus'), 'Let us pray.', p, **o)
    orat = lambda p, **o: L('H2', X('Oratio.', 'Oratio'), 'Prayer', p, x='full', **o)
    dom = lambda p, **o: [L('V', 'Dóminus vobíscum.', EN_DOM[0], p, **o), L('A', 'Et cum spíritu tuo.', EN_DOM[1], p, **o)]
    kyr = lambda la, p, **o: L('T', la, A['kyr'], p, **o)
    def cut(key, marks):
        """a rubric of the book in its pieces: each begins with the words given"""
        s = T[key][1]; at = [s.index(x) for x in marks] + [len(s)]; assert at[0] == 0 and at == sorted(at), (ed, key, at)
        return [s[i:j].strip() for i, j in zip(at, at[1:])]
    short = lambda sh, p, **o: L('R', '-', '-', p, x='short', sh=sh, **o)
    YES, REL, LAY = {'if': 'prot=yes'}, {'if': 'dyp=rel'}, {'if': 'dyp=sec'}
    Pp = []
    part = lambda id, en, lines, **o: Pp.append(dict(id=id, en=en, lines=lines, **o))
    pat = brev(*X(('1', 87), ('1', 77)))

    # 1. the signal
    q0, q1 = X((174, 174), (170, 171)); q1 = X(174, 171)
    r = cut('r0', ['Cum Frater', 'Et statim', 'Et si nox', 'Sacrista autem']); s = cut('r1', ['Si Fratres', 'Si vero sint', 'Et dicto', 'subjungente', 'absque', 'Si autem in', 'Qui autem'])
    TB, OF = 'If the community is at table', 'If the community is at Mass or at the Office'
    h1, h2 = brev(*X(('26', 112), ('21', 99))), None
    g1, g2 = X((brev('201*', 1507),) * 2, (brev('175*', 2073), brev('176*', 2074)))
    D = 'Dómine' 
    sig = [
      L('R', r[0], 'When a friar is very near to death, let the board be struck with quick strokes in the cloister, and in other places if need be.', X(174, 170),
        sh='When a ' + FR + ' is very near to death, the board (*tabella*) is struck with quick strokes in the cloister, and in other places if need be.',
        note='Our explanation: the tabella is a board that is struck to give a signal. It takes the place of the bells from Holy Thursday to Holy Saturday, and the friars are woken with it for Matins (Cæremoniale 1869, n. 618).'),
      L('R', r[1], 'And at once let all the friars, wherever they may be, run to the dying man, saying *I believe in God*, etc., and let them go on to the end of it, loud enough to be heard, repeating it until they come to the sick man.', X(174, 170),
        sh='At once all the ' + FRS + ', wherever they are, run to the dying ' + FR + ', saying the Creed. They go on to the end of it, loud enough to be heard, and repeat it until they come to the sick ' + FR + ':'),
      L('T', X(CREDO13, CREDO30), CREDOEN, pat, help=1, note='The Processional prints only “Credo in Deum”. The words are those of the Apostles’ Creed at the head of the Breviary' + X('.', '; the page prints “cœli” there, and “Maria Virgine” without the accents.')),
      L('R', r[2], 'And if it is night, let the Sacristan see that candles are lighted on the way to the infirmary: but let watchmen stay in the church, in the dormitory and in the cloister, if need be.', X(174, (170, 171)),
        sh='If it is night, the Sacristan sees that candles are lighted on the way to the infirmary; but watchmen stay in the church, in the dormitory and in the cloister, if need be.'),
      L('R', r[3], 'And let the Sacristan bring the Prelate a%s stole and the Collectarium; and let him send friars to bring the cross, if it is not there, and holy water.' % X('', ' violet'), q1,
        sh='The Sacristan brings the Prelate a%s stole and the Collectarium, and sends ' % X('', ' violet') + FRS + ' to bring the cross, if it is not there, and holy water.',
        note=X('The Order’s Cæremoniale (1869, n. 567) has a violet stole for the Commendation of the soul; so has the Processional of 1930. ', '') + 'Our explanation: the Collectarium is the Order’s book of the prayers.'),
      L('R', s[0], 'If the friars are sitting at a meal, and are at the beginning of the meal or in the middle, on hearing the signal let all go out quickly, and let *But thou* not be said, the refectorian staying to watch the refectory.', q1, fold=TB,
        sh='If the ' + FRS + ' are sitting at a meal, and are at the beginning of it or in the middle: on hearing the signal all go out quickly, and *Tu autem* is not said. The refectorian stays to watch the refectory.'),
      L('R', s[1], 'But if they are near the end of the meal, at a sign from the Prior let *But thou* be said.', q1, fold=TB, sh='But if they are near the end of the meal, at a sign from ' + PRI + ' this is said:'),
      L('V', X('Tu autem Dómine miserére nostri.', 'Tu autem Dómine miserére nostri.'), 'But thou, O Lord, have mercy upon us.', h1, help=1, fold=TB, note='The Processional prints only the first words of this and of the graces. They are written out from the Breviary (%s). There Confiteántur and Agimus tibi grátias belong to dinner, Benedíctus Deus to supper, and Memóriam to supper and to dinner on a fast day; and Glória Patri follows the verse.' % X('1909, vol. 1, p. 201*', '1924, pp. 175*-176*')),
      L('A', 'Deo grátias.', 'Thanks be to God.', h1, help=1, fold=TB),
      L('R', s[2], 'And when the verse *Let all thy works praise thee*, or *He hath made a remembrance*, has been said quickly,', q1, fold=TB, sh='And when this verse has been said quickly:'),
      L('T', 'Confiteántur tibi Dómine ómnia ópera tua: et Sancti tui benedícant tibi.', 'Let all thy works, O Lord, praise thee: and let thy saints bless thee.', g1, help=1, fold=TB),
      short('or this:', q1, fold=TB),
      L('T', 'Memóriam fecit mirabílium suórum miséricors et miserátor Dóminus: escam dedit timéntibus se.', 'He hath made a remembrance of his wonderful works, being a merciful and gracious Lord: he hath given food to them that fear him.', g2, help=1, fold=TB),
      L('R', s[3], 'the Hebdomadarian adding *We give thee thanks*, or *Blessed be God in his gifts*, etc.,', q1, fold=TB, sh='and the Hebdomadarian has added:'),
      L('T', 'Agimus tibi grátias omnípotens Deus pro univérsis benefíciis tuis: Qui vivis et regnas per ómnia sæcula sæculórum.', 'We give thee thanks, almighty God, for all thy benefits: who livest and reignest world without end.', g2, help=1, fold=TB), amen(g2, help=1, fold=TB),
      short('or:', q1, fold=TB),
      L('T', 'Benedíctus Deus in donis suis, et sanctus in ómnibus opéribus suis: Qui vivit et regnat per ómnia sæcula sæculórum.', 'Blessed be God in his gifts, and holy in all his works: who liveth and reigneth world without end.', g2, help=1, fold=TB), amen(g2, help=1, fold=TB),
      L('R', s[4], 'let them go out at once without the psalm, saying *I believe in God*, as above.', q1, fold=TB, sh='they go out at once without the psalm, saying the Creed, as above.'),
      L('R', s[5], 'But if they are in the oratory at Mass, or at the canonical Hours, let those go out first to whom the Prior himself makes a sign: and let the others, finishing what has been begun, follow them.', X((174, 175), 171), fold=OF,
        sh='But if they are in the oratory at Mass, or at the canonical Hours, those go out first to whom ' + PRI + ' ' + m('himself', 'herself') + ' makes a sign; the others finish what has been begun, and follow them.')]
    part('sig', 'The signal, and the gathering of the community', [dict(l, **REL) for l in sig])

    # 1b. the chapter for lay people, up to the Protestations
    sq = X(212, 210)
    lab = lambda k, i, **o: L(k, SEC[i][0], SEC[i][1], sq, sh=SEC[i][2], **o)
    que = [L('H', 'De Commendatione Animæ pro sæcularibus personis' + X('.', ''), 'The Commendation of the Soul for Lay People', sq, x='full'), lab('R', 0), lab('R', 1), L('V', 'Pax huic dómui.', A['pax'], sq), L('A', 'Et ómnibus habitántibus in ea.', A['pax2'], sq),
           lab('R', 2), lab('R', 3), lab('R', 4)]
    for i, (p, r, la, en, an, ae) in enumerate(QU):
        p = p if a else r; la = la if a else la.replace('charíssim', 'caríssim').replace('hæreses', 'hǽreses'); e = p[-1] if isinstance(p, tuple) else p   # (the answer stands on the page where the question ends)
        que.append(L('T', la, en, p, **({'lab': 'S.'} if i else {})))
        if i == 1: que[-1]['note'] = 'In the book “S.” stands for Sacerdos, the priest.'
        que += [L('A', an, ae, e)] if i else [L('R', 'Respondeat Infirmus:', 'Let the sick man answer:', e, sh='The sick ' + FR + ' answers:'), L('T', an, ae, e)]
    part('que', 'The friars at the bedside, and the questions to the dying', [dict(l, **LAY) for l in que])

    # 2. the Litany
    lit = [L('R', s[6], 'Let those who come first to the dying man begin the Litany at once: let a priest with a stole read it, and let the rest answer, in this way:', X(175, 171),
             sh='Those who come first to the dying ' + FR + ' begin the Litany at once. A priest with a stole reads it, and the others answer, in this way:')]
    V1 = dict(ve=1); p0 = X(175, 171)
    Ky = X('Kyrie', 'Kýrie')
    lit += [L('T', '%s, eléison. ℟. %s, eléison.' % (Ky, Ky), 'Lord, have mercy. ℟. Lord, have mercy.', p0, **V1), L('T', 'Christe, eléison. ℟. Christe, eléison.', 'Christ, have mercy. ℟. Christ, have mercy.', p0, **V1),
            L('T', 'Christe, audi nos. ℟. Christe, exáudi nos.', 'Christ, hear us. ℟. Christ, graciously hear us.', p0, **V1)]
    for x, y, en in ((X('Pater de cælis', 'Pater de cælis'), X(' Deus,', ', Deus,'), 'God the Father of heaven,'), ('Fili, Redémptor', ' mundi, Deus,', 'God the Son, Redeemer of the world,'), (X('Spíritus sancte', 'Spíritus Sancte'), X(' Deus,', ', Deus,'), 'God the Holy Ghost,'), ('Sancta Trínitas,', ' unus Deus,', 'Holy Trinity, one God,')):
        lit.append(L('T', '%s%s miserére ei. ℟. %s[+%s miserére ei].' % (x, y, x, y), '%s have mercy on %s. ℟. %s have mercy on %s.' % (en, HIM, en, HIM), p0, **V1))
    pr = p0; O = m('eo', 'ea'); EUM = m('eum', 'eam')
    for i, (la, lb, en, k) in enumerate(LIT):
        pr = X(P13, P30).get(i, pr); la = la if a or not lb else lb; en = en if isinstance(en, str) else X(*en); w = X(FULL13, FULL30).get(i); o = dict(ve=1)
        if k in 'op': ans = '%s%s.' % (w or {'o': 'ora', 'p': 'oráte'}[k], ' pro ' + O if w else '[+ pro ' + O + ']'); ae = 'pray for ' + HIM + '.'
        elif k == 'l': ans = (w or 'líbera') + (' ' + EUM + ', Dómine.' if w else '[+ ' + EUM + ', Dómine].'); ae = 'deliver ' + HIM + ', O Lord.'
        else: ans = (w or 'te') + (' rogámus, audi nos.' if w else ' rogámus[+, audi nos].'); ae = 'we beseech thee, hear us.'
        if a and la.startswith('Sancte Diónysi'): o['fix'] = 'The book prints “Dionysi”, without the accent.'
        if not a and i == 55: o['fix'] = 'The book prints a semicolon after “Domínice” here, a slip of the type.'
        if not a and i == 67: o['fix'] = 'The book prints “Magdalena”, without the accent.'
        r_ = '℟. ' if i in MARKED else ''
        lit.append(L('T', la + ' ' + r_ + ans, en + ' ' + r_ + ae, pr, **o))
    pa = X(177, 173); AG = 'Agnus Dei, qui tollis peccáta mundi, ℟. '; AE = 'Lamb of God, who takest away the sins of the world, ℟. '
    lit += [L('T', AG + X('Parce', 'parce') + ' ei, Dómine.', AE + 'spare ' + HIM + ', O Lord.', pa, **V1), L('T', AG + X('Líbera ', 'líbera ') + EUM + ', Dómine.', AE + 'deliver ' + HIM + ', O Lord.', pa, **V1), L('T', AG + X('Miserére', 'miserére') + ' ei.', AE + 'have mercy on ' + HIM + '.', pa, **V1)]
    part('lit', 'The Litany', lit)

    # 3. the versicles and the prayer
    v = X(177, 174)
    lor = [L('R', 'Deinde ab omnibus communiter dicatur:', 'Then let there be said by all together:', v, sh='Then this is said by all together:'),
      kyr(X('Kyrie, eléison. Christe, eléison. Kyrie, eléison.', 'Kýrie, eléison. Christe, eléison, Kýrie, eléison.'), v),
      L('R', X('postea *Pater noster.* secreto.', 'postea *Pater noster,* secreto.'), 'afterwards *Our Father*, silently.', v, sh='afterwards, silently:'),
      L('T', PATER, A['pn'], v, note='The Processional prints only “Pater noster”. The words are those of the Breviary (%s).' % X('1909, vol. 1, p. 1', '1924, p. 1')),
      L('R', 'Quo finito, dicat Sacerdos:', 'When it is ended, let the priest say:', v, sh='When it is ended, the priest says:'),
      L('V', 'Et ne nos indúcas in tentatiónem.', A['ne'], v), L('A', 'Sed líbera nos a malo.', A['ne2'], X(183, 180), ref=1)]
    for k, la, i, j in [('V', X(m('Salvum fac servum tuum.', 'Salvam fac ancíllam tuam.'), m('Salvum fac servum tuum', 'Salvam fac ancíllam tuam') + '.'), 0, 0), ('A', 'Deus meus sperántem in te.', 0, 1),
        ('V', X('Mitte ei Dómine auxílium de sancto;', 'Mitte ei, Dómine, auxílium de sancto;'), 1, 0), ('A', 'Et de Sion tuére ' + EUM + '.', 1, 1), ('V', 'Nihil profíciat inimícus in ' + O + '.', 2, 0), ('A', 'Et fílius iniquitátis non appónat nocére ei.', 2, 1),
        ('V', X('Esto ei Dómine turris fortitúdinis.', 'Esto ei, Dómine, turris fortitúdinis.'), 3, 0), ('A', 'A fácie inimíci.', 3, 1), ('V', X('Dómine exáudi oratiónem meam.', 'Dómine, exáudi oratiónem meam.'), 4, 0), ('A', 'Et clamor meus ad te véniat.', 4, 1)]:
        en = re.sub(r'\{([^{}|]*)\|([^{}|]*)\|[^{}]*\}', lambda q: m(q.group(1), q.group(2)), A['v'][i][j])
        if i == 0 and j: en = 'That trusteth in thee, O my God.'
        lor.append(L(k, la, en, v))
    e2 = {} if a else {'fix': 'The book prints “Omnipótens”, a slip of the type.'}
    r2 = cut('r2', ['Finitis Litaniis', 'et cum viderit'])
    lor += dom(v) + [orem(v), t('conserv', **e2), amen(X(178, 174)),
      L('R', r2[0], 'When the Litany is ended, if the friar or sister is still alive, the Protestations may be read to him by the Father who is priest, which are found below in the Commendation of the soul for seculars; and the Prayers may be said by him which are likewise given below, together with the Passions of the Lord, '
        'either all, or some of them, as shall be needed;', X(178, 174),
        sh='When the Litany is ended, if the ' + FR + ' is still alive, the Father who is priest may read to ' + HIM + ' the Protestations, which stand in the Commendation of the soul for lay people, and say the prayers which stand there too, together with the Passions of the Lord: all of them, or some, as is needed[[prot=yes|:]][[prot=no|.]]',
        note='That chapter stands in the book on pp. %s. Before the Protestations it has the questions to the dying (pp. %s), which this rubric does not name; the whole chapter is shown here when “A lay person” is chosen in the settings.' % X(('212-221', '212-214'), ('210-219', '210-213')), **REL)]
    part('lor', 'The prayers after the Litany', lor)

    # 4. the protestations and the prayers, from the chapter for seculars
    x0 = X(214, 213)
    pro = [t('p0', 'R', en='¶ The sick man may also make the following protestations, most useful against the temptations of the devil, if he is still of sound mind.', sh='The sick ' + FR + ' may also make the following protestations, most useful against the temptations of the devil, if ' + HE + ' is still of sound mind:', **YES)]
    for i, k, la, en in ((1, 'p1', 'Prima', 'First'), (2, 'p2', 'Secunda', 'Second'), (3, 'p3', 'Tertia', 'Third'), (4, 'p4', 'Quarta', 'Fourth'), (5, 'p5', 'Quinta', 'Fifth'), (6, 'p6', 'Sexta', 'Sixth')):
        p = T[k][0]; pro += [L('H2', la + ' Protestatio' + X('.', ''), en + ' Protestation', p if isinstance(p, int) else p[0], **YES), t(k, 'T', en=E['p6'] % X('obtain', 'shall obtain') if i == 6 else None, **YES)]
    pro += [t('p6b', 'T', **YES), t('p6c', 'T', **YES)]
    part('prot', 'The Protestations of the dying', pro, **YES)
    y0 = X(216, 215)
    KY1 = X('Kyrie eléison. Christe[+ eléison]. Kyrie[+ eléison].', 'Kýrie, eléison. Christe[+, eléison]. Kýrie[+, eléison].')
    kpa = lambda p, **o: [kyr(KY1, p, **YES), L('T', PATER, A['pn'], p, **YES), L('T', X(AVE13, AVE30), AVEEN, p, **dict(o, **YES))]
    ago = [L('R', 'Cum homo est in agonia mortis, legendæ sunt sequentes Orationes.', 'When a man is in the agony of death, the following prayers are to be read.', y0, sh='When someone is in the agony of death, the following prayers are to be read.', **YES),
      L('R', 'In primis dicatur:', 'First of all let there be said:', y0, sh='First of all is said:', **YES)] + kpa(y0, note='The Processional prints only the first words of the Kyrie, the Our Father and the Hail Mary. The Our Father and the Hail Mary are written out from the Breviary (%s).' % X('1909, vol. 1, pp. 1 and 235*', '1924, pp. 1 and 200*'))
    f1 = {} if a else {}; op = X((217, 217, (217, 218)), (215, (215, 216), 216)); oo = X((217, 217, 217), (215, 215, 216))
    f2 = [{}, {}, {}] if a else [{}, {'fix': 'The book prints “famulæ”, without the accent.'}, {'fix': 'The book prints “per eos Prophétæ”, a slip of the type for “per os Prophétæ” (so in 1913, p. 217).'}]
    for i in range(3):
        k = 'o%d' % (i + 1); assert T[k][0] == op[i], (ed, k, T[k][0]); ago += [orat(oo[i], **YES), t(k, **dict(f2[i], **YES))]
        if i < 2: ago += kpa(X(217, 215 if i == 0 else 216))
    part('ago', 'The prayers for one in agony', ago, **YES)
    b0 = X(218, 216)
    bmv = [L('R', X('Postea, si adhuc vixerit, subjungendæ sunt infrascriptæ Orationes, cum totidem Ave María.', 'Postea, si adhuc vixerit, subjungendæ sunt infrascriptæ Orationes, cum totidem Ave, María.'), 'Afterwards, if he is still alive, the prayers written below are to be added, with as many Hail Marys.', b0,
             sh='Afterwards, if ' + HE + ' is still alive, the prayers written below are added, with as many Hail Marys:', **YES),
      L('H', 'Orationes ad beatam gloriosamque Dei Genitricem Virginem Mariam' + X('.', ''), 'Prayers to the blessed and glorious Virgin Mary, Mother of God', b0, x='full', **YES)]
    hp = X((218, 218, 219, 219, 220), (216, 217, 217, 218, 218)); ap = X((218, 219, 219, 220, 220), (217, 217, 217, 218, 219))
    for i, (la, en) in enumerate((('Prima', 'First'), ('Secunda', 'Second'), ('Tertia', 'Third'), ('Quarta', 'Fourth'), ('Quinta', 'Fifth'))):
        av = X(AVE13 if i < 3 else AVE13.replace('Ave María', 'Ave, María'), AVE30)
        bmv += [L('H2', la + ' Oratio' + X('.', ''), en + ' Prayer', hp[i], **YES), t('m%d' % (i + 1), **YES), L('T', av, AVEEN, ap[i], **YES)]
    z = X(220, 219)
    bmv += [L('R', X('Hic Passiones', 'Hic passiones') + ' D. N. J. C. præleguntur Infirmo, vel omnes, vel aliquæ earum, etiam repetendæ, si opus fuerit.', 'Here the Passions of our Lord Jesus Christ are read to the sick man, all of them, or some, and they are to be repeated if need be.', z,
             sh='Here the Passions of our Lord Jesus Christ are read to the sick ' + FR + ', all of them, or some, and they are repeated if need be.', note='The book does not print the Passions here.', **YES)]
    cum = L('R', X('Cum Infirmus evidentibus signis morti proximus fuerit, intermissis Passionibus, dicatur commendatio Animæ, ut supra, pag. 174. cum sequentibus Orationibus, usque ad pag. 182.', 'Cum Infirmus evidentibus signis morti proximus fuerit, intermissis Passionibus, dicatur commendatio Animae, ut supra, pag. 170, cum sequentibus Orationibus, usque ad pag. 180.'),
        'When by clear signs the sick man is near to death, let the Passions be broken off, and let the Commendation of the soul be said, as above, p. %s, with the prayers that follow, as far as p. %s.' % X((174, 182), (170, 180)), X(221, 219),
        sh='[[dyp=sec|When clear signs show that the sick ' + FR + ' is near to death, the Passions are broken off, and the Commendation of the soul is said, as it stands below, with the prayers that follow.]]')
    # (for a lay person the note says what of the pages named stands only with the form for a friar or a sister)
    bmv += [dict(cum, **{'if': 'dyp=rel&prot=yes'}), dict(cum, **{'if': 'dyp=sec&prot=yes', 'note': 'On pp. %s stand first the signal and the gathering of the community in the convent. They are given with the form for a friar or a sister, and so are the two rubrics that name a friar or a sister only: on the reading of the Protestations (p. %d), and on the habit in which a friar is buried (p. %d).' % X(('174-175', 178, 185), ('170-171', 174, 183))}),
      L('R', 'Mox autem, ut Infirmus obierit, dicatur commendatio Animæ a Sacerdote cum Stola, ut pag. %d.' % X(182, 180), 'And as soon as the sick man has died, let the Commendation of the soul be said by the priest with a stole, as on p. %d.' % X(182, 180), X(221, 219),
        sh='[[dyp=sec|As soon as the sick ' + FR + ' has died, the Commendation of the soul is said by the priest with a stole, as it stands below under “When the soul has departed”.]]', **YES)]
    part('bmv', 'The prayers to the blessed and glorious Virgin Mary, Mother of God', bmv, **YES)

    # 5. the Commendation
    p1 = X(178, 175); p2 = X(179, 175); c0, c1 = X(180, 177), X(181, 178)
    SV, SE = X('servi tui', 'servi tui'), 'O Lord, the soul of thy ' + m('servant', 'handmaid')
    LI = X('Líbera Dómine ánimam ', 'Líbera, Dómine, ánimam ') + m('servi tui', 'ancíllæ tuæ')
    pro = [L('R', r2[1], 'and when he sees by clear signs that the sick man is near to death, let him break off the Passions and say the following Commendation of the soul, which is according to the use of the Roman Church; and if the dying person is a woman, let the masculine words be changed into the feminine, wherever she is mentioned.',
             X(178, (174, 175)), sh='When the priest sees by clear signs that the sick ' + FR + ' is near to death, he breaks off the Passions and says the following Commendation of the soul, which is according to the use of the Roman Church. If the dying person is a woman, the masculine words are changed into the feminine wherever she is mentioned:',
             note='The words change here with the settings.' + X(' For a woman they are the book’s own forms on pp. 177 and 178.', '')),
      t('prof', 'F', en=X(PROF13, PROF30)), amen(p1), orem(p1), t('miser'), amen(p2),
      t('comm', 'F', en=X(COMM[0] + COMM[2], COMM[0] + COMM[1] + COMM[2])), amen(X(180, 176)), orat(c0), t('susc'), amen(c0)]
    for i, (la, lb, en) in enumerate(LIBERA):
        p = X(L13, L30)[i]; la = la if a or not lb else lb
        o = {} if i or a else {'note': 'The book prints “ancíllæ tuæ et sic deinceps”: for a sister the feminine is used from here on.'}
        pro += [L('P', LI + (' ' if i == 0 else ', sicut liberásti ') + la, 'Deliver, ' + SE + (' ' if i == 0 else ', as thou didst deliver ') + en, p, **o), amen(p)]
    fx = {'fix': 'The book prints “insunuáre”, a slip of the type (the Breviary of 1909 has “insinuáre”, p. 244*).'} if a else {'fix': 'The book prints “precamurque”, without the accent.'}
    pro += [L('P', 'Et sicut beatíssimam Theclam, Vírginem et Mártyrem tuam, de tribus atrocíssimis torméntis liberásti, sic liberáre dignéris ánimam hujus ' + m('servi tui', 'ancíllæ tuæ') + ', et tecum fácias in bonis congaudére cæléstibus.',
        'And as thou didst deliver most blessed Thecla, thy Virgin and Martyr, from three most cruel torments, so vouchsafe to deliver the soul of this thy ' + m('servant', 'handmaid') + ', and make it to rejoice with thee in the good things of heaven.', c1), amen(c1),
      orat(c1), t('comtibi', **fx), orat(c1), t('del'), amen(X(182, 179))]
    if not a: pro += [orat(179), t('clem'), amen(179), orat(179), t('conf', fix='The book prints “mereatur”, without the accent.'), amen(179)]
    part('pro', 'The Commendation of the soul', pro)

    # 6. if the agony lasts
    w = X(182, 180); r3 = cut('r3', ['Si anxiatur', 'Si autem', 'Et Prior', 'Qui cum certo'])
    NG = 'The Processional only names these psalms. They stand here as in the Breviary of ' + X('1909', '1924') + '. Psalm 118 is set out in the parts in which it is said at Prime, Terce, Sext and None.'
    ND = 'If death does not come yet'
    def ps118(fold, note=''):
        q = psalm(ed, 118, fold, note); o = q[:1]
        for i, l in enumerate(q[1:]):
            if i and i % 16 == 0: o.append(dict(k='H2', la='Psalmus 118, %d-%d' % (i + 1, min(i + 16, 176)), en='Psalm 118, verses %d-%d' % (i + 1, min(i + 16, 176)), src=l['src'], help=1, fold=fold))
            o.append(l)
        return o
    part('anx', 'If the agony lasts', [
      L('R', r3[0], 'If the soul is still in anguish, let these psalms be said, namely: Psalm 117, *Give praise to the Lord*, and the whole of Psalm 118, *Blessed are the undefiled*, divided as it is among the Hours, without *Glory be to the Father*.', w,
        sh='If the soul is still in anguish, these psalms are said: Psalm 117, and the whole of Psalm 118, divided as it is among the Hours, without *Glória Patri*:')] + psalm(ed, 117, 'Psalm 117, Confitémini Dómino', NG) + ps118('Psalm 118, Beáti immaculáti') + [
      L('R', r3[1], 'But if, when all these things are finished, he has not yet died, let them go away, leaving the cross and the holy water there.', w, fold=ND, sh='But if, when all these things are finished, ' + HE + ' has not yet died, they go away, leaving the cross and the holy water there.'),
      L('R', r3[2], 'And let the Prior see to some friars who are to stay there and say the Psalter without *Glory be to the Father*.', w, fold=ND, sh='{The Prior|The Prioress|The Prior|The Prior} sees to some ' + FRS + ' who are to stay there and say the Psalter, without *Glória Patri*.'),
      L('R', r3[3], 'And when these see by a sure sign that the friar is about to die, let them strike the board again and call the friars; and let them repeat the Commendation of the soul, as above.', w, fold=ND,
        sh='When these see by a sure sign that the ' + FR + ' is about to die, they strike the board again and call the ' + FRS + ', and the Commendation of the soul is said again, as above.')])

    # 7. after death
    r4 = cut('r4', ['Egressa', 'et fiat', 'Totum autem']); s0, s1 = X((182, 183), 180), X(183, 180); s2 = X(183, 181)
    RQ = X('Réquiem ætérnam dona ei Dómine.', 'Réquiem ætérnam dona ei, Dómine.')
    sub = [L('H', 'De Officio post obitum Fratris' + X('.', ''), 'The Office after the Death of a Friar', w, x='full'),
      L('R', r4[0], 'As soon as the soul has departed, let the friars end the psalms which they were saying with *Eternal rest*,', w, sh='As soon as the soul has departed, the ' + FRS + ' end the psalms which they were saying with *Réquiem*,'),
      L('R', r4[1], 'and let the Commendation be made by the priest with a%s stole, beginning the responsory *Come to his assistance* and the verse that follows, without chant, the other friars going on with it.' % X('', ' black'), w,
        sh='and the Commendation is made by the priest with a%s stole. He begins the responsory *Subveníte* and the verse that follows, without chant, and the others go on with it.' % X('', ' black')),
      L('R', r4[2], 'And let the whole Office of the Commendation be read clearly, until the Cantor is to begin the responsory *Deliver me*, of which p. %d treats.' % X(189, 187), w,
        sh='The whole Office of the Commendation is read clearly, until the Cantor is to begin the responsory *Líbera* (p. %d of the book).' % X(189, 187), note='The responsory Líbera stands with the burial.'),
      L('H', 'Commendatio Animæ' + X('.', ''), 'The Commendation of the Soul', w, x='full'),
      L('T', 'Subveníte, Sancti Dei, occúrrite, Angeli Dómini ⁎ Suscipiéntes ánimam ejus, Offeréntes eam in conspéctu Altíssimi.', 'Come to ' + HIS + ' assistance, ye Saints of God, come to meet ' + HIM + ', ye Angels of the Lord, ⁎ Receiving ' + HIS + ' soul, Offering it in the sight of the Most High.', s0, lab='℟.'),
      L('T', 'Suscípiat te Christus, qui vocávit te, et in sinum Abrahæ Angeli dedúcant te. ⁎ Suscipiéntes[+ ánimam ejus, Offeréntes eam in conspéctu Altíssimi].', 'May Christ, who hath called thee, receive thee, and may the Angels lead thee into the bosom of Abraham. ⁎ Receiving ' + HIS + ' soul, Offering it in the sight of the Most High.', s1, lab='℣.'),
      L('T', 'Réquiem ætérnam dona ei, Dómine, et lux perpétua lúceat ei. ' + X('Offeréntes[+ eam in conspéctu Altíssimi].', 'Offeréntes eam in conspéctu Altíssimi.'), REST + ' Offering it in the sight of the Most High.', s1, lab='℣.'),
      L('R', X('Deinde:', 'Deinde'), 'Then:', s1, sh='Then:'),
      kyr(X('Kyrie eléison. Christe eléison. Kyrie eléison.', 'Kýrie, eléison. Christe, eléison. Kýrie, eléison.'), s1), short('silently:', s1), L('T', PATER, A['pn'], s1), L('R', 'secreto.', 'silently.', s1, sh=''),
      L('V', 'Et ne nos indúcas in tentatiónem.', A['ne'], s1), L('A', 'Sed líbera nos a malo.', A['ne2'], s1), L('V', RQ, 'Eternal rest give to ' + HIM + ', O Lord.', s1), L('A', 'Et lux perpétua lúceat ei.', 'And let perpetual light shine upon ' + HIM + '.', s1),
      L('V', 'A porta ínferi.', 'From the gate of hell.', s2), L('A', X('Erue Dómine ánimam ejus.', 'Erue, Dómine, ánimam ejus.'), 'Deliver ' + HIS + ' soul, O Lord.', s2), L('V', 'Requiéscat in pace.', 'May ' + HE + ' rest in peace.', s2), amen(s2),
      L('V', X('Dómine exáudi oratiónem meam.', 'Dómine, exáudi oratiónem meam.'), A['v'][4][0], s2), L('A', 'Et clamor meus ad te véniat.', A['v'][4][1], s2)] + dom(s2) + [orem(s2), t('tibi'), amen(s2), orem(s2),
      t('mtuam', **({'fix': 'The book prints “pænárum”, a slip of the type for “pœnárum” (so in 1930, p. 181).'} if a else {})), amen(X(184, 181))]
    part('sub', 'When the soul has departed', sub)

    # 8. Psalm 113
    e0, e1 = X(184, 182), X(185, 183); src, slip, V = PS[(ed, 113)]; n0 = X(14, 18)
    RE = X('Réquiem ætérnam[+ dona eis Dómine: ⁎ et lux perpétua lúceat eis].', 'Réquiem ætérnam[+ dona eis, Dómine: ⁎ et lux perpétua lúceat eis].')   # the end of a psalm (1913 p. 199, 1930 p. 197)
    NR = 'The book prints only “Réquiem ætérnam...”. As the end of a psalm the same book writes it out with “eis” (them), even at the burial of one friar (p. %d).' % X(199, 197)
    CL = 'Meanwhile: the wrapping of the body, and the bier'
    r6 = cut('r6', ['Est autem', 'Est etiam', 'Cum autem', 'Sacrista vero']); k0 = X((185, 186), 183); k1 = X(186, 183)
    exi = [L('R', X('Deinde Sacerdos incipiat Antiph. *Suscípiat.* et sequentem Psalmum, quem ceteri prosequantur:', 'Deinde Sacerdos incipiat Antiph. *Suscípiat,* et sequentem Psalmum, quem ceteri prosequantur:'), 'Then let the priest begin the antiphon *May Christ receive thee*, and the following psalm, which the others are to go on with:', e0,
             sh='Then the priest begins the antiphon *Suscípiat* and the following psalm, which the others go on with:'),
      L('T', 'Suscípiat[+ te Christus].', 'May Christ receive thee.', e0, lab='Ant.'), L('H2', 'Psalmus 113' + X('.', ''), 'Psalm 113', e0)]
    exi += [L('T', star(x[1]), x[2], e0 if i < n0 else e1, ve=1, v=x[0]) for i, x in enumerate(V)]
    exi += [L('T', RE, RESTS, e1, ve=1, note=NR), L('R', 'Quo dicto, dicatur Antiphona:', 'When this has been said, let the antiphon be said:', e1, sh='When this has been said, the antiphon is said:'),
      L('T', 'Suscípiat te Christus, qui vocávit te: et in sinum Abrahæ Angeli dedúcant te.', 'May Christ, who hath called thee, receive thee: and may the Angels lead thee into the bosom of Abraham.', e1, lab='Ant.'),
      t('r5', 'R', en='Meanwhile let the Prelate see how the body is to be wrapped: and if need be, let it be washed by some in private.', fold=CL, sh='Meanwhile the Prelate sees how the body is to be wrapped; and if need be, it is washed by some in private.'),
      L('R', r6[0], 'The friar is to be buried with the undertunic, the stockings, the slippers, the tunic, the belt, the scapular, the cappa and the capuce, fittingly put on; care being taken about these things that they do not hang loose, nor cling too tightly about the body: the hands being laid in the form of a cross.', X(185, 183), fold=CL,
        sh='A friar is to be buried with the undertunic, the stockings, the slippers, the tunic, the belt, the scapular, the cappa and the capuce, fittingly put on. Care is taken that these do not hang loose, nor cling too tightly about the body. The hands are laid in the form of a cross.', **REL),
      L('R', r6[1], 'There is also to be a bier of his own, decent but humble, large enough for the body and made to its measure, with a cross marked on the upper part of the cover with which the body is covered.', k0, fold=CL, note='Our explanation: the word of the book, “feretrum”, means a bier or a coffin.',
        sh='There is also to be a bier of ' + HIS + ' own, decent but humble, large enough for the body and made to its measure, with a cross marked on the upper part of the cover with which the body is covered.'),
      L('R', r6[2], 'And while the body is being wrapped, let the friars, ranged apart from the dead man as the place allows, go on with the Office of the Commendation.', k1, sh='While the body is being wrapped, the ' + FRS + ', ranged apart from the dead ' + FR + ' as the place allows, go on with the Office of the Commendation.'),
      L('R', r6[3], 'And let the Sacristan see to the thurible and the candles; and let the Cantor see to friars who are to carry these, and the holy water and the cross.', k1, sh='The Sacristan sees to the thurible and the candles; and the Cantor sees to ' + FRS + ' who are to carry these, and the holy water and the cross.'),
      L('R', 'Dicta post Psalmum Antiphona dicat Sacerdos:', 'When the antiphon after the psalm has been said, let the priest say:', X(186, 184), sh='When the antiphon after the psalm has been said, the priest says:'), orem(X(186, 184)),
      t('omnh', en=E['omnh'] % X('faithful trust', 'trust')), amen(X(186, 184))]
    part('exi', 'Psalm 113, and the prayer', exi)

    # 9. the five psalms
    f0 = X(186, 184); f1 = X(187, 184); r7 = T['r7'][1]
    cho = [L('R', r7, 'Then let the priest begin the antiphon *May the choir of Angels*, and the Psalm *I have loved*, and let the community go on with it, and with the others noted here. At the end of them all let the verse *Eternal rest* be said.', f0,
             sh='Then the priest begins the antiphon *Chorus Angelórum* and the Psalm *Diléxi, quóniam*, and the community goes on with it, and with the others noted here. At the end of them all the verse *Réquiem* is said.'),
      L('R', 'Poterunt autem Fratres sedere, dum dicunt hos Psalmos.', 'The friars may sit while they say these psalms.', f0, sh='The ' + FRS + ' may sit while they say these psalms.'),
      L('T', 'Chorus Angelórum.', 'May the choir of Angels.', f1, lab='Ant.'),
      L('R', X('Psalm. 114, *Diléxi.* Psalm. 115, *Crédidi.* Psalm. 116. *Laudáte Dóminum, omnes gentes.* Psalm. 117, *Confitémini.* Psalm. 118, *Beáti immaculáti.* usque ad Psalmum. *Ad Dóminum, cum tribulárer clamávi.*',
               'Psalm. 114, *Diléxi.* Psalm. 115, *Crédidi.* Psalm. 116, *Laudáte Dóminum, omnes Gentes.* Psalm. 117, *Confitémini.* Et totus Psalmus 118, *Beáti immaculáti,* per Horas distributus.'),
        X('Psalm 114, *I have loved*. Psalm 115, *I have believed*. Psalm 116, *O praise the Lord, all ye nations*. Psalm 117, *Give praise*. Psalm 118, *Blessed are the undefiled*, as far as the Psalm *In my trouble I cried to the Lord*.',
          'Psalm 114, *I have loved*. Psalm 115, *I have believed*. Psalm 116, *O praise the Lord, all ye nations*. Psalm 117, *Give praise*. And the whole of Psalm 118, *Blessed are the undefiled*, divided as it is among the Hours.'), f1,
        sh=X('Psalms 114, 115, 116 and 117, and Psalm 118 as far as the Psalm *Ad Dóminum, cum tribulárer clamávi*.', 'Psalms 114, 115, 116 and 117, and the whole of Psalm 118, divided as it is among the Hours.'))]
    cho += psalm(ed, 114, 'Psalm 114, Diléxi', NG) + psalm(ed, 115, 'Psalm 115, Crédidi') + psalm(ed, 116, 'Psalm 116, Laudáte Dóminum') + psalm(ed, 117, 'Psalm 117, Confitémini') + ps118('Psalm 118, Beáti immaculáti')
    CHO = 'Chorus Angelórum ' + EUM + ' suscípiat, et in sinu Abrahæ ' + EUM + ' cóllocet: ut cum Lázaro quondam páupere ætérnam hábeat réquiem.'
    r8 = cut('r8', ['Finitis', 'Chorus']); assert re.sub(r' \(eam\)', '', r8[1]) == re.sub(r'\{eum\|[^}]*\}', 'eum', CHO), r8[1]
    cho += [L('T', RE, RESTS, f0, note='The book prints only “Réquiem”; as the end of a psalm the same book writes it out with “eis” (them), even at the burial of one friar (p. %d).' % X(199, 197)), L('R', r8[0], 'When the psalms are ended, let the friars stand, and add the antiphon:', X(187, 185), sh='When the psalms are ended, the ' + FRS + ' stand, and add the antiphon:'),
      L('T', CHO, 'May the choir of Angels receive ' + HIM + ', and set ' + HIM + ' in the bosom of Abraham: that with Lazarus, once a beggar, ' + HE + ' may have eternal rest.', X(187, 185), lab='Ant.')]
    part('cho', 'Psalms 114 to 118', cho)

    # 10. the last prayers
    u = X(187, 185); u2 = X(188, 186)
    ult = [orem(u), t('diri', **({'fix': 'The book prints “in perpétuam”, a slip of the type for “in perpétuum” (so in 1930, p. 185).'} if a else {})), amen(u),
      L('R', X('Postea dicatur', 'Postea dicatur'), 'Afterwards let there be said:', u, sh='Afterwards is said:'), L('T', PATER, A['pn'], u),
      L('V', 'Et ne nos[+ indúcas in tentatiónem].', A['ne'], u), L('A', 'Sed líbera nos a malo.', A['ne2'], X(183, 180), ref=1),
      L('V', X('Non intres in judícium cum ' + m('servo tuo', 'ancílla tua') + ', Dómine;', 'Non intres in judícium cum ' + m('servo tuo', 'ancílla tua') + ', Dómine;'), 'Enter not into judgment with thy ' + m('servant', 'handmaid') + ', O Lord;', u),
      L('A', 'Quia non justificábitur in conspéctu tuo omnis vivens.', 'For in thy sight no man living shall be justified.', u), L('V', 'A porta ínferi.', 'From the gate of hell.', u), L('A', X('Erue Dómine ánimam ejus.', 'Erue, Dómine, ánimam ejus.'), 'Deliver ' + HIS + ' soul, O Lord.', u),
      L('V', 'Dómine, exáudi oratiónem meam.', A['v'][4][0], u), L('A', X('Et clamor[+ meus] ad te véniat.', 'Et clamor meus ad te véniat.'), A['v'][4][1], u, **({'fix': 'The book leaves out “meus” here by a slip; it stands on its p. 183.'} if a else {}))] + dom(u) + [
      orem(u), t('partem'), amen(X(188, 185)), orem(u2), t('soli', **({'fix': 'The book prints “cónpetit”, a slip of the type for “cómpetit” (so in 1930, p. 186).'} if a else {})), amen(u2), orem(u2),
      t('fid', note='The book ends the prayer with “etc.”; the ending is that of the Breviary (%s).' % X('1909, vol. 1, p. 178*', '1924, p. 150*')), amen(u2),
      t('r9', 'R', en='And here the Office of the Commendation ends: when it is finished, let them say the canonical Hours, if any are to be said: and when these have been said, or if there are none to be said, let the Psalter be begun at once.',
        sh='And here the Office of the Commendation ends. When it is finished, the canonical Hours are said, if any are to be said; and when these have been said, or if none are to be said, the Psalter is begun at once.', note='The next rubric of the book (p. %d) is that the psalmody ends when the body has been wrapped and laid on the bier. It stands with the burial.' % X(188, 186))]
    part('ult', 'The last prayers', ult)
    return Pp

RITE = dict(id='commendation', title=dict(la='De Commendatione Animæ in transitu Fratris', en='The Commendation of the Soul of a Dying Friar'), sub='What is said at the side of a dying friar, sister or lay person, and when the soul has departed, with every rubric.',
  who=dict(m='Friar', f='Sister'), several=0, name=1, sw=SW,
  whonote='The words that are said change as you choose. The rubrics in full keep the book’s words, for a friar or a sick man.',
  editions={
   '1913': dict(label='1913', era='old', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Hyacinth Cormier, 1913', parts=rite(True)),
   '1930': dict(label='1930', era='new', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Martin Stanislaus Gillet, 1930', parts=rite(False))})
