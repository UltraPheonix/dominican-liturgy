from g import *
import datetime as dt
def orat(r,d,h):
    for L in H(r,d).get(h,[]):
        t=plain(L[0]) if L else ''
        if t.startswith(('Oratio','Preces')):
            for x in L[1:]:
                p=plain(x)
                if '<' in x[:4] or not p or p.startswith(('Orémus','Per ','Qui ','⟦')) or '<n>' in x: continue
                return p[:55]
    return '-'
def ant(r,d,h,head):
    for L in H(r,d).get(h,[]):
        if L and plain(L[0]).startswith(head):
            for x in L:
                if plain(x).startswith('Ant'): return plain(x)[5:45]
    return '-'
def strophe(r,d,h):
    for L in H(r,d).get(h,[]):
        P=[plain(x) for x in L]
        if 'Hymnus' in P[:1] or (P and P[0].startswith('Hymnus')):
            b=[p for p in P[1:] if p and '⟨' not in p and not p.startswith(('Amen','℣','℟','Ad ','Hic','Ista'))]
            return b[-1][:40] if b else '-'
    return '-'
