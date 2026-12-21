from L import *
import re
for d in dates():
    D=day(d); b=[]
    for h in ('Tertia','Sexta','Nona'):
        s=hour(D,h)
        if '℟.br' not in s: b.append(h[:3])
    # hours without a prayer
    o=[]
    for h in ('Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium'):
        ls=[x for x in hour(D,h).split('\n') if '<n>' not in x and x.strip()]
        for a,c in zip(ls,ls[1:]):
            if a.startswith('Orémus') and (c.startswith('<h>') or c.startswith('⟦')) : o.append(h[:4])
    if b or o: print(d,D['t'][0][:50],'| no short resp.:',b,'| no prayer after Oremus:',o)
