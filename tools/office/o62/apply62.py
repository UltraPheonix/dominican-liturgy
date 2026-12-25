"""apply62.py: the proper pieces of the book (props62.json, made by read/slots.py from the pages, and hand62.py, settled by a reader) put in their places in a built day.
A slot: see read/slots.py. Keys: 'mmdd' (a feast), 'yyyy-mm-dd' (one day). hand62 stands over props62."""
import json, os, re
import ordo62 as O
from ordo62 import V, R, DV, OREMUS, AMEN, DG
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, 'props62.json'); PROPS = json.load(open(P, encoding='utf-8')) if os.path.exists(P) else {}
import hand62
B = None   # the builder (build62), set by it
HN = {'M': 'Matutinum', 'L': 'Laudes', 'P': 'Prima', 'T': 'Tertia', 'S': 'Sexta', 'N': 'Nona', 'V': 'Vespera', 'C': 'Completorium'}; RO = ['i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix']
hd = lambda L: (re.match(r'^<h>([^<]*)</h>$', L[0][0]) or [0, ''])[1] if L else ''
un = lambda t: re.sub(r'^<r>Ant\.</r> ', '', t)
up = lambda t: t[:1].upper() + t[1:]
CONC = {'dom': lambda: B.DOM, 'eun': lambda: ('Per eúndem Dóminum nostrum Iesum Christum Fílium tuum, qui tecum vivit et regnat in unitáte Spíritus Sancti, Deus, per ómnia sǽcula sæculórum.', 'Through the same Jesus Christ, thy Son, our Lord, who liveth and reigneth with thee in the unity of the Holy Ghost, God, world without end.'),
        'tecum': lambda: ('Qui tecum vivit et regnat in unitáte Spíritus Sancti, Deus, per ómnia sǽcula sæculórum.', 'Who with thee liveth and reigneth in the unity of the Holy Ghost, God, world without end.'),
        'vivis': lambda: ('Qui vivis et regnas cum Deo Patre in unitáte Spíritus Sancti, Deus, per ómnia sǽcula sæculórum.', 'Who livest and reignest with God the Father in the unity of the Holy Ghost, God, world without end.')}
EUN = ('Per eúndem Christum Dóminum nostrum.', 'Through the same Christ our Lord.')
GL = (V + 'Glória Patri, et Fílio, * et Spirítui Sancto.', V + 'Glory be to the Father, and to the Son, * and to the Holy Ghost.')
GLB = O.GLP
def ants(rows, new):
    """rows of psalms: the antiphon before and after"""
    pl = lambda x: x.replace(' * ', ' '); A = ('<r>Ant.</r> ' + new[0], '<r>Ant.</r> ' + new[1]); Z = tuple(pl(x) for x in A); ix = [(i, j) for i, L in enumerate(rows) for j, x in enumerate(L) if x[0].startswith('<r>Ant.</r>')]
    for n, (i, j) in enumerate(ix): rows[i][j] = A if n == 0 else Z
def groups(rows):
    """the psalms of an Hour by their antiphons: [[rows]]"""
    G = []; op = False
    for L in rows:
        k = sum(x[0].startswith('<r>Ant.</r>') for x in L)
        if not op: G.append([L]); op = k == 1
        else: G[-1].append(L); op = k == 0
    return G
def little(v, al):
    a, b = (v[0], v[2]), (v[1], v[3]); A = tuple(x.rstrip('.') for x in a)
    if al is True: s = ('Allelúia, allelúia.', 'Alleluia, alleluia.'); f = tuple('%s, * %s' % (A[i], s[i]) for i in (0, 1))
    else: s = al; f = tuple('%s * %s' % (x, y) for x, y in zip(al[0], al[1])); s = al[1]
    br = ('<r>℟.br.</r> ', '<r>℟.br.</r> '); return [B.head('Responsorium'), tuple(br[i] + f[i] for i in (0, 1)), tuple(R + f[i] for i in (0, 1)), tuple(V + b[i] for i in (0, 1)), tuple(R + s[i] for i in (0, 1)), GLB, tuple(R + f[i] for i in (0, 1))]
def bless(D, n, n9, hm1, hm3):
    if n9: return O.B['7h'] if n == 7 and hm1 else O.B[n]
    if hm1: return {1: O.B['7h'], 2: O.B[8], 3: O.B[9]}[n]
    if hm3: return {1: O.B[7], 2: O.B[8], 3: O.B['7h']}[n]
    return O.B[{1: 0, 4: 0, 2: 3, 5: 3, 3: 6, 6: 6, 0: 0}[D.wd] + n]
def lines(res):
    if len(res) > 3 and res[3] is not None: gl = res[3]
    else: gl = False
    (a, s, v), (ea, es, ev) = res[0], res[1]; out = [(R + a, R + ea), ('* ' + s, '* ' + es), (V + v, V + ev), (R + s, R + es)]
    if gl:
        rp = res[2]; e = es
        if isinstance(rp, list): rp, e = rp
        elif rp and rp != s:   # the English of the last part: by its place, set in hand62 as [Latin, English]
            m = re.search(r'\b' + re.escape(rp.split(' ')[0]), s); q = re.split(r'(?<=[,:;]) ', es); e = up(q[-1]) if len(q) > 1 else es; B.SHOW.setdefault('last part of a responsory, English by its place: %s | %s | %s' % (rp, e, s), []).append('')
        out += [GL, (R + up(rp or s), R + up(e))]
    return out
TT = {}
def lecrow(D, n, parts, res, n9, hm1, hm3, te, pn):
    b = bless(D, n, n9, hm1, hm3); out = [B.head('Lectio ' + RO[n - 1], 'Lesson %d' % n), O.IUBE, ('<r>Benedictio.</r> ' + b[0], '<r>Blessing.</r> ' + b[1]), AMEN]
    for ti, pl, la, en in parts:
        if ti: te_ = hand62.TITLES.get(ti) or (ti, B.title_en(ti) or B.en_of(ti)); te_[1] or B.SHOW.setdefault('title without English: ' + ti, []).append(str(D.d)); out.append((te_[0], te_[1] or ''))
        if pl: m = re.match(r'^Cap\. ?(\d+)$', pl); out.append(('<r>%s</r>' % pl, '<r>%s</r>' % ('Chapter ' + m[1] if m else hand62.PLACES.get(pl, pl))))
        out.append((la, en)); en or B.SHOW.setdefault('no English: ' + la[:50], []).append(str(D.d))
    if not re.search('salvi éritis', parts[-1][2]): out += O.TU
    if res: out += [('', '')] + lines(res)
    if te: out += te
    return out
def matins(D, H, S):
    M = H['Matutinum']; first = [L for L in M if hd(L) == 'Incipit']; inv = next((L for L in M if hd(L) == 'Invitatorium'), None); hym = next((L for L in M if hd(L) == 'Hymnus'), None); les = [L for L in M if hd(L).startswith('Lectio ')]; pat = next(L for L in M if L[0][0].startswith('<n>Post versiculum')); end = M[-1]
    psa = [[x for x in L if not re.match(r'^<h>In (I+ )?Nocturno', x[0])] for L in M if any(x[0].startswith('§') for x in L)]; ver = [L for L in M if re.match(r'^<r>℣', L[0][0]) and len(L) < 4]
    if 'M.inv' in S:
        a, e = S['M.inv']; f, h = (a.replace(' * ', ' '), e.replace(' * ', ' ')), (up(a.split(' * ')[1]) if ' * ' in a else a, up(e.split(' * ')[1]) if ' * ' in e else e); o = un(inv[1][0]); of, oh = o.replace(' * ', ' '), up(o.split(' * ')[1])
        inv = [('<r>Ant.</r> ' + a, '<r>Ant.</r> ' + e) if i == 1 else f if x[0] == of else h if x[0] == oh else x for i, x in enumerate(inv)]
    if S.get('M.hym'): hym = [hym[0]] + strophes(S['M.hym'])
    G = groups(psa)
    for k in range(1, 10):
        if 'M.a%d' % k in S:
            if k <= len(G): ants(G[k - 1], S['M.a%d' % k])
            else: raise SystemExit('%s: no psalm for antiphon %d' % (D.d, k))
    n = 9 if 'lec9' in S or len(les) == 9 else 3; te = None
    for L in les:
        i = next((i for i, x in enumerate(L) if x[0] == '<h>Te Deum</h>'), None)
        if i is not None: te = L[i:]
    if 'te' in S: te = S['te']
    old = {i + 1: L for i, L in enumerate(les)} if len(les) == n else {i + 1: L[:next((j for j, x in enumerate(L) if x[0] == '<h>Te Deum</h>'), len(L))] for i, L in enumerate(les)}; new = []
    gosp = lambda k: bool(re.search(r'(?i)evang[ée]lii secúndum', ' '.join(p[0] for p in S.get('lec%d' % k, [])) or ' '.join(x[0] for x in old.get(k, [])[4:7])))
    hm1, hm3 = (gosp(7), False) if n == 9 else (gosp(1), gosp(3))
    for k in range(1, n + 1):
        l, r = S.get('lec%d' % k), S.get('res%d' % k); L = old.get(k)
        if l is None and r is None and L: new.append(L); continue
        if L:
            i = next(i for i, x in enumerate(L) if re.match(r'^<r>℟\.</r>', x[0]) and not re.search('Amen|Deo grátias', x[0])) if any(re.match(r'^<r>℟\.</r>', x[0]) and not re.search('Amen|Deo grátias', x[0]) for x in L) else next((i for i, x in enumerate(L) if x[0] == '<h>Te Deum</h>'), len(L))
            t = next((i for i, x in enumerate(L) if x[0] == '<h>Te Deum</h>'), len(L)); lt, rt = L[:i], L[i:t]
            while lt and not lt[-1][0]: lt = lt[:-1]
        else: lt = rt = None
        T = (te if k == n else []) or []
        if l is not None: Z = lecrow(D, k, l, r if r is not None else None, n == 9, hm1, hm3, [], k); Z += ([('', '')] + rt if r is None and rt else []) + T
        elif lt is None: raise SystemExit('%s %s: no lesson %d (%d lessons built, slots %s)' % (D.d, D.t, k, len(les), sorted(S)[:30]))
        else: Z = lt + [('', '')] + lines(r) + T
        new.append(Z)
    nn = 3 if n == 9 else 1; VV = [ver[i] if i < len(ver) else None for i in range(nn)]
    for i in range(nn):
        if 'M.v%d' % (i + 1) in S: x = S['M.v%d' % (i + 1)]; VV[i] = [(V + x[0], V + x[2]), (R + x[1], R + x[3])]
        elif VV[i] is None: raise SystemExit('%s: no versicle in nocturn %d' % (D.d, i + 1))
    out = first + ([inv] if inv else []) + ([hym] if hym else []); q = len(G) // nn
    for i in range(nn):
        rows = [L for g in G[i * q:(i + 1) * q] for L in g]; rows[0] = [B.head('In %s Nocturno' % ['I', 'II', 'III'][i], ['First', 'Second', 'Third'][i] + ' Nocturn') if nn == 3 else B.head('In Nocturno', 'At the Nocturn')] + rows[0]; out += rows + [VV[i], pat] + new[i * 3:i * 3 + 3]
    H['Matutinum'] = out + [end]
def strophes(h):
    out = []
    for a, e in h:
        if a.strip() in ('Amen.', 'Amen'): continue
        out += [('', '')] * bool(out) + [(a, e)]
    return out + [('Amen.', 'Amen.')]
def apply(D, H):
    S = {}; md = '%04d' % D.md
    c = B.CAL.get(D.md); own = D.md in (101, 106) or bool(c and B.words(c[1]) & B.words(D.t))   # the feast itself is kept that year
    for src in (PROPS, hand62.DAYS):
        for k in ((md,) if own else ()) + (str(D.d),): S.update(src.get(k, {}))
    S = {k: v for k, v in S.items() if v is not None and k != '-'}; D.qev = bool(S.get('Q.ev'))
    if S.get('Q.ev') and S['Q.ev'][2] is None: S.pop('Q.ev'); D.qev = False
    al2 = B.alleluia2(D, D.t)
    en = lambda la: B.en_of(la) or B.en_of(la.replace(' * ', ' ')) or ''
    for k, x in list(S.items()):
        if k in ('L.ben', 'V.mag', 'M.inv', 'C.nunc') or re.match(r'^[MLV]\.a\d', k) or k.endswith('.or'):
            if x[1] is None: x = list(x); x[1] = en(x[0]); S[k] = x; x[1] or B.SHOW.setdefault('no English: ' + x[0][:60], []).append(str(D.d))
    for k, v in list(S.items()):   # H.or: the prayer of every Hour
        if k == 'H.or': [S.setdefault(h + '.or', v) for h in 'MLTSNV']
    if any(k[:2] == 'M.' and k != 'M.or' or k[:3] in ('lec', 'res') or k == 'te' for k in S): matins(D, H, S)
    if S.get('H.fer'):   # "Ad Horas antiphona et psalmi de feria"
        F = B.ferial_hours(D.wd)
        for h in ('Prima', 'Tertia', 'Sexta', 'Nona'):
            R0 = H[h]; i = next(i for i, L in enumerate(R0) if hd(L) == 'Psalmi'); j = i + 1
            while not hd(R0[j]): j += 1
            R0[i:j] = [list(L) for L in F[h]]
    for q, h in HN.items():
        rows = H[h]; ix = lambda n: next((i for i, L in enumerate(rows) if hd(L) == n), None); get = lambda s: S.get(q + '.' + s)
        if q != 'M':
            i = ix('Psalmi')
            if i is not None:
                j = i + 1
                while j < len(rows) and not hd(rows[j]): j += 1
                G = groups([L[1:] if n == 0 else L for n, L in enumerate(rows[i:j])])
                for k in range(1, 6):
                    if get('a%d' % k): ants(G[k - 1], get('a%d' % k))
                Z = [L for g in G for L in g]; Z[0] = [rows[i][0]] + Z[0]; rows[i:j] = Z
            if get('cap'): i = ix('Capitulum'); c = get('cap'); rows[i] = [rows[i][0], ('<r>%s</r>' % c[0], '<r>%s</r>' % hand62.PLACES.get(c[0], c[0])), (c[1], c[2]), DG]
            if get('lr'): c = get('lr'); L = little(c[1], True if c[0] == 'al' else c[0]); i = ix('Responsorium'); 
            if get('lr') and i is not None: rows[i] = L
            elif get('lr'): rows.insert(ix('Capitulum') + 1, L)
            if get('resp'): i = ix('Responsorium'); L = [B.head('Responsorium')] + lines(get('resp')); rows[i:i + 1] = [L] if i is not None else rows[i:i + 1]
            if get('hym') and ix('Hymnus') is not None: i = ix('Hymnus'); rows[i] = [rows[i][0]] + strophes(get('hym'))
            if get('v'): i = ix('Versiculus'); x = get('v'); rows[i] = [rows[i][0], (V + x[0], V + x[2]), (R + x[1], R + x[3])]
            if q == 'L' and get('v0'): i = ix('Versiculus ante Laudes'); x = get('v0'); L = [B.head('Versiculus ante Laudes', 'Versicle before Lauds'), (V + x[0], V + x[2]), (R + x[1], R + x[3])]; rows[0:1 if i is not None else 0] = [L]
            c = get('ben') if q == 'L' else get('mag') if q == 'V' else get('nunc') if q == 'C' else None
            if c: i = next(i for i, L in enumerate(rows) if hd(L).startswith('Canticum')); L = rows[i]; k = [j for j, x in enumerate(L) if x[0].startswith('<r>Ant.</r>')]; G = [L[1:]]; ants(G, c); rows[i] = [L[0]] + G[0]
        if get('or') and q != 'P':
            o = get('or'); i = ix('Oratio') if q != 'M' else len(rows) - 1; L = rows[i]; a = max(j for j, x in enumerate(L) if x[0] == 'Orémus.'); z = next(j for j in range(a, len(L)) if L[j][0] == AMEN[0]); rows[i] = L[:a + 1] + [(o[0], o[1]), CONC[o[2]]()] + L[z:]
        if q in 'LV' and get('mem') is not None:
            keep = [L for L in rows if not hd(L).startswith('Memoria')]; i = next(i for i, L in enumerate(keep) if hd(L) == 'Conclusio'); M = []
            for n, (nm, en, a, v, o) in enumerate(get('mem')):
                c = CONC[o[2]](); c = B.SHORT(c) if n < len(get('mem')) - 1 else c; M.append([('<h>Memoria %s</h>' % nm, '<h>Commemoration of %s</h>' % en), ('<r>Ant.</r> ' + a[0], '<r>Ant.</r> ' + a[1]), (V + v[0], V + v[2]), (R + v[1], R + v[3]), OREMUS, (o[0], o[1]), c, AMEN])
            rows[:] = keep[:i] + M + keep[i:]
        if q == 'P' and S.get('Q.ev'):
            i = ix('Lectio de Evangelio'); e = S['Q.ev']; W = {'Matthǽum': 'Matthew', 'Matthæum': 'Matthew', 'Marcum': 'Mark', 'Lucam': 'Luke', 'Ioánnem': 'John'}; L = rows[i]; k = next(j for j, x in enumerate(L) if 'Tu autem' in x[0]); n = e[0].split(' ')[-1]; ch = re.sub(r'\D', '', e[1])
            rows[i] = L[:4] + [('Secúndum ' + n.replace('æu', 'ǽu') if 'Matth' in n else 'Secúndum ' + n, 'According to ' + W[n]), ('<r>Cap. %s</r>' % ch, '<r>Chapter %s</r>' % ch), (e[2], e[3])] + L[k:]
    return H
def after(D, H):
    if D.md == 106:   # psalm 94 in the third nocturn: its antiphon before and after only (p. 132)
        for L in H['Matutinum']:
            if any(x[0] == '<r>Psalmus 94</r>' for x in L) and hd(L) != 'Invitatorium':
                A = [j for j, x in enumerate(L) if x[0].startswith('<r>Ant.</r>')]
                for j in reversed(A[1:-1]): del L[j]
    if B.alleluia2(D, D.t) and not (0 <= D.fe <= 6):
        for h in ('Tertia', 'Sexta', 'Nona'):
            for i, L in enumerate(H[h]):
                if hd(L) == 'Responsorium' and L[1][0].startswith('<r>℟.br') and 'Allelúia' not in L[1][0]:
                    f = [re.sub(r'^<r>℟\.br\.</r> ', '', x).split(' * ') for x in L[1]]; g = [re.sub(r'^<r>℣\.</r> ', '', x) for x in L[3]]
                    A = [f[k][0].rstrip(',') + (' ' + (f[k][1][:1].lower() + f[k][1][1:] if not re.match(r'(Dómin|Sanct|Dei|Deus|Lord|God|O |Mary)', f[k][1]) else f[k][1]) if len(f[k]) > 1 else '') for k in (0, 1)]; H[h][i] = little([A[0], g[0], A[1], g[1]], True); B.stat['alleluia n. 229'] += 1
    R0 = H['Prima']; i = next((i for i, L in enumerate(R0) if hd(L) == 'Lectio de Evangelio'), None)
    if i is not None and not D.qev:
        for L in H['Matutinum']:
            j = next((j for j, x in enumerate(L) if re.search(r'^(Léctio|Sequéntia|Inítium) sancti Evang.lii secúndum', x[0])), None)
            if hd(L).startswith('Lectio') and j is not None and 'Dóminus vobíscum' not in L[j - 2][0]:
                k = j + 1; ch = None
                while L[k][0].startswith('<r>'): ch = re.search(r'\d+(?=\D*(:|$))', re.sub('<[^>]*>', '', L[k][0])); ch = re.search(r'(\d+)(?::|\D*$)', re.sub('<[^>]*>', '', L[k][0]).split(':')[0]); ch = ch[1] if ch else None; k += 1
                a = re.sub(r'\s*Et réliqua\.?$', '', L[k][0]); e = re.sub(r'\s*(And so on|And the rest|and that which follow[^.]*|Et réliqua|And so forth)[^.]*\.?$', '', L[k][1] or ''); n = L[j][0].rstrip('.').split(' ')[-1]
                W = {'mat': 'Matthew', 'mar': 'Mark', 'luc': 'Luke', 'ioa': 'John'}[B.fold(n)[:3]]; Q = R0[i]; t = next(q for q, x in enumerate(Q) if 'Tu autem' in x[0])
                R0[i] = Q[:4] + [('Secúndum ' + n, 'According to ' + W)] + ([('<r>Cap. %s</r>' % ch, '<r>Chapter %s</r>' % ch)] if ch else []) + [(a, e)] + Q[t:]; B.stat['Gospel of Matins at the Pretiosa'] += 1; break
        else: B.SHOW.setdefault('the Gospel at the Pretiosa still from the November text', []).append(str(D.d))
    return H
