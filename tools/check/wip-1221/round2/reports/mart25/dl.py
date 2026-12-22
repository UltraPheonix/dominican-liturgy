from sheets import *
import sys,pickle
SITEF=json.load(open(SITE)); 
import wit,cls,cmp,flags as fg
P=load(); D=dots(P); print(len(P),'pages',[k for k in D if k not in T])
def sel(ks,skipv=True):
    out=[]; global done; done=[]
    for k in ks:
        if k not in D or any((n,s_) not in P for n,s_ in T[k]['pages'] if n<186): continue
        done.append(k)
        for f in flags(k,D):
            if skipv and 'd' not in f and 'p' not in f: continue
            out.append(f)
    return out
if __name__=='__main__':
    ALLK=sorted(T,key=lambda k:(k<'12-23',k)); a,b,pre=sys.argv[1:4]
    ks=ALLK[ALLK.index(a):ALLK.index(b)+1]; F=sel(ks); par=[f for f in F if f.get('p')]; F=[f for f in F if not f.get('p')]
    lng=[f for f in F if len(f['a'].split())>2 or len((f.get('d') or '').split())>2]
    F=[f for f in F if f not in lng]
    for f in par: print('P',f['k'],f['p'],'::',f['ctx'])
    for f in lng: print('L',f['k'],repr(f['a'][:150]),'=>',(f.get('d') or '')[:200],'| ctx',f['ctx'][:70])
    for i,f in enumerate(F):
        if not f['a'] or f['w'] is None: print(i,f['k'],f['a'],'+',f.get('d'),'|',f['ctx'])
    print(len(F),make(F,pre),'done',done[0],done[-1],len(done))
