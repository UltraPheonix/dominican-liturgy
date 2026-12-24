import sys; sys.path.insert(0,'/tmp/qc/lq'); from lay import *
from multiprocessing import Pool
def t(a):
    f,(v,i),dd=a; best=(0,None)
    for d in dd:
        j=i+d; M2=dict(M); vi=(v,j) if j<=421 else (2,j-421)
        if v==2 and j<1: vi=(1,j+421)
        M2[(9001,'')]=vi
        try: r=run(W+f,(9001,''),M2,4)
        except Exception: continue
        if r['q']>best[0]+.004: best=(r['q'],vi)
        if best[0]>=.985: break
    return f,best
if __name__=='__main__':
    LW=[(f,q) for f,q,o in A if not q or q<.9]; print(len(LW)); J=[(f,M.get(tuple(P[f])) or (2,100),sorted(range(-14,15),key=abs)) for f,_ in LW]
    with Pool(3) as po: R=po.map(t,J,chunksize=1)
    pickle.dump(R,open('lay2.pkl','wb'))
    for (f,q),(g,b) in zip(LW,R): print(f.split('/')[-1],P[f],M.get(tuple(P[f])),round(q or 0,2),'->',round(b[0],3),b[1])
