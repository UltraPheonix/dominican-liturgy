import sys;sys.path.insert(0,'/tmp/qc/out/rub09')
from conc import *
import datetime
from collections import Counter,defaultdict
FER={0:'114 115 116 119 120',1:'121 122 123 124 125',2:'126 127 128 129 130',3:'131 132 134 135 136',4:'137 138 139 140 141',5:'143 144 145 146 147',6:'109 110 111 112 113'}
PAS='112 116 145 146 147'
def cat(t):
    for k,rx in(('ap',r'Ap[óo]st|Evangelíst'),('mm',r' MM'),('m',r'Mart|Márt'),('vv',r'V[íi]rginum|VV'),('v',r' V\.? ?O|Virg\.? ?(O|~|\()|Virg\.? et Mart|Vid|Matris|Virg '),('c',r'Conf|Abb|Pap|Ep')):
        if re.search(rx,t) and 'B. Mar' not in t: return k
    return 'x'
S=defaultdict(list)
for d in DD[:-1]:
    n=nxt(d);o=site(d);ps=' '.join(re.sub(r'\(.*?\)','',p) for p in A[d]['Vespera']['ps']);wd=datetime.date.fromisoformat(d).weekday()
    if LV[n]>=40 and (o[0]!='praec'):
        if ps!=PAS: print('TD I Vesp (XVI.1)',d,o[:2],ps,A[n]['t'][:60])
        continue
    if o[0] in('sequ','?','both') or o[0]=='praec':
        if o[0]=='sequ' and ps==FER[wd]: 
            if LV[d]>=20 and wd!=6: print('Feria psalms after a feast',d,ps,A[d]['t'][:40],'->',A[n]['t'][:40])
            continue
        if ps==PAS and LV[n]<40: print('TD psalms for a lesser feast',d,o[:2],A[d]['t'][:50],'->',A[n]['t'][:50]);continue
        S[(cat(A[d]['t']) if LV[d]>=20 else A[d]['t'][:20],ps)].append(d)
for k,v in sorted(S.items(),key=lambda x:(x[0][0],-len(x[1]))): print(k,len(v),v[:6],[A[x]['t'][:30] for x in v[:3]])
