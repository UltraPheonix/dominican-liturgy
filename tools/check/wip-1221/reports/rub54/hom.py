from mat import *
def first(ls,n=2):
    o=[]
    for f,l in ls:
        if l.startswith('<n>') or 'Jube' in l or 'Benedictio' in l or nk(l) in('r amen','amen','') or 'Amen' in l[:20]: continue
        o.append(re.sub('<.*?>','',l)[:95])
    return ' | '.join(o[:n+2])
if __name__=='__main__':
    import sys
    a,b=D.date.fromisoformat(sys.argv[1]),D.date.fromisoformat(sys.argv[2])
    d=a
    while d<=b:
        x=day(d)
        if x.src=='b24a':
            L,R=lessons(x); k=6 if len(L)==9 else 0
            print(d,d.strftime('%a'),x.title[:34],cls(d),'\n    ',L[k][0],first(L[k][1]),'\n      R:',re.sub('</?r>','',[l for f,l in R[k][1] if l.startswith('<r>')][0])[:70],'//',re.sub('</?r>','',[l for f,l in R[-1][1] if l.startswith('<r>')][0])[:70])
        d+=T1
