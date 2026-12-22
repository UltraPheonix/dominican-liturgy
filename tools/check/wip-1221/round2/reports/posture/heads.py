from lib import *
for rite in ('1954','1909'):
    H=collections.defaultdict(collections.Counter)
    for date,d,X in days(rite):
        if rite=='1954' and not d.get('fin'): continue
        for h,cells in X.items():
            for A,_ in cells:
                m=re.match(r'^(?:⟦\w*⟧)?<h>([^<]*)</h>',A[0]); H[h][m.group(1) if m else '-']+=1
    for h in H: print(rite,h,dict(H[h].most_common(60)))
