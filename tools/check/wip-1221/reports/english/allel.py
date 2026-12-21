import pickle,sys,re,collections,json
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def strip(l): return re.sub(r'<[^>]+>|\u2060|⟨\w+⟩|^⟦\w*⟧','',l).strip()
res={}
for rite in ('1954','1909'):
    sh=load(rite)[2]; out=[]
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        if len(la)!=len(en): continue
        for i,(a,b) in enumerate(zip(la,en)):
            if re.match(r'^(⟦\w*⟧)?<n>',a) and not re.match(r'^<n>\d',a): continue
            sa,sb=strip(a),strip(b)
            if 'English in prep' in sb or sa==sb: continue
            na=len(re.findall(r'all[eé]l[uú][ij]a',sa,re.I)); nb=len(re.findall(r'allelu[ij]a',sb,re.I))
            if na!=nb: out.append((k,i,na,nb,sa[:90],sb[:90],sorted({x[0] for x in v['at']})))
    res[rite]=out
    fut=[o for o in out if o[6][-1]>='2026-12-21']
    print(rite,len(out),'pairs-with-future',len(fut), 'places-future',sum(1 for o in out for d in o[6] if d>='2026-12-21'))
pickle.dump(res,open('allel.pkl','wb'))
for o in res['1909'][:25]: print(o[2],o[3],o[4][:60],'||',o[5][:60],o[6][:2])
for o in res['1954'][:25]: print(o[2],o[3],o[4][:60],'||',o[5][:60],o[6][:2])
