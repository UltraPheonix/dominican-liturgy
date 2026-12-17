# where each syllable begins: the reader's against GregoBase's, over the pieces that agree in the notes
import sys; sys.argv=['x','0']
exec(open('/tmp/omr36/bench.py').read().split("tot=ok=")[0])
import al62,itertools,random
HIT={}
def run(show=0):
    tot=ok=0; near=0; W=[]; np_=0; seen={18458,18459}
    for p in m:
        if p['incipit'].startswith('Gloria Patri (') or p['id'] in seen: continue
        seen.add(p['id']); g=clean(p['gabc']); A=seq(g); T=''.join(k for k,_ in A); text=re.sub(r'\([^)]*\)','',g); h=HIT.get(p['id']) or HIT.setdefault(p['id'],sorted([(q,t) for t in B for q in B[t].find(T,4)],key=lambda q:-q[0][0])); C=[]
        for q,t in h[:4]:
            r=build(B[t],text,q) if q[0]>.6 else {'err':1}
            if 'err' in r: continue
            R=seq(r['g']); s=difflib.SequenceMatcher(None,[x for _,N in A for x in N],[x for _,N in R for x in N],autojunk=False); C.append((sum(max(i2-i1,j2-j1) for o,i1,i2,j1,j2 in s.get_opcodes() if o!='equal'),r,R,s))
        if not C: continue
        e,r,R,s=min(C,key=lambda q:q[0])
        if e>12: continue
        np_+=1; mp={}
        for b in s.get_matching_blocks():
            for q in range(b.size): mp[b.a+q]=b.b+q
        # starts by letter offset of the vowel
        def starts(S):
            o=[];n=0;l=0
            for k,N in S:
                v=re.search('[aeiouy]',k); o.append((l+(v.start() if v else 0),n)); l+=len(k); n+=len(N)
            return o
        SA,SB=starts(A),starts(R); la=[x for x,_ in SA]; TB=''.join(k for k,_ in R); sm=difflib.SequenceMatcher(None,T,TB,autojunk=False); ml={}
        for b in sm.get_matching_blocks():
            for q in range(b.size): ml[b.a+q]=b.b+q
        db=dict(SB)
        for x,n in SA:
            if x in ml and ml[x] in db and n in mp:
                tot+=1; d=db[ml[x]]-mp[n]; ok+=d==0; 
                if d: W.append((p['id'],r['rows'][0][0],T[max(0,x-6):x]+'['+T[x:x+3]+']',d))
    return tot,ok,W,np_

t,o,W,n=run(); print(n,t,'%.2f'%(100*o/t)); best=o/t; P=al62.PA
G=dict(fl=[0,.3,.5,.7,1],bar=[0,.5,1,2],off=[-5,0,5,10,15,20,26],r=[.25,.4,.55,.8],l=[.4,.75,1.1],tight=[8,11,14,18],tc=[.28,.5,.8],wide=[0,.03,.05,.1],lead=[1,3,5],wb=[1,3,5])
for rnd in range(2):
    for k in G:
        for v in G[k]:
            a=P[k]
            if v==a: continue
            P[k]=v; t,o,W,n=run()
            if o/t>best+1e-5: best=o/t
            else: P[k]=a
    print('%.2f'%(100*best),P,flush=True)
t,o,W,n=run(); random.seed(2)
for w in random.sample(W,min(14,len(W))): print(*w)
