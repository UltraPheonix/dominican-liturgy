import pickle,sys,re,collections,json
sys.path.insert(0,'/tmp/qc/out/english')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
res={}
for rite in ('1954','1909'):
    base,common,sh=load(rite)
    out=[]
    for k,v in P[rite].items():
        bad=[]
        la_head=en_head=None
        for si,st in enumerate(STS):
            lh,ll=cell(v['la'],sh,st); eh,el=cell(v['en'],sh,st)
            if len(ll)!=len(el): bad.append((si,len(ll),len(el)))
        out.append((k,bad))
    res[rite]=out
    nb=[o for o in out if o[1]]
    print(rite,len(out),'mismatch pairs',len(nb),'all16:',sum(1 for o in nb if len(o[1])==16))
pickle.dump(res,open('cnt.pkl','wb'))
