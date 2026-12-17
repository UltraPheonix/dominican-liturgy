import sys,json,re; sys.path.insert(0,'/tmp/omr36')
from al62 import *
B={1:Book(1),2:Book(2)}; m=json.load(open('/tmp/wt-push2/tools/omr/jandel_gb.json'))
def clean(g):
    g=json.loads(g) if g.startswith('"') else g; g=g if isinstance(g,str) else g[0][1]; g=g.split('%%')[-1]; g=re.sub(r'\\[a-z]+cross','',g); g=re.sub(r'<sp>[^<]*</sp>\.?|<i>[^<]*</i>\.?|<[^>]*>','',g); return g
def seq(g):
    """[(letters, notes)]"""
    o=[]; cl=None
    for t,n in re.findall(r'([^()]*)\(([^()]*)\)',g):
        if re.match(r'^[cf]b?\d$',n.strip()): cl=n.strip(); continue
        if re.match(r'^[:;,`\'zZ0-9 ]*$',n): continue
        k=nfd(t); q=re.sub(r'[a-m]x|[a-m]y|[a-m]#','',n); q=re.sub(r'[^a-mA-M]','',re.sub(r'\[[^\]]*\]','',q)).lower(); off=(int(cl[-1])-4)*-2 if cl and cl[0]=='c' else ((int(cl[-1])-4)*-2 if cl else 0)
        N=[(ord(c)-97)+off-(0 if not cl or cl[0]=='c' else -100) for c in q]
        if not N: continue
        if k or not o: o.append([k,N])
        else: o[-1][1]+=N
    return o
tot=ok=sy=sok=0; bad=[]; ex=0
for p in [x for x in m if not x['incipit'].startswith('Gloria Patri (')]:
    g=clean(p['gabc']); A=seq(g); T=''.join(k for k,_ in A); text=re.sub(r'\([^)]*\)','',g); 
    h=[(q,t) for t in B for q in B[t].find(T,4)]; h.sort(key=lambda q:-q[0][0])
    if not h or h[0][0][0]<.7: bad.append((p['id'],p['incipit'],'not found',h and h[0][0][0])); continue
    best=None
    for q,t in h[:4]:
        if q[0]<h[0][0][0]-.12: continue
        r=build(B[t],text,q)
        if 'err' in r: best=best or (r,t,q); continue
        R=seq(r['g']); a=[n for _,N in A for n in N]; b=[n for _,N in R for n in N]; s=difflib.SequenceMatcher(None,a,b,autojunk=False); e=sum(max(i2-i1,j2-j1) for o,i1,i2,j1,j2 in s.get_opcodes() if o!='equal')
        if best is None or 'err' in best[0] or e<best[0]['e']: r['e']=e; r['n']=len(a); r['R']=R; best=(r,t,q)
    r=best[0]
    if 'err' in r: bad.append((p['id'],p['incipit'],r['err'])); continue
    tot+=r['n']; ok+=r['n']-min(r['e'],r['n']); ex+=r['e']==0
    sa=difflib.SequenceMatcher(None,[(k,tuple(n)) for k,n in A],[(k,tuple(n)) for k,n in r['R']],autojunk=False); sy+=len(A); sok+=sum(x.size for x in sa.get_matching_blocks())
    if r['e']>0: bad.append((p['id'],p['incipit'],'%d of %d'%(r['e'],r['n']),r['rows'][0][0],r['warn'][:4]))
print('pieces',len(m),'exact',ex,'notes %.2f%% of %d'%(100*ok/tot,tot),'syllables with exactly the same notes %.1f%% of %d'%(100*sok/sy,sy))
for b in bad[:int(sys.argv[1]) if len(sys.argv)>1 else 30]: print(*b)
if len(sys.argv)>2:
    print('--- differences'); n=0; seen=set()
    for p in m:
        if p['incipit'].startswith('Gloria Patri ('): continue
        g=clean(p['gabc']); A=seq(g); T=''.join(k for k,_ in A); text=re.sub(r'\([^)]*\)','',g); h=[(q,t) for t in B for q in B[t].find(T,4)]; h.sort(key=lambda q:-q[0][0])
        if not h or h[0][0][0]<.7 or p['id'] in seen: continue
        seen.add(p['id'])
        C=[]
        for q,t in h[:4]:
            r=build(B[t],text,q)
            if 'err' in r: continue
            R=seq(r['g']); s=difflib.SequenceMatcher(None,[x for _,N in A for x in N],[x for _,N in R for x in N],autojunk=False); C.append((sum(max(i2-i1,j2-j1) for o,i1,i2,j1,j2 in s.get_opcodes() if o!='equal'),r,R,s))
        if not C: continue
        e,r,R,s=min(C,key=lambda q:q[0])
        if not 0<e<12: continue
        wa=[k for k,N in A for _ in N]; a=[x for _,N in A for x in N]; b=[x for _,N in R for x in N]; wb=[k for k,N in R for _ in N]
        for o,i1,i2,j1,j2 in s.get_opcodes():
            if o!='equal': n+=1; print(p['id'],p['incipit'][:18],r['rows'][0][0],'book/GB',a[max(0,i1-3):i1],a[i1:i2],'| read',b[j1:j2],b[j2:j2+3],'syl',wa[min(i1,len(wa)-1)],wb[min(j1,len(wb)-1)])
        if n>int(sys.argv[2]): break
