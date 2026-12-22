# distinct (la,en) line pairs with regex; whether the same English stands live
import re,glob,os,sys
from s import Day
rx=sys.argv[1]; P={}; L={}
for f in sorted(glob.glob('/tmp/qc/out/r09a/D2p1/data/office1909/2027/*.json')):
    d=os.path.basename(f)[:5]
    for w,T in(('new',P),('live',L)):
        D=Day(w,'2027-'+d)
        for h,rows in D.D['h'].items():
            for r in rows:
                if len(r)<2 or not r[1]: continue
                a=D.g(r[0]).split('\n'); b=D.g(r[1]).split('\n')
                if len(a)!=len(b): continue
                for x,y in zip(a,b):
                    if re.search(rx,x): T.setdefault((x,y),[]).append(d+h[:4])
for (x,y),w in sorted(P.items(),key=lambda t:t[0]):
    print(len(w),'live%d'%len(L.get((x,y),[])),w[0],w[-1],'|',re.sub('<br>','/',x)[:230],'||',re.sub('<br>','/',y)[:260])
