# heads of the 1930 staves: the page is cut into columns and each staff straightened by following its lines; then heads.py's reader. usage: h30.py PAGE
import sys,os,numpy as np,pymupdf
sys.path.insert(0,'/home/claude/dominican-liturgy/tools/pdfomr')
from PIL import Image
import heads as H
P='/mnt/user-data/uploads/overnight/pdfs/1930_Processionarium.pdf'; d=pymupdf.open(P)
def page(n):
    k=(n+26)//2; p=d[k-1]; r=p.rect; left=n%2==0
    clip=pymupdf.Rect(r.x0+(0.09 if left else .5)*r.width,r.y0,r.x0+(.5 if left else .92)*r.width,r.y1)
    pm=p.get_pixmap(dpi=366,clip=clip,colorspace=pymupdf.csGRAY); return np.frombuffer(pm.samples,np.uint8).reshape(pm.height,pm.width).astype(float)
def comb(col,s,ys):   # score of four equal lines at y, y+s, y+2s, y+3s on the darkness profile col
    return sum(np.take(col,np.clip(ys+int(round(i*s)),0,len(col)-1)) for i in range(4))
def staves(g):
    hh,ww=g.shape; D=(g<140).astype(float)
    # long horizontal runs only: dark share in windows of 60 px
    from scipy import ndimage as ndi
    Rn=ndi.uniform_filter1d(D,61,axis=1); Rn=(Rn>.85).astype(float); Rn=ndi.uniform_filter1d(Rn,3,axis=0)
    out=[]
    mid=[int(ww*f) for f in (.5,.42,.58)]
    prof=Rn[:,int(ww*.4):int(ww*.7)].mean(1); best=[]
    S=np.arange(24,42,.5); ys=np.arange(hh)
    sc=np.array([comb(prof,s,ys) for s in S]); m=sc.max(0); a=sc.argmax(0)
    order=np.argsort(-m); used=np.zeros(hh,bool); c=[]
    for y in order:
        if m[y]<1.6: break
        if used[max(0,y-130):y+130].any(): continue
        used[y]=True; c.append((y,S[a[y]]))
    c.sort(); return c,Rn
def straight(g,Rn,y0,s):
    hh,ww=g.shape; W=ww; top=int(2.2*s); H0=int(s*3+4.6*s); out=np.full((H0,W),255.); ref=ww//2; Y=np.zeros(W)
    for rng in (range(ref,W,8),range(ref-8,-1,-8)):
        y=float(y0)
        for x in rng:
            col=Rn[:,max(0,x-30):x+30].mean(1); cand=np.arange(int(y)-4,int(y)+5); sc=comb(col,s,cand); 
            if sc.max()>1.2: y=.6*y+.4*cand[sc==sc.max()].mean()
            Y[x:x+8]=y
    for x in range(W):
        a=int(round(Y[x]))-top; seg=g[max(0,a):a+H0,x]; out[max(0,-a):max(0,-a)+len(seg),x]=seg
    return out,[top+s*i for i in range(4)]
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        g=page(n); c,Rn=staves(g); print('==',n,len(c))
        for i,(y,s) in enumerate(c):
            o,L=straight(g,Rn,y,s); hs,_=H.heads(o,L)
            print(i,' '.join(p if isinstance(p,str) else (chr(100+p) if 0<=p+3<26 else '?') for x,p,w,v in hs))
