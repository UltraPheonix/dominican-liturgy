import sys,re
from s import Day
d,hs=sys.argv[1:3]; N=Day('new',d); seen=set()
for h in hs.split(','):
    print('##',h)
    for r in N.D['h'][h]:
        for l in N.g(r[0]).split('\n'):
            if '<n>' in l or '§' in l: continue
            t=re.sub(r'⟦.*?⟧|<.*?>','',l).replace('  ',' ').strip()
            if len(t)<12 or t in seen: continue
            seen.add(t); print(t)
