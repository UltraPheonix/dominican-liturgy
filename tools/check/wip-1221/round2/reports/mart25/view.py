from known import *
# usage: view.py out.png scale  'k|context' ...   shows full line(s) around
import sys
def v(out,sc,qs,dy=(34,40),w=1240):
    items=[]
    for x in qs:
        k,c=x.split('|')[:2]; r=loc(k,c); n,s,_,y,a,b,t=r; items.append((f'{k} {n}{s} p{(n-17)*2+(s=="R")}: {c}',n,min(a,b-1080)-10,y-dy[0],b+40,y+dy[1],sc)); print(k,n,s,t)
    sheet(items,out,w)
if __name__=='__main__': v(sys.argv[1],float(sys.argv[2]),sys.argv[3:])
