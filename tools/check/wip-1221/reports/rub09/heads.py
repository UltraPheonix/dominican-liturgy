from load import *
from collections import Counter,defaultdict
cn=defaultdict(Counter);ex=defaultdict(dict)
for d in days():
    D=load(d)
    for h in H:
        for r in rows(D,h):
            x=head(r) 
            cn[h][x]+=1; ex[h].setdefault(x,d)
for h in H:
    print('##',h)
    for k,v in cn[h].most_common(): print('  ',v,k,ex[h][k])
