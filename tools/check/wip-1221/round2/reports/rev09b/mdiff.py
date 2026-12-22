import re,difflib
from s import Day
import glob,os
ch={}
for f in sorted(glob.glob('/tmp/qc/out/r09a/D2p1/data/office1909/2027/*.json')):
    d=os.path.basename(f)[:5]; T=[]
    for w in('live','new'):
        D=Day(w,'2027-'+d); t=''
        for r in D.D['h'].get('Prima',[]):
            x=D.g(r[0])
            if '<h>Martyrologium' in x: t='\n'.join(y for y in x.split('\n') if '<n>' not in y); break
        T.append(t)
    if T[0]==T[1]: continue
    a,b=T[0].split(),T[1].split()
    o=[(' '.join(a[i:j])[:60],' '.join(b[k:l])[:150]) for g,i,j,k,l in difflib.SequenceMatcher(None,a,b,False).get_opcodes() if g!='equal']
    print(d,o[:3])
