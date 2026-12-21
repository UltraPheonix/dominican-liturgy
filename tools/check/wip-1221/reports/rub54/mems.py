from lib import *
import sys
def mems(x,h):
    o=[]
    for hd,ls in blocks(x,h):
        if hd.startswith('Memoria'): 
            o.append(hd)
    return o
if __name__=='__main__':
    for d in dates():
        x=day(d)
        if x.src!='b24a': print(d,x.title,'SKIP',x.src); continue
        v=[re.sub('<.*?>','',l)[:50] for hd,ls in blocks(x,'Vespera') if hd.startswith('Canticum: Mag') for f,l in ls if l.startswith('<r>Ant.')][:1]
        print(d,d.strftime('%a'),x.title,'~',x.rank,'\n   L:',' / '.join(m.replace('Memoria ','') for m in mems(x,'Laudes')),'\n   V:',v,' / '.join(m.replace('Memoria ','') for m in mems(x,'Vespera')))
