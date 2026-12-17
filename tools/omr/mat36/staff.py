# staff.py: the staves of a book page (half of a spread), deskewed, with the line's place followed along x
import numpy as np, subprocess, sys, os
from PIL import Image
from scipy import ndimage as nd
PDF='/mnt/user-data/uploads/overnight/pdfs/matutinum_1936.pdf'
def half(n,s,dpi=300,pdf=PDF):
    o='/tmp/omr36/pg%04d'%n
    if not os.path.exists(o+'.png'): subprocess.run(['pdftoppm','-r',str(dpi),'-f',str(n),'-l',str(n),'-gray','-png','-singlefile',pdf,o])
    c='%s_%d.npy'%(o,s)
    if os.path.exists(c): return np.load(c),0.
    im=Image.open(o+'.png').convert('L'); w,h=im.size; im=im.crop((0 if s==0 else w//2,0,w//2 if s==0 else w,h))
    def score(a):
        t=im.resize((im.width//3,im.height//3)).rotate(a,fillcolor=255); r=(np.array(t)<128).sum(1).astype(float); return ((r[1:]-r[:-1])**2).sum()
    A=max(np.arange(-2,2.01,.1),key=score); A=max(np.arange(A-.1,A+.11,.025),key=score)
    R=np.array(im.rotate(A,fillcolor=255,resample=Image.BICUBIC))<128; np.save(c,R); return R,A
def staves(B,sp=31.2,want=None):
    """comb of four lines, followed from window to window (the paper is warped)"""
    h,w=B.shape; L=nd.binary_opening(B,np.ones((1,28))).astype(float); st=40; xs=list(range(20,w,st)); H=np.zeros((len(xs),h))
    for i,x in enumerate(xs): H[i]=L[:,max(0,x-30):x+30].mean(1)
    H=nd.maximum_filter1d(H,3,axis=1); best=np.zeros_like(H); bs=np.zeros_like(H)
    for q in np.arange(sp-1.2,sp+1.3,.4):
        R=np.zeros_like(H); n=np.zeros_like(H)
        for k in range(4):
            d=int(round(k*q)); R[:,:h-d]+=H[:,d:]; n[:,:h-d]+=H[:,d:]>.5
        R=np.where(n>=3,R,0); m=R>best; best[m]=R[m]; bs[m]=q
    D=np.zeros_like(best); P=np.zeros(best.shape,int); D[0]=best[0]
    for i in range(1,len(xs)):
        c=np.stack([np.roll(D[i-1],d)-abs(d)*.15 for d in (-2,-1,0,1,2)]); a=c.argmax(0); D[i]=c.max(0)+best[i]; P[i]=a-2
    E=D[-1].copy(); out=[]
    while len(out)<14:
        y=int(E.argmax())
        if E[y]<len(xs)*4*.42: break
        ys=[y]
        for i in range(len(xs)-1,0,-1): y=y-P[i][y]; ys.append(y)
        ys=ys[::-1]; a=max(0,min(ys[-1]-110,ys[-1]-110)); E[max(0,ys[-1]-125):ys[-1]+125]=0
        if any(abs(ys[len(ys)//2]-o['ys'][len(ys)//2])<110 for o in out): continue
        sc=[best[i][ys[i]] for i in range(len(xs))]; on=[i for i,v in enumerate(sc) if v>2.2]; q=float(np.median([bs[i][ys[i]] for i in on])) if on else sp
        out.append({'ys':ys,'xs':xs,'sp':q,'x0':xs[on[0]]-30,'x1':xs[on[-1]]+30})
    return sorted(out,key=lambda o:o['ys'][len(xs)//2])
def yl(S,k,x):
    """y of line k (0 top) at x"""
    return np.interp(x,S['xs'],S['ys'])+k*S['sp']
if __name__=='__main__':
    for p in map(int,sys.argv[1:]):
        for s in (0,1):
            B,a=half(p,s); S=staves(B); print(p,s,round(a,2),len(S),[(x['ys'][0],round(x['sp'],1),x['x0'],x['x1']) for x in S])
