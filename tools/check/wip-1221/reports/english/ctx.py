import pickle,sys,re
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def ctx(rite,pat,maxn=2,span=(1,2)):
    sh=load(rite)[2]; n=0
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        if len(la)!=len(en): continue
        for i,l in enumerate(la):
            if re.search(pat,l):
                fut=sorted({(a[0],a[1]) for a in v['at'] if a[0]>='2026-12-21'})
                print('###',rite,k,'line',i,'places(future):',len(fut),fut[:8])
                for j in range(max(0,i-span[0]),min(len(la),i+span[1]+1)):
                    print('  LA',re.sub(r'<[^>]+>|\u2060','',la[j])[:230]); print('  EN',re.sub(r'<[^>]+>|\u2060','',en[j])[:230])
                n+=1
                if n>=maxn: return
                break
for rite,pat in [('1954','Quid molésti estis huic mulíeri'),('1909','Ipsi vero in vanum quæsiérunt'),('1909','Alliga Dómine in vínculis'),('1909','Est secrétum Valeriáne'),('1909','Valeriánus in cubículo')]:
    ctx(rite,pat,1,(2,2))
