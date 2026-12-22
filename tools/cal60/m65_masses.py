#!/usr/bin/env python3
"""The Masses of the 1960 calendar that the Missale O.P. of 1939 does not have, from the Missale Ordinis Prædicatorum of 1965
(M65, the Missal of the 1960 calendar; Joseph, RULINGS.md 3 Dec. 2026 17:07: the 1960 books give "texts the 1939 Missal lacks
(feasts and Masses added after 1939)"). Read on the page images, 22 Dec. 2026 (pdf pages of 1965_Missale_OP.pdf, Joseph's Drive):
  EpiDom1   Missa Dominicæ I post Epiphaniam, pp. 27-28 (pdf 46-47): "Hæc Missa dicenda est diebus ferialibus hebdomadæ sequentis"
  PentDom1  Missa Dominicæ I post Pentecosten, pp. 199-200 (pdf 134-135): the same rubric
  S0428_2   S. Pauli a Cruce, 28 April, III classis, pp. 420-422 (pdf 257-258); the 1939 Missal has only his Memoria (pp. 420-421),
            whose three prayers (data/memoriae.js) are kept as the 1939 Missal prints them
The chants: the Offertories and the Communion that the Graduale O.P. 1950 has with the same words are sung to it (6611 p. 125,
5467 p. 118, 6592 p. 100; Alleluias 6824 p. 214, 5526 p. 240); the others are text without notes, as for St Joseph the Worker and
St Pius X ("texts only (no Roman melodies) until a Dominican source is found", Joseph, 3 Dec. 2026).
Idempotent: writes data/masses.js, data/orations.js, data/readings33.js (then run tools/speed/shard_readings.py)."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def load(f):
    s = open(os.path.join(ROOT, f), encoding='utf-8').read(); i, j = s.index('{'), s.rindex('}') + 1
    return s[:i], json.loads(s[i:j]), s[j:]
def save(f, a, o, z, sep):
    open(os.path.join(ROOT, f), 'w', encoding='utf-8').write(a + json.dumps(o, ensure_ascii=False, separators=sep) + z)
def text(pg, what, la, en):
    return {'id': None, 'm65': 'p. ' + pg, 'vtext': la, 'vnote': 'Missale O.P. (1965), p. %s: the %s, as the Missal prints it; its melody is not in the Dominican chant sources available to this site (Graduale O.P. 1928 and 1950), so the text is given without notes.' % (pg, what), 'ven': en}
def sung(i, pg, what, gp):
    return {'id': i, 'm65': 'p. ' + pg, 'note': 'Missale O.P. (1965), p. %s: the same words as the %s of the Graduale O.P. 1950, p. %s.' % (pg, what, gp)}
def put(d, key, val, after):
    """the key in its place after another (an existing one is only replaced)"""
    if key in d: d[key] = val; return d
    out = {}
    for k, v in d.items():
        out[k] = v
        if k == after: out[key] = val
    assert key in out, after
    return out
PER = 'Per Dóminum nostrum Iesum Christum Fílium tuum; qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.'
THR = 'through our Lord Jesus Christ, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, forever and ever.'
EP, GO = 'Léctio Epístolæ beáti ', 'Sequéntia sancti Evangélii secúndum Lucam.'
GOE = 'The continuation of the holy Gospel according to Luke.'

M = {}; O = {}; R = {}
# ------------------------------------------------------------------ pp. 27-28
M['EpiDom1'] = {'title': 'Missa Dominicæ I post Epiphaniam', 'en': 'Mass of the 1st Sunday after Epiphany', 'page': '27-28', 'conf': 'm65',
  'note': 'Missale O.P. (1965), pp. 27-28: "Hæc Missa dicenda est diebus ferialibus hebdomadæ sequentis"; "Diebus ferialibus non dicitur Allelúia cum versu sequenti"; "Præfatio de Epiphania, si Missa dominicæ celebratur tempore Epiphaniæ; si autem post diem 13 ianuarii, præfatio communis." The Missal of 1939 has not this Mass (its Sunday within the octave is the Holy Family).',
  'parts': {
    'in': [text('27', 'Introit', 'In excélso throno vidi sedére virum, quem adórat multitúdo Angelórum, psalléntes in unum: Ecce, cuius impérium pérmanet in ætérnum. ℣. Ps. 99 Iubiláte Deo, omnis terra: servíte Dómino in lætítia. Glória Patri.',
      'Upon a high throne I saw a man sitting, whom a multitude of Angels adore, singing psalms together: Behold him whose empire endureth for ever. ℣. Ps. 99 Sing joyfully to God, all the earth: serve ye the Lord with gladness. Glory be to the Father.')],
    'gr': [text('27', 'Responsorium (Ps. 71)', 'Benedíctus Dóminus, Deus Israël, qui facit mirabília magna solus a sǽculo. ℣. Suscípiant montes pacem pópulo tuo, et colles iustítiam.',
      'Blessed be the Lord, the God of Israel, who alone doth great wonders from the beginning. ℣. Let the mountains receive peace for thy people: and the hills justice.')],
    'al': [text('27', 'Alleluia (Ps. 99)', 'Allelúia, allelúia. ℣. Ps. 99 Iubiláte Deo, omnis terra: servíte Dómino in lætítia. Allelúia.',
      'Alleluia, alleluia. ℣. Ps. 99 Sing joyfully to God, all the earth: serve ye the Lord with gladness. Alleluia.')],
    'of': [sung(6611, '28', 'Offertory', '125')],
    'co': [text('28', 'Communion (Luc. 2)', 'Fili, quid fecísti nobis sic? ego et pater tuus doléntes quærebámus te. Et quid est quod me quærebátis? nesciebátis quia in his quæ Patris mei sunt opórtet me esse?',
      'Son, why hast thou done so to us? I and thy father have sought thee sorrowing. And how is it that you sought me? did you not know, that I must be about my Father’s business?')]},
  'extras': [], 'color': 'green', 'readings': [{'type': 'Epistle', 'ref': 'Ad Romanos 12: 1-5', 'm65': True}, {'type': 'Gospel', 'ref': 'Lucas 2: 42-52', 'm65': True}],
  'req': ['in', 'gr', 'al', 'of', 'co'], 'jgabc': None}
O['EpiDom1'] = {'src': 'Missale O.P. (1965), pp. 27-28 (read on the scan, pdf 46-47); English of the Secret and Postcommunion: St Dominic Missal (1959), the same prayers in the Mass of Sexagesima; of the Collect: AI translation',
  'or': ['Vota, quǽsumus, Dómine, supplicántis pópuli cælésti pietáte proséquere: ut et quæ agénda sunt, vídeant; et ad implénda quæ víderint, convaléscant: ' + PER,
         'Receive with heavenly kindness, we beseech You, O Lord, the prayers of Your suppliant people: that they may both see what things they ought to do, and gain strength to fulfill what they have seen: ' + THR],
  'se': ['Oblátum tibi, Dómine, sacrifícium vivíficet nos semper et múniat. ' + PER, None],
  'pc': ['Súpplices te rogámus, omnípotens Deus: ut, quos tuis réficis sacraméntis; tibi étiam plácitis móribus dignánter deservíre concédas: ' + PER, None],
  'en_src': {'or': 'ai', 'se': 'dm', 'pc': 'dm'}}
R['EpiDom1'] = [
  {'type': 'Epistle', 'ref': 'Ad Romanos 12: 1-5', 'title': EP + 'Pauli Apóstoli ad Romános.', 'title_en': 'A Lesson from the Epistle of blessed Paul the Apostle to the Romans.',
   'la': 'Fratres: Obsecro vos, per misericórdiam Dei, ut exhibeátis córpora vestra hóstiam vivéntem, sanctam, Deo placéntem, rationábile obséquium vestrum. Et nolíte conformári huic sǽculo, sed reformámini in novitáte sensus vestri, ut probétis quæ sit volúntas Dei bona et benéplacens et perfécta. Dico enim per grátiam, quæ data est mihi, ómnibus qui sunt inter vos: Non plus sápere, quam opórtet sápere, sed sápere ad sobrietátem: et unicuíque sicut Deus divísit mensúram fídei. Sicut enim in uno córpore multa membra habémus, ómnia autem membra non eúndem actum habent: ita multi unum corpus sumus in Christo, sínguli autem alter alteríus membra: In Christo Iesu Dómino nostro.',
   'en': 'Brethren: I beseech you, by the mercy of God, that you present your bodies a living sacrifice, holy, pleasing unto God, your reasonable service. And be not conformed to this world; but be reformed in the newness of your mind, that you may prove what is the good, and the acceptable, and the perfect will of God. For I say, by the grace that is given me, to all that are among you, not to be more wise than it behoveth to be wise, but to be wise unto sobriety, and according as God hath divided to every one the measure of faith. For as in one body we have many members, but all the members have not the same office: So we being many, are one body in Christ, and every one members one of another: In Christ Jesus our Lord.',
   'src': 'Missale O.P. (1965), p. 27 (read on the scan, pdf 46)'},
  {'type': 'Gospel', 'ref': 'Lucas 2: 42-52', 'title': GO, 'title_en': GOE,
   'la': 'Cum factus esset Iesus annórum duódecim, ascendéntibus illis Ierosólymam secúndum consuetúdinem diéi festi, consummatísque diébus, cum redírent, remánsit puer Iesus in Ierúsalem, et non cognovérunt paréntes eius. Existimántes autem illum esse in comitátu, venérunt iter diéi, et requirébant eum inter cognátos et notos. Et non inveniéntes, regréssi sunt in Ierúsalem, requiréntes eum. Et factum est, post tríduum invenérunt illum in templo sedéntem in médio doctórum, audiéntem illos et interrogántem eos. Stupébant autem omnes, qui eum audiébant, super prudéntia et respónsis eius. Et vidéntes admiráti sunt. Et dixit mater eius ad illum: Fili, quid fecísti nobis sic? ecce pater tuus et ego doléntes quærebámus te. Et ait ad illos: Quid est quod me quærebátis? nesciebátis quia in his quæ Patris mei sunt opórtet me esse? Et ipsi non intellexérunt verbum, quod locútus est ad eos. Et descéndit cum eis, et venit Názareth: et erat súbditus illis. Et mater eius conservábat ómnia verba hæc in corde suo. Et Iesus proficiébat sapiéntia et ætáte et grátia apud Deum et hómines.',
   'en': None, 'src': 'Missale O.P. (1965), pp. 27-28 (read on the scan, pdf 46-47)'}]
# ------------------------------------------------------------------ pp. 199-200
M['PentDom1'] = {'title': 'Missa Dominicæ I post Pentecosten', 'en': 'Mass of the 1st Sunday after Pentecost', 'page': '199-200', 'conf': 'm65',
  'note': 'Missale O.P. (1965), pp. 199-200: "Hæc Missa dicenda est diebus ferialibus hebdomadæ sequentis"; "In feriis extra tempus paschale, quando per hebdomadam celebratur Missa de dominica, non dicitur Allelúia, nec versus sequens, sed tantum responsorium." The Missal of 1939 has not this Mass (its Sunday is the Trinity).',
  'parts': {
    'in': [text('199', 'Introit (Ps. 12)', 'Dómine, in tua misericórdia sperávi: exsultávit cor meum in salutári tuo: cantábo Dómino, qui bona tríbuit mihi. ℣. Usquequo, Dómine, obliviscéris me in finem? úsquequo avértis fáciem tuam a me? Glória Patri.',
      'O Lord, I have trusted in thy mercy: my heart hath rejoiced in thy salvation: I will sing to the Lord, who hath given me good things. ℣. How long, O Lord, wilt thou forget me unto the end? how long dost thou turn away thy face from me? Glory be to the Father.')],
    'gr': [text('200', 'Responsorium (Ps. 40)', 'Ego dixi: Dómine, miserére mei: sana ánimam meam, quóniam peccávi tibi. ℣. Beátus qui intélligit super egénum et páuperem: in die mala liberábit eum Dóminus.',
      'I said: O Lord, be thou merciful to me: heal my soul, for I have sinned against thee. ℣. Blessed is he that understandeth concerning the needy and the poor: the Lord will deliver him in the evil day.')],
    'al': [text('200', 'Alleluia (Ps. 5)', 'Allelúia, allelúia. ℣. Ps. 5 Verba mea áuribus pércipe, Dómine: intéllige clamórem meum. Allelúia.',
      'Alleluia, alleluia. ℣. Ps. 5 Give ear, O Lord, to my words, understand my cry. Alleluia.')],
    'of': [sung(5467, '200', 'Offertory', '118')],
    'co': [sung(6592, '200', 'Communion', '100')]},
  'extras': [], 'color': 'green', 'readings': [{'type': 'Epistle', 'ref': 'Joannis 1 4: 8-21', 'm65': True}, {'type': 'Gospel', 'ref': 'Lucas 6: 36-42', 'm65': True}],
  'req': ['in', 'gr', 'al', 'of', 'co'], 'jgabc': None}
O['PentDom1'] = {'src': 'Missale O.P. (1965), pp. 199-200 (read on the scan, pdf 134-135); English: AI translation',
  'or': ['Deus, in te sperántium fortitúdo, adésto propítius invocatiónibus nostris: et, quia sine te nihil potest mortális infírmitas, præsta auxílium grátiæ tuæ; ut in exsequéndis mandátis tuis et voluntáte tibi et actióne placeámus: ' + PER,
         'O God, the strength of all who hope in You, graciously hear our prayers; and since without You mortal weakness can do nothing, grant us the help of Your grace, that in fulfilling Your commandments we may please You both in will and in deed: ' + THR],
  'se': ['Hóstias nostras, quǽsumus, Dómine, tibi dicátas placátus assúme: et ad perpétuum nobis tríbue proveníre subsídium. ' + PER,
         'Graciously receive, we beseech You, O Lord, the offerings we have dedicated to You; and grant that they may avail us for a perpetual help: ' + THR],
  'pc': ['Tantis, Dómine, repléti munéribus: præsta, quǽsumus, ut et salutária dona capiámus; et a tua numquam laude cessémus: ' + PER,
         'Filled with such great gifts, O Lord, grant, we beseech You, that we may both receive these gifts for our salvation and never cease from Your praise: ' + THR],
  'en_src': {'or': 'ai', 'se': 'ai', 'pc': 'ai'}}
R['PentDom1'] = [
  {'type': 'Epistle', 'ref': 'Joannis 1 4: 8-21', 'title': EP + 'Ioánnis Apóstoli.', 'title_en': 'A Lesson from the Epistle of blessed John the Apostle.',
   'la': 'Caríssimi: Deus cáritas est. In hoc appáruit cáritas Dei in nobis, quóniam Fílium suum unigénitum misit Deus in mundum, ut vivámus per eum. In hoc est cáritas: non quasi nos dilexérimus Deum, sed quóniam ipse prior diléxit nos, et misit Fílium suum propitiatiónem pro peccátis nostris. Caríssimi, si sic Deus diléxit nos: et nos debémus altérutrum dilígere. Deum nemo vidit umquam. Si diligámus ínvicem, Deus in nobis manet, et cáritas eius in nobis perfécta est. In hoc cognóscimus, quóniam in eo manémus et ipse in nobis: quóniam de Spíritu suo dedit nobis. Et nos vídimus et testificámur, quóniam Pater misit Fílium suum Salvatórem mundi. Quisquis conféssus fúerit, quóniam Iesus est Fílius Dei, Deus in eo manet et ipse in Deo. Et nos cognóvimus et credídimus caritáti, quam habet Deus in nobis. Deus cáritas est: et qui manet in caritáte, in Deo manet, et Deus in eo. In hoc perfécta est cáritas Dei nobíscum, ut fidúciam habeámus in die iudícii: quia, sicut ille est, et nos sumus in hoc mundo. Timor non est in caritáte: sed perfécta cáritas foras mittit timórem, quóniam timor pœnam habet. Qui autem timet, non est perféctus in caritáte. Nos ergo diligámus Deum, quóniam Deus prior diléxit nos. Si quis díxerit, quóniam díligo Deum, et fratrem suum óderit, mendax est. Qui enim non díligit fratrem suum quem videt, Deum, quem non videt, quómodo potest dilígere? Et hoc mandátum habémus a Deo: ut, qui díligit Deum, díligat et fratrem suum.',
   'en': 'Dearly beloved: God is charity. By this hath the charity of God appeared towards us, because God hath sent his only begotten Son into the world, that we may live by him. In this is charity: not as though we had loved God, but because he hath first loved us, and sent his Son to be a propitiation for our sins. My dearest, if God hath so loved us; we also ought to love one another. No man hath seen God at any time. If we love one another, God abideth in us, and his charity is perfected in us. In this we know that we abide in him, and he in us: because he hath given us of his spirit. And we have seen, and do testify, that the Father hath sent his Son to be the Saviour of the world. Whosoever shall confess that Jesus is the Son of God, God abideth in him, and he in God. And we have known, and have believed the charity, which God hath to us. God is charity: and he that abideth in charity, abideth in God, and God in him. In this is the charity of God perfected with us, that we may have confidence in the day of judgment: because as he is, we also are in this world. Fear is not in charity: but perfect charity casteth out fear, because fear hath pain. And he that feareth, is not perfected in charity. Let us therefore love God, because God first hath loved us. If any man say, I love God, and hateth his brother; he is a liar. For he that loveth not his brother, whom he seeth, how can he love God, whom he seeth not? And this commandment we have from God, that he, who loveth God, love also his brother.',
   'src': 'Missale O.P. (1965), pp. 199-200 (read on the scan, pdf 134-135)'},
  {'type': 'Gospel', 'ref': 'Lucas 6: 36-42', 'title': GO, 'title_en': GOE,
   'la': 'In illo témpore: Dixit Iesus discípulis suis: Estóte misericórdes, sicut et Pater vester miséricors est. Nolíte iudicáre, et non iudicabímini: nolíte condemnáre, et non condemnabímini. Dimíttite, et dimittémini. Date, et dábitur vobis: mensúram bonam et confértam et coagitátam et supereffluéntem dabunt in sinum vestrum. Eádem quippe mensúra, qua mensi fuéritis, remetiétur vobis. Dicébat autem illis et similitúdinem: Numquid potest cæcus cæcum dúcere? nonne ambo in fóveam cadunt? Non est discípulus super magístrum: perféctus autem omnis erit, si sit sicut magíster eius. Quid autem vides festúcam in óculo fratris tui, trabem autem, quæ in óculo tuo est, non consíderas? Aut quómodo potes dícere fratri tuo: Frater, sine, eíciam festúcam de óculo tuo: ipse in óculo tuo trabem non videns? Hypócrita, éice primum trabem de óculo tuo: et tunc perspícies, ut edúcas festúcam de óculo fratris tui.',
   'en': 'At that time: Jesus said to his disciples: Be ye merciful, as your Father also is merciful. Judge not, and you shall not be judged. Condemn not, and you shall not be condemned. Forgive, and you shall be forgiven. Give, and it shall be given to you: good measure and pressed down and shaken together and running over shall they give into your bosom. For with the same measure that you shall mete withal, it shall be measured to you again. And he spoke also to them a similitude: Can the blind lead the blind? do they not both fall into the ditch? The disciple is not above his master: but every one shall be perfect, if he be as his master. And why seest thou the mote in thy brother’s eye: but the beam that is in thy own eye thou considerest not? Or how canst thou say to thy brother: Brother, let me pull the mote out of thy eye, when thou thyself seest not the beam in thy own eye? Hypocrite, cast first the beam out of thy own eye; and then shalt thou see clearly to take out the mote from thy brother’s eye.',
   'src': 'Missale O.P. (1965), p. 200 (read on the scan, pdf 135)'}]
# ------------------------------------------------------------------ pp. 420-422
AL1 = text('421', 'Alleluia (1 Petr. 2)', 'Allelúia, allelúia. ℣. 1 Petr. 2 Christus passus est pro nobis, vobis relínquens exémplum ut sequámini vestígia eius.',
      'Alleluia, alleluia. ℣. 1 Pet. 2 Christ suffered for us, leaving you an example that you should follow his steps.')
M['S0428_2'] = {'title': '28 Apr. — S. Pauli a Cruce, C.', 'en': 'Apr 28 — St Paul of the Cross, Confessor', 'rank': 'III', 'op': False, 'page': '420-422', 'conf': 'm65',
  'note': 'Missale O.P. (1965), pp. 420-422 (28 April, III classis): his proper Mass Christo confixus sum cruci. The Missal of 1939 has only his Memoria (pp. 420-421), with the same three prayers, given here as it prints them. The Ordos of 2025-2027 cite instead the Common Iustus ut palma (M39 p. 22*) with those prayers: the Missal\'s proper Mass is followed, as for St Pius X. The Missal prints no Responsorium: the feast always falls in Paschaltide.',
  'parts': {
    'in': [text('420', 'Introit (Gal. 2)', 'Christo confíxus sum cruci: vivo autem, iam non ego, vivit vero in me Christus: in fide vivo Fílii Dei, qui diléxit me et trádidit semetípsum pro me. T. P. Allelúia, allelúia. ℣. Ps. 40 Beátus qui intélligit super egénum et páuperem: in die mala liberábit eum Dóminus. Glória Patri.',
      'With Christ I am nailed to the cross: and I live, now not I; but Christ liveth in me: I live in the faith of the Son of God, who loved me, and delivered himself for me. T. P. Alleluia, alleluia. ℣. Ps. 40 Blessed is he that understandeth concerning the needy and the poor: the Lord will deliver him in the evil day. Glory be to the Father.')],
    'al': [AL1],
    'of': [text('421', 'Offertory (Eph. 5)', 'Ambuláte in dilectióne, sicut et Christus diléxit nos, et trádidit semetípsum pro nobis oblatiónem et hóstiam Deo in odórem suavitátis. T. P. Allelúia.',
      'Walk in love, as Christ also hath loved us, and hath delivered himself for us, an oblation and a sacrifice to God for an odour of sweetness. T. P. Alleluia.')],
    'co': [text('422', 'Communion (1 Petr. 4)', 'Communicántes Christi passiónibus gaudéte, ut in revelatióne glóriæ eius gaudeátis exsultántes. T. P. Allelúia.',
      'If you partake of the sufferings of Christ, rejoice, that when his glory shall be revealed, you may also be glad with exceeding joy. T. P. Alleluia.')]},
  'season': {'pasch': {'al': [AL1, {'id': 6824, 'm65': 'p. 421'}]}, 'asc': {'al': [{'id': 5526, 'm65': 'p. 421'}]}},
  'extras': [], 'month': 3, 'day': 28, 'introit': 'Christo confixus', 'color': 'white',
  'readings': [{'type': 'Epistle', 'ref': 'Ad Corinthios 1 1: 17-25', 'm65': True}, {'type': 'Gospel', 'ref': 'Lucas 10: 1-9', 'm65': True}],
  'req': ['in', 'al', 'of', 'co'], 'jgabc': None, 'name_en': 'St Paul of the Cross'}
R['S0428_2'] = [
  {'type': 'Epistle', 'ref': 'Ad Corinthios 1 1: 17-25', 'title': EP + 'Pauli Apóstoli ad Corínthios.', 'title_en': 'A Lesson from the Epistle of blessed Paul the Apostle to the Corinthians.',
   'la': 'Fratres: Non misit me Christus baptizáre, sed evangelizáre: non in sapiéntia verbi, ut non evacuétur crux Christi. Verbum enim crucis pereúntibus quidem stultítia est: iis autem, qui salvi fiunt, id est nobis, Dei virtus est. Scriptum est enim: Perdam sapiéntiam sapiéntium, et prudéntiam prudéntium reprobábo. Ubi sápiens? Ubi scriba? Ubi conquisítor huius sǽculi? Nonne stultam fecit Deus sapiéntiam huius mundi? Nam quia in Dei sapiéntia non cognóvit mundus per sapiéntiam Deum: plácuit Deo per stultítiam prædicatiónis salvos fácere credéntes. Quóniam et Iudǽi signa petunt, et Græci sapiéntiam quærunt: Nos autem prædicámus Christum crucifíxum: Iudǽis quidem scándalum, géntibus autem stultítiam, ipsis autem vocátis Iudǽis atque Græcis Christum Dei virtútem et Dei sapiéntiam: Quia quod stultum est Dei, sapiéntius est homínibus: et quod infírmum est Dei, fórtius est homínibus.',
   'en': 'Brethren: Christ sent me not to baptize, but to preach the gospel: not in wisdom of speech, lest the cross of Christ should be made void. For the word of the cross, to them indeed that perish, is foolishness; but to them that are saved, that is, to us, it is the power of God. For it is written: I will destroy the wisdom of the wise, and the prudence of the prudent I will reject. Where is the wise? Where is the scribe? Where is the disputer of this world? Hath not God made foolish the wisdom of this world? For seeing that in the wisdom of God the world, by wisdom, knew not God, it pleased God, by the foolishness of our preaching, to save them that believe. For both the Jews require signs, and the Greeks seek after wisdom: But we preach Christ crucified, unto the Jews indeed a stumblingblock, and unto the Gentiles foolishness: But unto them that are called, both Jews and Greeks, Christ the power of God, and the wisdom of God. For the foolishness of God is wiser than men; and the weakness of God is stronger than men.',
   'src': 'Missale O.P. (1965), p. 421 (read on the scan, pdf 257)'},
  {'type': 'Gospel', 'ref': 'Lucas 10: 1-9', 'title': GO, 'title_en': GOE,
   'la': 'In illo témpore: Designávit Dóminus et álios septuagínta duos, et misit illos binos ante fáciem suam in omnem civitátem et locum, quo erat ipse ventúrus. Et dicébat illis: Messis quidem multa, operárii autem pauci. Rogáte ergo dóminum messis, ut mittat operários in messem suam. Ite: ecce ego mitto vos sicut agnos inter lupos. Nolíte portáre sácculum, neque peram, neque calceaménta, et néminem per viam salutavéritis. In quamcúmque domum intravéritis, primum dícite: Pax huic dómui: Et si ibi fúerit fílius pacis, requiéscet super illum pax vestra: Sin autem, ad vos revertétur. In eádem autem domo manéte, edéntes et bibéntes quæ apud illos sunt: Dignus est enim operárius mercéde sua. Nolíte transíre de domo in domum. Et in quamcúmque civitátem intravéritis et suscéperint vos, manducáte quæ apponúntur vobis: Et curáte infírmos, qui in illa sunt, et dícite illis: Appropinquávit in vos regnum Dei.',
   'en': None, 'src': 'Missale O.P. (1965), p. 421 (read on the scan, pdf 257)'}]

if __name__ == '__main__':
    a, D, z = load('data/masses.js'); oa, OR, oz = load('data/orations.js'); ra, RD, rz = load('data/readings33.js'); _, MEM, _ = load('data/memoriae.js')
    # the English already on the site for the same Latin
    O['EpiDom1']['se'][1] = OR['6a']['se'][1]; O['EpiDom1']['pc'][1] = OR['6a']['pc'][1]
    R['EpiDom1'][1]['en'] = [r for r in RD['Epi1'] if r['type'] == 'Gospel'][0]['en']
    R['S0428_2'][1]['en'] = [r for r in RD['S0425'] if r['type'] == 'Gospel'][0]['en']
    p = MEM['0428|S. Pauli a Cruce Conf.']
    O['S0428_2'] = {'src': 'Missale O.P. (1939), pp. 420-421 (his Memoria; the same prayers in the Missale O.P. 1965, pp. 421-422); English: St Dominic Missal (1959)', 'or': p['or'], 'se': p['se'], 'pc': p['pc'], 'en_src': p['en_src']}
    for k, aft, afto in (('EpiDom1', 'Epi1', 'Epi1'), ('PentDom1', 'Pent1', 'Pent1'), ('S0428_2', 'S0428', 'S0428')):
        D['masses'] = put(D['masses'], k, M[k], aft); OR = put(OR, k, O[k], afto); RD = put(RD, k, R[k], aft)
    for sec, k, aft in (('tempore', 'EpiDom1', 'Epi1'), ('tempore', 'PentDom1', 'Pent1'), ('sanctorum', 'S0428_2', 'S0425')):
        it = [s for s in D['sections'] if s['id'] == sec][0]['items']
        if k not in it: it.insert(it.index(aft) + 1, k)
    save('data/masses.js', a, D, z, (',', ':')); save('data/orations.js', oa, OR, oz, (', ', ': ')); save('data/readings33.js', ra, RD, rz, (',', ':'))
    print('written:', ', '.join(M))
