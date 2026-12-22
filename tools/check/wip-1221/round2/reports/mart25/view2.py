from known import *
import sys
def v(out,sc,up,dn,qs,w=1250):
    items=[]
    for x in qs:
        k,c=x.split('|')[:2]; r=loc(k,c); n,s,_,y,a,b,t=r
        L=[l for l in vis(n,s) if len(l[3])>40]; x0=sorted(l[1] for l in L)[len(L)//5]; x1=sorted(l[2] for l in L)[4*len(L)//5]
        items.append((f'{k} {n}{s} p{(n-17)*2+(s=="R")}: {c}',n,x0-25,y-up,x1+25,y+dn,sc))
    sheet(items,out,w)
if __name__=='__main__': v(sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5:])
