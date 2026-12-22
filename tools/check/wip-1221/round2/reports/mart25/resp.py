import sys,re,collections
# responsories at the Hours: form (said twice before the verse?), notes, by rite/date/hour
nm=lambda x:re.sub(r'[^a-záéíóúýæœǽ]','',re.sub(r'^℟\.(br\.)?','',x).lower())
for rite in('1954','1909'):
    T=dict(l.rstrip('\n').split('\t')[:2] for l in open('t%s.tsv'%rite)); C=collections.OrderedDict()
    for l in open('d%s.tsv'%rite,encoding='utf-8'):
        d,h,i,j,f,x,en=l.rstrip('\n').split('\t')
        if h in('Tertia','Sexta','Nona','Completorium','Prima','Vespera','Laudes'): C.setdefault((d,h,int(i)),[]).append((f,re.sub(r'</?[rn]>|<br>','',x)))
    out=collections.defaultdict(list)
    for (d,h,i),L in C.items():
        R=[k for k,(f,x) in enumerate(L) if x.startswith('℟') and '*' in x]
        if not R: continue
        k=R[0]; V=next((q for q in range(k,len(L)) if L[q][1].startswith('℣')),len(L)); twice=any(nm(L[q][1])==nm(L[k][1]) for q in range(k+1,V) if L[q][1].startswith('℟'))
        gp=any(x.startswith('℣. Glória') for f,x in L)
        nt=tuple(sorted(set(re.search(r'⟨(\w+)⟩',x).group(1) for f,x in L if '⟨' in x)))
        out[(h,L[0][1][:22] if L[0][1].startswith('<h>') else '-', 'twice' if twice else 'once',gp,nt)].append((d,L[k][1][:40]))
    print('=====',rite)
    for k,v in sorted(out.items()): print(k,len(v),v[:3])
    # list of 'tempore' cases
    if rite:
        for (d,h,i),L in C.items():
            if '2027-01-23'<=d<='2027-03-25' and h in('Tertia','Completorium'):
                R=[k for k,(f,x) in enumerate(L) if x.startswith('℟') and '*' in x]
                if R:
                    k=R[0]; V=next((q for q in range(k,len(L)) if L[q][1].startswith('℣')),len(L)); tw=any(nm(L[q][1])==nm(L[k][1]) for q in range(k+1,V) if L[q][1].startswith('℟'))
                    if h=='Tertia' or 'In pace' in L[k][1]: print('  ',d,h[:4],'2x' if tw else '1x',L[k][1][:45],'|',T[d][:50])
