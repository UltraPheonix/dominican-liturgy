import csv,re
from corp import norm
R=[l.rstrip('\n').split('\t') for l in open('scan.tsv')]
# drop breaks that are at sentence ends (join of two texts) -> keep those inside a sentence
seen=set();k=0
for n,d,l,b in R:
    keep=[]
    for x in b.split(' ## '):
        if x.startswith('['): keep.append(x); continue
        if ' || ' not in x: continue
        a,c=x.split(' || ')
        if re.search(r'[.:!?]$',a.strip()) or a.strip().endswith('*') or c.strip().startswith('*'): continue
        keep.append(x)
    keep=[x for x in keep if x not in seen]
    if not keep: continue
    seen.update(keep); k+=1
    print(n,d,'|',' ## '.join(keep[:4])[:170])
print(k)
