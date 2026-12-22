# English lines much too short or too long for their Latin (distinct pairs over the 95 days)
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
                if '<n>' in x or x.startswith('§') or '<h>' in x: continue
                P.setdefault((x,y),[]).append(d+' '+h[:4])
c=lambda t:len(re.sub(r'<[^>]*>|⟦.*?⟧|\W','',t))
out=[]
for (x,y),w in P.items():
    if c(x)<25: continue
    q=c(y)/c(x)
    if q<0.72 or q>1.75: out.append((q,x,y,w))
out.sort(key=lambda t:t[0])
print(len(P),len(out))
with open('enr.txt','w') as o:
    for q,x,y,w in out: o.write('%.2f %s x%d\n  L %s\n  E %s\n'%(q,w[0],len(w),x,y))
