import pickle,re,sys,json,collections
sys.path.insert(0,'.')
lines,best=pickle.load(open('lex.pkl','rb'))
import unicodedata
def nm(w): return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn').replace('æ','e').replace('œ','e').lower()
def lw(s): return [w[:5] for w in map(nm,re.findall(r"[^\W\d_]+",s)) if len(w)>=4]
def ew(s): return [w[:5] for w in map(nm,re.findall(r"[^\W\d_]+",s)) if len(w)>=3]
P=pickle.load(open('pairs.pkl','rb'))
res=[]
for (sa,sb),places in lines.items():
    L=lw(sa); E=set(ew(sb))
    known=[x for x in L if x in best]
    if len(known)<3: continue
    hit=sum(1 for x in known if best[x]&E)
    score=hit/len(known)
    if score<=0.2 or (len(known)>=5 and score<0.34):
        dates=[]
        for rite,k,i in places:
            for a in P[rite][k]['at']:
                dates.append((rite,a[0],a[1],a[2],i))
        res.append((round(score,2),len(known),sa,sb,sorted(set(dates))))
res.sort(key=lambda r:r[0])
print(len(res))
json.dump(res,open('lexres2.json','w'),ensure_ascii=False)
for r in res:
    fut=[d for d in r[4] if d[1]>='2026-12-21']
    if not fut: continue
    print(r[0],r[1],'|',r[2][:70],'||',r[3][:70],'|',len(fut),fut[0][:3])
