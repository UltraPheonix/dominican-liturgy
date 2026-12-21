import sys; from L import *; from M import table
for d in sys.argv[1:]:
    D=day(d); r=[]
    for H in ('Laudes','Tertia','Sexta','Nona','Vespera'):
        o=next((str(k.get('o')) for k in table(D,H) if k['h'].startswith('Oratio')),'-'); r.append(na(o)[:150])
    print(d,(D.get('t') or [''])[0][:40],'ALL SAME' if len(set(r))==1 else [x[:70] for x in r],'|',r[0][:90])
