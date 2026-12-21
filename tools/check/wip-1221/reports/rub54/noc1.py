from mat import *
import sys
def fl(ls):
    t=[re.sub('<.*?>','',l) for f,l in ls if not l.startswith('<n>') and not re.search('Jube|Benedictio\\.|Amen|℣',l) and l.strip()]
    return ' | '.join(q[:48] for q in t[:3])
a,b=map(D.date.fromisoformat,sys.argv[1:3])
d=a
while d<=b:
    x=day(d)
    if x.src=='b24a':
        L,R=lessons(x)
        if len(L)==9 or fe(d)>=0 and fe(d)<56: print(d,d.strftime('%a'),x.title[:26],cls(d),'|',fl(L[0][1]),'|| R1',re.sub('<.*?>','',[l for f,l in R[0][1] if l.startswith('<r>')][0])[3:45],'|| R3',re.sub('<.*?>','',[l for f,l in R[2][1] if l.startswith('<r>')][0])[3:45])
    d+=T1
