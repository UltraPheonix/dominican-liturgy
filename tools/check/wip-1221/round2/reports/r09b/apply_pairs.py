#!/usr/bin/env python3
"""r09b's words put into a set of 1909 day files, line by line (after a merge with another fixer's days). A line that is already right, or
that is not there, is left alone; a second run changes nothing.   python3 apply_pairs.py DATA_DIR [--write]      DATA_DIR = .../data/office1909
line_pairs.json: "la" = [old Latin line, new Latin line]; "en" = [new Latin line, new English line] (only where the English had to change)."""
import glob, hashlib, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); J = json.load(open(H + '/line_pairs.json', encoding='utf-8')); LA = dict(map(tuple, J['la'])); EN = dict(map(tuple, J['en'])); D = sys.argv[1]; W = '--write' in sys.argv
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]; C = json.load(open(D + '/common.json', encoding='utf-8')); n = m = days = 0
# SHROUD: the invitatory of the Holy Shroud stood whole seven times (no space after the star): whole and half in turn
INV = '<r>Ant.</r> Christum Dóminum, qui Passiónis suæ memóriam in sacra Síndone rénovat, * Veníte adorémus.'
def shroud(A, E):
    A = [INV if l == INV.replace('* V', '*V') else l for l in A]; k = [i for i, l in enumerate(A) if l == INV]
    if len(k) == 7 and len(E) == len(A):
        for i in k[1:6:2]: A[i], E[i] = '<r>Ant.</r> Veníte adorémus.', '<r>Ant.</r> O come, let us adore Him.'
    return A, E
for f in sorted(glob.glob(D + '/20??/*.json')):
    d = json.load(open(f, encoding='utf-8')); B = d.setdefault('b', {}); ch = False
    for rows in d['h'].values():
        for r in rows:
            if not r or not r[0]: continue
            t = B.get(r[0]) or C.get(r[0], ''); A = t.split('\n'); G = [LA.get(l, l) for l in A]; same = len(r) > 1 and r[1] == r[0]
            e = (B.get(r[1]) or C.get(r[1], '')) if len(r) > 1 and r[1] else None
            if G != A: n += sum(x != y for x, y in zip(A, G)); r[0] = hid('\n'.join(G)); B[r[0]] = '\n'.join(G); ch = True; r[1:2] = [r[0]] if same else r[1:2]
            if e is not None and not same:
                E = e.split('\n'); G2, E2 = shroud(list(G), list(E))
                if G2 != G: n += sum(x != y for x, y in zip(G, G2)); m += 3; G = G2; E = E2; e = '\n'.join(E); r[0] = hid('\n'.join(G)); B[r[0]] = '\n'.join(G); r[1] = hid('en' + e); B[r[1]] = e; ch = True
                if len(E) == len(G):
                    K = [EN.get(a, x) for a, x in zip(G, E)]
                    if K != E: m += sum(x != y for x, y in zip(E, K)); r[1] = hid('en' + '\n'.join(K)); B[r[1]] = '\n'.join(K); ch = True
    if ch:
        days += 1; use = {k for rows in d['h'].values() for r in rows for k in r if k}; d['b'] = {k: v for k, v in B.items() if k in use}
        if W: json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('%d Latin lines, %d English lines, %d days%s' % (n, m, days, '' if W else ' (not written)'))
