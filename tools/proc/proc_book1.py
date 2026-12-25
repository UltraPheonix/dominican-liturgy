# -*- coding: utf-8 -*-
"""Processionarium O.P. (1913), the chapters on the page Processions that were still missing: De processionibus in genere (pp. 1-2),
Ad aspersionem aquae benedictae (pp. 2-5), Triduum and In Resurrectione Domini (pp. 34-45), S. Dominici (pp. 73-76), Assumptio (pp.
77-81), In aliquibus aliis processionibus B. M. V. (pp. 82-89); and the notes for the procession of All Souls (pp. 245-262, 285-300).
The Latin is that of the page images of 1913: its spelling, accents and punctuation (this book prints ae without an accent, and no
accents in the capitals of an opening and in the rubrics). The words of a chant are taken from its gabc file, so that the text under
the notes and the text beside the English cannot differ. TONES: texts for which the book prints no notes, set to its own tones by
tools/proc/gen_book1.js. Items as in proc_data.py."""
import os, re
H = os.path.dirname(os.path.abspath(__file__)); G = H + '/gabc/'
def words(key):
    """the text of a gabc file, without its notes"""
    g = open((os.path.dirname(os.path.dirname(H)) + '/gabc/' if key.startswith('op-') else G) + key + '.gabc', encoding='utf8').read().split('%%', 1)[1]
    g = re.sub(r'<sp>([VR])/</sp>', lambda m: {'V': '℣', 'R': '℟'}[m[1]], g)
    g = re.sub(r'</?(?:sc|i|b|c)>', '', re.sub(r'\([^)]*\)', '', g)).replace('‿', ' ')
    return re.sub(r'\s+', ' ', g).replace('e u ó u a e.', 'Euouae.').strip()
R = lambda la, en: ('rub', la, en)
HH = lambda la, en: ('h', la, en)
def C(key, label, mode, en, pre='', la=None):
    """a chant: its notes, and its words with the English"""
    p = pre + ' ' if pre else ''
    return [('gabc', key, label, mode), ('txt', p + (la or words(key)), p + en)]
TONES = {}
def T(key, name, part, pages, la, en, chant=None):
    """a versicle or prayer sung to a tone of the book (gen_book1.js writes the notes from these words)"""
    TONES[key] = (name, part, pages, chant or la)
    return [('gabc', key, '', ''), ('txt', la, en)]
AM = ' ℟. Amen.'

GENERE = {'id': 'genere', 'la': 'De Processionibus in genere', 'en': 'Of processions in general', 'pages': [1, 2], 'items': [
  R('Cum imminet aliqua Processio facienda, Sacrista provideat de omnibus ad eam deferendis: Cantor vero de his quæ legenda sunt et cantanda, et de Ministris ad quæcumque facienda sollicitandis et instruendis, et assignandis illis, qui non fuerint per tabulam assignati. Et si visum fuerit expediens, ante Processionem cauti reddantur Fratres, et instruantur circa singula facienda.',
    'When a procession is about to be made, the sacristan sees to everything that is to be carried in it; and the cantor to what is to be read and sung, to calling on the ministers and teaching them whatever is to be done, and to appointing those who have not been appointed on the table. And if it seems expedient, the friars are warned before the procession, and taught each thing that is to be done.'),
  R('Providendum est autem, in omni Processione publica, quod Fratres omnes sint in uniformi habitu, videlicet vel in caputiis, vel cappis, secundum exigentiam temporis et Prælati præceptum.',
    'It is to be seen to that in every public procession all the friars are in the same habit, that is, either in capuces or in cappas, as the season requires and the prelate commands.'),
  R('Cum incipit Processio, Cantor curam habeat de combinandis decenter Fratribus: qui combinationem hujusmodi studeant observare.',
    'When the procession begins, the cantor takes care that the friars are fittingly paired; and they are to strive to keep that pairing.'),
  R('Cum incedunt, vel collocant se in aliqua Statione, non sint nimis propinqui, nec nimis distantes, sed mediocriter; ita ut inter Fratrem et Fratrem mediet locus unius, ubi loci capacitas hoc permittit.',
    'When they walk, or take their places at a station, they are not to be too near one another, nor too far apart, but moderately; so that between friar and friar there is the space of one man, where the size of the place allows it.'),
  R('Cantoris est instruere præcedentes, in quo loco subsistere debeant in qualibet Statione.', 'It belongs to the cantor to teach those who go first in what place they must stop at each station.'),
  R('Fratres diligenter prævideant quæ cantanda fuerint, aut dicenda.', 'The friars are carefully to look over beforehand what is to be sung or said.'),
  R('Hoc etiam observandum est in omni Processione in qua ab Acolytis portantur Cerei, quod portentur in candelabris.', 'This too is to be observed in every procession in which candles are carried by the acolytes, that they are carried in candlesticks.'),
  R('Antiphonæ et Responsoria notata pro introitu Ecclesiæ incipiantur ab eo qui facit Officium (Cantore ei deferente), vel a Cantore, si ipse minus idoneus fuerit ad incipiendum.',
    'The antiphons and responsories marked for the entrance of the church are begun by him who holds the Office (the cantor giving him the note), or by the cantor, if he himself is less fit to begin them.'),
  R('Ille, vel illi, qui incipiunt id quod est cantandum in inchoatione Processionis, quando incipiunt, vultum vertant ad Altare: qui vero cantant versus in Processione, vertant vultum ad Crucem.',
    'He or they who begin what is to be sung at the setting out of the procession turn their face to the altar when they begin; but those who sing verses in the procession turn their face to the cross.'),
  R('Cum vero simul incipiunt aliquid, vel cantant Cantores, vel alii Fratres, debent stare in medio Conventus, vel Processionis.', 'But when the cantors, or other friars, begin or sing something together, they must stand in the middle of the community, or of the procession.'),
  R('Ubi vero paucitas Fratrum fuerit notabilis, potest minui de solemnitate infra notata in Processionibus, et in aliis, vel ex toto potest dimitti Processio, si competenter fieri non potest propter paucitatem Fratrum; et in Choro legi possunt, et cantari, quæ in Processionibus legi solent, vel cantari, si Prælato visum fuerit.',
    'But where the friars are notably few, the solemnity noted below for processions and for other things may be lessened, or the procession may be left out altogether, if it cannot be made properly because the friars are few; and what is usually read or sung in processions may be read and sung in the choir, if the prelate thinks fit.'),
  R('De Stationum quoque loco potest Prælatus aliter ordinare quam notatum sit infra, de consilio Fratrum discretorum, sicut ei visum fuerit expedire.',
    'As to the place of the stations too, the prelate may order otherwise than is noted below, with the counsel of discreet friars, as he shall think expedient.'),
  R('Quando aliqua Processio in Dominica fuerit facienda, dicta Tertia ante Missam, venientibus Fratribus in Chorum, priusquam aliquid cantetur de cantandis in Processione, fiat aspersio Aquæ benedictæ more solito, præscripto in Missali.',
    'When a procession is to be made on a Sunday, after Terce has been said and before Mass, when the friars come into the choir, before anything is sung of what is to be sung in the procession, the sprinkling of holy water is made in the usual way, prescribed in the Missal.'),
]}

ASPERSIO = {'id': 'aspersio', 'la': 'Ad Aspersionem Aquæ benedictæ', 'en': 'The sprinkling of holy water', 'pages': [2, 5], 'items': [
  HH('Extra tempus Paschale', 'Outside Paschaltide'),
  R('Antiphona toni vij.', 'Antiphon, mode 7 (pp. 2-3)'),
  *C('asp_asperges', 'Ant.', '7', 'Thou shalt sprinkle me, O Lord, with hyssop, and I shall be cleansed: Thou shalt wash me, and I shall be made whiter than snow. ℣. Have mercy on me, O God, according to Thy great mercy. '
     'Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, and now, and always, and for ever and ever. Amen. Thou shalt sprinkle me.', 'Ant.'),
  R('Dominicis in Passione et in Palmis loco Glória Patri. dicitur', 'On Passion Sunday and Palm Sunday, instead of Gloria Patri is said (p. 3)'),
  *C('asp_passione', '', '7', '℣. And according to the multitude of Thy tender mercies, blot out my iniquity. Thou shalt sprinkle me.'),
  HH('Tempore Paschali', 'In Paschaltide'),
  R('Antiphona toni viij. In die Paschæ ℣. Hæc dies. In aliis Dominicis usque ad Pentecosten ℣. Confitémini. In die Pentecostes ℣. Emítte.',
    'Antiphon, mode 8 (pp. 3-5). On Easter Day the ℣. Hæc dies; on the other Sundays until Pentecost the ℣. Confitemini; on Pentecost the ℣. Emitte.'),
  *C('asp_vidi', 'Ant.', '8', 'I saw water going forth from the temple, from the right side, alleluia: * And all to whom that water came were saved, and they shall say, alleluia, alleluia. '
     '(On Easter Day.) ℣. This is the day which the Lord hath made: let us be glad and rejoice therein. Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, and now, and always, and for ever and ever. Amen. * And all. '
     '(On the other Sundays until Pentecost.) ℣. Give praise to the Lord, for He is good: for His mercy endureth for ever. Glory be. Euouae (for ever and ever. Amen). * And all. '
     '(On Pentecost.) ℣. Send forth Thy Spirit, and they shall be created: and Thou shalt renew the face of the earth. Glory be. Euouae (for ever and ever. Amen). * And.', 'Ant.', la='@vidi'),
  *T('asp_versus', 'Osténde nobis, Dómine (versus ad aspersionem)', 'Versiculus', 'p. 5 (text)',
     '℣. Osténde nobis Dómine misericórdiam tuam. (T. P. tuam, allelúia.) ℟. Et salutáre tuum da nobis. (T. P. nobis, allelúia.) ℣. Dómine exáudi oratiónem meam. ℟. Et clamor meus ad te véniat. ℣. Dóminus vobíscum. ℟. Et cum spíritu tuo.',
     '℣. Show us, O Lord, Thy mercy. (In Paschaltide: Thy mercy, alleluia.) ℟. And grant us Thy salvation. (In Paschaltide: Thy salvation, alleluia.) ℣. O Lord, hear my prayer. ℟. And let my cry come unto Thee. ℣. The Lord be with you. ℟. And with thy spirit.',
     '℣. Osténde nobis Dómine misericórdiam tuam. ℟. Et salutáre tuum da nobis. TP ℣. Osténde nobis Dómine misericórdiam tuam, allelúia. ℟. Et salutáre tuum da nobis, allelúia. || ℣. Dómine exáudi oratiónem meam. ℟. Et clamor meus ad te véniat. ℣. Dóminus vobíscum. ℟. Et cum spíritu tuo.'),
  *T('asp_oratio', 'Exaudi nos, Domine sancte (oratio ad aspersionem)', 'Oratio', 'p. 5 (text, with its colon after Deus, flexa after cælis, colon after habitáculo, flexa after nostrum)',
     'Orémus. Exaudi nos Dómine sancte, Pater omnípotens, ætérne Deus: et míttere dignéris sanctum Angelum tuum de cælis, † qui custódiat, fóveat, prótegat, vísitet atque deféndat omnes habitántes in hoc habitáculo: Per Christum Dóminum nostrum.' + AM,
     'Let us pray. Hear us, O holy Lord, almighty Father, everlasting God: and vouchsafe to send Thy holy Angel from heaven, to guard, cherish, protect, visit and defend all that dwell in this dwelling: Through Christ our Lord.' + AM),
]}

_RUTILAT = ('7. The dawn of light is glowing red, heaven thundereth with praises, the world exulting rejoiceth, groaning hell howleth: 8. When that most mighty King, having broken the strength of death, treading hell underfoot, freeth the wretched from punishment. '
  '9. He who, shut in by the stone, is guarded by the soldiery, triumphing in noble state riseth as Victor from the grave. 10. Now that the groans and sorrows of hell are ended, the shining Angel crieth: The Lord is risen.')
_CENAM = ['1. Made ready for the supper of the Lamb, and shining in white robes, after the passage of the Red Sea, let us sing to Christ the Prince. 2. Whose most holy body was parched upon the altar of the cross: tasting of His rose-red blood, we live unto God. '
  '3. Protected on the eve of the Pasch from the destroying Angel, snatched from the most hard rule of Pharao. 4. Now is our Pasch Christ, who was sacrificed as the Lamb: His flesh, the unleavened bread of sincerity, hath been offered. '
  '5. O truly worthy victim, by whom the depths of hell were broken open, the captive people redeemed, the rewards of life given back! 6. Christ riseth from the tomb, the Victor returneth from the pit, thrusting the tyrant into chains, and opening Paradise.',
  _RUTILAT,
  '11. Sad were the Apostles at the death of their Lord, whom wicked servants had condemned to the cruel pain of death. 12. With gentle words the Angel foretold to the women: In Galilee the Lord is to be seen with all speed. '
  '13. They, while they go in haste to tell this to the Apostles, seeing Him alive, kiss the feet of the Lord. 14. Which being known, the disciples go in haste into Galilee, to see the longed-for face of the Lord.',
  '15. With the bright joy of Easter the sun shineth upon the world with its rays, when now the Apostles behold Christ with bodily sight. 16. The wounds being shown them, shining in the flesh of Christ, they confess with open voice that the Lord is risen. '
  '17. O Christ, most gracious King, possess Thou our hearts: that we may render Thee due praises at all times. 18. We beseech Thee, Author of all things, in this Paschal joy, from every assault of death defend Thy people. '
  '19. Glory be to Thee, O Lord, who didst rise from the dead, with the Father and the Holy Ghost, unto everlasting ages. Amen.']
RESURRECTIO = {'id': 'resurrectio', 'la': 'In Resurrectione Domini', 'en': 'Easter Day: the procession at dawn, and the procession at Vespers', 'pages': [34, 45], 'items': [
  HH('Triduo ante Pascha', 'The three days before Easter (p. 34)'),
  R('Omnia fiant ut in libello Ecclesiastici Officii prædicto Triduo agendi notatum est.', 'Everything is done as is noted in the little book of the church Office to be performed on the said three days.'),
  HH('In diluculo festi Resurrectionis', 'At dawn on the feast of the Resurrection (p. 34)'),
  R('In diluculo festi Resurrectionis, in pluribus Conventibus, immediate post Matutinas in memoriam tanti beneficii fit Processio, et deportatur sanctissimum Eucharistiæ Sacramentum per Claustrum, sicut in die Corporis Christi, cum magna solemnitate. Tunc poterit cantari Sequentia Víctimæ Pascháli. et Hymni Paschales hic annexi; vel etiam Responsorium Christus resúrgens. et Antiphona Regína Cæli., secundum quod ordinaverit Prælatus, et Cantor:',
    'At dawn on the feast of the Resurrection, in many convents, immediately after Matins, a procession is made in memory of so great a benefit, and the most holy Sacrament of the Eucharist is carried through the cloister, as on the day of Corpus Christi, with great solemnity. Then may be sung the sequence Victimæ Paschali and the Paschal hymns joined here; or also the responsory Christus resurgens and the antiphon Regina cæli, as the prelate and the cantor shall order:'),
  R('Sequentia toni j.', 'Sequence, mode 1 (pp. 34-35)'),
  *C('res_victimae', 'Seq.', '1', 'To the Paschal Victim let Christians offer praises. The Lamb hath redeemed the sheep: Christ, the innocent, hath reconciled sinners to the Father. Death and life have fought in a wondrous combat: the Prince of life, who died, reigneth living. '
     'Tell us, Mary, what sawest thou on the way? I saw the tomb of Christ living, and the glory of Him rising: the angelic witnesses, the napkin and the garments. Christ my hope is risen: He shall go before you into Galilee. '
     'We know that Christ is truly risen from the dead: do Thou, victorious King, have mercy on us. Amen. Alleluia.'),
  R('Hymnus toni iv.', 'Hymn, mode 4 (pp. 35-37; the book prints all six stanzas under the notes)'),
  *C('res_jesu', 'Hymn.', '4', 'Jesu, our redemption, our love and our desire: God, Creator of all things, man at the end of times: 2. What clemency overcame Thee, that Thou shouldst bear our crimes, suffering a cruel death, to take us away from death? '
     '3. Piercing the bars of hell, ransoming Thy captives, Conqueror in a noble triumph, sitting at the right hand of the Father: 4. Let Thy very pity compel Thee to overcome our evils by sparing us, and, our prayer granted, to fill us with Thy countenance. '
     '5. We beseech Thee, Author of all things, in this Paschal joy, from every assault of death defend Thy people. 6. Glory be to Thee, O Lord, who didst rise from the dead, with the Father and the Holy Ghost, unto everlasting ages. Amen.'),
  R('Hymnus toni j.', 'Hymn, mode 1 (pp. 37-42; the book prints all nineteen stanzas under the notes)'),
  ('gabc', 'res_adcenam', 'Hymn.', '1'), ('stanzas', 'res_adcenam', [1, 7, 11, 15], _CENAM),
  R('In fine Processionis dicatur:', 'At the end of the procession is said: (p. 42)'),
  *T('res_versus', 'Resurréxit Dóminus (versus in fine processionis)', 'Versiculus', 'p. 42 (text)', '℣. Resurréxit Dóminus, allelúia. ℟. Sicut dixit vobis, allelúia.', '℣. The Lord is risen, alleluia. ℟. As He said unto you, alleluia.'),
  *T('res_oratio', 'Deus, qui hodiérna die (oratio in fine processionis)', 'Oratio', 'p. 42 (text, with its colon after reserásti, flexa after aspíras, colon after proséquere, flexa after nostrum)',
     'Orémus. Deus, qui hodiérna die per Unigénitum tuum, æternitátis nobis áditum, devícta morte, reserásti: vota nostra, quæ præveniéndo aspíras † étiam adjuvándo proséquere: Per eúmdem Christum Dóminum nostrum.' + AM,
     'Let us pray. O God, who on this day, through Thine Only-begotten, death being conquered, didst unlock for us the entrance of eternity: our desires, which Thou dost inspire by going before us, do Thou also follow with Thy help: Through the same Christ our Lord.' + AM),
  HH('Ad Processionem in Vesperis', 'The procession at Vespers (p. 42)'),
  R('In die sancto Paschæ, et duobus diebus sequentibus, dum Oratio in Vesperis dicitur, Thuriferarius in Sacristiam vadens, deposito thuribulo, Crucem a Sacrista præparatam accipiat; et in Chorum ante gradus Presbyterii veniat. Dicta Oratione, et responso Amen., Cantores immediate incipiant Antiphonam Christus resúrgens., et Conventu eam prosequente, egrediatur Processio de Choro in Ecclesiam laicorum, hoc ordine: Primo procedant Ceroferarii, et in medio eorum Cruciferarius, qui omnes sint in albis; postea Conventus, junioribus præcedentibus; ultimo Prior cum Libello processionali.',
    'On the holy day of Easter and the two days following, while the prayer at Vespers is said, the thurifer goes into the sacristy, puts down the thurible, takes the cross made ready by the sacristan, and comes into the choir before the steps of the presbytery. When the prayer has been said and Amen answered, the cantors at once begin the antiphon Christus resurgens, and, the community continuing it, the procession goes out of the choir into the church of the laity in this order: first go the candle-bearers, and the cross-bearer between them, all in albs; then the community, the younger first; last the prior with the little book of processions.'),
  R('Cum autem Ministri prædicti exierint, Cruciferarius collocet se inter utrumque Chorum in medio a parte juniorum, et juxta eum Ceroferarii hinc et inde stantes versis vultibus ad Altare, et vultu Crucifixi verso ad Conventum. Ceteri vero Fratres ordinent se, sicut in Choro, versis vultibus ad invicem; ultimo stet Prior inter utrumque Chorum.',
    'When the said ministers have gone out, the cross-bearer places himself between the two choirs, in the middle, on the side of the younger friars, and the candle-bearers stand beside him on this side and on that, with their faces turned to the altar, and the face of the Crucified turned to the community. The other friars range themselves as in the choir, with their faces turned to one another; last stands the prior, between the two choirs.'),
  R('Finita Antiphona, duo Fratres cantent ℣. Dicant nunc Judæi., et Chorus resumat: Quod enim., etc.', 'When the antiphon is finished, two friars sing the ℣. Dicant nunc Judæi, and the choir takes up again: Quod enim, etc.'),
  R('Antiphona toni ij.', 'Antiphon, mode 2 (pp. 43-44)'),
  *C('res_christus', 'Ant.', '2', 'Christ rising again from the dead, dieth now no more, death shall no more have dominion over Him: * For in that He liveth, He liveth unto God, alleluia, alleluia. '
     '℣. Let the Jews now say how the soldiers that guarded the sepulchre lost the King when the stone was set. Why did they not keep the Rock of justice? Let them either give back Him that was buried, or with us adore Him rising again, saying: * For in that.', 'Ant.'),
  R('Finita post Versum resumptione, qui dicunt Versiculos, dicant Versiculum sequentem:', 'When the repetition after the verse is finished, those who say the versicles say the following versicle: (p. 44)'),
  *T('res_dicite', 'Dícite in natiónibus (versus)', 'Versiculus', 'p. 44 (text; the same versicle is the printed example of the tone with Alleluia, p. 396)', '℣. Dícite in natiónibus, allelúia. ℟. Quia Dóminus regnávit a ligno, allelúia.', '℣. Say ye among the nations, alleluia. ℟. That the Lord hath reigned from the wood, alleluia.'),
  R('Et Prior subjungat:', 'And the prior adds:'),
  *T('res_patibulum', 'Deus, qui pro nobis (oratio)', 'Oratio', 'p. 44 (text, with its flexa after potestátem, colon after consequámur)',
     'Orémus. Deus, qui pro nobis Fílium tuum Crucis patíbulum subíre voluísti, ut inimíci a nobis expélleres potestátem † concéde nobis fámulis tuis, ut resurrectiónis grátiam consequámur: Per eúmdem Christum Dóminum nostrum.' + AM,
     'Let us pray. O God, who didst will that Thy Son should undergo for us the gibbet of the Cross, that Thou mightest drive from us the power of the enemy: grant to us Thy servants that we may obtain the grace of the resurrection: Through the same Christ our Lord.' + AM),
  R('Postea Cantores incipiant Antiphonam: Regína cæli. Et Fratres, eam prosequendo, revertantur in Chorum eo ordine quo venerunt; et Ministris ordinantibus se ante gradus Presbyterii modo prædicto, Prior stet ad pulpitum, in quo prima Oratio dicta fuit.',
    'Then the cantors begin the antiphon Regina cæli. And the friars, continuing it, go back into the choir in the order in which they came; and, the ministers ranging themselves before the steps of the presbytery in the manner aforesaid, the prior stands at the lectern at which the first prayer was said.'),
  R('Antiphona toni v.', 'Antiphon, mode 5 (pp. 44-45)'),
  *C('regina_caeli', 'Ant.', '5', 'Queen of heaven, rejoice, alleluia: for He whom thou didst merit to bear, alleluia, is risen again (hath now ascended), as He said, alleluia. Pray for us to God, alleluia.', 'Ant.',
     la='Regina cæli lætáre, allelúia: quia quem meruísti portáre, allelúia, resurréxit, (jam ascéndit,) sicut dixit, allelúia. Ora pro nobis Deum, allelúia.'),
  R('Finita Antiphona, qui dicunt Versiculos, dicant:', 'When the antiphon is finished, those who say the versicles say: (p. 45)'),
  *T('res_genitrix', 'Ora pro nobis, sancta Dei Génitrix (versus)', 'Versiculus', 'p. 45 (text)', '℣. Ora pro nobis, sancta Dei Génitrix, allelúia. ℟. Ut digni efficiámur promissiónibus Christi, allelúia.',
     '℣. Pray for us, O holy Mother of God, alleluia. ℟. That we may be made worthy of the promises of Christ, alleluia.'),
  R('Et Prior subjungat:', 'And the prior adds:'),
  *T('res_gratiam', 'Grátiam tuam (oratio)', 'Oratio', 'p. 45 (text, with its colon after infúnde, flexa after cognóvimus, colon after perducámur; the book gives the first words of the conclusion only, "Per eúmdem Dóminum...", sung and written out here as on p. 408)',
     'Orémus. Gratiam tuam, quæsumus, Dómine, méntibus nostris infúnde: ut qui Angelo nuntiánte Christi Fílii tui Incarnatiónem cognóvimus † per Passiónem ejus et Crucem ad resurrectiónis glóriam perducámur: Per eúmdem Dóminum nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.' + AM,
     'Let us pray. Pour forth, we beseech Thee, O Lord, Thy grace into our minds: that we, who by the message of an Angel have known the Incarnation of Christ Thy Son, may by His Passion and Cross be brought to the glory of the resurrection: Through the same our Lord Jesus Christ Thy Son, who liveth and reigneth with Thee in the unity of the Holy Ghost, God, world without end.' + AM,
     'Orémus. Gratiam tuam, quæsumus, Dómine, méntibus nostris infúnde: ut qui Angelo nuntiánte Christi Fílii tui Incarnatiónem cognóvimus † per Passiónem ejus et Crucem ad resurrectiónis glóriam perducámur: Per eúmdem Dóminum nostrum Jesum Christum Fílium tuum † qui tecum vivit et regnat in unitáte Spíritus sancti Deus: per ómnia sæcula sæculórum.' + AM),
  R('Qua Oratione finita et subjuncto Dóminus vobíscum., dicatur ab illis qui dicunt Versiculos:', 'When this prayer is finished and Dominus vobiscum added, there is said by those who say the versicles:'),
  *C('res_benedicamus', '', '', 'Let us bless the Lord, alleluia, alleluia. ℟. Thanks be to God, alleluia, alleluia.', la='Benedicámus Dómino, allelúia, allelúia. ℟. Deo grátias, allelúia, allelúia.'),
  R('Et hoc modo his tribus diebus Vesperæ terminentur.', 'And in this manner Vespers is ended on these three days.'),
]}

DOMINICI = {'id': 'dominici', 'la': 'In Festo S. Dominici Patris nostri ad Processionem', 'en': 'St Dominic our Father: the procession after Terce', 'pages': [73, 76], 'items': [
  R('Finita Tertia, ad Processionem fiant omnia eo modo, prout notantur in Festo Ascensionis Domini, pag. 46., et cantentur sequentia ℟℟., Antiphonæ ℣., Oratio.',
    'When Terce is finished, everything is done for the procession in the way noted on the feast of the Ascension of the Lord, p. 46 (above), and the following responsories, antiphon, versicle and prayer are sung.'),
  ('note', 'The edition of 1913 prints “℟℟., Antiphonæ ℣., Oratio”, that of 1930 (p. 72) “℟℟., Antiphona, ℣., Oratio”.'),
  R('¶ Si vero Dominica fuerit, ante Processionem aspergatur Aqua benedicta, ut pag. 66. notatum est.', '¶ But if it is a Sunday, holy water is sprinkled before the procession, as is noted on p. 66 (above, on the Purification).'),
  HH('Ad primam Stationem in prima parte Claustri', 'At the first station, in the first side of the cloister (p. 73)'),
  *C('dom_mundum', '℟.', '1', 'Calling the world to the marriage of the Lamb, at the hour of supper the Father of the household sendeth his servant, * Promising divers delights of life. ℣. For this banquet so very magnificent He chose holy Dominic as His messenger. * Promising.', '℟.'),
  HH('Ad secundam Stationem in tertia parte Claustri', 'At the second station, in the third side of the cloister (p. 74)'),
  *C('dom_verbum', '℟.', '3', 'While the word of life is openly set forth, enemies rise up, a book is written, all are in favour: * So error is overcome, the Faith is exalted. ℣. Three times the little book was given to the flames, three times it came out wholly unharmed. * So.', '℟.'),
  HH('Ad tertiam Stationem in quarta parte Claustri', 'At the third station, in the fourth side of the cloister (pp. 74-75)'),
  *C('dom_ospem', '℟.', '1', 'O wondrous hope, which thou gavest at the hour of thy death to them that wept for thee, when thou didst promise that after death thou wouldst be of help to thy brethren: * Fulfil, O Father, what thou hast said, helping us by thy prayers. In Paschaltide: Alleluia. '
     '℣. Thou who didst shine with so many signs in the bodies of the sick, bring us the help of Christ, and heal our sick ways. * Fulfil.', '℟.'),
  ('note', 'In the Alleluia of Paschaltide B is flat here, because the flat printed before “juvans” still holds on that staff of the edition of 1913; the edition of 1930 (p. 75) prints this Alleluia on a staff without the flat.'),
  R('In Processione B. P. Dominici in quarta Dominica mensis, (si usus fuerit), additur Versus:', 'In the procession of our blessed Father Dominic on the fourth Sunday of the month (if it is the custom), this verse is added: (p. 75)'),
  *C('dom_gloria', '', '1', 'Glory be to the Father, and to the Son, and to the Holy Ghost. * Fulfil.'),
  R('T. P. dicto Spirítui sancto., statim addatur Allelúia., ut supra.', 'In Paschaltide, when Spiritui sancto has been said, Alleluia is added at once, as above.'),
  HH('Ad introitum Ecclesiæ', 'At the entrance of the church (pp. 75-76)'),
  *C('op-proc-olumen', 'Ant.', '6', 'O light of the Church, teacher of truth, rose of patience, ivory of chastity, thou didst freely pour out the water of wisdom: preacher of grace, join us to the blessed. In Paschaltide: Alleluia.', 'Ant.',
     la='O lumen Ecclésiæ, Doctor veritátis, Rosa patiéntiæ, Ebur castitátis, Aquam sapiéntiæ Propinásti gratis: Prædicátor grátiæ Nos junge beátis. T. P. Allelúia.'),
  R('Finita Antiphona, Ceroferarii, Cantore eis deferente, dicant:', 'When the antiphon is finished, the candle-bearers, the cantor giving them the note, say: (p. 76)'),
  *T('dom_versus', 'Ora pro nobis, beáte Pater Domínice (versus)', 'Versiculus', 'p. 76 (text)', '℣. Ora pro nobis, beáte Pater Domínice. ℟. Ut digni efficiámur promissiónibus Christi.', '℣. Pray for us, blessed Father Dominic. ℟. That we may be made worthy of the promises of Christ.'),
  R('Sacerdos subjungat:', 'The priest adds:'),
  *T('dom_oratio', 'Deus, qui Ecclésiam tuam (oratio S. P. Dominici)', 'Oratio', 'p. 76 (text, with its colon after doctrínis, flexa after auxíliis, colon after increméntis; the book gives the first words of the conclusion only, "Per Christum.")',
     'Orémus. Deus, qui Ecclésiam tuam beáti Domínici, Confessóris tui, Patris nostri, illumináre dignátus es méritis et doctrínis: concéde ut ejus intercessióne temporálibus non destituátur auxíliis † et spirituálibus semper profíciat increméntis: Per Christum.',
     'Let us pray. O God, who hast vouchsafed to enlighten Thy Church by the merits and teachings of blessed Dominic, Thy Confessor, our Father: grant that by his intercession she may not be left without temporal helps, and may ever advance in spiritual increase: Through Christ.',
     'Orémus. Deus, qui Ecclésiam tuam beáti Domínici, Confessóris tui, Patris nostri, illumináre dignátus es méritis et doctrínis: concéde ut ejus intercessióne temporálibus non destituátur auxíliis † et spirituálibus semper profíciat increméntis: Per Christum Dóminum nostrum.' + AM),
]}

ASSUMPTIO = {'id': 'assumptio', 'la': 'In Festo Assumptionis B. M. V. ad Processionem', 'en': 'The Assumption of Our Lady: the procession after Terce', 'pages': [77, 81], 'items': [
  R('Finita Tertia Prior cum Cappa serica, et Diaconus cum Reliquiis, et Subdiaconus sericis induti, præcedentibus Ceroferariis et Cruciferario in Albis in Chorum veniant. Et si Dominica fuerit, Aqua more solito aspergatur, eo qui delaturus est eam in Processione, si Clericus fuerit, vel alio Fratre cui Sacrista innuerit, Aquam post Priorem deferente, si Conversus eam in Processione portare debuerit. '
    'Finita Aspersione Aqua, vel, si Aqua non fuerit aspergenda, postquam in Chorum venerint, Cantoribus incipientibus ℟. Felix., egrediatur Processio eo ordine qui in Ascensione Domini, pag. 46. notatus est, præcedente Fratre cum Aqua benedicta. Dum autem cantatur prædictum ℟., fiat prima Statio in prima parte Claustri.',
    'When Terce is finished, the prior in a silk cope, and the deacon with relics, and the subdeacon, clothed in silk, come into the choir, the candle-bearers and the cross-bearer in albs going before. And if it is a Sunday, water is sprinkled in the usual way, he who is to carry it in the procession bearing the water behind the prior, if he is a cleric, or another friar to whom the sacristan has signed, if a lay brother is to carry it in the procession. '
    'When the sprinkling of water is finished, or, if water is not to be sprinkled, when they have come into the choir, the cantors beginning the ℟. Felix, the procession goes out in the order noted on the Ascension of the Lord, p. 46 (above), a friar going before with holy water. While the said ℟. is sung, the first station is made in the first side of the cloister.'),
  HH('Ad primam Stationem in prima parte Claustri', 'At the first station, in the first side of the cloister (pp. 77-78)'),
  *C('ass_felix', '℟.', '1', 'For thou art happy, O holy Virgin Mary, and most worthy of all praise, * For from thee hath risen the Sun of justice, Christ our God. ℣. Pray for the people, plead for the clergy, intercede for all devout women: let all feel thy help, whosoever keep thy Assumption. * For.', '℟.'),
  R('Responsorium ij. toni iv.', 'The second responsory, mode 4 (pp. 78-79)'),
  *C('ass_sicut', '℟.', '4', 'I was exalted like a cedar in Libanus, and as a cypress tree on mount Sion: as choice myrrh * I yielded a pleasant odour. ℣. As cinnamon and aromatical balm. * I yielded.', '℟.'),
  R('Responsorium iij. toni iv.', 'The third responsory, mode 4 (p. 79)'),
  *C('ass_quae', '℟.', '4', 'Who is she that went forth as the sun, and beautiful as Jerusalem? The daughters of Sion saw her, and declared her blessed: * And the queens praised her. ℣. And about her it was as the flower of roses in the spring of the year, and lilies of the valleys. * And the queens.', '℟.'),
  HH('Ad introitum Ecclesiæ', 'At the entrance of the church (p. 80)'),
  R('Finita resumptione Et regínæ. post ℣. tertii ℟., inchoetur ad introitum Ecclesiæ Antiphona Ibo mihi. ℣. Pulchræ., et Conventu ipsam prosequente, Processio Chorum ingrediatur. Versus Antiphonæ in medio Chori cantetur a duobus.',
    'When the repetition Et reginæ after the ℣. of the third ℟. is finished, the antiphon Ibo mihi, with the ℣. Pulchræ, is begun at the entrance of the church, and, the community continuing it, the procession enters the choir. The verse of the antiphon is sung by two in the middle of the choir.'),
  R('Cum autem Conventus Chorum intrat, ceteris euntibus ad sedes suas, qui Aquam benedictam portavit, in Sacristiam vadat. Prior vero et Ministri se ordinent sicut ad Aspersionem Aquæ consueverunt, Cruciferario tenente Crucem ante gradus Presbyterii.',
    'When the community enters the choir, the others going to their places, he who carried the holy water goes into the sacristy. The prior and the ministers range themselves as they are used to do for the sprinkling of water, the cross-bearer holding the cross before the steps of the presbytery.'),
  *C('ass_ibo', 'Ant.', '7', 'I will go to the mountain of myrrh, and to the hills of Libanus, and I will speak to my spouse: Thou art all fair, O my love, and there is not a spot in thee: come from Libanus, my spouse, come from Libanus: thou shalt come, and pass over from the mountain of Sanir and Hermon, '
     '* From the dens of the lions, from the mountains of the leopards. ℣. Thy cheeks are beautiful as the turtledove’s, thy neck as jewels. * From the dens.', 'Ant.'),
  R('Finita resumptione A cubílibus. post ℣. Pulchræ., Ceroferarii, Cantore eis deferente, dicant:', 'When the repetition A cubilibus after the ℣. Pulchræ is finished, the candle-bearers, the cantor giving them the note, say: (p. 81)'),
  *T('ass_versus', 'Exaltáta es (versus)', 'Versiculus', 'p. 81 (text)', '℣. Exaltáta es sancta Dei Génitrix. ℟. Super Choros Angelórum ad cæléstia regna.', '℣. Thou art exalted, O holy Mother of God. ℟. Above the choirs of Angels unto the heavenly kingdom.'),
  R('Deinde Prior absque Dóminus vobíscum. dicat:', 'Then the prior, without Dominus vobiscum, says:'),
  *T('ass_oratio', 'Veneránda nobis (oratio)', 'Oratio', 'p. 81 (text, with its flexa after salutárem, colon after temporálem, flexa after pótuit, colon after incarnátum, flexa after sæculórum)',
     'Orémus. Veneranda nobis, Dómine, hujus diéi festívitas opem cónferat salutárem † in qua sancta Dei Génitrix mortem súbiit temporálem: nec tamen mortis néxibus déprimi pótuit † quæ Fílium tuum Dóminum nostrum de se génuit incarnátum: Qui tecum vivit et regnat per ómnia sæcula sæculórum.' + AM,
     'Let us pray. May the venerable festivity of this day, O Lord, bring us saving help, on which the holy Mother of God underwent temporal death: and yet could not be held down by the bonds of death, she who brought forth of herself Thy Son our Lord incarnate: Who liveth and reigneth with Thee, world without end.' + AM),
  R('Dum Oratio dicitur, Cruciferarius Crucem reponat in loco suo.', 'While the prayer is said, the cross-bearer puts the cross back in its place.'),
  R('Oratione finita, Prior et Ministri in Sacristiam vadant.', 'When the prayer is finished, the prior and the ministers go into the sacristy.'),
]}

BMV = {'id': 'bmv', 'la': 'In aliquibus aliis Processionibus B. M. V.', 'en': 'Other processions of Our Lady: responsories, hymns and antiphons', 'pages': [82, 89], 'items': [
  R('Responsoria, Hymni, Antiphonæ quæ sequuntur possunt in aliquibus Processionibus de B. Virgine cantari, quando visum fuerit Prælato et Cantori:',
    'The responsories, hymns and antiphons that follow may be sung in some processions of the blessed Virgin, when the prelate and the cantor think fit:'),
  R('Responsorium toni j.', 'Responsory, mode 1 (p. 82)'),
  *C('bmv_dumesset', '℟.', '1', 'While the king was at his repose: * My spikenard sent forth the odour thereof. ℣. I am beautiful and comely, O ye daughters of Jerusalem. * My spikenard.', '℟.'),
  R('Responsorium toni vj.', 'Responsory, mode 6 (pp. 82-83)'),
  *C('bmv_avemaria', '℟.', '6', 'Hail Mary, full of grace, * The Lord is with thee. ℣. Blessed art thou among women, and blessed is the fruit of thy womb. * The Lord.', '℟.'),
  R('Responsorium toni vj.', 'Responsory, mode 6 (pp. 83-84)'),
  *C('bmv_virgoparens', '℟.', '6', 'Virgin parent of Christ, who wast to bring forth God, thou didst bring Him forth; bright star of the sea, protect us, guard us. * While thou bringest forth and rejoicest, ✠ The hosts of heaven sing praises. In Paschaltide: Alleluia. '
     '℣. Intercede for us, O loving Virgin Mary. * While. Glory be to the Father, and to the Son, and to the Holy Ghost. ✠ Sing.', '℟.'),
  R('Hymnus toni j.', 'Hymn, mode 1 (p. 84; the book prints the notes over the first stanza)'),
  *C('bmv_avemaris', 'Hymn.', '1', 'Hail, star of the sea, kindly Mother of God, and ever Virgin, happy gate of heaven. 2. Taking that Ave from the mouth of Gabriel, establish us in peace, reversing the name of Eva. 3. Loose the bonds of sinners, bring forth light to the blind: drive away our ills, ask for us all good things. '
     '4. Show thyself a Mother; may He receive our prayers through thee, who, born for us, was pleased to be thine own. 5. O Virgin beyond compare, meek above all others, make us, set free from our sins, meek and chaste. 6. Grant us a pure life, prepare a safe way: that, seeing Jesus, we may ever rejoice together. '
     '7. Praise be to God the Father, glory to Christ most high, and to the Holy Ghost, to the Three one honour. Amen.'),
  R('Hymnus toni j.', 'Hymn, mode 1 (pp. 84-85; the book prints the notes over the first stanza)'),
  *C('bmv_quemterra', 'Hymn.', '1', 'Him whom earth, and sea, and sky worship, adore and proclaim, who ruleth the threefold frame of things, the cloister of Mary beareth. 2. Him whom moon and sun and all things serve through every season, the womb of a Maiden, filled with heaven’s grace, doth carry. '
     '3. Blessed the Mother, by whose gift the heavenly Maker, who holdeth the world in His hand, was enclosed within the ark of her womb. 4. Blessed by the message of heaven, fruitful by the Holy Ghost: through whose womb the Desired of the nations was brought forth. '
     '5. Mary, Mother of grace, Mother of mercy, protect us from the enemy, and receive us at the hour of death. 6. Glory be to Thee, O Lord, who wast born of the Virgin, with the Father and the Holy Ghost, for everlasting ages. Amen.'),
  R('Hymnus.', 'Hymn (p. 85; the book prints the words only. The notes are those of this hymn in the Antiphonarium O.P. of 1933, pp. 8*-9*, on the feasts of Our Lady: the same as those of the hymn before it)'),
  *C('bmv_ogloriosa', 'Hymn.', '1', 'O glorious Lady, raised high above the stars, Him who in His providence created thee thou didst nourish at thy sacred breast. 2. What sorrowful Eve took away, thou givest back through thy kindly offspring; that mourners may enter heaven as stars, thou art become the window of heaven. '
     '3. Thou art the door of the high King, and the shining gate of light: ye nations redeemed, give praise for the life given through the Virgin. 4. Mary, Mother of grace, Mother of mercy, do thou protect us from the enemy, and receive us at the hour of death. 5. Glory be to Thee, O Lord, who wast born of the Virgin, with the Father and the Holy Spirit, for everlasting ages. Amen.',
     la='O gloriosa Dómina, Excélsa supra sídera, Qui te creávit próvide Lactásti sacro úbere. 2. Quod Eva tristis ábstulit, Tu reddis almo gérmine; Intrent ut astra flébiles, Cæli fenéstra facta es. 3. Tu Regis alti jánua, Et porta lucis fúlgida: Vitam datam per Vírginem, Gentes redémptæ, pláudite. 4. María, Mater grátiæ, Mater misericórdiæ, Tu nos ab hoste prótege, Et hora mortis súscipe. 5. Glória tibi, Dómine, Qui natus es de Vírgine, Cum Patre et Sancto Spíritu, In sempitérna sǽcula. Amen.'),
  R('Antiphona toni vij.', 'Antiphon, mode 7 (p. 85)'),
  *C('bmv_subtuum', 'Ant.', '7', 'We fly to thy protection, O holy Mother of God: despise not our petitions in our necessities: but deliver us always from all dangers, O blessed Virgin.', 'Ant.'),
  R('Antiphona toni v.', 'Antiphon, mode 5 (p. 86)'),
  *C('bmv_alma', 'Ant.', '5', 'Kindly Mother of the Redeemer, who remainest the open gate of heaven, and star of the sea, help thy fallen people who strive to rise again: Thou who, while nature marvelled, didst bring forth thy holy Creator, Virgin before and after, receiving that Ave from the mouth of Gabriel, have mercy on sinners.', 'Ant.'),
  R('Antiphona toni vij.', 'Antiphon, mode 7 (pp. 86-87)'),
  *C('bmv_avestella', 'Ant.', '7', 'Hail, morning star, medicine of sinners, princess and queen of the world: Virgin alone worthy to be so called, against the darts of the enemy set up the shield of salvation, the title of thy power. O chosen bride of God, be thou to us the straight way to eternal joys.', 'Ant.'),
  R('Antiphona toni j.', 'Antiphon, mode 1 (p. 87)'),
  *C('bmv_recordare', 'Ant.', '1', 'Remember, O Virgin Mother, when thou shalt stand in the sight of God, to speak good things for us, and to turn away His indignation from us. In Paschaltide: Alleluia.', 'Ant.'),
  ('note', 'In the Alleluia of Paschaltide one note on -le- has not printed in the edition of 1913 (p. 87; only its stroke is there); it is given from that of 1930 (p. 88).'),
  R('Antiphona toni v.', 'Antiphon, mode 5 (p. 88)'),
  *C('bmv_speciosa', 'Ant.', '5', 'The holy Mother of God is become beautiful and sweet in the delights of virginity: whom the daughters of Sion, seeing her blooming among the flowers of roses and the lilies of the valleys, declared most blessed, and the Queens praised her.', 'Ant.'),
  R('Antiphona toni vj.', 'Antiphon, mode 6 (pp. 88-89)'),
  *C('bmv_averegina', 'Ant.', '6', 'Hail, Queen of the heavens; hail, Lady of the Angels. Hail, holy root, from whom light is risen upon the world. Rejoice, O glorious one, beautiful above all. Farewell, O thou most comely, and ever prevail upon Christ for us by thy prayers. In Paschaltide: Alleluia.', 'Ant.'),
]}

NEW = [GENERE, ASPERSIO, RESURRECTIO, DOMINICI, ASSUMPTIO, BMV]
def finish(sections):
    """the words that wait for their gabc file: stanzas of a long hymn in groups, and the Vidi aquam with its days"""
    for s in sections:
        out = []
        for i in s['items']:
            if i[0] == 'stanzas':
                _, key, first, en = i
                st = re.split(r' (?=\d+\. )', '1. ' + words(key))
                for k, f in enumerate(first):
                    out.append(('txt', ' '.join(st[f - 1:(first[k + 1] - 1 if k + 1 < len(first) else None)]), en[k]))
            elif i[0] == 'txt' and '@vidi' in i[1]:
                w = words('asp_vidi').split(' ℣. ')
                out.append(('txt', 'Ant. ' + w[0] + ' (In die Paschæ.) ℣. ' + w[1] + ' (In aliis Dominicis usque ad Pentecosten.) ℣. ' + w[2] + ' (In die Pentecostes.) ℣. ' + w[3], i[2]))
            else: out.append(i)
        s['items'] = out
    return sections

def defuncti(sec):
    """the notes for the procession of All Souls, put before the words that stand in proc_data.py"""
    CH = [('℟. j. ', 'ani_credo', '8'), ('℟. ij. ', 'ani_quilazarum', '4'), ('℟. iij. ', 'ani_quando', '8'), ('℟. iv. ', 'ani_heu', '2'), ('℟. v. ', 'ani_nerecorderis', '6'),
          ('℟. vj. ', 'ani_secundum', '8'), ('℟. vij. ', 'ani_peccantem', '1'), ('℟. viij. ', 'ani_memento', '1'), ('℟. Líbera me Dómine', 'ani_libera', '2')]
    out = []; st = 0; ev = 0
    for i in sec['items']:
        la = i[1]
        if i[0] == 'note':
            i = ('note', 'The notes of the responsories are those of the Office of the Dead (Processionarium, pp. 245-262) and of the Libera me (pp. 285-288). The stations follow the Processionarium, pp. 292-300; the Cæremoniale O.P. 1869 gives the same rite (nn. 1689-1693). '
                 'The book prints no notes for the Gospels, the prayers and the versicles In memoria æterna and Ne tradas: they are set here to its own tones (pp. 395-396, 407-408, 424-426).')
        if i[0] == 'txt':
            for pre, key, mode in CH:
                if la.startswith(pre): out.append(('gabc', key, '℟.', mode))
            if 'Sequéntia sancti Evangélii' in la:
                ev += 1; k = 'ani_ev%d' % ev; m = re.search(r'secúndum (\S+)\. Cap', la)
                TONES[k] = ('Evangelium ad Stationem %d' % ev, 'Evangelium', 'pp. 293-300 (text)', 'EV ' + m[1] + ' | ' + la.split('Glória tibi Dómine. ')[1])
                out.append(('gabc', k, '', ''))
            elif la.startswith('Orémus. '):
                st += 1; k = 'ani_or%d' % st
                TONES[k] = ('Oratio ad Stationem %d' % st, 'Oratio', 'pp. 294-300 (text)', la)
                out.append(('gabc', k, '', ''))
            elif la.startswith('℣. A porta'): out.append(('gabc', 'ani_aporta', '', ''))
            elif la.startswith('℣. In memória'): TONES['ani_memoria'] = ('In memória ætérna (versus)', 'Versiculus', 'pp. 295-299 (text)', la); out.append(('gabc', 'ani_memoria', '', ''))
            elif la.startswith('℣. Ne tradas'): TONES['ani_netradas'] = ('Ne tradas béstiis (versus)', 'Versiculus', 'pp. 295-298 (text)', la); out.append(('gabc', 'ani_netradas', '', ''))
            elif la.startswith('Kýrie eléison. Christe'): out.append(('gabc', 'ani_kyrie', '', ''))
            elif la.startswith('Pater noster.'): out.append(('gabc', 'ani_pater', '', ''))
            elif la.startswith('℣. Et ne nos'):
                TONES['ani_dominus'] = ('Dóminus vobíscum (ad orationes)', 'Versiculus', 'p. 289 (text)', '℣. Dóminus vobíscum. ℟. Et cum spíritu tuo.')
                out += [('gabc', 'ani_etne', '', ''), ('gabc', 'ani_aporta', '', ''), ('gabc', 'ani_dominus', '', '')]
            elif la.startswith('Fidélium Deus'): TONES['ani_fidelium'] = ('Fidélium Deus (oratio prima)', 'Oratio', 'p. 289 (text, with its flexa after optavérunt, colon after consequántur)', 'Orémus. ' + la); out.append(('gabc', 'ani_fidelium', '', ''))
            elif la.startswith('Deus, cujus miseratióne'): TONES['ani_cujus'] = ('Deus, cujus miseratióne (oratio altera)', 'Oratio', 'p. 290 (text)', la.replace(' † ℟. Amen.', ' ℟. Amen.')); out.append(('gabc', 'ani_cujus', '', ''))
            elif la.startswith('Requiéscant'): out.append(('gabc', 'ani_requiescant', '', ''))
        if i[0] == 'rub' and la.startswith('Responso Amen.'):
            out.append(R('Responso Amen., Sacerdos et Ministri in Sacristiam vadant. Tunc, si Statio ista facta non fuerit in Choro, Conventu accedente ad Chorum, Cantor incipiat Ps. De profúndis., pag. 236., hoc modo:',
              'When Amen has been answered, the priest and the ministers go into the sacristy. Then, if this station was not made in the choir, as the community goes to the choir the cantor begins the psalm De profundis, p. 236, in this way: (Processionarium, pp. 291-292.)'))
            out += [('gabc', 'ani_deprofundis', 'Ps.', ''), ('txt', 'De profúndis clamávi ad te Dómine: * Dómine, exáudi vocem meam.', 'Out of the depths I have cried to Thee, O Lord: * Lord, hear my voice.')]
            out.append(R('Et Fratres ipsum prosequantur, terminando eum per Réquiem. Quod si multum distantes fuerint a Choro, loco Psalmi De profúndis. Cantor incipiat Psalmum Miserére mei Deus., pag. 264., eodem modo.',
              'And the friars continue it, ending it with Requiem. But if they are very far from the choir, instead of the psalm De profundis the cantor begins the psalm Miserere mei Deus, p. 264, in the same way. (Processionarium, p. 292.)'))
            continue
        out.append(i)
    sec['items'] = out
