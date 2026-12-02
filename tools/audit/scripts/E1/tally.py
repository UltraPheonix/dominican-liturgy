import json,collections,re,sys
sys.path.insert(0,'.')
from e1 import assemble, cur
P=json.load(open('/tmp/E1/plan.json'))
ac=collections.Counter(); ex=collections.defaultdict(list)
for k,x in P.items():
    if x['s']!='dm' or k.startswith('addiv'): continue
    la,en,_,_=cur(k)
    new,fl=assemble(x['dm'],la)
    ac[fl]+=1; ex[fl].append((k,x['dm'][-80:]))
print(ac)
for f,e in ex.items():
    if f: print(f, len(e)); [print('   ',z) for z in e[:5]]
