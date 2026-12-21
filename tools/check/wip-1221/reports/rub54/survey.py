from lib import *
from collections import Counter,defaultdict
print(list(COMMON.items())[:1].__repr__()[:300]); 
C=defaultdict(Counter); R=Counter(); S=Counter()
for d in dates():
    x=day(d); R[x.rank]+=1; S[x.src]+=1
    for h in HRS:
        for hd,_ in blocks(x,h): C[h][re.sub(r'\b[ivxj]+\b','#',hd) if h=='Matutinum' else hd]+=1
print(S); print(R)
for h in HRS: print(h,C[h].most_common(60))
