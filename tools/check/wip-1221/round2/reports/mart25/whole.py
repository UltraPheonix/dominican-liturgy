from flags import *
import random
def blocks(k):
    """page regions covering entry k, from vision-aligned words"""
    st,vt,VM,vo=vdiff(k); R={}
    for i,j in VM.items():
        if key(st[i][0])!=key(vt[j][0]) : continue
        m=vt[j][1]; R.setdefault((m[1],m[2]),[]).append(m[4])
    out=[]
    for ps in sorted(R,key=lambda p:(p[0],p[1])):
        ys=sorted(R[ps]); 
        # drop outliers: need dense
        L=[l for l in vis(*ps) if len(l[3])>40]; x0=sorted(l[1] for l in L)[len(L)//6]; x1=sorted(l[2] for l in L)[5*len(L)//6]
        lo=ys[len(ys)//50]; hi=ys[-1-len(ys)//50]
        if len(ys)<4: continue
        out.append((ps,x0-45,lo-45,x1+30,hi+45))
    return out
def render(k,fn,sc=0.95):
    b=blocks(k); sheet([('%s %d%s'%(k,ps[0],ps[1]),ps[0],x0,y0,x1,y1,sc) for ps,x0,y0,x1,y1 in b],fn,1130)
if __name__=='__main__':
    N=json.load(open(SITE))
    for i,k in enumerate(sys.argv[1:]):
        render(k,'w%d.png'%i); print('==',k); print('\n'.join(N[k]['paras']))
