"""plant.py: mistakes put into copies on purpose: how many does the reader find?"""
from cf50 import *; import random, tempfile
T=pickle.load(open('tp50.pkl','rb')); M=pagemap(); P=json.load(open('g50_pages.json')); random.seed(24)
fs=[f for f in P if tuple(P[f]) in M and f not in OV]; fs=random.sample(fs,120); c=collections.Counter(); miss=[]
def one(f):
    out=[]; r=best(f,M,P); used=[i for i,x in enumerate(r['R']) if x is not None]; N=[t for t in r['T'] if t[0]=='n']; h,sep,b=open(W+f,encoding='utf-8').read().partition('%%'); D=r['D']
    base=sum(x is None for x in r['R'])
    # three wrong notes, one note left out, one note too many
    G=list(r['G'])
    for kind in ('wrong','wrong','wrong','left out','too many'):
        i=random.choice([u for u in used if 3<u<len(G)-4]); H=list(G)
        if kind=='wrong': H[i]=max(1,min(12,H[i]+random.choice([-2,-1,1,2]))); 
        elif kind=='left out': del H[i]
        else: H.insert(i,H[i]+random.choice([-1,1]))
        R,q=align(H,D); un=sum(x is None for x in R)
        lo=min(x for x in R if x is not None); hi=max(x for x in R if x is not None); us={x for x in R if x is not None}
        ex=lambda us,lo,hi: sum(1 for j in range(lo,hi) if j not in us and D[j][3]>.5)
        us0={x for x in r['R'] if x is not None}; e0=ex(us0,min(us0),max(us0)); found= un>base if kind!='left out' else ex(us,lo,hi)>e0
        out.append((kind,bool(found),f,i))
    # a sign of the file taken away: does the page still give the B's their right sound?
    o0,pic,bad,exx=decide(r,T); S=[t for t in r['T'] if t[0]=='s' and t[2] in 'xy']
    if S:
        t=random.choice(S); b2=b[:t[3]]+b[t[3]+2:]; tmp=W+f+'.plant'; open(tmp,'w',encoding='utf-8').write(h+sep+b2)
        P2=dict(P); P2[f+'.plant']=P[f]
        try:
            r2=best(f+'.plant',M,P2); o2,_,_,_=decide(r2,T); out.append(('sign taken away',[a[3] for a in o2]==[a[3] for a in o0],f,t[3]))
        finally: os.remove(tmp)
    return out
from multiprocessing import Pool
with Pool(4) as p: Rz=[x for y in p.map(one,fs) for x in y]
for k,ok,f,i in Rz: c[(k,ok)]+=1; miss+= [] if ok else [(k,f,i)]
print(sorted(c.items())); print(miss[:14])
