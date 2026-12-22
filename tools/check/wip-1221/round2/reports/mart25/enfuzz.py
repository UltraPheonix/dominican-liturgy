import json,re,difflib,collections
exec(open('en.py').read().split("miss0=")[0])
import os
K=[k[2:] for k in E if k[:2]=='t|']; bysz=collections.defaultdict(list)
idx=collections.defaultdict(set)
for k in K:
    for w in set(k.split()): 
        if len(w)>5: idx[w].add(k)
def near(q):
    c=collections.Counter()
    for w in set(q.split()):
        if len(w)>5 and len(idx[w])<400:
            for k in idx[w]: c[k]+=1
    best=(0,None)
    for k,_ in c.most_common(12):
        r=difflib.SequenceMatcher(None,q.split(),k.split(),autojunk=False).ratio()
        if r>best[0]: best=(r,k)
    return best
if __name__=='__main__':
    n=0;out=[]
    for k in N:
        for p in N[k]['paras']:
            for q in re.split(r'(⟪.*?⟫)',p):
                q=q.strip()
                if q and not q.startswith('⟪') and 't|'+key(q) not in E:
                    r,b=near(key(q)); out.append((k,q,r,b))
    print(len(out)); 
    for k,q,r,b in out: print(k,round(r,2),q[:50],'|',(b or '')[:40] if r<.97 else '')
    json.dump(out,open('enfuzz.json','w'),ensure_ascii=False)
