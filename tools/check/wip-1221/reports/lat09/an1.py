import json,pickle,collections
from util import *
I=json.load(open('ids.json'));V=pickle.load(open('vocab.pkl','rb'))
N=collections.defaultdict(set)
for w in V: N[na(w)].add(w)
# is a text Latin? (la id) -- all ids at index 0
bad=collections.defaultdict(list)  # word -> list of (id,count)
for i,t in I['text'].items():
    for ln in latlines(t):
        for w in WR.findall(ln):
            if w in V: continue
            bad[w].append(i)
res=[]
for w,l in bad.items():
    n=sum(I['cnt'][i] for i in set(l))
    res.append((n,w,len(set(l)),na(w) in N,sorted(N.get(na(w),[]))[:4],l[0]))
res.sort(reverse=True)
json.dump(res,open('badwords.json','w'),ensure_ascii=False)
print(len(res),sum(1 for r in res if r[3]),sum(1 for r in res if not r[3]))
for r in res[:60]:print(r[:5])
