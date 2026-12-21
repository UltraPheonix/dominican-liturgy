from memfer import *
from collections import defaultdict
g=defaultdict(list)
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    L=[];T=[]
    for hd,ls in blocks(x,'Matutinum'):
        for f,l in ls:
            if re.search(r'Benedíctio\.?</r>|<r>Bened',l): L.append(nk(re.sub('<r>.*?</r>','',l))[:26])
            k=nk(l)
            if re.search(r'(tu autem domine miserere|haec dicit dominus deus convert)',k): T.append('T' if 'tu autem' in k else 'H')
    g[(tuple(L),''.join(T))].append(d)
for k,v in sorted(g.items(),key=lambda q:-len(q[1])): print(len(v),k[1],k[0],[str(q)[2:]+'/'+'MTWRFSs'[q.weekday()] for q in v[:7]])
