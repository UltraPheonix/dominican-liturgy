import sys,re; from L import *
for d in sys.argv[1:]:
    D=day(d); print('##',d,D['t'][0][:50])
    for h in ('Laudes','Tertia','Sexta','Nona','Vespera'):
        ls=[re.sub('⟦[^⟧]*⟧','',x) for x in hour(D,h).split('\n')]; ls=[x for x in ls if not '<n>' in x]
        i=next((k for k,x in enumerate(ls) if x.startswith('<h>Capit')),None)
        if i is None: print(h,'-'); continue
        o=[re.sub('<[^>]+>','',x).strip()[:90] for x in ls[i:i+30]]
        o=[x for x in o if x and x[0]!='§']
        j=next((k for k,x in enumerate(o) if x.startswith('Cantic') or x.startswith('Orati')),16)
        print(' ',h,'|',' | '.join(o[1:j+ (3 if h in('Laudes','Vespera') else 0)]))
