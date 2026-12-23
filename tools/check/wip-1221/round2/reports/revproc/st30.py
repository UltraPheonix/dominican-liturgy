# st30.py PAGE : short strokes of a page of 1930, extents against the staff lines (skew followed locally)
import sys,pymupdf,numpy as np
from PIL import Image
n=int(sys.argv[1]); d=pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/1930_Processionarium.pdf');k=(n+26)//2;p=d[k-1];r=p.rect;left=n%2==0
a=(0.09 if left else .5)*r.width;b=(.5 if left else .92)*r.width
pm=p.get_pixmap(dpi=int(2400/((b-a)/72)),clip=pymupdf.Rect(r.x0+a,r.y0,r.x0+b,r.y1),colorspace=pymupdf.csGRAY)
g=np.frombuffer(pm.samples,np.uint8).reshape(pm.height,pm.stride)[:,:pm.width]<128
H,W=g.shape
def lines(x,y0,y1):   # rows of long horizontal ink around x
    xa,xb=max(0,x-60),min(W,x+60); s=g[y0:y1,xa:xb]
    # follow small skew: use 3 shears
    best=None
    for sh in np.linspace(-.05,.05,21):
        off=np.round((np.arange(xa,xb)-x)*sh).astype(int); m=np.zeros(y1-y0)
        for i,o in enumerate(off): m+=np.roll(s[:,i],-o)
        m/= (xb-xa); v=np.sort(m)[-24:].sum()
        if best is None or v>best[0]: best=(v,m)
    m=best[1]; ys=np.where(m>.62)[0]; out=[]
    for y in ys:
        if out and y-out[-1][-1]<=3: out[-1].append(y)
        else: out.append([y])
    return [np.mean(o)+y0 for o in out]
# vertical thin runs
res=[]
for x in range(20,W-20):
    col=g[:,x]; 
    dd=np.diff(np.concatenate([[0],col.astype(int),[0]])); st=np.where(dd==1)[0]; en=np.where(dd==-1)[0]
    for s,e in zip(st,en):
        if 50<=e-s<=190: res.append((x,s,e))
res.sort(key=lambda t:(t[1]//60,t[0])); used=[]
for x,s,e in res:
    for u in used:
        if abs(u[0]-x)<=7 and abs(u[1]-s)<12 and abs(u[2]-e)<12: u[3]+=1; u[0]=x; break
    else: used.append([x,s,e,1])
out=[]
for x,s,e,w in used:
    if w>9 or w<2: continue
    # thin: no ink 8px left/right along most of it
    c=(g[s+6:e-6,max(0,x-w-12)]|g[s+6:e-6,min(W-1,x+12)]).mean()
    if c>.35: continue
    L=lines(x,max(0,s-150),min(H,e+150))
    # choose four equally spaced lines
    bestq=None
    for i in range(len(L)):
        q=[L[i]]
        for y in L[i+1:]:
            if 34<y-q[-1]<62: q.append(y)
        if len(q)>=4:
            q=q[:4]
            if q[0]-60<s and e<q[3]+60: bestq=q
    if not bestq: continue
    q=bestq; sp=(q[3]-q[0])/3; pos=lambda y:1+(q[3]-y)/sp*2
    out.append((int(q[0])//40,int(x/2400*900),round(pos(e),1),round(pos(s),1)))
for o in sorted(out): print('staff y~%d x=%d [%.1f-%.1f]'%(o[0]*40*900/2400,o[1],o[2],o[3]))
