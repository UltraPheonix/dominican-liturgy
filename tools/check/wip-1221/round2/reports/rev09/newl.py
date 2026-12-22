# every new Latin line of a day (not in the live day), located in the 1909 books; prints those not found whole
import sys,re
from loc import *
def split(x):
    return [y for y in re.split(r'(?<=[.:;?!*])\s+|\*',x) if len(na(y))>=6]
STD=('Per Dóminum nostrum','Per eúmdem','Qui tecum vivit','Per Christum','Qui vivis')
seen=set()
for d in sys.argv[1:]:
    A=s.load('live','2027-'+d);B=s.load('new','2027-'+d)
    for h in s.HS:
        old=set(s.lines(A,h))
        for l in s.lines(B,h):
            if l in old or '<n>' in l or l.startswith('<h>') or l.startswith('§') or l in seen: continue
            seen.add(l)
            c=clean(l)
            if len(na(c))<6: continue
            f=find(c)
            if f: 
                if '-v' in sys.argv: print('ok',d,h[:4],f[:4],c[:60])
                continue
            bad=[]
            for y in split(c):
                g=find(y)
                if g==[]: bad.append(y)
            if bad: print(d,h[:4],'NOTFOUND:',' || '.join(z[:160] for z in bad)[:700])
