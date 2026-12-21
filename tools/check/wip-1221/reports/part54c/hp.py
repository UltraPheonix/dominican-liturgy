import re,datetime
from tab import load,hour
from collections import Counter
d=datetime.date(2026,11,1); 
WD={}
rows=[]
while d<=datetime.date(2027,12,31):
    r=load(str(d)); sig=[]
    for h in 'PTSNC':
        ps=[re.sub('Psalmus ','',x) for x in hour(r,h).get('Psalmi',[]) if x.startswith('Psalmus')]
        an=[x for x in hour(r,h).get('Psalmi',[]) if x.startswith('Ant.')]
        sig.append((','.join(ps),(an or ['-'])[0][5:30]))
    L=[re.sub('Psalmus ','',x) for x in hour(r,'L').get('Psalmi',[]) if x.startswith('Psalmus')]
    rows.append((d,r['t'],sig,','.join(L))); d+=datetime.timedelta(1)
def typ(s):
    P,T,S,N,C=[x[0] for x in s]
    a='F' if P.startswith('53,118, j,118, ij') else ('D' if P.startswith('117') or '117' in P.split(',') else 'f')
    b='D' if T.startswith('118, iij') else 'f'
    c='D' if C.replace(' ','').startswith('4,90,133') else 'f'
    return a+b+c
# ferial antiphon reference
import sys
for d,t,s,L in rows:
    ty=typ(s)
    rank=t.split('~')[-1].strip()
    print(d,d.strftime('%a'),ty,'L:'+L.split(',')[0]+'..'+L.split(',')[-1],'|',t[:90],'| PrimeAnt',s[0][1])
