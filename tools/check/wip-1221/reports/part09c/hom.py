import re; from L import *
import pieces as P
from hp import nn
def site(d):
    s=[re.sub('<[^>]+>|⟦[^⟧]*⟧','',x) for x in hour(day(d),'Matutinum').split('\n')]
    i=[k for k,x in enumerate(s) if x.startswith('In illo témpore')]
    return s[i[0]][16:150] if i else '-'
for i in sorted(P.K):
    ds=[d for d,t in P.T.items() if any(k in t for k in P.K[i].split('|')) and (i in (14,29,30,33,116,126) or 'octava' not in t.split('~')[0][:12])]
    ds=[d for d in ds if d>='2026-12-21'] or ds
    if i==84: ds=['2027-03-07']
    if not ds: continue
    b=[(n,re.sub(r'\s+',' ',t)[:130]) for n,t in P.segs[i][2] if re.search(r'Homilia|Homílía',t) and 'Domin' not in t[:60]]
    if not b: continue
    q=re.search(r'Evangelium (.*?)[\.,]',b[0][1]); w=nn(q[1])[:14] if q else ''
    x=site(ds[0]); ok= w and w in nn(x)
    if not ok: print(i,ds[0],day(ds[0])['t'][0][:28],'| BOOK',b[:2],'| SITE',x[:110])
