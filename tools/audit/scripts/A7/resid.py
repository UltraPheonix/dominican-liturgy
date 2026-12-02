#!/usr/bin/env python3
"""resid.py N [N...]: for Commune reading N, the distinct Latin / English variants among its copies (current state),
each raw-diffed (case, accents, marks kept) against the most common variant; plus a case-kept diff of that variant vs the text layer."""
import sys, json, collections, re, difflib
from lib import *
from cc import rdiff
from tl import diff
C = json.load(open('/tmp/A7/comm_readings.json')); CL = json.load(open('/tmp/A7/clusters.json')); r = R()
for n in [int(x) for x in sys.argv[1:]]:
    print('########', n, C[n]['page'], C[n]['head'][:60])
    for fld in ('la', 'en', 'ref', 'en_src'):
        var = collections.defaultdict(list)
        for x in CL:
            if x['c'] == n: var[str(r[x['key']][x['i']].get(fld))].append(f"{x['key']}/{x['i']}")
        vs = sorted(var.items(), key=lambda t: -len(t[1]))
        base = vs[0][0]
        print(f' [{fld}] {len(vs)} variants; base used by {len(vs[0][1])}: {" ".join(vs[0][1])}')
        if fld in ('ref', 'en_src'):
            for v, ks in vs[1:]: print(f'     {v!r}: {" ".join(ks)}')
            continue
        if fld == 'la':
            for l in diff(base, C[n]['la']): print('     TL', l)
        for v, ks in vs[1:]:
            print(f'   -- {" ".join(ks)}')
            for l in rdiff(base, v)[:12]: print('       ', l)
