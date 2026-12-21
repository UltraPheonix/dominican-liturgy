import json,glob,hashlib,re,sys
sys.path.insert(0,'/tmp/wt-f54/tools/office/b24'); import finish24 as F
hid=lambda s: hashlib.sha1(s.encode()).hexdigest()[:10]; W='/tmp/wt-f54/data/office/'
C=json.load(open(W+'common.json')); A1=[]; A2=[]
for f in sorted(glob.glob(W+'20??/*.json')):
    x=f[-15:-5].replace('/','-'); d=json.load(open(f)); ch=0
    if not d.get('fin'): continue
    B,K=d['b'],d['k']; g=lambda t:B.get(t) or C.get(t)
    def pair(r): 
        a,e=g(r[0]).split('\n'),g(r[1]).split('\n'); assert len(a)==len(e),(x,a[:2]); return list(zip(a,e))
    def put(r,L,k):
        a='\n'.join(p[0] for p in L); e='\n'.join(p[1] for p in L); i=hid(a); j=hid('en'+e); B[i]=a; B[j]=e; K[i]=k; return [i,j]+r[2:]
    for h,rs in d['h'].items():
        for n,r in enumerate(rs):
            if 'Dan. 3, 57-88 et 56' in (g(r[0]) or ''):
                L=pair(r); N=F.no_gloria(L)
                if N!=L:
                    assert len(L)-len(N)==2 and any('non dicitur Glória' in p[0] for p in N),x
                    rs[n]=put(r,N,K.get(r[0])); A1.append((x,h)); ch=1
    P=d['h'].get('Prima',[])
    for n in range(len(P)-1):
        if not (g(P[n+1][0]) or '').startswith('<h>Lectio de Regula</h>'): continue
        rb=F.rule_blessing(pair(P[n]))
        if rb:
            nx=pair(P[n+1]); L=[nx[0]]+rb+nx[1:]
            P[n+1]=put(P[n+1],L,'; '.join(q for q in (K.get(P[n+1][0]),K.get(P[n][0]),F.RULE_CITE) if isinstance(q,str))); del P[n]; A2.append(x); ch=1; break
    if ch:
        use={t for rs in d['h'].values() for r in rs for t in r[:2]}
        for X in ('b','k'): d[X]={k:v for k,v in d[X].items() if k in use}
        json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
json.dump([A1,A2],open('/tmp/f54/p2.json','w')); print(len(A1),{h for _,h in A1},len(A2))
