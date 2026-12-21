import re,sys,pickle; from L import *
import pieces as P
from hp import nn
def site(d):
    s=[re.sub('⟦[^⟧]*⟧','',x) for x in hour(day(d),'Prima').split('\n')]
    r=[re.sub('<[^>]+>','',x) for x in s]
    i=[k for k,x in enumerate(r) if re.match('In illo témpore|In princípio',x)]
    return ' || '.join((r[k-1][:30]+': '+r[k][:75]) for k in i[:1]) or next((x[:80] for x in r if 'præparatione' in x),'-')
if __name__=='__main__':
    D2I={}
    for i in sorted(P.K):
        ds=[d for d,t in P.T.items() if any(k in t for k in P.K[i].split('|')) and (i in (14,29,30,33,116,126) or 'octava' not in t.split('~')[0][:12])]
        ds=[d for d in ds if d>='2026-12-21'] or ds
        if i==84: ds=['2027-03-07']
        if not ds: continue
        S=P.segs[i][2]; g=None
        for k,(n,t) in enumerate(S):
            if 'PRETIOSA' in t.upper():
                for m,u in S[k:k+6]:
                    if re.search(r'illo témpore|Evang[eé]lium',u) and len(u)>30: g=(n,re.sub(r'\s+',' ',u)[:95]); break
        a=site(ds[0])
        ok = g and nn(re.sub(r'^.*?témpore\W*','',g[1]))[:28] in nn(re.sub(r'^.*?témpore\W*','',a.split(': ',1)[-1]))
        print('OK ' if ok else '?? ',i,ds[0],day(ds[0])['t'][0][:26],'| BOOK',g,'| SITE',a)
