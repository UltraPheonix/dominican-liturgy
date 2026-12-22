from lib import *
for rite in ('1954','1909'):
    T=collections.defaultdict(list)
    for date,d,X in days(rite):
        if rite=='1954' and not d.get('fin'): continue
        pr={}; ky={}
        for h,cells in X.items():
            A=[a for c,_ in cells for a in c]
            pr[h]=any('rosternunt se super formas' in a or 'Prostrati manent' in a for a in A if '⟨' in a)
            bow=any(('Omnes profunde inclinant, detecto capite. ⟨642⟩' in a) or 'Stant detecto capite; ad orationem' in a or 'Omnes profunde inclinant, et sic' in a for a in A)
            if pr[h] and bow: T['mixed '+h].append(date)
            ky[h]=any(re.match(r'^Kyrie',a) for c,_ in cells for a in c if not c[0].startswith('<h>Ad Pretiosa'))
        s=''.join(h[0] if pr[h] else '-' for h in ('Matutinum','Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium')); k=''.join(h[0] if ky[h] else '-' for h in ('Matutinum','Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium'))
        if s!='--------': T[(s,k)].append(date)
    print('==',rite)
    for k,v in T.items(): print(k,len(v),' '.join(x[2:] for x in v))
