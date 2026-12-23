#!/usr/bin/env python3
"""Every responsory and antiphon of both Offices that is shown in notes: are the words under the notes the words of the page?
(23 Dec 2026: short responsories had the melody with Alleluia under words without it, and some had a Gradual of the Mass.)
usage: resp_words.py [--an]   prints: days, Hour, page words | score, score words"""
import json, re, glob, sys, os, unicodedata, collections
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
M = json.load(open(W + 'data/chant/office.json', encoding='utf-8'))
def K(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c)).replace('æ', 'ae').replace('œ', 'oe').replace('ǽ', 'ae').replace('j', 'i')
    return re.sub('[^a-z]', '', t)
S = lambda k: re.sub(r'(.)\1', r'\1', k.replace('ae', 'e').replace('oe', 'e').replace('h', '').replace('y', 'i').replace('ti', 'ci').replace('mpn', 'mn').replace('np', 'mp').replace('mt', 'nt'))
pl = lambda s: re.sub(r'<[^>]*>', '', s)
def score(i):
    q = i.split('!')[0].split('~'); p = W + ('gabc/' if q[0].startswith('op') else 'data/chant/op/') + q[0] + '.gabc'
    if not os.path.exists(p): return None
    g = open(p, encoding='utf-8').read().split('%%')[-1]
    if len(q) > 1: g = re.sub(r'<i>\s*N\.?\s*</i>\.?', q[1], g)
    return g
def words(g):
    g = re.sub(r'(<i>)?\s*(T\. ?P\.?|Temp\. ?(Pasch|Resurr)[a-z]*\.?|Ps\.|Cant\.)\s*(</i>)?\.?.*$', '', g, flags=re.S)      # the end in Eastertide, the psalm
    return re.sub(r'<(?!sp)[^>]*>', '', re.sub(r'\([^)]*\)', '', g))
def respond(g): return K(words(re.split(r'<sp>V/?</sp>\.?|<i>℣</i>\.?|℣\.?|<i>=</i>|(?<=\) )Gl[óo]\([^)]*\)ri\([^)]*\)a[,.]?\([^)]*\)(?=\s*(?:P[aá]|\(|\*|$))', g, maxsplit=1)[0]))
bad = collections.OrderedDict(); n = 0
for base in ('office', 'office1909'):
    C = json.load(open(W + 'data/%s/common.json' % base, encoding='utf-8')); C = C.get('b', C)
    for f in sorted(glob.glob(W + 'data/%s/202*/*.json' % base)):
        D = json.load(open(f, encoding='utf-8'))
        for h, rs in (D.get('h') or {}).items():
            for row in rs:
                L = (D.get('b', {}).get(row[0]) or C.get(row[0]) or '').split('\n')
                for i, l in enumerate(L):
                    q = pl(l)
                    if l.startswith('<r>℟.br.'): t = q[5:]; k = 'rb' + K(t)
                    elif l.startswith('<r>℟.') and ' * ' in l and i + 1 < len(L) and re.match('<r>[℣℟]', L[i + 1]): t = q[2:]; k = 're' + K(t.split('*')[0])
                    elif '--an' in sys.argv and l.startswith('<r>Ant.'): t = q[4:]; k = K(t)
                    else: continue
                    vs = [x for x in L[i + 1:i + 4] if x.startswith('<r>℣') and 'Glória Patri' not in x]
                    vk = K(pl(vs[0])[2:])[:24] if vs else ''
                    key = k + '_' + vk if vk and k + '_' + vk in M else k; m = M.get(key)
                    if not m: continue
                    g = score(m[0]); n += 1
                    if g is None: bad.setdefault((key, K(t), 'NO FILE ' + m[0]), []).append((base, f[-15:-5], h, q)); continue
                    r = respond(g) if k[:2] in ('re', 'rb') else K(words(g)); a, b = S(r), S(K(t))
                    if a != b and not (k[:2] not in ('re', 'rb') and a.startswith(b)): bad.setdefault((key, K(t), m[0], r), []).append((base, f[-15:-5], h, q))
print('chants looked at', n, 'with other words', len(bad))
def ed(a, b):                                                   # letters that differ
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[j - 1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]
R = []
for x, d in bad.items():
    r = x[-1]
    if not x[2].startswith('NO FILE'):
        r = re.sub(r'^sp(r|v)', '', re.sub(r'(tpalleluia(alleluia)?|spgreatlcrosssp|spgrealtcrosssp)$', '', r)).replace('spgrealtcrosssp', '')
        r = re.sub(r'^(iesuchriste.*)(iesuchriste|iesu)$', r'\1', re.sub(r'^(inmanus.*)inmanus$', r'\1', r))
    e = ed(S(r), S(x[1]))
    if e: R.append((e, len(d), d[0][:3], d[0][3][:400], x[2], r[:400], 'noted' if len(M[x[0]]) > 6 and M[x[0]][6] else 'NOT NOTED'))
for x in sorted(R, reverse=True): print(*x, sep=' | ')
