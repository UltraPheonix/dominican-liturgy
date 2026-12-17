import sys; sys.path.insert(0,'/tmp/omr36'); import asm,json
from read36 import *
def L(a,b):
    o=[]
    for p in range(a[0],b[0]+1):
        for s in (0,1):
            if (p,s)<a[:2] or (p,s)>b[:2]: continue
            o+=[(p,s,k) for k in range(len(staves(half(p,s)[0]))) if a<=(p,s,k)<=b]
    return o
T={'I':((4,1,1),(6,0,2),{},{}),'II':((6,0,3),(7,0,8),{'coram Dómino, qui':'coram Deum, qui'},{}),'IVA':((7,1,0),(8,1,7),{},{}),'IVB':((9,0,0),(10,0,7),{},{(10,0,0):1,(9,0,7):1}),'V':((10,1,0),(11,1,6),{},{(10,1,7):1})}
if __name__=='__main__':
    for n in sys.argv[1:]:
        a,b,rep,f=T[n]; t=asm.VEN
        for x,y in rep.items(): assert x in t; t=t.replace(x,y)
        o,c,m=asm.run(L(a,b),t,force=f); json.dump(o,open('/tmp/omr36/V_%s.json'%n,'w'),ensure_ascii=False,default=str); print('==',n,c,m)
        for x in o:
            if x.get('cost',99)>5 or x.get('warn'): print(x['at'],x.get('cost'),x.get('warn'),x.get('g',x.get('err'))[:170])
