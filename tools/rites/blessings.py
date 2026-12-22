# The blessings (rites.html#blessings), asked for by Joseph on 22 Dec 2026. The text stands in blessings_form.txt (the Order's book of blessings) and blessings_brev.txt
# (the Breviaries of 1909 and 1924); this file puts it into the lines js/rites.js reads. Two editions, never mixed: '1909' = the Breviary of 1909, and the Formularium of 1913
# where that book has the blessing and the Breviary has not; '1924' = the Breviary of 1924 only (js/rites.js shows the other book, with its name, where the Breviary of 1924 has nothing).
# Nothing is left out (Joseph, 22 Dec 2026, 17:22-17:25): the exorcisms of Satan (Breviary 1909 pp. 222*-224*, Formularium pp. 110-115) and against storms (Breviary 1909
# pp. 224*-226*), and the blessing against mice, locusts and worms (Formularium pp. 24-26) stand whole, with the leave the books ask for.
import json, os, re
D = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(os.path.dirname(D))
F3 = lambda p: 'Formularium 1913, p. %d (pdf %d)' % (p, (p - p % 2 + 6) // 2)
B9 = lambda p: 'Breviarium 1909, vol. 1, p. %d* (pdf %d)' % (p, 1306 + p)
B4 = lambda p: 'Breviarium 1924, p. %d* (pdf %d)' % (p, 1898 + p)
BOOK = {'F': 'Formularium benedictionum et absolutionum ad usum FF. Ordinis Prædicatorum, Master Hyacinth Cormier, 5th edition, approved in 1912',
        'A': 'Formularium benedictionum et absolutionum ad usum FF. Ordinis Prædicatorum, 5th edition, with the appendix of Master Louis Theissling, 1919',
        '1909': 'Breviarium juxta ritum S. Ordinis Prædicatorum, Master Hyacinth Cormier, 1909, vol. 1',
        '1924': 'Breviarium juxta ritum S. Ordinis Prædicatorum, Master Louis Theissling, 1924'}
# the groups a person looks under, and their order (Joseph, 22 Dec 2026: "In the blessings section why is holy water under house, please categorize all of them a bit better,
# you don't have to follow exactly what the book does specifically there"): group, name, the blessings in it
GROUPS = [['dev', 'Rosaries, crosses, images and candles', 'rosar crux imago icon candros candex orvinc'],
          ['water', 'Holy water', 'aqua aqvinc aqpet'],
          ['home', 'House and buildings', 'locus domnova domalio dompasc thal puteus lapis terr'],
          ['table', 'Meals and food', 'mensa coll panis carn agnus ova fruct oleum comest'],
          ['fam', 'Mothers and children', 'mulier infans pueri'],
          ['sick', 'The sick', 'lintea blas'],
          ['way', 'Journeys', 'itin via exit adv'],
          ['field', 'Animals and fields', 'agri equi pecora mures'],
          ['flower', 'Flowers and branches', 'rosae oliv palm'],
          ['wear', 'Habit, scapular and clothing', 'vestim velum cing vestbmv'],
          ['altar', 'For the altar', 'param mappa corpor tabern osten incens'],
          ['order', 'In the Order', 'tert conc prel papa'],
          ['exorc', 'Exorcisms', 'exsat extem'],
          ['any', 'Anything else', 'omnia omnis']]
PLACE = {x: (n, k, g[0]) for n, g in enumerate(GROUPS) for k, x in enumerate(g[2].split())}
GROUPS = [g[:2] for g in GROUPS]
END = {'Pd': 'Per Dóminum [+nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus sancti Deus, per ómnia sæcula sæculórum].',
       'Pde': 'Through our Lord Jesus Christ thy Son, who liveth and reigneth with thee in the unity of the Holy Ghost, God, for ever and ever.',
       'Pdej': 'Per Dóminum [+nostrum Jesum Christum Fílium tuum, qui tecum vivit et regnat] in unitáte ejúsdem [+Spíritus sancti Deus, per ómnia sæcula sæculórum].',
       'Pdeje': 'Through our Lord Jesus Christ thy Son, who liveth and reigneth with thee in the unity of the same Holy Ghost, God, for ever and ever.',
       'Pc': 'Per Christum [+Dóminum nostrum].', 'Pce': 'Through Christ our Lord.',
       'Qv': 'Qui vivis [+et regnas per ómnia sæcula sæculórum].', 'Qve': 'Who livest and reignest for ever and ever.'}
ADJ, ADJE = 'Adjutórium nostrum in nómine Dómini.', 'Our help is in the name of the Lord.'
QUI, QUIE = 'Qui fecit cælum et terram.', 'Who made heaven and earth.'
EXA, EXAE, CLA, CLAE = 'Dómine exáudi oratiónem meam.', 'O Lord, hear my prayer.', 'Et clamor meus ad te véniat.', 'And let my cry come unto thee.'
DOM, DOME, ECS, ECSE = 'Dóminus vobíscum.', 'The Lord be with you.', 'Et cum spíritu tuo.', 'And with thy spirit.'
AM = ('A', 'Amen.', 'Amen.')
MAC = {
 '%A': [('V', ADJ, ADJE), ('A', QUI, QUIE)], '%a': [('V', 'Adjutórium nostrum [+in nómine Dómini].', ADJE), ('A', '[+Qui fecit cælum et terram.]', QUIE)],
 '%Ab': [('V', 'Adjutórium nostrum [+in nómine Dómini].', ADJE), ('A', QUI, QUIE)],
 '%E': [('V', EXA, EXAE), ('A', CLA, CLAE)], '%e': [('V', EXA, EXAE), ('A', '[+%s]' % CLA, CLAE)],
 '%D': [('V', DOM, DOME), ('A', ECS, ECSE)], '%d': [('V', DOM, DOME), ('A', '[+%s]' % ECS, ECSE)],
 '%O': [('O', 'Orémus.', 'Let us pray.')], '%N': [AM], '%n0': [('A', '[+Amen.]', 'Amen.')],
 '%1': [('R', 'Aspergatur aqua benedicta.', 'Let it be sprinkled with holy water.', 'It is sprinkled with holy water.')],
 '%n1': [('R', 'Aspergantur aqua benedicta.', 'Let them be sprinkled with holy water.', 'They are sprinkled with holy water.')],
 '%K': [('T', 'Kyrie eléison. Christe eléison. Kyrie eléison.', 'Lord, have mercy. Christ, have mercy. Lord, have mercy.'),
        ('R', '*Pater noster,* secreto.', '*Our Father,* silently.', 'The *Our Father* is said silently.'),
        ('V', 'Et ne nos indúcas in tentatiónem.', 'And lead us not into temptation.'), ('A', 'Sed líbera nos a malo.', 'But deliver us from evil.')],
 '{stole}': [('R', 'Sacerdos stolam deferens dicat:', 'Let the priest, wearing a stole, say:', 'The priest, wearing a stole, says:')],
 '{dovel}': [('V', DOM, DOME), ('A', '[+%s]' % ECS, ECSE), ('V', 'Dómine exáudi oratiónem meam.', EXAE, dict(**{'or': 1})), ('A', '[+%s]' % CLA, CLAE, dict(**{'or': 1}))],
}
GLO = ('Glória Patri, [+et Fílio, et Spirítui Sancto.] Sicut erat [+in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]',
       'Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, is now, and ever shall be, world without end. Amen.')
MAC['{road}'] = [('T',) + GLO, ('R', 'Dicatur ab omnibus *Kyrie eléison. Christe eléison. Kyrie eléison. Pater noster,* secreto. Et subjungat Sacerdos prædictus:',
     'Let all say *Lord, have mercy. Christ, have mercy. Lord, have mercy. Our Father*, silently. And let the said priest add:', 'All say *Kyrie eléison, Christe eléison, Kyrie eléison*, and the *Our Father* silently. The priest goes on:'),
     ('V', 'Et ne nos indúcas in tentatiónem.', 'And lead us not into temptation.'), ('A', 'Sed líbera nos a malo.', 'But deliver us from evil.'),
     ('V', 'Salvos fac servos tuos.', 'Save thy servants.'), ('A', 'Deus meus sperántes in te.', 'Who hope in thee, O my God.'), ('V', DOM, DOME), ('A', ECS, ECSE)]
ADES = ('Adésto Dómine supplicatiónibus nostris, et viam famulórum tuórum in salútis tuæ prosperitáte dispóne: ut inter omnes viæ et vitæ hujus varietátes tuo semper protegántur auxílio.',
        'Hear our prayers, O Lord, and order the way of thy servants in the happiness of thy salvation: that amid all the changes of this journey and this life they may always be protected by thy help.')
MAC['{adesto}'] = [('P', ADES[0].replace('varietátes tuo', 'varietátes, tuo') + ' Per Christum Dóminum nostrum.', ADES[1] + ' Through Christ our Lord.')]
MAC['{adesto2}'] = [('P', ADES[0].replace('nostris, et', 'nostris: et').replace('dispóne: ut', 'dispóne; ut').replace('varietátes tuo', 'varietátes, tuo'), ADES[1])]
VA = ('Ora pro nobis beáte Vincénti.', 'Pray for us, blessed Vincent.', 'Ut digni efficiámur promissiónibus Christi.', 'That we may be made worthy of the promises of Christ.')
VE = 'May Vincent, in his kindness, be with us at the evening of this life, bearing us by a safe road to Christ.'
MAC['{vinant}'] = [('T', '*Antiphona.* Adsit nobis propítius, in hujus vitæ véspere, ad Christum nos Vincéntius tuto ferens itínere.', '*Antiphon.* ' + VE), ('V', VA[0], VA[1]), ('A', VA[2], VA[3])]
MAC['{vinant2}'] = [('T', '*Ant.* Adsit nobis propítius in hujus vitæ véspere, ad Christum nos Vincéntius tuto ferens itínere.', '*Ant.* ' + VE), ('V', VA[0], VA[1]), ('A', VA[2], VA[3])]
VD = 'O God, who by the wonderful preaching of blessed Vincent thy Confessor didst grant to a multitude of the nations to come to the knowledge of thy name: grant, we beseech thee, that we may be worthy to have as our rewarder in heaven him whom he foretold on earth as the Judge to come, Christ our Lord.'
MAC['{vindeus}'] = [('P', 'Deus, qui géntium multitúdinem mira beáti Vincéntii Confessóris tui prædicatióne ad agnitiónem tui nóminis veníre tribuísti: præsta quæsumus, ut quem ventúrum Júdicem nuntiávit in terris, præmiatórem habére mereámur in cælis, Christum Dóminum nostrum.', VD)]
MAC['{vindeus2}'] = [('O', 'Orémus.', 'Let us pray.'), ('P', 'Deus, qui géntium multitúdinem, mira beáti Vincéntii Confessóris tui prædicatióne, ad agnitiónem tui nóminis veníre tribuísti: præsta quæsumus, ut quem ventúrum Júdicem nuntiávit in terris, præmiatórem habére mereámur in cælis Christum Dóminum nostrum.', VD)]
# psalms and canticles: the Latin as each book prints it, the English verse for verse as in the Office (Douay-Rheims)
PSAL = {}
def psalter(ed, ref):
    base = 'office1909' if ed == '1909' else 'office'
    if (ed, ref[:2]) not in PSAL: PSAL[ed, ref[:2]] = json.load(open(os.path.join(W, 'data', base, 'psalter', ref[:2] + '.json'), encoding='utf-8'))
    return [re.sub(r'<n>[^<]*</n> ?', '', v) for v in PSAL[ed, ref[:2]][ref].split('\n')]
star = lambda s: re.sub(r'(?<!⁎) \* ', ' ⁎ ', s)
V23 = '''Dómini est terra, et plenitúdo ejus: orbis terrárum, et univérsi, qui hábitant in eo.
Quia ipse super mária fundávit eum: et super flúmina præparávit eum.
Quis ascéndet in montem Dómini? aut quis stabit in loco sancto ejus?
Innocens mánibus et mundo corde, qui non accépit in vano ánimam suam, nec jurávit in dolo próximo suo.
Hic accípiet benedictiónem a Dómino: et misericórdiam a Deo salutári suo.
Hæc est generátio quæréntium eum, quæréntium fáciem Dei Jacob.
Attóllite portas príncipes vestras, et elevámini portæ æternáles: et introíbit rex glóriæ.
Quis est iste rex glóriæ? Dóminus fortis et potens: Dóminus potens in prœlio.
Attóllite portas príncipes vestras, et elevámini portæ æternáles; et introíbit rex glóriæ.
Quis est iste rex glóriæ? Dóminus virtútum ipse est rex glóriæ.'''.split('\n')
V112 = '''Sit nomen Dómini benedíctum, * ex hoc nunc et usque in sæculum.
A solis ortu usque ad occásum, * laudábile nomen Dómini.
Excélsus super omnes gentes Dóminus, * et super cælos glória ejus.
Quis sicut Dóminus Deus noster, qui in altis hábitat, * et humília réspicit in cælo et in terra?
Súscitans a terra ínopem, * et de stércore érigens páuperem:
Ut cóllocet eum cum princípibus, * cum princípibus pópuli sui.
Qui habitáre facit stérilem in domo, * matrem filiórum lætántem.'''.split('\n')
VBEN = '''Benedícite ómnia ópera Dómini Dómino: laudáte et superexaltáte eum in sæcula.
Benedícite Angeli Dómini Dómino: benedícite cæli Dómino.
#19Benedícite aquæ omnes, quæ super cælos sunt Dómino: benedícite omnes virtútes Dómini Dómino.
Benedícite sol et luna Dómino: benedícite stellæ cæli Dómino.
Benedícite omnis imber et ros Dómino: benedícite omnes spíritus Dei Dómino.
Benedícite ignis et æstus Dómino: benedícite frigus et æstus Dómino.
Benedícite rores et pruína Dómino: benedícite gelu et frigus Dómino.
Benedícite glácies et nives Dómino: benedícite noctes et dies Dómino.
Benedícite lux et ténebræ Dómino: benedícite fúlgura et nubes Dómino.
Benedícat terra Dóminum: laudet et superexáltet eum in sæcula.
Benedícite montes et colles Dómino: benedícite univérsa germinántia in terra Dómino.
Benedícite fontes Dómino: benedícite mária et flúmina Dómino.
Benedícite cete, et ómnia quæ movéntur in aquis Dómino: benedícite omnes vólucres cæli Dómino.
Benedícite omnes béstiæ et pécora Dómino: benedícite fílii hóminum Dómino.
Benedícat Israel Dóminum: laudet et superexáltet eum in sæcula.
Benedícite sacerdótes Dómini Dómino: benedícite servi Dómini Dómino.
#20Benedícite spíritus et ánimæ justórum Dómino: benedícite sancti et húmiles corde Dómino.
Benedícite Ananía, Azaría, Mísael Dómino: laudáte et superexaltáte eum in sæcula.
Benedicámus Patrem, et Fílium, cum sancto Spíritu: laudémus et superexaltémus eum in sæcula.
Benedíctus es, Dómine, in firmaménto cæli: et laudábilis, et gloriósus, et superexaltátus in sæcula.'''.split('\n')
V120 = '''Levávi óculos meos in montes, * unde véniet auxílium mihi.
Auxílium meum a Dómino, * qui fecit cælum et terram.
Non det in commotiónem pedem tuum: * neque dormítet qui custódit te.
Ecce non dormitábit neque dórmiet, * qui custódit Israel.
Dóminus custódit te, Dóminus protéctio tua, * super manum déxteram tuam.
Per diem sol non uret te: * neque luna per noctem.
Dóminus custódit te ab omni malo: * custódiat ánimam tuam Dóminus.
Dóminus custódiat intróitum tuum, et éxitum tuum: * ex hoc nunc et usque in sæculum.'''.split('\n')
V122 = '''Ad te levávi óculos meos, * qui hábitas in cælis.
Ecce sicut óculi servórum, * in mánibus dominórum suórum.
Sicut óculi ancíllæ in mánibus dóminæ suæ: * ita óculi nostri ad Dóminum Deum nostrum, donec misereátur nostri.
Miserére nostri Dómine, miserére nostri: * quia multum repléti sumus despectióne:
Quia multum repléta est ánima nostra: * oppróbrium abundántibus, et despéctio supérbis.'''.split('\n')
REQ = ('Réquiem ætérnam dona eis Dómine: et lux perpétua lúceat eis.', 'Eternal rest give to them, O Lord: and let perpetual light shine upon them.')
PAGE = {'ps50': [('incérta, et', 'incérta et'), ('contrítum, et', 'contrítum et')], 'benedictus': [('Israël', 'Israel')],
        'ps129': [('te, Dómine', 'te Dómine'), ('Dómine, exáudi', 'Dómine exáudi'), ('observáveris, D', 'observáveris D'), ('Dómine, quis', 'Dómine quis'), ('Israël', 'Israel')]}
# the creed and the canticle to which the exorcism against storms sends the priest (Breviary 1909, pp. 29-30 and 18-19), as those pages print them where the Psalter of the Office differs
QUIC = [('Sancti', 'sancti'), ('Sanctus', 'sanctus'), ('opus est, ut', 'opus est ut'), ('fidem:', 'fidem.'), ('sancti:', 'sancti.'), ('divínitas, *', 'divínitas: *'), ('Quia, sicut', 'Quia sicut'), ('sibi sunt et', 'sibi sunt, et'), ('recta ut', 'recta, ut'),
        ('sǽcul', 'sæcul'), ('rationáli et', 'rationáli, et'), ('Qui licet', 'Qui, licet'), ('in carnem, *', 'in carnem: *'), ('suis; *', 'suis: *'), ('egérunt, ibunt', 'egérunt ibunt'), ('mala, in', 'mala in')]
def referred(k):
    E = lambda ref: psalter('1909', ref); out = []
    if k == 'quic':
        for n, (v, e) in enumerate(zip(E('23.L234'), E('23.E234'))):
            for x, y in QUIC: v = v.replace(x, y)
            out.append((v.strip(), e.strip(), ('p', 29 if n < 21 else 30)))
        return 'Symbolum sancti Athanasii', out + [('Glória Patri, et Fílio, [+et Spirítui sancto.] Sicut erat [+in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]', GLO[1], ('p', 30))]
    for n, (v, e) in enumerate(zip(E('21.L210'), E('21.E210'))): out.append((v.replace('Israël', 'Israel').replace('Mísaël', 'Mísael').strip(), e.strip(), ('p', 18 if n < 3 else 19)))
    return 'Canticum trium Puerorum. Dan. 3.', out[:1] + [('Glória Patri, [+et Fílio, et Spirítui sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]', GLO[1], (225, 0))] + out[1:]
def psalm(k, ed):
    """[(la, en, pages by book)] of a psalm or canticle; the pages: F = Formularium, else (1909, 1924)"""
    E = lambda ref: psalter('1909', ref)
    if k == 'ps23': return 'Psalm 23', list(zip(V23, [x.replace(' * ', ' ') for x in E('02.E23')], [('F', 44)] * 10)) + [('Glória Patri, et Fílio, [+et Spirítui sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]', GLO[1], ('F', 44))]
    if k == 'ps112': return 'Psalm 112', list(zip(V112, E('11.E112')[1:], [('F', 100)] * 7)) + [('Glória Patri [+et Fílio, et Spirítui sancto.] Sicut erat [+in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]', GLO[1], ('F', 100))]
    if k == 'ben':
        p, out = 18, []
        for v, e in zip(VBEN, E('21.E210')):
            m = re.match(r'#(\d+)', v); p = int(m.group(1)) if m else p; out.append((re.sub(r'^#\d+', '', v), e.replace(' * ', ' '), ('F', p)))
        return 'Canticle, Daniel 3', out
    if k == 'ps120': return 'Psalm 120', list(zip(V120, E('12.E120'), [(205, 0)] * 8))
    if k == 'ps122': return 'Psalm 122', list(zip(V122, E('12.E122'), [(202, 177)] * 5))
    ref, pg = {'ps50': ('05.L50', (195, 166)), 'ps129': ('12.L129', (197, 148)), 'benedictus': ('23.L231', ('23', 163))}[k]
    def page(v):   # where the commas and the spelling of these very pages differ from the Psalter of the Office (read on 195*-197*, 23; 163*, 166*-167*)
        v = v.strip().replace('† ', '')
        for x, y in PAGE[k]: v = v.replace(x, y)
        if k == 'benedictus' and ed == '1924':
            for x, y in (('Israel', 'Israël'), ('Prophéta Al', 'prophéta Al'), ('nos óriens', 'nos, óriens')): v = v.replace(x, y)
        return v
    out = [(page(a), b.strip(), pg) for a, b in zip(psalter('1909', ref), psalter('1909', ref.replace('.L', '.E')))]
    if k == 'ps129': out.append(REQ + (pg,))
    else: out.append(('Glória Patri [+et Fílio, et Spirítui Sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]', GLO[1], pg))
    return {'ps50': 'Psalm 50', 'ps129': 'Psalm 129', 'benedictus': 'Canticle of Zachary, Luke 1'}[k], out
def new(s):
    """the spelling of the Breviary of 1924: Spíritus Sancti with a capital"""
    s = s.replace('sanctórum angelórum tibi', 'sanctórum Angelórum tibi')
    return re.sub(r'\bIsrael\b', 'Israël', re.sub(r'\bRáphael\b', 'Ráphaël', re.sub(r'\b(Spíritus|Spíritu|Spirítui) sanct', r'\1 Sanct', re.sub(r'\b(Spíritus ✠) sanct', r'\1 Sanct', s))))
def read(fn, ed):
    """the parts of one book: ed 'F' (Formularium), '1909' or '1924'"""
    parts, cur, page, last = [], None, None, None
    def src(p): return F3(p) if ed == 'F' else B9(p) if ed == '1909' else B4(p)
    def setpage(m):
        nonlocal page
        if ed == 'F': page = int(m.group(1))
        else: page = int(m.group(1 if ed == '1909' else 2))
    PM = re.compile(r'#(\d+)') if ed == 'F' else re.compile(r'##(\d+)\.(\d+)')
    def put(k, la, en, sh=None, cond=None, fold=None, **o):
        nonlocal last
        for a, b in END.items(): la, en = la.replace('{%s}' % a, b), en.replace('{%s}' % a, b)
        if ed == '1924': la = new(la)
        l = dict(k=k, la=la, en=en, src=o.pop('src', None) or src(page))
        if k == 'R': l['sh'] = sh if sh is not None else en
        if cond: l['if'] = cond
        if fold: l['fold'] = fold
        l.update(o); cur['lines'].append(l); last = l
    raw = [x.rstrip('\n') for x in open(os.path.join(D, fn), encoding='utf-8')]
    i = 0
    while i < len(raw):
        x = raw[i]; i += 1
        if not x or x.startswith('# '): continue
        if x[0] == '@':
            id_, g, la, en, pg = [q.strip() for q in x[1:].split('|')]
            cur = dict(id=id_, g=g, la=la, en=en, lines=[]); parts.append(cur)
            page = int(pg) if ed == 'F' else int(pg.split('.')[0 if ed == '1909' else 1]); continue
        if re.fullmatch(PM, x): setpage(re.fullmatch(PM, x)); continue
        if x[0] == '!': last['note'] = (last.get('note', '') + ' ' + x[1:].strip()).strip(); continue
        cond = fold = other = None
        if x[0] == '?':
            c, x = (re.match(r'\?(fold=.*?) (?=[RVATPFH] |\{)(.*)', x) or re.match(r'\?(\S+) (.*)', x)).groups()
            if c.startswith('fold='): fold = c[5:]
            else:
                cs = []
                skip = False
                for q in c.split('&'):
                    a, b = q.split('=')
                    if a == 'ed': skip = skip or b != ed
                    elif a == 'tertf': cs += ['terti=one'] if ed == '1909' else []
                    elif a == 'terti' and ed == '1924': pass
                    elif a in ('app', 'form'): other = F3(int(b)) + (', appendix of 1919' if a == 'app' else '')   # (a line that stands in the Formularium)
                    else: cs.append(q)
                if skip:
                    while i < len(raw) and raw[i][:2] in ('= ', '~ ', '! ') or i < len(raw) and raw[i] == '~': i += 1
                    # (a page mark inside the line left out still counts)
                    for m in PM.finditer(x): setpage(m)
                    continue
                cond = '&'.join(cs) or None
        if x == '%s': put('R', 'In omni benedictione, sacerdos semper stola utatur.', 'In every blessing let the priest always wear a stole.', 'The priest wears a stole, as in every blessing.', src=F3(3), ref=1); continue
        if x == '%fac': put('R', 'Benedictiones, quæ sequuntur ab Episcopis, Prælatis, vel aliis facultatem habentibus impertiendæ sunt. Prælati regulares possunt tantummodo pro servitio propriarum Ecclesiarum.',
                            'The blessings which follow are to be given by Bishops, Prelates, or others who have the faculty. Regular Prelates can give them only for the service of their own churches.',
                            'This blessing is given by Bishops, by Prelates, or by others who have the faculty; Prelates of an Order, only for their own churches.', src=F3(46), ref=1); continue
        if x == '%priv': put('R', 'Hanc et alias duas sequentes benedictiones potest quilibet Sacerdos privatim impertiri.', 'This and the two following blessings any priest can give privately.', 'Any priest can give this blessing privately.', src=F3(50), ref=1); continue
        m = re.fullmatch(r'(\{\w+)(?:\?(\S+))?\}', x)
        if m and m.group(1)[1:] not in ('road', 'adesto', 'adesto2', 'miserere', 'stole', 'dovel', 'vinant', 'vinant2', 'vindeus', 'vindeus2'):
            if m.group(1)[1:] in ('quic', 'beng'):
                for la, en, pg in referred(m.group(1)[1:])[1]:
                    put('T', star(la), star(en), fold=fold, ve=1, ref=1, src=B9(pg[1]).replace('%d* (pdf %d)' % (pg[1], 1306 + pg[1]), '%d (pdf %d)' % (pg[1], 86 + pg[1])) if pg[0] == 'p' else B9(pg[0]))
                    if pg[0] == 225: cur['lines'][-1]['note'] = 'This is said at every verse of the canticle, as the rubric says.'
                last = cur['lines'][-1]; continue
            h, vs = psalm(m.group(1)[1:], ed)
            if m.group(1)[1:] not in ('ps50', 'benedictus', 'ben'): put('H2', h.replace('Psalm ', 'Psalmus '), h, cond=m.group(2), src=None)   # (the others are named in the rubric before them)
            for la, en, pg in vs:
                if pg[0] == 'F': s = F3(pg[1])
                elif ed == '1909': s = 'Breviarium 1909, vol. 1, p. 23 (pdf 109)' if pg[0] == '23' else B9(pg[0])
                else: s = B4(pg[1])
                cc = m.group(2)
                if cur['id'] == 'mensa' and la.startswith('Glória Patri'): cc = 'tri=no'   # (1909 p. 201*, 1924 p. 176*: on Maundy Thursday and Good Friday non dicitur Glória Patri)
                put('T', star(la), star(en), cond=cc, ve=1, src=s, ref=1)
            last = cur['lines'][-1]; continue
        if m or x in MAC:
            key, cc = (m.group(1) + '}', m.group(2)) if m else (x, cond)
            if key == '{miserere}': body = [(l['k'], l['la'], l['en']) for q in parts if q['id'] == 'adv' for l in q['lines'] if l['la'].startswith('Miserére, quæsumus')]
            else: body = MAC[key]
            for b in body:
                o = b[-1] if isinstance(b[-1], dict) else {}; b = [y for y in b if not isinstance(y, dict)]; put(*b, cond=cc, **o)
            continue
        assert ' ' in x, (fn, i, x)
        k, la = x.split(' ', 1)
        assert k in ('H', 'R', 'V', 'A', 'P', 'T', 'F'), x
        p0 = page; first = None
        for m in PM.finditer(la): setpage(m); first = first or m
        la = re.sub(r'\s*' + PM.pattern + r'\s*', lambda m: ' ' if m.group(0)[0] == ' ' or m.group(0)[-1] == ' ' and not re.search(r'(habi|córpo|digné|de)$', la[:m.start()]) else '', la) if first else la
        assert raw[i][:2] == '= ', (x, raw[i]); en = raw[i][2:]; i += 1; sh = None
        if k == 'R':
            assert raw[i][0] == '~', (x, raw[i]); sh = raw[i][2:]; i += 1
        s0 = src(p0) if p0 != page and p0 else None
        put(k, la, en, sh, cond, fold, **(dict(ref=1) if other else {}), src=other or (re.sub(r'p\. (\S+) \(pdf (\d+)\)', lambda m: 'pp. %s-%s (pdf %s)' % (m.group(1), re.search(r'p\. (\S+)', src(page)).group(1), m.group(2)), s0) if s0 else None))
    return parts
def parts(ed):
    f = read('blessings_brev.txt', ed)
    n = 0 if ed == '1909' else 1
    raw = {l.split('|')[0][1:].strip(): l.split('|')[-1].strip() for l in open(os.path.join(D, 'blessings_brev.txt'), encoding='utf-8') if l[0] == '@'}
    f = [dict(p, book=BOOK[ed]) for p in f if raw[p['id']].split('.')[n] != '0']
    if ed == '1924': f = [dict(p, la=T24.get(p['id'], p['la'])) for p in f]
    if ed == '1909': f += [dict(p, book=BOOK['A' if p['id'] in ('blas', 'osten') else 'F']) for p in read('blessings_form.txt', 'F')]
    assert ed == '1924' or {p['id'] for p in f} == set(PLACE), {p['id'] for p in f} ^ set(PLACE)
    for p in f: p['g'] = PLACE[p['id']][2]
    return sorted(f, key=lambda p: PLACE[p['id']])
T24 = {'itin': 'Orationes itinerantium in itineris ingressu dicendæ', 'tert': 'Benedictio cum Indulgentia plenaria Tertiariis sæcularibus in Confessionali danda'}   # (titles the Breviary of 1924 words otherwise, pp. 178*, 181*)
SW = [dict(id=i, vals=[[v, ''] for v in vs.split()]) for i, vs in (('agr', 'field vine garden'), ('loc', 'place house'), ('meat', 'sheep birds other'), ('thing', 'one more'), ('wear', 'm f'), ('inf', 'one more'),
      ('kids', 'boys girls'), ('art', 'pic sculp'), ('img', 'lord bvm apo mar conf pont virg'), ('rel', 'relic image'), ('whom', 'master prov prior'), ('way', 'come go'), ('meal', 'dinner fast supper'), ('tri', 'no yes'), ('rosf', 'long short'), ('terti', 'many one'))]
RITE = dict(id='blessings', title=dict(la='Benedictiones', en='Blessings'), groups=GROUPS, sw=SW, editions={
  '1909': dict(label='1909', era='old', book='The blessings of the Breviarium of 1909, vol. 1, and of the Formularium benedictionum of the Order, 1913', parts=parts('1909')),
  '1924': dict(label='1924', era='new', book=BOOK['1924'], parts=parts('1924'))})
