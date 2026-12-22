#!/usr/bin/env python3
"""join_words.py [--write]: words under the notes that the reader of the staves cut in two ("ve neratióne", "alle lúia"). A cut is mended only where the two parts together are a word that stands in the
Offices of this site and at least one part alone is no word there. The notes are not touched. (22 Dec 2026, found when the Library took in every chant of the Office.) Where a bar stands inside the word (some 270 places, all in the pieces read from the Antiphonary of 1862) nothing is changed: the page has to be looked at (split_words.txt)."""
import json, re, glob, unicodedata, collections, sys, os
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
nz = lambda t: ''.join(c for c in unicodedata.normalize('NFD', t.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')) if not unicodedata.combining(c))
V = collections.Counter()
add = lambda o: [V.update(re.findall(r'[a-z]+', nz(re.sub(r'<[^>]+>', ' ', v)))) for v in o.values() if isinstance(v, str)]
for r in ('office', 'office1909'):
    add(json.load(open(W + 'data/%s/common.json' % r, encoding='utf-8')))
    for f in glob.glob(W + 'data/%s/20*/*.json' % r): add(json.load(open(f, encoding='utf-8')).get('b', {}))
TOK = re.compile(r'([^()]*)\(([^)]*)\)'); LET = re.compile(r'[A-Za-zÀ-ÿœŒǽǼ]')
n = nf = 0
for f in sorted(glob.glob(W + 'data/chant/op/*.gabc')):
    s = open(f, encoding='utf-8').read(); i = s.find('%%') + 2 if '%%' in s else 0; head, body = s[:i], s[i:]
    for _ in range(12):
        ws = []   # [text of the word, where its first syllable begins in the body]
        for m in TOK.finditer(body):
            t = m.group(1)
            if '<' in t or not LET.search(t):
                if LET.search(re.sub(r'<[^>]*>', '', t)): ws.append(['<', m.start(1)])
                continue
            if t[:1].isspace() or not ws: ws.append([t.strip(), m.start(1), m.start(1) + len(t) - len(t.lstrip())])
            else: ws[-1][0] += t.strip()
        done = False
        for a, b in zip(ws, ws[1:]):
            if a[0][:1] == '<' or b[0][:1] == '<' or not re.fullmatch(r'[A-Za-zÀ-ÿœŒǽǼ]+', a[0]) or b[0][:1].isupper(): continue
            p, q = nz(a[0]), nz(re.sub(r'[^A-Za-zÀ-ÿœŒǽǼ].*$', '', b[0]))
            if q and len(p + q) > 4 and V[p + q] > 2 and (p not in V or q not in V) and '(::' not in body[a[1]:b[1]].split(')')[-1]:
                between = body[a[1]:b[2]]
                if re.search(r'\((?:::|:|;|,)\d?\)\s*$', between): continue   # (a bar stands between them)
                body = body[:b[1]] + body[b[2]:]; n += 1; done = True
                print(os.path.basename(f)[:-5], a[0], '+', b[0]); break
        if not done: break
    if head + body != s:
        nf += 1
        if '--write' in sys.argv: open(f, 'w', encoding='utf-8').write(head + body)
print(n, 'places in', nf, 'files')
