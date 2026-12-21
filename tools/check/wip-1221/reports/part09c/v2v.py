import pickle,re
import pieces as P
from L import *
from com import part
for i in sorted(P.K):
    ds=[d for d,t in P.T.items() if any(k in t for k in P.K[i].split('|')) and (i in (14,29,30,33,116,126) or 'octava' not in t.split('~')[0][:12])]
    ds=[d for d in ds if d>='2026-12-21'] or ds
    if i==84: ds=['2027-03-07']
    if not ds: continue
    d=ds[0]
    if 'otum' not in day(d)['t'][0] and 'olemn' not in day(d)['t'][0]: continue
    S=P.segs[i][2]; on=False; first=None; txt2=[]
    vs=[]
    for n,t in S:
        if re.search(r'II\. VESPER',t): on=True; continue
        if re.search(r'^PER OCT|OCTAVAM',t): on=False
        for m in re.finditer(r'(?:^|[ .])[VYFX℣]̄?\. ([A-ZÆŒ][^.℟]{8,70})',t):
            if first is None: first=m[1]
        if on: txt2+=re.findall(r'(?:Capitulum|Hymnus|[VYFX]\.) [A-ZÆe][^.]{3,60}\.',t)
    p=part(day(d),'Vespera')
    print(d,day(d)['t'][0][:34],'| site ℣:',(p or ('','',''))[2][:40],'| I V book:',(first or '')[:40],'| II V book:',' / '.join(x[:50] for x in txt2[:4]))
