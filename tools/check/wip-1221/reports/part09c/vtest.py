import pickle,re
import pieces as P
from L import *
def vers(d,hs):
    D=day(d); out=set()
    for h in hs:
        ls=[x for x in hour(D,h).split('\n')] if isinstance(hour(D,h),str) else hour(D,h)
        for a,b in zip(ls,ls[1:]):
            ta,tb=re.sub('<[^>]+>|⟦[^⟧]*⟧','',a).strip(),re.sub('<[^>]+>|⟦[^⟧]*⟧','',b).strip()
            if ta.startswith('℣'): out.add((nn(ta),nn(tb)))
    return out
nn=P.nn
for i in sorted(P.K):
    ds=[d for d,t in P.T.items() if any(k in t for k in P.K[i].split('|')) and (i in (14,29,30,33,116,126) or 'octava' not in t.split('~')[0][:12])]
    ds=[d for d in ds if d>='2026-12-21'] or ds
    if i==84: ds=['2027-03-07']
    if not ds: continue
    d=ds[0]; p=str(datetime.date.fromisoformat(d)-datetime.timedelta(1))
    s=vers(d,HR)|(vers(p,('Vespera','Completorium')) if p>='2026-11-01' else set())
    for n,t in P.segs[i][2]:
        for m in re.finditer(r'(?:^|[ .])[VYFX℣]̄?\. ([A-ZÆŒ][^.℟]{8,110})\. [RKX℟]̄?\. ([A-ZÆ][^.]{6,110})\.',t):
            v,r=nn(m[1]),nn(m[2])
            if len(v)<9 or 'pag' in m[1]: continue
            if not any(a.startswith(v[:12]) and (b.startswith(r[:8])) for a,b in s):
                print(i,d,n,m[1][:60],'/',m[2][:45])
