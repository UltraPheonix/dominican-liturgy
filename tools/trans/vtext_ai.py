"""English (AI translation) for the propers the Mass page gives as the Missal's text, without notes (vtext, m39text in
data/masses.js): written to each as ven / m39en. Idempotent. usage: python3 tools/trans/vtext_ai.py"""
import json, re
F = 'data/masses.js'
s = open(F, encoding='utf8').read(); i = s.index('var DOMINICAN = '); head = s[:i]
D = json.loads(s[i + len('var DOMINICAN = '):].rstrip().rstrip(';'))
T = {
 "Hóstiam et oblatiónem noluísti, corpus autem aptásti mihi. ℣. Holocáustum et pro peccáto non postulásti: tunc dixi: Ecce vénio. ℣. In cápite libri scriptum est de me: Ut fáciam, Deus, voluntátem tuam.":
  "Sacrifice and oblation thou wouldst not, but a body thou hast fitted to me. ℣. Holocausts for sin did not please thee: then said I, Behold, I come. ℣. In the head of the book it is written of me, that I should do thy will, O God.",
 "Allelúia, allelúia. ℣. Beátus homo qui audit me, et qui vígilat ad fores meas quotídie, et obsérvat ad postes óstii mei. Allelúia.":
  "Alleluia, alleluia. ℣. Blessed is the man that heareth me, and that watcheth daily at my gates, and waiteth at the posts of my doors. Alleluia.",
 "Allelúia. ℣. Vita nostra est abscóndita cum Christo in Deo. Allelúia.": "Alleluia. ℣. Our life is hid with Christ in God. Alleluia.",
 "Holocáustum et pro peccáto non postulásti; tunc dixi: Ecce vénio. In cápite libri scriptum est de me ut fácerem voluntátem tuam: Deus meus, vólui et legem tuam in médio Cordis mei, allelúia.":
  "Burnt offering and sin offering thou didst not require: then said I, Behold, I come. In the head of the book it is written of me that I should do thy will: O my God, I have desired it, and thy law in the midst of my heart, alleluia.",
 "Si quis sitit, véniat ad me et bibat, allelúia, allelúia.": "If any man thirst, let him come to me and drink, alleluia, alleluia.",
 "Ipse invocábit me: Pater meus es tu: Deus meus, et suscéptor salútis meæ. ℣. Et ego primogénitum ponam illum: excélsum præ régibus terræ. ℣. Et ponam in sǽculum sǽculi semen ejus: et thronum ejus sicut dies cæli.":
  "He shall cry out to me: Thou art my Father, my God, and the support of my salvation. ℣. And I will make him my firstborn, high above the kings of the earth. ℣. And I will make his seed to endure for evermore, and his throne as the days of heaven.",
 "Allelúia. ℣. Habet in vestiménto et in fémore suo scriptum: Rex regum, et Dóminus dominántium. Allelúia.":
  "Alleluia. ℣. He hath on his garment and on his thigh written: King of kings and Lord of lords. Alleluia.",
 "Sapiéntia réddidit justis mercédem labórum suórum, et dedúxit illos in via mirábili, et fuit illis in velaménto diéi et in luce stellárum per noctem, allelúia, allelúia. ℣. Ps. 126 Nisi Dóminus ædificáverit domum, in vanum labórant qui ædíficant eam. Glória Patri.":
  "Wisdom rendered to the just the wages of their labours, and conducted them in a wonderful way, and she was to them for a covert by day and for the light of stars by night, alleluia, alleluia. ℣. Ps. 126 Unless the Lord build the house, they labour in vain that build it. Glory be to the Father.",
 "Unde huic sapiéntia hæc et virtútes? Nonne hic est fabri fílius? Nonne mater ejus dícitur María? Allelúia.":
  "How came this man by this wisdom and these miracles? Is not this the carpenter's son? Is not his mother called Mary? Alleluia.",
 "Bónitas Dómini Dei nostri sit super nos, et opus mánuum nostrárum secúnda nobis, et opus mánuum nostrárum secúnda, allelúia.":
  "Let the kindness of the Lord our God be upon us, and prosper thou the work of our hands for us; yea, prosper thou the work of our hands, alleluia.",
 "Beátus quicúmque times Dóminum, qui ámbulas in viis ejus. ℣. Labórem mánuum tuárum manducábis et bene tibi erit.":
  "Blessed art thou that fearest the Lord, that walkest in his ways. ℣. Thou shalt eat the labours of thy hands, and it shall be well with thee.",
 "Ipse habet in vestiménto et in fémore suo scriptum: Rex regum et Dóminus dominántium. ℣. Ps. 44 Regína adstat ad déxteram ejus, ornáta auro ex Ophir.":
  "He hath on his garment and on his thigh written: King of kings and Lord of lords. ℣. Ps. 44 The queen stands at his right hand, adorned with gold of Ophir.",
 "Allelúia, allelúia. ℣. Salve, Regína misericórdiæ, tu nos ab hoste prótege, et mortis hora súscipe. Allelúia.":
  "Alleluia, alleluia. ℣. Hail, Queen of mercy: protect us from the enemy, and receive us at the hour of death. Alleluia.",
 "Allelúia, allelúia. ℣. Salve, Regína misericórdiæ, tu nos ab hoste prótege, et mortis hora súscipe.":
  "Alleluia, alleluia. ℣. Hail, Queen of mercy: protect us from the enemy, and receive us at the hour of death.",
 "Regáli ex progénie María exórta refúlget: cujus précibus nos adjuvári mente et spíritu devotíssime póscimus. T. P. Allelúia.":
  "Sprung from a royal line, Mary shines forth: by her prayers we most devoutly ask to be helped in mind and spirit. In Paschaltide: Alleluia.",
 "Regína mundi digníssima, María Virgo perpétua, intercéde pro nostra pace et salúte, quæ genuísti Christum Dóminum, Salvatórem ómnium. T. P. Allelúia.":
  "Most worthy Queen of the world, Mary ever Virgin, intercede for our peace and salvation, thou who didst bear Christ the Lord, the Saviour of all. In Paschaltide: Alleluia.",
 "Extuli eléctum de pópulo, óleo sancto meo unxi eum: ut manus mea sit semper cum eo, et bráchium meum confírmet eum. ℣. Grátias Dómini in ætérnum cantábo: per omnes generatiónes annuntiábo fidelitátem tuam ore meo. Glória Patri.":
  "I have exalted one chosen out of the people; with my holy oil I have anointed him, that my hand may be ever with him and my arm may strengthen him. ℣. The mercies of the Lord I will sing for ever; to all generations I will proclaim thy faithfulness with my mouth. Glory be to the Father.",
 "Annuntiávi iustítiam in cœtu magno; ecce lábia mea non cohíbui: Dómine, tu nosti. ℣. Iustítiam tuam non abscóndi in corde meo; fidelitátem tuam et auxílium tuum narrávi.":
  "I have proclaimed justice in the great assembly; behold, I have not restrained my lips: O Lord, thou knowest. ℣. I have not hidden thy justice in my heart; I have declared thy faithfulness and thy help.",
 "Allelúia, allelúia. ℣. Ps. 22 Paras mihi mensam, inúngis óleo caput meum, calix meus ubérrimus est. Allelúia.":
  "Alleluia, alleluia. ℣. Ps. 22 Thou preparest a table before me, thou anointest my head with oil; my cup overflows. Alleluia.",
 "Allelúia, allelúia. ℣. Ps. 22 Paras mihi mensam, inúngis óleo caput meum, calix meus ubérrimus est.":
  "Alleluia, alleluia. ℣. Ps. 22 Thou preparest a table before me, thou anointest my head with oil; my cup overflows.",
 "Caro mea vere est cibus, et sanguis meus vere est potus. Qui mandúcat meam carnem et bibit meum sánguinem, in me manet et ego in illo.":
  "My flesh is meat indeed, and my blood is drink indeed. He that eateth my flesh and drinketh my blood abideth in me, and I in him.",
 "Sacerdótes eius índuam salúte, et sancti eius exsultántes exsultábunt. ℣. Illic David suscitábo cornu, parábo lucérnam uncto meo. ℣. Inimícos eius índuam confusióne, super ipsum autem fulgébit diadéma meum.":
  "I will clothe her priests with salvation, and her saints shall rejoice with exceeding great joy. ℣. There will I make the horn of David to spring forth; I have prepared a lamp for my anointed. ℣. His enemies I will clothe with confusion, but upon him shall my crown flourish.",
 "Fundaménta ejus in móntibus sanctis: díligit Dóminus portas Sion super ómnia tabernácula Jacob. ℣. Gloriósa dicta sunt de te, cívitas Dei. ℣. Homo natus est in ea: et ipse fundávit eam Altíssimus.":
  "The foundations thereof are in the holy mountains: the Lord loveth the gates of Sion above all the tabernacles of Jacob. ℣. Glorious things are said of thee, O city of God. ℣. A man is born in her, and the Highest himself hath founded her.",
 "Allelúia, allelúia. ℣. Tu glória Jerúsalem, tu lætítia Israel, tu honorificéntia pópuli nostri. Allelúia.":
  "Alleluia, alleluia. ℣. Thou art the glory of Jerusalem, thou art the joy of Israel, thou art the honour of our people. Alleluia.",
 "Allelúia. ℣. O vos omnes, qui transítis per viam, atténdite et vidéte, si est dolor sicut dolor meus. Allelúia.":
  "Alleluia. ℣. O all ye that pass by the way, attend and see if there be any sorrow like to my sorrow. Alleluia.",
 "Allelúia, allelúia. ℣. O vos omnes, qui transítis per viam, atténdite, et vidéte si est dolor sicut dolor meus. Allelúia.":
  "Alleluia, alleluia. ℣. O all ye that pass by the way, attend and see if there be any sorrow like to my sorrow. Alleluia.",
 "Angelis suis Deus mandávit de te: ut custódiant te in ómnibus viis tuis. ℣. In mánibus portábunt te: ne forte offéndas ad lápidem pedem tuum. ℣. Super áspidem, et basilíscum ambulábis: et conculcábis leónem et dracónem.":
  "God hath given his Angels charge over thee, to keep thee in all thy ways. ℣. In their hands they shall bear thee up, lest thou dash thy foot against a stone. ℣. Thou shalt walk upon the asp and the basilisk, and thou shalt trample under foot the lion and the dragon.",
 "Ecce vídimus Dóminum Jesum non habéntem spéciem, neque decórem: aspéctus ejus in eo non est: hic peccáta nostra portávit, et pro nobis ómnibus dolens: ipse autem vulnerátus est propter iniquitátes nostras, attrítus est propter scélera nostra: cujus livóre sanáti sumus. T. P. Allelúia, allelúia. ℣. Ps. 2 Astitérunt reges terræ, et príncipes convenérunt in unum advérsus Dóminum, et advérsus Christum ejus. Glória Patri.":
  "Behold, we have seen the Lord Jesus having no beauty nor comeliness; there is no sightliness in him: he hath borne our sins, and sorrowed for us all; but he was wounded for our iniquities, he was bruised for our sins, and by his bruises we are healed. In Paschaltide: Alleluia, alleluia. ℣. Ps. 2 The kings of the earth stood up, and the princes met together against the Lord and against his Christ. Glory be to the Father.",
 "Sicut ovis ad occisiónem ductus est, et dum male tractarétur, non apéruit os suum: tráditus est ad mortem, ut vivificáret pópulum suum. ℣. Ipse vulnerátus est propter iniquitátes nostras, attrítus est propter scélera nostra: et nos reputávimus eum quasi leprósum, percússum a Deo et humiliátum.":
  "He was led as a sheep to the slaughter, and while he was evil treated he opened not his mouth: he was delivered up to death, that he might give life to his people. ℣. He was wounded for our iniquities, he was bruised for our sins: and we have thought him as it were a leper, and as one struck by God and afflicted.",
}
# the Gaudeamus of the Missal with the saint's name
NAMES = {'Agathæ Vírginis et Mártyris': 'Agatha, Virgin and Martyr', 'Agnétis Vírginis': 'Agnes, Virgin', 'Mónicæ': 'Monica',
  'Maríæ Vírginis Regínæ': 'Mary the Virgin, Queen', 'Maríæ Magdalénæ': 'Mary Magdalen', 'Annæ': 'Anne', 'Marthæ Vírginis': 'Martha, Virgin',
  'Maríæ Vírginis': 'the Virgin Mary', 'Claræ Vírginis': 'Clare, Virgin', 'Joánnæ Francíscæ': 'Jane Frances', 'Rosæ Vírginis': 'Rose, Virgin',
  'Birgíttæ': 'Bridget', 'Stéphanæ Vírginis': 'Stephana, Virgin', 'Maríæ': 'Mary', 'Margarítæ Vírginis': 'Margaret, Virgin', 'Claræ': 'Clare',
  'Hosánnæ Vírginis': 'Hosanna, Virgin', 'Æmíliæ Vírginis': 'Emily, Virgin', 'Joánnæ Vírginis': 'Joan, Virgin', 'Catharínæ Vírginis': 'Catherine, Virgin',
  'Magdalénæ Vírginis': 'Magdalen, Virgin', 'Lúciæ Vírginis': 'Lucy, Virgin', 'Margarítæ': 'Margaret'}
EVT = {'passióne': 'passion', 'solemnitáte': 'solemnity', 'Visitatióne': 'Visitation', 'Assumptióne': 'Assumption'}
def gaudeamus(la):
    m = re.match(r'^Gaudeámus omnes in Dómino, diem festum celebrántes sub honóre beátæ (.*?),? de cujus (\w+) gaudent Angeli, et colláudant Fílium Dei\. (T\. P\. Allelúia, allelúia\. |Allelúia, allelúia\. )?℣\. Ps\. 44 (.*?) Glória Patri\.$', la)
    if not m or m.group(1).strip() not in NAMES or m.group(2) not in EVT: return None
    v = 'My heart overflows with a goodly theme; I address my song to the King.' if m.group(4).startswith('Effúndit') else 'My heart hath uttered a good word: I speak my works to the King.'
    al = {'T. P. Allelúia, allelúia. ': 'In Paschaltide: Alleluia, alleluia. ', 'Allelúia, allelúia. ': 'Alleluia, alleluia. '}.get(m.group(3) or '', '')
    return ('Let us all rejoice in the Lord, keeping a feast day in honour of blessed %s, at whose %s the Angels rejoice and give praise to the Son of God. %s℣. Ps. 44 %s Glory be to the Father.'
            % (NAMES[m.group(1).strip()], EVT[m.group(2)], al, v))
n = 0; miss = []
def walk(o):
    global n
    if isinstance(o, dict):
        for k, ek in (('vtext', 'ven'), ('m39text', 'm39en')):
            if k in o and not o.get(ek):
                en = T.get(o[k]) or gaudeamus(o[k])
                if en: o[ek] = en; n += 1
                else: miss.append(o[k][:70])
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(D['masses'])
open(F, 'w', encoding='utf8').write(head + 'var DOMINICAN = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('English added', n, '; without:', len(miss), miss[:5])
