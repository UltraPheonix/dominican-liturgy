import json,pickle,collections,unicodedata
from util import *
I=json.load(open('ids.json'));V=pickle.load(open('vocab_all.pkl','rb'))
LV=collections.defaultdict(int); N=collections.defaultdict(lambda: collections.Counter())
def lj(w): return w.lower().replace('j','i') if False else w.lower()
for w,c in V.items():
    n=sum(c.values()); LV[w.lower()]+=n
    N[na(w)][w.lower()]+=n
def hasacc(w): return any(unicodedata.combining(c) for c in unicodedata.normalize('NFD',w)) or any(x in w for x in 'ǽǼ')
bad=collections.defaultdict(set)
for i,t in I['text'].items():
    for ln in latlines(t):
        for w in WR.findall(ln):
            if w.lower() in LV: continue
            bad[w].add(i)
rows=[]
for w,s in bad.items():
    n=sum(I['cnt'][i] for i in s); k=na(w); alts=N.get(k,{})
    accalts=[a for a in alts if hasacc(a)]
    if not alts: tier='A_notfound'
    elif accalts: tier='B_accentdiff'
    else: tier='C_onlyunaccented'
    rows.append(dict(w=w,n=n,ids=len(s),tier=tier,alts=sorted(alts,key=lambda a:-alts[a])[:4],first=sorted(s,key=lambda i:I['first'][i][0])[0]))
rows.sort(key=lambda r:-r['n'])
json.dump(rows,open('bad3.json','w'),ensure_ascii=False)
print(collections.Counter(r['tier'] for r in rows))
for t in('B_accentdiff','A_notfound','C_onlyunaccented'):
    print(t,sum(r['n'] for r in rows if r['tier']==t))
