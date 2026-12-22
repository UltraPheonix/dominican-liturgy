import sys,re
sys.argv=[sys.argv[0]]+sys.argv[1:]
from importlib.machinery import SourceFileLoader
v=SourceFileLoader('v','/tmp/qc/out/rev54b/v.py').load_module()
import datetime
a,b=sys.argv[1:3]
d=datetime.date.fromisoformat(a)
while d<=datetime.date.fromisoformat(b):
    R=v.day(d.isoformat()); print('==',d,d.strftime('%a'),R['t'],'V:',R.get('tv'))
    for h in R['h']:
        L=[l for r in R['h'][h] for l in R['b'].get(r[0],v.C.get(r[0],'')).split('\n')]
        L=[l for l in L if not re.match(r'^(⟦\w*⟧)?<n>',l)]
        s=[]
        for i,l in enumerate(L):
            if '<r>℣.</r> Glória Patri' in l: s.append('G['+re.sub('<[^>]*>','',L[i+1])[:28]+']')
            elif re.match(r'<r>℟\.( [ivxj]+)?\.?</r>',l) and i>1 and L[i-1].startswith('<r>℟.') : s.append('rep['+re.sub('<[^>]*>','',l)[:28]+']')
        print('  ',h,' '.join(s))
    d+=datetime.timedelta(1)
