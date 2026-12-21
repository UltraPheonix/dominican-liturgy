import re,os,datetime
from hom import na,MO,seq
P=re.compile(r'\[(?:Text|Sect|Titl|List)\]\s*(?:#+\s*)?(?:Die|DIE)\s+(\d+)\s+(\w+)')
cur=None; ev=[]
for n,t in seq:
    if not 1035<=n<=1905: continue
    pg=re.search(r'\[Page\] (?:Die )?(\d+) (\w+)\. —',t)
    pos=0; marks=[(m.start(),(MO.get(na(m.group(2)).strip()),int(m.group(1)))) for m in P.finditer(t)]
    for m in re.finditer(r'V\. (Or(?:a|áte) pro nobis [^.]*)\.',t):
        c=cur
        for s,k in marks:
            if s<m.start() and k[0]: c=k
        ev.append((n,c,m.group(1).replace('\n',' '),t[max(0,m.start()-90):m.start()].replace('\n',' ')))
    for s,k in marks:
        if k[0]: cur=k
def norm(s): return re.sub(r'\s+',' ',na(s).replace('j','i')).strip()
for n,c,v,ctx in ev:
    print(n,c,v,'||',ctx[-90:])
