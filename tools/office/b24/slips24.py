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
def signs(la):
    """(text, what was mended)"""
    out = []
    for rx, b in SIGNS:
        x = rx.sub(b, la)
        if x != la: out.append('a sign or a line end: "%s"' % rx.search(la).group(0).replace('\n', ' / ')[:60]); la = x
    if la.startswith('<h>Resp'):
        x = BLESS.sub('', la); x = re.sub(r'(?<=\.) (?:Sermo|Homilía|Ex libro|Ex Tractátu|De Sermóne) (?:sancti|beáti) [^\n]*$', '', x); x = CUE.sub(lambda m: m.group(1) + '.\n<r>℟.</r> ' + m.group(2), x)
        if x != la: la = x
    return la, out

# ---- rubrics the book prints at the end of a piece, read into the piece itself (17 Dec 2026). They are not part of the prayed text: left out of it
# and named in the row's citation. Each opening below was met in a built day and read on its page; tools/check/rubric_in_text.py finds new ones
# (the book prints its rubrics without accents).
_END = r'[^\n]*?(?=\n|$| Tu autem Dómine miserére nostri\.)'
TAILS = [re.compile(x) for x in (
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
    r' Et fit Memoria Dominicæ occurrentis' + _END, r' ?Omissa resumptione, statim' + _END, r' Dominicæ post Octavam Trinitatis usque ad Adventum' + _END,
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
