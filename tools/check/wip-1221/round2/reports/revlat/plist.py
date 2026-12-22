import json,datetime
from rows import R
from ent import *
K=set(json.load(open('/tmp/qc/out/lat09/mart_fixes.json')))-{'_notes'}
D={r[3] for r in R if r[2]=='1909' and r[4]=='Prima'}
for k in K:
    m,d=map(int,k.split('-')); y=2027
    D.add(str(datetime.date(y,m,d)-datetime.timedelta(1)))
P={}
for d in sorted(D):
    i,t=entry('1909',d); L=[l for l in t.split('\n') if not re.match(r'<h>|<r>|⟦|Et álibi',l)]; T=' '.join(L[1:]).split()
    a,_=loc(' '.join(T[:25])); b,_=loc(' '.join(T[-25:])); c,_=loc(' '.join(T)); P[d]=(a[0],b[0],c[:2])
    print(d,'lat09' if (datetime.date.fromisoformat(d)+datetime.timedelta(1)).strftime('%m-%d') in K else '     ',a[0],b[0],c[:2],len(t))
print(len(P))
