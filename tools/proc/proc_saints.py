# Processionarium juxta ritum S. Ordinis Praedicatorum (ed. Cormier, Rome 1913), pp. 96-123 (pdf page = printed page + 16), read from the page
# images, 22 Dec 2026, and compared page by page with the edition of 1930 (Gillet), pp. 96-124: the processions on the feasts of the Saints of the
# Order, on the feasts of other Saints, in time of war, and the solemn Te Deum. Sections for tools/proc/build_proc.py, beside proc_data.py (same kinds
# of item), and two kinds more: ('nav', [(id, la, en)]) links to the headings of the section, and ('h', la, en, id) a heading that can be linked to.
# In a text a new line is a new strophe.
# The Latin is that of the page of 1913, spelling, accents and capitals (its type has no accented ae, and none after f in "fidei", "filius",
# "infidum"); the words the book prints in capitals have the accent of the edition of 1930. Written out from the same book: "R. Ut digni etc." (p. 91),
# "Per Christum..." (p. 96), "Qui tecum vivit." (p. 81), "Qui vivis. etc." (p. 54; p. 406), and the "R. Amen." after a prayer (p. 96).
# The chant: tools/proc/gen_saints.js (the files sa_* and tone_sa_*).

# ---------------------------------------------------------------- the hymns, strophe by strophe, verse by verse (gen_saints.js sets them to the notes)
# _ two words sung as one syllable; ~ two vowels of a word sung as one; · a syllable division
ASC = [['Tu esto nostrum gáudium,', 'Qui es futúrus præmium:', 'Sit nostra in te glória', 'Per cuncta semper sæcula.'],
       ['Glória tibi Dómine,', 'Qui scandis supra sídera,', 'Cum Patre_et Sancto Spíritu,', 'In sempitérna sæcula. Amen.']]
HYMNS = {
 'dominicus': [
  ['Gaude, Mater Ecclésia,', 'Lætam agens memóriam,', 'Quæ novæ prolis gáudia', 'Mittis ad cæli cúriam.'],
  ['Prædicatórum Ordinis', 'Dux et Pater Domínicus,', 'Mundi jam fulget términis,', 'Civis efféctus cælicus.'],
  ['Carnis liber ergástulo', 'Cæli potítur glória:', 'Pro paupertátis cíngulo', 'Stola dotátur régia.'],
  ['Fragrans odor de túmulo,', 'Cum virtútum frequéntia', 'Clamat pro Christi fámulo', 'Summi Regis magnália.'],
  ['Trino Deo et símplici', 'Laus, honor, virtus, glória,', 'Qui nos prece Domínici', 'Ducat ad cæli gáudia. Amen.']],
 'petrus': [
  ['Magnæ dies lætítiæ', 'Nobis illúxit cælitus:', 'Petrus ad thronum glóriæ', 'Martyr pervénit ínclytus.'],
  ['Puer in fide cláruit,', 'Paréntum carens nébula:', 'Deo servíre stúduit', 'Sub paupertátis régula.'],
  ['Carnem afflíxit júgiter', 'In labóre multíplici,', 'Viam sequens humíliter', 'Patris sui Domínici.'],
  ['Vita, mors, signa vária,', 'Cælum frequénti lúmine,', 'Dant Petro testimónia', 'De sanctitátis cúlmine.'],
  ['Quæsumus, Auctor ómnium,', 'In hoc Pascháli gáudio,', 'Per ipsíus suffrágium', 'Crescat nostra devótio.'],
  ['Glória tibi Dómine', 'Qui surrexísti_a mórtuis,', 'Et fortes in certámine', 'Sertis ornas perpétuis. Amen.']],
 'joannes': [
  ['Mártyrum virtus validúmque robur,', 'Palma victórum, decus et coróna,', 'Christe Rex tanti mémorum triúmphi', 'Vócibus adsis.'],
  ['Hac die sacra pópulus fidélis', 'Mílites Christi, fidei colúmnas,', 'Agmen invíctum celebráre digno', 'Cármine gestit.'],
  ['Inter hos noster júbilans triúmphum', 'Ordo præclári récolit Joánnis,', 'Qui suam, Pastor bonus, immolávit', 'Pro grege vitam.'],
  ['Férvidi sacro pietátis igne,', 'Pábulum præbent pópulo salútis:', 'Nec minæ terrent: Deus ipse corda', 'Próvidus afflat.'],
  ['Sit Patri virtus, honor et potéstas,', 'Fílio sit laus párilis per ævum,', 'Flámini Sancto résonent perénni', 'Cántica voce. Amen.']],
 'pius': [
  ['Pio beáto júbilos', 'Canóra pangant órgana,', 'Nimbósque pellant núbilos', 'Sacræ diéi gáudia.'],
  ['Hic Mícha·el certámine', 'Fregit dracónis ímpetum:', 'Piíque sumpto nómine', 'Hostem représsit ímpium.'],
  ['Ecclésiæ perícula', 'Umbóne firmo dépulit:', 'Sectariórum spícula', 'Mucróne forti méssuit.'],
  ['Ab incolátu dæmonum', 'Obséssa purgans córpora:', 'A retiáclo críminum', 'Solvit reórum péctora.'],
  ['Quanto magis nunc dúplices', 'Sibi favóres spóndeant', 'Nomen Pii qui súpplices', 'Votis frequénter ínvocant.'],
  ['Quæsumus, Auctor ómnium,', 'In hoc pascháli gáudio,', 'Ab omni mortis ímpetu', 'Tuum defénde pópulum.'],
  ['Glória tibi Dómine', 'Qui surrexísti_a mórtuis,', 'Cum Patre_et Sancto Spíritu,', 'In sempitérna sæcula. Amen.']],
 'pius_asc': ASC,
 'antoninus': [
  ['Ut Antoníni glóriam', 'Concinámus ubérius,', 'Affláre nunc pectóribus', 'Nostris, Deus omnípotens.'],
  ['Is téneris ab únguibus', 'Sacros edóctus cánones,', 'Mundi spretis illécebris', 'Christi se jugo súbdidit.'],
  ['Prædicatórum Ordinem', 'Delégit inter céteros,', 'Ut lítteris et móribus', 'Incúmberet ardéntius.'],
  ['Sed non bene sub módio', 'Lumen ardens occúlitur:', 'Ad Præsulátum tráhitur,', 'Lucens, inflámmans pópulos.'],
  ['Quæsumus, Auctor ómnium,', 'In hoc pascháli gáudio,', 'Ætérnæ mortis jáculum', 'Ejus vitémus précibus.'],
  ['Glória tibi Dómine,', 'Qui surrexísti_a mórtuis,', 'Cum Patre_et Sancto Spíritu,', 'In sempitérna sæcula. Amen.']],
 'antoninus_asc': [['Tu esto nostrum gáudium,', 'Qui es futúrus præmium;', 'Sit nostra in te glória,', 'Per cuncta semper sæcula.'], ASC[1]],
 'thomas': [
  ['Exsúltet mentis júbilo', 'Laudans turba fidélium,', 'Errórum pulso núbilo', 'Per novi solis rádium.'],
  ['Thomas in mundi véspere', 'Fudit thesáuros grátiæ,', 'Donis plenus ex æthere', 'Morum et sapiéntiæ.'],
  ['De cujus fonte lúminis', 'Verbi corúscant fáculæ,', 'Scriptúræ sacræ Núminis', 'Et veritátis régulæ.'],
  ['Fulgens doctrínæ rádiis,', 'Clarus vitæ mundítia,', 'Splendens miris prodígiis,', 'Dat toti mundo gáudia.'],
  ['Laus Patri sit ac Génito,', 'Simúlque Sancto Flámini,', 'Qui sancti Thomæ mérito', 'Nos cæli jungat ágmini. Amen.']],
 'vincentius': [
  ['Mente jucúnda júbilent fidéles,', 'Vócibus hymnos résonent canéntes:', 'Nam datus mundo novus est precátor', 'Ante Tonántem.'],
  ['Alme Vincénti, veneránda cujus', 'Hæc dies totum cólitur per orbem', 'Quas tibi cantat chorus hic fidélis,', 'Accipe laudes.'],
  ['Rite mox annis téneris peráctis,', 'Prædicatórum sítiens adísti', 'Ordinem, servans documénta patrum', 'Mente pudíca.'],
  ['Tactus e cælis óperam dedísti', 'Lítteris sacris utriúsque Legis:', 'Quas docens verbo, fidei replésti', 'Lúmine mundum.'],
  ['Inde fervénter cito jam propínquum', 'Sæculi finem fore nuntiásti:', 'Ut Deum Gentes tímeant paténter', 'Vociferándo.'],
  ['Angelus alter pénitus fuísti', 'Ille, qui cæli médium volábat,', 'Núntians cunctis pópulis et linguis', 'Júdicis horam.'],
  ['Lingua quæ sancta pópulos docébas', 'Rebus et signis váriis probábas,', 'Lánguidis reddens cruce sanitátis', 'Róbora membris.'],
  ['Inter eléctos modo collocáris,', 'Semper in cælis mérito triúmphans,', 'Fúlgidis sertis redimítus omni', 'Témpore sæcli.'],
  ['Summa sit Christo salus et perénnis', 'Glória Patri, paritérque sancto', 'Flámini, quorum sine fine virtus', 'Regnat in orbe. Amen.']],
 'hyacinthus': [
  ['In hoc Hyacínthi júbilo', 'Lætis canámus vócibus,', 'Deúmque, pulso núbilo,', 'Puris colámus méntibus.'],
  ['Dux et Pater Domínicus', 'Hunc veste sacra índuit:', 'Cunctísque mox appáruit', 'Vir factus apostólicus.'],
  ['Patrem secútus filius,', 'Patris refúlget móribus:', 'Ducis secútus trámitem,', 'Mundi triúmphat príncipem.'],
  ['Hunc Virgo visit ínclyta,', 'Solátur et dat gáudia:', 'Miraculórum glória', 'Christi corúscat grátia.'],
  ['María, Mater grátiæ,', 'Mater misericórdiæ,', 'Tu nos ab hoste prótege,', 'Et hora mortis súscipe.'],
  ['Tibi Deus sit glória', 'In sempitérna sæcula:', 'Et nos Hyacínthi précibus', 'Adjúnge cæli cœtibus. Amen.']],
 'raymundus': [
  ['Grande Raymúndi celebráte nomen,', 'Præsules, reges, populíque terræ,', 'Cujus ætérnæ fuit univérsis', 'Cura salútis.'],
  ['Quidquid est alta pietáte mirum', 'Exhibet purus niveúsque morum,', 'Omne virtútum rutiláre cernis', 'Lumen in illo.'],
  ['Sparsa summórum monuménta Patrum', 'Cólligit mira studiósus arte:', 'Quæque sunt prisci sacra digna cedro,', 'Dógmata juris.'],
  ['Doctus infidum solidáre pontum,', 'Currit invéctus stádio paténti:', 'Veste compónens baculóque cymbam', 'Æquora calcat.'],
  ['Da Deus nobis sine labe mores:', 'Da viæ tutum sine clade cursum:', 'Da perennántis sine fine vitæ', 'Tángere portum. Amen.']],
 'ludovicus': [
  ['Dum Ludovíci glória', 'Corúscat inter sídera,', 'Fecúnda sanctórum parens', 'Det júbilos Valéntia.'],
  ['Imo parens Ecclésia', 'Lætis canóra vócibus', 'Grates ubíque pérsonet', 'Pro Núminis cleméntia.'],
  ['Hæc Ludovíci párvuli', 'Primam rigans infántiam,', 'Prævénit in dulcédine', 'Lacténtis innocéntiam.'],
  ['Hæc jugis illi præfuit', 'Ad usque vitæ vésperam,', 'Armísque pœniténtiæ', 'Perdúxit ad victóriam.'],
  ['Sit laus Patri cum Fílio,', 'Simúlque Sancto Flámini:', 'Laus sit polórum cívibus,', 'In tympanis et cymbalis. Amen.']],
 'catharina': [
  ['Hæc tuæ Virgo monuménta laudis,', 'Quæ tuis læti Catharína, sacris,', 'Hoc quidem pacto modulámur omnes,', 'Perfer Olympo.'],
  ['Si satis digne néqueant reférri,', 'Annuas nobis véniam precámur:', 'Non sumus tanti ingéni~i, fatémur,', 'Optima Virgo.'],
  ['Quis fuit dignas modulátus unquam', 'Vírginis laudes? quis in orbe toto', 'Féminæ_invíctæ peritúra nunquam', 'Cármina pandet?'],
  ['Prædita_exémplis Catharína claris,', 'Móribus præstans, sápiens abúnde,', 'Témperans, fortis, pia, justa, prudens,', 'Æthera scandis.'],
  ['Quem latet virtus facinúsque clarum,', 'Quo nequit dici sánctius per orbem?', 'Vúlnerum formam miseráta Christi', 'Exprimis ipsa.'],
  ['Nam brevis, mæstæ miseræque vitæ,', 'Et malis cunctis pénitus refértæ', 'Fórtiter spernens pretiósa quæque', 'Sídera_adísti.'],
  ['Grátias summas habeámus omnes', 'Fílio magni Genitóris almo:', 'Spíritum sanctum venerémur, et sit', 'Laus tamen una. Amen.']],
 'rosa': [
  ['Tellúris omnes íncolæ', 'Rosæ plaudant solémniis,', 'Ejúsque laudes cóncinant', 'A solis ortu ad Hésperum.'],
  ['Hæc a paréntis úbere', 'Prævénta donis grátiæ,', 'Deóque plena, víndicem', 'Armávit in se déxteram.'],
  ['Miris modis innóxios', 'Afflíxit artus, spíneis', 'Cinxit coróllis vérticem,', 'Cibósque felle pólluit.'],
  ['Nunc læta pœniténtiæ', 'Largo potítur præmio,', 'Novúmque psallit cánticum,', 'Agni sequens vestígia.'],
  ['Horum Datóri múnerum', 'Sit laus decúsque pérpetim:', 'Qui trinus unus ómnia', 'Regit Deus per sæcula. Amen.']],
 'agnes': [
  ['Agnétis almæ Vírginis', 'Lætémur in solémniis,', 'Et gratiárum cánticum', 'Sponso canámus Vírginum.'],
  ['Spreto novénnis sæculo', 'Cæli dicátur Dómino:', 'Mentem supérnis réficit,', 'Corpus sevére súbigit.'],
  ['Virtúte magna prædita', 'Hostem fugat tartáreum:', 'Dotáta cæli grátia', 'Visu beátur cælitum.'],
  ['Jesum in ulnis párvulum', 'Cordis tenet solátium,', 'Cibúmque panis cælici', 'Manus minístrat Angeli.'],
  ['Precámur, Auctor ómnium,', 'Perénne dona gáudium:', 'Da Vírginis suffrágiis', 'Sponsi fruámur núptiis.'],
  ['Sit laus honórque Dómino,', 'Qui jura mortis súbruit,', 'Dignísque vitæ mérito', 'Regni corónam tríbuit. Amen.']],
 'ricci': [
  ['Solémne laudis cánticum', 'Pangámus almæ Vírgini,', 'Quam sponsus Agnus évocat', 'Ad sempitérnas núptias.'],
  ['Regális hanc Etrúria,', 'Senénsis instar, prótulit,', 'Donis refértam grátiæ', 'Totóque plenam Númine.'],
  ['Oráre docta_ab Angelo', 'Cælum puélla tránsvolat,', 'Corpusculíque mótibus', 'Christi dolóres éxprimit.'],
  ['Sertum dat illi spíneum,', 'Dat ánulum, cor, stígmata,', 'Vulsísque Sponsus bráchiis', 'E cruce_eam compléctitur.'],
  ['O Sponsa felix, áffluens', 'Cæléstibus delíciis,', 'Votis tuórum súpplicum', 'Aures benígnas ádmove.'],
  ['Te, Sponse Jesu Vírginum,', 'Castæ Paréntis Unice,', 'Laudent beáti Spíritus', 'In sæculórum sæcula.']],
}
def hy(k): return '\n'.join(' '.join(s) for s in HYMNS[k]).replace('_', ' ').replace('·', '').replace('~', '')

# ---------------------------------------------------------------- the versicles and prayers: name, V., [parts of the prayer], English of the V., English of the prayer
# (a part ends where the page has its sign: † the flexa, : the metrum; the last part is the conclusion). tp = 1: the edition of 1930 prints the versicle with alleluia.
PCD, PCD_EN = 'Per Christum Dóminum nostrum.', 'Through Christ our Lord.'
UT, UT_EN = 'Ut digni efficiámur promissiónibus Christi.', 'That we may be made worthy of the promises of Christ.'
PRAYERS = {
 'dominicus': dict(p='p. 97', v='Ora pro nobis beáte Pater Domínice.', ve='Pray for us, blessed Father Dominic.',
  o=['Deus, qui Ecclésiam tuam beáti Domínici Confessóris tui, Patris nostri illumináre dignátus es méritis et doctrínis:', 'concéde ut ejus intercessióne temporálibus non destituátur auxíliis †',
     'et spirituálibus semper profíciat increméntis:', PCD],
  en='O God, who hast vouchsafed to enlighten Thy Church by the merits and teachings of blessed Dominic, Thy Confessor, our Father: grant that by his intercession she may not be left without temporal helps, and may ever advance in spiritual increase. ' + PCD_EN),
 'petrus': dict(p='p. 98', tp=1, v='Ora pro nobis beáte Petre.', ve='Pray for us, blessed Peter.',
  o=['Præsta, quæsumus, omnípotens Deus:', 'ut beáti Petri Mártyris tui fidem cóngrua devotióne sectémur †', 'qui pro ejúsdem fidei dilatatióne martyrii palmam méruit obtinére:', PCD],
  en='Grant, we beseech Thee, almighty God: that with fitting devotion we may follow the faith of blessed Peter Thy Martyr, who for the spreading of that same faith was found worthy to obtain the palm of martyrdom. ' + PCD_EN),
 'joannes': dict(p='p. 99', v='Ora pro nobis, beáte Joánnes cum sóciis tuis.', ve='Pray for us, blessed John, with thy companions.',
  o=['Deus, qui beatórum mártyrum tuórum Joánnis et Sociórum ejus gloriósum pro fide tua certámen æternitátis láurea decorásti:',
     'concéde propítius, ut eórum méritis et imitatióne certántes in terris †', 'cum ipsis coronári mereámur in cælis:', PCD],
  en='O God, who hast adorned with the laurel of eternity the glorious combat for Thy faith of Thy blessed martyrs John and his Companions: mercifully grant that, striving on earth by their merits and by the following of them, we may be found worthy to be crowned with them in heaven. ' + PCD_EN),
 'pius': dict(p='pp. 100-101', tp=1, v='Ora pro nobis beáte Pie.', ve='Pray for us, blessed Pius.',
  o=['Deus, qui ad conteréndos Ecclésiæ tuæ hostes, et ad divínum cultum reparándum, beátum Pium Pontíficem Máximum elígere dignátus es:',
     'fac nos ipsíus deféndi præsídiis, et ita tuis inhærére obséquiis †', 'ut ómnium hóstium superátis insídiis, perpétua pace lætémur:', PCD],
  en='O God, who, to crush the enemies of Thy Church and to restore the divine worship, didst vouchsafe to choose blessed Pius as Sovereign Pontiff: make us to be defended by his protection, and so to cleave to Thy service, that, the snares of all our enemies being overcome, we may rejoice in everlasting peace. ' + PCD_EN),
 'antoninus': dict(p='pp. 101-102', tp=1, v='Ora pro nobis beáte Antoníne.', ve='Pray for us, blessed Antoninus.',
  o=['Sancti Antoníni, Dómine, Confessóris tui atque Pontíficis méritis adjuvémur:', 'ut sicut te in illo mirábilem prædicámus †', 'ita in nos misericórdem fuísse gloriémur:', PCD],
  en='May we be helped, O Lord, by the merits of Saint Antoninus, Thy Confessor and Bishop: that, as we proclaim Thee wonderful in him, so we may glory that Thou hast been merciful towards us. ' + PCD_EN),
 'thomas': dict(p='p. 102', v='Ora pro nobis beáte Thoma.', ve='Pray for us, blessed Thomas.',
  o=['Deus, qui Ecclésiam tuam beáti Thomæ, Confessóris tui atque Doctóris, mira eruditióne claríficas, et sancta operatióne fecúndas:',
     'da nobis, quæsumus, et quæ dócuit intelléctu conspícere †', 'et quæ egit imitatióne complére:', PCD],
  en='O God, who dost enlighten Thy Church by the wonderful learning of blessed Thomas, Thy Confessor and Doctor, and dost make her fruitful by his holy working: grant us, we beseech Thee, both to behold with our understanding what he taught, and to fulfil by our imitation what he did. ' + PCD_EN),
 'vincentius': dict(p='p. 104', v='Ora pro nobis beáte Vincénti.', ve='Pray for us, blessed Vincent.',
  o=['Deus, qui géntium multitúdinem mira beáti Vincéntii Confessóris tui prædicatióne ad agnitiónem tui nóminis veníre tribuísti:',
     'præsta, quæsumus, ut quem ventúrum Júdicem nuntiávit in terris †', 'præmiatórem habére mereámur in cælis:', 'Christum Dóminum nostrum.'],
  en='O God, who by the wonderful preaching of blessed Vincent Thy Confessor didst grant a multitude of the nations to come to the knowledge of Thy name: grant, we beseech Thee, that Him whom he announced on earth as the Judge to come, we may be found worthy to have in heaven as our rewarder: Christ our Lord.'),
 'hyacinthus': dict(p='pp. 104-105', v='Ora pro nobis beáte Hyacínthe.', ve='Pray for us, blessed Hyacinth.',
  o=['Deus, qui beátum Hyacínthum Confessórem tuum in divérsis natiónum pópulis óperum sanctitáte et miraculórum glória fecísti conspícuum:',
     'da nobis ut ejus in mélius reformémur exémplis †', 'et in advérsis protegámur auxíliis:', PCD],
  en='O God, who didst make blessed Hyacinth Thy Confessor renowned among divers peoples of the nations by the holiness of his works and the glory of his miracles: grant us that by his examples we may be reformed for the better, and by his helps be protected in adversities. ' + PCD_EN),
 'raymundus': dict(p='pp. 105-106', v='Ora pro nobis beáte Raymúnde.', ve='Pray for us, blessed Raymond.',
  o=['Deus, qui beátum Raymúndum Pœniténtiæ sacraménti insígnem minístrum elegísti †', 'et per maris undas mirabíliter traduxísti:',
     'concéde ut ejus intercessióne dignos pœniténtiæ fructus fácere †', 'et ad ætérnæ salútis portum perveníre valeámus:', PCD],
  en='O God, who didst choose blessed Raymond to be a glorious minister of the sacrament of Penance, and didst wonderfully lead him through the waves of the sea: grant that by his intercession we may be able to bring forth worthy fruits of penance, and to come to the haven of eternal salvation. ' + PCD_EN),
 'ludovicus': dict(p='p. 106', v='Ora pro nobis beáte Ludovíce.', ve='Pray for us, blessed Louis.',
  o=['Deus, qui beátum Ludovícum Confessórem tuum per córporis mortificatiónem et fidei præcónium Sanctórum glóriæ coæquásti:', 'præsta ut quod fide profitémur †', 'pietátis opéribus júgiter impleámus:', PCD],
  en='O God, who by the mortification of the body and the preaching of the faith didst make blessed Louis Thy Confessor equal to the glory of the Saints: grant that what we profess by faith we may ever fulfil by works of piety. ' + PCD_EN),
 'catharina': dict(p='pp. 107-108', tp=1, v='Ora pro nobis beáta Catharína.', ve='Pray for us, blessed Catherine.',
  o=['Deus, qui beátæ Catharínæ virginitátis et patiéntiæ speciáli privilégio decorátæ, malignántium spirítuum certámina víncere, et in amóre tui nóminis inconcússe permanére tribuísti:',
     'concéde, quæsumus ut ejus imitatióne, calcáta mundi nequítia et ómnium hóstium superátis insídiis †', 'ad tuam secúre glóriam transeámus:', PCD],
  en='O God, who didst grant to blessed Catherine, adorned with the special privilege of virginity and of patience, to overcome the assaults of malignant spirits, and to abide unshaken in the love of Thy name: grant, we beseech Thee, that by the following of her, treading underfoot the wickedness of the world and overcoming the snares of all our enemies, we may pass safely to Thy glory. ' + PCD_EN),
 'rosa': dict(p='pp. 108-109', v='Ora pro nobis beáta Rosa.', ve='Pray for us, blessed Rose.',
  o=['Bonórum ómnium largítor, omnípotens Deus:', 'qui beátam Rosam, cœléstis grátiæ rore prævéntam, virginitátis et patiéntiæ decóre Indis floréscere voluísti †',
     'da nobis fámulis tuis ut in odórem suavitátis ejus curréntes, Christi bonus odor éffici mereámur:', 'Qui tecum vivit et regnat per ómnia sæcula sæculórum.'],
  en='Almighty God, giver of all good things: who didst will that blessed Rose, prevented by the dew of heavenly grace, should blossom among the Indians in the beauty of virginity and patience: grant to us Thy servants that, running after the odour of her sweetness, we may be found worthy to be made a good odour of Christ: who liveth and reigneth with Thee for ever and ever.'),
 'agnes': dict(p='p. 109', v='Ora pro nobis beáta Agnes.', ve='Pray for us, blessed Agnes.',
  o=['Deus, qui beátam Agnétem Vírginem tuam cælésti rore sæpe perfúndere †', 'et oratiónis ejus loca divérsis enátis flóribus decoráre dignátus es:',
     'concéde propítius ut ejus précibus perpétuo tuæ benedictiónis rore conspérsi †', 'æternitátis fructus percípere mereámur:', PCD],
  en='O God, who didst vouchsafe often to bedew blessed Agnes Thy Virgin with heavenly dew, and to adorn the places of her prayer with divers flowers that sprang up there: mercifully grant that, sprinkled through her prayers with the everlasting dew of Thy blessing, we may be found worthy to receive the fruits of eternity. ' + PCD_EN),
 'ricci': dict(p='p. 110', v='Ora pro nobis beáta Catharína.', ve='Pray for us, blessed Catherine.',
  o=['Dómine, Jesu Christe, qui beátam Catharínam Vírginem, tui amóre succénsam, Passiónis contemplatióne claréscere voluísti:', 'ejus intercessióne concéde ut Passiónis mystéria devóte recoléntes †',
     'ejus fructum percípere mereámur:', 'Qui vivis et regnas per ómnia sæcula sæculórum.'],
  en='O Lord Jesus Christ, who didst will that blessed Catherine the Virgin, set on fire with love of Thee, should shine forth by the contemplation of Thy Passion: grant by her intercession that, devoutly recalling the mysteries of the Passion, we may be found worthy to receive its fruit: who livest and reignest for ever and ever.'),
 'gratiarum': dict(p='p. 123', v='Benedicámus Patrem, et Fílium, cum sancto Spíritu.', r='Laudémus et superexaltémus eum in sæcula.', ve='Let us bless the Father and the Son, with the Holy Ghost.', re='Let us praise Him and exalt Him above all for ever.',
  o=['Deus, cujus misericórdiæ non est númerus, et bonitátis infinítus est thesáurus †', 'tuæ piíssimæ Majestáti pro collátis nobis donis grátias ágimus, tuam semper cleméntiam exorántes:',
     'ut qui peténtibus postuláta concédis †', 'eósdem non déserens, ad præmia futúra dispónas:', PCD],
  en='O God, of whose mercy there is no number, and of whose goodness the treasure is infinite: we give thanks to Thy most loving Majesty for the gifts bestowed upon us, ever entreating Thy clemency: that Thou who grantest to them that ask the things they have asked for, mayest not forsake them, but make them ready for the rewards to come. ' + PCD_EN),
}
def vo(k):
    """the versicle and the prayer of PRAYERS[k]: their tones (gen_saints.js), then their text"""
    p = PRAYERS[k]
    return [('gabc', 'tone_sa_%s_v' % k, '', ''), ('gabc', 'tone_sa_%s_o' % k, '', ''),
            ('txt', '℣. %s ℟. %s\nOrémus. %s ℟. Amen.' % (p['v'], p.get('r', UT), ' '.join(p['o'])), '℣. %s ℟. %s\nLet us pray. %s ℟. Amen.' % (p['ve'], p.get('re', UT_EN), p['en']))]
def saint(k, mode, la, en, eng, note=None, asc=None):
    out = [('h', la, en, 'proc-' + k), ('gabc', 'sa_' + k, 'Hymn.', mode), ('txt', hy(k), eng)]
    if asc: out += [('rub', 'Tempore Ascensionis.', 'In the time of the Ascension:'), ('gabc', 'sa_%s_asc' % k, '', mode), ('txt', hy(k + '_asc'), asc)]
    out += vo(k)
    if note: out.append(('note', note))
    return out
ASC_EN = 'Be Thou our joy, who art to be our reward: let our glory be in Thee through all ages for ever.\nGlory be to Thee, O Lord, who dost ascend above the stars, with the Father and the Holy Ghost, for everlasting ages. Amen.'
TP = 'The edition of 1930 (p. %s) prints the versicle with the alleluia of Paschaltide: %s, allelúia.'

ORDO = [
 ('note', 'The Processionarium of 1930 (pp. 96-111) has these processions with the same rubrics, words and notes as that of 1913; where a word differs, it is said below, in its place. Neither book prints notes for the versicles and prayers, nor for the strophes of a hymn after the first: the versicles and prayers are set here to the tones of this book (pp. 395-396, 405, 407-408), the other strophes to the notes of the first, and Amen as on p. 401. The response “Ut digni efficiámur” is written out from p. 91, and the end of the prayers from other pages of this book.'),
 ('nav', [('proc-dominicus', 'S. P. N. Dominicus', 'our holy Father Dominic'), ('proc-petrus', 'S. Petrus Martyr', 'St Peter Martyr'), ('proc-joannes', 'SS. Joannes et Socii', 'St John and his Companions, Martyrs of Gorkum'),
          ('proc-pius', 'S. Pius V', 'St Pius V'), ('proc-antoninus', 'S. Antoninus', 'St Antoninus'), ('proc-thomas', 'S. Thomas Aquinas', 'St Thomas Aquinas'), ('proc-vincentius', 'S. Vincentius Ferrerius', 'St Vincent Ferrer'),
          ('proc-hyacinthus', 'S. Hyacinthus', 'St Hyacinth'), ('proc-raymundus', 'S. Raymundus', 'St Raymond'), ('proc-ludovicus', 'S. Ludovicus Bertrandus', 'St Louis Bertrand'), ('proc-catharina', 'S. Catharina Senensis', 'St Catherine of Siena'),
          ('proc-rosa', 'S. Rosa Limana', 'St Rose of Lima'), ('proc-agnes', 'S. Agnes de Montepolitiano', 'St Agnes of Montepulciano'), ('proc-ricci', 'S. Catharina de Ricciis', 'St Catherine de’ Ricci')]),
 ('rub', 'Solet in aliquibus locis fieri Processio per Claustrum, vel Civitatem, in Festis Sanctorum Ordinis Nostri, hoc modo: Completa Hora, quæ dicitur ante Missam, Cantoribus inchoantibus Hymnum de Sancto, vel Sancta cujus Festum celebratur, Processio egrediatur hoc ordine: Primo procedat aliquis Frater cum Aqua benedicta, qua sibi occurrentes aspergat; post eum duo Thuriferarii cum Thuribulis, vel unus, ubi pauci sunt Fratres: quos duo Acolythi cum cereis accensis subsequantur; deinde Cruciferarius in medio eorum; et ubi est multitudo Fratrum, alii duo Ceroferarii subsequantur: deinde Fratres Conversi, et juvenes, qui non sunt sacris vestibus induti; postmodum sequuntur Fratres omnes, qui sunt sacris vestibus induti; ac deinde Sacerdotes, et Patres, qui non sunt apparati; et ultimo loco procedant quatuor Cantores cum Cappis sericis; et ille, qui cantaturus est Missam, pariter indutus Cappa serica, cum Diacono a dextris portante Reliquias, et Subdiacono a sinistris cum Libello Processionali: ita tamen, quod prædicti Ministri stent aliquantulum ante Sacerdotem ipsum semper in ultimo loco relinquentes. Cum autem ad Chorum regressi fuerint, terminato Hymno, Ceroferarii, Cantore eis deferente, dicant:',
  'In some places it is the custom to make a procession through the cloister, or through the city, on the feasts of the Saints of our Order, in this way: When the Hour that is said before Mass is finished, the cantors begin the hymn of the Saint whose feast is kept, and the procession goes out in this order: First goes a friar with holy water, with which he sprinkles those who meet him; after him two thurifers with thuribles, or one, where the friars are few; two acolytes with lighted candles follow these; then the cross-bearer in the midst of them; and where there are many friars, two other candle-bearers follow; then the lay brothers, and the young men who are not clothed in sacred vestments; afterwards follow all the friars who are clothed in sacred vestments; and then the priests and the Fathers who are not vested; and in the last place go four cantors in silk copes, and he who is to sing the Mass, likewise clothed in a silk cope, with the deacon on his right carrying relics, and the subdeacon on his left with the processional: yet so that these ministers stand a little before the priest, leaving him always in the last place. When they have come back to the choir and the hymn is finished, the candle-bearers, the cantor giving them the note, say:'),
 ('txt', '℣. Ora pro nobis, beáte N., vel beáta N.\n℟. ' + UT, '℣. Pray for us, blessed N.\n℟. ' + UT_EN),
 ('rub', 'Et Sacerdos stans ante gradus Altaris, absque Dóminus vobíscum, præmisso Orémus, subjungat Orationem de Sancto, vel Sancta, terminando eam: Per Christum Dóminum nostrum. Et responso Amen, ad Sacristiam cum Ministris vadat.',
  'And the priest, standing before the steps of the altar, without "The Lord be with you", saying "Let us pray" first, adds the prayer of the Saint, ending it "Through Christ our Lord". And when "Amen" has been answered, he goes to the sacristy with the ministers.'),
] + saint('dominicus', '7', 'De S. P. N. Dominico', 'Of our holy Father Dominic · p. 97',
 'Rejoice, Mother Church, keeping a glad memorial, who sendest the joys of a new offspring to the court of heaven.\nDominic, Leader and Father of the Order of Preachers, now shineth to the ends of the world, made a citizen of heaven.\nFreed from the prison of the flesh, he winneth the glory of heaven: for the girdle of poverty he is endowed with a royal robe.\nA fragrant odour from his tomb, with many deeds of power, proclaimeth the mighty works of the most high King for Christ’s servant.\nTo God, threefold and single, be praise, honour, might and glory: and may He, at the prayer of Dominic, lead us to the joys of heaven. Amen.',
 'The edition of 1930 (p. 97) gives the hymn as of the eighth tone, with the same notes.') \
 + saint('petrus', '1', 'In Festo S. Petri Martyris', 'On the feast of St Peter Martyr · p. 98',
 'A day of great gladness has dawned upon us from heaven: Peter, a renowned Martyr, has come to the throne of glory.\nAs a boy he shone in the faith, free of the cloud that was on his parents: he strove to serve God under the rule of poverty.\nHe afflicted his flesh continually in manifold labour, humbly following the way of his Father Dominic.\nHis life, his death, divers signs, and heaven with its frequent light bear witness to Peter of the height of his holiness.\nWe beseech Thee, Maker of all things, in this Paschal joy, that by his prayers our devotion may grow.\nGlory to Thee, O Lord, who didst rise from the dead, and dost adorn the brave in the contest with everlasting garlands. Amen.',
 TP % (98, 'Ora pro nobis, beáte Petre')) \
 + saint('joannes', '6', 'In Festo SS. Joannis O. N. et Soc. Mart. Gorc.', 'On the feast of St John, of our Order, and his Companions, Martyrs of Gorkum · p. 99',
 'O strength and mighty power of Martyrs, palm of the victors, their glory and crown, O Christ the King, be present to the voices of them that keep the memory of so great a triumph.\nOn this holy day the faithful people longeth to celebrate with worthy song the soldiers of Christ, the pillars of the faith, the unconquered host.\nAmong these our Order, rejoicing, keepeth the triumph of the illustrious John, who, a good shepherd, offered up his own life for the flock.\nFervent with the sacred fire of piety, they give the people the food of salvation, nor do threats affright them: God Himself in His providence inspireth their hearts.\nTo the Father be power, honour and dominion, to the Son be equal praise for ever, to the Holy Spirit let songs resound with unending voice. Amen.') \
 + saint('pius', '6', 'In Festo S. Pii V', 'On the feast of St Pius V · p. 100',
 'To blessed Pius let tuneful organs sound forth songs of joy, and let the gladness of the sacred day drive away the gloomy clouds.\nHe, a Michael in the struggle, broke the onset of the dragon: and, taking the name of Pius, held back the wicked foe.\nWith a firm shield he drove off the dangers of the Church: with a strong sword he cut down the darts of the sectaries.\nCleansing possessed bodies from the indwelling of demons, he freed the hearts of the guilty from the net of their crimes.\nHow much more may they now promise themselves twofold favours, who often call upon the name of Pius with humble prayers.\nWe beseech Thee, Author of all things, in this Paschal joy, from every assault of death defend Thy people.\nGlory be to Thee, O Lord, who didst rise from the dead, with the Father and the Holy Ghost, unto everlasting ages. Amen.',
 TP % (101, 'Ora pro nobis, beáte Pie'), ASC_EN) \
 + saint('antoninus', '8', 'In Festo S. Antonini', 'On the feast of St Antoninus · pp. 101-102',
 'That we may sing more fully the glory of Antoninus, breathe now upon our hearts, O almighty God.\nHe, taught the sacred canons from his tender years, spurned the allurements of the world and put himself under the yoke of Christ.\nHe chose the Order of Preachers above the rest, that he might give himself more ardently to learning and to holy living.\nBut a burning light is not well hidden under a bushel: he is drawn to the office of bishop, shining and setting the peoples on fire.\nWe pray Thee, Author of all, in this Paschal joy, that by his prayers we may escape the dart of eternal death.\nGlory be to Thee, O Lord, who didst rise from the dead, with the Father and the Holy Ghost, unto everlasting ages. Amen.',
 TP % (102, 'Ora pro nobis, beáte Antoníne'), ASC_EN) \
 + saint('thomas', '1', 'In Festo S. Thomæ Aquinatis', 'On the feast of St Thomas Aquinas · p. 102',
 'Let the throng of the faithful exult with joy of mind, singing praise, the cloud of errors being driven away by the ray of a new sun.\nThomas, in the evening of the world, poured out the treasures of grace, filled from heaven with the gifts of virtue and of wisdom.\nFrom whose fount of light the torches of the Word shine forth, the rules of the holy Scripture of God and of the truth.\nShining with the rays of doctrine, renowned for purity of life, resplendent with wondrous signs, he gives joy to the whole world.\nPraise be to the Father and to the Son, and together to the Holy Ghost, who by the merit of Saint Thomas join us to the host of heaven. Amen.') \
 + saint('vincentius', '2', 'In Festo S. Vincentii Ferrerii', 'On the feast of St Vincent Ferrer · pp. 103-104',
 'Let the faithful rejoice with joyful mind, let them sing and make hymns resound with their voices: for a new intercessor is given to the world before the Thunderer.\nO loving Vincent, whose venerable day, this day, is honoured through all the world, receive the praises which this faithful choir singeth to thee.\nSoon, when thy tender years were duly passed, thou didst come thirsting to the Order of Preachers, keeping with chaste mind the teachings of the Fathers.\nTouched from heaven, thou didst give thy labour to the sacred writings of both Laws: and teaching them by word, thou didst fill the world with the light of faith.\nThence thou didst fervently proclaim that the end of the world would now soon be near, that the nations might fear God, as thou didst cry it aloud openly.\nThou wast wholly that other Angel who flew through the midst of heaven, announcing to all peoples and tongues the hour of the Judge.\nO tongue, that didst teach the peoples holy things, and didst prove them by deeds and divers signs, by the Cross restoring the strength of health to feeble limbs.\nNow art thou set among the elect, ever triumphing in heaven by thy merit, crowned with shining garlands for all the time of the world.\nTo Christ be the highest salvation, and to the Father everlasting glory, and likewise to the Holy Ghost, whose power reigneth in the world without end. Amen.') \
 + saint('hyacinthus', '1', 'In Festo S. Hyacinthi', 'On the feast of St Hyacinth · p. 104',
 'In this joy of Hyacinth let us sing with glad voices, and, the cloud being driven away, let us worship God with pure minds.\nDominic, our Leader and Father, clothed him with the sacred habit: and soon he appeared to all as one made an apostolic man.\nThe son, following the Father, shineth with the Father’s virtues: following the path of his Leader, he triumpheth over the prince of the world.\nHim the glorious Virgin visiteth, consoleth him and giveth him joys: by the glory of miracles the grace of Christ shineth forth.\nMary, Mother of grace, Mother of mercy, protect us from the enemy, and receive us at the hour of death.\nTo Thee, O God, be glory for everlasting ages: and by the prayers of Hyacinth join us to the companies of heaven. Amen.') \
 + saint('raymundus', '2', 'In Festo S. Raymundi', 'On the feast of St Raymond · p. 105',
 'Celebrate the great name of Raymond, ye prelates, kings, and peoples of the earth: for he had care for the eternal salvation of all.\nWhatever is wonderful in deep piety, he shows forth, pure and snow-white in his ways: thou seest every light of the virtues shine in him.\nThe scattered decrees of the Supreme Fathers he gathers with wondrous art and zeal, and the sacred laws of ancient right, worthy to be kept in cedar.\nTaught to make firm the faithless sea, he runs borne upon an open course: making a boat of his cloak and staff, he treads the waters.\nGrant us, O God, ways without stain: grant us a safe course on our journey without disaster: grant us to reach the haven of the life that endures without end. Amen.',
 'The edition of 1930 (p. 106) prints “digno cedro” for “digna cedro”.') \
 + saint('ludovicus', '6', 'In Festo S. Ludovici Bertrandi', 'On the feast of St Louis Bertrand · p. 106',
 'While the glory of Louis shineth among the stars, let Valencia, fruitful mother of Saints, give forth songs of joy.\nNay rather, let the Church, our mother, singing with glad voices, everywhere resound with thanks for the mercy of God.\nThis mercy, watering the first infancy of the little Louis, went before the innocence of the suckling child with sweetness.\nThis mercy ever ruled over him even to the evening of his life, and by the arms of penance led him to victory.\nPraise be to the Father with the Son, and likewise to the Holy Ghost: praise be to the citizens of heaven, with timbrels and cymbals. Amen.') \
 + saint('catharina', '1', 'In Festo S. Catharinæ Senensis', 'On the feast of St Catherine of Siena · pp. 107-108',
 'These monuments of thy praise, O Virgin Catherine, which we joyfully at thy sacred rites sing all together in this manner, carry to heaven.\nIf they cannot be told worthily enough, grant us pardon, we pray: we are not of such great skill, we confess, O best of Virgins.\nWho has ever sung worthy praises of the Virgin? Who in the whole world will set forth never-perishing songs of the unconquered woman?\nEndowed with shining examples, O Catherine, excelling in virtue, wise in abundance, temperate, strong, devout, just, prudent, thou climbest the heavens.\nFrom whom is hidden thy virtue and thy glorious deed, than which nothing holier can be told through all the world? Pitying the wounds of Christ, thou thyself showest forth their form.\nFor of this short life, sorrowful and wretched and wholly filled with all evils, bravely spurning every precious thing, thou didst reach the stars.\nLet us all give the highest thanks to the kindly Son of the great Father: let us venerate the Holy Ghost, and let there be one praise. Amen.',
 'The edition of 1930 (p. 108) prints “sátius per orbem” (nothing better can be told) for “sánctius per orbem” (nothing holier), and the versicle with the alleluia of Paschaltide: Ora pro nobis, beáta Catharína, allelúia.') \
 + saint('rosa', '8', 'In Festo S. Rosæ Limanæ', 'On the feast of St Rose of Lima · pp. 108-109',
 'Let all the dwellers on earth applaud the solemnities of Rose, and sing her praises from the rising of the sun to its setting.\nShe, prevented from her mother’s breast by the gifts of grace, and full of God, armed against herself an avenging right hand.\nIn wondrous ways she afflicted her innocent limbs, girt her head with garlands of thorns, and defiled her food with gall.\nNow, glad, she enjoyeth the large reward of penance, and singeth a new song, following the footsteps of the Lamb.\nTo the Giver of these gifts be praise and honour for ever: who, three and one, God, ruleth all things through the ages. Amen.') \
 + saint('agnes', '5', 'In Festo S. Agnetis de Montepolitiano', 'On the feast of St Agnes of Montepulciano · p. 109',
 'Let us rejoice in the solemnity of the kindly Virgin Agnes, and sing a song of thanks to the Bridegroom of virgins.\nSpurning the world at nine years old, she is dedicated to the Lord of heaven: she refreshes her mind with heavenly things, and sternly subdues her body.\nEndowed with great virtue, she puts the foe of hell to flight: gifted with the grace of heaven, she is made blessed with the sight of the heavenly ones.\nShe holds the little Jesus in her arms, the solace of her heart, and the hand of an Angel ministers to her the food of the heavenly Bread.\nWe pray Thee, Maker of all things, grant everlasting joy: grant that by the Virgin’s prayers we may enjoy the marriage of the Bridegroom.\nPraise and honour be to the Lord, who overthrew the laws of death, and gives to the worthy, for the merit of their life, the crown of the kingdom. Amen.') \
 + saint('ricci', '6', 'In Festo S. Catharinæ de Ricciis', 'On the feast of St Catherine de’ Ricci · p. 110',
 'Let us sing a solemn song of praise to the loving Virgin, whom the Lamb, the Bridegroom, calls to the everlasting marriage.\nRoyal Etruria brought her forth, like her of Siena, filled with the gifts of grace, and full of the whole Godhead.\nTaught to pray by an Angel, the maiden flies across to heaven, and by the movements of her little body shows forth the sorrows of Christ.\nThe Bridegroom gives her a crown of thorns, gives a ring, a heart, the stigmata, and, His arms torn free, embraces her from the cross.\nO happy Bride, abounding in heavenly delights, incline thy kindly ears to the prayers of thy suppliants.\nThee, Jesus, Bridegroom of Virgins, only Son of a chaste Mother, may the blessed Spirits praise for ages of ages.',
 'Neither edition prints an Amen after this hymn.')

def resp(k, mode, la, en): return [('gabc', 'sa_' + k, '℟.', mode), ('txt', la, en)]
def ant(k, mode, la, en): return [('gabc', 'sa_' + k, 'Ant.', mode), ('txt', la, en)]
ALII = [
 ('note', 'The Processionarium of 1930 (pp. 111-119) has the same rubrics, responsories and antiphons, with the same notes; it leaves out many of the small strokes between the words.'),
 ('rub', 'Cum fuerit facienda aliqua Processio in Claustro, vel extra, in aliquo casu occurrente in particularibus Conventibus, videlicet, si occurrat Festum Patroni, vel alia devotio, vel obligatio alicujus Capellæ, Receptio Reliquiarum, etc., tunc Stationes fiant secundum quod Prior cum consilio Discretorum ordinaverit; et prout competit rei, cujus occasione fit Processio, poterunt cantari de Responsoriis infra positis, et de Antiphonis propriis vel communibus Sanctorum, quæ habentur hic, et quæ sufficere possunt ad quamcumque Processionem faciendam.',
  'When a procession is to be made in the cloister, or outside it, on some occasion that arises in particular convents, namely, if there falls the feast of the Patron, or some other devotion, or an obligation of some chapel, the reception of relics, and so on, then the stations are to be made as the Prior, with the counsel of the discreet friars, shall have ordained; and, as befits the matter for which the procession is made, there may be sung some of the responsories placed below, and of the antiphons, proper or common, of the Saints, which are found here, and which can suffice for any procession that is to be made.'),
 ('rub', 'Igitur in prima Statione cantetur aliquod ex infra positis Responsoriis de Sancto, vel Sancta, in cujus honorem fit Processio.', 'So at the first station is to be sung one of the responsories placed below, of the Saint in whose honour the procession is made.'),
 ('rub', 'In secunda Statione, ℟. de B. M. V. Virgo parens., ut supra, pag. 83.', 'At the second station, the responsory of the Blessed Virgin Mary Virgo parens, as above, p. 83.'),
 ('rub', 'In tertia, ℟. de Beato P. N. Dominico: O spem miram., pag. 74.', 'At the third, the responsory of our blessed Father Dominic, O spem miram, p. 74.'),
 ('rub', 'Ad introitum Ecclesiæ, Antiphona aliqua communis de infra positis.', 'At the entrance of the church, some common antiphon of those placed below.'),
 ('h', 'In Processione de uno, vel pluribus Apostolis', 'In the procession of one Apostle, or of several · pp. 111-113', 'proc-apostoli'),
] + resp('vosestis', '1', '℟. Vos estis lux mundi, dicit Dóminus, * Qui in patiéntia vestra possidébitis ánimas vestras. ℣. Et ego dispóno vobis sicut dispósuit mihi Pater meus regnum, ut edátis et bibátis super mensam meam in regno meo. * Qui in.',
  '℟. Ye are the light of the world, saith the Lord, * Who in your patience shall possess your souls. ℣. And I dispose to you, as My Father hath disposed to Me, a kingdom; that you may eat and drink at My table, in My kingdom. * Who in your.') \
 + ant('beati', '1', 'Ant. Beáti éritis cum vos óderint hómines, et cum separáverint vos, et exprobráverint, et ejécerint nomen vestrum tamquam malum propter Fílium hóminis: gaudéte et exsultáte; ecce enim merces vestra multa est in cælo.',
  'Ant. Blessed shall you be when men shall hate you, and when they shall separate you, and shall reproach you, and cast out your name as evil, for the Son of man’s sake: be glad and rejoice; for behold, your reward is great in heaven.') + [
 ('h', 'Ad Processionem de uno Martyre', 'At the procession of one Martyr · pp. 113-114', 'proc-martyr')] \
 + resp('gloriosus', '1', '℟. Gloriósus Dei amícus N. Jesu Dómini confessióne fundátus, inter tormentórum supplícia stetit impertérritus: * Ac demum triumpháli morte insígnis, cælos petívit sánguine laureátus. ℣. Felíci commércio pro terrénis cæléstia, pro peritúris ætérna commútans. * Ac demum.',
  '℟. N., the glorious friend of God, grounded in the confession of the Lord Jesus, stood undaunted amid the punishments of torments: * And at length, made illustrious by a triumphant death, he sought the heavens, crowned with the laurel of his blood. ℣. By a happy exchange giving earthly things for heavenly, and things that perish for things eternal. * And at length.') \
 + ant('hicest', '7', 'Ant. Hic est vere Martyr, qui pro Christi nómine sánguinem suum fudit: qui minas júdicum non tímuit, nec terrénæ dignitátis glóriam quæsívit, sed ad cæléstia regna felíciter pervénit.',
  'Ant. This is truly a Martyr, who shed his blood for the name of Christ: who feared not the threats of judges, nor sought the glory of earthly rank, but happily attained to the heavenly kingdom.') + [
 ('h', 'Ad Processionem de pluribus Martyribus', 'At the procession of several Martyrs · pp. 114-115', 'proc-martyres')] \
 + resp('laverunt', '7', '℟. Lavérunt stolas suas, et cándidas eas fecérunt * In sánguine Agni. ℣. Isti sunt, qui venérunt ex magna tribulatióne, et lavérunt stolas suas. * In sánguine.',
  '℟. They have washed their robes, and have made them white * In the blood of the Lamb. ℣. These are they who are come out of great tribulation, and have washed their robes. * In the blood.') \
 + [('note', 'At “fecérunt” the last note of the group on -cé- has not printed in the edition of 1913; it is given from that of 1930 (p. 115).')] + ant('gaudent', '6', 'Ant. Gaudent in cælis ánimæ sanctórum, qui Christi vestígia sunt secúti: et quia pro ejus amóre sánguinem suum fudérunt, ídeo cum Christo regnábunt in ætérnum.',
  'Ant. The souls of the Saints rejoice in heaven, who have followed the footsteps of Christ: and because for His love they shed their blood, therefore they shall reign with Christ for ever.') + [
 ('h', 'Ad Processionem de uno Confessore', 'At the procession of one Confessor · pp. 115-117', 'proc-confessor')] \
 + resp('sancte', '2', '℟. Sancte N., Christi Conféssor, audi rogántes sérvulos: * Et impetrátam cælitus tu defer indulgéntiam. ℣. O sancte N., sidus áureum, Dómini grátia, servórum gémitus sólita súscipe cleméntia. * Et.',
  '℟. O holy N., Confessor of Christ, hear thy little servants who entreat thee: * And bring thou the pardon obtained from heaven. ℣. O holy N., golden star, by the grace of the Lord receive with thy wonted clemency the sighs of thy servants. * And.') + [
 ('note', 'After the verse both editions print the notes of the word “Et” a third too low (B A B D C D E); they are given here as they stand where the word is first sung (D C D F E F G).')] \
 + ant('confessor', '1', 'Ant. Conféssor Dómini N., adstántem plebem corróbora sancta intercessióne: ut, qui vitiórum póndere prémimur, beatitúdinis tuæ glória sublevémur, et te duce ætérna præmia consequámur.',
  'Ant. O Confessor of the Lord, N., strengthen by thy holy intercession the people standing here: that we who are weighed down by the burden of our vices may be lifted up by the glory of thy blessedness, and under thy leading may attain eternal rewards.') + [
 ('h', 'Ad Processionem de aliqua Virgine', 'At the procession of a Virgin · p. 117', 'proc-virgo')] \
 + resp('regnum', '5', '℟. Regnum mundi et omnem ornátum sæculi contémpsi propter amórem Dómini mei Jesu Christi: * Quem vidi, quem amávi, in quem crédidi, quem diléxi. ℣. Eructávit cor meum verbum bonum, dico ego ópera mea Regi. * Quem.',
  '℟. The kingdom of the world and all the adornment of this age have I despised for the love of my Lord Jesus Christ: * Whom I have seen, whom I have loved, in whom I have believed, whom I have cherished. ℣. My heart hath uttered a good word, I speak my works to the King. * Whom.') + [
 ('rub', 'Antiphona: Ista est Virgo. ut infra, pag. 156.', 'The antiphon Ista est Virgo, as below, p. 156.'),
 ] + ant('ista', '8', 'Ant. Ista est virgo sápiens, quam Dóminus vigilántem invénit: quæ accépta lámpade sumpsit secum óleum, et veniénte Dómino introívit cum eo ad núptias.',
  'Ant. This is a wise Virgin, whom the Lord found watching: who, when she took her lamp, took oil with her, and when the Lord came, went in with Him to the marriage.') + [
 ('note', 'The antiphon stands on p. 160 of the edition of 1913, not on p. 156; the edition of 1930 prints it whole in this place (p. 118).'),
 ('h', 'Ad Processionem de una Vidua', 'At the procession of a Widow · pp. 117-118', 'proc-vidua')] \
 + resp('fallax', '6', '℟. Fallax grátia, et vana est pulchritúdo: * Múlier timens Deum ipsa laudábitur. ℣. Date ei de fructu mánuum suárum: et laudent eam in portis ópera ejus. * Múlier.',
  '℟. Favour is deceitful, and beauty is vain: * The woman that feareth God, she shall be praised. ℣. Give her of the fruit of her hands: and let her works praise her in the gates. * The woman.') \
 + ant('veni', '6', 'Ant. Veni elécta mea, et ponam in te thronum meum: quia concupívit rex spéciem tuam.', 'Ant. Come, My chosen one, and I will set My throne in thee: for the King hath greatly desired thy beauty.')
BELLUM = resp('congregati', '1', '℟. Congregáti sunt inimíci nostri, et gloriántur in virtúte sua: cóntere fortitúdinem illórum Dómine, et dispérge illos: * Ut cognóscant, quia non est álius, qui pugnet pro nobis, nisi tu, Deus noster. ℣. Dispérge illos in virtúte tua: et depóne eos, protéctor noster, Dómine. * Ut cognóscant.',
  '℟. Our enemies are gathered together, and they glory in their strength: crush their might, O Lord, and scatter them: * That they may know that there is no other that fighteth for us, but Thou, our God. ℣. Scatter them by Thy power: and bring them down, O Lord, our protector. * That they may know.') + [
 ('note', 'The same in the edition of 1930 (pp. 119-120).')]
TE_LA = ['Te Deum laudámus: te Dóminum confitémur.', 'Te ætérnum Patrem omnis terra venerátur.', 'Tibi omnes Angeli, tibi cæli et univérsæ Potestátes,', 'Tibi Chérubim et Séraphim incessábili voce proclámant:', 'Sanctus,', 'Sanctus,',
 'Sanctus, Dóminus Deus Sábaoth.', 'Pleni sunt cæli et terra majestátis glóriæ tuæ.', 'Te gloriósus Apostolórum Chorus,', 'Te Prophetárum laudábilis númerus,', 'Te Mártyrum candidátus laudat exércitus.',
 'Te per orbem terrárum sancta confitétur Ecclésia:', 'Patrem imménsæ majestátis,', 'Venerándum tuum verum et únicum Fílium,', 'Sanctum quoque Paráclitum Spíritum.', 'Tu Rex glóriæ, Christe.', 'Tu Patris sempitérnus es Fílius.',
 'Tu, ad liberándum susceptúrus hóminem, non horruísti Vírginis úterum.', 'Tu devícto mortis acúleo, aperuísti credéntibus regna cælórum.', 'Tu ad déxteram Dei sedes in glória Patris.', 'Judex créderis esse ventúrus.',
 'Te ergo quæsumus, tuis fámulis súbveni, quos pretióso sánguine redemísti.', 'Ætérna fac cum Sanctis tuis in glória numerári.', 'Salvum fac pópulum tuum Dómine, et bénedic hereditáti tuæ.', 'Et rege eos, et extólle illos usque in ætérnum.',
 'Per síngulos dies benedícimus te.', 'Et laudámus nomen tuum in sæculum, et in sæculum sæculi.', 'Dignáre, Dómine, die isto sine peccáto nos custodíre.', 'Miserére nostri, Dómine: miserére nostri.', 'Fiat misericórdia tua, Dómine super nos, quemádmodum sperávimus in te.',
 'In te, Dómine, sperávi: non confúndar in ætérnum.']
TE_EN = ['We praise Thee, O God, we acknowledge Thee to be the Lord.', 'All the earth doth worship Thee, the Father everlasting.', 'To Thee all Angels, to Thee the Heavens, and all the Powers,', 'To Thee Cherubim and Seraphim cry out with unceasing voice:', 'Holy,', 'Holy,',
 'Holy, Lord God of Sabaoth.', 'Heaven and earth are full of the Majesty of Thy glory.', 'Thee the glorious choir of the Apostles,', 'Thee the praiseworthy number of the Prophets,', 'Thee the white-robed army of Martyrs doth praise.',
 'The holy Church throughout all the world doth acknowledge Thee:', 'The Father, of an infinite Majesty,', 'Thy venerable, true, and only Son,', 'Also the Holy Ghost, the Comforter.', 'Thou art the King of Glory, O Christ.', 'Thou art the everlasting Son of the Father.',
 'When Thou tookest upon Thee to deliver man, Thou didst not abhor the Virgin’s womb.', 'When Thou hadst overcome the sting of death, Thou didst open to believers the Kingdom of Heaven.', 'Thou sittest at the right hand of God, in the glory of the Father.', 'Thou art believed to be the Judge that is to come.',
 'We therefore pray Thee, help Thy servants, whom Thou hast redeemed with Thy precious blood.', 'Make them to be numbered with Thy Saints, in glory everlasting.', 'O Lord, save Thy people, and bless Thine heritage.', 'Govern them, and lift them up for ever.',
 'Day by day we bless Thee;', 'And we praise Thy Name for ever, and for ever and ever.', 'Vouchsafe, O Lord, to keep us this day without sin.', 'O Lord, have mercy upon us: have mercy upon us.', 'Let Thy mercy be upon us, O Lord, even as we have hoped in Thee.',
 'In Thee, O Lord, have I hoped: let me not be confounded for ever.']
def te(a, b): return ('txt', '\n'.join('%d. %s' % (i, TE_LA[i - 1]) for i in range(a, b + 1)), '\n'.join('%d. %s' % (i, TE_EN[i - 1]) for i in range(a, b + 1)))
TEDEUM = [
 ('rub', 'In variis occasionibus processionaliter cantari solitum: ut in electione Magistri Ordinis, in victoria contra inimicos Fidei, in Processione pro Gratiarum actione, et similibus.',
  'It is the custom to sing it in procession on various occasions: as at the election of the Master of the Order, at a victory over the enemies of the Faith, in a procession of thanksgiving, and the like.'),
 ('note', 'The edition of 1930 (p. 120) calls it “Hymnus SS. Ambrosii et Augustini”, and says only: “In electione Magistri Ordinis, pro Gratiarum actione, etc.” (at the election of the Master of the Order, for thanksgiving, and so on). The notes are the same; 1930 leaves out the small strokes between the words.'),
 ('gabc', 'sa_tedeum1', 'Hymn.', '4'), te(1, 21),
 ('rub', 'Hic genuflectitur.', 'Here all kneel.'),
 ('gabc', 'sa_tedeum2', '', '4'), te(22, 22),
 ('gabc', 'sa_tedeum3', '', '4'), te(23, 31),
 ('rub', 'In Processione pro Gratiarum actione potest dici sequens ℣. et Oratio:', 'In a procession of thanksgiving the following versicle and prayer may be said:'),
] + vo('gratiarum')

SECTIONS = [
 dict(id='sanctorum-ordinis', la='Ad Processiones in Festis Sanctorum Ordinis nostri', en='Processions on the feasts of the Saints of our Order', pages=list(range(96, 111)), items=ORDO),
 dict(id='sanctorum', la='De Processionibus in Festis Sanctorum aliisque extraordinarie occurrentibus', en='Processions on the feasts of other Saints, and on extraordinary occasions', pages=list(range(111, 119)), items=ALII),
 dict(id='belli', la='In Processione tempore belli contra inimicos fidei catholicæ', en='In a procession in time of war, against the enemies of the Catholic faith', pages=[118, 119], items=BELLUM),
 dict(id='tedeum', la='Hymnus, sive Canticum SS. Ambrosii et Augustini', en='The hymn or canticle of Saints Ambrose and Augustine: the Te Deum', pages=list(range(119, 124)), items=TEDEUM),
]
