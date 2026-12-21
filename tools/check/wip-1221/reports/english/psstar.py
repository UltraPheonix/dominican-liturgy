import pickle,sys,re,collections
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def strip(l): return re.sub(r'<[^>]+>|\u2060|⟨\w+⟩|^⟦\w*⟧','',l).strip()
for rite in ('1954','1909'):
    sh=load(rite)[2]
    bad=collections.Counter(); ex=[]
    shl={}
    # use shards directly: pair Latin shard key with English key positions via day cells
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        if len(la)!=len(en): continue
        for i,(a,b) in enumerate(zip(la,en)):
            if re.match(r'^<n>\d+:\d+',a) or a.startswith('\u2060'):
                sa,sb=strip(a),strip(b)
                if sa.count(' * ')!=sb.count(' * ') and 'English in prep' not in sb:
                    bad['starcount']+=1
                    if len(ex)<15: ex.append((v['at'][0],sa[:80],sb[:80]))
                if len(sb)<3: bad['empty']+=1
    print(rite,dict(bad))
    for e in ex: print('  ',e)
