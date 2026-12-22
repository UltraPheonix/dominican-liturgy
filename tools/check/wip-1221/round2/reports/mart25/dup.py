import re,collections
for rite in('1954','1909'):
    C=collections.Counter(); prev={}
    for l in open('d%s.tsv'%rite,encoding='utf-8'):
        d,h,i,j,f,x,en=l.rstrip('\n').split('\t')
        if '⟨' in x: C[(d,h,re.sub('<[^>]+>','',x))]+=1
    M=collections.defaultdict(lambda:collections.defaultdict(list))
    for (d,h,x),n in C.items(): M[(h,x)][n].append(d)
    print('==',rite)
    for (h,x),v in sorted(M.items()):
        if max(v)>1: print(h,x[:90],x[-8:],{n:(len(D),D[:4]) for n,D in sorted(v.items())})
