import sys,json,re,collections,difflib
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/wt-qc/tools/chant'); sys.path.insert(0,'/tmp/wt-qc/tools/chant/nocturnale')
import match_offices as mo
from cmpgb import notes
r=json.load(open('pg_lv.json')); c=json.load(open('pg_comp.json'))
use=collections.Counter()
for d in (r,c):
    for k,v in d.items():
        for x in v:
            if x['id'] and x['kind'] in('an','hy','re','rb') and not x['id'].startswith('C49') and x['id'] not in('9961','4592'): use[x['id']]+=1
top=[i for i,_ in use.most_common(40)]
GB=json.load(open('/tmp/wt-qc/tools/gregobase/gb_op.json')); NO=json.load(open('/tmp/wt-qc/tools/chant/nocturnale/nocturnale.json'))
byid={str(x['id']):x for x in GB}
def L(g): return mo.Y(mo.noTP(g.split('<sp>V/')[0]))
def N(g): return notes(re.split(r'<i>\s*T\. ?P|<sp>V/',g)[0])
idx=collections.defaultdict(list)
for x in GB+NO: idx[L(x['gabc'])[:14]].append(x)
res=[]
for i in top:
    f='/tmp/wt-qc/data/chant/op/'+i.split('~')[0]+'.gabc'
    try: g=open(f).read()
    except: res.append((i,'nofile')); continue
    src=byid.get(i) or next((x for x in NO if str(x['id'])==i),None)
    k=L(g); mine=N(g)
    others=[]
    for x in idx.get(k[:14],[]):
        if str(x['id'])==i: continue
        if difflib.SequenceMatcher(None,L(x['gabc'])[:60],k[:60]).ratio()<.9: continue
        o=N(x['gabc']); rt=difflib.SequenceMatcher(None,mine,o,False).ratio()
        others.append((round(rt,3),x['id'],x.get('book','')[:28],x.get('page')))
    res.append((i,use[i],(src or {}).get('book','?')[:30],(src or {}).get('page'),len(mine),sorted(others,reverse=True)[:3]))
for x in res: print(x)
json.dump(res,open('notes_x.json','w'),ensure_ascii=False)
