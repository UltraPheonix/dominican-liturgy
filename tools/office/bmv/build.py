#!/usr/bin/env python3
"""build.py: the Little Office of Our Lady (Officium parvum, or quotidianum, B. Mariæ Virginis) for the Office page.   python3 tools/office/bmv/build.py

Two books, never mixed:
  data/officebmv/    Breviarium S.O.P. 1924, "Officium parvum B. Mariæ Virginis pro recitatione privata", pp. 140*-146* (pdf 2038-2044): read on the page images 25 Dec 2026
  data/officebmv09/  Breviarium S.O.P. 1909, "Officium quotidianum B. Mariæ V.", vol. 1 pp. 159*-174* (pdf 1465-1480), the readings of vol. 1 and of vol. 2
                     (pdf 1273-1288, the same Office printed again) compared word by word, 25 Dec 2026
The words stand in text.py. The psalms, canticles and hymns are those of the two Offices already on the site (psalms by their reference in data/office/psalter and
data/office1909/psalter); the English of a line that stands in the Offices is taken from there, the rest is text.py EN (AI English, marked so on the page).

  In both also the fifteen Gradual Psalms ("Graduales", the same all the year: season x), which the books print just before this Office.

  bmv.json: {"b": {id: text}, "rows": {Hour: {season: [[la, en], ...]}}, "days": {date: "xyz1"}, "when": {date: "xy"}}
  The seasons: a per annum, s from Septuagesima to Easter, v Advent, n Christmas to the Purification, t the same after Septuagesima, p Paschaltide, c the same after the
  Ascension. Of a date the first letter is for Matins to None, the second for Vespers, the third for Compline; then 1 or 0: Te Deum as at the Matins of that day
  ("dicatur semper, quando dicitur in aliis Matut., vel ultimum Responsorium usque ad V. exclusive repetendum erit", 1924 p. 143*; 1909 p. 162*).
  when (1909): whether the Office is said that day, or why it is left out: one letter for Matins to None, one for Vespers and Compline (text.py when()). The page shows the Office only as they allow (js/office.js bmvGate)."""
import collections, datetime, glob, hashlib, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(os.path.join(HERE, '..', '..', '..')); sys.path.insert(0, HERE)
import text as T
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
MARK = re.compile(r'^⟦\w*⟧'); D1 = datetime.timedelta(1)
HOURS = ['Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Completorium']

def load(base):
    """an Office of the site: its lines with their English, the blocks of its psalms, its hymns, the days whose Matins have the Te Deum"""
    W = R + '/data/%s/' % base; C = json.load(open(W + 'common.json', encoding='utf-8')); EN = collections.defaultdict(collections.Counter); PS = collections.defaultdict(collections.Counter)
    TD, HY, INV, DAY, TDT = {}, {}, None, {}, None
    for f in sorted(glob.glob(W + '20??/*.json')):
        D = json.load(open(f, encoding='utf-8')); g = lambda i: D['b'].get(i) or C.get(i) or ''; x = f[-15:-5].replace('/', '-'); TD[x] = 0; DAY[x] = (D['t'], D.get('tv') or [])
        for h, rows in D['h'].items():
            for r in rows:
                la, en = g(r[0]), g(r[1]) if len(r) > 1 and r[1] else ''; L, E = la.split('\n'), en.split('\n')
                if h == 'Matutinum' and any(a.startswith('Te Deum laudámus') for a in L[:12]):
                    TD[x] = 1; q = [k for k, a in enumerate(L) if k and not re.match(r'(⟦\w*⟧)?<n>', a)]; TDT = ('\n'.join(L[k] for k in q), '\n'.join(E[k] for k in q))
                if len(L) != len(E): continue
                for a, b in zip(L, E):
                    if b.strip(): EN[MARK.sub('', a)][MARK.sub('', b)] += 1
                for i, a in enumerate(L):
                    if re.match(r'<r>(Psalmus \d+|Canticum [^<]*)</r>$', a):
                        j = i + 1
                        while j < len(L) and not L[j].startswith(('Sicut erat', '<n>Hic non dicitur Glória')) and j - i < 9: j += 1
                        if j < len(L) and L[j].startswith(('Sicut erat', '<n>Hic non dicitur Glória')) and '§' in '\n'.join(L[i:j]): PS[re.sub(r'</?r>', '', a)][('\n'.join(L[i:j + 1]), '\n'.join(E[i:j + 1]))] += 1
                if la.startswith(('<h>Hymnus</h>', '<h>Te Deum</h>')):
                    q = [k for k, a in enumerate(L) if k and not re.match(r'(⟦\w*⟧)?<n>', a)]
                    while q and not L[q[-1]].strip(): q.pop()
                    HY.setdefault(L[q[0]].split('<br>')[0].split(' * ')[0].rstrip(',:'), []).append(('\n'.join(L[n] for n in q), '\n'.join(E[n] for n in q)))
                if h == 'Matutinum' and la.startswith('<h>Invitatorium</h>') and 'Nativitátem Vírginis Maríæ celebrémus' in la: INV = (L, E)
    return dict(EN=EN, PS=PS, TD=TD, HY=HY, INV=INV, DAY=DAY, TDT=TDT)

class Book:
    def en(s, line):
        """the English of one line"""
        if not line.strip(): return line
        if re.fullmatch(r'<h>[^<]*</h>', line):
            if line in T.HEAD: return T.HEAD[line]
            for o in (s.o, s.other):
                if line in o['EN']: return o['EN'][line].most_common(1)[0][0]
            s.miss[line] = 1; return line
        m = MARK.match(line); mk = m.group(0) if m else ''; a = line[len(mk):]
        if a in T.EN: s.used['own'] += 1; return mk + T.EN[a]
        for o in (s.o, s.other):
            if a in o['EN']: s.used['site'] += 1; return mk + o['EN'][a].most_common(1)[0][0]
        # an antiphon or versicle that stands elsewhere with another sign before it, or without its capital
        k = T.key(a)
        for o in (s.o, s.other):
            if 'KEY' not in o:
                o['KEY'] = {}
                for x, c in o['EN'].items(): o['KEY'].setdefault(T.key(x), c.most_common(1)[0][0])
            if k in o['KEY']: s.used['key'] += 1; return mk + T.resign(a, o['KEY'][k])
        s.miss[a] = s.miss.get(a, 0) + 1; return mk
    def row(s, la, en=None):
        if en is None: en = '\n'.join(s.en(l) for l in la.split('\n'))
        if la.startswith(('<h>Hymnus', '<h>Invitatorium', '<h>Te Deum')):          # the stops as this book sets them here (text.py, OWN)
            for a, b in s.X.OWN + (s.X.OWN_M if 'Quem terra' in la else []): la = la.replace(a, b)
        assert la.count('\n') == en.count('\n'), la[:90]
        i, j = hid(la), hid('en' + en); s.b[i], s.b[j] = la, en; return [i, j]
    def psalm(s, name):
        if s.e == '1909' and name.startswith('Psalmus'):       # the references of the Psalter of 1909 are the psalms' own numbers
            N = name[8:].split('+'); la, en = [], []
            for n in N:
                k = [q for q in s.shard if q.endswith('.L' + n)]
                if len(k) != 1: raise SystemExit('1909: Psalm %s' % n)
                la += ['<r>Psalmus %s</r>' % n, '§' + k[0]]; en += ['<r>Psalm %s</r>' % n, '§' + k[0].replace('.L', '.E')]
            g = ['Glória Patri, et Fílio, * et Spirítui sancto.', 'Sicut erat in princípio, et nunc, et semper, * et in sæcula sæculórum. Amen.']
            return '\n'.join(la + g), '\n'.join(en + [s.en(x) for x in g])
        if name.startswith('Canticum trium') and s.e == '1909': return '<r>Canticum trium Puerorum (Dan 3)</r>\n§21.L210', '<r>Canticle of the Three Children (Dan 3)</r>\n§21.E210'
        c = s.o['PS'][name] if name in s.o['PS'] else None
        if not c: raise SystemExit('%s: no block for %s' % (s.e, name))
        return c.most_common(1)[0][0]
    def psalms(s, names, ant, head='<h>Psalmi</h>', amen=True):
        """the psalms under one antiphon, before the first and after the last"""
        out = []; a, ae = '<r>Ant.</r> ' + ant, s.en('<r>Ant.</r> ' + ant)
        for n, x in enumerate(names):
            la, en = s.psalm(x)
            if n == 0: la, en = head + '\n' + a + '\n' + la, s.en(head) + '\n' + ae + '\n' + en
            if n == len(names) - 1: la += '\n' + a; en += '\n' + ae
            out.append(s.row(la, en))
        return out
    def hymn(s, first, last=None, strophes=None):
        """a hymn of this Office as it stands on the site, with the strophes this book prints"""
        c = [x for k, v in s.o['HY'].items() if T.fold(k) == T.fold(first) for x in v]
        if not c: raise SystemExit('%s: no hymn %s' % (s.e, first))
        la, en = c[0]; return s.row('<h>Hymnus</h>\n' + la, '<h>Hymn</h>\n' + en)

def vr(v, r, m=''): return '%s<r>℣.</r> %s\n%s<r>℟.</r> %s' % (m, v, m, r)
def resp(p):
    """a responsory written out: [before *, repeated part, verse, end after the Gloria | None]"""
    a, b, v = p[:3]; o = '<r>℟.</r> %s * %s\n<r>℣.</r> %s\n<r>℟.</r> %s' % (a, b, v, b[0].upper() + b[1:])
    if len(p) > 3: o += '\n<r>℣.</r> %s\n<r>℟.</r> %s' % (T.GP, p[3])
    return o
def brev(a, b, v):
    w = '<r>℟.</r> %s * %s' % (a, b); return '<h>Responsorium breve</h>\n%s\n%s\n<r>℣.</r> %s\n<r>℟.</r> %s\n<r>℣.</r> %s\n%s' % (w, w, v, b[0].upper() + b[1:], T.GP, w)

def hours(B, X):
    """X: the words of the book (text.py). Returns {Hour: {season: rows}}"""
    out = {h: {} for h in HOURS}; row = B.row
    ave = vr(X.AVE[0], X.AVE[1])
    dvs = vr('Dóminus vobíscum.', 'Et cum spíritu tuo.', '⟦s⟧') + '\n' + vr('Dómine exáudi oratiónem meam.', 'Et clamor meus ad te véniat.', '⟦l⟧')
    def begin(season, labia=False, conv=False, first=True):
        o = '<h>Incipit</h>'
        if first: o += '\n' + ave + ('\n⟦f⟧<n>%s</n>' % X.AVE_RUB if X.AVE_RUB else '')
        if labia: o += '\n' + vr('Dómine lábia mea apéries.', 'Et os meum annuntiábit laudem tuam.')
        if conv: o += '\n' + vr('Convérte nos Deus salutáris noster.', 'Et avérte iram tuam a nobis.')
        o += '\n' + vr('Deus in adjutórium meum inténde.', 'Dómine ad adjuvándum me festína.') + '\n' + X.GLORIA + '\n' + ('Laus tibi Dómine, Rex ætérnæ glóriæ.' if season in 'st' else 'Allelúia.')
        return row(o)
    def end(ave_=True):
        o = '<h>Conclusio</h>\n' + dvs + '\n' + vr('Benedicámus Dómino.', 'Deo grátias.')
        if ave_: o += '\n' + ave
        return row(o)
    def ora(t, head='<h>Oratio</h>', dv=True, amen=True): return row(head + '\n' + (dvs + '\n' if dv else '') + 'Orémus.\n' + t + '\n<r>℟.</r> Amen.')
    def mem(head, ant, v, r, t):
        return row('<h>%s</h>\n%s<r>Ant.</r> %s\n%s\nOrémus.\n%s\n<r>℟.</r> Amen.' % (head, ('⟦f⟧<n>%s</n>\n' % X.DOM_RUB) if 'Dominic' in head and X.DOM_RUB else '', ant, vr(v, r), t))
    cap = lambda x: row('<h>Capitulum</h>\n<r>Eccli. 24</r>\n%s\n<r>℟.</r> Deo grátias.' % x)
    for z in 'asvntpc':
        q = {'s': 'a', 't': 'n', 'c': 'p'}.get(z, z)           # the prayers and the antiphons of the season
        # Matins
        for td in '10':
            L, E = B.o['INV']; I, IE = [], []
            full, half = X.INV
            for a, b in zip(L, E):
                if re.match(r'(⟦\w*⟧)?<n>', a): continue
                m = re.match(r'<r>Ant\.</r> (Nativitátem [^*]*(?:\* )?)?Christum ejus', a)
                if m:
                    t = '<r>Ant.</r> ' + ((full + (' * ' if '*' in a else ' ') + half) if m.group(1) else half); I.append(t); IE.append(B.en(t))
                else: I.append(a); IE.append(b)
            M = [begin(z, labia=True), row('\n'.join(I), '\n'.join(IE)), B.hymn(X.HY_M)]
            M += B.psalms(['Psalmus 8', 'Psalmus 18', 'Psalmus 23'], X.A_M, '<h>In Nocturno</h>')
            M += [row(vr(*X.V_M)), row('<n>Pater noster, secreto.</n>\n' + vr('Et ne nos indúcas in tentatiónem.', 'Sed líbera nos a malo.'))]
            for n, (ben, les, rs) in enumerate(X.LES):
                num = ('j', 'ij', 'iij')[n]
                M.append(row('<h>Lectio %s</h>\n⟦c⟧<r>℣.</r> Jube domne benedícere.\n⟦a⟧<r>℣.</r> Jube Dómine benedícere.\n<r>Benedictio.</r> %s\n<r>℟.</r> Amen.\n%s Tu autem Dómine miserére nostri.\n<r>℟.</r> Deo grátias.' % (num, ben, les)))
                w = '<h>Responsorium %s</h>\n' % num + resp(rs)
                if n == 2 and td == '0': w += '\n⟦f⟧<n>%s</n>\n<r>℟.</r> %s * %s' % (X.TD_RUB, rs[0], rs[1])
                M.append(row(w))
            if td == '1':
                la, en = B.tedeum; M.append(row('<h>Te Deum</h>\n⟦f⟧<n>%s</n>\n' % X.TD_RUB + la, '<h>Te Deum</h>\n' + B.en('⟦f⟧<n>%s</n>' % X.TD_RUB) + '\n' + en))
            out['Matutinum'][z + td] = M
        # Lauds
        L = [row('<h>Versus ante Laudes</h>\n' + vr(*X.V_AL)), begin(z, first=False)]
        L += B.psalms(X.PS_L, X.A_L) + [cap(X.C_L), B.hymn(X.HY_L), row(vr(*X.V_L))]
        ant, pr = X.BEN[z] if z in X.BEN else X.BEN[q], X.ORL[q]
        c, ce = B.psalm(X.CZ); a = '<r>Ant.</r> ' + ant
        L.append(row('<h>Canticum: Benedictus</h>\n%s\n%s\n%s' % (a, c, a), '<h>Canticle: Benedictus</h>\n%s\n%s\n%s' % (B.en(a), ce, B.en(a))))
        L.append(ora(pr)); L += [mem(*m) for m in X.MEM_L] + [end()]
        out['Laudes'][z] = L
        # the little Hours
        for h, (an, ps, cp, rb, v, pr) in X.HOR.items():
            if h == 'Tertia': pr = X.ORT[q]
            out[h][z] = [begin(z), row('<h>Hymnus</h>\n' + X.MEMENTO)] + B.psalms(ps, an) + [cap(cp), row(brev(*rb)), row(vr(*v)), ora(pr), end()]
        # Vespers
        V = [begin(z)] + B.psalms(['Psalmus 109', 'Psalmus 112', 'Psalmus 121', 'Psalmus 126', 'Psalmus 147'], X.A_V) + [cap(X.C_V), B.hymn('Ave maris stella'), row(vr(*X.V_V))]
        ant = X.MAG[z] if z in X.MAG else X.MAG[q]; c, ce = B.psalm(X.CM); a = '<r>Ant.</r> ' + ant
        V.append(row('<h>Canticum: Magnificat</h>\n%s\n%s\n%s' % (a, c, a), '<h>Canticle: Magnificat</h>\n%s\n%s\n%s' % (B.en(a), ce, B.en(a))))
        V.append(ora(X.ORL[q])); V += [mem(*m) for m in X.MEM_V] + [end()]
        out['Vespera'][z] = V
        # Compline
        K = [begin(z, conv=True)] + B.psalms(['Psalmus 131', 'Psalmus 132', 'Psalmus 133'], X.A_C) + [cap(X.C_C), row(brev(*X.R_C)), row('<h>Hymnus</h>\n' + X.HY_C), row(vr(*X.V_C))]
        c, ce = B.psalm(X.CS); a = '<r>Ant.</r> ' + X.A_N
        K.append(row('<h>Canticum: Nunc dimittis</h>\n%s\n%s\n%s' % (a, c, a), '<h>Canticle: Nunc dimittis</h>\n%s\n%s\n%s' % (B.en(a), ce, B.en(a))))
        K += [ora(X.ORC), end(ave_=B.e != '1909')]
        if B.e == '1909': K.append(row('<n>%s</n>' % X.C_END))
        out['Completorium'][z] = K
    # the fifteen Gradual Psalms (1924 pp. 139*-140*; 1909 vol. 1 pp. 158*-159*): the same in every season
    G = [row('<n>%s</n>' % X.G_WHEN)]
    for k, (rub, ps, v, r, t) in enumerate(T.GRAD):
        for i, p in enumerate(ps):
            la, en = B.psalm('Psalmus %d' % p)
            if k == 0:
                L, E = la.split('\n'), en.split('\n'); assert L[-2].startswith('Glória Patri') and L[-1].startswith('Sicut erat'), L[-2:]
                L, E = L[:-2], E[:-2]
                if i == 4: L.append(T.REQ); E.append(B.en(T.REQ))
                la, en = '\n'.join(L), '\n'.join(E)
            if i == 0: a = '<h>%s</h>\n<n>%s</n>\n' % (('Quinque primi Psalmi', 'Alii quinque Psalmi', 'Ultimi quinque Psalmi')[k], rub); la, en = a + la, '\n'.join(B.en(x) for x in a.split('\n')) + en
            G.append(row(la, en))
        w = '<n>Pater noster, secreto.</n>\n' + vr('Et ne nos indúcas in tentatiónem.', 'Sed líbera nos a malo.') + '\n' + vr(v, r)
        G.append(row(('<h>Preces</h>\n' + ('Kyrie eléison. Christe eléison. Kyrie eléison.\n' if k else '')) + w)); G.append(ora(t))
    out['Graduales'] = {'x': G}
    return out

def easter(y):
    a, b, c = y % 19, y // 100, y % 100; d, e = b // 4, b % 4; g = (8 * b + 13) // 25; h = (19 * a + b - d - g + 15) % 30; i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451; n = h + l - 7 * m + 114
    return datetime.date(y, n // 31, n % 31 + 1)
def advent1(y):
    d = datetime.date(y, 11, 27)
    while d.weekday() != 6: d += D1
    return d
def season(d, vesp=False, compl=False):
    """the season of an Hour. Vespers take the season of the day after on the eves of Advent, of Christmas, of the Ascension and of the Trinity; Christmas's texts last 'usque ad ij
    Vesp. Purificat. inclusive' (1924 p. 146*); Paschaltide begins with the Vespers of Holy Saturday; 'Laus tibi' from the Compline of the Saturday before Septuagesima (p. 431)."""
    e = easter(d.year); k = (d - e).days; md = (d.month, d.day); sept = -63 <= k < 0 or (compl and k == -64)
    if vesp or compl:
        if md == (12, 24): return 'n'
        if d + D1 == advent1(d.year): return 'v'
        if k == -1: return 'p'
        if k == 38: return 'c'
        if k == 55: return 'a'
    if md >= (12, 25): return 'n'
    if md <= (2, 1) or md == (2, 2): return 't' if sept else 'n'
    if d >= advent1(d.year): return 'v'
    if sept: return 's'
    if 0 <= k < 39: return 'p'
    if 39 <= k <= 55: return 'c'
    return 'a'
def main():
    o24, o09 = load('office'), load('office1909'); n = {}
    for e, X, base, o, oth in (('1924', T.B24, 'officebmv', o24, o09), ('1909', T.B09, 'officebmv09', o09, o24)):
        B = Book.__new__(Book); B.e = e; B.X = X; B.o = o; B.other = oth; B.b = {}; B.miss = collections.OrderedDict(); B.used = collections.Counter(); B.tedeum = o['TDT']; B.shard = [k for f in glob.glob(R + '/data/office1909/psalter/*.json') for k in json.load(open(f, encoding='utf-8'))]
        H = hours(B, X); days = {}
        for x in sorted(o['TD']):
            d = datetime.date.fromisoformat(x); days[x] = season(d) + season(d, vesp=True) + season(d, compl=True) + str(o['TD'][x])
        J = {'b': B.b, 'rows': H, 'days': days}
        if e == '1909': J['when'] = T.when(o09['DAY'], easter)
        out = R + '/data/%s/' % base; os.makedirs(out, exist_ok=True)
        # rows by reference: the same row stands in several seasons
        json.dump(J, open(out + 'bmv.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        json.dump({'from': min(days), 'to': max(days)}, open(out + 'range.json', 'w'))
        print(e, 'texts', len(B.b), 'bytes', os.path.getsize(out + 'bmv.json'), dict(B.used), 'lines without English:', len(B.miss))
        for a, c in B.miss.items(): print('   ', a)
        if e == '1909': json.dump(J['when'], open(out + 'when.json', 'w'), separators=(',', ':')); print('said on', sum('D' in v for v in J['when'].values()), 'days of', len(J['when']))
if __name__ == '__main__': main()
