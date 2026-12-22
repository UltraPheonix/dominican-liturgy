#!/usr/bin/env python3
"""python3 proof.py BASE TREE [OUT]: every line of both Offices that differs between BASE (a folder, or a commit of TREE) and TREE, with how often it stands in the days.
Read as the site reads it: day, Hour, row, line (Latin and English apart), and the psalter files apart. ENGLISH lines and moved rows are listed first."""
import collections, glob, json, os, re, subprocess, sys, tempfile
base, tree = sys.argv[1], os.path.abspath(sys.argv[2]); out = open(sys.argv[3], 'w', encoding='utf-8') if len(sys.argv) > 3 else sys.stdout
if not os.path.isdir(base):
    t = tempfile.mkdtemp(); p = subprocess.Popen(['git', '-C', tree, 'archive', base, 'data/office', 'data/office1909'], stdout=subprocess.PIPE); subprocess.run(['tar', 'x', '-C', t], stdin=p.stdout, check=True); base = t
J = lambda f: json.load(open(f, encoding='utf-8')); say = lambda *a: print(*a, file=out); tot = {}; other = []
def lines(a, b): return a.split('\n'), b.split('\n')
for ed, name in (('office1909', '1909'), ('office', '1954')):
    LA, EN, LD, days = collections.Counter(), collections.Counter(), collections.defaultdict(set), set()
    CA, CB = (J('%s/data/%s/common.json' % (r, ed)) for r in (base, tree))
    fa, fb = ({f[len(r):] for f in glob.glob('%s/data/%s/20??/*.json' % (r, ed))} for r in (base, tree))
    if fa != fb: other.append('%s: days added or gone: %s' % (name, sorted(fa ^ fb)))
    for f in sorted(fa & fb):
        a, b = J(base + f), J(tree + f)
        if {k: v for k, v in a.items() if k not in 'hbk'} != {k: v for k, v in b.items() if k not in 'hbk'}: other.append(f + ': title or another field')
        if list(a['h']) != list(b['h']): other.append(f + ': Hours'); continue
        ta, tb = ((lambda i, B=d.get('b') or {}, C=C: B.get(i) if i in B else C.get(i, '?' + str(i))) for d, C in ((a, CA), (b, CB)))
        for h in a['h']:
            ra, rb = a['h'][h], b['h'][h]
            if len(ra) != len(rb) or any(len(x) != len(y) for x, y in zip(ra, rb)): other.append('%s %s: rows' % (f, h)); continue
            for x, y in zip(ra, rb):
                for n, (i, j) in enumerate(zip(x, y)):
                    p, q = ta(i) if i else '', tb(j) if j else ''
                    if q.startswith('?'): other.append('%s %s: text %s is missing' % (f, h, j))
                    if p == q: continue
                    P, Q = lines(p, q)
                    if len(P) != len(Q): other.append('%s %s: number of lines' % (f, h)); continue
                    for u, v in zip(P, Q):
                        if u != v: (EN if n else LA)[(u, v)] += 1; LD[(u, v)].add(f); days.add(f)
    PA, PB = ({k: v for g in glob.glob('%s/data/%s/psalter/[0-9][0-9].json' % (r, ed)) for k, v in J(g).items()} for r in (base, tree))
    if set(PA) != set(PB): other.append('%s psalter: texts added or gone: %s' % (name, sorted(set(PA) ^ set(PB))))
    la, en = [], []
    for k in sorted(set(PA) & set(PB)):
        if PA[k] == PB[k]: continue
        P, Q = lines(PA[k], PB[k])
        if len(P) != len(Q): other.append('%s psalter %s: number of lines' % (name, k)); continue
        E = '.E' in k if name == '1909' else len(re.findall(r'\b(the|and|of|thy|thee|shall|unto|his|my)\b', PA[k])) > 3
        for u, v in zip(P, Q):
            if u != v: (en if E else la).append((k, u, v))
    say('======== %s Office' % name); say('ENGLISH lines changed: in the days %d (%d places), in the psalter %d' % (len(EN), sum(EN.values()), len(en)))
    for (u, v), c in EN.items(): say('  EN %d x\n    - %s\n    + %s' % (c, u, v))
    for k, u, v in en: say('  EN %s\n    - %s\n    + %s' % (k, u, v))
    say('LATIN lines changed in the texts of the days: %d different lines, %d places, %d days' % (len(LA), sum(LA.values()), len(days)))
    for (u, v), c in LA.most_common(): say('  %d x, %d days\n    - %s\n    + %s' % (c, len(LD[(u, v)]), u, v))
    say('LATIN lines changed in the psalter: %d in %d texts' % (len(la), len({k for k, _, _ in la})))
    for k, u, v in la: say('  %s\n    - %s\n    + %s' % (k, u, v))
    say('')
    print('%s: English %d (days) + %d (psalter); Latin %d different lines in the days (%d places, %d days), %d in the psalter' % (name, len(EN), len(en), len(LA), sum(LA.values()), len(days), len(la)))
say('ANYTHING ELSE that differs (rows, Hours, titles, missing texts): %s' % (other or 'nothing')); print('anything else:', other or 'nothing')
