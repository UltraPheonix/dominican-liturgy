from lib import *
KY=re.compile(r'K[yý]rie,? el[eé]ison')
for rite in ('1954','1909'):
    R=collections.defaultdict(list)
    for date,d,X in days(rite):
        if rite=='1954' and not d.get('fin'): continue
        for h,cells in X.items():
            for A,_ in cells:
                for i,a in enumerate(A):
                    if KY.search(a):
                        m=re.match(r'^(?:⟦\w*⟧)?<h>([^<]*)</h>',A[0]); hd=m.group(1) if m else '-'
                        nx=plain(A[i+1])[:30] if i+1<len(A) else ''
                        R[(h,re.sub(r'Memoria.*','Mem',hd),a[:70],nx if 'Pater' in nx else '')].append(date)
    for k,v in sorted(R.items()): print(rite,k,len(v),v[:3],v[-1])
