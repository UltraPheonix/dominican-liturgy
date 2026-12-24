import sys; sys.path.insert(0,'/tmp/qc/abl'); import t27; from t27 import *; from al50 import *; import al50
from multiprocessing import Pool
F=sorted(glob.glob('/tmp/wt-push2/gabc/op-abl-*.gabc')); PG={}
for f in F:
    m=re.search(r'^book:.*p\. (\d+)(?:-(\d+))?',open(f,encoding='utf-8').read(),re.M); PG[f]=(int(m[1]),int(m[2] or m[1]))
def solid(im,x,k):
    y=int(230-20*(k-3)); x=int(x); c=im[max(0,y-13):y+14,max(0,x-13):x+14]<150
    return c.shape==(27,27) and c[3:24,4:23].mean()>=.7
def one(f):
    a,b=PG[f]; r=run(f,('p',a),{('p',a):(1,a)},span=b-a+1); D=r['D']; T=[t for t in r['T'] if t[0]=='n']; R=r['R']; used=[x for x in R if x is not None]; us=set(used); lo,hi=min(us),max(us); out=[]
    for i,x in enumerate(R):
        if x is None:
            n=next((D[R[j]] for j in list(range(i-1,-1,-1))+list(range(i,len(R))) if R[j] is not None)); out.append(('ours',i,n[0],n[1],T[i][1]))
    for j in range(lo+1,hi):
        if j in us or D[j][3]<.1: continue
        n,x,k,_=D[j]
        if not solid(r['S'][n][2]['img'],x,k): continue
        if any(D[u][0]==n and D[u][2]==k and abs(D[u][1]-x)<16 for u in range(max(0,j-6),min(len(D),j+7)) if u in us): continue
        out.append(('page',max(u for u in range(len(R)) if R[u] is not None and R[u]<j),n,x,k))
    return f,r,out
if __name__=='__main__':
    with Pool(4) as po: po.starmap(page,[(1,p) for p in range(83,112)]); A=po.map(one,F)
    pickle.dump([(f,{k:r[k] for k in ('T','G','D','R','q','b')},o) for f,r,o in A],open('/tmp/qc/abl/a.pkl','wb'))
    for f,r,o in A: print(os.path.basename(f)[7:-5],len(r['G']),'%.3f'%r['q'],len(o),[(x[0][0],chr(97+x[4])) for x in o][:10])
