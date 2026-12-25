"""ordo62.py: the Ordinary of the Breviarium juxta ritum Ordinis Praedicatorum of 1962 (pars prior, pp. 549-568), typed from the page,
Latin and English side by side. j is written as i, as the book prints it. ⟦c⟧ in choir, ⟦a⟧ alone, ⟦f⟧ with Full rubrics (js/office.js roleOk)."""
V, R = '<r>℣.</r> ', '<r>℟.</r> '
GP = ('Glória Patri, et Fílio, et Spirítui Sancto. Sicut erat in princípio, et nunc, et semper, et in sǽcula sæculórum. Amen.',
      'Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, is now, and ever shall be, world without end. Amen.')
CROSS = ('⟦f⟧<n>Et tunc muniunt se fratres signo crucis, quod etiam faciunt ad omnes alias Horas.</n>', '⟦f⟧<n>And then the brethren sign themselves with the sign of the cross, which they do also at all the other Hours.</n>')
DEUS = [(V + 'Deus, in adiutórium meum inténde.', V + 'O God, come to my assistance.'), (R + 'Dómine, ad adiuvándum me festína.', R + 'O Lord, make haste to help me.')]
def alle(laus): return ('Laus tibi, Dómine, Rex ætérnæ glóriæ.', 'Praise be to thee, O Lord, King of eternal glory.') if laus else ('Allelúia.', 'Alleluia.')
def deus(laus, cross=False): return DEUS + ([CROSS] if cross else []) + [GP, alle(laus)]
LABIA = [(V + 'Dómine, lábia mea apéries.', V + 'O Lord, thou wilt open my lips.'), (R + 'Et os meum annuntiábit laudem tuam.', R + 'And my mouth shall declare thy praise.')]
DV = [('⟦c⟧' + V + 'Dóminus vobíscum.', '⟦c⟧' + V + 'The Lord be with you.'), ('⟦c⟧' + R + 'Et cum spíritu tuo.', '⟦c⟧' + R + 'And with thy spirit.'),
      ('⟦a⟧' + V + 'Dómine, exáudi oratiónem meam.', '⟦a⟧' + V + 'O Lord, hear my prayer.'), ('⟦a⟧' + R + 'Et clamor meus ad te véniat.', '⟦a⟧' + R + 'And let my cry come unto thee.')]
DVN = ('⟦f⟧<n>Hic versus Dóminus vobíscum non dicitur in recitatione divini Officii a solo, neque ab iis qui in ordine diaconatus non sunt constituti; sed eius loco dicitur, etiam ad alias Horas, nisi iam præcedat: Dómine, exáudi oratiónem meam.</n>',
       '⟦f⟧<n>This verse, The Lord be with you, is not said when the Office is recited by one alone, nor by those who are not in the order of deacon; in its place is said, at the other Hours too, unless it has just been said: O Lord, hear my prayer.</n>')
OREMUS = ('Orémus.', 'Let us pray.')
BENED = [(V + 'Benedicámus Dómino.', V + 'Let us bless the Lord.'), (R + 'Deo grátias.', R + 'Thanks be to God.')]
FIDEL = [(V + 'Fidélium ánimæ per misericórdiam Dei requiéscant in pace.', V + 'May the souls of the faithful departed, through the mercy of God, rest in peace.'), (R + 'Amen.', R + 'Amen.')]
FIDN = ('⟦f⟧<n>Quod semper dicendum est post quamlibet Horam, quando non sequitur Hora dicenda; quando vero plures Horæ simul sunt dicendæ, tunc solum in fine ultimæ Horæ.</n>',
        '⟦f⟧<n>This is always to be said after each Hour when no other Hour follows; but when several Hours are said together, only at the end of the last.</n>')
PATER = ('Pater noster, qui es in cælis, sanctificétur nomen tuum. Advéniat regnum tuum. Fiat volúntas tua, sicut in cælo et in terra. Panem nostrum quotidiánum da nobis hódie. Et dimítte nobis débita nostra, sicut et nos dimíttimus debitóribus nostris.',
         'Our Father, who art in heaven, hallowed be thy name; thy kingdom come; thy will be done on earth as it is in heaven. Give us this day our daily bread; and forgive us our trespasses, as we forgive those who trespass against us.')
ETNE = [(V + 'Et ne nos indúcas in tentatiónem.', V + 'And lead us not into temptation.'), (R + 'Sed líbera nos a malo.', R + 'But deliver us from evil.')]
def pater(n=('<n>Post versiculum dicitur secreto:</n>', '<n>After the versicle is said silently:</n>')): return [n, PATER, ('<n>Quo dicto, subiungitur alte:</n>', '<n>Then is added aloud:</n>')] + ETNE
KYRIE = ('Kýrie, eléison. Christe, eléison. Kýrie, eléison.', 'Lord, have mercy. Christ, have mercy. Lord, have mercy.')
PRECES = [('<h>Preces</h>', '<h>Preces</h>'), KYRIE, ('Pater noster <n>secreto.</n>', 'Our Father, <n>silently.</n>')] + ETNE
IUBE = (V + 'Iube, domne, benedícere.', V + 'Pray, sir, a blessing.')
B = {   # the blessings before the lessons, pp. 550-552
    1: ('Benedictióne perpétua benedícat nos Pater ætérnus.', 'May the eternal Father bless us with an everlasting blessing.'),
    2: ('Unigénitus Dei Fílius nos benedícere et adiuváre dignétur.', 'May the only-begotten Son of God vouchsafe to bless and help us.'),
    3: ('Spíritus Sancti grátia illumináre dignétur sensus et corda nostra.', 'May the grace of the Holy Ghost vouchsafe to enlighten our minds and hearts.'),
    4: ('Deus Pater omnípotens sit nobis propítius et clemens.', 'May God the Father almighty be gracious and merciful to us.'),
    5: ('Ad gáudia paradísi perdúcat nos misericórdia Christi.', 'May the mercy of Christ bring us to the joys of paradise.'),
    6: ('Ignem sui amóris accéndat Deus in córdibus nostris.', 'May God kindle in our hearts the fire of his love.'),
    7: ('Ille nos benedícat, qui sine fine vivit et regnat.', 'May he bless us who liveth and reigneth without end.'),
    '7h': ('Evangélica léctio sit nobis salus et protéctio.', 'May the reading of the Gospel be to us salvation and protection.'),
    8: ('Divínum auxílium máneat semper nobíscum.', 'May the divine help remain with us always.'),
    9: ('Ad societátem cívium supernórum perdúcat nos Rex Angelórum.', 'May the King of Angels bring us to the fellowship of the citizens of heaven.'),
}
TU = [(V + 'Tu autem, Dómine, miserére nostri.', V + 'But thou, O Lord, have mercy on us.'), (R + 'Deo grátias.', R + 'Thanks be to God.')]
MATEND = ('<n>Dicto Te Deum aut ultimo responsorio, quando Matutinum a Laudibus separatur, dicitur:</n>', '<n>After the Te Deum or the last responsory, when Matins is separated from Lauds, is said:</n>')
PRIMCAP = {'fest': [('<r>1 Tim. 1, 17</r>', '<r>1 Tim. 1:17</r>'), ('Regi sæculórum immortáli et invisíbili, soli Deo honor et glória in sǽcula sæculórum. Amen.', 'To the King of ages, immortal and invisible, the only God, be honour and glory for ever and ever. Amen.')],
           'fer': [('<r>Zach. 8, 19</r>', '<r>Zach. 8:19</r>'), ('Pacem et veritátem dilígite, ait Dóminus omnípotens.', 'Love ye truth and peace, saith the Lord almighty.')]}
DG = (R + 'Deo grátias.', R + 'Thanks be to God.')
IESU = ('Iesu Christe, Fili Dei vivi', 'Jesus Christ, Son of the living God')
def iesu(vla, ven, al, gloria=True):
    """the short responsory of Prime (p. 559), its verse by the season; al: with the double Alleluia (n. 229)"""
    if al: a, b = IESU[0] + ', miserére nobis, * Allelúia, allelúia.', IESU[1] + ', have mercy on us, * Alleluia, alleluia.'; c, d = 'Allelúia, allelúia.', 'Alleluia, alleluia.'
    else: a, b = IESU[0] + ', * Miserére nobis.', IESU[1] + ', * Have mercy on us.'; c, d = 'Miserére nobis.', 'Have mercy on us.'
    return [('<r>℟.br.</r> ' + a, '<r>℟.br.</r> ' + b), (R + a, R + b), (V + vla, V + ven), (R + c, R + d), (V + 'Glória Patri, et Fílio, et Spirítui Sancto.', V + 'Glory be to the Father, and to the Son, and to the Holy Ghost.'), (R + a, R + b)]
EXS = [(V + 'Exsúrge, Dómine, ádiuva nos.', V + 'Arise, O Lord, help us.'), (R + 'Et líbera nos propter nomen tuum.', R + 'And deliver us for thy name’s sake.')]
def al2(L): return [(a[:-1] + ', allelúia.', b[:-1] + ', alleluia.') for a, b in L]
CONF = 'quia peccávi nimis cogitatióne, locutióne, ópere et omissióne, mea culpa: precor '
CONE = 'that I have sinned exceedingly in thought, word, deed and omission, through my fault: I beseech '
CO = 'Confíteor Deo omnipoténti, et beátæ Maríæ semper Vírgini, et beáto Domínico Patri nostro, et ómnibus Sanctis'
CE = 'I confess to almighty God, to blessed Mary ever Virgin, to blessed Dominic our Father, '
MI = 'Misereátur %s omnípotens Deus, et dimíttat %s ómnia peccáta %s: líberet %s ab omni malo, salvet, et confírmet in omni ópere bono, et perdúcat %s ad vitam ætérnam.'
ME = 'May almighty God have mercy upon %s, forgive %s all %s sins, deliver %s from all evil, save and confirm %s in every good work, and bring %s to life everlasting.'
def confiteor(hour):
    P = 'Primam' if hour == 'Prima' else 'Completorium'; PE = 'Prime' if hour == 'Prima' else 'Compline'
    return [('⟦c⟧<n>A Prælato:</n>', '⟦c⟧<n>The Prelate:</n>'),
      ('⟦c⟧' + CO + ', et vobis, Fratres: ' + CONF + 'vos oráre pro me.', '⟦c⟧' + CE + 'to all the Saints, and to you, brethren, ' + CONE + 'you to pray for me.'),
      ('⟦c⟧<n>Chorus autem dicit:</n>', '⟦c⟧<n>The choir says:</n>'),
      ('⟦c⟧' + MI % ('tui', 'tibi', 'tua', 'te', 'te'), '⟦c⟧' + ME % ('thee', 'thee', 'thy', 'thee', 'thee', 'thee')),
      ('⟦c⟧<n>Respondet Prælatus:</n> Amen.', '⟦c⟧<n>The Prelate answers:</n> Amen.'), ('⟦c⟧<n>Postea chorus replicat:</n>', '⟦c⟧<n>Then the choir in turn:</n>'),
      ('⟦c⟧' + CO + ', et tibi, Pater: ' + CONF + 'te oráre pro me.', '⟦c⟧' + CE + 'to all the Saints, and to thee, Father, ' + CONE + 'thee to pray for me.'),
      ('⟦c⟧<n>Quo finito, Prælatus subiungit:</n>', '⟦c⟧<n>When this is finished, the Prelate adds:</n>'),
      ('⟦c⟧' + MI % ('vestri', 'vobis', 'vestra', 'vos', 'vos'), '⟦c⟧' + ME % ('you', 'you', 'your', 'you', 'you', 'you')), ('⟦c⟧' + R + 'Amen.', '⟦c⟧' + R + 'Amen.'),
      ('⟦f⟧<n>Quando non præest sacerdos, semel tantum ac simul ab omnibus sic dicitur:</n>', '⟦f⟧<n>When no priest presides, it is said thus, once only and by all together:</n>'),
      ('⟦f⟧' + CO + ': ' + CONF + 'beátam Maríam semper Vírginem, et beátum Domínicum Patrem nostrum, et omnes Sanctos oráre pro me.', '⟦f⟧' + CE + 'and to all the Saints, ' + CONE + 'blessed Mary ever Virgin, and blessed Dominic our Father, and all the Saints, to pray for me.'),
      ('⟦f⟧<n>Quo finito, qui præest dicit:</n> ' + MI % ('nostri', 'nobis', 'nostra', 'nos', 'nos') + ' ' + R + 'Amen.', '⟦f⟧<n>When this is finished, he who presides says:</n> ' + ME % ('us', 'us', 'our', 'us', 'us', 'us') + ' ' + R + 'Amen.'),
      ('⟦af⟧<n>Quando autem Frater solus dicit %s, dicat sic:</n>' % P, '⟦af⟧<n>When a Friar says %s alone, let him say:</n>' % PE),
      ('⟦a⟧' + CO + ': ' + CONF + 'beátam Maríam semper Vírginem, et beátum Domínicum Patrem nostrum, et omnes Sanctos oráre pro me.', '⟦a⟧' + CE + 'and to all the Saints, ' + CONE + 'blessed Mary ever Virgin, and blessed Dominic our Father, and all the Saints, to pray for me.'),
      ('⟦a⟧' + MI % ('mei', 'mihi', 'mea', 'me', 'me') + ' Amen.', '⟦a⟧' + ME % ('me', 'me', 'my', 'me', 'me', 'me') + ' Amen.')]
PERD = ('Per Dóminum nostrum Iesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti Deus: per ómnia sǽcula sæculórum.', 'Through our Lord Jesus Christ, thy Son, who liveth and reigneth with thee in the unity of the Holy Ghost, God, world without end.')
AMEN = (R + 'Amen.', R + 'Amen.')
PRIMOR = {'fest': [('In hac hora huius diéi tua nos, Dómine, reple misericórdia; ut per totum diem exsultántes in tuis láudibus iúgiter delectémur.', 'In this hour of this day, O Lord, fill us with thy mercy; that rejoicing through the whole day we may ever delight in thy praises.'), PERD, AMEN],
          'fer': [('Dómine Deus omnípotens, qui ad princípium huius diéi nos perveníre fecísti, tua nos hódie salva virtúte: ut in hac die ad nullum declinémus peccátum; sed semper ad tuam iustítiam faciéndam nostra procédant elóquia, dirigántur cogitatiónes et ópera.', 'O Lord God almighty, who hast brought us to the beginning of this day, save us this day by thy power: that on this day we may turn aside to no sin; but that our words may always proceed, and our thoughts and works be directed, to the doing of thy justice.'), PERD, AMEN]}
SANCTA = [('<h>Ad Pretiosa</h>', '<h>The Pretiosa</h>'), ('⟦f⟧<n>Pretiosa dicitur post Laudes vel post Primam. Finitis quæ de Martyrologio pronuntianda sunt, et responso Deo grátias, subiungitur:</n>', '⟦f⟧<n>The Pretiosa is said after Lauds or after Prime. When what is to be announced from the Martyrology is finished, and Thanks be to God answered, there is added:</n>'),
  (V + 'Pretiósa est in conspéctu Dómini.', V + 'Precious in the sight of the Lord.'), (R + 'Mors Sanctórum eius.', R + 'Is the death of his Saints.'), ('⟦f⟧<n>Oratio absque Orémus:</n>', '⟦f⟧<n>Prayer without Let us pray:</n>'),
  ('Sancta María et omnes Sancti intercédant pro nobis ad Dóminum: ut mereámur adiuvári ab eo, qui vivit et regnat per ómnia sǽcula sæculórum.', 'May holy Mary and all the Saints intercede for us with the Lord: that we may deserve to be helped by him, who liveth and reigneth for ever and ever.'), AMEN,
  ('<n>Deinde dicitur ter:</n>', '<n>Then is said three times:</n>')] + DEUS + [('<n>Postea subiungitur:</n>', '<n>Afterwards is added:</n>'), GP, KYRIE, ('Pater noster <n>secreto.</n>', 'Our Father, <n>silently.</n>')] + ETNE + [
  (V + 'Réspice, Dómine, in servos tuos et in ópera tua, et dírige fílios eórum.', V + 'Look, O Lord, upon thy servants and upon thy works, and direct their children.'),
  (R + 'Et sit splendor Dómini Dei nostri super nos, et ópera mánuum nostrárum dírige super nos: et opus mánuum nostrárum dírige.', R + 'And let the brightness of the Lord our God be upon us, and direct thou the works of our hands over us: yea, the work of our hands do thou direct.'), ('⟦f⟧<n>Oratio absque Orémus:</n>', '⟦f⟧<n>Prayer without Let us pray:</n>'),
  ('Dirígere et sanctificáre dignéris, Dómine, sancte Pater, omnípotens ætérne Deus, hódie corda et córpora nostra in lege tua et in opéribus mandatórum tuórum; ut hic et in ætérnum, te auxiliánte, semper salvi esse mereámur:', 'Vouchsafe, O Lord, holy Father, almighty and eternal God, to direct and sanctify this day our hearts and bodies in thy law and in the works of thy commandments; that here and for ever, by thy help, we may deserve to be always safe:'),
  ('Per Christum Dóminum nostrum.', 'Through Christ our Lord.'), AMEN]
BEV = ('Divínum auxílium máneat semper nobíscum.', 'May the divine help remain with us always.')
BRE = ('Reguláribus disciplínis ínstruat nos Magíster cæléstis.', 'May the heavenly Master instruct us in the discipline of the Rule.')
REGT = ('Séquitur in Régula beáti Augustíni Epíscopi.', 'The reading continues in the Rule of blessed Augustine, Bishop.')
REG = {   # p. 557: the reading of the Rule by the day of the week (1 = Monday)
    1: 'Hæc ígitur sunt: quæ ut observétis præcípimus in monastério constitúti. Primum, propter quod in unum estis congregáti, ut unánimes habitétis in domo: et sit vobis ánima una et cor unum in Deo.',
    2: 'Et non dicátis áliquid próprium: sed sint vobis ómnia commúnia. Et distribuátur unicuíque vestrum a præpósito vestro victus et teguméntum; non æquáliter ómnibus, quia non æquáliter valétis omnes: sed pótius unicuíque, prout cuíque opus fúerit.',
    3: 'Oratiónibus instáte horis et tempóribus constitútis. In oratório nemo áliquid agat, nisi ad quod factum est, unde et nomen accépit; ut si forte áliqui, étiam præter horas constitútas (si eis vacat) oráre volúerint, non eis sint impediménto qui ibi áliquid agéndum putáverint. Psalmis et hymnis cum orátis Deum: hoc versétur in corde, quod profértur in ore.',
    4: 'Lites, aut nullas habeátis, aut quam celérrime finiátis; ne ira crescat in ódium, et trabem fáciat de festúca et ánimam fáciat homicídam. Sic enim légitis: Qui odit fratrem suum, homicída est.',
    5: 'Carnem vestram domáte ieiúniis et abstinéntia escæ et potus: quantum valetúdo permíttit. Quanto autem áliquis non potest ieiunáre; non tamen extra horam prándii áliquid alimentórum sumat: nisi cum ægrótat.',
    6: 'Donet Dóminus ut observétis hæc ómnia, tamquam spirituális pulchritúdinis amatóres; et bono Christi odóre de bona vestra conversatióne fragrántes: non sicut servi sub lege, sed sicut líberi sub grátia constitúti.'}
PRETEND = [('Commemorátio Fratrum, Sorórum, Familiárium, Benefactórum defunctórum Ordinis nostri.', 'The commemoration of the Brothers, Sisters, members of the household, and Benefactors of our Order who are dead.'), ('Requiéscant in pace.', 'May they rest in peace.'), AMEN]
PRETEND2 = [(V + 'Osténde nobis, Dómine, misericórdiam tuam.', V + 'Show us, O Lord, thy mercy.'), (R + 'Et salutáre tuum da nobis.', R + 'And grant us thy salvation.')] + DV + [OREMUS,
  ('Actiónes nostras, quǽsumus, Dómine, aspirándo prǽveni et adiuvándo proséquere: ut cuncta nostra operátio a te semper incípiat, et per te cœpta finiátur: Per Christum Dóminum nostrum.', 'Go before our actions, we beseech thee, O Lord, by thy inspiration, and further them by thy help: that all our work may always begin from thee, and, begun by thee, be finished through thee: Through Christ our Lord.'), AMEN,
  (V + 'Adiutórium nostrum in nómine Dómini.', V + 'Our help is in the name of the Lord.'), (R + 'Qui fecit cælum et terram.', R + 'Who made heaven and earth.'), ('<n>Si non sequitur aliqua Hora, dicitur:</n>', '<n>If no Hour follows, is said:</n>')] + FIDEL
# Compline, pp. 563-568
C1 = [('<h>Lectio brevis</h>', '<h>Short lesson</h>'), IUBE, ('<r>Benedictio.</r> Noctem quiétam et finem perféctum tríbuat nobis omnípotens et miséricors Dóminus.', '<r>Blessing.</r> May the almighty and merciful Lord grant us a quiet night and a perfect end.'), AMEN, ('<r>1 Petri 5, 8-9</r>', '<r>1 Peter 5:8-9</r>'),
  ('Fratres: Sóbrii estóte et vigiláte, quia adversárius vester diábolus tamquam leo rúgiens círcuit, quærens quem dévoret: cui resístite fortes in fide. Tu autem, Dómine, miserére nostri.', 'Brethren: Be sober and watch, because your adversary the devil, as a roaring lion, goeth about, seeking whom he may devour: whom resist ye, strong in faith. But thou, O Lord, have mercy on us.'), DG]
C2 = [('<h>Confiteor</h>', '<h>I Confess</h>'), (V + 'Adiutórium nostrum in nómine Dómini.', V + 'Our help is in the name of the Lord.'), (R + 'Qui fecit cælum et terram.', R + 'Who made heaven and earth.'), ('Pater noster <n>secreto.</n>', 'Our Father, <n>silently.</n>'),
  ('⟦f⟧<n>Cum Completorium dicitur tamquam ultima precatio in fine diei, Pater noster hoc loco dicendum omittitur, et eius loco, in choro et in communi, fit examen conscientiæ per rationabile tempus protractum: quod convenienter servatur etiam in recitatione a solo.</n>', '⟦f⟧<n>When Compline is said as the last prayer at the end of the day, the Our Father to be said here is left out, and in its place, in choir and in common, there is an examination of conscience for a reasonable time: which is fittingly kept also when one recites alone.</n>')]
CONV = [(V + 'Convérte nos, Deus, salutáris noster.', V + 'Convert us, O God our Saviour.'), (R + 'Et avérte iram tuam a nobis.', R + 'And turn away thy anger from us.')]
CCAP = [('<h>Capitulum</h>', '<h>Chapter</h>'), ('<r>Ier. 14, 9</r>', '<r>Jer. 14:9</r>'), ('Tu in nobis es, Dómine, et nomen sanctum tuum invocátum est super nos: ne derelínquas nos, Dómine, Deus noster.', 'Thou, O Lord, art among us, and thy holy name is called upon us: forsake us not, O Lord our God.'), DG]
REDE = (V + 'Redemísti me, Dómine, Deus veritátis.', V + 'Thou hast redeemed me, O Lord, the God of truth.')
GLP = (V + 'Glória Patri, et Fílio, et Spirítui Sancto.', V + 'Glory be to the Father, and to the Son, and to the Holy Ghost.')
def manus(kind):
    if kind == 'pace':
        a = ('In pace in idípsum * Dórmiam et requiéscam.', 'In peace, in the selfsame, * I will sleep and I will rest.')
        return [('<h>Responsorium</h>', '<h>Responsory</h>'), ('<r>℟.br.</r> ' + a[0], '<r>℟.br.</r> ' + a[1]), (V + 'Si dédero somnum óculis meis et pálpebris meis dormitatiónem.', V + 'If I give sleep to my eyes, and slumber to my eyelids.'), (R + 'Dórmiam et requiéscam.', R + 'I will sleep and I will rest.'), GLP, (R + a[0], R + a[1])]
    if kind == 'al': a = ('In manus tuas, Dómine, comméndo spíritum meum, * Allelúia, allelúia.', 'Into thy hands, O Lord, I commend my spirit, * Alleluia, alleluia.'); b = ('Allelúia, allelúia.', 'Alleluia, alleluia.')
    else: a = ('In manus tuas, Dómine, * Comméndo spíritum meum.', 'Into thy hands, O Lord, * I commend my spirit.'); b = ('Comméndo spíritum meum.', 'I commend my spirit.')
    return [('<h>Responsorium</h>', '<h>Responsory</h>'), ('<r>℟.br.</r> ' + a[0], '<r>℟.br.</r> ' + a[1]), (R + a[0], R + a[1]), REDE, (R + b[0], R + b[1])] + ([] if kind == 'pass' else [GLP]) + [(R + a[0], R + a[1])]
CV = [(V + 'Custódi nos, Dómine, ut pupíllam óculi.', V + 'Keep us, O Lord, as the apple of thy eye.'), (R + 'Sub umbra alárum tuárum prótege nos.', R + 'Protect us under the shadow of thy wings.')]
VIS = ('Vísita, quǽsumus, Dómine, habitatiónem istam, et omnes insídias inimíci ab ea longe repélle: et Angeli tui sancti habitántes in ea nos in pace custódiant, et benedíctio tua sit super nos semper.', 'Visit, we beseech thee, O Lord, this dwelling, and drive far from it all the snares of the enemy: let thy holy Angels dwell in it to keep us in peace, and let thy blessing be upon us always.')
CEND = [('<n>Deinde detur benedictio hoc modo, si Prælatus benedicit:</n>', '<n>Then let the blessing be given in this way, if the Prelate gives it:</n>'), ('Benedíctio Dei omnipoténtis Patris, et Fílii, et Spíritus Sancti descéndat super vos, et máneat semper.', 'May the blessing of almighty God, the Father, and the Son, and the Holy Ghost, descend upon you, and remain for ever.'), AMEN,
  ('<n>Si sit alius, omisso super vos, dicat: super nos.</n>', '<n>If it is another, let him leave out upon you, and say: upon us.</n>')]
def salve(pt):
    al, ae = (' Allelúia.', ' Alleluia.') if pt else ('', '')
    a2 = (lambda L: al2(L)) if pt else (lambda L: L)
    return [('<h>Salve, Regina</h>', '<h>Hail, Holy Queen</h>'), ('<r>Ant.</r> Salve, Regína, mater misericórdiæ: vita, dulcédo et spes nostra, salve. Ad te clamámus éxsules fílii Hevæ. Ad te suspirámus geméntes et flentes in hac lacrimárum valle. Eia ergo, advocáta nostra, illos tuos misericórdes óculos ad nos convérte. Et Iesum, benedíctum fructum ventris tui, nobis post hoc exsílium osténde. O clemens, o pia, o dulcis Virgo María.' + al,
      '<r>Ant.</r> Hail, holy Queen, mother of mercy: our life, our sweetness, and our hope, hail. To thee do we cry, poor banished children of Eve. To thee do we send up our sighs, mourning and weeping in this valley of tears. Turn then, most gracious advocate, thine eyes of mercy towards us. And after this our exile show unto us the blessed fruit of thy womb, Jesus. O clement, O loving, O sweet Virgin Mary.' + ae)] + a2([
      (V + 'Dignáre me laudáre te, Virgo sacráta.', V + 'Vouchsafe that I may praise thee, O sacred Virgin.'), (R + 'Da mihi virtútem contra hostes tuos.', R + 'Give me strength against thy enemies.')]) + [OREMUS,
      ('Concéde nos fámulos tuos, quǽsumus, Dómine Deus, perpétua mentis et córporis salúte gaudére: et gloriósa beátæ Maríæ semper Vírginis intercessióne a præsénti liberári tristítia, et ætérna pérfrui lætítia. Per Christum Dóminum nostrum.',
       'Grant us thy servants, we beseech thee, O Lord God, to enjoy lasting health of mind and body: and by the glorious intercession of blessed Mary ever Virgin, to be delivered from present sorrow, and to enjoy eternal gladness. Through Christ our Lord.'), AMEN]
def lumen(pt):
    al, ae = (' Allelúia.', ' Alleluia.') if pt else ('', '')
    a2 = (lambda L: al2(L)) if pt else (lambda L: L)
    return [('<h>O lumen</h>', '<h>O light of the Church</h>'), ('⟦f⟧<n>Poterit deinde addi antiphona, versiculus et oratio de S. P. N. Dominico, ubi, pro more provinciæ vel conventus, de alio Sancto non fit memoria:</n>', '⟦f⟧<n>Then there may be added the antiphon, versicle and prayer of our holy Father Dominic, where, by the custom of the province or convent, there is no memory of another Saint:</n>'),
      ('<r>Ant.</r> O lumen Ecclésiæ, doctor veritátis, rosa patiéntiæ, ebur castitátis, aquam sapiéntiæ propinásti gratis: prædicátor grátiæ, nos iunge beátis.' + al, '<r>Ant.</r> O light of the Church, teacher of truth, rose of patience, ivory of chastity, thou hast freely poured out the water of wisdom: preacher of grace, join us to the blessed.' + ae)] + a2([
      (V + 'Ora pro nobis, beáte Pater Domínice.', V + 'Pray for us, blessed Father Dominic.'), (R + 'Ut digni efficiámur promissiónibus Christi.', R + 'That we may be made worthy of the promises of Christ.')]) + [OREMUS,
      ('Concéde, quǽsumus, omnípotens Deus: ut, qui peccatórum nostrórum póndere prémimur, beáti Domínici Confessóris tui, Patris nostri, patrocínio sublevémur. Per Christum Dóminum nostrum.', 'Grant, we beseech thee, almighty God: that we who are pressed down by the weight of our sins may be lifted up by the patronage of blessed Dominic, thy Confessor, our Father. Through Christ our Lord.'), AMEN,
      ('<n>Deinde subiungitur:</n>', '<n>Then is added:</n>')] + FIDEL
# the blessings before the lessons on the feasts of our Lady (pp. [23]-[29]), and on Saturday (p. [172])
BV = [('Alma Virgo vírginum intercédat pro nobis ad Dóminum.', 'May the loving Virgin of virgins intercede for us with the Lord.'), ('Sancta Dei Génetrix sit nobis auxiliátrix.', 'May the holy Mother of God be our helper.'), ('Nos cum Prole pia benedícat Virgo María.', 'May the Virgin Mary, with her loving Son, bless us.'),
      ('Ab hoste malígno erípiat nos Dei Génetrix Virgo.', 'May the Virgin Mother of God deliver us from the evil enemy.'), ('Iesus Maríæ Fílius sit nobis clemens et propítius.', 'May Jesus, the Son of Mary, be merciful and gracious to us.'), ('Stella María maris succúrrat piíssima nobis.', 'May Mary, most loving Star of the Sea, succour us.'),
      ('Evangélica léctio sit nobis salus et protéctio.', B['7h'][1]), ('In omni tribulatióne et angústia subvéniat nobis pia Virgo María.', 'In all tribulation and distress may the loving Virgin Mary come to our aid.'), ('Ad societátem cívium supernórum perdúcat nos Regína Angelórum.', 'May the Queen of Angels lead us to the fellowship of the citizens on high.'),
      ('Oret voce pia pro nobis Virgo María.', 'May the Virgin Mary pray for us with loving voice.')]
# Te Deum (pp. 552-553): its English verse by verse, the same on every day
TDE = [('Te Deum laudámus: * te Dóminum confitémur.', 'We praise thee, O God, * we acknowledge thee to be the Lord.'),
       ('Te ætérnum Patrem * omnis terra venerátur.', 'Thee, the everlasting Father, * all the earth doth worship.'),
       ('Tibi omnes Ángeli, * tibi Cæli et univérsæ Potestátes:', 'To thee all Angels, * to thee the Heavens, and all the Powers.'),
       ('Tibi Chérubim et Séraphim * incessábili voce proclámant:', 'To thee Cherubim and Seraphim, * with unceasing voice do cry:'),
       ('Sanctus, Sanctus, Sanctus * Dóminus Deus Sábaoth.', 'Holy, Holy, Holy * Lord God of Sabaoth;'),
       ('Pleni sunt cæli et terra * maiestátis glóriæ tuæ.', 'The heavens and the earth are full * of the majesty of thy glory.'),
       ('Te gloriósus * Apostolórum chorus,', 'Thee the glorious * choir of the Apostles.'),
       ('Te Prophetárum * laudábilis númerus,', 'Thee the praiseworthy * number of the Prophets.'),
       ('Te Mártyrum candidátus * laudat exércitus.', 'Thee the white-robed * army of Martyrs doth praise.'),
       ('Te per orbem terrárum * sancta confitétur Ecclésia,', 'Thee throughout the whole world * the holy Church doth confess:'),
       ('Patrem * imménsæ maiestátis;', 'The Father, * of an infinite Majesty.'),
       ('Venerándum tuum verum * et únicum Fílium;', 'Thy venerable, true * and only Son.'),
       ('Sanctum quoque * Paráclitum Spíritum.', 'Also the Holy Ghost, * the Paraclete.'),
       ('Tu Rex glóriæ, * Christe.', 'Thou art the King of Glory, * O Christ.'),
       ('Tu Patris * sempitérnus es Fílius.', 'Thou art the everlasting * Son of the Father.'),
       ('Tu, ad liberándum susceptúrus hóminem: * non horruísti Vírginis úterum.', "When thou tookest upon thee to deliver man, * thou didst not abhor the Virgin's womb."),
       ('Tu, devícto mortis acúleo, * aperuísti credéntibus regna cælórum.', 'Thou, having overcome the sting of death, * didst open to believers the kingdom of heaven.'),
       ('Tu ad déxteram Dei sedes, * in glória Patris.', 'Thou sittest at the right hand of God, * in the glory of the Father.'),
       ('Iudex créderis * esse ventúrus.', 'Thou art believed * to be the Judge that is to come.'),
       ('<n>(Sequens versus dicitur flexis genibus)</n> Te ergo quǽsumus, tuis fámulis súbveni, * quos pretióso sánguine redemísti.', '<n>(The following verse is said kneeling)</n> We therefore pray thee, help thy servants, * whom thou hast redeemed with thy precious Blood.'),
       ('Ætérna fac cum Sanctis tuis * in glória numerári.', 'Make them to be numbered with thy Saints, * in glory everlasting.'),
       ('Salvum fac pópulum tuum, Dómine, * et bénedic hereditáti tuæ.', 'O Lord, save thy people, * and bless thine heritage.'),
       ('Et rege eos, * et extólle illos usque in ætérnum.', 'And rule them, * and exalt them for ever.'),
       ('Per síngulos dies * benedícimus te.', 'Day by day * we bless thee.'),
       ('Et laudámus nomen tuum in sǽculum, * et in sǽculum sǽculi.', 'And we worship thy Name * ever, world without end.'),
       ('Dignáre, Dómine, die isto * sine peccáto nos custodíre.', 'Vouchsafe, O Lord, this day * to keep us without sin.'),
       ('Miserére nostri, Dómine, * miserére nostri.', 'O Lord, have mercy upon us, * have mercy upon us.'),
       ('Fiat misericórdia tua, Dómine, super nos, * quemádmodum sperávimus in te.', 'Let thy mercy, O Lord, be upon us, * as we have hoped in thee.'),
       ('In te, Dómine, sperávi: * non confúndar in ætérnum.', 'In thee, O Lord, have I hoped: * let me never be confounded.')]
