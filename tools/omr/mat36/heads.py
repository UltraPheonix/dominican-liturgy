import sys, numpy as np
from scipy import ndimage as nd
from staff import *
def clean(B,S):
    h,w=B.shape; a=int(min(S['ys'])-3.2*S['sp']); b=int(max(S['ys'])+6.2*S['sp']); a=max(0,a); C=B[a:b].copy()
    for k in range(4):
        for x in range(w):
            y=yl(S,k,x)-a
            y0=int(round(y)); 
            for yy in (y0,y0-1,y0+1,y0-2,y0+2,y0-3,y0+3):
                if 0<=yy<C.shape[0] and C[yy,x]: break
            else: continue
            t=yy
            while t>0 and C[t-1,x]: t-=1
            u=yy
            while u<C.shape[0]-1 and C[u+1,x]: u+=1
            if u-t+1<=7: C[t:u+1,x]=False
    return C,a
def blobs(C,lo=None,hi=None):
    hl,hn=nd.label(~C); sz=np.bincount(hl.ravel()); F=(sz<=32)[hl]&(hl>0); f14=(sz<=14)[hl]&(hl>0)
    if hi is not None: F[:lo]=f14[:lo]; F[hi:]=f14[hi:]
    C=C|F      # specks of white inside a head
    O=nd.binary_opening(C,np.ones((8,8))); lab,n=nd.label(O); out=[]
    for i,sl in enumerate(nd.find_objects(lab),1):
        m=lab[sl]==i; out.append((sl[1].start,sl[1].stop,sl[0].start,sl[0].stop,int(m.sum())))
    return O,sorted(out)
if __name__=='__main__':
    p,s,k=map(int,sys.argv[1:4]); B,_=half(p,s); SS=staves(B); S=SS[k]; C,a=clean(B,S); O,b=blobs(C)
    for x0,x1,y0,y1,ar in b: yc=(y0+y1)/2+a; xc=(x0+x1)/2; pos=(yl(S,3,xc)-yc)/(S['sp']/2); print(x0,x1-x0,y1-y0,ar,round(pos,2))
    Image.fromarray(np.where(np.vstack([B[a:a+C.shape[0]],C,O]),0,255).astype('uint8')).save('/tmp/omr36/h.png')
