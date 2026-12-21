from mat import *
import sys
for a in sys.argv[1:]:
    ds,i=a.split(':'); d=D.date.fromisoformat(ds); x=day(d); L,R=lessons(x)
    for j in i.split(','):
        hd,ls=R[int(j)-1]; print('##',ds,x.title,cls(d),hd)
        for f,l in ls:
            if not f or 'c' not in f: print('   ',f,re.sub('</?r>','',l)[:330])
