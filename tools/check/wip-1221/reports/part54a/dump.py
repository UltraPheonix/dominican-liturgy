# compact dump of a day/hour: heading: rows; posture lines dropped
import sys
from lib import *
PS={}
def ps(ref):
    return ref
def comp(x,h,width=110,rub=True,les=60):
    out=[]
    for r in x.h[h]:
        cur=[]
        for f,l in lines(r):
            if re.search(r'⟨[^⟩]*⟩\s*(</n>)?$',l) and 'c' in f and l.startswith('<n>'): continue
            if l.startswith('<n>') and re.search(r'⟨',l) : continue
            if not rub and l.startswith('<n>'): continue
            l2=re.sub(r'</?[hr]>','',l)
            cur.append((('{'+f+'}') if f else '')+(l2 if len(l2)<=width else l2[:width-20]+' … '+l2[-18:]))
        out.append(' | '.join(cur))
    return out
if __name__=='__main__':
    a=sys.argv[1:]; w=int(a[2]) if len(a)>2 else 110
    x=day(D.date.fromisoformat(a[0])); print('#####',a[0],' / '.join(x.t))
    for h in (a[1].split(',') if len(a)>1 and a[1]!='all' else HRS):
        print('==',h)
        for r in comp(x,h,w): print('  ',r)
