#!/usr/bin/env python3
"""triduum62.py: Tenebræ (Matins and Lauds) of the three last days before Easter in the Breviary of 1962, pp. 351-371, 374-393, 395-410,
for the Holy Week of 1959 (holyweek.html, Joseph, 25 Dec 2026: "put tenebrae on each day", "both the versions").
The psalms, lessons, antiphons and responsories are those of 1924 (every word compared with the pages: WORDS has the differences);
the rubrics are the book's own; Psalm 50 is no longer said after the Kyries. -> data/office1962/tri/03-25.json, 03-26.json, 03-27.json
  triduum62.py          writes the three days
  triduum62.py show     the words and stops that differ from the reading of the pages"""
import difflib, json, os, re, sys, unicodedata
H = os.path.dirname(os.path.abspath(__file__)); W = os.environ.get('SITE', os.path.join(H, '..', '..', '..')) + '/'
sys.path.insert(0, W + 'tools/office'); from whole import day
PAGES = {'25': ((220, 1), (230, 1)), '26': ((232, 0), (241, 1)), '27': ((242, 1), (250, 0))}
def ii(t): return t.replace('j', 'i').replace('J', 'I')
def fold(t): return re.sub('[^a-z]', '', unicodedata.normalize('NFD', ii(t).lower().replace('ǽ', 'ae').replace('æ', 'ae').replace('œ', 'oe')))
N = lambda la, en: ('<n>%s</n>' % la, '<n>%s</n>' % en)
OPEN = [N('Si Officium peragatur in choro vel in communi, Matutinum non anticipatur de sero, sed dicitur mane, hora competenti.', 'If the Office is held in choir or in common, Matins is not anticipated in the evening, but is said in the morning, at a fitting hour.'),
        N('In recitatione vero a solo Matutinum et Laudes dicuntur congruo tempore, iuxta rubricas.', 'But when they are said by one alone, Matins and Lauds are said at a suitable time, according to the rubrics.'),
        N('Postquam fratres versis vultibus ad altare se signaverint, Matutinum absolute incipitur ab antiphona primi psalmi.', 'After the brethren, turned towards the altar, have signed themselves, Matins is begun at once with the antiphon of the first psalm.')]
GLO = N('¶ Non dicitur <k>Glória Patri</k>, in fine psalmorum et canticorum, usque ad Completorium Sabbati sancti inclusive.', '¶ The <k>Glory be to the Father</k> is not said at the end of the psalms and canticles, until Compline of Holy Saturday inclusive.')
PATER1 = N('Dicto <k>Pater noster</k> secreto, non pronuntiatur <k>Et ne nos</k>, sed facto signo a Prælato, lector incipit legere; et hoc etiam fit ante quartam et septimam lectionem. <k>Iube, domne,</k> et <k>Tu autem,</k> non dicuntur, sed finita lectione sive lamentatione, immediate inchoatur responsorium.', 'When the <k>Our Father</k> has been said silently, <k>And lead us not</k> is not said aloud, but at a sign from the Prelate the reader begins to read; and this is done also before the fourth and the seventh lesson. <k>Pray, sir, a blessing</k> and <k>But thou, O Lord</k> are not said, but when the lesson or lamentation is ended, the responsory is begun at once.')
PATER = N('<k>Pater noster,</k> secreto.', '<k>Our Father,</k> silently.')
IER = N('¶ Et ita usque ad Sabbatum sanctum inclusive, terminantur lectiones Ieremiæ.', '¶ And so end the lessons of Jeremias, until Holy Saturday inclusive.')
SEP = N('Si Matutinum a Laudibus separetur, subiungitur oratio <k>Réspice, quǽsumus,</k> ut in Laudibus.', 'If Matins is separated from Lauds, the prayer <k>Look down, we beseech thee,</k> is added, as at Lauds.')
NOV = N('Hoc triduo non dicitur ℣. ante Laudes, sed Laudes absolute inchoantur ab antiphona primi psalmi.', 'On these three days the ℣. before Lauds is not said, but Lauds is begun at once with the antiphon of the first psalm.')
SINE = N('Sine intervallo sequitur', 'There follows without a pause')
CONT = N('Finita quinta antiphona, continuo sequitur', 'When the fifth antiphon is finished, there follows at once')
T = lambda la, en: (la, en)
def kyries(v):
    ky, chr_ = T('Kýrie, eléison.', 'Lord, have mercy.'), T('Christe, eléison.', 'Christ, have mercy.')
    dm, cd = T('Dómine, miserére.', 'Lord, have mercy.'), T('Christus Dóminus factus est obédiens usque ad mortem.', 'Christ the Lord became obedient unto death.')
    gr = N('Item Fratres ante gradus:', 'Again the brethren before the steps:'); ch = N('Item chorus:', 'Again the choir:'); re_ = N('Et chorus respondet:', 'And the choir answers:'); med = N('Deinde Fratres in medio chori:', 'Then the brethren in the middle of the choir:')
    return [N('Repetita post Benedictus antiphona, duo Fratres stantes ante gradus altaris dicunt:', 'When the antiphon has been repeated after the Benedictus, two brethren standing before the steps of the altar say:'),
            N('(Ad ea quæ sequuntur Fratres stant versi ad altare.)', '(For what follows the brethren stand turned towards the altar.)'),
            ky, N('Et choro respondente', 'And, the choir answering'), T('Kýrie, eléison,', 'Lord, have mercy,'), N('iterum illi duo Fratres dicunt:', 'those two brethren say again:'), ky,
            N('Deinde alii duo Fratres stantes in medio chori dicunt:', 'Then two other brethren standing in the middle of the choir say:'), dm, re_, cd,
            gr, v[0], N('Et chorus dicit:', 'And the choir says:'), chr_, gr, v[1], ch, chr_, gr, v[2], ch, chr_, med, dm, re_, cd,
            gr, ky, N('Et chorus:', 'And the choir:'), ky, N('Et Fratres ante gradus:', 'And the brethren before the steps:'), ky, med, dm, re_, cd,
            N('Item Fratres ante gradus dicunt alta voce:', 'Again the brethren before the steps say aloud:'), T('Mortem autem crucis.', 'Even the death of the cross.'),
            N('Finito versu <k>Mortem autem crucis</k> prosternunt se omnes et dicunt <k>Pater noster</k> totum secreto.', 'When the verse <k>Even the death of the cross</k> is finished, all prostrate and say the whole <k>Our Father</k> silently.')]
V = '<r>℣.</r> '
PAS = [T(V + 'Qui passúrus advenísti propter nos.', V + 'Thou who didst come to suffer for us.'), T(V + 'Qui, expánsis in cruce mánibus, traxísti ómnia ad te sǽcula.', V + 'Who, with hands outstretched upon the cross, hast drawn all ages unto thee.'), T(V + 'Qui prophétice prompsísti: Ero mors tua, o mors!', V + 'Who by the prophet didst declare: O death, I will be thy death!')]
AGN = [T(V + 'Agno miti básia cui lupus dedit venenósa.', V + 'Thou, the gentle Lamb, to whom the wolf gave poisoned kisses.'), T(V + 'Vita in ligno móritur, inférnus et mors lugens spoliátur.', V + 'Life dieth upon the wood, hell and death mourning are despoiled.'), T(V + 'Te qui vincíri voluísti, nosque a mortis vínculis eripuísti.', V + 'Thou who wast willing to be bound, and hast delivered us from the bonds of death.')]
END = {'25': [N('Non dicitur <k>Qui tecum,</k> neque <k>Amen,</k> neque <k>Benedicámus Dómino,</k> neque <k>Fidélium.</k>', '<k>Who with thee</k> is not said, nor <k>Amen,</k> nor <k>Let us bless the Lord,</k> nor <k>May the souls of the faithful.</k>'),
              N('¶ Hac die non fiunt prostrationes ad Horas, propter solemnitatem Cenæ, nisi in hac Hora Laudum tantum.', '¶ On this day the prostrations are not made at the Hours, because of the solemnity of the Supper, except at this Hour of Lauds only.')], '26': [], '27': []}
TIT = {'25': 'Feria V in Cena Domini ~ I classis', '26': 'Feria VI in Passione et Morte Domini ~ I classis', '27': 'Sabbato sancto ~ I classis'}
TITLES_R = {'<r>(Serm. 7 de Passione)</r>': ('<r>Sermo 7 de Passione</r>', '<r>Sermon 7 on the Passion</r>'), '<r>(Hom. de proditione Iudæ)</r>': ('<r>Hom. 1 de proditione Iudæ</r>', '<r>Homily 1 on the Betrayal of Judas</r>'),
            '<r>Sermo sancti Leónis Papæ (Serm. 8 et 10 de Pass.)</r>': ('<r>Sermo sancti Leónis Papæ</r>\n<r>Sermo 8 de Passione</r>', '<r>Sermon of Saint Leo, Pope</r>\n<r>Sermon 8 on the Passion</r>'),
            '<r>(Serm. 8)</r>': ('<r>Sermo 8 de Passione</r>', '<r>Sermon 8 on the Passion</r>'), '<r>Serm. 9</r>': ('<r>Sermo 9 de Passione</r>', '<r>Sermon 9 on the Passion</r>'), '<r>(In Psalm 63)</r>': ('<r>In psalmum 63</r>', '<r>On Psalm 63</r>'),
            '<r>Hab. 3, 1-19</r>': ('<r>Cap. 3</r>', '<r>Chapter 3</r>'), '<r>Canticum Ezechiæ</r>': ('<r>Canticum Ezechiæ Regis</r>', '<r>Canticle of King Ezechias</r>'), '<r>Is. 38, 10-20</r>': ('<r>Isaiæ 38</r>', '<r>Isaias 38</r>'), '<r>Exod. 15, 1-19</r>': ('<r>Exod. 15</r>', '<r>Exodus 15</r>'),
            '<r>Canticum Zachariæ. Luc. 1</r>': ('<r>Canticum Zachariæ. Luc. 1</r>', '<r>Canticle of Zachary. Luke 1</r>')}
SPELL, CASE, WORDS = {}, {}, {}    # what the page has otherwise than 1924: (day, the words of 1924 in the spelling of 1962): the words of 1962
exec(open(os.path.join(H, 'triduum62_words.py'), encoding='utf-8').read()) if os.path.exists(os.path.join(H, 'triduum62_words.py')) else None
def psalter():
    import glob
    P = {}
    for f in sorted(glob.glob(W + 'data/office1962/psalter/*.json')):
        J = json.load(open(f, encoding='utf-8'))
        for k, v in (J.items() if isinstance(J, dict) else ()):
            if isinstance(v, str) and re.search('[áéíóúǽ]', v[:400]):
                for m in re.finditer(r'<n>(\d+:\d+[a-z]?)</n>\s*([^\n]*)', v): P.setdefault(m[1], []).append(m[2])
    return P
def benedictus():
    P = {}
    for f in ('00',): P.update(json.load(open(W + 'data/office1962/psalter/%s.json' % f, encoding='utf-8')))
    return P['00.a84ba42878'].split('\n')
def psalms54():
    import glob
    P = {}
    for f in glob.glob(W + 'data/office/psalter/*.json'): J = json.load(open(f, encoding='utf-8')); P.update(J if isinstance(J, dict) else {})
    return P
def build(d):
    BEN = benedictus(); D = day(W + 'data/office/2027/03-%s.json' % d); PS = psalms54(); P62 = psalter(); out = {'Matutinum': [], 'Laudes': []}; miss = []
    first = True
    for h in out:
        rows = []
        for r in D['h'][h]:
            la = [x for l in D['b'].get(r[0], '').split('\n') for x in (PS[l[1:]].split('\n') if l.startswith('§') else [l])]
            en = [x for l in D['b'].get(r[1], '').split('\n') for x in (PS[l[1:]].split('\n') if l.startswith('§') else [l])]
            assert len(la) == len(en), (d, h, r, len(la), len(en))
            L = []
            for a, e in zip(la, en):
                if a.startswith('⟦') or (a.startswith('<n>') and not re.match(r'<n>\d+:', a)): continue       # the rubrics of 1924 and of the Cæremoniale
                m = re.match(r'<n>(\d+:\d+[a-z]?)</n>\s*(.*)', a)
                if m and m[1] in P62 and [x for x in P62[m[1]] if fold(x) == fold(m[2])]: a = '<n>%s</n> %s' % (m[1], [x for x in P62[m[1]] if fold(x) == fold(m[2])][0])
                else:
                    if m: miss.append(m[1])
                    a = ii(a)
                L.append((a, e))
            z = [q for q, x in enumerate(L) if x[0].startswith('<r>Canticum Zachariæ')]
            if z:
                q = z[0] + 1
                while not L[q][0].startswith('<r>Ant.'): q += 1
                assert len(L[z[0] + 1:q]) == len(BEN), (len(L[z[0] + 1:q]), len(BEN))
                L[z[0] + 1:q] = [(x, e[1]) for x, e in zip(BEN, L[z[0] + 1:q])]
            if L and any(x[0].strip() for x in L): rows.append(L)
        out[h] = rows
    M, U = out['Matutinum'], out['Laudes']
    # the rubrics of 1962 in their places
    M.insert(0, OPEN)
    ip = 0
    for i, L in enumerate(M):
        if first and any(x[0].startswith('<r>Psalmus') for x in L): L.insert(max(q for q, x in enumerate(L) if x[0].startswith('<r>Ant.')), GLO); first = False
        if re.match(r'<r>℣', L[0][0]) and len(L) <= 4: L.append(PATER1 if ip == 0 else PATER); ip += 1
        if L[0][0].startswith('<h>Lectio i<') and d == '25': L.append(IER)
        if L[0][0].startswith('<h>Lectio v<') and d == '26': L.insert(1, ('<r>Serm. 8 et 10 de Passione</r>', '<r>Sermons 8 and 10 on the Passion</r>'))
        if L[0][0].startswith('<h>Lectio ix<') and d == '27':
            k = [q for q, x in enumerate(L) if 'Orátio Ieremíæ' in x[0]]; assert len(k) == 1, k; L.insert(k[0], SINE)
    assert ip == 3, (d, ip)
    M.append([SEP]); M.append([NOV])
    U2 = []
    for L in U:
        if any('Psalmus 50<' in x[0] for x in L) and U2: continue       # (Psalm 50 after the Kyries: no longer in 1962)
        if L[0][0].startswith('<h>Canticum: Bened'): U2.append([CONT]); U2.append(L); U2.append(kyries(AGN if d == '26' else PAS)); continue
        U2.append(L)
    assert U2[-1][0][0].startswith('<h>Oratio'), U2[-1]
    U2[-1][1:1] = [N('Deinde, absque <k>Dóminus vobíscum</k> et absque <k>Orémus</k> dicitur', 'Then, without <k>The Lord be with you</k> and without <k>Let us pray,</k> is said') if d == '25' else N('Deinde statim subiungitur oratio absque <k>Orémus</k>', 'Then the prayer is added at once, without <k>Let us pray</k>')]
    U2[-1] += END[d]
    out['Laudes'] = U2
    for h in out:
        for L in out[h]:
            for i, (a, e) in enumerate(L):
                if a.startswith('<n>') and not re.match(r'<n>\d+:', a): continue
                if a in TITLES_R: L[i] = TITLES_R[a]; continue
                if not a.startswith('<r>Canticum'): a = re.sub(r"[A-Za-zæœÆŒáéíóúǽÁÉÍÓÚýÝ]+", lambda m: SPELL.get(m[0], m[0]), a)
                for x, y in CASE.get(d, []):
                    if x in a: a = a.replace(x, y); USED.add((d, x))
                for (dd, x), y in WORDS.items():
                    if dd in (d, '*') and x in a: a = a.replace(x, y); USED.add((dd, x))
                L[i] = (a, e)
    if STOPS: stops(d, out)
    return out, miss
USED = set()
STOPS = json.load(open(os.path.join(H, 'triduum62_stops.json'), encoding='utf-8')) if os.path.exists(os.path.join(H, 'triduum62_stops.json')) else {}
def stops(d, out):               # the stops of the page, where two readings of it agree: Hour, row, number of the word in the row, the word, its stop
    for h, i, q, w, y in STOPS.get(d, []):
        L = out[h][i]; c = -1; done = 0
        for j, (a, e) in enumerate(L):
            if a.startswith('<n>') and not re.match(r'<n>\d+:', a): continue
            P = re.split(r'(\s+)', a)
            for k in range(0, len(P), 2):
                if not P[k]: continue
                c += 1
                if c == q:
                    assert fold(re.sub('<[^>]+>', '', P[k])) == w, (d, h, i, q, w, P[k])
                    P[k] = re.sub(r'[,.;:?!]*(</\w+>)?$', lambda m: y + (m[1] or ''), P[k], count=1); done = 1
            L[j] = (''.join(P), e)
        assert done, (d, h, i, q, w)
def write():
    import hashlib
    for d in PAGES:
        out, miss = build(d); B = {}; hh = {}
        for h, rows in out.items():
            hh[h] = []
            for L in rows:
                k = []
                for j in (0, 1):
                    t = '\n'.join(x[j] for x in L); q = hashlib.md5(t.encode()).hexdigest()[:10]; B[q] = t; k.append(q)
                hh[h].append(k)
        os.makedirs(W + 'data/office1962/tri', exist_ok=True)
        json.dump({'t': [TIT[d]], 'src': 'b62', 'h': hh, 'b': B}, open(W + 'data/office1962/tri/03-%s.json' % d, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print(d, sum(len(r) for r in out.values()), 'rows; psalm verses not in the psalter of 1962:', miss)
    want = set(WORDS) | {(d, x) for d in CASE for x, _ in CASE[d]}; assert USED == want, want - USED
if __name__ == '__main__': write()
