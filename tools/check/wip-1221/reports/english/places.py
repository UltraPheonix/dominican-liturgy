import pickle,sys,re,collections
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
pat=sys.argv[1]; rite=sys.argv[2]; col=sys.argv[3]
sh=load(rite)[2]
for k,v in P[rite].items():
    t=v[col]
    if re.search(pat,t):
        ds=sorted({a[0] for a in v['at']}); hs=sorted({a[1] for a in v['at']})
        print(k,len(v['at']),ds[:6],hs)
