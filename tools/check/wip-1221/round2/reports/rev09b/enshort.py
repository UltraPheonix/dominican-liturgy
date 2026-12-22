import re,glob,os
from s import Day
P={}
def z(t,l): 
    t=re.sub('<[^>]*>|⟦.*?⟧|℣\.|℟\.|Ant\.','',t); t=re.sub(r'(?i)[,.:;]? ?\(?all?el[uú]i?a\)?|\*','',t); return re.sub(r'\s+',' ',t).strip(' .,;:')
for f in sorted(glob.glob('/tmp/qc/out/r09a/D2p1/data/office1909/2027/*.json')):
    d=os.path.basename(f)[:5]; D=Day('new','2027-'+d)
    for h,rows in D.D['h'].items():
        for r in rows:
            if len(r)<2 or not r[1]: continue
            a=D.g(r[0]).split('\n'); b=D.g(r[1]).split('\n')
            if len(a)!=len(b): continue
            for x,y in zip(a,b):
                if '<n>' in x or not re.match(r'(⟦.*?⟧)*<r>(℣|℟|Ant)',x): continue
                k=(z(x,0),z(y,1)); 
                if 6<len(k[0])<62: P.setdefault(k,[0,d+h[:4]])[0]+=1
print(len(P))
open('enshort.txt','w').write('\n'.join('%s=%s'%(k[0],k[1]) for k,v in sorted(P.items(),key=lambda t:t[0])))
