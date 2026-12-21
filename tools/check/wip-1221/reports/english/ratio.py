import pickle,sys,re,collections,json
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def strip(l):
    l=re.sub(r'^⟦\w*⟧','',l); l=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩','',l); l=re.sub(r'^\d+:\d+[a-z]?\s*','',l.strip()); return l.strip()
out=[]
for rite in ('1954','1909'):
    sh=load(rite)[2]
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        if len(la)!=len(en): continue
        for i,(a,b) in enumerate(zip(la,en)):
            if re.match(r'^(⟦\w*⟧)?<n>',a) and not re.match(r'^<n>\d',a): continue
            sa,sb=strip(a),strip(b)
            if len(sa)<35 or 'English in prep' in sb or sa==sb: continue
            r=len(sb)/len(sa)
            if r<0.62 or r>1.6:
                ds=sorted({x[0] for x in v['at']})
                out.append((rite,k,i,round(r,2),len(sa),len(sb),ds[0],len(ds),sa[:80],sb[:80]))
print(len(out))
pickle.dump(out,open('ratio.pkl','wb'))
c=collections.Counter(); 
for o in out: c[(o[0],'low' if o[3]<1 else 'high')]+=1
print(c)
fut=[o for o in out if any(d>='2026-12-21' for d in [o[6]]) ]
for o in sorted(out,key=lambda o:abs(o[3]-1.1),reverse=True)[:60]: print(o)
