import datetime,re,bisect
from s import Day
from corp import *
C=corpus()
def where(v,i):
    s,pos=C[v]; return pos[bisect.bisect_right([p[0] for p in pos],i)-1][1]
d=datetime.date(2027,3,28); seen={}
while d<=datetime.date(2027,5,22):
    N=Day('new',str(d))
    for h in('Matutinum','Vespera'):
        for r in N.D['h'][h]:
            t=N.g(r[0]); L=[re.sub('⟦.*?⟧|<r>℣.</r> ?','',l) for l in t.split('\n') if re.match(r'^(⟦\w+⟧)?<r>℣',l)]
            if '℟.</r>' not in t or '* ' not in t: continue
            for l in L:
                if re.search(r'allel[uú]i?a\.?$',l,re.I) and len(l)>45:
                    seen.setdefault(l,[]).append(str(d)[5:]+h[0])
    d+=datetime.timedelta(1)
for l,ds in seen.items():
    q=norm(re.sub(r'(,? ?allel[uú]i?a[.,]?)+$','',l,flags=re.I)); o=[]
    k=q[-30:]
    for v in '12':
        i=C[v][0].find(k)
        while i>=0 and len(o)<5: o.append('%s:%d>%s'%(v,where(v,i),C[v][0][i+len(k):i+len(k)+12])); i=C[v][0].find(k,i+1)
    print(ds,l[-45:],'|',' '.join(o))
