import re,glob,os,sys
from s import Day
W={}
def norm(t): return re.sub(r'[\W_]+',' ',re.sub('<[^>]*>','',t)).strip().lower()
fs=[('new',os.path.basename(f)[:5],'2027-') for f in sorted(glob.glob('/tmp/qc/out/r09a/D2p1/data/office1909/2027/*.json'))]
for w,d,y in fs:
    D=Day(w,y+d)
    for r in D.D['h']['Matutinum'][:5]:
        for lg in (0,1):
            t=D.g(r[lg])
            if not re.search('<h>Invitator',t): continue
            A=[x for x in t.split('\n') if x.startswith('<r>Ant.</r>')]
            who=A[0]; 
            for x in A[1:]:
                x=x[11:]; 
                if norm(x)==norm(who[11:]): continue
                tail=who.split('*')[-1]
                if norm(x)!=norm(tail): W.setdefault((lg,who[11:],x),[]).append(d)
for k,v in W.items(): print(len(v),v[:3],k)
