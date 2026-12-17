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
PHRASES = [('intercedéntibus beáti Domínico', 'intercedéntibus beátis Domínico'), ('Corónat Regem omnium', 'Corónat Regem ómnium'), ('mén tibus', 'méntibus'), ('men tibus', 'méntibus'), ('mens tibus', 'méntibus'), ('glóriæ induite eum', 'glóriæ índuit eum'), ('parsemper', 'par semper'), ('ECÉxit', 'porréxit'), ('Omniumsinguláriumgrátiárum', 'Omnium singulárium gratiárum'),
           ('de quanatus est', 'de qua natus est'), ('Domí nico', 'Domínico'), ('Inter céde', 'Intercéde'), ('discurr erunt', 'discurrérunt'),
           ('Oquam pulchra', 'O quam pulchra'), ('non creditis quia', 'non credis quia'), ('vobis, expedit vobis', 'vobis, éxpedit vobis'),
           ('rite probatis', 'rite probátis'), ('prælia Dómini præliári', 'prœlia Dómini prœliári'), ('stúdio Hierosólymam', 'stúdio Jerosólymam')]
_R = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 'reading.json'), encoding='utf-8'))
WORDS += [[a, b.replace(' ', '~'), p] for a, (b, p) in _R['words'].items() if a not in {w[0] for w in WORDS}]
def _n(w):
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(c) != 'Mn')
    return '' if re.fullmatch(r'[a-z]|rr|vv|ij|iij|iv|vj|vij|viij|ix|ant|lectio', w) else w       # the signs and headings between two pieces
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
    for a, b in PHRASES:
        if a in la: la = la.replace(a, b); out.append('%s → %s' % (a, b))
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
