import sys;sys.path.insert(0,'/tmp/qc/out/rub09')
from load import *
import os
def out(d):
    D=load(d); o=['TITLE '+title(D)]
    for h in H:
        o.append('######'+h)
        for i,r in enumerate(D['h'].get(h,[])):
            t=txt(D,r[0]); o.append('[%d] '%i+t.replace('\n','\n    '))
    open('d/%s.txt'%d,'w').write('\n'.join(o))
for d in days('2026-11-01','2026-11-30'): out(d)
for d in days('2027-01-01','2027-12-31'): out(d)
