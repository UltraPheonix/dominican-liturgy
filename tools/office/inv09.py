#!/usr/bin/env python3
"""The Invitatory of 1909 said once whole before the first verse of Psalm 94: python3 tools/office/inv09.py   (in after.sh 1909; a second run changes nothing)
"Invitatorium. Veníte, exsultémus Dómino : * Jubilémus Deo salutári nostro. Quo dicto, sequitur ℣. ..." (Breviarium S.O.P. 1909, vol. 1 p. 1, pdf 87).  The days built before 28 March
2027 had lost it: the Hour began with the verse, after a rubric that spoke of what stood nowhere (found 25 Dec 2026)."""
import glob, hashlib, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); W = R + '/data/office1909/'
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]; MARK = re.compile(r'⟦\w*⟧')
C = json.load(open(W + 'common.json', encoding='utf-8')); CB = C.get('b', C); n = nb = 0
def put(t, e):
    """the two texts with the antiphon before "Quo dicto", or None where it stands already"""
    L, E = t.split('\n'), e.split('\n'); h = next((i for i, l in enumerate(L) if l.startswith('<h>Invitatorium')), None)
    if h is None: return None
    q = [i for i in range(h + 1, len(L)) if MARK.sub('', L[i]) and not MARK.sub('', L[i]).startswith('<n>')]
    if not q or L[q[0]].startswith('<r>Ant.</r>') or not L[q[0]].startswith('<r>℣.</r>'): return None
    a = next((i for i in q if L[i].startswith('<r>Ant.</r>')), None)
    if a is None or ' * ' not in L[a]: raise SystemExit('no whole Invitatory: ' + t[:200])
    at = next((i for i in range(h + 1, q[0]) if 'Quo dicto' in L[i]), q[0]); L.insert(at, L[a])
    if len(E) == len(L) - 1: E.insert(at, E[a])
    else: raise SystemExit('the English has other lines: ' + t[:200])
    return '\n'.join(L), '\n'.join(E)
def brev(t, e):
    """the heading of the short responsory of the little Hours, where the text goes on under the Chapter"""
    if '<r>℟.br.</r>' not in t or '<h>Responsorium breve</h>' in t or not t.startswith('<h>Capitulum</h>'): return None
    L, E = t.split('\n'), e.split('\n')
    if len(L) != len(E): raise SystemExit('the English has other lines: ' + t[:200])
    k = next(i for i, l in enumerate(L) if l.startswith('<r>℟.br.</r>'))
    while L[k - 1] and MARK.sub('', L[k - 1]).startswith('<n>'): k -= 1
    L.insert(k, '<h>Responsorium breve</h>'); E.insert(k, '<h>Short Responsory</h>'); return '\n'.join(L), '\n'.join(E)
def resp(t, e):
    """three responsories of Matins as the page has them: a middle responsory has no end after the Gloria (vol. 1 pdf 584, vol. 2 pdf 1058 and 1067); "Gregem tuum" (18 Oct.): the repetition
    is the choir's, not the end of the verse (vol. 1 pdf 832, vol. 2 pdf 491)"""
    L, E = t.split('\n'), e.split('\n')
    if not t.startswith('<h>Responsorium') or len(L) != len(E): return None
    V, P = '<r>℣.</r> Prótege Dómine pópulum tuum, et Apostolórum tuórum patrocínio confidéntem', 'Perpétua defensióne custódias.'
    if V + ' ' + P in L:
        i = L.index(V + ' ' + P); k = next(j for j, l in enumerate(L) if l == '<r>℟.</r> ' + P); en = '<r>℣.</r> ' + GREGEM
        L[i:i + 1] = [V + '.', '<r>℟.</r> ' + P]; E[i:i + 1] = [en, E[k]]; return '\n'.join(L), '\n'.join(E)
    if re.match(r'<h>Responsorium ij</h>', t) and re.search(r'℟\.</r> (Fundáta est domus Dómini super|Surgens Jesus Dóminus noster, et stans)', t) and L[-1].startswith('<r>℟.</r> ') and L[-2].startswith('<r>℟.</r> ') and L[-2].endswith(L[-1][10:]):
        return '\n'.join(L[:-1]), '\n'.join(E[:-1])
GREGEM = 'Protect, O Lord, thy people, who trust in the patronage of thy Apostles.'      # as on the other days
# II Vespers of the Dedication of the Basilicas of SS. Peter and Paul, 18 Nov 2027: "Capitulum, Hymnus et V. ut in j. Vesperis" (Anniv. Dedic. Eccl., vol. 1 p. 22*, pdf 1328):
# the hymn had been lost on 23 Dec 2026; it is taken from the Matins of the same day ("Hymnus Urbs Jerúsalem., ut in j. Vesperis", p. 13*, pdf 1319)
def dedic(D, g):
    H = D['h']['Vespera']; k = next((i for i, r in enumerate(H) if g(r[0]).startswith('<h>Hymnus</h>')), None)
    if k is None or '<br>' in g(H[k][0]) or not D['t'][0].startswith('Dedicátio Basilicárum SS. Petri et Pauli'): return None
    m = next(r for r in D['h']['Matutinum'] if '<br>' in g(r[0]) and 'Urbs Jerúsalem beáta' in g(r[0])); out = []
    for z in (0, 1):
        st = [l for l in g(m[z]).split('\n') if not l.startswith('<h>') and not MARK.sub('', l).startswith('<n>')]; q = g(H[k][z]).split('\n'); q = [l for l in q if not l.startswith(('<r>℣.', '<r>℟.'))]
        out.append('\n'.join(q + st))
    if out[0].count('\n') != out[1].count('\n'): raise SystemExit('18 Nov: the hymn and its English')
    return k, out
for f in sorted(glob.glob(W + '20??/*.json')):
    D = json.load(open(f, encoding='utf-8')); ch = 0; B = D['b']; g = lambda i: B.get(i) or CB.get(i) or ''
    for r in D['h'].get('Matutinum', []):
        x = put(g(r[0]), g(r[1]) if len(r) > 1 and r[1] else '') if '<h>Invitatorium' in g(r[0]) else None
        if x: r[0], r[1] = hid(x[0]), hid('en' + x[1]); B[r[0]], B[r[1]] = x; ch = 1; n += 1
    for r in D['h'].get('Matutinum', []):
        x = resp(g(r[0]), g(r[1]) if len(r) > 1 and r[1] else '')
        if x: r[0], r[1] = hid(x[0]), hid('en' + x[1]); B[r[0]], B[r[1]] = x; ch = 1; print('inv09: a responsory', f[-15:-5])
    for h in ('Tertia', 'Sexta', 'Nona'):
        for r in D['h'].get(h, []):
            x = brev(g(r[0]), g(r[1]) if len(r) > 1 and r[1] else '')
            if x: r[0], r[1] = hid(x[0]), hid('en' + x[1]); B[r[0]], B[r[1]] = x; ch = 1; nb += 1
    y = dedic(D, g)
    if y: r = D['h']['Vespera'][y[0]]; x = y[1]; r[0], r[1] = hid(x[0]), hid('en' + x[1]); B[r[0]], B[r[1]] = x; ch = 1; print('inv09: the hymn of Vespers', f[-15:-5])
    if ch: json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('inv09: the Invitatory put before the psalm on %d days, the heading of the short responsory in %d Hours' % (n, nb))
