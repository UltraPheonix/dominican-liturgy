import sys
from feat import *
def show(ds,h,w=150):
    x=day(D.date.fromisoformat(ds)); print('==',ds,h)
    for r in x.h[h]:
        o=[]
        for f,l in lines(r):
            if '⟨' in l and l.startswith('<n>'): continue
            c=clean(l)
            if not c or c.startswith('§'): continue
            o.append((f+':' if f else '')+('[' if l.startswith('<n>') else '')+(c if len(c)<=w else c[:w-30]+'…'+c[-26:])+(']' if l.startswith('<n>') else ''))
        print('  - '+' / '.join(o))
if __name__=='__main__':
    for h in sys.argv[2].split(','): show(sys.argv[1],h,int(sys.argv[3]) if len(sys.argv)>3 else 150)
