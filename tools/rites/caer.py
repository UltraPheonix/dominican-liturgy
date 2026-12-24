# The rites of the Caeremoniale of 1869 (Pars IV, cap. II, art. II § VII, III, IV and V): the daily Chapter, the General Chapter, the elections, the absolution from excommunication in the external forum,
# the promotion to Master of Sacred Theology, visiting the sick, the blessing of bride and groom, the table in the refectory, and the rules on blessings and relics. The text stands in caer_text.txt (its marks are
# explained at its head); this file puts it into the lines js/rites.js reads (keys as in anointing.py) and holds the chant. 22 Dec 2026.
# The Caeremoniale is one book for both Offices; the prayers that it names by their first words stand whole from the Breviary of the edition chosen (1909 or 1924), never mixed. A line that is not from the book of its rite has ref=1.
import json, os, re, subprocess, sys
import blessings, habit
D = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(os.path.dirname(D))
CAE = 'Cæremoniale juxta ritum Sacri Ordinis Prædicatorum, Master Vincent Jandel, Mechlin 1869'
B09, B24 = blessings.BOOK['1909'], blessings.BOOK['1924']
NAMED = '; the prayers that it names only by their first words: '
TWO = lambda first=CAE + NAMED: {'1909': ('1909', 'old', first + B09), '1924': ('1924', 'new', first + B24)}
SWS = lambda s: [dict(id=a, vals=[[v, ''] for v in vs.split()]) for a, vs in s]
CONF = {   # rite: the book of its own (the lines from any other book are ref), its editions, its choices
 'chapter': ('C', TWO(), SWS([('cap', 'culp plain serm sols'), ('lec', 'con gos'), ('obit', 'no ob obs ann both')])),
 'gencap': ('C', TWO(), []),
 'master': ('C', {'1869': ('1869', 'cae', CAE + NAMED + B09)}, SWS([('pres', 'yes no')])),   # (the elections: the first of the three books of the rites that elections.py makes)
 'prior': ('C', {'1869': ('1869', 'cae', CAE + NAMED + B09)}, SWS([('elec', 'prov prior')])),
 'excom': ('CF', {'1869': ('1869', 'old', CAE + '; its versicles and prayer whole from the Formularium of 1913'), '1913': ('1913', 'new', blessings.BOOK['F'])}, []),
 'magister': ('C', {'1869': ('1869', 'old', CAE)}, []),
 'visit': ('S', TWO(''), SWS([('vis', 'whole vin'), ('gos', 'joa mar')])),
 'nuptial': ('C', {'1869': ('1869', 'old', CAE + '; the prayers, and the rules on when it may be given, from the Missale juxta ritum Sacri Ordinis Prædicatorum, Rome 1939, pp. 48 and 95*-97*')}, []),
 'refectory': ('C', TWO(), SWS([('meal', 'dinner fast supper coll'), ('tri', 'no yes'), ('pas', 'no yes')])),
 'rules': ('C', {'1869': ('1869', 'old', CAE)}, [])}
PER, PERE = blessings.END['Pd'][len('Per Dóminum '):-1], blessings.END['Pde']
def norm(la): return la
MAC = {
 'AM': [('A', 'Amen.', 'Amen.')], 'OR': [('O', 'Orémus.', 'Let us pray.')],
 'DV': [('V', 'Dóminus vobíscum.', 'The Lord be with you.'), ('A', 'Et cum spíritu tuo.', 'And with thy spirit.')],
 'ET': [('V', 'Et ne nos indúcas in tentatiónem.', 'And lead us not into temptation.'), ('A', 'Sed líbera nos a malo.', 'But deliver us from evil.')],
 'DE': [('V', 'Dómine exáudi oratiónem meam.', 'O Lord, hear my prayer.'), ('A', 'Et clamor meus ad te véniat.', 'And let my cry come unto thee.')],
 'DEF': [('V', 'Dómine, exáudi oratiónem meam.', 'O Lord, hear my prayer.'), ('A', 'Et clamor meus ad te véniat.', 'And let my cry come unto thee.')],
 'AD': [('V', 'Adjutórium nostrum in nómine Dómini.', 'Our help is in the name of the Lord.'), ('A', 'Qui fecit cælum et terram.', 'Who made heaven and earth.')],
 'EM': [('V', 'Emítte Spíritum tuum, et creabúntur.', 'Send forth thy Spirit, and they shall be created.'), ('A', 'Et renovábis fáciem terræ.', 'And thou shalt renew the face of the earth.')],
 'COR': [('P', 'Deus, qui corda fidélium sancti Spíritus illustratióne docuísti: da nobis in eódem Spíritu recta sápere, et de ejus semper consolatióne gaudére.',
          'O God, who hast taught the hearts of the faithful by the light of the Holy Ghost: grant us in the same Spirit to relish what is right, and ever to rejoice in his consolation.')],
 'GP': [('T',) + blessings.GLO],
 'TU': [('T', 'Tu autem Dómine miserére nostri.', 'But thou, O Lord, have mercy upon us.'), ('A', 'Deo grátias.', 'Thanks be to God.')],
 'FI': [('V', 'Fidélium ánimæ per misericórdiam Dei requiéscant in pace.', 'May the souls of the faithful, through the mercy of God, rest in peace.'), ('A', 'Amen.', 'Amen.')],
 'KYP': [('T', 'Kyrie eléison. Christe eléison. Kyrie eléison.', 'Lord, have mercy. Christ, have mercy. Lord, have mercy.'), ('R', '*Pater noster,* secreto.', '*Our Father*, silently.', 'The *Pater noster* is said silently.')],
 'KYL': [('T', 'Kyrie eleison. Christe eleison. Kyrie eleison.', 'Lord, have mercy. Christ, have mercy. Lord, have mercy.')]}
MAC['ETV'] = MAC['ET']; MAC['DVF'] = MAC['DV']
star = blessings.star
def verse_end(P, ed):   # Glória Patri after a psalm, as the Breviaries have it: only the first words
    return ('Glória Patri, [+et Fílio, et Spirítui Sancto.] Sicut erat [+in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]', blessings.GLO[1])
def pages(ed, a, b, plain=False):   # the page of a Breviary: (1909, 1924)
    if ed == '1924': return 'Breviarium 1924, p. %s (pdf %d)' % (b + ('' if plain else '*'), int(re.match(r'\d+', b).group(0)) + (78 if plain else 1898)) if '-' not in b else \
        'Breviarium 1924, pp. %s (pdf %d)' % ('-'.join(x + ('' if plain else '*') for x in b.split('-')), int(b.split('-')[0]) + (78 if plain else 1898))
    f = lambda x: x + ('' if plain else '*'); n = int(a.split('-')[0]) + (86 if plain else 1306)
    return 'Breviarium 1909, vol. 1, %s (pdf %d)' % ('p. ' + f(a) if '-' not in a else 'pp. ' + '-'.join(f(x) for x in a.split('-')), n)
def src(mark, ed):
    k, r = mark[0], mark[1:]
    if k == 'C':
        n, p = r.split('.'); a = p.split('-')
        return 'Cæremoniale 1869, n. %s, %s (pdf %s)' % (n, ('p. ' if len(a) == 1 else 'pp. ') + p, '-'.join(str(int(x) + 27) for x in a))
    if k == 'F': a = r.split('-'); return 'Formularium 1913, %s (pdf %d)' % (('p. ' if len(a) == 1 else 'pp. ') + r, (int(a[0]) - int(a[0]) % 2 + 6) // 2)
    if k == 'N': return {'0': 'Missale 1939, De nuptiarum celebratione, before the Kalendar (pdf 5)', '48': 'Missale 1939, Rubricæ generales Missarum, tit. V n. 3, p. 48 (pdf 26)'}[r]
    if k == 'M': a = r.split('-'); return 'Missale 1939, %s (pdf %s)' % (('p. ' if len(a) == 1 else 'pp. ') + '-'.join(x + '*' for x in a), '-'.join(str(int(x) // 2 + 368) for x in a[:1]))   # (two pages of the book on each page of the scan)
    if k == 'P': return 'Processionarium 1913, p. %s (pdf %d)' % (r, int(r) + 16)
    a, b = r.split('.')
    if b == '0': ed = '1909'
    return pages(ed, a, b, plain=k == 'B')
# ---------------------------------------------------------------- the psalms
P116 = (('Laudáte Dóminum omnes gentes: ⁎ laudáte eum omnes pópuli.', 'O praise the Lord, all ye nations: ⁎ praise him, all ye people.'),
        ('Quóniam confirmáta est super nos misericórdia ejus: ⁎ et véritas Dómini manet in ætérnum.', 'For his mercy is confirmed upon us: ⁎ and the truth of the Lord remaineth for ever.'))
GF = 'Glória Patri, et Fílio, [+⁎ et Spirítui Sancto.] / Sicut erat [+in princípio, et nunc, et semper, ⁎ et in sæcula sæculórum. Amen.]'
def psalm(n, ed, notes=True):
    """[(kind, Latin, English, page mark, notes)]"""
    H = [('H2', 'Psalmus %d' % n, 'Psalm %d' % n, None, None)]; g = lambda k, i: '%s.%d' % (k, i) if notes else None
    if n == 116:
        out = [('T', a, b, 'B26.21', g('caplau', i)) for i, (a, b) in enumerate(P116)]
        return H + out + [('T', 'Glória Patri, et Fílio, [+et Spirítui Sancto. Sicut erat in princípio, et nunc, et semper, et in sæcula sæculórum. Amen.]', blessings.GLO[1], 'B26.21', g('caplau', 2))]
    if n in (122, 129, 50):
        k, pg = {122: ('ps122', 'S202.177'), 129: ('ps129', 'S197.148'), 50: ('ps50', 'S195-196.166-167')}[n]; q = {122: 'capadte', 129: 'capprof24' if ed == '1924' else 'capprof', 50: 'capmis'}[n]
        vs = [(star(a), star(b)) for a, b, _ in blessings.psalm(k, ed)[1]]
        if n == 122: vs.append(verse_end(None, ed))
        if ed == '1924': vs = [(blessings.new(a), b) for a, b in vs]
        return H + [('T', a, b, pg, g(q, i) if '⁎' in a or a.startswith('Glória') else None) for i, (a, b) in enumerate(vs)]   # (the verse Réquiem has no asterisk in the books: no notes)
    ref, fix, pg = {6: ('00.L6', [('Dómine, ne', 'Dómine ne')], 'S193-194.164-165'), 19: ('01.L19', [('surréximus et', 'surréximus, et'), ('own heart; ⁎', 'own heart: ⁎'), ('salvation; ⁎', 'salvation: ⁎')], 'S237.203')}[n]
    La, En = blessings.psalter('1909', ref), blessings.psalter('1909', ref.replace('.L', '.E')); assert len(La) == len(En)
    out = []
    for a, b in zip(La, En):
        a, b = star(a.strip()).replace('† ', ''), star(b.strip()).replace('† ', '')
        for x, y in fix: a, b = a.replace(x, y), b.replace(x, y)
        if ed == '1924': a = blessings.new(a)
        out.append(('T', a, b, pg, None))
    return H + out
VENI = ['Veni Creátor Spíritus, / Mentes tuórum vísita, / Imple supérna grátia / Quæ tu creásti péctora.', 'Qui Paráclitus díceris, / Donum Dei altíssimi, / Fons vivus, ignis, cáritas, / Et spiritális únctio.',
        'Tu septifórmis múnere, / Dextræ Dei tu dígitus, / Tu rite promíssum Patris, / Sermóne ditans gúttura.', 'Accénde lumen sénsibus, / Infúnde amórem córdibus / Infírma nostri córporis / Virtúte firmans pérpeti.',
        'Hostem repéllas lóngius, / Pacémque dones prótinus: / Ductóre sic te prævio, / Vitémus omne nóxium.', 'Per te sciámus da Patrem, / Noscámus atque Fílium, / Te utriúsque Spíritum / Credámus omni témpore.',
        'Sit laus Patri cum Fílio, / Sancto simul Paráclito: / Nobísque mittat Fílius / Charísma sancti Spíritus. / Amen.']   # Breviarium 1909, p. 203*
def tedeum():
    out = []; i = 0
    for p in habit.HABIT['editions']['1913']['parts']:
        for l in p['lines']:
            if l.get('fold') == 'Te Deum' and l['k'] in ('T', 'R'):
                l = {k: v for k, v in l.items() if k in ('k', 'la', 'en', 'src', 'sh', 've', 'fix')}
                if l['k'] == 'T': l['g'] = 'td13.%d' % i; i += 1
                out.append(dict(l, ref=1, fold='Te Deum'))
    assert i == 29, i; return out
def bless(ed, pid, start, n=1, nth=1):
    """n lines of a blessing of the Breviary, from the nth one that begins so"""
    L = [p for p in blessings.RITE['editions'][ed]['parts'] if p['id'] == pid][0]['lines']
    i = [i for i, l in enumerate(L) if l['la'].startswith(start)][nth - 1]
    return [dict({k: v for k, v in l.items() if k in ('k', 'la', 'en', 'src', 'sh', 'note')}, ref=1) for l in L[i:i + n]]
# ---------------------------------------------------------------- the reader
def read():
    R = {}; rid = part = None; only = None; mark = None; last = None
    raw = [x.rstrip('\n') for x in open(os.path.join(D, 'caer_text.txt'), encoding='utf-8')]
    raw = [x for x in raw if x.strip() and not x.startswith('# ')]; i = 0
    while i < len(raw):
        x = raw[i]; i += 1
        if x.startswith('== '): rid, la, en = [q.strip() for q in x[3:].split('|')]; R[rid] = dict(la=la, en=en, eds={e: [] for e in CONF[rid][1]}); only = None; continue
        if x.startswith('@@'): only = x[2:]; continue
        if x[0] == '@':
            q = [z.strip() for z in x[1:].split('|')]; part = {}
            for e in R[rid]['eds']:
                if only in (None, e): part[e] = dict(id=q[0], la=q[1], en=q[2], lines=[], **(dict(aside=q[3]) if len(q) > 3 else {})); R[rid]['eds'][e].append(part[e])
            continue
        if x[0] == '%': mark = x[1:]; continue
        if x[0] == '!':
            for l in last: l['note'] = (l.get('note', '') + ' ' + x[1:].strip()).strip()
            continue
        cond, eds, fold = [], [e for e in part], None
        if x[0] == '?':
            m = re.match(r'\?(.*?) (?=[HRVAPOT] |\{)(.*)', x); c, x = m.groups()
            for q in c.split('&'):
                a, b = q.split('=')
                if a == 'ed': eds = [e for e in eds if e == b]
                elif a == 'fold': fold = b
                else: cond.append(q)
        extra = dict(**({'if': '&'.join(cond)} if cond else {}), **({'fold': fold} if fold else {})); last = []; seen = set()
        def put(e, l, mk=None):
            l = dict(l); l.setdefault('src', src(mk or mark, e))
            own = CONF[rid][0] if rid != 'excom' else 'C' if e == '1869' else 'F'
            if (mk or mark)[0] not in own: l['ref'] = 1
            if e == '1924' and 'Brev' in l['src'] and l['k'] != 'R': l['la'] = blessings.new(l['la']).replace('factum est nihil, quod factum est', 'factum est nihil. Quod factum est')   # (1924, p. 205*: a full stop)
            for a, b in extra.items():
                if a == 'if' and l.get('if'): l['if'] += '&' + b
                else: l[a] = b
            part[e]['lines'].append(l)
            if e not in seen: seen.add(e); last.append(l)   # (a note goes to the first line of a macro)
        m = re.fullmatch(r'\{(\w+)(?: (\w+) (.*?))?\}', x)
        if m:
            k, pid, st = m.groups()
            for e in eds:
                if k in MAC:
                    for b in MAC[k]: put(e, dict(k=b[0], la=b[1], en=b[2], **({'sh': b[3]} if b[0] == 'R' else {})))
                elif k in ('B', 'B2', 'BP'):
                    n = 1
                    if k == 'BP': st1, n = st.rsplit(' ', 1); n = int(n)
                    for l in bless(e, pid, st1 if k == 'BP' else st, n, 2 if k == 'B2' else 1): put(e, l, 'S1.1')
                elif k == 'VENI':
                    for a, b in zip(VENI, habit.VENI_EN): put(e, dict(k='T', la=a, en=b))
                elif k == 'TEDEUM':
                    for l in tedeum(): put(e, l, 'P120')
                elif k == 'PSM':   # Psalm 50 after the meal: on Maundy Thursday and Good Friday without Glória Patri
                    for kk, a, b, pg, g in psalm(50, e): put(e, dict(k=kk, la=a, en=b, **({'ve': 1} if kk == 'T' else {}), **({'g': g} if g else {}), **({'if': 'tri=no'} if a.startswith('Glória') else {})), pg or mark)
                else:
                    kd, n = re.fullmatch(r'(PS|PR)(\d+)', k).groups()
                    for kk, a, b, pg, g in psalm(int(n), e, kd == 'PS' and rid in ('chapter', 'prior', 'refectory')): put(e, dict(k=kk, la=a, en=b, **({'ve': 1} if kk == 'T' else {}), **({'g': g} if g else {})), pg or mark)
            continue
        k, la = x.split(' ', 1); assert k in 'HRVAPOT' and len(k) == 1, x
        g = s = None; m = re.match(r'<(<?)(cap[\w.]+)> (.*)', la)
        if m: g, s, la = (None, m.group(2), m.group(3)) if m.group(1) else (m.group(2), None, m.group(3))
        assert raw[i].startswith('= '), (x[:80], raw[i][:60]); en = raw[i][2:]; i += 1; sh = None
        if k == 'R': assert raw[i][0] == '~', (x[:80], raw[i][:60]); sh = raw[i][1:].strip(); i += 1
        for e in eds: put(e, dict(k=k, la=la.replace('{PER}', PER), en=en.replace('{PERE}', PERE), **({'sh': sh} if k == 'R' else {}), **({'g': g} if g else {}), **({'s': s} if s else {})))
    out = []
    for rid, r in R.items():
        eds = {}
        for e, (lab, era, book) in CONF[rid][1].items(): eds[e] = dict(label=lab, era=era, book=book, parts=[p for p in r['eds'][e] if p['lines']])
        out.append(dict(id=rid, title=dict(la=r['la'], en=r['en']), sw=CONF[rid][2], editions=eds))
    return out
ALL = read(); ELECT = {r['id']: r for r in ALL if r['id'] in ('master', 'prior')}
# (the prayers for bride and groom: read on the pages of the Missal of 1939, pp. 95*-97*, on 24 Dec 2026, with its rules on when the blessing may be given)
HELD = []
RITES = [r for r in ALL if r['id'] not in ELECT and r not in HELD]
# ---------------------------------------------------------------- the chant
# The psalms at the Pretiosa, for the benefactors, and before and after table have one tone (Processionarium 1913, p. 388, "Sequenti modo cantantur Psalmi in Pretiosa, in Precibus pro Benefactoribus, ante et post mensam ..."):
# all on fa, falling to re after the last accent, in the middle and at the end; where a monosyllable or a Hebrew word stands there, the two syllables before its last fall (mi, re) and it rises to fa. The page gives
# "Miserere mei Deus", "voluntáte tua Sion", "meo munda me" and "sæculórum. Amen" with notes. The verses here are set by that rule, and by nothing else.
V = 'aeiouyáéíóúýæœǽë'; HEB = {'Israel', 'Israël', 'Sion', 'Jerúsalem', 'Amen'}
def syl(w):
    m = re.match(r'^([^\w]*)(.*?)([^\w]*)$', w); a, w, z = m.groups(); low = w.lower(); nu = []; i = 0
    while i < len(w):
        if low[i] in V and not (low[i] == 'u' and i and low[i - 1] == 'q') and not (low[i] == 'u' and i > 1 and low[i - 1] == 'g' and low[i - 2] == 'n' and i + 1 < len(w) and low[i + 1] in V):
            j = i + 2 if low[i:i + 2] == 'au' or low[i:i + 2] == 'áu' else i + 1; nu.append((i, j)); i = j
        else: i += 1
    cut = [0]
    for (p, q), (r, _) in zip(nu, nu[1:]):
        c = low[q:r]
        if len(c) <= 1: cut.append(q)
        elif c in ('qu',): cut.append(q)
        elif re.fullmatch(r'[bcdfgpt][lr]|ct|gn|sp|st|sc|ch|th|ph|pt|str|sp[lr]|squ', c): cut.append(q)
        elif re.search(r'[bcdfgpt][lr]$|qu$|(?<=.)st$|(?<=.)ct$', c): cut.append(r - 2)
        else: cut.append(r - 1)
    s = [w[x:y] for x, y in zip(cut, cut[1:] + [len(w)])]; s[0] = a + s[0]; s[-1] += z; return s
ACC = 'áéíóúýǽ'
def half(t):
    W_ = [syl(w) for w in t.split()]; last = re.sub(r'\W', '', t.split()[-1]); flat = [x for w in W_ for x in w]; n = len(flat); notes = ['h'] * n
    if last in HEB or len(W_[-1]) == 1: notes[n - 3:n] = ['g', 'f', 'h']
    else:
        w = W_[-1]; ac = [i for i, x in enumerate(w) if any(c in ACC for c in x)]; k = ac[-1] if ac else max(0, len(w) - 2)
        for j in range(n - len(w) + k + 1, n): notes[j] = 'f'
    it = iter(notes); return ' '.join(''.join('%s(%s)' % (x, next(it)) for x in w) for w in W_)
def recto(line):
    t = re.sub(r'\[\+|\]', '', line); out = []
    for v in t.split(' / '):
        a, b = v.split(' ⁎ ') if ' ⁎ ' in v else (v, None); out.append(half(a) + (' (:) ' + half(b) if b else '') + ' (::)')
    return '(f3) ' + ' '.join(out)
# The versicles of a priest have the same fall (pp. 395-396, 3°, "quotiescumque dicitur ℣. a Sacerdote", with the last syllables mi, re, fa before a monosyllable: "mandávit de te"); the prayers have the tone of the
# prayers at the Hours (pp. 407-408), as the Cæremoniale orders them in the Chapter (nn. 1848, 1856) and at the election of the Master (n. 1841); caer_tones.js sets them. Without notes, because no page gives them for
# these words or the place of the fall would have to be guessed: the verses before and after table (Oculi ómnium ...), the blessings "Reguláribus disciplínis", "Mensæ cæléstis", "Ad cenam", "Largítor", "Benedicámus Dómino".
SUNG = {'chapter': None, 'refectory': None, 'master': {'pos'}}   # (None = all parts; at the election of the Master only what follows the Te Deum: before it all is said without chant; at that of a Prior only the psalm has notes, the rest is read)
LIST = ['(f3) (::)']; TF = os.path.join(D, 'caer_tones.json'); ORAT = json.load(open(TF, encoding='utf-8')) if os.path.exists(TF) else {}; WANT = {}
def tone(rid, p, ls, i):
    l = ls[i]; la = re.sub(r'\[\+|\]', '', re.sub(r'\[\[[^|]*\|.*?\]\]', '', l['la'])).strip(); k = l['k']; prev = next((x for x in reversed(ls[:i]) if x['k'] != 'R'), None)
    if l.get('g') or l.get('s') or k not in 'VAPOT' or '[[' in l['la'] or '(vel ' in la: return None
    if la == 'Jube Domne benedícere.' or la == 'Jube domne benedícere.': return None
    if k == 'T': return '(f3) Tu(h) au(h)tem(h) Dó(h)mi(f)ne(f) (;4) mi(h)se(h)ré(h)re(f) no(g)stri.(c) (::)' if la == 'Tu autem Dómine miserére nostri.' else None   # p. 413, 10°
    if k == 'O': return '(f3) O(h)ré(h)mus.(f) (::)'   # p. 407
    if la.startswith(('Oculi', 'Edent', 'Confiteántur', 'Memóriam', 'Benedicámus', 'Largítor', 'Dóminus.', 'Dominus sit', 'Reguláribus', 'Benedícite')): return None
    if k == 'A':
        if la == 'Deo grátias.': return '(f3) <sp>R/</sp>. De(g)o(g) grá(g)ti(g)as.(h) (::)' if prev and prev['la'].startswith('Tu autem') else None   # p. 413
        if la == 'Amen.':
            if not prev: return None
            if prev['k'] == 'P' and (prev.get('g') or '').startswith('captone'): return '(f3) <sp>R/</sp>. A(g)men.(h) (::)'   # p. 408
            return None
        if la == 'Et cum spíritu tuo.': return '(f3) <sp>R/</sp>. Et(g) cum(g) spí(g)ri(g)tu(g) tu(g)o.(h) (::)'   # p. 407
    if k in 'VA': return '(f3) <sp>%s/</sp>. ' % ('V' if k == 'V' else 'R') + half(la) + ' (::)'
    WANT[la] = ''; return words(ORAT[la], la) if ORAT.get(la) else None
def sing():
    for r in ALL:
        if r['id'] not in SUNG: continue
        for e in r['editions'].values():
            for p in e['parts']:
                if SUNG[r['id']] and p['id'] not in SUNG[r['id']]: continue
                for i, l in enumerate(p['lines']):
                    g = tone(r['id'], p, p['lines'], i)
                    if not g: continue
                    if g not in LIST: LIST.append(g)
                    l['g'] = 'captone.%d' % LIST.index(g)
P13 = 'Processionarium 1913, '
TONE = P13 + 'p. 388 (the tone of the psalms at the Pretiosa, for the benefactors, and before and after table; the verses set to it by the rule of that page)'
GLORIA2 = 'Glória Patri, et Fílio, ⁎ et Spirítui Sancto. / Sicut erat in princípio, et nunc, et semper, ⁎ et in sæcula sæculórum. Amen.'
def gab(f): return open(os.path.join(W, 'data/chant/op', f), encoding='utf-8').read().split('%%')[-1].strip().replace('\n', ' ')
def words(v, line):
    """the letters of a score as the page of the rite prints them (accents and capitals)"""
    L = [c for c in re.sub(r'^\*[^*]*\* ', '', line) if c.isalpha()]; out = []; k = 0
    for part in re.split(r'(\([^)]*\))', v):
        if part.startswith('('): out.append(part); continue
        t = ''
        for c in part:
            if c.isalpha(): t += L[k]; k += 1
            else: t += c
        out.append(t)
    assert k == len(L), (k, len(L), line); return ''.join(out)
def build_chant():   # (RECORD and SRC stand below)
    q = {}
    def add(k, ed, n):
        q[k] = dict(mode='', src=TONE, v=[recto(GLORIA2 if a.startswith('Glória') else a) for kk, a, b, pg, g in psalm(n, ed) if kk == 'T' and g])
    add('caplau', '1909', 116); add('capadte', '1909', 122); add('capprof', '1909', 129); add('capprof24', '1924', 129); add('capmis', '1909', 50)
    q['captone'] = dict(mode='', src=P13 + 'pp. 395-396, 407-409, 413', v=LIST)
    q['capjube'] = dict(mode='', src=P13 + 'p. 408', v=['(f3) (::)', '(f3) Ju(g)be(g) Dom(h)ne(h) be(h)ne(f)dí(g)ce(c)re.(c) (::)', '(f3) Ju(g)be(g) dom(h)ne(h) be(h)ne(f)dí(g)ce(c)re.(c) (::)'])
    q['capbened'] = dict(mode='', src=P13 + 'p. 409', v=['(f3) (::)', '(f3) Be(h)ne(h)dí(h)ci(h)te.(h) (::)'])
    q['capdivin'] = dict(mode='', src=P13 + 'p. 409 (the tone of the blessings before a reading; the fall in the middle where the Triduo of 1927, p. 48, has its sign)', v=['(f3) (::)', recto('Divínum auxílium ⁎ máneat semper nobíscum.').replace('(:)', '(;4)')])
    m = gab('4573.gabc'); q['capmedia'] = dict(mode='4', src='', v=[(m[:m.index('(::)(z)')] + '(::)').replace('<c>M</c>é', 'Mé').replace("qu<sp>'ae</sp>", 'quǽ').replace(' :(', ':(').replace('(e ;)', '(e) (;)').replace('<c>*</c>', '*')])
    m = gab('6859.gabc'); i = m.index('sti,(g)'); q['capveni'] = dict(mode='8', src='', v=[m[:i] + 'sti.(g) (::)'])
    q['capregina'] = dict(mode='5', src='', v=[gab('5320.gabc')])
    q['caprecord'] = dict(mode='1', src=P13 + 'p. 87', v=[RECORD])
    LA = {l['s']: l['la'] for r in ALL for e in r['editions'].values() for p in e['parts'] for l in p['lines'] if l.get('s')}
    for k in SRC: q[k]['src'] = SRC[k]; q[k]['v'] = [words(q[k]['v'][0], LA[k])]
    return q
# read from the page (Processionarium 1913, p. 87), 22 Dec 2026, and compared with 1930, p. 88: the notes are the same; 1930 has fewer strokes. ;4 a stroke in the middle of the staff, ;6 one at the top
RECORD = ('(c4) Re(df/gv/gf;4gh)cor(fd~)dá(gvFEDC)re(d) (::) Vir(d)go(ff) ma(g)ter,(f) (;4) dum(ghg~) sté(fg)te(fvEDC)ris(d) (;4) in(f) con(gh)spé(hg)ctu(f) (;4) De(g/gvFEDC)i,(df) (:) ut(f/hj) (;6) lo(ji)quá(gf/gh)ris(h) (;4) pro(f) no(g)bis(h) bo(fgFEDC)na,(d) (:) '
          'et(f) ut(f) a(gh)vér(fgFDC)tas(d) (;4) in(f)di(h)gna(j)ti(j)ó(k)nem(i) su(j)am(h) (;4) a(df/gv/gf;4ghd/ffv;4f/hj;6jvIGF//gh/hv;4hj/kv/kj;6klh/jjv;4jvIGF;4gf/gh;4) no(defd)bis.(d) (::)')
SRC = {'capmedia': 'Antiphonarium O.P. 1933, p. 106', 'capveni': 'Antiphonarium O.P. 1933, p. 514 (there with three alleluias at the end)', 'capregina': 'Antiphonarium O.P. 1933, p. 486'}
sing()
if __name__ == '__main__' and sys.argv[1:] == ['tones']:   # the prayers to be set: written, and set by caer_tones.js
    json.dump({k: ORAT.get(k, '') for k in WANT}, open(TF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); subprocess.check_call(['node', os.path.join(D, 'caer_tones.js')])
    print(len(WANT), 'prayers in caer_tones.json')
