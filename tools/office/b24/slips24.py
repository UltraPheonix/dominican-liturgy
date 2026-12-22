"""The reader's slips in the 1924 text: those of Paschaltide and its Saints below, each read on the page image on 17 Dec 2026 (crops at
170 dpi); those of the rest of the book in fix/reading.json. They are words the machine joined, cut, or read without their accent. The book's own misprints are kept (pdf 708 "perpétuæ mórtis",
pdf 715 "finítum fuérit", pdf 712 "super eam scrípta"), and the words it prints without an accent (pretium, odium, proximos, pauperum).

assemble24 calls fix() on every Latin row and names every correction in the row's citation. Found by tools/check/word_diff24.py, which
compares the two machine readings of every page."""
import json, os, re, unicodedata
# (the reader, the page) : whole words, so a pair can go over any text
WORDS = [l.split() for l in """
ætérniam ætérnam 1288
tremendously tremendíque 1289
theologiæ theologíæ 1289
peragratis peragrátis 1290
cæpta cœpta 99
afflicciónem afflictiónem 1267
contingat contíngat 1268
Eccce Ecce 1260
volusti voluísti 1261
voluisti voluísti 1261
suscipere suscípere 1261
omnipotenti omnipoténti 126
adversarius adversárius 126
invictam invíctam 1294
scientiam sciéntiam 1294
utiliter utíliter 1295
sanguine sánguine 1295
Resurrectionis Resurrectiónis 1295
tultit tulit 1296
impietátiis impietátis 1296
veritatis veritátis 1296
credéis credátis 708
habeatis habeátis 708
lectione lectióne 708
ocísus occísus 709
vinceret vínceret 710
Sánuine Sánguine 1999
jejúnis jejúniis 1300
intelligentiam intelligéntiam 1300
periculis perículis 1302
providdéntia providéntia 1013
peccatis peccátis 1014
sufrágio suffrágio 1015
trigínita trigínta 1015
undique úndique 1015
fraterna fratérna 1017
constituit constítuit 1018
moléstis moléstiis 1305
caritásis caritátis 1305
Paupertáts Paupertátis 1305
succépit suscépit 1305
operam óperam 1306
vúnnera vúlnera 2024
jucunditatis jucunditátis 1307
habétes habéntes 1308
integérimæ integérrimæ 1308
amictus amíctus 1309
Eucharistiam Eucharístiam 1309
spectante spectánte 1309
cervical cervícal 1309
virginitatis virginitátis 1309
benedictio benedíctio 1310
maledictionis maledictiónis 1315
Apprehédit Apprehéndit 1317
plectétes plecténtes 1317
amplius ámplius 718
civitatis civitátis 718
dicétia dicéntia 1319
Testimóninium Testimónium 1319
credétes credéntes 1319
sesiónis sessiónis 1320
resurrecciónem resurrectiónem 1322
Societatis Societátis 1323
curículo currículo 1323
indidit índidit 1323
persecuciónibus persecutiónibus 1323
Missionarioórum Missionariórum 1323
militant mílitant 724
glorificent gloríficent 724
repromisit repromísit 1324
triunphántis triumphántis 1324
dilattióne dilatatióne 1325
pietatis pietátis 1325
nullius nullíus 1326
senserit sénserit 1326
segundo secúndo 1327
Exsültet Exsúltet 1327
Beáts Beátis 1328
hamantíssimus amantíssimus 1330
universus univérsus 1279
Laustamen Laus~tamen 1278
scéntes sciéntes 1331
redébant reddébant 1331
Jerúalem Jerúsalem 1331
solemnitatis solemnitátis 1331
fulónis fullónis 1332
prædicandum prædicándum 1332
obtigisset obtigísset 1332
moriendo moriéndo 1334
crucifixus crucifíxus 1334
potestatis potestátis 1336
repertúque repertúsque 1337
dubitaciónem dubitatiónem 1337
vúnera vúlnera 1338
sanitatis sanitátis 1338
venisti venísti 1339
ícidit íncidit 1340
fecisset fecísset 1340
effagitáre efflagitáre 729
justificaciónes justificatiónes 731
mandatis mandátis 731
suppícibus supplícibus 732
Móyes Móyses 1341
superatis superátis 1341
beneficétia beneficéntia 1343
devicit devícit 1343
invictum invíctum 1343
patratis patrátis 1344
humiles húmiles 1345
núbus núbibus 734
Inrepáta Increpáta 737
egrésio egréssio 737
intelligere intellígere 737
cæperis cœperis 738
fácerre fácere 741
commíteret commítteret 1348
Sígnificávit Significávit 1348
accipere accípere 1349
præliabántur prœliabántur 1350
prælium prœlium 1350
præliarétur prœliarétur 1351
intervencióne interventióne 1353
veritátsi veritátis 745
parítem paríetem 1356
Benedítio Benedíctio 1356
perdióne perditióne 1359
patiénția patiéntia 1363
delicias delícias 1364
perfectionis perfectiónis 1364
flagitatis flagitátis 1364
perfectioninem perfectiónem 1365
imbuit ímbuit 1365
caritatis caritátis 1366
sanctitatis sanctitátis 1368
exemplo exémplo 1369
Joannes Joánnes 748
solemnitáti solemnitátis 1321
supplicíbus supplícibus 732
mília míllia 749
conregaréntur congregaréntur 749
resurrectionem resurrectiónem 749
herditáti hereditáti 86
ætatis ætátis 1301
prædicationis prædicatiónis 1290
deinceps deínceps 1294
remittens remíttens 1999
prophetiæ prophetíæ 1331
significat signíficat 727
rectificans rectíficans 1344
Clarifica Clarífica 733
Facultatis Facultátis 1313
annua ánnua 1331
invocant ínvocant 1341
""".split('\n') if l.strip()]
PHRASES = [('cunctas illústrat. Ecclésias', 'cunctas illústrat Ecclésias'), ('virum péperitsine', 'virum péperit sine'), ('sanctitáti simágine', 'sanctitátis imágine'), ('F range esuriénti', 'Frange esuriénti'), ('In manus tuas Dómine Comméndo', 'In manus tuas Dómine * Comméndo'), ('Joseph, decus,\nCatque nostræ Certa spes', 'Joseph, decus, atque nostræ\nCerta spes'), ('Joseph decus,\natque nostræ Certa spes', 'Joseph decus, atque nostræ\nCerta spes'), ('E míssus e castro', 'Emíssus e castro'), ('quib bus', 'quibus'), ('nutú que pendébat', 'nutúque pendébat'), ('intercedéntibus beáti Domínico', 'intercedéntibus beátis Domínico'), ('Corónat Regem omnium', 'Corónat Regem ómnium'), ('mén tibus', 'méntibus'), ('men tibus', 'méntibus'), ('mens tibus', 'méntibus'), ('glóriæ induite eum', 'glóriæ índuit eum'), ('parsemper', 'par semper'), ('ECÉxit', 'porréxit'), ('Omniumsinguláriumgrátiárum', 'Omnium singulárium gratiárum'),
           ('de quanatus est', 'de qua natus est'), ('Domí nico', 'Domínico'), ('Inter céde', 'Intercéde'), ('discurr erunt', 'discurrérunt'),
           ('Oquam pulchra', 'O quam pulchra'), ('non creditis quia', 'non credis quia'), ('vobis, expedit vobis', 'vobis, éxpedit vobis'),
           ('Orante sancto Cleménte', 'Oránte sancto Cleménte'),          # pdf 1883, page image 22 Dec 2026
           ('Et laudamus nomen tuum', 'Et laudámus nomen tuum'),          # Te Deum (p. 10, pdf 86, page image 22 Dec 2026): no accented word stands beside it
           ('rite probatis', 'rite probátis'), ('prælia Dómini præliári', 'prœlia Dómini prœliári'), ('stúdio Hierosólymam', 'stúdio Jerosólymam')]
_R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 'reading.json'), encoding='utf-8'))
WORDS += [[a, b.replace(' ', '~'), p] for a, (b, p) in _R['words'].items() if a not in {w[0] for w in WORDS}]
def _n(w):
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(c) != 'Mn')
    return '' if re.fullmatch(r'[a-z]|rr|vv|ij|iij|iv|vj|vij|viij|ix|ant|lectio', w) else w       # the signs and headings between two pieces
SPLIT = [(re.compile(r'(?<!\w)' + re.escape(_a) + r'(?!\w)'), _a, _b) for _a, _b, _pg in _R.get('split', [])]
CTX = {}
for _a, _b, _p, _x, _pg in _R['ctx']: CTX.setdefault(_a, []).append((_b, _n(_p), _n(_x)))
TOK = re.compile(r'[^\W\d_]+')
WD = {a: b.replace('~', ' ') for a, b, _ in WORDS}
def _nb(la, m):
    """the words before and after (the markup and the signs left out)"""
    x = re.sub(r'</?\w>|<r>.*?</r>', ' ', la[max(0, m.start() - 60):m.start()]); y = re.sub(r'<r>.*?</r>|</?\w>', ' ', la[m.end():m.end() + 60])
    x = TOK.findall(x); y = TOK.findall(y)
    return (_n(x[-1]) if x else ''), (_n(y[0]) if y else '')
ACC = re.compile('[áéíóúýǽÁÉÍÓÚ]')
def fix(la):
    """(text, corrections). A word read without its accent is corrected only beside accented text: the rubrics print no accents"""
    out = []
    for x in re.findall(r'\w*\ufffd\w*', la): out.append('%s → %s' % (x, x.replace('\ufffd', 'át')))        # a sign the reader left unread, six times in the book, always "át" (pdf 478, 508, 906, 966, 1278, 614: read on the page images)
    la = la.replace('\ufffd', 'át')
    for a, b in PHRASES:
        if a in la: la = la.replace(a, b); out.append(('%s → %s' % (a, b)).replace('\n', ' / '))
    for rx, a, b in SPLIT:          # a word the reader cut in two ("mór tui"), seen on the page
        if a in la and rx.search(la): la = rx.sub(b, la); out.append('%s → %s' % (a, b))
    def f(m):
        w = m.group(0)
        if w in WD:
            near = la[max(0, la.rfind('\n', 0, m.start())):m.start()][-75:] + ' ' + la[m.end():m.end() + 75].split('\n')[0]
            if ACC.search(w) or ACC.search(near): x = '%s → %s' % (w, WD[w]); out.append(x) if x not in out else None; return WD[w]
        elif w in CTX:
            p, n = _nb(la, m); c = [b for b, p_, n_ in CTX[w] if p and p == p_ and (not n or not n_ or n == n_) or n and n == n_ and (not p or not p_)]
            if c: x = '%s → %s' % (w, c[0]); out.append(x) if x not in out else None; return c[0]
        return w
    la = TOK.sub(f, la)
    return la, out

# signs and line ends the reader left in the text, each seen on its page (17 Dec 2026): (pattern, text)
SIGNS = [(re.compile(a), b) for a, b in (
    (r'Tu autem\.\.\. (?=Tu autem Dómine miserére nostri\.)', ''),                              # the cue and the clause
    (r'Hæc dicit\.\.\. Tu autem Dómine miserére nostri\.', 'Hæc dicit Dóminus Deus: Convertímini ad me, et salvi éritis.'),      # the cue "Hæc dicit" of the lessons of Isaias: "per clausulam Hæc dicit Dóminus Deus, loco clausulæ Tu autem Dómine" (p. 210, pdf 288)
    (r'(Et ego nesciébam\.|Hódie huic dómui salus a Deo facta est\.) T\. P\. Allelúia, allelúia\.', r'\1'),      # the Dedication, 22 October: the Allelúia of Paschaltide (pdf 1915-1924)
    (r'(quæ illi per peccátum accésserat|et mácula non est in te|lámpadis resplenduísse commémorat|duódecim tríbuum filiórum Israël) (?=Tu autem)', r'\1. '),      # the full stop at the end of the lesson (pdf 613, 1591, 1721, 1867)
    (r'(<h>Memoria )In Ecclesiis consecratis: Dedicatio(?= )', r'\1Dedicationis'), (r'(<h>Memoria )Cathedra Antiochena(?= )', r'\1Cathedræ Antiochenæ'),      # our headings: the feast's title in the genitive
    (r'(<h>Memoria )Conceptio Immaculata(?= )', r'\1Conceptionis Immaculatæ'), (r'(<h>Memoria )Festum(?= )', r'\1Festi'), (r'(<h>Memoria )(Festivitas|Nativitas)(?= )', lambda m: m.group(1) + m.group(2)[:-1] + 'tis'),
    (r'(<h>Memoria (?:Assump|Commemora|Impress|Præsenta|Transla|Visita|Appari)[st]?i)o(?= )', r'\1onis'),
    (r'<r>Exod\. 15\. -19</r>', '<r>Exod. 15, 1-19</r>'),                                          # pdf 223: a worn 1
    (r'(De libro )segundo(?= Regum)', r'\1secúndo'), (r'solemnitátis? s (?=hodiérnæ)', 'solemnitátis '),      # pdf 849, 1192
    (r'(scrutábor mandáta Dei) me(?=\.)', r'\1 mei'), (r'(clarum genus) onne(?= )', r'\1 omne'),      # pdf 592, 1287
    (r'(?<= )\*(?=[A-ZÆŒa-zæœáéíóúý])', '* '), (r'(?<=[a-zæœáéíóúý,])\* (?=[A-ZÆŒa-zæœáéíóúý])', ' * '),      # the space the reader lost beside the star
    # words read wrong that are words too, found by setting the text beside the Breviaries of 1909 and 1962, the Vulgate and the Antiphonary of 1933 (17 Dec 2026), each seen on its page
    (r'(Unde|fácinus; quanta|Quis,|Sed quid,) puta(?=,? (?:in toto|animadversióne|puer iste|mandávit))', r'\1 putas'),      # pdf 403, 549, 1431, 1739
    (r'(quæ est Corínthi, )sanctificáti(?= in)', r'\1sanctificátis'), (r'Falcóninium', 'Falcónium'),      # pdf 455, 1151
    (r'(hoc autem) docébat(?= de templo)', r'\1 dicébat'), (r'(cum) docéndi(?= vi plúrimum)', r'\1 dicéndi'),      # pdf 583, 1313
    (r'(sicque ad) penetránda(?= peccáta)', r'\1 perpetránda'), (r'(hanc unitátem) natúram(?= totus)', r'\1 naturálem'),      # pdf 765, 788
    (r'repromissióne(?= accípiant qui vocáti)', 'repromissiónen'), (r'(convívium) peregrínos(?= illi)', r'\1 peregríno'),      # pdf 1457, 849
    (r'(váriis linguis) loquerétur', r'\1 loqueréntur'), (r'(ad Vénetæ) dictiónis', r'\1 ditiónis'), (r'(corvo) ministráte', r'\1 ministránte'),      # pdf 1502, 1511, 1532
    (r'dissemináti(?= éthnicæ)', 'disseminátis'), (r'(Dóminum nostrum) Jesus(?= Christum)', r'\1 Jesum'), (r'(Ordinis) Cisterciénsis(?= ecclésias)', r'\1 Cisterciénsium'),      # pdf 1535, 1554, 1606
    (r'(rore prævéntam,?) virginitáti(?= et)', r'\1 virginitátis'), (r'(ex progénie) Maríæ(?= exórta)', r'\1 María'),      # pdf 1633, 1653
    (r'(et obediéntiæ) virtútem(?= mirabíliter)', r'\1 virtúte'), (r'(et) humilitáti(?= infúnde)', r'\1 humilitátis'),      # pdf 1770, 1803
    (r'(delíctis, et) peccáti(?= vestris)', r'\1 peccátis'), (r'(ad sanitátem) flexérunt', r'\1 reduxérunt'),      # pdf 498, 1837
    (r'(qui cónspicis quia) Dex(?= nulla)', r'\1 ex'), (r'(ut ejus) ex(?= exémplo vivéntes)', r'\1'), (r'perfúctus', 'perfúnctus'),      # pdf 1848, 1755, 1042, 1055
    (r'effagitárunt', 'efflagitárunt'), (r'(gemma) Catharínæ(?=: ave)', r'\1 Catharína'), (r'(et Missa) celebrátur(?=\.)', r'\1 celebrétur'),      # pdf 1072, 1890, 1208
    (r'(ígneis,) in tus(?= facta)', r'\1 intus'), (r'(cum) Sócii(?= tuis)', r'\1 Sóciis'), (r'(a veritátis) prædicatióni(?= defecérunt)', r'\1 prædicatióne'),      # pdf 764, 1389, 1491
    (r'(^|\n)A stipulántur', r'\1Astipulántur'), (r'(^|\n)O baudíte', r'\1Obaudíte'), (r'(^|\n)N os ergo', r'\1Nos ergo'),      # pdf 1560, 1635, 1817: the large first letter
    (r'(?<=[Tt]amquam )flu men', 'flumen'),
    (r'actriduánis', 'ac triduánis'), (r'Extunc(?=, et modo)', 'Ex tunc'), (r'Quare(?= in vulgus eláta)', 'Qua re'), (r'(sacrum sæpe) sánguine 1(?= effundébat)', r'\1 sánguinem'),      # pdf 1877, 1480, 1076, 1689 (a broken m)
    (r'(derelíquit\.) R\. 1x\. Videns crucem Andréas[^\n]*?dimíttas errántem\.(?= Tu autem)', r'\1'),      # pdf 1041: the ninth responsory, which has its own place, read with the lesson
    (r'-?\x08', ''),                                                                              # a line end ("lumb-|os", pdf 897)
    (r'\(I,ib\. ', '(Lib. '), (r'\(I\. 1 Comm\.', '(L. 1 Comm.'),                                 # pdf 1437, 423
    (r'sancti Bernárdi Abbá(?:lis|ti)(?=<)', 'sancti Bernárdi Abbátis'),                          # pdf 405, 1651
    (r'Ex Epístola santi Cypriáni', 'Ex Epístola sancti Cypriáni'),                               # pdf 1493 prints "santi"
    (r'<r>Cap\. 0</r>(?=\nFili, a juventúte tua)', '<r>Cap. 6</r>'), (r'<r>Cap\. -</r>(?=\nIn illo témpore: Ibat Jesus)', '<r>Cap. 7</r>'),      # worn figures: Eccli. 6, 18 (pdf 1208), Luc. 7, 11 (pdf 982)
    (r'<r>Cap\.</r>(?=\nOnus verbi Dómini ad Isra)', '<r>Cap. 1</r>'),                             # the figure not printed: Mal. 1, 1 (pdf 958)
    (r'<r>Ga\. 6</r>', '<r>Gal. 6</r>'), (r'<r>2 Cor\. 9</r>(?=\nHortámur vos)', '<r>2 Cor. 6</r>'),      # worn letters (pdf 1672, 95); 2 Cor. 6 as at Terce
    (r'(De Epístola prima ad Corínthios</r>\n<r>)Cor\. 6', r'\1Cap. 6'),                           # pdf 461 prints "Cor. 6" for "Cap. 6"
    (r'<r>\* Cap\. ', '<r>Cap. '), (r'\n<r>\*</r>(?=\n)', ''),                                     # the sign of a note (pdf 1234-1236, 1384-1385)
    (r'<r>(Léctio sancti Evangélii, quæ modo in vestris áuribus lecta est, fratres caríssimi, quæstióne ánimum pulsat: sed pulsatióne sua vim discretiónis índicat\.)</r>\n', r'\1 '),      # the homily's first sentence (pdf 686)
    (r'(?<=<n>)" (?=Quando ad Laudes dictus fuerit)', '¶ '),                                       # the paragraph sign (pdf 152)
    (r'Stolam glória Índuit eum', 'Stolam glóriæ índuit eum'),                                    # pdf 1214 prints "glória"; "Stolam glóriæ" on pdf 1012 and everywhere else
    (r'amplexátus?\$', 'amplexátus'),                                                              # a damaged s (pdf 1827)
    (r'Dó-- minus', 'Dóminus'),                                                                  # Ps. 94, p. 56 (pdf 134): "quia ipse est Dó-|minus"
    (r'-\\+(?=[a-zæœáéíóúýǽ])', ''), (r'(?<=,)\\+(?=\w)', ' '),                                  # a line end kept as a stroke: "do-|ctóre" (pdf 1216), "erumpéntibus,|ómnia" (pdf 1231)
    (r'(?<=[a-zæœáéíóúýǽ])-\n(?=[a-zæœáéíóúýǽ])', ''),                                             # "beáto Domí-|nico" (p. 30, pdf 108)
    (r'(rúgiens círcuit,|in omni|quibus(?=\njurávi in ira))\n(?=[a-zæœáéíóúýǽ])', r'\1 '),                # pdf 126-127, 509-510: one sentence
    (r'(Ant\.</r> Memor esto congregatiónis tuæ, )Dó-(?=\n|$)', r'\1Dómine, quam possedísti ab inítio.'),      # pdf 228 | 229
    (r'Et floré-, allelúia\.', 'Et florébit in ætérnum ante Dóminum, allelúia.'),                 # pdf 1358, two columns
    (r'(<h>Preces</h>\nKyrie eléison\. Christe eléison\. Kyrie eléison\. Pater)$', r'\1 noster. Et ne nos. Dóminus vobíscum.'),      # pdf 158, two columns
    (r'(Et ne nos\. Dóminus vobíscum\. Orémus\.?) Oratio (?:Feriæ|Dominicæ)\.', r'\1'),            # pdf 158-162: a rubric
    (r'(^|\n)(?:<n>)?1 (Quando autem Frater solus dicit Completorium, dicat sic:)(?:</n>)?', r'\1<n>\2</n>'),      # pdf 127: the number of the note
    (r'<n>T (Si sit alius, omisso super vos)', r'<n>\1'),                                         # pdf 129
    (r'(?<=: )(?:\+|··) (?=[A-ZÆŒ])', '* '),                                                     # a broken asterisk: pdf 1111, 1124, 1178, 1199
    (r'(?<=\w)·(?= )', ''), (r'(<r>Ant\.</r> )Ant\. ', r'\1'),                                   # a speck (pdf 786); "Ant." twice (pdf 2020-2023)
    (r'(<r>℟\.</r> )(?:[ivx]+j?:|[ivx]+j?(?= [A-ZÆŒ][a-zæœáéíóú])) ', r'\1'),                      # "R. viij: Date ei" : the responsory's own number (pdf 521, 2022)
    (r'(<r>Ant\.</r> )Invitatorium, ', r'\1'), (r'(decorávit),Ven', r'\1, Ven'),                  # pdf 134, 1486
    (r'(<r>Ant\.</r> [^\n]*?) [XV]\'?\. [^\n]* Léctio sancti Evangélii secúndum \w+(?=\n|$)', r'\1'),            # the versicle and the next heading run into the antiphon (pdf 1111)
    (r'<r>Cap\. S</r>', '<r>Cap. 8</r>'),                                                        # pdf 386: "Lectio j Cap. 8" (Romans 8)
    (r'Cap\. c (?=Et respóndens Job)', 'Cap. 9 '),                                              # pdf 895: a broken 9 (the text is Job 9)
    (r'(</r>\n)(Tract\. 51 in Joan\. 12-13; et Tract\. 117 in Joan\.? 19-21)\) ', r'\1<r>(\2)</r>\n'),      # pdf 2142: the source, printed without its first bracket
    (r'<r>(Cap\. \d+(?: et \d+)?) ([A-ZÆŒ][^<]{80,})</r>', r'<r>\1</r>\n\2'),                       # pdf 567: the lesson read into its heading
    (r'(<h>Capitulum</h>\n)<r></r>\n((?:[1-4] )?[A-Z][a-zæ]+\.? \d+) (?=[A-ZÆŒ])', r'\1<r>\2</r>\n'),      # "2 Cor. 6 Ecce nunc" (pdf 570)
    )]
BLESS = re.compile(r'(?<=\.) (?:Jube domne benedícere\. )?Benedictio [A-ZÆŒ][^\n]*R\. Amen\.[^\n]*')          # the blessing of the next lesson, which has its own place, read with the responsory
CUE = re.compile(r'(\n<r>[℣℟]\.</r> [^\n]*?)(?<=[a-zæœáéíóúýǽ])\.? R\. ([A-ZÆŒ][^.\n]{2,45}\.)(?=\n|$)')             # Lent: "Glória... omitted, R. Ubi est Abel." : the responsory begun again (pdf 513 ff.)
# a responsory's V. that the reader did not write ("W.", or nothing), each seen on its page (pdf 1921, 1961, 1072), and the star of the repeated part, worn
# on the page to a dot or a dash: its place is that of the words repeated after the V. (17 Dec 2026, proofreading)
RVERS = ('Hæc est domus Dómini fírmiter ædificáta', 'Domum tuam Dómine decet sanctitúdo', 'Cumque evigilásset Jacob quasi', 'Deus enim creávit me in justítia')
def _star(r, cue):
    """r with "* " before the words of the repetition; None when their place is not plain"""
    if re.match(r'Allelúia\W*$', cue):
        m = re.search(r', (?=Allelúia, allelúia\.)', r)
        return r[:m.start()] + ', * ' + r[m.end():] if m else None
    w = re.findall(r'[^\W\d_]+', cue)[:3]
    while w:
        m = [x for x in re.finditer(r'(?<!\w)' + r'[\s,]+'.join(re.escape(q) for q in w) + r'(?!\w)', r, re.I) if x.start() > 12]
        if len(m) == 1: return re.sub(r'\s*[—–†-]*\s*$', '', r[:m[0].start()]) + ' * ' + r[m[0].start():]
        if len(m) > 1: return None
        w.pop()
    return None
def mend_resp(la):
    """(text, notes) of a row headed Responsorium"""
    out = []; L = la.split('\n'); n = next((i for i, l in enumerate(L) if l.startswith('<r>℟.</r> ')), None)
    if n is None: return la, out
    if '℣' not in la and ' V. ' not in la:
        t = L[n]; k = next((t.find(v) for v in (' W. ',) + RVERS if v in t), -1)
        if k > 0 and len(L) == n + 1:
            a, b = t[:k].rstrip(), re.sub(r'^ ?W\. ', '', t[k:]); q = re.split(r'\s*—\s*', b)
            x = [a, '<r>℣.</r> ' + q[0].strip()]
            for z in q[1:]: x.append(('<r>℣.</r> ' if z.startswith('Glória') else '<r>℟.</r> ') + z.strip())
            L[n:] = x; out.append('the V. the reader left out')
    if '*' not in L[n]:
        if 'breve' in L[0] and len(L) > n + 1 and L[n + 1].startswith('<r>℣.</r>'):
            sent = re.split(r'(?<=[.?!]) ', re.sub(r' ?Glória.*$', '', L[n + 1][len('<r>℣.</r> '):]).strip()); cue = sent[-1] if len(sent) > 1 else 'Allelúia' if re.search(r', Allelúia\.$', sent[0]) else None; body, rest = L[n], ''
        elif len(L) > n + 1 and L[n + 1].startswith('<r>℣.</r>'): cue = next((re.sub(r'<[^>]*>|℟\.', '', l).strip() for l in L[n + 2:] if l.startswith('<r>℟.</r>')), None); body, rest = L[n], ''
        else:
            m = re.match(r'(.*?)( V\. .*)$', L[n]); cue = None; body = rest = ''
            if m:
                g = re.match(r' V\. .*?[.:?!] ?([^.:]+)\.? Glória', m.group(2)); body, rest = m.group(1), m.group(2)
                sent = re.split(r'(?<=[.?!]) ', re.sub(r'\.? Glória.*$', '.', m.group(2)[4:])); cue = sent[-1] if len(sent) > 1 else None
        if cue:
            h = body[:len('<r>℟.</r> ')]; x = _star(body[len(h):], cue)
            if x: L[n] = h + x + rest; out.append('the star before the repeated part ("%s")' % cue[:40])
    L[n] = re.sub(r'(?<=\S)\*(?= )', ' *', L[n])
    return '\n'.join(L), out
REFB = r'(?:Cap|Tim|Par|Joann?|Cor|Jer|Hebr|Jac|Reg|Rom|Thren|Act|Petr|Thess|Apoc|Isa|Is|Eccli|Eccl|Sap|Prov|Cant|Gen|Exod|Luc|Matth|Marc|Gal|Ephes|Eph|Phil|Philipp|Coloss|Col|Tit|Joel|Mach|Dan|Zach|Tob|Judith|Esth|Job|Deut|Num|Lev|Jos|Ezech|Mich|Malach|Hab|Habac|Os)'
REFL = re.compile(r'<r>((?:I |\d )?%s\.? )([^<]{1,22})</r>' % REFB)
def refs(la):
    """the book's old-style figure 1 has the form of a small capital I: "Hebr. I" = 1, "Jer. II" = 11 (seen on pdf 568, 588, 782, 1174, 2009, 2023)"""
    def f(m):
        a, b = m.group(1), m.group(2)
        if re.search(r'[a-zæœ]{3}', b): return m.group(0)
        return '<r>%s%s</r>' % (re.sub(r'^I ', '1 ', a), re.sub(r'\bI{1,2}\b', lambda z: '1' * len(z.group(0)), b))
    return REFL.sub(f, la)
def signs(la):
    """(text, what was mended)"""
    out = []
    for rx, b in SIGNS:
        x = rx.sub(b, la)
        if x != la: out.append('a sign or a line end: "%s"' % rx.search(la).group(0).replace('\n', ' / ')[:60]); la = x
    x = refs(la)
    if x != la: out.append('the old-style figure 1 read as I'); la = x
    if la.startswith('<h>Resp'):
        x = BLESS.sub('', la); x = re.sub(r'(?<=\.) (?:Sermo|Homilía|Ex libro|Ex Tractátu|De Sermóne) (?:sancti|beáti) [^\n]*$', '', x); x = CUE.sub(lambda m: m.group(1) + '.\n<r>℟.</r> ' + m.group(2), x)
        if x != la: la = x
        la, y = mend_resp(la); out += y
    return la, out

# ---- rubrics the book prints at the end of a piece, read into the piece itself (17 Dec 2026). They are not part of the prayed text: left out of it
# and named in the row's citation. Each opening below was met in a built day and read on its page; tools/check/rubric_in_text.py finds new ones
# (the book prints its rubrics without accents).
_END = r'[^\n]*?(?=\n|$| Tu autem Dómine miserére nostri\.)'
TAILS = [re.compile(x) for x in (
    r'(?<= Per\.) Postea fiat(?= Memoria de Cruce|\n|$)',                                                          # p. 619 (pdf 697): "Postea fiat Memoria de Cruce"
    r' Infra I et II Hebdomadam:(?=\n|$)',                                                       # the Psalter's heading before the short responsories of Lent (pdf 155, 158, 162)
    r' Pro Evangelistis:(?=\n|$)',                                                                # the Commune Apostolorum (pdf 1939)
    r' Tu autem Dómine\.\.\.(?= Tu autem Dómine miserére nostri\.)',                            # pdf 1280
    r'(?<=<r>℟\.</r> )Extra T\.? ?P\.? (?=Et vocábis nomen ejus Jesum)',                          # S. Joseph (pdf 1232)
    r'(?:(?<=\n)|^)(?:Totum Duplex|Semiduplex|Duplex|Simplex) (?=[A-ZÆŒ])',                       # the rank read with the prayer ("Duplex Oratio")
    r' ?(?:¶ |— )?Ad Horas Psalmi de Dominica, ad Primam tamen' + _END,
    r'\s*Hoc R\. ix\. Laudábilis pópulus, semel lecto, loco illius in sequentibus Dominicis dicatur:?',
    r' Canticum Te Deum, pag\. 9\.?' + _END,
    r'\s*Vel una ex Antiphonis pagina 238 positis' + _END,          # p. 232 (pdf 310): from 17 December
    r'\s*Sic terminantur omnes Hymni usque ad Completorium sequentis diei inclusive\.?',
    r' (?:Ad Memoriam|Fit Memoria|Memoria) de (?:Cruce|B\.? Maria|beata Maria)' + _END,
    r' Responsoria i{1,3}j? Nocturni Dominicæ' + _END,
    r' Die \d{1,2} \(anno vero bissext' + _END,
    r' Quando hæc Oratio dicitur ad Memoriam' + _END,
    r' Hodie qui non intersunt Choro' + _END,
    r' Cetera de Comm\. unius' + _END,
    r' TEMPORE PASCHALI, ad ' + _END,
    r' POST TRINITATEM omnia fiant' + _END,
    r' (?:Utrumque )?Completorium (?:aut )?de (?:Dominica|Feria)' + _END,
    r' Si Vigilia anticipetur Sabbato' + _END,
    r' AD PRETIOSA Evangelium' + _END, r' Non fiat aliqua Memoria\.(?=\n|$)',
    r' In j Vesperis et Laudibus Memoria S' + _END, r' In Laudibus Memoria SS?\. ' + _END, r' Ante Septuagesimam addatur Allelúia\.',
    r' ?Psalmus ?Laudáte púeri,? cum ceteris' + _END,
    r' Non fiat aliqua Memoria\. Dóminus vobíscum' + _END, r' Non dicantur Preces\. Dóminus vobíscum' + _END,      # pdf 614: the versicles before and after the prayer, printed out in the Triduum's eve
    r' In Vesperis Ant\. (?=Omnis, qui petit)' + _END,    # pdf 730
    r' RR?\. de (?:I{1,3} Nocturno|Feria)' + _END, r' Vesperæ de sequenti sine' + _END, r' Ad Horas,? Ant(?:iphonæ|\.) et Psalmi de' + _END,
    r' Psalmus Dixit(?: Dóminus)?\.?(?=\n|$)', r' Si die 30 Decembris fiat Officium' + _END, r'\s*RR\. ut in Officio Dominicæ secundum ordinem Feriarum' + _END, r'\n?Hæc Stropha Sit Trinitáti, dicitur tantum' + _END, r' Ad Horas,? Antiphonæ et Psalmi Feriæ' + _END, r' Oratio Præsta, quæsumus Dómine, sic nos ab épulis' + _END,
    r' Et fit Memoria Dominicæ occurrentis' + _END, r'(?<!>) ?Omissa resumptione, statim' + _END, r' Dominicæ post Octavam Trinitatis usque ad Adventum' + _END,
    r' Si fuerint plures Dominicæ post Octavam' + _END, r' Ultima verba hujus Antiphonæ' + _END,
    r'(?<=R\. Amen\.) (?:Sermo|Homilía|Ex libro|Ex Tractátu|De Sermóne|Léctio) sancti [^\n]*(?=\n|$)',            # the heading of the next lesson, read with the blessing
    r' Ad Laudes Psalmi de Dominica' + _END, r' Ad Horas Antiphonæ et Psalmi de' + _END, r' Post tres Psalmos feriales additur' + _END,
    r' \((?:Ex bulla Canon|Ex Aurelio Prudentio)[^)\n]*\)\.?',
    r' \(Si in prima Dominica post Octavam' + _END,
    r' Si Dominicæ post Octavam Trinitatis' + _END,
    r' Postquam præcedens Historia' + _END,
    r' Quoties R\. iij vel vj' + _END,
    r' Hæc Oratio dicatur etiam ad Tertiam' + _END, r' Memoria de S\. Emerentiana Virgine et Martyre\.(?=\n|$)',
    r' Vesperæ de sequenti, Memoria de præcedenti' + _END, r' Et fiat Memoria præcedentis et' + _END,
    r' Hæc Historia Peto Dómine, dicatur hodie' + _END,
    r' Omnia,? ut in Communi \w+' + _END, r' Fiat Memoria de Octava Trinitatis' + _END, r' Conclusio brevis: Christum' + _END, r' Et fiat Memoria sequentis Festi' + _END, r' Ubi vero [Ff]estum S\. ' + _END,
    r'\n¶ Antiphonæ, tam per Annum' + _END, r'\n¶ Antiphona Allelúia, in hac' + _END,
    r'\nIn Adventu: Antiphona, etiam ad Tertiam' + _END, r'\nPer Annum et Tempore Paschali: Ant\. Allelúia' + _END)]
KEEP = [re.compile(x) for x in (r' Finita Oratione \(et facta Memoria Dominicæ' + _END,)]          # rubrics the reader needs where they stand: shown in red (the Vespers of the Dead after those of All Saints, p. 1744)
def rubrics(la):
    """(text without the rubrics read into it, those rubrics)"""
    cut = []
    def f(m): x = m.group(0).strip(); cut.append(x) if x not in cut else None; return ''
    for rx in KEEP: la = rx.sub(lambda m: '\n<n>%s</n>' % m.group(0).strip(), la)
    for rx in TAILS: la = rx.sub(f, la)
    la = re.sub(r'(<h>Capitulum</h>\n)(?:<r></r>\n)?((?:[1-4] )?[A-Z][a-zæ]+\.? \d+(?: et \d+)?) (?=[A-ZÆŒ][a-zæœáéíóúǽ])', r'\1<r>\2</r>\n', la)      # "2 Cor. 6 Hortámur": the reference read with the chapter
    la = re.sub(r'\n<r>(Cap\. \d+)</r>\n(et \d+) (?=[A-ZÆŒ])', r'\n<r>\1 \2</r>\n', la)
    if cut: la = re.sub(r'(Tu autem(?: Dómine)?(?: miserére nostri)?\.) Tu autem Dómine miserére nostri\.', 'Tu autem Dómine miserére nostri.', la)
    la = re.sub(r'\n(Cap\. (?:\d+|[IVXL]+)(?: et \d+)?) (?=[A-ZÆŒ][a-zæœáéíóú])', r'\n<r>\1</r>\n', la)      # "Lectio j Cap. 3 | Et ait Dóminus": the chapter's number is a title
    return la, cut
