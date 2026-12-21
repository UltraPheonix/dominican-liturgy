import pickle,sys,re,collections,unicodedata,json
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def nm(w): return ''.join(c for c in unicodedata.normalize('NFD',w) if unicodedata.category(c)!='Mn').replace('æ','e').replace('œ','e').lower()
def strip(l):
    l=re.sub(r'^⟦\w*⟧','',l); l=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩','',l); l=re.sub(r'^\d+:\d+[a-z]?\s*','',l.strip()); return l.strip()
SKIP=set('dominus deus jesus christus domine dominum domini deum dei sancti sancto sanctus spiritus patri filio filii alleluia amen ant ecce dixit quia tu autem et in qui hic haec si ut ne non nos vos per cum sed ad ex ab sic nunc tunc quid quis quae quod'.split())
def caps(s):
    out=[]
    for m in re.finditer(r'(?<![.:;!?“"] )(?<!^)(?<!\bst\. )\b[A-ZÁÉÍÓÚÆ][^\W\d_]{3,}',s):
        w=nm(m.group(0))
        if w in SKIP: continue
        out.append(w)
    return out
def pre(w): return w[:4]
res=[]
for rite in ('1954','1909'):
    sh=load(rite)[2]
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        if len(la)!=len(en): continue
        for i,(a,b) in enumerate(zip(la,en)):
            if re.match(r'^(⟦\w*⟧)?<n>',a) and not re.match(r'^<n>\d',a): continue
            sa,sb=strip(a),strip(b)
            if len(sa)<60 or 'English in prep' in sb or sa==sb: continue
            ca=caps(sa); cb=caps(sb)
            ea={pre(w) for w in re.findall(r"[^\W\d_]+",nm(sb))}
            la_={pre(w) for w in re.findall(r"[^\W\d_]+",nm(sa))}
            miss=[w for w in ca if pre(w) not in ea]
            miss2=[w for w in cb if pre(w) not in la_]
            if len(miss)>=2 or len(miss2)>=2:
                res.append((rite,k,i,miss,miss2,sa[:90],sb[:90],sorted({x[0] for x in v['at']})[:1],len({x[0] for x in v['at']})))
print(len(res))
pickle.dump(res,open('names2.pkl','wb'))
fut=[r for r in res if r[7][0]>='2026-12-21' or r[8]>1]
print(len(fut))
for r in fut[:70]: print(r[0],r[7][0],r[8],r[1][0],r[2],r[3][:4],r[4][:4],'|',r[5][:60],'||',r[6][:60])
