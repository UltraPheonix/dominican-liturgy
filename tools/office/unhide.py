#!/usr/bin/env python3
"""Psalm verses that a rubric's mark had hidden: python3 tools/office/unhide.py 1954|1909   (in after.sh; a second run changes nothing)
A verse written out in the day begins with its number, "<n>88:2</n> Misericórdias Dómini ...", and was taken for a rubric: with ⟦f⟧ before it it was shown only with Full rubrics.  Found
25 Dec 2026: Ps. 88 at Matins of Christ the King (31 Oct 2027, 1954) and Ps. 69 of the Litany after Compline in choir (1909, seven days).  Also the stray line "IN NOCTURNO" inside a lesson
(Vigil of St Andrew, 29 Nov 2027)."""
import glob, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); W = R + ('/data/office/' if sys.argv[1] == '1954' else '/data/office1909/')
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]; C = json.load(open(W + 'common.json', encoding='utf-8')); CB = C.get('b', C); n = days = 0
VERSE = re.compile(r'^⟦(c?)f⟧(?=<n>\d+:\d+)')
def fix(t):
    """the text, and how many lines changed"""
    k = 0; L = []
    for l in t.split('\n'):
        if l == '<r>IN NOCTURNO</r>': k += 1; continue
        if l in ('<h>Canticum Te Deum</h>', '<h>Canticle Te Deum</h>'): l = '<h>Te Deum</h>'; k += 1        # one heading for it on every day
        m = VERSE.match(l)
        if m: l = ('⟦c⟧' if m.group(1) else '') + l[m.end():]; k += 1
        L.append(l)
    return '\n'.join(L), k
for f in sorted(glob.glob(W + '20??/*.json')):
    D = json.load(open(f, encoding='utf-8')); B = D['b']; ch = 0
    for h, rows in D['h'].items():
        for r in rows:
            for z in range(len(r)):
                t = B.get(r[z]) or CB.get(r[z]) if r[z] else None
                if not t: continue
                u, k = fix(t)
                if k:
                    if z and not ch: raise SystemExit('only the English changes: ' + f)
                    i = hid(('en' if z else '') + u); B[i] = u; r[z] = i; ch = 1; n += k
    if ch: json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); days += 1
print('unhide %s: %d lines on %d days' % (sys.argv[1], n, days))
