from lib import *
K=collections.defaultdict(lambda: collections.defaultdict(list))
for rite in ('1954','1909'):
    for date,d,X in days(rite):
        if rite=='1954' and not d.get('fin'): continue
        for h,cells in X.items():
            for c,(A,_) in enumerate(cells):
                for a in A:
                    if '⟨' in a and not re.match(r'^⟦c',a): K['nonc'][(rite,h,a[:90])].append(date)
                    if '⟨' in a and not re.search(r'⟨\w+⟩</n>$',a): K['notend'][(rite,h,a[:90])].append(date)
                m=re.match(r'^<h>(Responsorium (?:iij|ix|j))</h>',A[0])
                if m and h=='Matutinum':
                    P=[plain(a) for a in A if not re.search(r'⟨\w+⟩</n>$',a)]
                    rs=[p for p in P if re.match(r'^℟',p)]
                    if len(rs)>1 and any('*' in r for r in rs[1:]): K['reincip'][(rite,m.group(1),' | '.join(p[:28] for p in P[1:]))].append(date)
                    for a,p in zip(A,[plain(a) for a in A]):
                        if re.search(r'rein[ck]|repet|resum',p,re.I): K['rubric'][(rite,m.group(1),p[:120])].append(date)
for k in K:
    print('##',k,len(K[k]))
    for q,v in sorted(K[k].items(),key=lambda t:-len(t[1]))[:14]: print('  ',q,len(v),v[:4],v[-1])
