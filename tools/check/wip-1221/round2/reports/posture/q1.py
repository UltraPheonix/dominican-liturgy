from lib import *
K=collections.defaultdict(lambda: collections.defaultdict(list))
def head(A):
    m=re.match(r'^(?:⟦\w*⟧)?<h>([^<]*)</h>',A[0]); return m.group(1) if m else '-'
for rite in ('1954','1909'):
    for date,d,X in days(rite):
        if rite=='1954' and not d.get('fin'): continue
        for h,cells in X.items():
            for c,(A,_) in enumerate(cells):
                A=[a for a in A if not re.search(r'⟨\w+⟩</n>$',a)]
                if not A: continue
                hd=head(A); P=[plain(a) for a in A]
                if h=='Prima' and (hd.startswith(('Lectio','Evang'))): K['prima lectio'][(rite,hd,' | '.join(re.match(r'^(⟦\w*⟧)?',a).group(0)+p[:26] for a,p in zip(A,P) if p)[:330])].append(date)
                for w in ('Sit nomen Dómini benedíctum','Sanctum et terríbile nomen'):
                    for a,p in zip(A,P):
                        if w.lower() in p.lower(): K['w '+w][(rite,h,hd,p[:80])].append(date)
                if h=='Matutinum' and hd.startswith('Lectio'):
                    if any(re.search(r'sancti Evang',p) or re.match(r'In illo t[eé]mpore',p) for p in P) and not any(p.startswith('Léctio sancti Evangélii') for p in P):
                        K['gospel'][(rite,hd,' | '.join(p[:40] for p in P[:7]))].append(date)
                    if any(p.startswith('Léctio sancti Evangélii') for p in P): K['gospel ok'][(rite,hd)].append(date)
                if h=='Laudes' and c<2 and any(p.startswith('℣') for p in P): K['ante laudes'][(rite,c,hd,re.sub(r'(?<=[℣℟]\. ).*','',P[0]) if len(P) else '', len(P))].append(date)
for k in K:
    print('##',k)
    for q,v in sorted(K[k].items(),key=lambda t:-len(t[1]))[:26]: print('  ',q,len(v),v[:2],v[-1])
