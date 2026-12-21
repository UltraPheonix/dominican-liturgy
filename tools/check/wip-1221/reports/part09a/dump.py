import sys,re
sys.path.insert(0,'/tmp/qc/out/part09a')
from load import *
import os
PS={}
def psal(ref):
    return ref
for d in days():
    D=load(d);o=['TITLE '+title(D)]
    for h in H:
        o.append('###### '+h)
        for i,r in enumerate(D['h'].get(h,[])):
            for k,(f,l) in enumerate(lines(txt(D,r[0]))):
                o.append(('[%d]'%i if k==0 else '   ')+('{%s}'%f if f else '')+l)
    open('d/%s.txt'%d,'w').write('\n'.join(o))
