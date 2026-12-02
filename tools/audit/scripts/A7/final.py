#!/usr/bin/env python3
"""final.py: A7 entries whose 'new' is not what ends up in the simulated final state (superseded by a later file, or conflicting)."""
import json, os
ROOT = '/home/claude/dominican-liturgy'; ST = '/tmp/A7/state/'
import importlib.util
src = open(ROOT + '/tools/audit/apply_fixes.py').read()
g = {'__file__': ROOT + '/tools/audit/apply_fixes.py'}; exec(src.split('# Entries on the same path')[0], g)
canon = g['canon']
E = json.load(open(ROOT + '/tools/audit/fixes/A7.json'))
cache = {}
for n, e in enumerate(E):
    b = os.path.basename(e['file']).replace('.js', '.json')
    if b not in cache: cache[b] = json.load(open(ST + b))
    v = cache[b]
    try:
        for k in e['path']: v = v[k]
    except (KeyError, IndexError, TypeError): print(n, 'MISSING', e['path']); continue
    if canon(v) != canon(e['new']):
        print(n, e['path'], '\n   final:', str(v)[:150], '\n   A7new:', str(e['new'])[:150])
