# The burial of the dead: the text of both editions, line by line (read by tools/rites/build.py). 22 Dec 2026; gone through again the same day (nothing left out, nothing milder than the Latin, no judgments in the notes).
# The Latin was read on the page images. Processionarium of 1913 (single pages, pdf = page + 16): pp. 185-211 (a friar or a sister), 221-228 (those from outside, and children), 285-292 and 302-303
# (Líbera me, the exequies on the 7th and 30th day and on the anniversary), and for the psalms pp. 232-233, 264-265, 269-270. Processionarium of 1930 (double pages, pdf = (even page + 26) / 2):
# pp. 183-209, 219-227, 283-290, 300-302, and for the psalms pp. 230-232, 263-264, 268. Psalm 148 of 1930 is from the Breviary of 1924, p. 13 (pdf 91).
# The marks and keys are those explained in anointing.py. More, for this file:
#   ‹a¦b›   the words of 1913 | the words of 1930, wherever the two books differ (in the punctuation and the accents too); taken apart here, before build.py sees the line
#   {m|f}   a man | a woman; written out as {m|f|m|f}, because the books have no form for several buried together
#   ⁎       the middle of a psalm verse, and the first repeat of a responsory;  ⁎⁎ its second repeat (the books print ✠ there)
#   †       the book's flexa sign (the voice falls) inside a prayer or a verse; at the end of a verse or versicle it is set as a full stop, as on the page of the processions
#   dead    rel = a friar or a sister; ext = one from outside (Extraneus), by the form of the books for them; extf = one from outside buried as the friars are, where that is the custom; chi = a child
#   sex, dig (no | priest | bishop);  fill: the grave is not yet | is already filled in;  recv: how the body of one from outside is received;  pra: the prayer chosen at the absolution of one from outside
#   conf    a child: Psalm 137 with its prayer is said | left out;  aft: the exequies on the 7th or 30th day | an anniversary, of one | of several
#   «friars» «friar»   in a short rubric, where the book says Fratres or Frater: the sisters, the sister, when a sister is buried (dead=rel&sex=f); the friars in every other case
import re
import sick_psalms   # the fifteen Gradual Psalms, which the book only names

SW = [dict(id='dead', label='Who is buried', vals=[['rel', 'A friar or a sister'], ['ext', 'One from outside'], ['extf', 'One from outside, as the friars are'], ['chi', 'A child']], dflt='rel'),
      dict(id='sex', label='The dead person is', vals=[['m', 'a man'], ['f', 'a woman']], dflt='m'),
      dict(id='dig', label='He was', vals=[['no', 'not a priest'], ['priest', 'a priest'], ['bishop', 'a bishop']], dflt='no', m=1),
      dict(id='fill', label='The grave', vals=[['no', 'is still being filled'], ['yes', 'is already filled']], dflt='no'),
      dict(id='recv', label='The body is', vals=[['nave', 'met in procession, and set down in the church'], ['choir', 'met in procession, and carried into the choir'], ['noproc', 'received without a procession']], dflt='nave'),
      dict(id='pra', label='The prayer at the absolution', vals=[['a', 'Deus, cui ómnia vivunt'], ['b', 'Fac, quǽsumus'], ['c', 'Inclína (or that for a woman, a priest, a bishop)']], dflt='a'),
      dict(id='conf', label='Psalm 137 and its prayer', vals=[['yes', 'said'], ['no', 'left out']], dflt='yes'),
      dict(id='aft', label='The exequies are', vals=[['d', 'on the 7th or the 30th day'], ['ann', 'on the anniversary'], ['anns', 'on the anniversary of several']], dflt='d')]

PN = ('Pater noster, qui es in cælis, sanctificétur nomen tuum. Advéniat regnum tuum. Fiat volúntas tua, sicut in cælo et in terra. Panem nostrum quotidiánum da nobis hódie. Et dimítte nobis débita nostra, sicut et nos dimíttimus '
      'debitóribus nostris. Et ne nos indúcas in tentatiónem. Sed líbera nos a malo. Amen.')
PNE = ('Our Father, who art in heaven, hallowed be thy name; thy kingdom come; thy will be done on earth as it is in heaven. Give us this day our daily bread; and forgive us our trespasses, as we forgive those who trespass against us; '
       'and lead us not into temptation, but deliver us from evil. Amen.')
XT, XTE = 'Per Christum [+Dóminum nostrum].', 'Through Christ our Lord.'
SRV, SRVE = '{fámuli tui|fámulæ tuæ}', '{thy servant|thy handmaid}'
FLEXA = 'The sign † in this prayer, and in those that follow, is the book’s own: there the voice falls, when the prayer is said as at the Hours.'

# the psalms: number: [(Latin, the page of 1913, the page of 1930, English: Douay-Rheims)], one verse in each line
PSALMS = {
 117: [
  ('Confitémini Dómino quóniam bonus † ⁎ quóniam in ‹sæculum¦sǽculum› misericórdia ejus.', 198, 196, 'Give praise to the Lord, for he is good: ⁎ for his mercy endureth for ever.'),
  ('Dicat nunc ‹Israel¦Israël› quóniam bonus † ⁎ quóniam in ‹sæculum¦sǽculum› misericórdia ejus.', 198, 196, 'Let Israel now say, that he is good: ⁎ that his mercy endureth for ever.'),
  ('Dicat nunc domus Aaron: ⁎ quóniam in ‹sæculum¦sǽculum› misericórdia ejus.', 198, 196, 'Let the house of Aaron now say, ⁎ that his mercy endureth for ever.'),
  ('Dicant nunc qui timent Dóminum † ⁎ quóniam in ‹sæculum¦sǽculum› misericórdia ejus.', 198, 196, 'Let them that fear the Lord now say, ⁎ that his mercy endureth for ever.'),
  ('De tribulatióne invocávi Dóminum † ⁎ et exaudívit me in latitúdine Dóminus.', 198, 196, 'In my trouble I called upon the Lord: ⁎ and the Lord heard me, and enlarged me.'),
  ('Dóminus mihi adjútor † ⁎ non timébo quid fáciat mihi homo.', 198, 196, 'The Lord is my helper: ⁎ I will not fear what man can do unto me.'),
  ('Dóminus mihi adjútor † ⁎ et ego despíciam inimícos meos.', 198, 196, 'The Lord is my helper: ⁎ and I will look over my enemies.'),
  ('Bonum est confídere in Dómino † ⁎ quam confídere in hómine.', 198, 196, 'It is good to confide in the Lord, ⁎ rather than to have confidence in man.'),
  ('Bonum est speráre in Dómino † ⁎ quam speráre in princípibus.', 198, 196, 'It is good to trust in the Lord, ⁎ rather than to trust in princes.'),
  ('Omnes gentes circuiérunt me: ⁎ et in nómine Dómini quia ultus sum in eos.', 198, 196, 'All nations compassed me about; ⁎ and in the name of the Lord I have been revenged on them.'),
  ('Circumdántes circumdedérunt me: ⁎ et in nómine Dómini quia ultus sum in eos.', 198, 196, 'Surrounding me they compassed me about: ⁎ and in the name of the Lord I have been revenged on them.'),
  ('Circumdedérunt me sicut apes, et exarsérunt sicut ignis in spinis † ⁎ et in nómine Dómini quia ultus sum in eos.', 198, 196, 'They surrounded me like bees, and they burned like fire among thorns: ⁎ and in the name of the Lord I was revenged on them.'),
  ('Impúlsus evérsus sum ut cáderem † ⁎ et Dóminus suscépit me:', 199, 196, 'Being pushed I was overturned that I might fall: ⁎ but the Lord supported me.'),
  ('Fortitúdo mea et laus mea Dóminus † ⁎ et factus est mihi in salútem.', 199, 197, 'The Lord is my strength and my praise: ⁎ and he is become my salvation.'),
  ('Vox exsultatiónis et salútis † ⁎ in tabernáculis justórum.', 199, 197, 'The voice of rejoicing and of salvation ⁎ is in the tabernacles of the just.'),
  ('Déxtera Dómini fecit virtútem; déxtera Dómini exaltávit me: ⁎ déxtera Dómini fecit virtútem.', 199, 197, 'The right hand of the Lord hath wrought strength: the right hand of the Lord hath exalted me: ⁎ the right hand of the Lord hath wrought strength.'),
  ('Non móriar, sed vivam † ⁎ et narrábo ópera Dómini.', 199, 197, 'I shall not die, but live: ⁎ and shall declare the works of the Lord.'),
  ('Castígans castigávit me Dóminus † ⁎ et morti non trádidit me:', 199, 197, 'The Lord chastising hath chastised me: ⁎ but he hath not delivered me over to death.'),
  ('Aperíte mihi portas justítiæ; ingréssus in eas, confitébor Dómino † ⁎ hæc porta Dómini, justi intrábunt in eam.', 199, 197, 'Open ye to me the gates of justice: I will go in to them, and give praise to the Lord. ⁎ This is the gate of the Lord, the just shall enter into it.'),
  ('Confitébor tibi quóniam exaudísti me: ⁎ et factus es mihi in salútem.', 199, 197, 'I will give glory to thee because thou hast heard me: ⁎ and art become my salvation.'),
  ('Lápidem, quem reprobavérunt ædificántes † ⁎ hic factus est in caput ánguli.', 199, 197, 'The stone which the builders rejected; ⁎ the same is become the head of the corner.'),
  ('A Dómino factum est istud † ⁎ et est mirábile in óculis nostris.', 199, 197, 'This is the Lord’s doing: ⁎ and it is wonderful in our eyes.'),
  ('Hæc est dies, quam fecit Dóminus † ⁎ exsultémus, et lætémur in ea.', 199, 197, 'This is the day which the Lord hath made: ⁎ let us be glad and rejoice therein.'),
  ('O Dómine, salvum me fac; o Dómine, bene prosperáre † ⁎ benedíctus qui venit in nómine Dómini.', 199, 197, 'O Lord, save me: O Lord, give good success: ⁎ Blessed be he that cometh in the name of the Lord.'),
  ('Benedíximus vobis de domo Dómini † ⁎ Deus Dóminus, et illúxit nobis.', 199, 197, 'We have blessed you out of the house of the Lord: ⁎ The Lord is God, and he hath shone upon us.'),
  ('Constitúite diem solémnem in condénsis † ⁎ usque ad cornu altáris.', 199, 197, 'Appoint a solemn day, with shady boughs, ⁎ even to the horn of the altar.'),
  ('Deus meus es tu, et confitébor tibi † ⁎ Deus meus es tu,‹ et¦› exaltábo te:', 199, 197, 'Thou art my God, and I will praise thee: ⁎ thou art my God, and I will exalt thee.'),
  ('Confitébor tibi, quóniam exaudísti me‹:¦;› ⁎ et factus es mihi in salútem.', 199, 197, 'I will praise thee, because thou hast heard me, ⁎ and art become my salvation.'),
  ('Confitémini Dómino quóniam bonus † ⁎ quóniam in ‹sæculum¦sǽculum› misericórdia ejus.', 199, 197, 'O praise ye the Lord, for he is good: ⁎ for his mercy endureth for ever.'),
  ('Réquiem ætérnam dona eis‹¦,› Dómine † ⁎ et lux perpétua lúceat eis.', 199, 197, 'Eternal rest give to them, O Lord: ⁎ and let perpetual light shine upon them.')],
 41: [
  ('Quemádmodum desíderat cervus ad fontes aquárum: ⁎ ita desíderat ánima mea ad te, Deus.', 200, 198, 'As the hart panteth after the fountains of water; ⁎ so my soul panteth after thee, O God.'),
  ('Sitívit ánima mea ad Deum fortem vivum: ⁎ quando véniam et apparébo ante fáciem Dei?', 200, 198, 'My soul hath thirsted after the strong living God; ⁎ when shall I come and appear before the face of God?'),
  ('Fuérunt mihi lácrimæ meæ panes die ac nocte: ⁎ dum dícitur mihi quotídie: Ubi est Deus tuus?', 200, 198, 'My tears have been my bread day and night, ⁎ whilst it is said to me daily: Where is thy God?'),
  ('Hæc recordátus sum, et effúdi in me ánimam meam: ⁎ quóniam transíbo in locum tabernáculi admirábilis, usque ad domum Dei:', (200, 201), 198, 'These things I remembered, and poured out my soul in me: ⁎ for I shall go over into the place of the wonderful tabernacle, even to the house of God:'),
  ('In voce exsultatiónis et confessiónis: ⁎ sonus epulántis.', 201, 199, 'With the voice of joy and praise; ⁎ the noise of one feasting.'),
  ('Quare tristis es, ánima mea? ⁎ et quare contúrbas me?', 201, 199, 'Why art thou sad, O my soul? ⁎ and why dost thou trouble me?'),
  ('Spera in Deo, quóniam adhuc confitébor illi: ⁎ salutáre vultus mei, et Deus meus.', 201, 199, 'Hope in God, for I will still give praise to him: ⁎ the salvation of my countenance, and my God.'),
  ('Ad meípsum ánima mea conturbáta est: ⁎ proptérea memor ero tui de terra Jordánis, et Hermóniim a monte módico.', 201, 199, 'My soul is troubled within myself: ⁎ therefore will I remember thee from the land of Jordan and Hermoniim, from the little hill.'),
  ('‹Abyssus abyssum¦Abýssus abýssum› ínvocat, ⁎ in voce cataractárum tuárum.', 201, 199, 'Deep calleth on deep, ⁎ at the noise of thy flood-gates.'),
  ('Omnia excélsa tua, et fluctus tui ⁎ super me transiérunt.', 201, 199, 'All thy heights and thy billows ⁎ have passed over me.'),
  ('In die mandávit Dóminus misericórdiam suam, ⁎ et nocte cánticum ejus.', 201, 199, 'In the daytime the Lord hath commanded his mercy; ⁎ and a canticle to him in the night.'),
  ('Apud me orátio Deo vitæ meæ; ⁎ dicam Deo: Suscéptor meus es‹,¦.›', 201, 199, 'With me is prayer to the God of my life. ⁎ I will say to God: Thou art my support.'),
  ('Quare oblítus es mei? ⁎ et quare contristátus incédo, dum afflígit me inimícus?', 201, 199, 'Why hast thou forgotten me? ⁎ and why go I mourning, whilst my enemy afflicteth me?'),
  ('Dum confringúntur ossa mea, ⁎ exprobravérunt mihi qui tríbulant me inimíci mei;', 201, 199, 'Whilst my bones are broken, ⁎ my enemies who trouble me have reproached me;'),
  ('Dum dicunt mihi per síngulos dies: Ubi est Deus tuus? ⁎ quare tristis es, ánima mea? et quare contúrbas me?', 201, 199, 'Whilst they say to me day by day: Where is thy God? ⁎ Why art thou cast down, O my soul? and why dost thou disquiet me?'),
  ('Spera in Deo, quóniam adhuc confitébor illi: ⁎ salutáre vultus mei, et Deus meus.', 201, 199, 'Hope thou in God, for I will still give praise to him: ⁎ the salvation of my countenance, and my God.'),
  ('Réquiem ætérnam dona eis[+‹¦,› Dómine: ⁎ et lux perpétua lúceat eis].', 201, 199, 'Eternal rest give to them, O Lord: ⁎ and let perpetual light shine upon them.')],
 131: [
  ('Meménto, Dómine, David, ⁎ et omnis mansuetúdinis ejus:', 202, 200, 'Lord, remember David, ⁎ and all his meekness.'),
  ('Sicut jurávit Dómino, ⁎ votum vovit Deo Jacob:', 202, 200, 'How he swore to the Lord, ⁎ he vowed a vow to the God of Jacob:'),
  ('Si introíero in tabernáculum domus meæ, ⁎ si ascéndero in lectum strati mei:', 202, 200, 'If I shall enter into the tabernacle of my house: ⁎ if I shall go up into the bed wherein I lie:'),
  ('Si dédero somnum óculis meis, ⁎ et pálpebris meis dormitatiónem‹,¦:›', 202, 200, 'If I shall give sleep to my eyes, ⁎ or slumber to my eyelids,'),
  ('Et réquiem tempóribus meis: donec invéniam locum Dómino, ⁎ tabernáculum Deo Jacob.', 202, 200, 'Or rest to my temples: until I find out a place for the Lord, ⁎ a tabernacle for the God of Jacob.'),
  ('Ecce audívimus eam in Ephrata: ⁎ invénimus eam in campis silvæ.', 202, 200, 'Behold we have heard of it in Ephrata: ⁎ we have found it in the fields of the wood.'),
  ('Introíbimus in tabernáculum ejus: ⁎ adorábimus in loco ubi stetérunt pedes ejus.', 202, 200, 'We will go into his tabernacle: ⁎ we will adore in the place where his feet stood.'),
  ('Surge, Dómine, in réquiem tuam, ⁎ tu et arca sanctificatiónis tuæ.', 202, 200, 'Arise, O Lord, into thy resting place: ⁎ thou and the ark, which thou hast sanctified.'),
  ('Sacerdótes tui induántur justítiam: ⁎ et sancti tui exsúltent.', 202, 200, 'Let thy priests be clothed with justice: ⁎ and let thy saints rejoice.'),
  ('Propter David servum tuum, ⁎ non avértas fáciem Christi tui.', 203, 200, 'For thy servant David’s sake, ⁎ turn not away the face of thy anointed.'),
  ('Jurávit Dóminus David veritátem, et non frustrábitur eam: ⁎ ‹De¦de› fructu ventris tui ponam super sedem tuam.', 203, 201, 'The Lord hath sworn truth to David, and he will not make it void: ⁎ of the fruit of thy womb I will set upon thy throne.'),
  ('Si custodíerint fílii tui testaméntum meum, ⁎ et testimónia mea hæc, quæ docébo eos‹;¦:›', 203, 201, 'If thy children will keep my covenant, ⁎ and these my testimonies which I shall teach them:'),
  ('Et fílii eórum usque in ‹sæculum¦sǽculum›, ⁎ sedébunt super sedem tuam.', 203, 201, 'Their children also for evermore ⁎ shall sit upon thy throne.'),
  ('Quóniam elégit Dóminus Sion: ⁎ elégit eam in habitatiónem sibi.', 203, 201, 'For the Lord hath chosen Sion: ⁎ he hath chosen it for his dwelling.'),
  ('Hæc réquies mea in ‹sæculum sæculi¦sǽculum sǽculi›: ⁎ hic habitábo quóniam elégi eam.', 203, 201, 'This is my rest for ever and ever: ⁎ here will I dwell, for I have chosen it.'),
  ('Víduam ejus benedícens benedícam: ⁎ páuperes ejus saturábo pánibus.', 203, 201, 'Blessing I will bless her widow: ⁎ I will satisfy her poor with bread.'),
  ('Sacerdótes ejus índuam salutári: ⁎ et sancti ejus exsultatióne exsultábunt.', 203, 201, 'I will clothe her priests with salvation: ⁎ and her saints shall rejoice with exceeding great joy.'),
  ('Illuc prodúcam cornu David, ⁎ parávi lucérnam Christo meo.', 203, 201, 'There will I bring forth a horn to David: ⁎ I have prepared a lamp for my anointed.'),
  ('Inimícos ejus índuam confusióne: ⁎ super ipsum autem efflorébit sanctificátio mea.', 203, 201, 'His enemies I will clothe with confusion: ⁎ but upon him shall my sanctification flourish.'),
  ('Réquiem ætérnam dona eis[+‹¦,› Dómine: ⁎ et lux perpétua lúceat eis].', 203, 201, 'Eternal rest give to them, O Lord: ⁎ and let perpetual light shine upon them.')],
 138: [
  ('Dómine, probásti me et cognovísti me: ⁎ tu cognovísti sessiónem meam et resurrectiónem meam.', 204, 202, 'Lord, thou hast proved me, and known me: ⁎ thou hast known my sitting down, and my rising up.'),
  ('Intellexísti cogitatiónes meas de longe‹:¦;› ⁎ sémitam meam et funículum meum investigásti.', 204, 202, 'Thou hast understood my thoughts afar off: ⁎ my path and my life thou hast searched out.'),
  ('Et omnes vias meas prævidísti: ⁎ quia non est sermo in lingua mea.', 204, 202, 'And thou hast foreseen all my ways: ⁎ for there is no speech on my tongue.'),
  ('Ecce, Dómine, tu cognovísti ómnia novíssima et antíqua: ⁎ tu formásti me, et posuísti super me manum tuam.', 204, 202, 'Behold, O Lord, thou hast known all things, the last and those of old: ⁎ thou hast formed me, and hast laid thy hand upon me.'),
  ('Mirábilis facta est sciéntia tua ex me: ⁎ confortáta est, et non pótero ad eam.', 204, 202, 'Thy knowledge is become wonderful to me: ⁎ it is high, and I cannot reach to it.'),
  ('Quo ibo a spíritu tuo? ⁎ et quo a fácie tua fúgiam?', 204, 202, 'Whither shall I go from thy spirit? ⁎ or whither shall I flee from thy face?'),
  ('Si ascéndero in cælum, tu illic es: ⁎ si descéndero in inférnum, ades.', 204, 202, 'If I ascend into heaven, thou art there: ⁎ if I descend into hell, thou art present.'),
  ('Si súmpsero pennas meas dilúculo, ⁎ et habitávero in extrémis maris,', 204, 202, 'If I take my wings early in the morning, ⁎ and dwell in the uttermost parts of the sea:'),
  ('Etenim illuc manus tua dedúcet me‹:¦› ⁎ et tenébit me déxtera tua.', 204, 202, 'Even there also shall thy hand lead me: ⁎ and thy right hand shall hold me.'),
  ('Et dixi: Fórsitan ténebræ conculcábunt me: ⁎ et nox illuminátio mea in delíciis meis.', 204, 202, 'And I said: Perhaps darkness shall cover me: ⁎ and night shall be my light in my pleasures.'),
  ('Quia ténebræ non obscurabúntur a te, et nox sicut dies illuminábitur: ⁎ sicut ténebræ ejus, ita et lumen ejus.', 204, 202, 'But darkness shall not be dark to thee, and night shall be light as the day: ⁎ the darkness thereof, and the light thereof are alike to thee.'),
  ('Quia tu possedísti renes meos: ⁎ suscepísti me de útero matris meæ.', 204, 202, 'For thou hast possessed my reins: ⁎ thou hast protected me from my mother’s womb.'),
  ('Confitébor tibi, quia terribíliter magnificátus es: ⁎ mirabília ópera tua, et ánima mea cognóscit nimis.', 204, 202, 'I will praise thee, for thou art fearfully magnified: ⁎ wonderful are thy works, and my soul knoweth right well.'),
  ('Non est occultátum os meum a te, quod fecísti in occúlto: ⁎ et substántia mea in inferióribus terræ.', 205, 203, 'My bone is not hidden from thee, which thou hast made in secret: ⁎ and my substance in the lower parts of the earth.'),
  ('Imperféctum meum vidérunt óculi tui, et in libro tuo omnes scribéntur: ⁎ dies formabúntur, et nemo in eis.', 205, 203, 'Thy eyes did see my imperfect being, and in thy book all shall be written: ⁎ days shall be formed, and no one in them.'),
  ('Mihi autem nimis honorificáti sunt amíci tui, Deus‹:¦;› ⁎ nimis confortátus est principátus eórum.', 205, 203, 'But to me thy friends, O God, are made exceedingly honourable: ⁎ their principality is exceedingly strengthened.'),
  ('Dinumerábo eos, et super arénam multiplicabúntur: ⁎ exsurréxi, et adhuc sum tecum.', 205, 203, 'I will number them, and they shall be multiplied above the sand: ⁎ I rose up and am still with thee.'),
  ('Si occíderis, Deus, peccatóres: ⁎ viri sánguinum, declináte a me:', 205, 203, 'If thou wilt kill the wicked, O God: ⁎ ye men of blood, depart from me:'),
  ('Quia dícitis in cogitatióne: ⁎ Accípient in vanitáte civitátes tuas.', 205, 203, 'Because you say in thought: ⁎ They shall receive thy cities in vain.'),
  ('Nonne qui odérunt te, Dómine, óderam: ⁎ et super inimícos tuos tabescébam?', 205, 203, 'Have I not hated them, O Lord, that hated thee: ⁎ and pined away because of thy enemies?'),
  ('Perfécto ódio óderam illos: ⁎ et inimíci facti sunt mihi.', 205, 203, 'I have hated them with a perfect hatred: ⁎ and they are become enemies to me.'),
  ('Proba me, Deus, et scito cor meum: ⁎ intérroga me, et cognósce sémitas meas;', 205, 203, 'Prove me, O God, and know my heart: ⁎ examine me, and know my paths.'),
  ('Et vide si via iniquitátis in me est: ⁎ et deduc me in via ætérna.', 205, 203, 'And see if there be in me the way of iniquity: ⁎ and lead me in the eternal way.'),
  ('Réquiem ætérnam dona eis[+‹¦,› Dómine: ⁎ et lux perpétua lúceat eis].', 205, 203, 'Eternal rest give to them, O Lord: ⁎ and let perpetual light shine upon them.')],
 50: [
  ('Miserére mei Deus, ⁎ secúndum magnam misericórdiam tuam.', 209, 207, 'Have mercy on me, O God, ⁎ according to thy great mercy.'),
  ('Et secúndum multitúdinem miseratiónum tuárum, ⁎ dele iniquitátem meam.', 264, 263, 'And according to the multitude of thy tender mercies ⁎ blot out my iniquity.'),
  ('Amplius lava me ab iniquitáte mea: ⁎ et a peccáto meo munda me.', 264, 263, 'Wash me yet more from my iniquity, ⁎ and cleanse me from my sin.'),
  ('Quóniam iniquitátem meam ego cognósco: ⁎ et peccátum meum contra me est semper.', 264, 263, 'For I know my iniquity, ⁎ and my sin is always before me.'),
  ('Tibi soli peccávi, et malum coram te feci: ⁎ ut justificéris in sermónibus tuis, et vincas cum judicáris.', 264, 263, 'To thee only have I sinned, and have done evil before thee: ⁎ that thou mayst be justified in thy words, and mayst overcome when thou art judged.'),
  ('Ecce enim in iniquitátibus concéptus sum: ⁎ et in peccátis concépit me mater mea.', 264, 263, 'For behold I was conceived in iniquities; ⁎ and in sins did my mother conceive me.'),
  ('Ecce enim veritátem dilexísti: ⁎ incérta et occúlta sapiéntiæ tuæ manifestásti mihi.', 264, 263, 'For behold thou hast loved truth: ⁎ the uncertain and hidden things of thy wisdom thou hast made manifest to me.'),
  ('Aspérges me hyssópo, et mundábor: ⁎ lavábis me, et super nivem dealbábor.', 264, 263, 'Thou shalt sprinkle me with hyssop, and I shall be cleansed: ⁎ thou shalt wash me, and I shall be made whiter than snow.'),
  ('Audítui meo dabis gáudium et lætítiam: ⁎ et exsultábunt ossa humiliáta.', 264, 263, 'To my hearing thou shalt give joy and gladness: ⁎ and the bones that have been humbled shall rejoice.'),
  ('Avérte fáciem tuam a peccátis meis: ⁎ et omnes iniquitátes meas dele.', 264, 264, 'Turn away thy face from my sins, ⁎ and blot out all my iniquities.'),
  ('Cor mundum crea in me‹ Deus,¦, Deus:› ⁎ et spíritum rectum ínnova in viscéribus meis.', 264, 264, 'Create a clean heart in me, O God: ⁎ and renew a right spirit within my bowels.'),
  ('Ne projícias me a fácie tua: ⁎ et ‹Spíritum¦spíritum› sanctum tuum ne áuferas a me.', 265, 264, 'Cast me not away from thy face; ⁎ and take not thy holy spirit from me.'),
  ('Redde mihi lætítiam salutáris tui: ⁎ et spíritu principáli confírma me.', 265, 264, 'Restore unto me the joy of thy salvation, ⁎ and strengthen me with a perfect spirit.'),
  ('Docébo iníquos vias tuas: ⁎ et ímpii ad te converténtur.', 265, 264, 'I will teach the unjust thy ways: ⁎ and the wicked shall be converted to thee.'),
  ('Líbera me de sanguínibus‹¦,› Deus, Deus salútis meæ: ⁎ et exsultábit lingua mea justítiam tuam.', 265, 264, 'Deliver me from blood, O God, thou God of my salvation: ⁎ and my tongue shall extol thy justice.'),
  ('Dómine‹¦,› lábia mea apéries: ⁎ et os meum annuntiábit laudem tuam.', 265, 264, 'O Lord, thou wilt open my lips: ⁎ and my mouth shall declare thy praise.'),
  ('Quóniam si voluísses sacrifícium, dedíssem útique: ⁎ holocáustis non delectáberis.', 265, 264, 'For if thou hadst desired sacrifice, I would indeed have given it: ⁎ with burnt offerings thou wilt not be delighted.'),
  ('Sacrifícium Deo spíritus contribulátus: ⁎ cor ‹contrítum et humiliátum Deus¦contrítum, et humiliátum, Deus,› non despícies.', 265, 264, 'A sacrifice to God is an afflicted spirit: ⁎ a contrite and humbled heart, O God, thou wilt not despise.'),
  ('Benígne ‹fac Dómine¦fac, Dómine,› in bona voluntáte tua Sion: ⁎ ut ædificéntur muri Jerúsalem.', 265, 264, 'Deal favourably, O Lord, in thy good will with Sion; ⁎ that the walls of Jerusalem may be built up.'),
  ('Tunc acceptábis sacrifícium justítiæ, oblatiónes, et holocáusta: ⁎ tunc impónent super altáre tuum vítulos.', 265, 264, 'Then shalt thou accept the sacrifice of justice, oblations and whole burnt offerings: ⁎ then shall they lay calves upon thy altar.')],
 129: [
  ('De profúndis clamávi ad ‹te Dómine¦te, Dómine›: ⁎ ‹Dómine¦Dómine,› exáudi vocem meam‹.¦:›', 232, 230, 'Out of the depths I have cried to thee, O Lord: ⁎ Lord, hear my voice.'),
  ('Fiant aures tuæ intendéntes, ⁎ in vocem deprecatiónis meæ.', 232, 230, 'Let thy ears be attentive ⁎ to the voice of my supplication.'),
  ('Si iniquitátes ‹observáveris Dómine¦observáveris, Dómine›: ⁎ ‹Dómine¦Dómine,› quis sustinébit?', 232, 230, 'If thou, O Lord, wilt mark iniquities: ⁎ Lord, who shall stand it.'),
  ('Quia apud te propitiátio est: ⁎ et propter legem tuam sustínui ‹te Dómine¦te, Dómine›.', 232, 231, 'For with thee there is merciful forgiveness: ⁎ and by reason of thy law, I have waited for thee, O Lord.'),
  ('Sustínuit ánima mea in verbo ejus: ⁎ sperávit ánima mea in Dómino.', 232, 231, 'My soul hath relied on his word: ⁎ my soul hath hoped in the Lord.'),
  ('A custódia matutína usque ad noctem: ⁎ speret ‹Israel¦Israël› in Dómino.', 232, 231, 'From the morning watch even until night, ⁎ let Israel hope in the Lord.'),
  ('Quia apud Dóminum misericórdia: ⁎ et copiósa apud eum redémptio.', 232, 231, 'Because with the Lord there is mercy: ⁎ and with him plentiful redemption.'),
  ('Et ipse rédimet ‹Israel¦Israël›, ⁎ ex ómnibus iniquitátibus ejus.', 232, 231, 'And he shall redeem Israel ⁎ from all his iniquities.')],
 112: [
  ('Laudáte púeri Dóminum: ⁎ laudáte nomen Dómini.', 225, 224, 'Praise the Lord, ye children: ⁎ praise ye the name of the Lord.'),
  ('Sit nomen Dómini benedíctum, ⁎ ex hoc nunc, et usque in ‹sæculum¦sǽculum›.', 225, 224, 'Blessed be the name of the Lord, ⁎ from henceforth now and for ever.'),
  ('A solis ortu usque ad occásum, ⁎ laudábile nomen Dómini.', 225, 224, 'From the rising of the sun unto the going down of the same, ⁎ the name of the Lord is worthy of praise.'),
  ('Excélsus super omnes gentes Dóminus, ⁎ et super cælos glória ejus.', 226, 224, 'The Lord is high above all nations; ⁎ and his glory above the heavens.'),
  ('Quis sicut Dóminus Deus noster, qui in altis hábitat, ⁎ et humília réspicit in cælo et in terra?', 226, 224, 'Who is as the Lord our God, who dwelleth on high: ⁎ and looketh down on the low things in heaven and in earth?'),
  ('Súscitans a terra ínopem, ⁎ et de stércore érigens páuperem:', 226, 224, 'Raising up the needy from the earth, ⁎ and lifting up the poor out of the dunghill:'),
  ('Ut cóllocet eum cum princípibus, ⁎ cum princípibus pópuli sui.', 226, 224, 'That he may place him with princes, ⁎ with the princes of his people.'),
  ('Qui habitáre facit stérilem in domo, ⁎ matrem filiórum lætántem.', 226, 224, 'Who maketh a barren woman to dwell in a house, ⁎ the joyful mother of children.')],
 137: [
  ('Confitébor ‹tibi Dómine¦tibi, Dómine,› in toto corde meo: ⁎ quóniam audísti verba oris mei.', 232, 231, 'I will praise thee, O Lord, with my whole heart: ⁎ for thou hast heard the words of my mouth.'),
  ('In conspéctu Angelórum psallam tibi: ⁎ adorábo ad templum sanctum tuum, et confitébor nómini tuo.', 232, 231, 'I will sing praise to thee in the sight of the Angels: ⁎ I will worship towards thy holy temple, and I will give glory to thy name.'),
  ('Super misericórdia tua, et veritáte tua: ⁎ quóniam magnificásti super omne, nomen sanctum tuum.', 233, 231, 'For thy mercy, and for thy truth: ⁎ for thou hast magnified thy holy name.'),
  ('In quacúmque die invocávero te, exáudi me: ⁎ multiplicábis in ánima mea virtútem.', 233, 231, 'In what day soever I shall call upon thee, hear me: ⁎ thou shalt multiply strength in my soul.'),
  ('Confiteántur ‹tibi Dómine¦tibi, Dómine,› omnes reges terræ: ⁎ quia audiérunt ómnia verba oris tui.', 233, 231, 'May all the kings of the earth give glory to thee: ⁎ for they have heard all the words of thy mouth.'),
  ('Et cantent in viis Dómini: ⁎ quóniam magna est glória Dómini.', 233, 231, 'And let them sing in the ways of the Lord: ⁎ for great is the glory of the Lord.'),
  ('Quóniam excélsus Dóminus, et humília réspicit: ⁎ et alta a longe cognóscit.', 233, 232, 'For the Lord is high, and looketh on the low: ⁎ and the high he knoweth afar off.'),
  ('Si ambulávero in médio tribulatiónis, vivificábis me: ⁎ et super iram inimicórum meórum extendísti manum tuam, et salvum me fecit déxtera tua.', 233, 232, 'If I shall walk in the midst of tribulation, thou wilt quicken me: ⁎ and thou hast stretched forth thy hand against the wrath of my enemies: and thy right hand hath saved me.'),
  ('Dóminus retríbuet pro me: ⁎ Dómine, misericórdia tua in ‹sæculum¦sǽculum›: ópera mánuum tuárum ne despícias.', 233, 232, 'The Lord will repay for me: ⁎ thy mercy, O Lord, endureth for ever: O despise not the works of thy hands.')],
 148: [
  ('Laudáte Dóminum de cælis: ⁎ laudáte eum in excélsis.', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'Praise ye the Lord from the heavens: ⁎ praise ye him in the high places.'),
  ('Laudáte eum‹ omnes ángeli¦, omnes Angeli› ejus: ⁎ laudáte eum‹ omnes¦, omnes› virtútes ejus.', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'Praise ye him, all his angels: ⁎ praise ye him, all his hosts.'),
  ('Laudáte eum‹ sol¦, sol› et luna: ⁎ laudáte eum‹ omnes¦, omnes› stellæ et lumen.', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'Praise ye him, O sun and moon: ⁎ praise him, all ye stars and light.'),
  ('Laudáte eum‹ cæli¦, cæli› cælórum: ⁎ et aquæ omnes, quæ super cælos sunt, laudent nomen Dómini‹.¦,›', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'Praise him, ye heavens of heavens: ⁎ and let all the waters that are above the heavens, praise the name of the Lord.'),
  ('Quia ipse dixit, et facta sunt: ⁎ ipse mandávit, et creáta sunt.', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'For he spoke, and they were made: ⁎ he commanded, and they were created.'),
  ('Státuit ea in ætérnum, et in sæculum sæculi: ⁎ præcéptum pósuit, et non præteríbit.', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'He hath established them for ever, and for ages of ages: ⁎ he hath made a decree, and it shall not pass away.'),
  ('Laudáte Dóminum de terra, ⁎ dracónes‹ et¦, et› omnes abyssi.', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'Praise the Lord from the earth, ⁎ ye dragons, and all ye deeps:'),
  ('Ignis, grando, nix, glácies, spíritus procellárum: ⁎ quæ fáciunt verbum ejus:', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'Fire, hail, snow, ice, stormy winds ⁎ which fulfill his word:'),
  ('Montes, et omnes colles: ⁎ ligna fructífera, et omnes cedri‹:¦.›', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'Mountains and all hills, ⁎ fruitful trees and all cedars:'),
  ('Béstiæ, et univérsa pécora: ⁎ serpéntes, et vólucres pennátæ:', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'Beasts and all cattle: ⁎ serpents and feathered fowls:'),
  ('Reges terræ, et omnes pópuli: ⁎ príncipes, et omnes júdices terræ.', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'Kings of the earth and all people: ⁎ princes and all judges of the earth:'),
  ('Júvenes, et vírgines: senes cum junióribus laudent nomen Dómini: ⁎ quia exaltátum est nomen ejus solíus.', 269, 'Breviarium 1924, p. 13 (pdf 91)', 'Young men and maidens: let the old with the younger, praise the name of the Lord: ⁎ For his name alone is exalted.'),
  ('Conféssio ejus super ‹cælum et¦cælum, et› terram: ⁎ et exaltávit cornu pópuli sui.', 270, 'Breviarium 1924, p. 13 (pdf 91)', 'The praise of him is above heaven and earth: ⁎ and he hath exalted the horn of his people.'),
  ('Hymnus ómnibus ‹Sanctis¦sanctis› ejus: ⁎ fíliis ‹Israel¦Israël›, pópulo appropinquánti sibi.', 270, 'Breviarium 1924, p. 13 (pdf 91)', 'A hymn to all his saints: ⁎ to the children of Israel, a people approaching him.')],
 149: [
  ('Cantáte Dómino cánticum novum: ⁎ laus ejus in Ecclésia Sanctórum.', 270, None, 'Sing ye to the Lord a new canticle: ⁎ let his praise be in the church of the saints.'),
  ('Lætétur Israel in eo, qui fecit eum: ⁎ et fílii Sion exsúltent in rege suo.', 270, None, 'Let Israel rejoice in him that made him: ⁎ and let the children of Sion be joyful in their king.'),
  ('Laudent nomen ejus in choro: ⁎ in tympano, et psaltério psallant ei.', 270, None, 'Let them praise his name in choir: ⁎ let them sing to him with the timbrel and the psaltery.'),
  ('Quia beneplácitum est Dómino in pópulo suo: ⁎ et exaltábit mansuétos in salútem.', 270, None, 'For the Lord is well pleased with his people: ⁎ and he will exalt the meek unto salvation.'),
  ('Exsultábunt Sancti in glória: ⁎ lætabúntur in cubílibus suis.', 270, None, 'The saints shall rejoice in glory: ⁎ they shall be joyful in their beds.'),
  ('Exaltatiónes Dei in gútture eórum: ⁎ et gládii ancípites in mánibus eórum:', 270, None, 'The high praises of God shall be in their mouth: ⁎ and two-edged swords in their hands:'),
  ('Ad faciéndam vindíctam in natiónibus: ⁎ increpatiónes in pópulis.', 270, None, 'To execute vengeance upon the nations, ⁎ chastisements among the people:'),
  ('Ad alligándos reges eórum in compédibus: ⁎ et nóbiles eórum in mánicis férreis.', 270, None, 'To bind their kings with fetters, ⁎ and their nobles with manacles of iron.'),
  ('Ut fáciant in eis judícium conscríptum: ⁎ glória hæc est ómnibus Sanctis ejus.', 270, None, 'To execute upon them the judgment that is written: ⁎ this glory is to all his saints.')],
 150: [
  ('Laudáte Dóminum in Sanctis ejus: ⁎ laudáte eum in firmaménto virtútis ejus.', 270, 268, 'Praise ye the Lord in his holy places: ⁎ praise ye him in the firmament of his power.'),
  ('Laudáte eum in virtútibus ejus: ⁎ laudáte eum secúndum multitúdinem magnitúdinis ejus.', 270, 268, 'Praise ye him for his mighty acts: ⁎ praise ye him according to the multitude of his greatness.'),
  ('Laudáte eum in sono tubæ: ⁎ laudáte eum in psaltério et cíthara.', 270, 268, 'Praise him with sound of trumpet: ⁎ praise him with psaltery and harp.'),
  ('Laudáte eum in ‹tympano¦týmpano›, et choro: ⁎ laudáte eum in chordis, et órgano.', 270, 268, 'Praise him with timbrel and choir: ⁎ praise him with strings and organs.'),
  ('Laudáte eum in ‹cymbalis¦cýmbalis› benesonántibus: † laudáte eum in ‹cymbalis¦cýmbalis› jubilatiónis: ⁎ omnis spíritus laudet Dóminum.', 270, 268, 'Praise him on high sounding cymbals: praise him on cymbals of joy: ⁎ let every spirit praise the Lord.')]}


def edition(a):
    """the lines of 1913 (a true) or of 1930"""
    B = lambda x, y: x if a else y            # the page, or the word, of this edition
    pick = lambda s: re.sub(r'‹([^¦‹›]*)¦([^¦‹›]*)›', lambda m: m.group(1 if a else 2), s)
    fra = lambda s: re.sub(r'«friar(s?)»', r'[[dead=rel|{friar\1|sister\1}]][[dead=ext,extf,chi|friar\1]]', s)
    four = lambda s: re.sub(r'\{([^{}|]*)\|([^{}|]*)\}', r'{\1|\2|\1|\2}', fra(pick(s)))
    pdf = (lambda n: n + 16) if a else (lambda n: (n - n % 2 + 26) // 2)
    BK = 'Processionarium ' + B('1913', '1930')

    def src(p):
        if isinstance(p, str): return p
        if isinstance(p, int): return '%s, p. %d (pdf %d)' % (BK, p, pdf(p))
        x, y = pdf(p[0]), pdf(p[1])
        return '%s, pp. %d–%d (pdf %s)' % (BK, p[0], p[1], x if x == y else '%d–%d' % (x, y))
    BREV = B('Breviarium 1909, vol. 1, p. 1 (pdf 87)', 'Breviarium 1924, p. 1 (pdf 77)')

    def L(k, la, en, p, c='', **o):   # c: the case in which the line stands
        r = dict(k=k, la=four(la), en=four(en), src=src(p))
        for q, v in o.items():
            if v is None: continue
            r[q] = four(v) if q in ('sh', 'shA', 'fold') else pick(v) if q in ('note', 'fix') else v
        if c: r['if'] = c
        return r
    R = lambda la, en, p, c='', **o: L('R', la, en, p, c, **o)
    short = lambda sh, p, c='', **o: L('R', '-', '-', p, c, x='short', sh=sh, **o)
    T = lambda la, en, p, c='', **o: L('T', la, en, p, c, **o)
    am = lambda p, c='', **o: L('A', 'Amen.', 'Amen.', p, c, **o)
    head = lambda la, en, p, c='', **o: R(la, en, p, c, sh='', **o)   # a small heading of the book (Oratio, Responsorium): shown with the rubrics in full
    orat = lambda p, c='', **o: head('Oratio‹.¦›', 'Prayer‹.¦›', p, c, **o)
    orem = lambda p, c='', **o: L('O', '‹Orémus.¦Orémus›', 'Let us pray.', p, c, **o)
    dom = lambda p, c='', **o: [L('V', 'Dóminus vobíscum.', 'The Lord be with you.', p, c, **o), L('A', 'Et cum spíritu tuo.', 'And with thy spirit.', p, c, **o)]
    ne = lambda p, c='', cut=0, **o: [L('V', 'Et ne nos indúcas in tentatiónem.', 'And lead us not into temptation.', p, c, **o),
                                      L('A', 'Sed líbera [+nos a malo].' if cut else 'Sed líbera nos a malo.', 'But deliver us from evil.', p, c, **o)]
    porta = lambda p, c='', many=0, com=1, note=None, **o: [L('V', 'A porta ínferi.', 'From the gate of hell.', p, c, **o),
        L('A', ('Erue, Dómine, ' if com or not a else 'Erue Dómine ') + ('ánimas eórum.' if many else 'ánimam {ejus|ejus}.'), 'Deliver their souls, O Lord.' if many else 'Deliver {his|her} soul, O Lord.', p, c, note=note, **o)]
    rip = lambda p, c='', **o: [L('V', 'Requiéscant in pace.', 'May they rest in peace.', p, c, **o), L('A', 'Amen.', 'Amen.', p, c, **o)]
    pater = lambda c='', **o: T(PN, PNE, BREV, c, help=1, note='The Processional prints only “Pater noster”. The words are those of the Breviary.', **o)
    LHM = 'Lord, have mercy. Christ, have mercy. Lord, have mercy.'
    kyr = lambda p, c='', **o: T('‹Kyrie eléison. Christe, eléison. Kyrie eléison.¦Kýrie, eléison. Christe, eléison. Kýrie, eléison.›', LHM, p, c, **o)
    kyr2 = lambda c='', **o: T('‹Kyrie eléison. Christe eléison. Kyrie eléison.¦Kýrie, eléison. Christe, eléison. Kýrie, eléison.›', LHM, B(288, 286), c, ref=1, **o)   # (after the Líbera me)

    def psalm(n, c='', end='req', **o):
        rows = [(la, B(x, y), en) for la, x, y, en in PSALMS[n] if B(x, y)]
        out = [L('H2', 'Psalmus %d‹.¦›' % n, 'Psalm %d' % n, rows[0][1], c, **o)] + [T(la, en, p, c, ve=1, **o) for la, p, en in rows]
        if end == 'gp':
            out.append(T('Glória Patri, et Fílio, et Spirítui ‹sancto¦Sancto›. ⁎ Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.',
                         'Glory be to the Father, and to the Son, and to the Holy Ghost. ⁎ As it was in the beginning, is now, and ever shall be, world without end. Amen.', BREV, c, ve=1, help=1,
                         note='The Processional says only “terminetur per Glória Patri”. The words are those of the Breviary.', **o))
        elif end == 'req':
            out.append(T('[+Réquiem ætérnam dona eis‹¦,› Dómine: ⁎ et lux perpétua lúceat eis.]', 'Eternal rest give to them, O Lord: ⁎ and let perpetual light shine upon them.', B(230, 229), c, ve=1, **dict(o, ref=1)))
        return out

    # ---- the prayer for the dead person: a bishop or priest, another man, a woman (the books print them several times, with small differences)
    def person(p, form, c='', rub=1, **o):
        """form 1: pp. 189-190 | 187-188 and 302; 2: p. 197 | 195; 3: pp. 290-291 | 288-289, where the prayer has no ending of its own; p: the pages of the three rubrics and prayers"""
        cc = lambda q: (c + '&' if c else '') + q
        end = {1: ' ' + XT, 2: ' ' + XT, 3: ''}[form]; ende = '' if form == 3 else ' ' + XTE
        PB, MA, FE = 'dig=priest,bishop&sex=m', 'dig=no&sex=m', 'sex=f'
        note = o.pop('note', None)
        pr = {1: 'Deus, qui inter apostólicos Sacerdótes fámulum tuum [[dig=bishop|Pontificáli]] [[dig=priest|(vel Sacerdotáli)]] fecísti dignitáte vigére † præsta, ‹quæsumus¦quǽsumus›, ut eórum quoque perpétuo aggregétur consórtio: Per Christum Dóminum nostrum.',
              2: 'Deus, qui inter Apostólicos Sacerdótes fámulum tuum [[dig=priest|Sacerdotáli]] [[dig=bishop|(vel Pontificáli)]] fecísti dignitáte vigére † præsta, ‹quæsumus¦quǽsumus›, ut eórum quoque perpétuo aggregétur consórtio: ' + XT,
              3: 'Deus, qui inter apostólicos Sacerdótes, fámulum tuum [[dig=bishop|Pontificáli]] [[dig=priest|(vel Sacerdotáli)]] fecísti dignitáte vigére † præsta ‹quæsumus¦quǽsumus›, ut eórum quoque perpétuo aggregétur consórtio:'}[form]
        out = []
        own = (lambda q, z: [orem(q, z, **o)]) if form == 1 else (lambda q, z: [])   # (each of the three prayers has its own “Orémus” after its rubric)
        if rub: out.append(R({1: 'Si %s defunctus fuerit Sacerdos, vel Episcopus, dicatur hæc Oratio:' % ('Frater' if a or p[0] == 302 else 'frater'), 2: '¶ Si Episcopus vel Sacerdos fuerit, dicatur Oratio:', 3: 'Si fuerit pro Episcopo vel Sacerdote:'}[form],
                             {1: 'If the dead friar was a priest or a bishop, let this prayer be said:', 2: '¶ If he was a bishop or a priest, let this prayer be said:', 3: 'If it is for a bishop or a priest:'}[form], p[0], cc(PB), sh='', **o))
        out += own(B(189, p[1]), cc(PB))
        out.append(L('P', pr, 'O God, who among the apostolic Priests hast raised thy servant to the dignity of [[dig=bishop|a Bishop]] [[dig=priest|(or a Priest)]]: grant, we beseech thee, that he may be joined also to their company for evermore.' + ende, p[1], cc(PB),
                     note='The book prints ‹“Sacerdotáli (vel Pontificáli, si fuerit Episcopus)”.¦“Sacerdotáli vel (Pontificáli, si fuerit Episcopus)”, and “Apóstolicos” with the accent in the wrong place.›' if form == 2 else note, **o))
        if rub: out.append(R({1: 'Si alius quicumque vir fuerit:', 2: '¶ Si alius quicumque vir fuerit‹.¦›', 3: 'Si pro viro defuncto:'}[form], {1: 'If he was any other man:', 2: '¶ If he was any other man‹.¦›', 3: 'If it is for a man:'}[form], p[2], cc(MA), sh='', **o))
        if rub and form == 2: out.append(orat(p[2], cc(MA), **o))
        out += own(p[2], cc(MA))
        out.append(L('P', ('Inclína‹ ¦, ›Dómine‹ ¦, ›aurem tuam' if form == 3 else 'Inclína, Dómine, aurem tuam') + ' ad preces nostras, quibus misericórdiam tuam súpplices deprecámur: ut ánimam fámuli tui' + (' ' if form == 2 else ', ')
                     + 'quam de hoc ‹sæculo¦sǽculo› migráre jussísti, in pacis ac lucis regióne constítuas † et Sanctórum tuórum júbeas esse consórtem:' + end,
                     'Incline thine ear, O Lord, to our prayers, by which we humbly entreat thy mercy: that thou wouldst set the soul of thy servant, which thou hast bidden to depart out of this world, in the land of peace and of light, and bid it have part with thy Saints.' + ende, p[3], cc(MA), note=note, **o))
        if rub: out.append(R({1: 'Si fuerit femina:', 2: '¶ Si fuerit femina‹.¦›', 3: 'Si pro femina defuncta:'}[form], {1: 'If it was a woman:', 2: '¶ If it was a woman‹.¦›', 3: 'If it is for a woman:'}[form], p[4], cc(FE), sh='', **o))
        if rub and form == 2: out.append(orat(p[4], cc(FE), **o))
        out += own(p[4], cc(FE))
        out.append(L('P', {1: '‹Quæsumus¦Quǽsumus›, Dómine, pro tua pietáte miserére', 2: '‹Quæsumus¦Quǽsumus›, Dómine, pro tua pietáte, miserére', 3: '‹Quæsumus Dómine¦Quǽsumus, Dómine›, pro tua pietáte miserére'}[form]
                     + ' ánimæ fámulæ tuæ: et a contágiis mortalitátis exútam † in ætérnæ salvatiónis partem restítue' + (':' + end if end else '.'),
                     'We beseech thee, O Lord, according to thy loving-kindness have mercy on the soul of thy handmaid: and, now that it is freed from the defilements of our mortal life, restore it to its share in everlasting salvation.' + ende, p[5], cc(FE), note=note, **o))
        return out

    # ---- the responsory Líbera me, with its verses
    D, DE = 'Dum [+véneris judicáre ‹sæculum¦sǽculum› per ignem].', 'When thou shalt come to judge the world by fire.'
    LIBE = 'Deliver me, O Lord, from eternal death in that dreadful day: ⁎ When the heavens and the earth shall be moved: ⁎⁎ ' + DE
    QE = '⁎ When the heavens and the earth shall be moved.'
    DIESE, TREME = 'That day, a day of wrath, of calamity and misery, a great day and very bitter. ', 'I am made to tremble, and I fear, till the judgment come, and the wrath to come. '
    crux = 'The words are those that stand under the notes, ‹pp. 285–286¦pp. 283–284›. The second repeat is marked there with ✠; here it is ⁎⁎.'
    lib = lambda c='', more='', **o: T('Líbera me‹ ¦, ›Dómine‹ ¦, ›de morte ætérna in die illa treménda: ⁎ Quando cæli movéndi sunt et terra: ⁎⁎ Dum véneris judicáre ‹sæculum¦sǽculum› per ignem.', LIBE, B((285, 286), 283), c, ref=1, lab='℟.', note=crux + more, **o)
    dies = lambda c='', **o: T('Dies illa, dies iræ, calamitátis et misériæ, dies magna et amára valde. ⁎ Quando [+cæli movéndi sunt et terra].', DIESE + QE, B(286, 283), c, ref=1, lab='℣.', **o)
    resu = lambda c='', **o: R('Hæc resumptio: ⁎ ‹*Quando.*¦*Quando,*› dicitur usque ⁎⁎ ‹*Dum véneris.*¦*Dum véneris,*› exclusive, quoties erit dicenda.', 'This repeat, ⁎ *When the heavens*, is said as far as ⁎⁎ *When thou shalt come*, which is left out, as often as it is to be said.', B(286, 283), c, ref=1, sh='This repeat, ⁎ *Quando,* is said as far as ⁎⁎ *Dum véneris,* which is left out, as often as it is to be said.', **o)
    kyrr = lambda c='', **o: R('Finita repetitione Responsorii, Cantores incipiant: ‹*Kyrie eléison.*,¦*Kýrie, eléison,*› et Conventus prosequatur ‹*Christe....*¦*Christe...*›', 'When the repeat of the responsory is finished, let the cantors begin: *Lord, have mercy*, and let the community go on with *Christ, have mercy.*', B(288, 286), c, ref=1, sh='', **o)
    quod = lambda sh, c='', **o: R('Quod et omnes dicant in silentio; et eo finito, subjungat Sacerdos:', 'And let all say this in silence; and when it is finished, let the priest add:', B(289, 286), c, ref=1, sh=sh, **o)
    trem = lambda c='', **o: T('Tremens factus sum ego, et tímeo, dum discússio vénerit, atque ventúra ira. ⁎⁎ ' + D, TREME + '⁎⁎ ' + DE, B(286, 284), c, ref=1, lab='℣.', **o)
    reqv = lambda c='', **o: T('Réquiem ætérnam dona eis, Dómine: et lux perpétua lúceat eis. ⁎⁎ [+Dum véneris judicáre ‹sæculum¦sǽculum› per ignem].', 'Eternal rest give to them, O Lord: and let perpetual light shine upon them. ⁎⁎ ' + DE, B(288, (285, 286)), c, ref=1, lab='℣.', **o)

    # ---- the two prayers under one ending, after the burial
    def satis(p, c='', lay=0, **o):
        return [L('P', 'Satisfáciat tibi, Dómine Deus noster, pro ánima {fámuli tui Fratris nostri|fámulæ tuæ Soróris nostræ} sanctæ Dei Genitrícis sempérque Vírginis Maríæ, et beáti Domínici Confessóris tui, Patris nostri, et beatórum Petri, Joánnis, Pii, Antoníni, '
                  'Thomæ, Vincéntii, Hyacínthi, Raymúndi, Ludovíci, Catharínæ, Rosæ, Agnétis et Catharínæ omniúmque Sanctórum tuórum orátio, et præséntis famíliæ tuæ húmilis et devóta supplicátio † ut peccatórum ómnium véniam, quam precámur, obtíneat: '
                  'nec {eum|eam} patiáris cruciári gehennálibus flammis † {quem|quam} Fílii tui Dómini nostri Jesu Christi pretióso sánguine redemísti:',
                  'May the prayer of the holy Mother of God, Mary ever Virgin, and of blessed Dominic thy Confessor, our Father, and of the blessed Peter, John, Pius, Antoninus, Thomas, Vincent, Hyacinth, Raymond, Louis, Catherine, Rose, Agnes and Catherine, and of all thy Saints, '
                  'and the humble and devout supplication of this thy household, make satisfaction to thee, O Lord our God, for the soul of {thy servant our brother|thy handmaid our sister}: that {he|she} may obtain the pardon of all {his|her} sins, for which we pray; and suffer {him|her} not to be '
                  'tormented in the flames of hell, whom thou hast redeemed with the precious blood of thy Son, our Lord Jesus Christ.', p, c,
                  note='The words are those of the burial of a friar or a sister (‹p. 209¦p. 207›), to which the book sends here; “Fratris nostri” and “Soróris nostræ” stand in them.' if lay else None, **o),
                L('P', 'Deus, cujus miseratióne ánimæ fidélium requiéscunt: fámulis et famulábus tuis ómnibus hic et ubíque in Christo quiescéntibus da propítius véniam peccatórum † ut a cunctis reátibus absolúti tecum sine fine læténtur: Per eúmdem Christum Dóminum nostrum.',
                  'O God, by whose mercy the souls of the faithful rest, graciously grant to all thy servants and handmaids who rest in Christ, here and everywhere, the pardon of their sins: that, set free from all guilt, they may rejoice with thee without end. Through the same Christ our Lord.', p, c, **o),
                am(p, c, **o)]

    P = []

    def part(id, la, en, lines, c='', aside=None):   # the case of a section is written into each of its lines; aside: the whole section folded under this name
        for l in lines:
            if c: l['if'] = c + ('&' + l['if'] if l.get('if') else '')
        P.append(dict(id=id, la=pick(la), en=en, lines=lines, **(dict(aside=aside) if aside else {})))

    # 1: the washing and vesting of the body stands in the Commendation of the soul (commendation.py), where the books have it (1913 pp. 185-186, 1930 p. 183)

    # 2 ------------------------------------------------------------ the carrying to the church
    two = (' The rubric says “with its verses”. The Breviary of 1909 prints them for this same procession (vol. 1, pp. 247*–248*): Dies illa, Tremens and Creátor, and then the responsory again; they are given here as it has them.' if a else
           ' The rubric says “with its verses”. On pp. 283–284 the book gives these two without any condition; the verses that follow there (pp. 284–286) it gives for All Souls’ Day, for the weekly procession, for the burial of those from outside and for the exequies at a grave. '
           'The Breviary of 1909 prints for this procession, in vol. 1, pp. 247*–248*, Dies illa, Tremens and Creátor, and then the responsory again; the Breviary of 1924 does not have this procession.')
    CREA = lambda **o: T('Creátor ómnium rerum Deus, qui me de limo terræ formásti, et mirabíliter próprio sánguine redemísti, corpúsque meum licet modo putréscat de sepúlcro fácies in die judícii resuscitári: exáudi, exáudi me, ut ánimam meam in sinu Abrahæ Patriárchæ tui júbeas collocári.',
          'O God, Creator of all things, who didst form me of the slime of the earth, and wonderfully redeem me with thine own blood, and wilt raise my body from the grave on the day of judgment, though now it rot: hear me, O hear me, and bid my soul be laid in the bosom of Abraham, thy patriarch.', B((287, 288), (284, 285)), ref=1, lab='℣.', **o)
    TOTUM = lambda **o: R('℟. *Líbera me.* totum ex integro usque ad ℣. ‹*Dies illa.* repetatur.¦*Dies illa,* repetatur.›', 'Let the ℟. *Deliver me* be repeated whole, as far as the ℣. *That day.*', B(288, 285), ref=1, sh='Then the responsory *Líbera me* is repeated whole, as far as ℣. *Dies illa:*', **o)
    part('del', 'De Delatione Corporis Fratris defuncti ad Ecclesiam', 'The carrying of the body of a dead friar to the church', [
        R('Involuto Corpore et in Feretro collocato, congregatis circa ipsum Fratribus, dimittatur psalmodia, finito tamen Psalmo incepto per ℣. ‹*Réquiem ætérnam* etc.¦*Réquiem ætérnam,* etc.›',
          'When the body has been shrouded and laid on the bier, and the friars have gathered about it, let the psalmody be broken off, when the psalm already begun has been ended with the ℣. *Eternal rest*, etc.', B(188, 186),
          sh='When the body has been shrouded and laid on the bier, and the «friars» have gathered about it, the psalmody is broken off; but the psalm already begun is ended with ℣. *Réquiem ætérnam.*',
          note='The washing and the clothing of the body come before this. They stand in the Commendation of the soul, where the book has them (‹pp. 185–186¦p. 183›).'),
        R('Tunc Sacerdos resumat Stolam, si eam deposuit‹ ¦, ›et aspergat Corpus Aqua benedicta, et thurificans legendo dicat:',
          'Then let the priest take up the stole again, if he has laid it aside, and sprinkle the body with holy water, and, as he incenses it, say, reading:', B(188, 186),
          sh='The priest takes up the stole again, if he has laid it aside. He sprinkles the body with holy water and, as he incenses it, says, reading:')]
        + dom(B(188, 186)) + [orem(B(188, 186)),
        L('P', 'Súscipe, Dómine, ánimam {servi tui|ancíllæ tuæ}, quam de ergástulo ‹hujus sæculi¦huius sǽculi› vocáre dignátus es, et líbera eam de princípibus tenebrárum et de locis pœnárum: ut, absolúta ómnium vínculo peccatórum, quiétis ætérnæ beatitúdine perfruátur, '
               'et inter Sanctos et Eléctos tuos in resurrectiónis glória resuscitári mereátur: Per Christum Dóminum nostrum.',
          'Receive, O Lord, the soul of {thy servant|thy handmaid}, which thou hast vouchsafed to call out of the prison-house of this world, and deliver it from the princes of darkness and from the places of punishment: that, loosed from the bond of all its sins, it may enjoy the blessedness of everlasting rest, '
          'and be found worthy to be raised up among thy Saints and Elect in the glory of the resurrection. Through Christ our Lord.', B((188, 189), (186, 187)),
          note='The book prints “servi tui” only. For a sister the words are “ancíllæ tuæ”, after the “ancílla tua” of its prayers on pp. 193 and 196.' if a else None, fix=None if a else 'The book prints “perfruatur”, without the accent.'),
        am(B(189, 187)),
        R('Hac Oratione dicta, Cantor incipiat ℟. ‹*Líbera me, Dómine.*¦*Líbera me, Dómine,*› cum cantu, et Conventus prosequatur cum Versibus et Resumptionibus a Cantore incipiendis. Et tunc campana pulsetur.',
          'When this prayer has been said, let the Cantor begin the ℟. *Deliver me, O Lord*, with chant, and let the community go on with it, with the verses and the repeats, which the Cantor is to begin. And then let the bell be rung.', B(189, 187), sh=''),
        R('Et sic deferatur Corpus in Ecclesiam tali ordine, ut Aqua benedicta præcedat, postea Thuriferarius, deinde Ceroferarii, postea Crux sequatur in medio; post Crucem incedant Fratres eo ordine quo stant in Choro, præcedentibus junioribus, post omnes Sacerdos cum Stola, '
          'ultimo Defunctus a quatuor Fratribus, quibus Cantor innuerit, deferatur, quos et Conversi sequentes poterunt adjuvare.',
          'And so let the body be carried into the church in this order: let the holy water go first, then the thurifer, then the candle-bearers, then let the cross follow in the middle; after the cross let the friars walk in the order in which they stand in choir, the juniors going first; after all of them '
          'the priest with the stole; last of all let the dead friar be carried by four friars to whom the Cantor makes a sign, and the lay brothers who follow may help them.', B(189, 187),
          sh='When this prayer has been said, the Cantor begins this responsory with chant, and the community goes on with it; the Cantor begins the verses and the repeats also. Then the bell is rung, and the body is carried into the church in this order: the holy water '
           'first; then the thurifer; then the candle-bearers; then the cross, in the middle; after the cross the «friars» in the order in which they stand in choir, the juniors first; after them all the priest with the stole; last the body, carried by {four friars|four} to whom the '
           'Cantor makes a sign; the {lay brothers|lay sisters} who follow may help them:',
          note='The rubrics name the friars (“Fratres”). Two headings of the book name the sister too: ‹“De Officio Sepulturæ defuncti Fratris, vel Sororis” (p. 192); in the edition of 1930 also “Suffragia pro Defuncto Fratre vel Sorore” (p. 301)¦“De Officio Sepulturæ defuncti '
           'Fratris vel Sororis” (p. 190) and “Suffragia pro Defuncto Fratre vel Sorore” (p. 301)›. When a sister is chosen in the Settings, the short rubrics say “the sisters” where the book says “Fratres”.'),
        lib(more=two), dies(), resu(), trem()] + ([CREA(), TOTUM()] if a else []) + [
        R('Venientes autem in Ecclesiam, deponant Corpus in Choro, ita ut facies Defuncti sit versa ad altare. Deinde illi qui portant Aquam benedictam et Thuribulum ordinent se ad pedes Defuncti, unus hinc et alius inde, versis ad se mutuo vultibus. '
          'Ceroferarii vero ordinent se ad caput, versis vultibus ad Altare. Frater vero qui Crucem defert, collocet eam ad caput Defuncti, verso vultu Crucifixi ad corpus Defuncti, et post Crucem stet Sacerdos.',
          'When they come into the church, let them set down the body in the choir, so that the face of the dead friar is turned towards the altar. Then let those who carry the holy water and the thurible take their places at the feet of the dead friar, one on one side and one on the other, facing each other. '
          'Let the candle-bearers take their places at the head, facing the altar. And let the friar who carries the cross set it at the head of the dead friar, the face of the crucifix turned towards the body, and let the priest stand behind the cross.', B(189, 187),
          sh='When they come into the church, the body is set down in the choir, with the face turned towards the altar. Those who carry the holy water and the thurible stand at the feet, one on one side and one on the other, facing each other; the candle-bearers stand at '
           'the head, facing the altar. The one who carries the cross sets it at the head, the face of the crucifix turned towards the body, and behind the cross stands the priest.'),
        R('Finito Responsorio ‹*Líbera me.*,¦*Líbera me,*› dicat alta voce eo modo quo dicuntur orationes ad horas:',
          'When the responsory *Deliver me* is finished, let him say in a raised voice, in the way in which the prayers are said at the Hours:', B(189, 187), sh='When the responsory is finished, the priest says in a raised voice, in the way in which the prayers are said at the Hours:')]
        + porta(B(189, 187), com=0) + dom(B(189, 187))
        + person(B([189, (189, 190), 190, 190, 190, 190], [187, 187, 188, 188, 188, 188]), 1, note=FLEXA) + [am(B(190, (187, 188))),
        R('Hac Oratione finita, ponantur duo Cerei accensi super candelabra circa Crucem, hinc et inde; et Aqua benedicta et Thuribulum sicut commode poterunt collocentur ibidem.',
          'When this prayer is finished, let two lighted candles be set on candlesticks beside the cross, one on either side; and let the holy water and the thurible be placed there, as they conveniently can.', B(190, 188),
          sh='When this prayer is finished, two lighted candles are set on candlesticks beside the cross, one on either side; and the holy water and the thurible are placed there too, as they conveniently can be.'),
    ], 'dead=rel')

    # 3 ------------------------------------------------------------ the watch
    part('vig', '', 'The watch beside the body', [
        R('Porro, si Fratres refectionem intermiserant, redeant ad illam, ita tamen ut nola non pulsetur, nec benedictio repetatur; sed Lector incipiat, ubi dimiserat. Quod etiam fiat in Quadragesima.',
          'Moreover, if the friars had broken off their meal, let them return to it, yet so that the bell is not rung, nor the blessing repeated; but let the reader begin where he left off. Let this be done in Lent also.', B(190, 188),
          sh='If the «friars» had broken off their meal, they go back to it; but the bell is not rung, nor the blessing repeated: the reader begins at the place where the reading was left. This is done in Lent also.'),
        R('Provideat autem Prior ne Corpus solum remaneat; sed aliqui Fratres ibi Psalterium legant.', 'But let the Prior see to it that the body is not left alone; let some friars read the Psalter there.', B(190, 188),
          sh='The Prior sees to it that the body is not left alone: some of the «friars» read the Psalter there.',
          note='Our explanation: the Psalter is the 150 psalms; they stand in the Office of this site.'),
        R('Quod si refectionem non intermiserint, finita Oratione supradicta, *Inclína,* vel *Deus, qui,* etc., residentes in Choro incipiant Psalterium, ubi in Infirmitorio dimiserant.',
          'But if they had not broken off their meal, then, when the prayer given above, *Incline*, or *O God, who*, etc., is finished, let them sit down in the choir and begin the Psalter where they had left it in the infirmary.', B(190, 188),
          sh='If they had not broken off their meal, then, when the prayer above is finished, they sit down in the choir and begin the Psalter where they had left it in the infirmary.'),
        R('Quod si refectionem non intermiserint, finita Oratione prædicta ‹*Deus, qui inter apostólicos Sacerdótes.*, vel *Inclína Dómine.*,¦*Deus, qui inter apostólicos Sacerdótes,* vel *Inclína, Dómine,*› residentes in Choro incipiant Psalterium ubi in ‹infirmitorio¦Infirmitorio› dimiserant.',
          'But if they had not broken off their meal, then, when the aforesaid prayer *O God, who among the apostolic Priests*, or *Incline, O Lord*, is finished, let them sit down in the choir and begin the Psalter where they had left it in the infirmary.', B(190, 188), sh='',
          note='The book prints this sentence twice, almost in the same words.'),
        R('Horas suas suis temporibus, Psalterium intermittentes, diligenter cantent; et expletis Horis, incipiant in Psalterio, ubi dimiserant.',
          'Let them break off the Psalter and sing their Hours carefully at their proper times; and when the Hours are ended, let them begin in the Psalter where they had stopped.', B(190, 188),
          sh='They break off the Psalter and sing their Hours carefully at their proper times. When the Hours are ended, they begin the Psalter again where they had stopped.'),
        R('Si tali hora obierit ut pro eo Missa celebrari possit in Conventu, eo die sepeliatur: sin autem, in crastinum reservetur; vel eodem die sepeliatur ante Vesperas, vel post, maxime in æstate. Si autem in hora vespertina moriatur, in crastinum reservetur.',
          'If he dies at such an hour that Mass can be celebrated for him in the convent, let him be buried on that day; if not, let him be kept until the next day; or let him be buried on the same day before Vespers, or after, above all in summer. But if he dies in the evening, let him be kept until the next day.', B(191, 189),
          sh='If {he|she} dies at such an hour that Mass can be celebrated for {him|her} in the convent, {he|she} is buried on that day. If not, {he|she} is kept until the next day; or {he|she} is buried on the same day before Vespers, or after, above all in summer. But if '
           '{he|she} dies in the evening, {he|she} is kept until the next day.'),
        R('Cum vero in crastinum reservatur, agantur in nocte circa eum Vigiliæ, hoc modo: Sacrista noctem dividat in duas Vigilias communiter, prout poterit. In prima Vigilia vigilet dexter Chorus, dicendo Psalterium; et circa finem primæ Vigiliæ, cum eis visum fuerit, dicant Matutinas suas legendo. '
          'Quibus dictis, cum prima Vigilia transacta fuerit, pulsentur Matutinæ; et aliis Fratribus in Chorum venientibus, eant dormitum, qui vigilaverant. Qui vero illa hora surrexerint, Matutinarum Officium cantando expleant diligenter. Quo finito, et dicto ‹*Pretiósa.*,¦*Pretiósa,*› vigilent, sicut primi, dicendo Psalterium.',
          'When he is kept until the next day, let watch be kept about him in the night, in this way: let the Sacristan divide the night into two watches, equally, as far as he can. In the first watch let the right side of the choir keep watch, saying the Psalter; and towards the end of the first watch, when it seems good to them, let them say their Matins, reading. '
          'When these have been said, and the first watch is over, let Matins be rung; and as the other friars come into the choir, let those who have kept watch go to sleep. Let those who rise at that hour carry out the Office of Matins carefully, with chant. When it is ended, and the *Pretiosa* has been said, let them keep watch as the first did, saying the Psalter.', B(191, 189),
          sh='When {he|she} is kept until the next day, watch is kept about {him|her} in the night. The Sacristan divides the night into two watches, equally, as far as possible. In the first watch the right side of the choir keeps watch, saying the Psalter; towards the end '
           'of it, when it seems good to them, they say their Matins, reading. When these have been said and the first watch is over, Matins is rung; and as the others come into the choir, those who have kept watch go to sleep. Those who rise at that hour carry out the '
           'Office of Matins carefully, with chant. When it is ended, and the *Pretiósa* has been said, they keep watch as the first did, saying the Psalter.',
          fold='If the body is kept until the next day: the two watches of the night'),
        R('Nullus Fratrum mittatur extra, usquequo Defunctus sepeliatur, nisi magna necessitas immineat. Quamdiu etiam Corpus est in Choro, non sedeant Fratres in Cellis, vel in Locutorio, sed stent circa Corpus et dicant Psalterium. Qui Officiis deputati sunt, assistant Defuncto quantum poterunt.',
          'Let none of the friars be sent out until the dead friar is buried, unless there is great need. As long, too, as the body is in the choir, let the friars not sit in their cells, or in the parlour, but let them stand about the body and say the Psalter. Let those who have duties to attend to stay with the dead friar as much as they can.', B(191, 189),
          sh='None of the «friars» is sent out until the dead {friar|sister} is buried, unless there is great need. As long, too, as the body is in the choir, the «friars» do not sit in their cells, or in the parlour, but stand about the body and say the Psalter. Those who '
           'have duties to attend to stay with the dead as much as they can.'),
    ], 'dead=rel')

    # 4 ------------------------------------------------------------ the Mass and the Office of the Dead
    part('mis', '', 'The Mass and the Office of the Dead', [
        R('Si competenter fieri potest, priusquam Frater sepeliatur, debet pro eo in Conventu celebrari Missa. Si non, quam citius commode poterit, celebretur solemniter pro eo.',
          'If it can suitably be done, Mass must be celebrated for him in the convent before the friar is buried. If not, let it be celebrated solemnly for him as soon as it conveniently can.', B(191, 189),
          sh='If it can suitably be done, Mass must be celebrated for {him|her} in the convent before the burial. If not, it is celebrated solemnly for {him|her} as soon as it conveniently can be.',
          note='The Mass and the Office of the Dead are not part of this page. In the Processional the Office of the Dead begins on ‹p. 228 and the Mass on p. 273¦p. 227 and the Mass on p. 270›.'),
        R('Debent etiam pro ipso fieri Vigiliæ Mortuorum (totum Officium Defunctorum) ipsa die qua sepelitur, si pro eo factæ non fuerint a Conventu, antequam sepeliatur. Quod si nec ipsa die fieri possint, fiant quam citius temporis opportunitas occurrerit. '
          'Prædictæ Vigiliæ sufficiant pro obligatione Hebdomadæ, neque ‹Fratres ¦›ad alias illa Hebdomada teneantur.',
          'The Vigils of the Dead (the whole Office of the Dead) must also be held for him on the very day on which he is buried, if they have not been held for him by the convent before he is buried. But if they cannot be held on that day either, let them be held as soon as an opportunity comes. '
          'Let these Vigils be enough for the obligation of the week, and let ‹the friars¦them› not be bound to others in that week.', B(191, 189),
          sh='The Vigils of the Dead (the whole Office of the Dead) must also be held for {him|her} on the very day of the burial, if the convent has not held them before it. If they cannot be held on that day either, they are held as soon as an opportunity comes. These '
           'Vigils are enough for the obligation of that week: the «friars» are not bound to others in it.'),
        R('Quæ superius scripta sunt, servanda sunt circa Fratrem a Conventu in quo moritur, sive in suo, sive in Conventu alieno moriatur. Si extra Conventum suum Frater obierit, audita morte ipsius, fiant nihilominus pro eo ‹dictæ¦dictae› Vigiliæ in suo Conventu, et Missa similiter celebretur. '
          'Quæ etiam facienda sunt pro Magistro Ordinis per totum Ordinem, et pro Priore Provinciali in quolibet Conventu Provinciæ sibi commissæ, audita morte ipsorum. Missam pro Fratre defuncto, si commode potest, debet Prælatus major cantare, et totum Officium facere. '
          'Fratres hospites et infirmi, qui commode possunt, ad exitum morientis et ad Sepulturam veniant, et stent in ordine suo.',
          'What is written above is to be observed towards a friar by the convent in which he dies, whether he dies in his own or in another convent. If a friar dies outside his own convent, let the said Vigils nevertheless be held for him in his own convent when his death is known, and Mass likewise be celebrated. '
          'These things are to be done also for the Master of the Order throughout the whole Order, and for a Prior Provincial in every convent of the province entrusted to him, when their death is known. The higher Prelate, if he conveniently can, must sing the Mass for a dead friar, and carry out the whole Office. '
          'Let friars who are guests, and the sick, who conveniently can, come to the passing of the dying friar and to the burial, and stand in their own places.', B((191, 192), (189, 190)),
          sh='All that is written above is done for {a friar|a sister} by the convent in which {he|she} dies, whether it is {his|her} own or another. If {he|she} dies outside {his|her} own convent, that convent also holds the Vigils for {him|her}, and celebrates the Mass, '
           'when it hears of the death. The same is done for the Master of the Order throughout the whole Order, and for a Prior Provincial in every convent of the province entrusted to him, when their death is known. The higher Prelate, if he conveniently can, must sing '
           'the Mass for {the dead friar|the dead sister}, and carry out the whole Office. The «friars» who are guests, and the sick, who conveniently can, come to the passing of the dying and to the burial, and stand in their own places.'),
        R('Quidquid (de supra præscriptis) pro Fratre defuncto fiet, antequam sepulturæ tradatur, erit præter hoc quod ei ex Constitutionibus debetur.',
          'Whatever (of the things prescribed above) is done for a dead friar before he is given burial shall be over and above what is due to him by the Constitutions.', B(192, 190),
          sh='Whatever of all this is done for {him|her} before the burial is over and above what is due to {him|her} by the Constitutions.'),
        R('Dies obitus Magistri Ordinis, sive in Magisterio moriatur, sive ante mortem a Magisterio fuerit absolutus, scribatur in Libro Martyrologii ad finem, et singulis annis recitetur, hoc modo: *Obitus venerábilis Fratris* N. N. *secúndi,* vel *tértii Magístri Ordinis‹*¦,*› et sic deinceps; '
          'et fiant pro eo Orationes, secundum quod devotio Prælati et Fratrum judicaverit esse faciendum.',
          'Let the day of the death of a Master of the Order, whether he dies in office or was released from it before his death, be written at the end of the book of the Martyrology, and be read out every year in this way: *The death of the venerable Brother* N. N., *the second*, or *the third, Master of the Order*, and so on; '
          'and let prayers be said for him as the devotion of the Prelate and the friars shall judge fit.', B(192, 190),
          sh='The day of the death of a Master of the Order, whether he dies in office or was released from it before his death, is written at the end of the book of the Martyrology, and is read out every year in this way: *Obitus venerábilis Fratris* N. N. *secúndi* (or '
           '*tértii*) *Magístri Ordinis,* and so on. Prayers are said for him, as the devotion of the Prelate and the «friars» judges fit.', fold='When a Master of the Order has died'),
    ], 'dead=rel')
    # 5 ------------------------------------------------------------ the reception of those from outside
    PROC, CHO, NOP = 'recv=nave,choir', 'recv=choir', 'recv=noproc'
    one = ' The rubric says here “cum suo ℣. et resumptione”, with its verse and the repeat; the verse given is the first that the book has.'
    part('rec', 'De modo recipiendi Extraneos ad Sepulturam', 'How to receive those from outside for burial', [
        R('Quando aliquis Extraneus in nostro Cœmeterio est sepeliendus, si talis fuerit, qui a Conventu suscipi debeat, pulsetur tempore competenti signum a Sacrista. Quo audito, Fratres ad Chorum veniant, et ad recipiendum corpus se præparent. '
          'Interim Sacrista aliquos de junioribus advocet, qui aquam benedictam, et Crucem, et thuribulum deferant.',
          'When one from outside is to be buried in our cemetery, if he is such as ought to be received by the community, let the Sacristan ring the signal at the proper time. When they hear it, let the friars come to the choir and make themselves ready to receive the body. '
          'Meanwhile let the Sacristan call some of the juniors, who shall carry the holy water, the cross and the thurible.', B(221, 219), PROC,
          sh='When one from outside is to be buried in our cemetery, and is such as ought to be received by the community, the Sacristan rings the signal at the proper time. When they hear it, the friars come to the choir and make themselves ready to receive the body. '
           'Meanwhile the Sacristan calls some of the juniors, to carry the holy water, the cross and the thurible.'),
        R('Omnibus itaque præparatis, cum illi, qui deferunt corpus, Ecclesiæ appropinquant, Fratres exeant processionaliter de Choro in Ecclesiam Laicorum, et eant obviam corpori‹ ¦, ›præcedente aqua benedicta, et thuribulo; deinde Crux sequatur; post Crucem aliquis Sacerdos habens stolam; et hi omnes, sicut ceteri, sint in Cappis.',
          'When everything is ready, and those who carry the body draw near to the church, let the friars go out in procession from the choir into the church of the laity, and go to meet the body, the holy water and the thurible going first; then let the cross follow; after the cross some priest wearing a stole; and let all these, like the others, be in cappas.', B(221, 219), PROC,
          sh='When everything is ready, and those who carry the body draw near to the church, the friars go out in procession from the choir into the church of the laity, and go to meet the body: the holy water and the thurible first; then the cross; after the '
           'cross a priest wearing a stole. All these, like the others, are in cappas.',
          note='Our explanation: the church of the laity is the part of the church outside the choir; further on the book calls it “the outer church” (“in Ecclesia exteriori”).'),
        R('Si statim pro defuncto debeat Missa celebrari, Sacerdos et Ministri interim induantur, ut, cum Fratres in Chorum venerint, parati sint ad Missam.', 'If Mass is to be celebrated for the dead person at once, let the priest and ministers vest meanwhile, so that they may be ready for Mass when the friars come into the choir.', B(221, 220), PROC,
          sh='If Mass is to be celebrated for {him|her} at once, the priest and ministers vest meanwhile, so that they are ready for Mass when the friars come into the choir.'),
        R('Processione itaque exeunte de Choro, procedant antiquiores usque ad ostium Ecclesiæ, et ceteri suo ordine subsequantur. Et cum corpus ad ostium Ecclesiæ pervenerit, mox a Sacerdote aspergatur, et thurificetur.',
          'As the procession goes out of the choir, let the seniors go as far as the door of the church, and let the rest follow in their order. And when the body has come to the door of the church, let it at once be sprinkled and incensed by the priest.', B(221, 220), PROC,
          sh='As the procession goes out of the choir, the seniors go as far as the door of the church, and the rest follow in their order. When the body has come to the door of the church, the priest at once sprinkles it and incenses it.'),
        R('Quod si aliqua venerabilis Processio cum corpore venerit, Fratres nostri debent ei cedere, et in Choro priores sedes ei relinquere.', 'And if some venerable procession has come with the body, our friars must give place to it, and leave the first seats in the choir to it.', B(222, 220), PROC,
          sh='If some venerable procession has come with the body, our friars must give place to it, and leave the first seats in the choir to it.'),
        R('Deinde Cantore incipiente ℟. ‹*Líbera me, Dómine.*,¦*Líbera me, Dómine,*› et Conventu illud prosequente, corpus usque in medium Ecclesiæ, vel si Prælato visum fuerit, usque in Chorum deportetur, ibique deponatur.',
          'Then, while the Cantor begins the ℟. *Deliver me, O Lord*, and the community goes on with it, let the body be carried as far as the middle of the church, or, if the Prelate thinks fit, as far as the choir, and set down there.', B(221, 220), PROC,
          sh='The Cantor begins the responsory, and the community goes on with it, while the body is carried [[recv=nave|as far as the middle of the church, and set down there]][[recv=choir|as far as the choir, as the Prelate has thought fit, and set down there. When the '
           'responsory has been begun, the friars go back into the choir. When the body has been set down, all is done as when it is set down in the outer church]]:'),
        R('Quando vero corpus usque in Chorum fuerit deportandum, incepto ℟. prædicto, revertantur Fratres in Chorum, et deposito corpore, fiat sicut prædictum est, quando in Ecclesia exteriori deponitur.',
          'But when the body is to be carried as far as the choir, let the friars return to the choir when the said responsory has been begun; and when the body has been set down, let it be done as was said above of the time when it is set down in the outer church.', B(222, 220), CHO, sh=''),
        R('Si autem Defunctus sine Processione recipiendus sit, Sacerdos aliquis cum stola, et aliqui deferentes aquam benedictam et thuribulum, quibus Sacrista dixerit, exeant, et incepto ℟. ‹*Líbera me, Dómine.*, ut supra¦*Líbera me, Dómine,* ut supra› aspergat eum, et thurificet, et sic in Ecclesiam introducatur.',
          'But if the dead person is to be received without a procession, let some priest with a stole go out, and some, whom the Sacristan has told, carrying the holy water and the thurible; and when the ℟. *Deliver me, O Lord*, has been begun, let him sprinkle and incense him as above; and so let him be brought into the church.', B(222, 221), NOP,
          sh='If {he|she} is to be received without a procession, a priest with a stole goes out, with some whom the Sacristan has told, carrying the holy water and the thurible. When the responsory has been begun, he sprinkles and incenses the body, and so it is brought '
           'into the church:'),
        lib(more=one), dies(), resu(),
        R('Quando in Ecclesia deponitur, debet Conventus tamdiu ibi subsistere, quousque ℟. inceptum cum suo ℣. et resumptione finiatur, et a Sacerdote dicatur:',
          'When it is set down in the church, the community must stay there until the responsory that was begun has been finished with its verse and the repeat, and the priest has said:', B(222, 220), PROC,
          sh='When it is set down in the church, the community must stay there until the responsory that was begun has been finished with its verse and the repeat, and the priest has said:'),
        R('Dicto ℟. et ℣. cum resumptione, dicat Sacerdos ℣. ‹*A porta ínferi...* ℣. *Dóminus vobíscum.* et Orationem *Inclína.*, vel aliam ex supradictis, pag. 197.¦*A porta ínferi...* ℣. *Dóminus vobíscum,* et Orationem *Inclína,* vel aliam ex supradictis, pag. 195.›',
          'When the responsory and the verse with the repeat have been said, let the priest say the ℣. *From the gate of hell...* ℣. *The Lord be with you*, and the prayer *Incline*, or another of those given above, p. ‹197¦195›.', B(222, 221), NOP,
          sh='When the responsory and the verse with the repeat have been said, the priest says:')]
        + porta(B(222, 220)) + dom(B(222, 220)) + [orem(B(222, 220)),
        R('‹*Inclína.*, vel si Sacerdos, aut Episcopus fuerit: *Deus, qui inter Apostólicos.*, vel si Fœmina fuerit: *Quæsumus, Dómine.*, ut supra, pag. 197.¦*Inclína,* vel si Sacerdos, aut Episcopus fuerit: *Deus, qui inter Apostólicos,* vel si Fœmina fuerit: *Quǽsumus, Dómine,* ut supra pag. 195.›',
          '*Incline*; or, if he was a priest or a bishop: *O God, who among the apostolic*; or, if it was a woman: *We beseech thee, O Lord*, as above, p. ‹197¦195›.', B(222, 220), sh='')]
        + person(B([197] * 6, [195] * 6), 2, rub=0, ref=1) + [am(B(197, 195), ref=1),
        R('Et sic posita Cruce ad caput Defuncti, et cereis accensis, Processio, præcedentibus junioribus, revertatur in Chorum.', 'And so, when the cross has been set at the head of the dead person, and the candles lighted, let the procession, the juniors going first, return to the choir.', B(222, 220), PROC,
          sh='When the cross has been set at the head of the body, and the candles lighted, the procession returns to the choir, the juniors first.'),
        R('Providendum est autem ut aptiores Fratres et idonei ad ista officia ponantur.', 'And care is to be taken that the friars who are more apt and suitable are appointed to these offices.', B(222, 221), sh='Care is to be taken that the friars who are more apt and suitable are appointed to these offices.'),
        short('If Mass is celebrated for {him|her} at once, it follows here.', B(221, 220), note='The Mass is not part of this page. In the Processional the Mass for the dead stands on ‹p. 273¦p. 270›.')], 'dead=ext,extf')

    # 6 ------------------------------------------------------------ the absolutions in the choir
    AS = 'dead=rel,extf'
    part('abs', 'De Officio Sepulturæ defuncti Fratris‹, vel¦ vel› Sororis', 'The Office of burial of a dead friar or sister', [
        R('¶ Hoc idem fiat circa sepulturam extraneorum, sive sint pauci, sive multi fratres, ubi consuetum est; excepto quod ad eorum Corpora deferenda non ponantur Fratres, et quod ‹Antiphona prædicta, videlicet *Clementíssime.*¦Ant. prædicta, videlicet *Clementíssime,*› non cantetur, nisi in casu pro aliquibus Personis, '
          'quibus Ordo magis tenetur, cum specialis devotio id requirit: quod tamen non est facile faciendum.',
          '¶ Let this same be done at the burial of those from outside, whether the friars are few or many, where it is the custom; except that friars are not appointed to carry their bodies, and that the aforesaid antiphon *Most merciful* is not sung, unless in the case of some persons to whom the Order is more bound, '
          'when special devotion calls for it; yet this is not to be done lightly.', B(211, 209), 'dead=extf', ref=1,
          sh='Where it is the custom, this same Office is held at the burial of one from outside, whether the friars are few or many; except that friars are not appointed to carry the body, and that the antiphon *Clementíssime* is not sung, unless in the case of some persons '
           'to whom the Order is more bound, when special devotion calls for it; yet this is not to be done lightly.'),
        R('Cum deferendus est Frater defunctus ad sepeliendum, debet paulo ante Sacrista signum, ad convocandos Fratres in Chorum‹,¦› pulsare; et Stolas cum Libellis Processionalibus Sacerdotibus distribuere: Cantor vero debet de Ministris ad hoc Officium necessariis providere.',
          'When a dead friar is to be carried to his burial, the Sacristan must ring a signal a little before, to call the friars into the choir, and give out stoles, with the books of the Processional, to the priests; and the Cantor must see to the ministers that are needed for this Office.', B(192, 190),
          sh='When [[dead=rel|{the dead friar|the dead sister}]][[dead=extf|the body]] is to be carried to the burial, the Sacristan must ring a signal a little before, to call the «friars» into the choir, and give out stoles, with the books of the Processional, to the '
           'priests. The Cantor must see to the ministers that are needed for this Office.'),
        R('Distributis Stolis et Libellis, sive Missa sit celebrata tunc, sive non, præcedentibus Ceroferariis in superpelliceis, Sacerdos et Diaconus ferens Libellum, et Subdiaconus induti Albis cum Stolis et Manipulis venientes ordinent se ad caput Defuncti hoc modo: ut Sacerdos sit in medio post Crucem, '
          'et Diaconus tenens Libellum a dextris ejus, et juxta eum alter Acolythorum, et Subdiaconus cum altero Acolythorum a sinistris: alii vero duo ordinent se ad pedes, hinc et inde, versis ad se mutuo vultibus: quorum unus Aquam benedictam, alius Thuribulum teneant, ministraturi ea, cum necesse fuerit, Sacerdoti.',
          'When the stoles and books have been given out, whether Mass has just been celebrated or not, let the priest, the deacon carrying the book, and the subdeacon, vested in albs with stoles and maniples, come, the candle-bearers in surplices going before them, and take their places at the head of the dead friar in this way: the priest in the middle, behind the cross; '
          'the deacon, holding the book, on his right, and beside him one of the acolytes; the subdeacon with the other acolyte on the left. Let two others take their places at the feet, one on either side, facing each other, one of them holding the holy water, the other the thurible, to hand them to the priest when there is need.', B((192, 193), (190, 191)),
          sh='When the stoles and books have been given out, whether Mass has just been celebrated or not, the priest, the deacon carrying the book, and the subdeacon, vested in albs with stoles and maniples, come, the candle-bearers in surplices going before them. They take '
           'their places at the head of the body: the priest in the middle, behind the cross; the deacon, holding the book, on his right, and beside him one of the acolytes; the subdeacon with the other acolyte on the left. Two others take their places at the feet, one on '
           'either side, facing each other: one holds the holy water, the other the thurible, to hand them to the priest when there is need.'),
        R('Deinde quatuor Fratres, quibus dictum fuerit a Cantore, qui delaturi sunt Corpus, induti Albis sine Stolis et Manipulis, ordinent se juxta feretrum hinc et inde.',
          'Then let the four friars whom the Cantor has told, who are to carry the body, vested in albs without stoles and maniples, take their places beside the bier on either side.', B(193, 191), 'dead=rel',
          sh='The {four friars|four} whom the Cantor has told, who are to carry the body, vested in albs without stoles and maniples, take their places beside the bier on either side.'),
        R('Et tunc, sine ‹*Dóminus vobíscum.*¦*Dóminus vobíscum,*› et sine ‹*Orémus.*,¦*Orémus,*› dicat Sacerdos voce mediocri Orationem sequentem, eo modo quo solent dici Orationes ad Horas diei. Ceteri vero Sacerdotes, qui Libellos tenent, dicant Orationem hanc et alias, quæ post Responsoria sequuntur, in silentio.',
          'And then, without *The Lord be with you* and without *Let us pray*, let the priest say the following prayer in a moderate voice, in the way in which the prayers are usually said at the day Hours. Let the other priests, who hold the books, say this prayer, and the others that follow after the responsories, in silence.', B(193, 191),
          sh='Then, without *Dóminus vobíscum* and without *Orémus,* the priest says the following prayer in a moderate voice, in the way in which the prayers are usually said at the day Hours. The other priests, who hold the books, say this prayer, and the others that '
           'follow after the responsories, in silence:'),
        orat(B(193, 191)),
        L('P', 'Non intres in judícium cum {servo tuo|ancílla tua}, Dómine: quóniam nullus apud te justificábitur homo, nisi per te ómnium peccatórum ei tribuátur remíssio † non ergo {eum|eam} tua judiciális senténtia premat, {quem|quam} tibi vera supplicátio Fídei christiánæ comméndat: '
               'sed, grátia tua illi succurrénte, mereátur evádere judícium ultiónis † {qui|quæ} dum víveret, {insignítus|insigníta} est signáculo sanctæ Trinitátis: ' + XT,
          'Enter not into judgment with {thy servant|thy handmaid}, O Lord; for no man shall be justified before thee, unless thou grant him the forgiveness of all his sins: let not therefore the sentence of thy judgment weigh upon {him|her}, whom the true supplication of Christian Faith commendeth to thee; '
          'but, by the help of thy grace, may {he|she} be found worthy to escape the judgment of vengeance, who in {his|her} lifetime was signed with the seal of the holy Trinity. ' + XTE, B(193, 191), note=FLEXA),
        am(B(193, 191)),
        R('Hac Oratione finita, et responso a Conventu ‹*Amen.*,¦*Amen,*› Cantores incipiant cum nota Responsorium ‹*Subveníte.*,¦*Subveníte,*› et Conventus illud prosequatur. Versum cantabunt ipsi Cantores, vel alii duo, quibus injunctum fuerit a Cantore.',
          'When this prayer is finished, and the community has answered *Amen*, let the cantors begin the responsory *Come to his assistance*, with its notes, and let the community go on with it. The cantors themselves shall sing the verse, or two others to whom the Cantor has entrusted it.', B(193, 191), sh=''),
        R('Dum cantatur Responsorium Sacerdos accipiens aspersorium de manu Fratris, aspergat Corpus Aqua benedicta, et postea accepto thuribulo thurificet illud. Hoc idem in sequenti Responsorio observetur.',
          'While the responsory is being sung, let the priest take the sprinkler from the hand of the friar and sprinkle the body with holy water, and afterwards take the thurible and incense it. Let this same be observed at the following responsory.', B(193, 191),
          sh='When the community has answered *Amen,* the cantors begin the responsory, with its notes, and the community goes on with it. The cantors themselves sing the verse, or two others to whom the Cantor has entrusted it. While the responsory is being sung, the priest '
           'takes the sprinkler from the hand of the «friar» and sprinkles the body with holy water; afterwards he takes the thurible and incenses it. The same is done at the following responsory:'),
        ] + ([] if a else [head('Responsorium', 'Responsory', 191)]) + [
        T('Subveníte, Sancti Dei, occúrrite, Angeli Dómini: suscipiéntes ánimam {ejus|ejus}, offeréntes eam ⁎ In conspéctu Altíssimi.',
          'Come to {his|her} assistance, ye Saints of God, come to meet {him|her}, ye Angels of the Lord: receiving {his|her} soul, offering it ⁎ In the sight of the Most High.', B(194, (191, 192)), lab='℟.'),
        T('Chorus Angelórum eam suscípiat, et in sinum Abrahæ eam cóllocet. ⁎ In conspéctu [+Altíssimi].',
          'May the choir of Angels receive it, and set it in the bosom of Abraham. ⁎ In the sight of the Most High.', B(194, 192), lab='℣.', fix='The book prints “collocet”, without the accent.' if a else None),
        R('Post resumptionem, Cantores incipiant ‹*Kyrie.*,¦*Kýrie,*› et Conventus prosequatur:', 'After the repeat let the cantors begin *Lord, have mercy*, and let the community go on:', B(194, 192), sh='After the repeat the cantors begin, and the community goes on:'),
        kyr(B(194, 192)),
        R('Deinde dicat Sacerdos, eo modo quo supra, Orationem sequentem‹.¦›', 'Then let the priest say, in the same way as above, the following prayer‹.¦›', B(194, 192), sh='Then the priest says, in the same way as above, the following prayer:'),
        orem(B(194, 192)),
        L('P', 'Deus, cui ómnia vivunt, et cui non péreunt moriéndo córpora nostra, sed mutántur in mélius † te súpplices deprecámur: ut quidquid ánima ' + SRV + ' vitiórum, tuæque voluntáti contrárium, fallénte diábolo, et própria iniquitáte atque fragilitáte contráxit † tu pius et miséricors ábluas indulgéndo: '
               'eámque súscipi júbeas per manus sanctórum Angelórum tuórum, deducéndam in sinum Patriarchárum tuórum, Abrahæ scílicet amíci tui et Isaac elécti tui, atque Jacob dilécti tui, quo aufúgit dolor, et tristítia, atque suspírium‹, ¦ ›fidélium quoque ánimæ felíci jucunditáte lætántur † '
               'et in novíssimo magni Judícii die inter Sanctos et Eléctos tuos eam fácias perpétuæ glóriæ percípere portiónem: quam óculus non vidit, nec auris audívit, et in cor hóminis non ascéndit † quam præparásti diligéntibus te: ' + XT,
          'O God, unto whom all things live, and unto whom our bodies do not perish in dying, but are changed for the better, we humbly beseech thee: that whatever of vice, and of things contrary to thy will, the soul of ' + SRVE + ' hath contracted by the deceit of the devil, and by its own wickedness and frailty, '
          'thou in thy pity and mercy wouldst forgive and wash away; and that thou wouldst bid it be received by the hands of thy holy Angels, to be led into the bosom of thy Patriarchs, of Abraham thy friend, and Isaac thy chosen one, and Jacob thy beloved, whence sorrow and sadness and sighing have fled away, '
          'and where the souls of the faithful rejoice in happy gladness; and that on the last day, the day of the great Judgment, thou wouldst make it receive among thy Saints and Elect a share in everlasting glory, which eye hath not seen, nor ear heard, neither hath it entered into the heart of man, which thou hast prepared for them that love thee. ' + XTE, B((194, 195), (192, 193)), fix=None if a else 'The book prints “deprecamur”, without the accent.'),
        am(B(195, 193)),
        R('Finita Oratione, sequitur ℟. ‹*Antequam.*,¦*Antequam,*› inchoandum et cantandum, ut supra de alio dictum est; et Sacerdos aspergat Corpus et thurificet.',
          'When the prayer is finished, the ℟. *Before I was born* follows, to be begun and sung as was said above of the other; and let the priest sprinkle the body and incense it.', B(195, 193),
          sh='When the prayer is finished, this responsory follows, begun and sung as was said above of the other. The priest sprinkles the body and incenses it:'),
        ] + ([] if a else [head('Responsorium', 'Responsory', 193)]) + [
        T('Antequam náscerer, novísti me; ad imáginem tuam‹ ¦, ›Dómine‹ ¦, ›formásti me: ⁎ Modo reddo tibi Creatóri ánimam meam.', 'Before I was born, thou knewest me; after thine own image, O Lord, didst thou form me: ⁎ Now I give back to thee, my Creator, my soul.', B(195, 193), lab='℟.'),
        T('Commíssa mea pavésco, et ante te erubésco: dum véneris judicáre, noli me condemnáre. ⁎ Modo [+reddo tibi Creatóri ánimam meam].',
          'I tremble for the sins that I have committed, and I blush before thee: when thou shalt come to judge, do not condemn me. ⁎ Now I give back to thee, my Creator, my soul.', B((195, 196), (193, 194)), lab='℣.'),
        R('Post resumptionem Cantores incipiant ‹*Kyrie eléison.* et Conventus prosequatur ut supra, pag. 194. et¦*Kýrie, eléison,* et Conventus prosequatur ut supra, pag. 192, et› Sacerdos dicat, eo modo quo supra:',
          'After the repeat let the cantors begin *Lord, have mercy*, and let the community go on as above, p. ‹194¦192›; and let the priest say, in the same way as above:', B(196, 194), sh='After the repeat the cantors begin, and the community goes on as above:'),
        kyr(B(194, 192), ref=1),
        short('The priest says, in the same way as above:', B(196, 194)),
        orem(B(196, 194)),
        L('P', 'Fac, ‹quæsumus¦quǽsumus›, Dómine, hanc cum {servo tuo defúncto|ancílla tua defúncta} misericórdiam † ut factórum suórum in pœnis non recípiat vicem, {qui|quæ} tuam in votis ténuit voluntátem: et quia hic {illum|illam} vera fides junxit fidélium turmis † illic {eum|eam} miserátio tua sóciet Angélicis Choris: ' + XT,
          'Show, we beseech thee, O Lord, this mercy to {thy dead servant|thy dead handmaid}: that {he|she}, who in {his|her} desires held fast to thy will, may not receive in punishment the return of {his|her} deeds; and that, as here true faith joined {him|her} to the company of the faithful, so there thy mercy may give {him|her} fellowship with the choirs of Angels. ' + XTE, B(196, 194), fix=None if a else 'The book prints “societ”, without the accent.'),
        am(B(196, 194)),
        R('Oratione finita, dicat Sacerdos alta voce:', 'When the prayer is finished, let the priest say in a raised voice:', B(196, 194), sh='When the prayer is finished, the priest says in a raised voice, on these notes:'),
        L('V', 'Pater noster.', 'Our Father.', B(196, 194), nomark=1),
        R('Quo audito dicant illud omnes in silentio. Et eo finito subjungat Sacerdos:', 'When they hear this, let all say it in silence. And when it is finished, let the priest add:', B(196, 194), sh='When they hear this, all say it in silence:'),
        pater(),
        short('When it is finished, the priest adds:', B(196, 194))]
        + ne(B(196, 194)) + porta(B(196, 194)) + dom(B(196, 194)) + [orem(B(197, 195))] + person(B([197] * 6, [195] * 6), 2) + [am(B(197, 195))], AS)

    # 7 ------------------------------------------------------------ the procession to the grave
    PSN = 'The sign † is the book’s own: there the voice falls. The same sign stands in the book at the end of most verses, where a full stop is set here; where the book has a colon at the end, it does not mark a fall.'
    ps117 = psalm(117, end='')
    ps117[1]['note'] = PSN
    part('pro', '', 'The procession to the grave', [
        R('Dum Oratio dicitur, Subdiaconus accipiat Crucem de loco suo, et Oratione finita Sacerdos incipiat alte, sine nota, Antiph. ‹*Aperíte.*, et Cantor Ps. 117. *Confitémini.*,¦*Aperíte,* et Cantor Ps. 117 *Confitémini,*› sicut infra notatum est; et Conventus ipsum prosequatur.',
          'While the prayer is being said, let the subdeacon take the cross from its place, and when the prayer is finished let the priest begin aloud, without a note, the antiphon *Open*, and the Cantor Psalm 117, *Give praise*, as it is noted below; and let the community go on with it.', B(197, 195), sh=''),
        R('Statimque egrediantur Fratres ad locum sepulturæ hoc ordine: Primo Aqua benedicta præcedat, deinde Thuriferarius, postea Ceroferarii, et in medio eorum Subdiaconus ferens Crucem, deinde Fratres sequantur eo ordine quo sunt in Choro, præcedentibus junioribus. Postea sequatur Diaconus ferens Libellum; post ipsum Sacerdos; '
          'ultimo quatuor Fratres, qui Corpus deferant; quos Fratres Conversi subsequentes poterunt adjuvare. Dum autem Corpus ad tumulum portatur, Campana pulsetur.',
          'And let the friars at once go out to the place of burial in this order: let the holy water go first, then the thurifer, then the candle-bearers, and between them the subdeacon carrying the cross; then let the friars follow in the order in which they are in choir, the juniors going first. Then let the deacon follow, carrying the book; after him the priest; '
          'last of all the four friars, who are to carry the body; and the lay brothers who come after may help them. And while the body is being carried to the grave, let the bell be rung.', B(197, (195, 196)),
          sh='While the prayer is being said, the subdeacon takes the cross from its place. When it is finished, the «friars» at once go out to the place of burial in this order: the holy water first; then the thurifer; then the candle-bearers, and between them the subdeacon '
           'carrying the cross; then the «friars» in the order in which they are in choir, the juniors first; then the deacon, carrying the book; after him the priest; last of all [[dead=rel|the {four friars|four} who carry the body; the {lay brothers|lay sisters} who come after may '
           'help them]][[dead=extf|the body; friars are not appointed to carry it]]. While the body is being carried to the grave, the bell is rung.'),
        short('When the prayer is finished, the priest begins the antiphon aloud, without a note:', B(197, 195)),
        T('Aperíte.', 'Open ye.', B(198, 196), lab='Ant.'),
        short('The Cantor begins the psalm, as it is noted in the book, and the community goes on with it:', B(197, 195), note='Our explanation: the book sets it on one note, and the voice falls where it prints its sign.')]
        + ps117 + [
        R('Deinde submisse legendo subjungatur Antiphona:', 'Then let the antiphon be added, read in a low voice:', B(199, 197), sh='Then the antiphon is added, read in a low voice:'),
        T('Aperíte mihi portas justítiæ, ingréssus in eas confitébor Dómino: hæc porta Dómini, justi intrábunt in eam.',
          'Open ye to me the gates of justice: I will go in to them, and give praise to the Lord. This is the gate of the Lord, the just shall enter into it.', B(200, 197), lab='Ant.'),
    ], AS)

    # 8 ------------------------------------------------------------ at the grave
    FN = 'fill=no'
    PS41, PS138 = psalm(41, end=''), psalm(138, end='')
    if not a:
        next(l for l in PS41 if 'ínvocat' in l['la'])['fix'] = 'The book prints “invócat”.'
        next(l for l in PS41 if 'Fuérunt' in l['la'])['fix'] = 'The book prints “Fuerunt”, without the accent.'
        next(l for l in PS138 if 'útero' in l['la'])['fix'] = 'The book prints “utero”, without the accent.'
        next(l for l in ps117 if 'tu, exaltábo' in l['la'])['note'] = 'The book has no “et” before “exaltábo te” here; its edition of 1913 has it (p. 199), and so has the Breviary of 1924 (p. 24).'
    GR, GRN, GRAD = 'The fifteen Gradual Psalms (Psalms 119 to 133)', ('The Processional names these psalms only; the words are those of the Breviary of ‹1909¦1924›. The Breviary puts versicles and prayers after every five of them (‹1909, vol. 1, pp. 158*–159*¦1924, pp. 139*–140*›); '
        'the Cæremoniale of 1869 (n. 335, p. 86) says that they are said without these when the Viaticum is carried, each psalm ending with Glória Patri, “item in Officio Sepulturæ Fratrum” (likewise in the Office of the burial of the friars). The rubric here says that each psalm is ended with Réquiem.'), []
    for n in range(119, 134):
        GRAD += sick_psalms.psalm(B('1913', '1930'), n, GR, pick(GRN) if n == 119 else '') + [T('Réquiem ætérnam dona eis‹¦,› Dómine: ⁎ et lux perpétua lúceat eis.', 'Eternal rest give to them, O Lord: ⁎ and let perpetual light shine upon them.', B(230, 229), ve=1, help=1, ref=1, fold=GR)]
    part('sep', '', 'At the grave', [
        R('Cum ad tumulum pervenerint, Sacerdos et Ministri ordinent se ad caput fossæ modo supradicto; vel aliter, secundum aptitudinem loci, prout commode poterunt. Conventus vero ordinet se, sicut loci et temporis opportunitas permiserit.',
          'When they have come to the grave, let the priest and the ministers take their places at the head of it in the way given above; or otherwise, as the place is fit for it and as they conveniently can. And let the community take its place as the place and the time allow.', B(200, 198),
          sh='When they have come to the grave, the priest and the ministers take their places at the head of it in the way given above; or otherwise, as the place is fit for it and as they conveniently can. The community takes its place as the place and the time allow.'),
        R('Deinde Sacerdos Officium peragens, Ministris sibi respondentibus, legendo dicat Orationes cum Psalmis et Antiphonis infra scriptis. Alii vero Sacerdotes, qui Libellos tenent, dicant eadem per se silenter.',
          'Then let the priest who carries out the Office say, reading, the prayers with the psalms and antiphons written below, the ministers answering him. Let the other priests, who hold the books, say the same silently by themselves.', B(200, 198),
          sh='The priest who carries out the Office says, reading, the prayers with the psalms and antiphons that follow, and the ministers answer him. The other priests, who hold the books, say the same silently by themselves.'),
        R('Ceteri autem Fratres, qui Libellos non habent, bini et bini dicant Psalmos Pœnitentiales, terminando quemlibet Psalmum per ‹*Réquiem.*;¦*Réquiem,*› et si necesse fuerit, addant quindecim Psalmos Graduales, vel omnes, vel aliquos ex eis.',
          'Let the other friars, who have no books, say the Penitential Psalms two by two, ending each psalm with *Eternal rest*; and if need be, let them add the fifteen Gradual Psalms, either all or some of them.', B(200, 198),
          sh='The other «friars», who have no books, say the Penitential Psalms two by two, ending each psalm with *Réquiem ætérnam;* and if need be, they add the fifteen Gradual Psalms, either all or some of them.'),
        dict(k='S', ed=B('1913', '1930'), src=src((6, 13)), ref=1)] + GRAD + [
        R('Finita Antiphona ‹*Aperíte.*,¦*Aperíte,*› Sacerdos dicat:', 'When the antiphon *Open* is finished, let the priest say:', B(200, 198), sh='When the antiphon *Aperíte* is finished, the priest says:'),
        orem(B(200, 198)),
        L('P', 'Piæ recordatiónis afféctu, Fratres caríssimi, commemoratiónem fácimus {cari nostri, quem|caræ nostræ, quam} Dóminus de tentatiónibus hujus ‹sæculi¦sǽculi› assúmpsit: obsecrántes misericórdiam Dei nostri, ut ipse ei tribúere dignétur plácidam et quiétam mansiónem, et remíttat omnes lúbricæ temeritátis offénsas; '
               'ut concéssa vénia plenæ indulgéntiæ, quidquid in hoc ‹sæculo¦sǽculo› próprio vel aliéno reátu delíquit, totum ineffábili pietáte sua déleat et abstérgat. ' + XT,
          'With loving and devout remembrance, dearest brethren, we make memory of our dear {brother|sister}, whom the Lord hath taken up out of the temptations of this world: beseeching the mercy of our God, that he would vouchsafe to grant {him|her} a peaceful and quiet dwelling-place, and forgive all the offences of wanton rashness; '
          'that, granting the pardon of a full forgiveness, he may in his unspeakable loving-kindness blot out and wipe away whatever sin {he|she} hath committed in this world, by {his|her} own guilt or by another’s. ' + XTE, B(200, 198)),
        am(B(200, 198)),
        short(B('He says the antiphon and the psalm:', 'He says the psalm:'), B(200, 198))] + ([T('Ingrédiar.', 'I shall go over.', 200, lab='Ant.')] if a else []) + PS41 + [
        R('Finito Psalmo ‹dic.¦dicitur› Ant.', 'When the psalm is finished, the antiphon is said.', B(201, 199), sh='When the psalm is finished, the antiphon is said:'),
        T('Ingrédiar in domum tabernáculi admirábilis usque ad domum Dei.', 'I shall go over into the house of the wonderful tabernacle, even to the house of God.', B(201, 199), lab='Ant.',
          note=None if a else 'The edition of 1930 does not print the beginning of this antiphon before the psalm, as it does with the two that follow.'),
        R('Deinde Sacerdos dicat:', 'Then let the priest say:', B(201, 199), sh='Then the priest says:'),
        orem(B(201, 199)),
        L('P', 'Obsecrámus misericórdiam tuam, omnípotens ætérne Deus, qui hóminem ad imáginem tuam creáre dignátus es: ut ánimam {fámuli tui, quem|fámulæ tuæ, quam} hodiérna die a rebus humánis éximi, et ad te accersíri voluísti, blande et misericórditer suscípias: non ei dominéntur umbræ mortis, nec cóntegat {eum|eam} chaos et calígo tenebrárum; '
               'sed {exútus|exúta} ómnium críminum labe, in sinu Abrahæ ‹patriárchæ¦Patriárchæ› {collocátus|collocáta}, locum lucis et refrigérii se {adéptum|adéptam} esse gáudeat: ut, cum dies Judícii advénerit, cum Sanctis et Eléctis tuis {eum|eam} resuscitári júbeas. ' + XT,
          'We beseech thy mercy, almighty and everlasting God, who didst vouchsafe to create man after thine own image: that thou wouldst gently and mercifully receive the soul of ' + SRVE + ', whom thou hast willed this day to be taken from the things of men and called to thyself: let not the shadows of death have dominion over {him|her}, nor the abyss and gloom of darkness cover {him|her}; '
          'but, freed from the stain of every crime, and set in the bosom of the patriarch Abraham, may {he|she} rejoice that {he|she} hath gained a place of light and refreshment: that, when the day of Judgment cometh, thou mayest bid {him|her} rise again with thy Saints and Elect. ' + XTE, B((201, 202), (199, 200))),
        am(B(202, 200)),
        R('Dicta hac Oratione, Sacerdos aspergat Corpus Aqua benedicta, postea fossam; deinde thurificet utrumque, et dicat Ant. ‹*Hæc réquies.* et Ps. 131. *Meménto,* etc.¦*Hæc réquies,* et Ps. 131 *Meménto,* etc.›',
          'When this prayer has been said, let the priest sprinkle the body with holy water, and afterwards the grave; then let him incense both, and say the antiphon *This is my rest*, and Psalm 131, *Lord, remember*, etc.', B(202, 200),
          sh='When this prayer has been said, the priest sprinkles the body with holy water, and afterwards the grave; then he incenses both, and says the antiphon *Hæc réquies* and Psalm 131. Two of those who carried the body go down into the grave to receive the body, and '
           'two stay to let it down. While the psalm is being said they let it down, and lay it on its back, the feet set towards the east, or towards the south, as the grave lies. When this has been done, those who had gone down into the grave come out.'),
        R('Duo autem ex his, qui Corpus portaverunt, descendant in fossam, ad Corpus suscipiendum, et duo remaneant ad deponendum; et cum dicitur Ps. ‹*Meménto.*,¦*Meménto,*› deponant illud, et collocent supinum, positis pedibus ad Orientem, vel ad Meridiem, secundum fossæ dispositionem. Quo facto, egrediantur qui descenderant in fossam.',
          'Let two of those who carried the body go down into the grave to receive the body, and two stay to let it down; and while the psalm *Lord, remember* is being said, let them let it down, and lay it on its back, the feet set towards the East, or towards the South, as the grave lies. When this has been done, let those who had gone down into the grave come out.', B(202, 200), sh=''),
        T('Hæc réquies.', 'This is my rest.', B(202, 200), lab='Ant.')]
        + psalm(131, end='') + [
        T('Hæc réquies mea in ‹sæculum sæculi¦sǽculum sǽculi›: hic habitábo quóniam elégi eam.', 'This is my rest for ever and ever: here will I dwell, for I have chosen it.', B(203, 201), lab='Ant.'),
        R('Deinde dicat Sacerdos:', 'Then let the priest say:', B(203, 201), sh='Then the priest says:'),
        orem(B(203, 201)),
        L('P', 'Deus, apud quem mortuórum spíritus vivunt, et in quo Electórum ánimæ, depósito carnis ónere, plena felicitáte lætántur: præsta supplicántibus nobis, ut ánima ' + SRV + ' quæ temporáli, per corpus, hujus lúminis cáruit visu, ætérnæ illíus lucis solátio potiátur; non eam torméntum mortis attíngat, non dolor horréndæ visiónis affíciat, '
               'non pœnális timor excrúciet, non reórum próxima caténa constríngat: sed concéssa sibi vénia delictórum ómnium, optátæ quiétis consequátur gáudia repromíssa. Per Christum Dóminum nostrum.',
          'O God, with whom the spirits of the dead do live, and in whom the souls of the Elect, having laid down the burden of the flesh, rejoice in full happiness: grant to us thy suppliants, that the soul of ' + SRVE + ', which through the body hath lost the sight of this passing light, may possess the comfort of that light which is eternal; '
          'let not the torment of death touch it, nor the pain of the horrible vision afflict it, nor the fear of punishment torture it, nor the chain that is close upon the guilty bind it; but, being granted the forgiveness of all its sins, may it obtain the promised joys of the rest for which it longeth. Through Christ our Lord.', B(203, 201)),
        am(B(203, 201)),
        R('Finita Oratione, Sacerdos inchoans Ant. ‹*De terra plasmásti me.*, et Psalmum 138. *Dómine, probásti me.*,¦*De terra plasmásti me,* et Psalmum 138 *Dómine, probásti me,*› projiciat terram super Corpus. Quo facto, qui ad hoc constituti sunt, operiant illud humo, vel claudant monumentum. '
          'Sacerdos vero prosequendo Psalmum inceptum, elonget se paululum a fossa cum Ministris ante se ordinatis, prout commode poterunt.',
          'When the prayer is finished, let the priest, beginning the antiphon *Out of the earth thou didst form me*, and Psalm 138, *Lord, thou hast proved me*, throw earth upon the body. When this has been done, let those who are appointed for it cover it with earth, or close the tomb. '
          'And let the priest, as he goes on with the psalm he has begun, withdraw a little from the grave, with the ministers in order before him, as they conveniently can.', B(204, 202),
          sh='When the prayer is finished, the priest, beginning the antiphon *De terra plasmásti me* and Psalm 138, throws earth upon the body. When this has been done, those who are appointed for it cover it with earth, or close the tomb. The priest, as he goes on with the '
           'psalm he has begun, withdraws a little from the grave, with the ministers in order before him, as they conveniently can.',
          fix=None if a else 'The book prints “et Psalmus 138”.'),
        T('De terra plasmásti me.', 'Out of the earth thou didst form me.', B(204, 202), lab='Ant.')]
        + PS138 + [
        T('De terra plasmásti me et carne induísti me, Redémptor meus, Dómine: resúscita me in novíssimo die.', 'Out of the earth thou didst form me, and with flesh thou didst clothe me, O Lord my Redeemer: raise me up again on the last day.', B(205, 203), lab='Ant.'),
        R('Postea Sacerdos dicit Orationem.', 'Afterwards the priest says the prayer.', B(205, 203), sh='Afterwards the priest says the prayer:'),
        orat(B(205, 203)),
        L('P', 'Orémus, Fratres caríssimi, pro spíritu {cari nostri, quem|caræ nostræ, quam} Dóminus de láqueo hujus ‹sæculi¦sǽculi› liberáre dignátus est, cujus corpúsculum hódie sepultúræ tráditur: ut {eum|eam} píetas Dómini in sinu Abrahæ, Isaac et Jacob collocáre dignétur; ut cum dies Judícii advénerit, inter Sanctos et Eléctos suos {eum|eam} '
               'in parte déxtera {collocándum|collocándam} resuscitári fáciat: præstánte Dómino nostro Jesu Christo, qui cum Patre et Spíritu ‹sancto¦Sancto› vivit et regnat Deus per ómnia ‹sæcula¦sǽcula› sæculórum.',
          'Let us pray, dearest brethren, for the spirit of our dear {brother|sister}, whom the Lord hath vouchsafed to set free from the snare of this world, whose poor body is this day given to burial: that the loving-kindness of the Lord may vouchsafe to place {him|her} in the bosom of Abraham, Isaac and Jacob; and, when the day of Judgment cometh, may raise {him|her} up '
          'to be set on the right hand among his Saints and Elect: by the grace of our Lord Jesus Christ, who with the Father and the Holy Ghost liveth and reigneth, God, world without end.', B(205, 203)),
        am(B(205, 203)),
        R('Hac Oratione finita (vel alia quacumque de subsequentibus, cum aliquam addere oportuerit); si Corpus humatum fuerit, intermissis ceteris, Sacerdos dicat Orationem: ‹*Débitum humáni.*, ut infra, pag. 207.¦*Débitum humáni,* ut infra, pag. 205.›',
          'When this prayer is finished (or any other of those that follow, when it was fitting to add one), if the body has been covered with earth, let the priest leave out the rest and say the prayer *Fulfilling, after the custom*, as below, p. ‹207¦205›.', B((205, 206), 204),
          sh='[[fill=no|When it is fitting, the priest adds one or other of the prayers that follow. But if the body has been covered with earth, he leaves out the rest and says the prayer *Débitum humáni,* the last of them:]][[fill=yes|The body has been covered with earth. '
           'The priest leaves out the rest and says the prayer *Débitum humáni:*]]'),
        orem(B(206, 204), FN),
        L('P', 'Deus, vitæ dator et humanórum córporum reparátor, qui te a peccatóribus exorári voluísti: exáudi preces quas speciáli devotióne, pro ánima ' + SRV + ' tibi lacrimabíliter fúndimus; ut liberáre eam ab inferórum cruciátibus, et collocáre inter ágmina Sanctórum tuórum dignéris; veste quoque cælésti et stola immortalitátis índui, et Paradísi amœnitáte confovéri júbeas. Per Christum Dóminum nostrum.',
          'O God, giver of life and restorer of human bodies, who hast willed to be entreated by sinners: hear the prayers which with special devotion, and with tears, we pour forth to thee for the soul of ' + SRVE + '; vouchsafe to deliver it from the torments of hell, and to set it among the hosts of thy Saints; and bid it be clothed with the heavenly garment and the robe of immortality, and be cherished in the loveliness of Paradise. Through Christ our Lord.', B(206, 204), FN),
        am(B(206, 204), FN),
        orem(B(206, 204), FN),
        L('P', 'Deus, qui humanárum animárum ætérnus amátor es, ánimam ' + SRV + ', quæ veram, dum in córpore manéret, ténuit fidem, ab omni cruciátu inferórum redde extórrem: ut segregáta ab infernálibus claustris, Sanctórum mereátur adunári consórtiis. Per Christum Dóminum nostrum.',
          'O God, who art the eternal lover of the souls of men, make the soul of ' + SRVE + ', which held the true faith while it dwelt in the body, a stranger to every torment of hell: that, set apart from the prisons of hell, it may be found worthy to be made one with the company of the Saints. Through Christ our Lord.', B(206, 204), FN),
        am(B(206, 204), FN),
        orem(B(206, 204), FN),
        L('P', 'Deus, qui justis supplicatiónibus semper præsto es, qui pia vota dignáris intuéri, qui universórum es Cónditor et Redémptor, misericórdia quoque peccatórum, et tuórum beatitúdo justórum: da {fámulo tuo|fámulæ tuæ}, cujus depositióni hódie offícium humanitátis exhibémus, cum Sanctis et Eléctis tuis beáti múneris portiónem, '
               '{eúmque|eámque} a corpóreis néxibus {absolútum|absolútam} in resurrectiónem Electórum tuórum fácias præsentári. Per Christum Dóminum nostrum.',
          'O God, who art ever ready to hear just supplications, who dost vouchsafe to look upon devout desires, who art the Maker and Redeemer of all, the mercy of sinners also, and the blessedness of thy just: grant to ' + SRVE + ', to whose burial we render this day the office of humanity, a share in the blessed gift with thy Saints and Elect; '
          'and cause {him|her}, loosed from the bonds of the body, to be brought before thee in the resurrection of thine Elect. Through Christ our Lord.', B(206, 204), FN),
        am(B(206, 204), FN),
        orem(B(206, 204), FN),
        L('P', 'Temeritátis quidem est, Dómine, ut homo hóminem, mortális mórtuum, cinis cínerem tibi, Dómino Deo nostro, áudeat commendáre; sed quia terra súscipit terram, et pulvis convértitur in púlverem, donec omnis caro in suam redigátur oríginem: inde tuam, piíssime Pater, lacrimabíliter‹ quæsumus ¦, quǽsumus, ›pietátem, ut hujus ' + SRV + ' ánimam, '
               'quam de hujus mundi vorágine cœnulénta ducis ad Pátriam, Abrahæ amíci tui sinu recípias, et refrigérii rore perfúndas: sit ab æstuántis gehénnæ truci incéndio segregáta et beátæ requiéi, te donánte, conjúncta: et si quæ illi sunt, Dómine, dignæ cruciátibus culpæ, tu ei grátia mitíssimæ lenitátis indúlge; nec peccáti recípiat vicem, sed indulgéntiæ tuæ piam séntiat bonitátem: '
               'cumque, finíto mundi término, supérnum cunctis illúxerit regnum, Sanctórum ómnium ‹cœtibus¦cœ́tibus› {aggregátus|aggregáta}, cum Eléctis tuis resúrgat in parte déxtera {collocándus|collocánda}: Per Christum Dóminum nostrum.',
          'It is indeed rashness, O Lord, that man should dare to commend man, a mortal one dead, ashes ashes, to thee, the Lord our God; but because earth receiveth earth, and dust is turned to dust, until all flesh is brought back to that whence it came: therefore with tears we beseech thy loving-kindness, most tender Father, that thou wouldst receive the soul of this ' + SRVE + ', '
          'which thou leadest out of the miry whirlpool of this world to its Fatherland, into the bosom of Abraham thy friend, and bathe it in the dew of refreshment: let it be parted from the cruel fire of burning hell, and by thy gift be joined to the blessed rest; and if there is in it any guilt, O Lord, that deserveth torments, do thou forgive it by the grace of thy most gentle clemency; '
          'let it not receive the return of its sin, but feel the tender goodness of thy forgiveness; and when the end of the world is come, and the kingdom from on high shineth upon all, may {he|she}, joined to the assemblies of all the Saints, rise again with thine Elect, to be set on the right hand. Through Christ our Lord.', B((206, 207), (204, 205)), FN),
        am(B(207, 205), FN),
        short('If the body has been covered with earth, the priest leaves out the rest and says:', B((205, 206), 204), FN),
        orem(B(207, 205)),
        L('P', 'Débitum humáni córporis sepeliéndi offícium fidélium more compléntes, Deum cui ómnia vivunt fidéliter deprecémur, ut hoc Corpus {cari nostri|caræ nostræ} a nobis in infirmitáte sepúltum, in órdine Sanctórum suórum resúscitet; et ejus spíritum Sanctis ac fidélibus suis aggregári júbeat, cum quibus inenarrábili glória et perénni felicitáte pérfrui mereátur: '
               'præstánte Dómino nostro Jesu Christo, qui cum Patre et Spíritu ‹sancto¦Sancto› vivit et regnat Deus‹ ¦, ›per ómnia ‹sæcula¦sǽcula› sæculórum.',
          'Fulfilling, after the custom of the faithful, the duty of burying the human body, let us faithfully beseech God, unto whom all things live: that this body of our dear {brother|sister}, buried by us in weakness, he would raise up again in the order of his Saints; and that he would bid {his|her} spirit be joined to his Saints and faithful ones, '
          'with whom may {he|she} be found worthy to enjoy unspeakable glory and unending happiness: by the grace of our Lord Jesus Christ, who with the Father and the Holy Ghost liveth and reigneth, God, world without end.', B(207, 205),
          fix=None if a else 'The book prints “perénni facilitáte”, a misprint for “felicitáte”, which its older edition of 1913 has (p. 207).'),
        am(B(207, 205)),
    ], AS)

    # 9 ------------------------------------------------------------ Clementissime
    def clem(c, **o):
        return [
            T('Clementíssime Dómine, qui pro nostra miséria ab impiórum mánibus mortis supplícium pertulísti: líbera ánimam {ejus|ejus} ab inférni vorágine, et de minístris tartáreis miserátor absólve: et cuncta ejus peccáta oblivióne perpétua dele: eámque ad lucem tuam Angeli trahant, Paradisíque jánuam introdúcant:',
              'Most merciful Lord, who for our misery didst suffer at the hands of the wicked the punishment of death: deliver {his|her} soul from the whirlpool of hell, and in thy compassion set it free from the ministers of hell; and blot out all {his|her} sins in everlasting forgetfulness; and let the Angels draw it to thy light, and lead it in at the gate of Paradise:',
              B((207, 208), (205, 206)), c, lab='Ant.', **o),
            R('Cantores', 'The cantors', B(208, 206), c, sh='The cantors:', **o),
            T('Ut dum corpúsculum púlveri tráditur,', 'That, while this poor body is given to the dust,', B(208, 206), c, **o),
            R('Conventus', 'The community', B(208, 206), c, sh='The community:', **o),
            T('Ad æternitátem perdúcant.', 'They may bring it to eternity.', B(208, 206), c, **o),
            R('Omnes genua ‹flectant.¦flectant›', 'Let all kneel‹.¦›', B(208, 206), c, sh='All kneel:', **o),
            T('Dómine‹ ¦, ›miserére super {peccatóre|peccatríce}.', 'Lord, have mercy on a {sinner|sinner}.', B((208, 209), 206), c, **o)]
    EF = 'dead=extf'
    FC = 'If Clementíssime is sung, for some persons to whom the Order is more bound'
    THN = 'The book prints “ánimas eórum” here, and “ánimam ejus” at the absolutions (‹p. 196¦p. 194›).'
    fc = dict(ref=1, fold=FC)
    part('cle', '', 'The last antiphon and prayer at the grave', [
        R('Prædicta Oratione finita, Cantor alta voce incipiat Antiphonam ‹*Clementíssime.*,¦*Clementíssime,*› et Conventus eam prosequatur. In fine vero Antiphonæ, cum inchoabitur ‹*Dómine miserére.*,¦*Dómine, miserére,*› omnes flectant genua; et dicto ‹*Super peccatóre.*,¦*Super peccatóre,*› surgant.',
          'When this prayer is finished, let the Cantor begin the antiphon *Most merciful* in a raised voice, and let the community go on with it. And at the end of the antiphon, when *Lord, have mercy* is begun, let all kneel; and when *On a sinner* has been said, let them rise.', B(207, 205), 'dead=rel',
          sh='When this prayer is finished, the Cantor begins this antiphon in a raised voice, and the community goes on with it. At the end of the antiphon, when *Dómine, miserére* is begun, all kneel; and when *Super {peccatóre|peccatríce}* has been said, they rise:')] + clem('dead=rel') + [
        R('Finita prædicta Antiphona, Sacerdos subjungat:', 'When this antiphon is finished, let the priest add:', B(209, 207), 'dead=rel', sh='When this antiphon is finished, the priest adds:')]
        + porta(B(209, 207), 'dead=rel', many=1, note=THN) + dom(B(209, 207), 'dead=rel') + [orem(B(209, 207), 'dead=rel')] + satis(B(209, 207), 'dead=rel') + [
        R('Quando igitur prædicta Antiphona non cantatur, finita Oratione *Débitum,* etc., dicat Sacerdos alta voce *Pater noster.*', 'When therefore the aforesaid antiphon is not sung, then, when the prayer *Fulfilling*, etc., is finished, let the priest say in a raised voice *Our Father.*', B(211, 209), EF, sh=''),
        R('Quo audito, intermissis his quæ dicebant, omnes in silentio illud dicant, et Sacerdos, eo finito, alta voce subjungat:', 'When they hear this, let all break off what they were saying, and say it in silence; and when it is finished let the priest add in a raised voice:', B(211, 209), EF,
          sh='The antiphon *Clementíssime* is not sung for one from outside. When the prayer *Débitum humáni* is finished, the priest says in a raised voice *Pater noster.* When they hear this, all break off what they were saying, and say it in silence:'),
        pater(EF), short('When it is finished, the priest adds in a raised voice:', B(211, 209), EF)] + ne(B(211, 209), EF) + porta(B(211, 209), EF, com=0) + dom(B(211, 209), EF) + [
        R('*Orémus. Satisfáciat tibi,* etc., ut supra notatum ‹est, pag. 209.¦est pag. 207.›', '*Let us pray. May the prayer*, etc., as noted above, p. ‹209¦207›.', B(211, 209), EF, sh=''), orem(B(209, 207), EF, ref=1)] + satis(B(209, 207), EF, lay=1, ref=1) + [
        R('Prædicta Oratione finita, Cantor alta voce incipiat Antiphonam ‹*Clementíssime.*,¦*Clementíssime,*› et Conventus eam prosequatur. In fine vero Antiphonæ, cum inchoabitur ‹*Dómine miserére.*,¦*Dómine, miserére,*› omnes flectant genua; et dicto ‹*Super '
           'peccatóre.*,¦*Super peccatóre,*› surgant.', 'When this prayer is finished, let the Cantor begin the antiphon *Most merciful* in a raised voice, and let the community go on with it. And at the end of the antiphon, when *Lord, have mercy* is begun, let all kneel; and when *On a sinner* has been said, let them rise.', B(207, 205), EF,
          sh='The antiphon may be sung for some persons to whom the Order is more bound, when special devotion calls for it; yet this is not to be done lightly. When the prayer *Débitum humáni* is finished, the Cantor begins it in a raised voice, and the community goes on '
           'with it. At the end of the antiphon, when *Dómine, miserére* is begun, all kneel; and when *Super {peccatóre|peccatríce}* has been said, they rise. The *Pater noster* above is said when the antiphon is not sung.', **fc)] + clem(EF, **fc) + [
        R('Finita prædicta Antiphona, Sacerdos subjungat:', 'When this antiphon is finished, let the priest add:', B(209, 207), EF, sh='When this antiphon is finished, the priest adds:', **fc)] + porta(B(209, 207), EF, many=1, **fc) + dom(B(209, 207), EF, **fc) + [orem(B(209, 207), EF, **fc)] + satis(B(209, 207), EF, lay=1, **fc), AS)

    # 10 ----------------------------------------------------------- the return
    FD = 'If the Miserére is finished before the «friars» come into the choir: De profúndis'
    part('red', '', 'The return to the choir', [
        R('Hac Oratione finita Cantor incipiat Psalmum ‹*Miserére.* hoc¦*Miserére,* hoc› modo:', 'When this prayer is finished, let the Cantor begin the psalm *Have mercy* in this way:', B(209, 207), sh=''),
        R('Et Fratres ipsum prosequendo revertantur in Chorum eo ordine quo venerunt: ita tamen, ut illi quatuor, qui Corpus portaverunt, post Conventum immediate sequantur in utroque Choro, hinc et inde, et post eos sequatur Diaconus, et post eum Sacerdos.',
          'And let the friars, as they go on with it, return to the choir in the order in which they came; yet so that the four who carried the body follow immediately after the community, in the two sides of the choir, on either hand, and after them let the deacon follow, and after him the priest.', B(210, 208),
          sh='When this prayer is finished, the Cantor begins the psalm *Miserére,* as it is noted in the book; and the «friars», as they go on with it, return to the choir in the order in which they came. '
           '[[dead=rel|But the four who carried the body follow immediately after the community, in the two sides of the choir, on either hand; after them the deacon, and after him the priest.]][[dead=extf|After the community follows the deacon, and after him the priest.]]')]
        + psalm(50, ref=1) + [
        R('Si antequam Fratres in Chorum venerint, finitus fuerit Ps. ‹*Miserére.*, addatur¦*Miserére,* addatur› Ps. *De profúndis.*', 'If the psalm *Have mercy* is finished before the friars come into the choir, let the psalm *Out of the depths* be added.', B(210, 208), fold=FD, sh='If the psalm *Miserére* is finished before the «friars» come into the choir, the psalm *De profúndis* is added:')]
        + psalm(129, ref=1, fold=FD) + [
        R('Cum autem ad Chorum pervenerint, aliis euntibus ad loca sua, et Stolas ac Libellos deponentibus, Sacerdos ante gradus Presbyterii eat, et juxta eum ad dexteram Diaconus et Subdiaconus ad sinistram; deinde illi quatuor qui Corpus portaverunt, duo hinc, et duo inde; et juxta eos Acolythi, hinc et inde; '
          'et ‹juxta¦iuxta› Acolythos illi qui aquam et thuribulum portaverunt, similiter hinc et inde.',
          'When they have come to the choir, while the others go to their places and lay down the stoles and books, let the priest go before the steps of the presbytery, and beside him the deacon on the right and the subdeacon on the left; then the four who carried the body, two on one side and two on the other; and beside them the acolytes, on either side; '
          'and beside the acolytes those who carried the water and the thurible, likewise on either side.', B(210, 208),
          sh='When they have come to the choir, the others go to their places and lay down the stoles and books. The priest goes before the steps of the presbytery, and beside him the deacon on the right and the subdeacon on the left; then [[dead=rel|the four who carried the '
           'body, two on one side and two on the other; and beside them ]]the acolytes, on either side; and beside the acolytes those who carried the holy water and the thurible, likewise on either side.'),
        R('Finito Psalmo ‹*Miserére.* vel *De profúndis.*,¦*Miserére,* vel *De profúndis,*› cum ipsum addere oportuerit, et terminato per ℣. ‹*Réquiem ætérnam.*,¦*Réquiem ætérnam,*› Conventus prosternat se super formas; et Sacerdos cum ceteris, qui ibi sunt, prosternat se super gradus Presbyterii, '
          'et dicto ‹*Réquiem.* absque *Kyrie eléison.* dicant omnes in silentio *Pater noster.*,¦*Réquiem,* absque *Kýrie, eléison,* dicant omnes in silentio *Pater noster,*› quo finito Sacerdos erectus solus dicat alta voce:',
          'When the psalm *Have mercy*, or *Out of the depths*, if it was fitting to add it, is finished, and ended with the ℣. *Eternal rest*, let the community prostrate over the forms; and let the priest, with the others who are there, prostrate over the steps of the presbytery; and when *Eternal rest* has been said, let all say the *Our Father* in silence, without *Lord, have mercy*; '
          'and when it is finished let the priest, rising up alone, say in a raised voice:', B(210, 208),
          sh='When the psalm *Miserére* (or *De profúndis,* if it was fitting to add it) is finished, and ended with ℣. *Réquiem ætérnam,* the community prostrates over the forms; and the priest, with the others who are there, prostrates over the steps of the presbytery. '
           'Without *Kýrie, eléison* all say in silence:'),
        pater(),
        short('When it is finished, the priest, rising up alone, says in a raised voice:', B(210, 208))]
        + ne(B(210, 208)) + [
        L('V', 'In memória ætérna erunt justi.', 'The just shall be in everlasting remembrance.', B(210, 208)), L('A', 'Ab auditióne mala non timébunt.', 'They shall not fear the evil hearing.', B(210, 208)),
        L('V', 'Dómine‹ ¦, ›exáudi oratiónem meam.', 'O Lord, hear my prayer.', B(210, 208)), L('A', 'Et clamor meus ad te véniat.', 'And let my cry come unto thee.', B(210, 208))]
        + dom(B(210, 208)) + [orem(B(210, 208)),
        L('P', 'Absólve, Dómine, ánimam ' + SRV + ' et ánimas famulórum, famularúmque tuárum, ab omni vínculo delictórum † ut in resurrectiónis glória inter Sanctos et Eléctos tuos resuscitáti respírent: Per Christum Dóminum nostrum.',
          'Absolve, O Lord, the soul of ' + SRVE + ', and the souls of thy servants and handmaids, from every bond of their sins: that, raised up again in the glory of the resurrection, they may live anew among thy Saints and Elect. Through Christ our Lord.', B(210, 208)),
        am(B(210, 208))] + rip(B(210, 209)) + [
        R('Deinde Sacerdos prosternat se ut prius, et omnes dicant in silentio ‹*Pater noster.*,¦*Pater noster,*› et facto signo a Prælato, surgant.', 'Then let the priest prostrate as before, and let all say the *Our Father* in silence; and when the Prelate gives the signal, let them rise.', B(211, 209),
          sh='Then the priest prostrates as before, and all say in silence:'),
        pater(),
        short('When the Prelate gives the signal, they rise.', B(211, 209)),
        R('Quod si aliqua Hora immediate dicenda fuerit, dicto ℣. ‹*Requiéscant in pace.* fiat¦*Requiéscant in pace,* fiat› signum a Prælato, et dicto ‹*Pater noster.* inchoetur¦*Pater noster,* inchoetur› Hora.',
          'But if some Hour is to be said immediately, let the Prelate give the signal when the ℣. *May they rest in peace* has been said, and when the *Our Father* has been said let the Hour be begun.', B(211, 209),
          sh='If some Hour is to be said immediately, the Prelate gives the signal when ℣. *Requiéscant in pace* has been said; and when the *Pater noster* has been said, the Hour is begun.'),
        R('¶ Quæ circa sepulturam Fratris supra notata sunt, ubi commode non possunt servari plenarie, propter paucitatem Fratrum, minuatur de solemnitate notata, et fiat prout Prælato videbitur faciendum.',
          '¶ Where the things noted above about the burial of a friar cannot conveniently be observed in full, because the friars are few, let the solemnity here described be lessened, and let it be done as the Prelate shall think fit.', B(211, 209), fold='If the «friars» are too few for all this',
          sh='Where the things noted above about the burial of {a friar|a sister} cannot conveniently be observed in full, because the «friars» are few, the solemnity described here is lessened, and it is done as the Prelate thinks fit.'),
    ], AS)
    # 11 ----------------------------------------------------------- the Office of burial of those from outside
    B24 = 'Breviarium 1924, p. 13 (pdf 91)'
    FO = 'Psalm 150, which stands under this antiphon in the Lauds of the Dead of this book'
    OM = lambda p, c='', **o: T('Omnis spíritus laudet Dóminum.', 'Let every spirit praise the Lord.', p, c, lab='Ant.', **o)

    def omnis(lay):
        """the psalm sung on the way to the grave of one from outside, or of a child"""
        if a:
            out = psalm(148, ref=1, end='') + psalm(149, ref=1, end='') + psalm(150, ref=1)
            out[0]['note'] = 'The rubric names Psalm 148 and sends to the Lauds of the Dead. There (pp. 269–271) Psalms 148, 149 and 150 are sung under this one antiphon, which is taken from Psalm 150, and end with one “Réquiem”; so all three are given.'
        elif lay:
            out = psalm(148, ref=1, help=1)
            out[0]['note'] = ('The rubric names Psalm 148 by its number and its first words. The Lauds of the Dead of this edition, to which it sends, have only Psalm 150 under this antiphon (p. 268), as the Breviary of 1924 has (p. 163*); Psalm 148 stands nowhere in the book. '
                              'The edition of 1913 has the same rubric (p. 224), and in its Lauds of the Dead Psalms 148, 149 and 150 (pp. 269–271). In the burial of a child this edition prints “Ps. 148. Laudáte Dóminum in Sanctis ejus” (p. 226), which are the first words of Psalm 150. '
                              'The words of Psalm 148 here are those of the Breviary of 1924, p. 13; Psalm 150 is given below.')
            out += psalm(150, ref=1, fold=FO)
        else:
            out = psalm(150, ref=1)
            out[0]['fix'] = 'The book prints “Ps. 148. Laudáte Dóminum in Sanctis ejus”. These words are the beginning of Psalm 150, and Psalm 150 stands in the place to which the rubric sends (Lauds of the Dead, p. 268). The edition of 1913 has “148. Laudáte Dóminum de cælis” (p. 227).'
        return out
    LAY1 = 'The priest adds *Pater noster,* and all say it in silence:'
    part('exa', 'Officium Sepulturæ Extraneorum', 'The Office of burial of those from outside', [
        short('The priest says:', B(223, 221), note='The book prints no rubric before this prayer. In the burial of a friar or a sister the same prayer is said by the priest, without “Dóminus vobíscum” and “Orémus” (‹p. 193¦p. 191›).'),
        L('P', 'Non intres in judícium cum {servo tuo|ancílla tua}, Dómine, quóniam nullus apud te justificábitur homo, nisi per te ómnium peccatórum ei tribuátur remíssio: non ergo {eum|eam} tua judiciális senténtia premat, {quem|quam} tibi vera supplicátio fídei Christiánæ comméndat; '
               'sed, grátia tua illi succurrénte, mereátur evádere judícium ultiónis, {qui|quæ} dum víveret {insignítus|insigníta} est signáculo sanctæ Trinitátis. Per Christum Dóminum nostrum.',
          'Enter not into judgment with {thy servant|thy handmaid}, O Lord; for no man shall be justified before thee, unless thou grant him the forgiveness of all his sins: let not therefore the sentence of thy judgment weigh upon {him|her}, whom the true supplication of Christian faith commendeth to thee; '
          'but, by the help of thy grace, may {he|she} be found worthy to escape the judgment of vengeance, who in {his|her} lifetime was signed with the seal of the holy Trinity. Through Christ our Lord.', B(223, 221)),
        am(B(223, 221)),
        R('Deinde Cantor incipiat ℟. *Líbera me, Dómine.*', 'Then let the Cantor begin the ℟. *Deliver me, O Lord.*', B(223, 221), sh=''),
        R('Quod dum cantatur, Sacerdos corpus aspergat, et thurificet.', 'While this is being sung, let the priest sprinkle the body and incense it.', B(223, 221), sh='Then the Cantor begins the responsory *Líbera me, Dómine.* While it is being sung, the priest sprinkles the body and incenses it:'),
        lib(), dies(), resu(), trem(),
        R('¶ In Sepultura extraneorum, et in Exequiis super sepulcra mortuorum, in eorum Anniversario, ubi consuetum est, dicitur post ℣. ‹*Tremens.* et resumptionem *Dum véneris.* sequens¦*Tremens,* et resumptionem *Dum véneris,* sequens› ℣.',
          '¶ In the burial of those from outside, and in the exequies over the graves of the dead, on their anniversary, where it is the custom, the following verse is said after the ℣. *I am made to tremble* and the repeat *When thou shalt come.*', B(288, 285), ref=1, sh='Where it is the custom, this verse is said after ℣. *Tremens* and the repeat *Dum véneris:*'),
        reqv(note='The repeat after this verse is not printed with it. It is the one that the book names for the exequies at a grave (‹p. 303¦p. 301›).'),
        R('Finito ℟. et dicto ‹*Kyrie eléison,*¦*Kýrie, eléison,*› Sacerdos subjungat: *Pater noster.*', 'When the responsory is finished, and *Lord, have mercy* has been said, let the priest add: *Our Father.*', B(223, 221), sh='When the responsory is finished, the cantors begin, and the community goes on:'),
        kyrr(), kyr2(), short(LAY1, B(223, 221)), pater(), quod('When it is finished, the priest adds:')]
        + ne(B(223, 221), cut=1) + porta(B(223, 221), com=0) + dom(B(223, 221)) + [
        R('Deinde dicat unam ex sequentibus Orationibus ad libitum.', 'Then let him say one of the following prayers, as he chooses.', B(223, 222), sh='Then he says one of the following prayers, as he chooses (choose it in the Settings):'),
        orem(B(223, 222)),
        L('P', 'Deus, cui ómnia vivunt, et cui non péreunt moriéndo córpora nostra, sed mutántur in mélius † te súpplices deprecámur: ut quidquid ánima ' + SRV + ' vitiórum, ‹tuæque¦tuǽque› voluntáti contrárium, fallénte diábolo, et própria iniquitáte atque fragilitáte contráxit † tu pius et miséricors ábluas indulgéndo: Per Christum Dóminum nostrum.',
          'O God, unto whom all things live, and unto whom our bodies do not perish in dying, but are changed for the better, we humbly beseech thee: that whatever of vice, and of things contrary to thy will, the soul of ' + SRVE + ' hath contracted by the deceit of the devil, and by its own wickedness and frailty, thou in thy pity and mercy wouldst forgive and wash away. Through Christ our Lord.',
          B(223, 222), 'pra=a', note=FLEXA),
        am(B(223, 222), 'pra=a'),
        R('Alia Oratio‹.¦›', 'Another prayer‹.¦›', B(223, 222), 'pra=b', sh=''),
        L('P', 'Fac, ‹quæsumus¦quǽsumus›, Dómine, hanc cum {servo tuo defúncto|fámula tua defúncta} misericórdiam † ut factórum suórum in pœnis non recípiat vicem, {qui|quæ} tuam in votis ténuit voluntátem: et quia hic {illum|illam} vera fides junxit fidélium turmis † illic {eum|eam} miserátio tua sóciet Angélicis Choris: Per Christum Dóminum nostrum.',
          'Show, we beseech thee, O Lord, this mercy to {thy dead servant|thy dead handmaid}: that {he|she}, who in {his|her} desires held fast to thy will, may not receive in punishment the return of {his|her} deeds; and that, as here true faith joined {him|her} to the '
           'company of the faithful, so there thy mercy may give {him|her} fellowship with the choirs of Angels. Through Christ our Lord.',
          B((223, 224), 222), 'pra=b', note=FLEXA, fix=None if a else 'The book prints “Angélicis, Choris”.'),
        am(B(224, 222), 'pra=b'),
        R('Alia Oratio: ‹*Inclína, Dómine.*, vel si Sacerdos aut Episcopus fuerit: *Deus, qui inter Apostólicos.*, vel si fuerit Fœmina: *Quæsumus, Dómine, pro tua.*, ut supra, pag. 197.¦*Inclína, Dómine,* vel si Sacerdos aut Episcopus fuerit: *Deus, qui inter Apostólicos,* vel si fuerit Fœmina: *Quǽsumus, Dómine, pro tua,* ut supra, pag. 195.›',
          'Another prayer: *Incline, O Lord*; or, if he was a priest or a bishop: *O God, who among the apostolic*; or, if it was a woman: *We beseech thee, O Lord, according to thy*, as above, p. ‹197¦195›.', B(224, 222), 'pra=c', sh='')]
        + person(B([197] * 6, [195] * 6), 2, 'pra=c', rub=0, ref=1) + [am(B(197, 195), 'pra=c', ref=1),
        R('Responso ‹*Amen.*¦*Amen,*› Sacerdos incipit Antiphonam:', 'When *Amen* has been answered, the priest begins the antiphon:', B(224, 222), sh='When *Amen* has been answered, the priest begins the antiphon:',
          note='After a Mass for the dead the book gives other prayers “in the burial of those from outside” (‹pp. 290–291¦pp. 288–289›). They stand in the last section of this page.'),
        T('Omnis.', 'Let every.', B(224, 222), lab='Ant.', note='The book prints the whole antiphon here with its notes, and a double bar after this first word. In the Lauds of the Dead it is begun with this word before the psalm, and sung whole after it (‹pp. 269 and 271¦p. 268›).'),
        R('Et Cantor ‹Psal.¦Psalm.› 148. *Laudáte Dóminum de cælis,* etc., ut in Laudibus Defunct.; et sic proceditur ad locum Sepulturæ.', 'And the Cantor Psalm 148, *Praise ye the Lord from the heavens*, etc., as in Lauds of the Dead; and so they go to the place of burial.', B(224, 222),
          sh='The Cantor begins the psalm, and so they go to the place of burial. If some other procession is present, our procession must walk in the last place; and when it has come to the grave, it must stand together, apart from the others, as far as the place allows. '
           'When the body has been buried, they must return in the way in which they went out.'),
        R('Quando autem Defunctus est ad tumulum deferendus, si aliqua Processio præsens est, Processio nostra novissimo loco debet incedere; et cum ad tumulum pervenerit, quantum possibilitas loci patitur, seorsum ab aliis simul stare. Humato corpore, eo modo, quo exierunt, debent reverti.',
          'When the dead person is to be carried to the grave, if some other procession is present, our procession must walk in the last place; and when it has come to the grave, it must stand together, apart from the others, as far as the place allows. When the body has been buried, they must return in the way in which they went out.', B(222, 220), ref=1, sh='')]
        + omnis(1) + [OM(B(224, 222)),
        R('Finito Psalmo, et Antiphona, et dicto ‹*Kyrie eléison.*, Sacerdos¦*Kýrie, eléison,* Sacerdos› subjungit *Pater noster* et aspergit et thurificat corpus, et fossam; postea dicit:',
          'When the psalm and the antiphon are finished, and *Lord, have mercy* has been said, the priest adds *Our Father*, and sprinkles and incenses the body and the grave; afterwards he says:', B(224, 223), sh='When the psalm and the antiphon are finished, the cantors begin, and the community goes on:'),
        kyr2(), short('The priest adds *Pater noster,* and sprinkles and incenses the body and the grave:', B(224, 223)), pater(), short('Afterwards he says:', B(224, 223))]
        + ne(B(224, 223), cut=1) + porta(B(224, 223), com=0) + dom(B(224, 223)) + [
        R('et Orationes: ‹*Satisfáciat tibi, Dómine...* et *Deus, cujus miseratióne.*, ut supra. pag. 209.¦*Satisfáciat tibi, Dómine...* et *Deus, cujus miseratióne,* ut supra pag. 207.›', 'and the prayers *May the prayer*, and *O God, by whose mercy*, as above, p. ‹209¦207›.', B(224, 223), sh=''),
        orem(B(209, 207), ref=1)] + satis(B(209, 207), lay=1, ref=1) + [
        R('Et responso a Conventu ‹*Amen.* subjungat¦*Amen,* subjungat› Sacerdos:', 'And when the community has answered *Amen*, let the priest add:', B(224, 223), sh='When the community has answered *Amen,* the priest adds:')] + rip(B(224, 223)) + [
        R('Postea revertuntur ad Sacristiam modo quo supra.', 'Afterwards they return to the sacristy in the way given above.', B(224, 223), sh='Afterwards they return to the sacristy in the way given above.'),
        R('In aliquibus etiam Conventibus alia forma servatur, juxta consuetudinem terrarum, non improbanda, sed servanda; maxime, ubi cum Clericis et Religiosis communiter celebratur.',
          'In some convents another form is kept, according to the custom of the country, and it is not to be disapproved, but kept; above all where the burial is celebrated in common with clerics and religious.', B(224, 223), fold='Where another form is kept, by the custom of the country',
          sh='In some convents another form is kept, according to the custom of the country. It is not to be disapproved, but kept; above all where the burial is celebrated in common with clerics and religious.')], 'dead=ext')

    # 12 ----------------------------------------------------------- the burial of a child
    YC = 'conf=yes'
    HEB = 'The Hebdomadarian says in a raised voice *Pater noster,* and all say it in silence:'
    HEB2 = 'The Hebdomadarian says *Pater noster,* and all say it in silence:'
    part('par', 'Officium Sepulturæ Parvulorum', 'The Office of burial of little children', [
        R('Cum corpus Pueri in Ecclesia collocatum fuerit, Hebdomadarius voce mediocri, sine ‹*Dóminus vobíscum.* et sine *Orémus.* dicat¦*Dóminus vobíscum,* et sine *Orémus,* dicat› sequentem Orationem:',
          'When the body of the child has been set down in the church, let the Hebdomadarian say the following prayer in a moderate voice, without *The Lord be with you* and without *Let us pray*:', B(225, 223), sh='When the body of the child has been set down in the church, the Hebdomadarian says the following prayer in a moderate voice, without *Dóminus vobíscum* and without *Orémus:*'),
        orat(B(225, 223)),
        L('P', 'Deus omnípotens, Redémptor mundi, Dómine Jesu Christe, apud quem mortuórum spíritus vivunt, et in quo electórum ánimæ, depósito carnis ónere, plena felicitáte lætántur: grátias ágimus ineffábili pietáti, ac benignitáti tuæ, qua ánimam ' + SRV + ', imágine tua insignítam, pretióso sánguine tuo misericórditer redémptam, '
               'de misériis tenebrárum, et láqueis hujus ‹sæculi¦sǽculi› liberáre dignátus es, ut ætérnæ illíus tuæ lucis solátio fruerétur † et concéssa sibi vénia originális peccáti, per lavácrum regeneratiónis Spíritus ‹sancti¦Sancti› et renovatiónis, optáta quiétis consequerétur gáudia, ómnibus Sanctis et Eléctis tuis æternáliter repromíssa: '
               'Qui vivis et regnas Deus per ómnia ‹sæcula¦sǽcula› sæculórum.',
          'Almighty God, Redeemer of the world, Lord Jesus Christ, with whom the spirits of the dead do live, and in whom the souls of the elect, having laid down the burden of the flesh, rejoice in full happiness: we give thanks to thine unspeakable loving-kindness and goodness, whereby thou hast vouchsafed to deliver from the miseries of darkness and the snares of this world the soul of ' + SRVE + ', '
          'marked with thine image, and mercifully redeemed with thy precious blood, that it might enjoy the comfort of that eternal light of thine; and, being granted the pardon of original sin through the laver of regeneration and renewal of the Holy Ghost, might obtain the longed-for joys of rest, promised for ever to all thy Saints and Elect: who livest and reignest, God, world without end.', B(225, (223, 224)), note=FLEXA),
        am(B(225, 224)),
        R('Quo dicto, unus Frater, cui Cantor innuerit, incipiat Antiphonam ‹*Sit nomen.*, et Cantor Psalm. *Laudáte púeri.*,¦*Sit nomen,* et Cantor Psalm. *Laudáte púeri,*› qui terminetur per *Glória Patri.*',
          'When this has been said, let one friar, to whom the Cantor makes a sign, begin the antiphon *Blessed be the name*, and the Cantor the psalm *Praise the Lord, ye children*, which is to be ended with *Glory be to the Father.*', B(225, 224),
          sh='When this has been said, one friar, to whom the Cantor makes a sign, begins the antiphon, and the Cantor the psalm, which is ended with *Glória Patri.* While the psalm is being sung, the Hebdomadarian sprinkles the body and incenses it:'),
        T('Sit nomen.', 'Blessed be the name.', B(225, 224), lab='Ant.')] + psalm(112, end='gp') + [
        T('Sit nomen Dómini benedíctum in ‹sæcula¦sǽcula›.', 'Blessed be the name of the Lord for ever.', B(226, 224), lab='Ant.'),
        R('Dum autem cantatur Psalm., Hebdomadarius Corpus aspergat et thurificet; quod etiam, dum sequens Psalm. cantatur, faciendum est.', 'While the psalm is being sung, let the Hebdomadarian sprinkle the body and incense it; and this is to be done also while the following psalm is sung.', B(226, (224, 225)), sh=''),
        R('Dicto autem ‹*Kyrie eléison.*, ut supra, pag. 194., dicat¦*Kýrie, eléison,* ut supra, pag. 192, dicat› Hebdomadarius alta voce *Pater noster.* Quo dicto in silentio, subjungat:', 'And when *Lord, have mercy* has been said, as above, p. ‹194¦192›, let the Hebdomadarian say in a raised voice *Our Father.* When this has been said in silence, let him add:', B(226, 225), sh='The cantors begin, and the community goes on, as above:'),
        kyr(B(194, 192), ref=1), short(HEB, B(226, 225)), pater(), short('When this has been said in silence, he adds:', B(226, 225))]
        + ne(B(226, 225), cut=1) + [
        L('V', 'Sínite párvulos ad me veníre.', 'Suffer the little children to come unto me.', B(226, 225)), L('A', 'Tálium est enim regnum cælórum.', 'For the kingdom of heaven is for such.', B(226, 225)),
        L('V', 'In memória ætérna erit justus.', 'The just shall be in everlasting remembrance.', B(226, 225)), L('A', 'Ab auditióne mala non timébit.', 'He shall not fear the evil hearing.', B(226, 225))] + dom(B(226, 225)) + [orem(B(226, 225)),
        L('P', 'Omnípotens et miséricors Deus, qui ómnibus párvulis renátis Baptísmate, dum migrant a ‹sæculo¦sǽculo›, sine ullis eórum méritis, vitam íllico largíris ætérnam, sicut ánimæ hujus {párvuli|párvulæ} crédimus te fecísse: fac nos, ‹quæsumus¦quǽsumus›, Dómine, per intercessiónem beátæ Maríæ Vírginis, et beáti Domínici Patris nostri, et ómnium Sanctórum tuórum, '
               'hic purificátis tibi méntibus famulári † et in paradíso beátis párvulis perénniter sociári: ' + XT,
          'Almighty and merciful God, who to all little ones reborn in Baptism, when they depart from this world, without any merits of theirs, dost at once grant eternal life, as we believe thou hast done to the soul of this little {boy|girl}: grant to us, we beseech thee, O Lord, through the intercession of blessed Mary the Virgin, and of blessed Dominic our Father, and of all thy Saints, '
          'that we may serve thee here with minds made clean, and be joined for ever to the blessed little ones in paradise. ' + XTE, B(226, 225)),
        am(B(226, 225)),
        R('¶ Si autem Prælato vel Cantori visum fuerit, maxime ubi non fuerit astantium multitudo personarum, ad tales exsequias congregatarum, poterit intermitti Psalm. ‹*Confitébor.* cum¦*Confitébor,* cum› sua Ant. ℣. et Oratione, sed dicta tantum Oratione *Omnípotens et miséricors Deus,* etc., ‹p. 226.¦pag. 225› incipiatur Ant. *Omnis spíritus.*',
          '¶ But if it seems good to the Prelate or to the Cantor, above all where there is no great number of people gathered for such exequies, the psalm *I will praise thee* may be left out with its antiphon, versicle and prayer; and when only the prayer *Almighty and merciful God*, etc., p. ‹226¦225›, has been said, let the antiphon *Let every spirit* be begun.', B(228, 227), ref=1,
          sh='[[conf=yes|If it seems good to the Prelate or to the Cantor, above all where there is no great number of people gathered for such exequies, the next psalm, *Confitébor,* may be left out with its antiphon, versicle and prayer; and when only the prayer '
           '*Omnípotens et miséricors Deus* has been said, the antiphon *Omnis spíritus* is begun.]][[conf=no|The psalm *Confitébor,* with its antiphon, versicle and prayer, is left out, as it has seemed good to the Prelate or to the Cantor; this may be done above all '
           'where there is no great number of people gathered for such exequies. When only the prayer *Omnípotens et miséricors Deus* has been said, the antiphon *Omnis spíritus* is begun.]]'),
        R('Quo dicto, unus Frater, cui Cantor innuerit, incipiat Antiph. ‹*In conspéctu.*, et Cantor Ps. 137. *Confitébor.*,¦*In conspéctu,* et Cantor Ps. 137. *Confitébor,*› qui terminetur per *Glória Patri.*',
          'When this has been said, let one friar, to whom the Cantor makes a sign, begin the antiphon *In the sight*, and the Cantor Psalm 137, *I will praise thee*, which is to be ended with *Glory be to the Father.*', B(227, 225), YC,
          sh='When this has been said, one friar, to whom the Cantor makes a sign, begins the antiphon, and the Cantor the psalm, which is ended with *Glória Patri.* While this psalm too is being sung, the Hebdomadarian sprinkles the body and incenses it:'),
        T('In conspéctu.', 'In the sight.', B(227, 225), YC, lab='Ant.', note='The book prints the whole antiphon with its notes before the psalm, and a double bar after these words; it is sung whole after the psalm.')] + psalm(137, YC, ref=1, end='gp') + [
        T('In conspéctu Angelórum psallam tibi, Deus meus.', 'In the sight of the Angels I will sing praise to thee, O my God.', B(227, 225), YC, lab='Ant.'),
        R('Cantata post Psalmum Ant., Cantores ut supra dicant ‹*Kyrie eléison.*, et¦*Kýrie, eléison,* et› Sacerdos *Pater noster.*', 'When the antiphon has been sung after the psalm, let the cantors say *Lord, have mercy* as above, and the priest *Our Father.*', B(227, 226), YC, sh='When the antiphon has been sung after the psalm, the cantors begin, as above, and the community goes on:'),
        kyr(B(194, 192), YC, ref=1), short('The priest says *Pater noster,* and all say it in silence:', B(227, 226), YC), pater(YC), short('Then he adds:', B(227, 226), YC)]
        + ne(B(227, 226), YC, cut=1) + [
        L('V', 'In conspéctu Angelórum psallam tibi, Deus meus.', 'In the sight of the Angels I will sing praise to thee, O my God.', B(227, 226), YC),
        L('A', 'Adorábo ad templum sanctum tuum, et confitébor nómini tuo.', 'I will worship towards thy holy temple, and I will give glory to thy name.', B(227, 226), YC)]
        + dom(B(227, 226), YC) + [orem(B(227, 226), YC),
        L('P', 'Deus, qui miro órdine Angelórum ministéria hominúmque dispénsas † concéde propítius: ut a quibus tibi ministrántibus in cælo semper assístitur † ab his in terra vita nostra muniátur: ' + XT,
          'O God, who in a wonderful order dost appoint the ministries of Angels and of men: mercifully grant that our life on earth may be guarded by those who ever stand before thee, ministering to thee in heaven. ' + XTE, B(227, 226), YC),
        am(B(227, 226), YC),
        R('Hac Oratione finita, Hebdomadarius incipiat ‹Antiph. *Omnis spíritus.*, et Cantor Psalmum 148. *Laudáte Dóminum de cælis.*, terminando per *Réquiem.*,¦Ant. *Omnis spíritus,* et Cantor Ps. 148. *Laudáte Dóminum in Sanctis ejus,* terminando per *Réquiem,*› ut infra, in Laudibus Officii Defunctorum.',
          'When this prayer is finished, let the Hebdomadarian begin the antiphon *Let every spirit*, and the Cantor Psalm 148, *Praise ye the Lord ‹from the heavens¦in his holy places›*, ending it with *Eternal rest*, as below, in Lauds of the Office of the Dead.', B(227, 226), sh=''),
        R('Dum dicitur hic Psal., vadant ad sepulturam: finito autem ‹Psal. *Laudáte.*, cantetur Ant. *Omnis spíritus.*, quæ¦Ps. *Laudáte,* cantetur Ant. *Omnis spíritus,* quæ› postquam cantata fuerit, dicatur a Cantoribus ‹*Kyrie eléison.*, ut sup.¦*Kýrie, eléison,* ut supra.› Et Hebdomadarius dicat: *Pater noster.*',
          'While this psalm is being said, let them go to the burial; and when the psalm *Praise ye* is finished, let the antiphon *Let every spirit* be sung; and when it has been sung, let the cantors say *Lord, have mercy*, as above. And let the Hebdomadarian say: *Our Father.*', B(227, 226),
          sh='When this prayer is finished, the Hebdomadarian begins the antiphon, and the Cantor the psalm, which is ended with *Réquiem ætérnam.* While this psalm is being said, they go to the burial:'),
        T('Omnis.', 'Let every.', B(269, 268), ref=1, lab='Ant.')] + omnis(0) + [OM(B(271, 268), ref=1),
        short('When the psalm is finished, and the antiphon has been sung, the cantors begin, as above, and the community goes on:', B(227, 226)), kyr(B(194, 192), ref=1), short(HEB2, B(227, 226)), pater(), short('Then he adds:', B(227, 226))]
        + ne(B(227, 226), cut=1) + porta(B(227, 226), many=0 if a else 1, com=0) + dom(B(227, 226)) + [orem(B(228, 226)),
        L('P', 'Deus, cujus miseratióne ánimæ fidélium requiéscunt: fámulis et famulábus tuis ómnibus hic, et ubíque in Christo quiescéntibus, da propítius véniam peccatórum † ut a cunctis reátibus absolúti tecum sine fine læténtur: Per eúmdem Christum Dóminum nostrum.',
          'O God, by whose mercy the souls of the faithful rest, graciously grant to all thy servants and handmaids who rest in Christ, here and everywhere, the pardon of their sins: that, set free from all guilt, they may rejoice with thee without end. Through the same Christ our Lord.', B(228, (226, 227))),
        am(B(228, 227))] + rip(B(228, 227)) + [
        R('Et dicto ‹*Amen.* Cantor incipiat Psalm. *De profúndis.*, et¦*Amen,* Cantor incipiat Psalm. *De profúndis,* et› sic Conventus, præcedente Cruce, et subsequentibus post omnes Hebdomadario et Acolythis, ad Sacristiam revertatur.',
          'And when *Amen* has been said, let the Cantor begin the psalm *Out of the depths*; and so let the community, the cross going first, and the Hebdomadarian and the acolytes following after all, return to the sacristy.', B(228, 227),
          sh='When *Amen* has been said, the Cantor begins the psalm *De profúndis;* and so the community returns to the sacristy, the cross going first, and the Hebdomadarian and the acolytes following after all:')] + psalm(129, ref=1), 'dead=chi')

    # 13 ----------------------------------------------------------- each day for eight days (1930 only)
    if not a:
        part('suf', 'Suffragia pro Defuncto Fratre vel Sorore', 'Suffrages for a dead friar or sister', [
            R('Quando moritur aliquis Frater, in Conventu seu Domo, in qua moritur, per octo dies post prandium super sepulcro defuncti vel in choro decantetur (vel recitetur) sequens ℟., Hebdomadario dicente ℣. et Orationem. Cantus hujus ℟. habetur pag. 283.',
              'When any friar dies, let the following responsory be sung (or recited) for eight days after dinner, in the convent or house in which he dies, over the grave of the dead friar or in the choir, the Hebdomadarian saying the versicle and the prayer. The chant of this responsory is on p. 283.', 301,
              sh='When {any friar|any sister} dies, this responsory is sung (or recited) for eight days after dinner, in the convent or house in which {he|she} dies, over the grave or in the choir, the Hebdomadarian saying the versicle and the prayer. The chant of this '
           'responsory is on p. 283 of the book:'),
            T('Líbera me, Dómine, de morte ætérna, in die illa treménda: ⁎ Quando cæli movéndi sunt et terra: ⁎⁎ Dum véneris judicáre sǽculum per ignem.', LIBE, 301, lab='℟.', note='The book marks the second repeat here with a dash; it is set as ⁎⁎, as in the other places.'),
            T('Dies illa dies iræ, calamitátis et misériæ, dies magna et amára valde. ⁎ Quando cæli [+movéndi sunt et terra].', DIESE + QE, 301, lab='℣.', note='The book prints “⁎ Quando cæli, usque ad Dum véneris, exclusive”.'),
            T('Tremens factus sum ego, et tímeo, dum discússio vénerit, atque ventúra ira. ⁎⁎ Dum véneris judicáre sǽculum per ignem.', TREME + '⁎⁎ ' + DE, 302, lab='℣.'),
            T('Réquiem ætérnam dona {ei|ei}, Dómine, et lux perpétua lúceat {ei|ei}.', 'Eternal rest give to {him|her}, O Lord, and let perpetual light shine upon {him|her}.', 302, lab='℣.'),
            T('Líbera me[+, Dómine, de morte ætérna, in die illa treménda: ⁎ Quando cæli movéndi sunt et terra: ⁎⁎ Dum véneris judicáre sǽculum per ignem].', LIBE, 302, lab='℟.', note='The book prints here only “Líbera me”.'),
            short('The Hebdomadarian says:', 301)]
            + porta(302) + dom(302) + person([302] * 6, 1, note=FLEXA) + [am(302)] + rip(302), 'dead=rel')

    # 14 ----------------------------------------------------------- the exequies on the 7th and 30th day and on the anniversary
    CR = 'If there are many people there, and nobles: the verse Creátor'
    FAR = 'If they are very far from the choir: Miserére'
    AN, AS2 = 'aft=ann', 'aft=anns'
    PAR = lambda p, c, w, we, **o: L('P', 'Deus indulgentiárum‹ ¦, ›Dómine' + w + ' anniversárium depositiónis diem commemorámus † refrigérii sedem, quiétis beatitúdinem et lúminis claritátem:',
                                     'O God, Lord of all pardon, grant to ' + we + ', the anniversary day of whose burial we commemorate, a place of refreshment, the blessedness of rest and the brightness of light.', p, c, ref=1, **o)
    part('exs', 'De Exsequiis faciendis post Missam conventualem‹, supra Sepulcra Defunctorum, in eorum Anniversario, vel in die VII. aut XXX.¦ supra Sepulcra Defunctorum in eorum Anniversario vel in die VII aut XXX› ab eorum depositione', 'The exequies to be held after the conventual Mass over the graves of the dead, on their anniversary, or on the 7th or the 30th day from their burial', [
        R('Cum faciendæ sunt exsequiæ supra sepulcrum aliquod Defuncti post Missam conventualem, Sacrista tumulum Defuncti panno aliquo cooperiat, et duos cereos, unum ad caput et alium ad pedes, accendat. Et post elevationem Corporis Christi Missæ conventualis, faciat signum cum Campana Capituli, ut possint Fratres convenire ad exsequias faciendas. '
          'Quo facto, Crucem et Aquam benedictam et Cappam, seu Pluviale nigrum, ad Altare majus deferat.',
          'When exequies are to be held over the grave of some dead person after the conventual Mass, let the Sacristan cover the grave with a cloth and light two candles, one at the head and the other at the feet. And after the elevation of the Body of Christ at the conventual Mass, let him give a signal with the bell of the Chapter, that the friars may come together to hold the exequies. '
          'When this has been done, let him carry the cross, the holy water, and a cope, that is, a black pluvial, to the high altar.', B((302, 303), 300),
          sh='These exequies are held over the grave after the conventual Mass, [[aft=d|on the 7th or the 30th day after the burial]][[aft=ann,anns|on the anniversary]]. The Sacristan covers the grave with a cloth and lights two candles, one at the head and the other at the '
           'feet. After the elevation of the Body of Christ at the conventual Mass the Sacristan gives a signal with the bell of the Chapter, that the «friars» may come together to hold the exequies. When this has been done, the Sacristan carries the cross, the holy water, '
           'and a cope, that is, a black pluvial, to the high altar.'),
        R('Finita Missa, Cantore, ex cujus latere est Hebdomadarius, incipiente ℟. ‹*Líbera me.*, pag. 285.¦*Líbera me,* pag. 283.› Subdiaconus, accepta Cruce de loco suo, procedat ad tumulum præparatum; quem Conventus, junioribus ‹præcedentibus¦præcedentibus,› sequatur, et in ultimo Hebdomadarius cum Pluviali, et Diaconus a dextris ejus cum Libello processionali, et altero Acolythorum cum Aqua benedicta a sinistris.',
          'When Mass is finished, and the Cantor on whose side the Hebdomadarian is begins the ℟. *Deliver me*, p. ‹285¦283›, let the subdeacon take the cross from its place and go to the grave that has been made ready; and let the community follow him, the juniors going first, and last of all the Hebdomadarian with the cope, and the deacon on his right with the book of the Processional, and one of the acolytes with the holy water on his left.', B(303, 301),
          sh='When Mass is finished, the Cantor on whose side the Hebdomadarian is begins the responsory. The subdeacon takes the cross from its place and goes to the grave that has been made ready. The community follows him, the juniors going first; and last of all the '
           'Hebdomadarian with the cope, the deacon on his right with the book of the Processional, and one of the acolytes on his left with the holy water:'),
        lib(),
        R('Cum autem ad tumulum pervenerint, Subdiaconus cum Cruce collocet se ad caput sepulcri, et ceteri Fratres ordinent se secundum loci dispositionem. Hebdomadarius autem stet post Crucem cum Ministris.',
          'When they have come to the grave, let the subdeacon with the cross stand at the head of the grave, and let the other friars take their places as the place allows. And let the Hebdomadarian stand behind the cross with the ministers.', B(303, 301),
          sh='When they have come to the grave, the subdeacon with the cross stands at the head of the grave, and the other «friars» take their places as the place allows. The Hebdomadarian stands behind the cross with the ministers.'),
        R('Completo Responsorio, Cantor incipiat ℣. ‹*Dies illa.*, et¦*Dies illa,* et› Conventus prosequatur; et finita resumptione, incipiet ℣. ‹*Tremens.*, postea¦*Tremens,* postea›, si ibi consuetum est, incipiat ℣. *Réquiem.*',
          'When the responsory is finished, let the Cantor begin the ℣. *That day*, and let the community go on with it; and when the repeat is finished, he shall begin the ℣. *I am made to tremble*; and afterwards, if it is the custom there, let him begin the ℣. *Eternal rest.*', B(303, 301), sh='When the responsory is finished, the Cantor begins ℣. *Dies illa,* and the community goes on with it; and when the repeat is finished, the Cantor begins ℣. *Tremens:*'),
        dies(), resu(), trem(), short('Afterwards, if it is the custom there, the Cantor begins this verse:', B(303, 301)), reqv(),
        R('Et finita resumptione, si multæ personæ et nobiles ibidem fuerint, poterit cantari a Cantoribus ℣. *Creátor.*', 'And when the repeat is finished, if there are many people there, and nobles, the ℣. *O God, Creator* may be sung by the cantors.', B(303, 301), fold=CR, sh='When the repeat is finished, if there are many people there, and nobles, this verse may be sung by the cantors:'),
        CREA(fold=CR), TOTUM(fold=CR),
        R('Alioquin cantata resumptione *Dum ‹véneris.* post ℣. *Tremens.*, vel *Réquiem.*, dicat Cantor *Kyrie eléison.*¦véneris,* post ℣. *Tremens,* vel *Réquiem,* dicat Cantor *Kýrie eléison.*›', 'Otherwise, when the repeat *When thou shalt come* has been sung after the ℣. *I am made to tremble*, or *Eternal rest*, let the Cantor say *Lord, have mercy.*', B(303, 301),
          sh='Otherwise, when the repeat *Dum véneris* has been sung after ℣. *Tremens* or ℣. *Réquiem,* the Cantor begins, and the community goes on:'),
        kyrr(), kyr2(),
        R('Quo dicto Hebdomadarius aspergens tumulum Aqua ‹benedicta¦benedícta› et thurificans dicat alta voce *Pater noster.* Quo in silentio dicto omnia perficiantur, sicuti pag. ‹289. et seq. notata sunt.¦286 et seq., notata sunt.›',
          'When this has been said, let the Hebdomadarian, sprinkling the grave with holy water and incensing it, say in a raised voice *Our Father.* When this has been said in silence, let everything be completed as it is noted on p. ‹289¦286› and the following.', B(303, 301),
          sh='When this has been said, the Hebdomadarian, sprinkling the grave with holy water and incensing it, says in a raised voice *Pater noster,* and all say it in silence:'),
        pater(), quod('When it is finished, he adds:')]
        + ne(B(289, 286), ref=1) + porta(B(289, 286), many=1, com=0, ref=1) + dom(B(289, 287), ref=1) + [orem(B(289, 287), ref=1),
        R('Orationes vero hoc ordine dicantur:', 'And let the prayers be said in this order:', B(289, 287), ref=1, sh='Then the prayers are said, in this order:',
          note='The heading of the book for these prayers is “In ‹Sepultura extraneorum et in Exequiis super sepulcra mortuorum¦sepultura Extraneorum et in exsequiis super sepulcra Mortuorum› in eorum Anniversario”. Under it stand a prayer for a bishop or a priest, for a man and for a woman, and then “In Anniversario” a prayer for several '
           'and for one. This page shows the first three for the 7th and the 30th day, and the last two for the anniversary. All of them, in the order of the book, stand in the last section of this page.'),
        head('In ‹Sepultura extraneorum et in Exequiis super sepulcra mortuorum in eorum Anniversario.¦sepultura Extraneorum et in exsequiis super sepulcra Mortuorum in eorum Anniversario›', 'In the burial of those from outside, and in the exequies over the graves of the dead on their anniversary‹.¦›', B(290, 288), ref=1),
        head('Oratio prima‹.¦›', 'The first prayer‹.¦›', B(290, 288), ref=1)]
        + person(B([290, (290, 291), 291, 291, 291, 291], [288, 288, 288, 288, 289, 289]), 3, 'aft=d', ref=1) + [
        R('In Anniversario pro uno vel pro una:', 'On the anniversary of one person:', B(291, 289), AN, ref=1, sh='', fix=None if a else 'The book prints “In Anninersario”.'),
        PAR(B(291, 289), AN, '‹, ¦ ›da ánimæ ' + SRV + ', cujus', 'the soul of ' + SRVE),
        R('In Anniversario pro pluribus:', 'On the anniversary of several:', B(291, 289), AS2, ref=1, sh=''),
        PAR(B(291, 289), AS2, ', da animábus {famulórum tuórum|famulárum tuárum}, {quorum|quarum}', 'the souls of {thy servants|thy handmaids}'),
        R('Oratio altera‹.¦›', 'The second prayer‹.¦›', B(291, 289), ref=1, sh=''),
        L('P', 'Deus, cujus miseratióne ánimæ Fidélium requiéscunt‹:¦;› fámulis et famulábus tuis ómnibus hic et ubíque in Christo quiescéntibus, da propítius véniam peccatórum † ut a cunctis reátibus absolúti, tecum sine fine læténtur: Per eúmdem Christum Dóminum nostrum.',
          'O God, by whose mercy the souls of the faithful rest, graciously grant to all thy servants and handmaids who rest in Christ, here and everywhere, the pardon of their sins: that, set free from all guilt, they may rejoice with thee without end. Through the same Christ our Lord.', B(291, 289), ref=1),
        am(B(291, 289), ref=1)] + rip(B(291, 289), ref=1) + [
        R('Responso ‹*Amen.*,¦*Amen,*› Sacerdos et Ministri in Sacristiam vadant. Tunc, si Statio ista facta non fuerit in Choro, Conventu accedente ad Chorum, Cantor incipiat Ps. ‹*De profúndis.*, pag. 236., hoc¦*De profúndis,* pag. 230, hoc› modo:',
          'When *Amen* has been answered, let the priest and the ministers go into the sacristy. Then, if this station was not made in the choir, as the community goes to the choir let the Cantor begin the psalm *Out of the depths*, p. ‹236¦230›, in this way:', B(291, 289), ref=1,
          sh='When *Amen* has been answered, the priest and the ministers go into the sacristy. Then, if this station was not made in the choir, as the community goes to the choir, the Cantor begins the psalm *De profúndis,* as it is noted in the book, '
           'and the «friars» go on with it, ending it with *Réquiem:*', fix='The book sends to its p. 236; the psalm stands on p. 232.' if a else None)]
        + psalm(129, ref=1) + [
        R('Et Fratres ipsum prosequantur, terminando eum per *Réquiem.*', 'And let the friars go on with it, ending it with *Eternal rest.*', B(292, 290), ref=1, sh=''),
        R('Quod si multum distantes fuerint a Choro, loco Psalmi ‹*De profúndis.* Cantor incipiat Psalmum *Miserére mei Deus.*, pag. 264.,¦*De profúndis,* Cantor incipiat Psalmum *Miserére mei Deus,* pag. 263,› eodem modo.',
          'But if they are very far from the choir, let the Cantor begin the psalm *Have mercy on me, O God*, p. ‹264¦263›, instead of the psalm *Out of the depths*, in the same way.', B(292, 290), ref=1, fold=FAR, sh='If they are very far from the choir, the Cantor begins the psalm *Miserére mei Deus* instead of the psalm *De profúndis,* in the same way:')] + psalm(50, ref=1, fold=FAR), 'dead=rel,ext,extf')

    # 15 ----------------------------------------------------------- the chapter “Ad Processionem post Missam pro defunctis”, whole and in its own order (1913 pp. 285-292, 1930 pp. 283-290): the parts above take from it what a burial needs
    AL = lambda p: [head('Oratio altera‹.¦›', 'The second prayer‹.¦›', p[0])]
    DEUS = lambda la, p: L('P', la, 'O God, by whose mercy the souls of the faithful rest, graciously grant to all thy servants and handmaids who rest in Christ, here and everywhere, the pardon of their sins: that, set free from all guilt, they may rejoice with thee without end. Through the same Christ our Lord.', p)
    DC = 'Deus, cujus miseratióne ánimæ Fidélium requiéscunt%s fámulis et famulábus tuis ómnibus hic et ubíque in Christo quiescéntibus%s da propítius véniam peccatórum † ut a cunctis reátibus absolúti, tecum sine fine læténtur: Per eúmdem Christum Dóminum nostrum.'
    ANN = 'anniversárium depositiónis diem commemorámus † refrigérii sedem, quiétis beatitúdinem et lúminis claritátem:'
    ANNE = 'the anniversary day of whose burial we commemorate, a place of refreshment, the blessedness of rest and the brightness of light.'
    H2 = lambda la, en, p, **o: L('H2', la, en, p, **o)
    part('ppm', 'Ad Processionem post Missam pro defunctis', 'At the procession after the Mass for the dead', [
        R('Ad Processionem post Missam pro defunctis‹.¦›', 'At the procession after the Mass for the dead‹.¦›', B(285, 283), sh='The whole chapter of the book, in its own order:')] + ([] if a else [head('Responsorium', 'Responsory', 283)]) + [
        lib(), dies(), resu(), trem(),
        R('Duo sequentes Versus adduntur in Commemor. Omnium Fidelium Defunctorum; deinde ℣. ‹*Creátor.* ut infra.¦*Creátor,* ut infra.›', 'The two verses that follow are added on the Commemoration of All the Faithful Departed; then ℣. *O God, Creator*, as below.', B(286, 284), sh='The two verses that follow are added on the Commemoration of All the Faithful Departed; then ℣. *Creátor,* as below:'),
        T('Quid ego misérrimus? quid dicam, vel quid fáciam, dum nil boni pérferam ante tantum Júdicem? ⁎ Quando [+cæli movéndi sunt et terra].', 'What shall I, most wretched, do? what shall I say, or what shall I do, when I bring nothing good before so great a Judge? ' + QE, B((286, 287), 284), lab='℣.'),
        T('Nunc Christe, te pétimus, miserére, ‹quæsumus¦quǽsumus›: qui venísti redímere pérditos noli damnáre redémptos. ⁎⁎ ' + D, 'Now, O Christ, we beg of thee, have mercy, we beseech thee: thou who camest to redeem the lost, do not damn the redeemed. ⁎⁎ ' + DE, B(287, 284), lab='℣.'),
        R('Ad Processionem per hebdomadam, cantata resumptione ⁎⁎ ‹*Dum.* post ℣. *Tremens.*¦*Dum,* post ℣. *Tremens,*› immediate dicitur:', 'At the procession during the week, when the repeat ⁎⁎ *When thou shalt come* has been sung after ℣. *I am made to tremble*, this is said immediately:', B(287, 284), sh='At the procession during the week, when the repeat *Dum véneris* has been sung after ℣. *Tremens,* this is said immediately:'),
        CREA(), TOTUM(),
        R('¶ In Sepultura extraneorum, et in Exequiis super sepulcra mortuorum, in eorum Anniversario, ubi consuetum est, dicitur post ℣. ‹*Tremens.* et resumptionem ⁎⁎ *Dum véneris.* sequens¦*Tremens,* et resumptionem ⁎⁎ *Dum véneris,* sequens› ℣.', '¶ In the burial of those from outside, and in the exequies over the graves of the dead, on their anniversary, where it is the custom, the following verse is said after ℣. *I am made to tremble* and the repeat ⁎⁎ *When thou shalt come.*', B(288, 285),
          sh='In the burial of those from outside, and in the exequies over the graves of the dead, on their anniversary, where it is the custom, this verse is said after ℣. *Tremens* and the repeat *Dum véneris:*'),
        reqv(note='The repeat after this verse is not printed with it. It is the one that the book names for the exequies at a grave (‹p. 303¦p. 301›).'),
        R('Finita repetitione Responsorii, Cantores incipiant: ‹*Kyrie eléison.*,¦*Kýrie, eléison,*› et Conventus prosequatur ‹*Christe....*¦*Christe...*›', 'When the repeat of the responsory is finished, let the cantors begin: *Lord, have mercy*, and let the community go on with *Christ, have mercy.*', B(288, 286), sh='When the repeat of the responsory is finished, the cantors begin, and the community goes on:'),
        kyr2(),
        R('Post ‹*Kyrie eléison.*,¦*Kýrie, eléison,*› Sacerdos dicat alta voce:', 'After *Lord, have mercy* let the priest say in a raised voice:', B(288, 286), sh='Then the priest says in a raised voice, on these notes:'),
        L('V', 'Pater noster.', 'Our Father.', B(289, 286), nomark=1), short('All say it in silence:', B(289, 286)),
        pater(), quod('When it is finished, the priest adds:')]
        + ne(B(289, 286)) + porta(B(289, 286), many=1, com=0) + dom(B(289, 287)) + [orem(B(289, 287)),
        R('Orationes vero hoc ordine dicantur:', 'And let the prayers be said in this order:', B(289, 287), sh='The prayers are said in this order:'),
        H2('In ‹Commemoratione Defunctorum:¦Commemoratione defunctorum›', 'On the Commemoration of the Dead‹:¦›', B(289, 287)),
        head('Oratio prima‹.¦›', 'The first prayer‹.¦›', B(289, 287)),
        L('P', 'Fidélium Deus ómnium cónditor et redémptor, animábus famulórum famularúmque tuárum remissiónem cunctórum tríbue peccatórum: ut indulgéntiam, quam semper optavérunt † piis supplicatiónibus consequántur:',
          'O God, the Creator and Redeemer of all the faithful, grant to the souls of thy servants and handmaids the remission of all their sins: that through devout supplications they may obtain the pardon which they have always desired.', B(289, 287), note=FLEXA)]
        + AL([B(289, 287)]) + [DEUS(DC % (':', ''), B((289, 290), 287)), am(B(290, 287))] + rip(B(290, 287)) + [
        H2('In Processione per hebdomadam‹:¦›', 'In the procession during the week‹:¦›', B(290, 287)),
        head('Oratio prima‹.¦›', 'The first prayer‹.¦›', B(290, 287)),
        L('P', 'Deus, véniæ largítor, et humánæ salútis auctor, ‹quæsumus¦quǽsumus› cleméntiam tuam: ut nostræ Congregatiónis fratres, soróres, familiáres et benefactóres, qui ex hoc ‹sæculo¦sǽculo› transiérunt † beáta María semper Vírgine intercedénte cum ómnibus Sanctis tuis, ad perpétuæ beatitúdinis consórtium perveníre concédas:',
          'O God, the giver of pardon and the author of the salvation of men, we beseech thy clemency: that, by the intercession of blessed Mary ever Virgin with all thy Saints, thou wouldst grant that the brethren, sisters, familiars and benefactors of our Congregation, who have passed out of this world, may come to the fellowship of everlasting blessedness.', B(290, 287)),
        R('¶ Et si fuerit aliquod Anniversarium Ordinis, loco præcedentis Orationis, dicitur sequens Oratio:', '¶ And if there is some Anniversary of the Order, the following prayer is said in place of the preceding one:', B(290, 288), sh='If there is some Anniversary of the Order, the following prayer is said in place of the preceding one:'),
        L('P', 'Deus indulgentiárum‹ Dómine da¦, Dómine, da› animábus famulórum, famularúmque tuárum, quorum ' + ANN, 'O God, Lord of all pardon, grant to the souls of thy servants and handmaids, ' + ANNE, B(290, 288), fix='In the scan of this page there is a blot between “indulgentiárum” and “Dómine”; a comma there cannot be read.' if a else None)]
        + AL([B(290, 288)]) + [DEUS(DC % (':', ','), B(290, 288)), am(B(290, 288))] + rip(B(290, 288)) + [
        H2('In ‹Sepultura extraneorum et in Exequiis super sepulcra mortuorum in eorum Anniversario.¦sepultura Extraneorum et in exsequiis super sepulcra Mortuorum in eorum Anniversario›', 'In the burial of those from outside, and in the exequies over the graves of the dead on their anniversary‹.¦›', B(290, 288)),
        head('Oratio prima‹.¦›', 'The first prayer‹.¦›', B(290, 288)),
        R('Si fuerit pro Episcopo vel Sacerdote:', 'If it is for a bishop or a priest:', B(290, 288), sh='If it is for a bishop or a priest:'),
        L('P', 'Deus, qui inter apostólicos Sacerdótes, fámulum tuum Pontificáli ‹(vel Sacerdotáli)¦vel (Sacerdotáli)› fecísti dignitáte vigére † præsta ‹quæsumus¦quǽsumus›, ut eórum quoque perpétuo aggregétur consórtio:', 'O God, who among the apostolic Priests hast raised thy servant to the dignity of a Bishop (or of a Priest): grant, we beseech thee, that he may be joined also to their company for evermore.', B((290, 291), 288)),
        R('Si pro viro defuncto:', 'If it is for a dead man:', B(291, 288), sh='If it is for a dead man:'),
        L('P', 'Inclína‹ ¦, ›Dómine‹ ¦, ›aurem tuam ad preces nostras, quibus misericórdiam tuam súpplices deprecámur: ut ánimam fámuli tui, quam de hoc ‹sæculo¦sǽculo› migráre jussísti, in pacis ac lucis regióne constítuas † et Sanctórum tuórum júbeas esse consórtem:', 'Incline thine ear, O Lord, to our prayers, by which we humbly entreat thy mercy: that thou wouldst set the soul of thy servant, which thou hast bidden to depart out of this world, in the land of peace and of light, and bid it have part with thy Saints.', B(291, 288)),
        R('Si pro femina defuncta:', 'If it is for a dead woman:', B(291, 289), sh='If it is for a dead woman:'),
        L('P', '‹Quæsumus Dómine¦Quǽsumus, Dómine›, pro tua pietáte miserére ánimæ fámulæ tuæ: et a contágiis mortalitátis exútam † in ætérnæ salvatiónis partem restítue.', 'We beseech thee, O Lord, according to thy loving-kindness have mercy on the soul of thy handmaid: and, now that it is freed from the defilements of our mortal life, restore it to its share in everlasting salvation.', B(291, 289)),
        R('In Anniversario pro pluribus:', 'On the anniversary of several:', B(291, 289), sh='On the anniversary of several:'),
        L('P', 'Deus indulgentiárum‹ ¦, ›Dómine, da animábus famulórum tuórum, ‹(vel famulárum tuárum), quorum (vel quarum)¦vel (famulárum tuárum), quorum vel (quarum)› ' + ANN, 'O God, Lord of all pardon, grant to the souls of thy servants (or thy handmaids), ' + ANNE, B(291, 289)),
        R('In Anniversario pro uno vel pro una:', 'On the anniversary of one man or of one woman:', B(291, 289), sh='On the anniversary of one man or of one woman:', fix=None if a else 'The book prints “In Anninersario”.'),
        L('P', 'Deus ‹indulgentiárum Dómine, da¦indulgentiárum, Dómine da› ánimæ fámuli tui, ‹(vel fámulæ tuæ)¦vel (fámulæ tuæ)›, cujus ' + ANN, 'O God, Lord of all pardon, grant to the soul of thy servant (or thy handmaid), ' + ANNE, B(291, 289))]
        + AL([B(291, 289)]) + [DEUS(DC % (B(':', ';'), ','), B(291, 289)), am(B(291, 289))] + rip(B(291, 289)) + [
        R('Responso ‹*Amen.*,¦*Amen,*› Sacerdos et Ministri in Sacristiam vadant. Tunc, si Statio ista facta non fuerit in Choro, Conventu accedente ad Chorum, Cantor incipiat Ps. ‹*De profúndis.*, pag. 236., hoc¦*De profúndis,* pag. 230, hoc› modo:',
          'When *Amen* has been answered, let the priest and the ministers go into the sacristy. Then, if this station was not made in the choir, as the community goes to the choir let the Cantor begin the psalm *Out of the depths*, p. ‹236¦230›, in this way:', B(291, 289),
          sh='When *Amen* has been answered, the priest and the ministers go into the sacristy. Then, if this station was not made in the choir, as the community goes to the choir, the Cantor begins the psalm *De profúndis* in this way:', fix='The book sends to its p. 236; the psalm stands on p. 232.' if a else None),
        T('De profúndis clamávi ad te‹ ¦, ›Dómine: ⁎ Dómine, exáudi vocem meam.', 'Out of the depths I have cried to thee, O Lord: ⁎ Lord, hear my voice.', B(292, (289, 290)), ve=1),
        R('Et Fratres ipsum prosequantur, terminando eum per *Réquiem.*', 'And let the friars go on with it, ending it with *Eternal rest.*', B(292, 290), sh='The friars go on with it, ending it with *Réquiem.*', note='The whole psalm stands in the exequies above.'),
        R('Quod si multum distantes fuerint a Choro, loco Psalmi ‹*De profúndis.* Cantor incipiat Psalmum *Miserére mei Deus.*, pag. 264.,¦*De profúndis,* Cantor incipiat Psalmum *Miserére mei Deus,* pag. 263,› eodem modo.',
          'But if they are very far from the choir, let the Cantor begin the psalm *Have mercy on me, O God*, p. ‹264¦263›, instead of the psalm *Out of the depths*, in the same way.', B(292, 290), sh='If they are very far from the choir, the Cantor begins the psalm *Miserére mei Deus* instead of the psalm *De profúndis,* in the same way.'),
    ], 'dead=rel,ext,extf', aside='The procession after the Mass for the dead: the whole chapter of the book')
    return P


RITE = dict(id='burial', title=dict(la='De Officio Sepulturæ', en='The Burial of the Dead'), sub='From the carrying of the body to the church to the grave, the return, and the days after.',
  who=dict(m='Man', f='Woman'), several=0, name=0, sw=SW,
  whonote='The words that are said change as you choose. The rubrics in full keep the words of the book, which name the friars.',
  sevnote='The books have no form for several who are buried together.',
  editions={
   '1913': dict(label='1913', era='old', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Hyacinth Cormier, 1913', parts=edition(True)),
   '1930': dict(label='1930', era='new', book='Processionarium juxta ritum S. Ordinis Prædicatorum, Master Martin Stanislaus Gillet, 1930', parts=edition(False))})
