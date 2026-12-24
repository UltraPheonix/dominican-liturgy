"""st50.py: the staves of a page of the Graduale of 1950: the four lines (following the bend of the paper), notes by place on the staff"""
import sys,pickle,os,numpy as np,cv2,pymupdf
D={}
def img(v,p):
    if v not in D: D[v]=pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/graduale_1950_%d.pdf'%v)
    pg=D[v][p-1]; m=pg.get_pixmap(matrix=pymupdf.Matrix(1990/pg.rect.width,1990/pg.rect.width),colorspace=pymupdf.csGRAY)
    return np.frombuffer(m.samples,np.uint8).reshape(m.height,m.stride)[:,:m.width].copy()
def lmask(a):
    b=(a<150).astype(np.uint8); return cv2.morphologyEx(cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((1,9),np.uint8)),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_RECT,(41,1)))
def deskew(a):
    L=lmask(a); h,w=L.shape; B=40; n=w//B; C=np.stack([L[:,k*B:k*B+B].sum(1) for k in range(n)],1).astype(np.float32); best=(-1,0)
    for m in np.arange(-.016,.0161,.0005):
        q=np.zeros(h,np.float32)
        for k in range(int(.06*n),int(.94*n)): q+=np.roll(C[:,k],-int(round(m*(k*B-w/2))))
        z=float((q**2).sum())
        if z>best[0]: best=(z,m)
    m=best[1]; M=np.float32([[1,0,0],[-m,1,m*w/2]]); return cv2.warpAffine(a,M,(w,h),borderValue=255),m
def staves(a):
    S=staves0(a); h,w=a.shape; ys=[270]+[y for s in S for y in (s['ys'][0]-60,s['ys'][3]+60)]+[h-300]; add=[]
    for k in range(0,len(ys),2):
        y0,y1=ys[k],ys[k+1]
        if y1-y0<260: continue
        c=a[max(0,y0):y1]; b,m=deskew(c)
        for s in staves0(b,.3):
            X=np.linspace(*s['lim'],40); of=np.polyval(s['P'],X)+m*(X-w/2); add.append(dict(ys=[y+y0 for y in s['ys']],P=np.polyfit(X,of,3),lim=s['lim'],x0=s['x0'],x1=s['x1']))
    return sorted(S+add,key=lambda s:s['ys'][0])
def staves0(a,mn=.3):
    """list of dict(x0,x1,ys=function x-> 4 line heights as an array (nwin,4))"""
    h,w=a.shape; b=(a<150).astype(np.uint8)
    # only long flat strokes
    L=lmask(a)
    q=L[:,int(.08*w):int(.9*w)].sum(1).astype(float); q=np.convolve(q,np.ones(5)/1,'same')
    pk=[]; 
    for y in range(3,h-3):
        if q[y]==q[y-6 if y>6 else 0:y+7].max() and q[y]>.30*w and (not pk or y-pk[-1]>8): pk.append(y)
    C=[]
    for i in range(len(pk)):
        for j2 in range(i+1,min(len(pk),i+4)):
            for j3 in range(j2+1,min(len(pk),j2+4)):
                for j4 in range(j3+1,min(len(pk),j3+4)):
                    y=[pk[i],pk[j2],pk[j3],pk[j4]]; g=np.diff(y)
                    if g.min()>=35 and g.max()<=47 and g.max()-g.min()<=5: z=sorted(q[k] for k in y); C.append((z[0]*2+z[1],y))
    S=[]
    for z,y in sorted(C,reverse=True):
        if all(y[0]>u[3]+20 or y[3]<u[0]-20 for u in S) and z>1.1*w: S.append(y)
    S.sort()
    out=[]
    for ys in S:
        W=np.arange(int(.05*w),int(.95*w),60); off=[]
        cols=[]
        for x in W:
            best=(-1,0)
            for d in range(-9,10):
                z=sum(int(L[y+d-1:y+d+2,x:x+60].sum()) for y in ys if 0<y+d<h-2)
                z-=abs(d)*2
                if z>best[0]: best=(z,d)
            off.append(best[1] if best[0]>60 else None); cols.append(best[0])
        # smooth the bend
        X=np.array([x+30 for x,o in zip(W,off) if o is not None]); O=np.array([o for o in off if o is not None],float)
        if len(X)<4: continue
        P=np.polyfit(X,O,3); r=np.abs(np.polyval(P,X)-O); X2,O2=X[r<4],O[r<4]; P=np.polyfit(X2,O2,3) if len(X2)>5 else P
        # extent: where at least three of the lines are drawn
        d=np.zeros(w); xs=np.arange(w); of=np.polyval(P,np.clip(xs,X.min(),X.max()))
        for y in ys:
            yy=np.clip((y+of).round().astype(int),2,h-3); d+=np.maximum.reduce([L[yy+e,xs] for e in (-2,-1,0,1,2)])
        on=np.where(np.convolve((d>=3).astype(float),np.ones(41)/41,'same')>.6)[0]
        if len(on)<200: continue
        out.append(dict(ys=ys,P=P,lim=(X.min(),X.max()),x0=int(on[0]),x1=int(on[-1])))
    return out
def flat(a,s,up=110,dn=110):
    """the staff straightened: line spacing 40, third... lines at y=up+0,40,80,120 (top to bottom)"""
    h,w=a.shape; xs=np.arange(w,dtype=np.float32); of=np.polyval(s['P'],np.clip(xs,*s['lim'])).astype(np.float32); ys=s['ys']; sp=(ys[3]-ys[0])/3
    r=(np.arange(up+120+dn,dtype=np.float32)-up)/40*sp+ys[0]
    my=r[:,None]+of[None,:]; mx=np.repeat(xs[None,:],len(r),0); return cv2.remap(a,mx,my.astype(np.float32),cv2.INTER_LINEAR,borderValue=255)
if __name__=='__main__':
    v,p=int(sys.argv[1]),int(sys.argv[2]); a,t=deskew(img(v,p)); S=staves(a); print(t,len(S),[(s['ys'],s['x0'],s['x1']) for s in S])
    F=[flat(a,s) for s in S]; cv2.imwrite('/tmp/qc/r/g1.png',cv2.resize(np.vstack([np.vstack([f,np.full((8,f.shape[1]),90,np.uint8)]) for f in F[:5]]),None,fx=.75,fy=.75))
