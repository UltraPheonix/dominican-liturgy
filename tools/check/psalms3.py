#!/usr/bin/env python3
"""psalms3.py: every verse of the Psalter in one of the three Offices stands in the others too (26 Dec 2026: the last verse of Psalm 148 had been
missing from the 1954 Office since 16 December; no other check had seen it).  0 problems expected."""
import collections, glob, json, os, re, unicodedata
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..') + '/'
fold = lambda t: re.sub('[^a-z]', '', unicodedata.normalize('NFD', t.lower().replace('j', 'i').replace('ǽ', 'ae').replace('æ', 'ae').replace('œ', 'oe').replace('y', 'i')))
def load(b):
    V = collections.defaultdict(list)                  # psalm (or chapter of a canticle): its pieces, each a list of (verse, text)
    for f in glob.glob(W + 'data/%s/psalter/*.json' % b):
        J = json.load(open(f, encoding='utf-8'))
        for v in (J.values() if isinstance(J, dict) else ()):
            if not isinstance(v, str) or not re.search('[áéíóúǽ]', v[:500]): continue
            L = [re.match(r'<n>(\d+):(\d+)\w?</n>\s*(.*)', l) for l in v.split('\n')]; L = [m for m in L if m]
            if L: V[int(L[0][1])].append([(int(m[2]), m[3]) for m in L])
    return V
# the Breviary of 1909 has the Canticle of the three children without these verses; at Epiphany verse 6 of Psalm 94 is the antiphon itself
KNOWN = {('office1909', 3, 53), ('office1909', 3, 55), ('office1909', 3, 56), ('office1962', 94, 6)}
O = {b: load(b) for b in ('office', 'office1909', 'office1962')}; bad = 0
for x in O:
    T = {p: '|'.join(fold(t) for L in S for _, t in L) for p, S in O[x].items()}
    for y in O:
        for p, S in O[y].items():
            if p not in T or y == x: continue
            for L in S:
                miss = []
                for n, t in L:
                    ws = [fold(w) for w in t.split() if len(fold(w)) > 3]
                    if ws and sum(w in T[p] for w in ws) <= .6 * len(ws): miss.append((n, t))
                if len(miss) > .5 * len(L): continue      # (another text with the same number: a canticle by its chapter, the psalm of the invitatory)
                for n, t in miss:
                    if (x, p, n) in KNOWN: continue
                    bad += 1; print(x, 'lacks', '%d:%d' % (p, n), t[:90])
print('problems', bad)
