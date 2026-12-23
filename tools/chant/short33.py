#!/usr/bin/env python3
"""The short responsories of the little Hours, each to the melody of ITS OWN words (Antiphonarium O.P. 1933).

The book prints nearly every one twice: with Alleluia ("Amavit eum Dominus, et ornavit eum: * Alleluia, alleluia") and without
("Amavit eum Dominus * Et ornavit eum"), to two different tones. Until 23 Dec 2026 the ties of data/chant/office.json knew only the
words before the star, so on some 200 days a year Terce, Sext and None had the melody with the Alleluia under words without it.
Here every respond of both Offices is compared WHOLE (respond, Alleluia, verse) with the scores.

usage: short33.py GB.sqlite [--write]     GB.sqlite = tools/gregobase's database; new scores are copied from it (Antiphonarium 1933 only)
"""
import json, re, glob, sys, os, unicodedata, collections, sqlite3
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
write = '--write' in sys.argv
def K(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c)).replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i').replace('ǽ', 'ae')
    return re.sub('[^a-z]', '', t)
S = lambda k: re.sub(r'(.)\1', r'\1', k.replace('ae', 'e').replace('oe', 'e').replace('h', '').replace('y', 'i').replace('ti', 'ci'))      # spelling levelled
pl = lambda s: re.sub(r'<[^>]*>', '', s)
def words(g):
    g = re.sub(r'<i>[^<]*</i>', '', g) if '<sp>V/' in g else g
    return re.sub(r'<(?!sp)[^>]*>', '', re.sub(r'\([^)]*\)', '', g))
def cut(g):
    """(respond, verse, has the whole Gloria) of a score, in letters"""
    body = g.split('%%')[-1]
    p = re.split(r'<sp>V/?</sp>\.?|<i>℣</i>\.?|℣\.?|<i>=</i>', body, maxsplit=1)
    r = K(words(p[0])); v = p[1] if len(p) > 1 else ''
    m = re.search(r'Gl[óo]\(', v); gl = v[m.start():] if m else ''
    vv = v[:m.start()] if m else v
    vk = K(words(vv).split('*')[0])
    return r, vk, bool(re.search(r'cto', words(gl)))
db = sqlite3.connect([a for a in sys.argv[1:] if a.endswith('.sqlite')][0])
SC = {}
for i, inc, mode, page, g in db.execute("select g.id,g.incipit,g.mode,s.page,g.gabc from gregobase_chants g join gregobase_chant_sources s on s.chant_id=g.id join gregobase_sources x on x.id=s.source where g.\"office-part\"='rb' and x.title like 'Antiphonarium O.P%'"):
    SC[str(i)] = (mode, page, g)
M = json.load(open(W + 'data/chant/office.json', encoding='utf-8'))
F = {}
for i in SC:                                                    # the site's own copy first (it may have been corrected)
    p = W + 'data/chant/op/%s.gabc' % i
    F[i] = open(p, encoding='utf-8').read() if os.path.exists(p) else None
OWN = [os.path.basename(p)[:-5] for p in glob.glob(W + 'data/chant/op/A*-br-*.gabc')] + ['Ta2b-936', 'J2-710-2', 'Ta1-930', 'Ta2b-668']
for i in OWN:
    p = W + 'data/chant/op/%s.gabc' % i
    if os.path.exists(p): F[i] = open(p, encoding='utf-8').read(); SC[i] = ((re.search(r'mode:\s*(\d)', F[i]) or [0, '6'])[1], '', '')
def body(i):
    if F[i]: return F[i]
    g = SC[i][2]
    try: j = json.loads(g); g = j if isinstance(j, str) else ' '.join(x[1]['gabc'] if isinstance(x[1], dict) else str(x[1]) for x in j if x[0] == 'gabc')
    except Exception: pass
    g = re.sub(r'\\u([0-9a-f]{4})', lambda m: chr(int(m[1], 16)), g).replace('\\/', '/').replace('\\n', '\n').replace('\\r', '')
    return g.strip().strip('"')
T = {}
for i in SC:
    r, v, gl = cut(body(i)); T.setdefault(S(r), []).append((i, S(v), v, gl))
use = collections.OrderedDict()
for base in ('office', 'office1909'):
    C = json.load(open(W + 'data/%s/common.json' % base, encoding='utf-8')); C = C.get('b', C)
    for f in sorted(glob.glob(W + 'data/%s/202*/*.json' % base)):
        D = json.load(open(f, encoding='utf-8'))
        if 'h' not in D: continue
        for h in ('Prima', 'Tertia', 'Sexta', 'Nona', 'Completorium'):
            for row in D['h'].get(h, []):
                L = (D.get('b', {}).get(row[0]) or C.get(row[0]) or '').split('\n')
                for n, l in enumerate(L):
                    q = pl(l)
                    if l.startswith('<r>℟.br.'): t = q[5:]; k = 'rb' + K(t)
                    elif l.startswith('<r>℟.') and ' * ' in l and n + 1 < len(L) and re.match('<r>[℣℟]', L[n + 1]): t = q[2:]; k = 're' + K(t.split('*')[0])
                    else: continue
                    vs = [x for x in L[n + 1:n + 4] if x.startswith('<r>℣') and 'Glória Patri' not in x]
                    use.setdefault((k, K(t), K(pl(vs[0])[2:]) if vs else ''), []).append((base, f[-15:-5], h, q))
new = {}; no = []; same = 0; ch = collections.Counter()
for (k, t, v), days in use.items():
    c = T.get(S(t), [])
    if not c: no.append((len(days), days[0][3][:90], days[0][:3], (M.get(k + '_' + v[:24]) or M.get(k) or ['-'])[0])); continue
    c.sort(key=lambda x: (x[1] != S(v), not x[0].isdigit()))
    i, sv, vk, gl = c[0]
    e = [i, SC[i][0] or '6', 0, 1, '', 0, 0, vk + ('|G' if gl else '')]
    new.setdefault((k, v[:24]), []).append((e, days, sv == S(v)))
byk = collections.defaultdict(dict)
for (k, v), x in new.items():
    if len(set(y[0][0] for y in x)) > 1: print('TWO SCORES', k, [(y[0][0], y[1][0][3]) for y in x])
    byk[k][v] = x[0]
need = set()
for k, vs in byk.items():
    for v, (e, days, okv) in vs.items():
        cur = M.get(k + '_' + v) or M.get(k)
        kk = k + '_' + v if len(set(x[0][0] for x in vs.values())) > 1 or (k + '_' + v) in M else k
        if cur and cur[0].split('!')[0] == e[0] and len(cur) > 7: same += 1; continue
        ch[(cur or ['-'])[0], e[0]] += len(days)
        if not okv: print('  another verse:', e[0], e[7][:50], '|', days[0][3][:60], v)
        M[kk] = e; need.add(e[0])
print('responds', len(use), 'already right', same, 'mended', len(ch)); print('   ', ch.most_common(60))
print('without a melody of their own words:', len(no))
for x in sorted(no, reverse=True): print('   ', *x)
if write:
    for i in sorted(need):
        p = W + 'data/chant/op/%s.gabc' % i
        if not os.path.exists(p):
            open(p, 'w', encoding='utf-8').write(body(i).rstrip() + '\n'); print('new score', i, SC[i][1])
    json.dump(M, open(W + 'data/chant/office.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
