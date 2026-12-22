import sys,re,collections
for rite in('1954','1909'):
    H=collections.Counter()
    for l in open('d%s.tsv'%rite,encoding='utf-8'):
        d,h,i,j,f,x,en=l.rstrip('\n').split('\t')
        m=re.match(r'<h>([^<]*)</h>',x)
        if m:
            t=m.group(1); t=re.sub(r'^(Memoria|Commemoratio).*',r'\1 ...',t); H[(h[:4],t)]+=1
    print('=====',rite)
    by=collections.defaultdict(list)
    for (h,t),n in H.items(): by[h].append((n,t))
    for h,v in by.items(): print(h,'; '.join('%s:%d'%(t[:48],n) for n,t in sorted(v,reverse=True)[:40]))
