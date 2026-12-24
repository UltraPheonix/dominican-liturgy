import sys; sys.path.insert(0,'/tmp/qc/abl'); import run as RR; from run import *
"""the nine responsories against their other printing, at Matins of Holy Thursday"""
P=json.loads(sys.argv[1]); 
with Pool(4) as po: po.starmap(page,[(1,p) for p in sorted({q for a,b in P.values() for q in range(a,b+1)})])
out=[]
for i,(a,b) in sorted(P.items()):
    f='/tmp/wt-push2/gabc/op-abl-%s.gabc'%i; RR.PG[f]=(a,b); g,r,o=one(f); o=[x for x in o if not(x[0]=='page' and x[4]>=12)]
    out.append((f,{k:r[k] for k in ('T','G','D','R','q','b')},o)); print(i,'%.3f'%r['q'],[(x[0][0],chr(97+x[4]),x[1]) for x in o])
pickle.dump((P,out),open('/tmp/qc/abl/b.pkl','wb'))
