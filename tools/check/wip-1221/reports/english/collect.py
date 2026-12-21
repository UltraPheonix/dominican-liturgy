import json,glob,os,pickle,collections,sys
sys.path.insert(0,'/tmp/qc/out/english')
from load import *
P={}
for rite in ('1954','1909'):
    base,common,sh=load(rite)
    pairs=collections.OrderedDict()
    texts={}
    for f in sorted(glob.glob(base+'20*/*.json')):
        d=json.load(open(f)); date=f[-15:-11]+'-'+f[-10:-5]
        date=os.path.basename(os.path.dirname(f))+'-'+os.path.basename(f)[:5]
        def tx(i):
            if i in texts: return texts[i]
            t=d['b'].get(i) or common.get(i) or ''
            return t
        for h,rows in d['h'].items():
            allrows=[(i,r,'') for i,r in enumerate(rows)]
            p=d.get('p',{}).get(h)
            if p:
                if p.get('all'): allrows+= [(i,r,'P') for i,r in enumerate(p['all'])]
                for k,r in (p.get('i') or {}).items(): allrows.append((int(k),r,'P'))
            for i,r,v in allrows:
                if not isinstance(r,list) or len(r)<2: continue
                k=(r[0],r[1])
                if k not in pairs: pairs[k]={'la':d['b'].get(r[0]) or common.get(r[0]) or '','en':d['b'].get(r[1]) or common.get(r[1]) or '','at':[]}
                pairs[k]['at'].append((date,h,i,v))
    P[rite]=pairs
    print(rite,len(pairs),sum(len(v['at']) for v in pairs.values()))
pickle.dump(P,open('/tmp/qc/out/english/pairs.pkl','wb'))
