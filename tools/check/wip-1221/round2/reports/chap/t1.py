import sys; sys.path.insert(0,'/tmp/wt-chap/tools/rites')
import caer
for r in caer.RITES: print(r['id'], {e:(len(v['parts']),sum(len(p['lines']) for p in v['parts'])) for e,v in r['editions'].items()})
q=caer.build_chant()
for k in q:
    print(k, q[k]['src'][:60]); 
    for v in q[k]['v'][:12]: print('   ',v[:420])
