import pickle,sys,re,collections,unicodedata,math
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def nm(w): return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn').replace('æ','e').replace('œ','e').lower()
def strip(l):
    l=re.sub(r'^⟦\w*⟧','',l); l=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩','',l); l=re.sub(r'^\d+:\d+[a-z]?\s*','',l.strip()); return l.strip()
def lw(s): return [w[:5] for w in map(nm,re.findall(r"[^\W\d_]+",s)) if len(w)>=4]
def ew(s): return [w[:5] for w in map(nm,re.findall(r"[^\W\d_]+",s)) if len(w)>=3]
lines={}
for rite in ('1954','1909'):
    sh=load(rite)[2]
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        if len(la)!=len(en): continue
        for i,(a,b) in enumerate(zip(la,en)):
            if re.match(r'^(⟦\w*⟧)?<n>',a) and not re.match(r'^<n>\d',a): continue
            sa,sb=strip(a),strip(b)
            if len(sa)<40 or 'English in prep' in sb or sa==sb: continue
            lines.setdefault((sa,sb),[]).append((rite,k,i))
print(len(lines))
cl=collections.Counter(); ce=collections.Counter(); cp=collections.Counter()
for (sa,sb) in lines:
    L=set(lw(sa)); E=set(ew(sb))
    for x in L: cl[x]+=1
    for y in E: ce[y]+=1
    for x in L:
        for y in E: cp[(x,y)]+=1
print(len(cp))
best={}
for (x,y),c in cp.items():
    if c<3: continue
    d=2*c/(cl[x]+ce[y])
    if d>0.25:
        best.setdefault(x,set()).add(y)
pickle.dump((lines,best),open('lex.pkl','wb'))
res=[]
for (sa,sb),places in lines.items():
    L=lw(sa); E=set(ew(sb))
    if len(L)<5: continue
    known=[x for x in L if x in best]
    hit=sum(1 for x in known if best[x]&E)
    score=hit/max(1,len(known))
    if len(known)>=4 and score<0.25:
        res.append((score,len(known),sa,sb,places))
res.sort(key=lambda r:r[0])
print(len(res))
pickle.dump(res,open('lexres.pkl','wb'))
for r in res[:40]: print(round(r[0],2),r[1],r[2][:80],'||',r[3][:80],r[4][0][:2],len(r[4]))
