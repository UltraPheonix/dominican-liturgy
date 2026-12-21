import sys,re
from tab import load,secs
for d in sys.argv[1:]:
    r=load(d); o=[]
    for s,B in secs(r.get('V',[])):
        if s in('Psalmi','Capitulum','Hymnus') or s.startswith('Resp') or s.startswith('Canticum') or s.startswith('Memoria') or s=='Oratio':
            o.append('%s: %s'%(s[:26],' | '.join(re.sub('Psalmus ','Ps ',x)[:46] if not x.startswith('HYM') else x[4:36] for x in B if not x.startswith('Canticum'))[:330]))
    print('==',d,r['t'][:70]); print('   '+'\n   '.join(o))
