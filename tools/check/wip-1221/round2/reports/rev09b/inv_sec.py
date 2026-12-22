import re,json,glob,sys,datetime
from corp import lj,norm
from s import Day
M={'JANUARII':1,'FEBRUARII':2,'MARTII':3,'APRILIS':4,'MAII':5,'JUNII':6,'JULII':7}
def rom(x):
    v={'I':1,'V':5,'X':10,'L':50}; x=x.upper().replace('J','I'); t=0
    for a,b in zip(x,x[1:]+'I'): t+= -v[a] if v[a]<v[b] else v[a]
    return t
S={}
for vol,a,b in(('1',890,1300),('2',476,650)):
    cur=None
    for n in range(a,b+1):
        for x in lj('/tmp/w09/breviarium_1909_v%s/p%04d.json'%(vol,n)):
            if x.get('category') in('Page-header','Page-footer'): continue
            t=(x.get('text') or '').replace('-\n','').replace('\n',' ').strip()
            m=re.search(r'DIE ([IVXLJivxlj]+)\.? (%s)'%'|'.join(M),t)
            if m and len(t)<140: cur=(vol,M[m.group(2)],rom(m.group(1))); S.setdefault(cur,[])
            if cur: S[cur].append((n,t))
json.dump({'%s-%02d-%02d'%k:v for k,v in S.items()},open('/tmp/claude-0/s/397270239298/scratchpad/sections.json','w'),ensure_ascii=False)
print({k:len(v) for k,v in list(S.items())[:5]}, len(S)); print(sorted('%s-%02d-%02d'%k for k in S if k[1] in(4,5,6)))
