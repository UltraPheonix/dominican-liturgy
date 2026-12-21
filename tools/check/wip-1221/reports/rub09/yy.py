"""The same feast in Nov-Dec 2026 and Nov-Dec 2027: parts that differ although nothing in the rubrics makes them differ."""
from load import *
import json
A=json.load(open('/tmp/qc/out/rub09/facts.json'))
def cl(d):
    o={}
    X=load(d)
    for h in H:
        for r in rows(X,h):
            hd=head(r) or 'row'
            if hd in('Martyrologium','Lectio','Ad Pretiosa') or hd.startswith('Memoria'): continue
            t=' '.join(re.sub(r'<[^>]+>','',l) for f,l in r if not l.startswith('<n>'))
            o.setdefault(h,[]).append((hd,na(re.sub(r'\W+',' ',t)).replace('j','i')))
    return o
ti=lambda d:A[d]['t'].replace(' (translatum)','').split(' ~')[0]
B={}
for d in A:
    if d<'2027': B[ti(d)]=d
n=0
for d in sorted(A):
    if d<'2027-11-01' or ti(d) not in B: continue
    e=B[ti(d)];a=cl(e);b=cl(d)
    for h in H:
        x=a.get(h,[]);y=b.get(h,[])
        sx=[t for _,t in x];sy=[t for _,t in y]
        ox=[(hd,t[:110]) for hd,t in x if t not in sy];oy=[(hd,t[:110]) for hd,t in y if t not in sx]
        if ox or oy:
            if h in('Vespera','Completorium'): continue
            n+=1;print(e,d,ti(d)[:34],h,'| 2026:',ox[:4],'| 2027:',oy[:4])
print(n)
