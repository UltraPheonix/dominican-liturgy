import datetime,re
from tab import load,secs
from collections import defaultdict
W=defaultdict(lambda: defaultdict(list))
d=datetime.date(2027,6,12)
while d<=datetime.date(2027,11,27):
    if d.weekday()!=6:
        r=load(str(d)); rr=[];k=0
        S=secs(r['M'])
        for s,b in S:
            if s.startswith('Responsorium') and len(rr)<3: rr.append([x for x in b if x.startswith('℟.')][0][3:22])
        n=sum(1 for s,b in S if s.startswith('Lectio'))
        W[d.strftime('%a')][tuple(rr)].append(str(d)[5:]+('*' if n==3 else ''))
    d+=datetime.timedelta(1)
for w in W:
    print('==',w)
    for k,v in sorted(W[w].items(),key=lambda z:-len(z[1])): print('  ',len(v),k,' '.join(v)[:170])
