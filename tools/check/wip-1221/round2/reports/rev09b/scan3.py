import re
from corp import norm
R=[l.rstrip('\n').split('\t') for l in open('scan.tsv')]
seen=set();k=0
bad=re.compile(r'\|\| (allel|et regnat|et regnas|cum Deo|aliórum pl|Dóminum nostrum|Christum Dóminum|nostrum Jesum|Jesum Christum|Fílium tuum|in unitáte|tecum vivit|Prophéta|Luna)|Luna \S+ \|\|')
for n,d,l,b in R:
    if d.endswith('Prim') : continue
    keep=[]
    for x in b.split(' ## '):
        if x.startswith('['): keep.append(x); continue
        if ' || ' not in x or bad.search(x): continue
        a,c=x.split(' || ')
        if re.search(r'[.:!?]$',a.strip()) or a.strip().endswith('*') or c.strip().startswith('*') or 'allelúia' in a.split()[-1].lower(): continue
        if keep and keep[-1][0]!='[' and set(a.split()[-1:])<=set(keep[-1].split()): continue
        keep.append(x)
    keep=[x for x in keep if x not in seen]
    if not keep: continue
    seen.update(keep); k+=1
    print(n,d,'|',' ## '.join(x.replace(' || ','|') for x in keep[:6])[:210])
print(k)
