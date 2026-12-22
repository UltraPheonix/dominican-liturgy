import re,glob,os
from s import Day
P={}
for f in sorted(glob.glob('/tmp/qc/out/r09a/D2p1/data/office1909/2027/*.json')):
    d=os.path.basename(f)[:5]; D=Day('new','2027-'+d)
    for h,rows in D.D['h'].items():
        for r in rows:
            if len(r)<2 or not r[1]: continue
            a=D.g(r[0]).split('\n'); b=D.g(r[1]).split('\n')
            if len(a)!=len(b): continue
            for x,y in zip(a,b):
                if '<br>' in y and '<n>' not in y: P.setdefault((x,y),[]).append(d+h[:4])
for (x,y),w in P.items(): print(len(w),w[0],'|',x.replace('<br>','/')[:150],'||',y.replace('<br>','/')[:230])
