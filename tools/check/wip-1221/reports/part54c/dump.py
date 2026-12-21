import sys; sys.path.insert(0,'/tmp/qc/out/rub54')
import lib,os,re,json
os.makedirs('d',exist_ok=True)
for d in lib.dates():
    x=lib.day(d); f=open('d/%s.txt'%d,'w')
    f.write('TITLE %s\n'%' / '.join(x.t))
    for h in lib.HRS:
        f.write('######%s\n'%h)
        for r in x.h[h]:
            f.write('=\n'+r.replace('<br>','\n')+'\n')
    f.close(); lib._c.clear()
