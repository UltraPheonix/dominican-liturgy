# headings of the Processionaries: lines that are mostly capitals
import json,re,glob,os,sys
d,a,b,f=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
def lj(p): return json.loads(open(p).read(),strict=False)
for n in range(a,b+1):
    p='%s/p%04d.json'%(d,n)
    if not os.path.exists(p): continue
    o=[]
    for x in lj(p):
        t=x['text'].strip(); L=[c for c in t if c.isalpha()]
        if len(L)>=6 and sum(c.isupper() for c in L)/len(L)>.7: o.append(t)
    pg=n-16 if f=='13' else '%d/%d'%(2*n-26,2*n-25)
    if o: print(pg,'|',' · '.join(o)[:420])
