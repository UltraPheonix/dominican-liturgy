"""cells(o,d,h[,W]) -> list of [la,en] of an Hour in a worktree"""
import json
C={}
def cells(o,d,h='Prima',W='/tmp/wt-a'):
    B={'1954':'office','1909':'office1909'}[o]
    if (W,o) not in C: C[W,o]=json.load(open('%s/data/%s/common.json'%(W,B)))
    D=json.load(open('%s/data/%s/%s/%s.json'%(W,B,d[:4],d[5:]))); b=D.get('b') or {}; g=lambda i:b.get(i) or C[W,o].get(i) or ''
    return [[g(r[0]),g(r[1]) if len(r)>1 else ''] for r in D['h'][h] if r]
