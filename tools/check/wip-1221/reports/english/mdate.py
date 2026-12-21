import json,glob,os,re,sys,pickle
sys.path.insert(0,'.')
from load import *
out={}
for rite in ('1954','1909'):
    base,common,sh=load(rite)
    rows=[]
    for f in sorted(glob.glob(base+'20*/*.json')):
        d=json.load(open(f)); date=os.path.basename(os.path.dirname(f))+'-'+os.path.basename(f)[:5]
        for r in d['h'].get('Prima',[]):
            t=d['b'].get(r[0]) or common.get(r[0],''); e=d['b'].get(r[1]) or common.get(r[1],'')
            if 'Luna' in t:
                la=expand(t,sh); en=expand(e,sh)
                for i,l in enumerate(la):
                    if 'Luna' in l:
                        rows.append((date,re.sub(r'<[^>]+>|⟦\w*⟧','',l),re.sub(r'<[^>]+>|⟦\w*⟧','',en[i]) if i<len(en) else ''))
    out[rite]=rows
    print(rite,len(rows),len({r[0] for r in rows}))
pickle.dump(out,open('mdate.pkl','wb'))
for r in out['1954'][50:53]+out['1909'][50:53]: print(r)
