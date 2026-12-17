#!/usr/bin/env python3
"""The gaps of the 1909 Office ("in præparatione") as a work list: python3 tools/b09/gaps09.py -> tools/b09/gaps1909.json
[{date, day, hour, row, line, what, heading, before, after}]: row and line count from 0 in data/office1909/YYYY/MM-DD.json h[hour]."""
import collections, glob, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); base = R + '/data/office1909'; C = json.load(open(base + '/common.json', encoding='utf-8')); O = []
pl = lambda s: re.sub(r'<[^>]+>|⟦\w*⟧', '', s).strip()
for f in sorted(glob.glob(base + '/20??/*.json')):
    J = json.load(open(f, encoding='utf-8')); b = J.get('b') or {}
    for h, rows in J['h'].items():
        L = [(i, j, l) for i, r in enumerate(rows) for j, l in enumerate((b.get(r[0]) or C.get(r[0], '')).split('\n'))]; head = ''
        for n, (i, j, l) in enumerate(L):
            if l.startswith('<h>'): head = pl(l)
            if 'præparatione' in l: O.append({'date': f[-15:-5].replace('/', '-'), 'day': J['t'][0], 'hour': h, 'row': i, 'line': j, 'what': pl(l), 'heading': head, 'before': pl(L[n - 1][2])[:80] if n else '', 'after': pl(L[n + 1][2])[:80] if n + 1 < len(L) else ''})
json.dump(O, open(R + '/tools/b09/gaps1909.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(O), 'gaps on', len({x['date'] for x in O}), 'days;', len({(x['day'], x['hour'], x['row'], x['what']) for x in O}), 'different'); print(collections.Counter(x['what'].split(' (')[0][:40] for x in O).most_common(12))
