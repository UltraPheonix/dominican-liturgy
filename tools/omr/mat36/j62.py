"""j62.py: the Jandel 1862 type (big clean squares): heads -> pitches, touching heads = one syllable"""
import sys,re,numpy as np,pymupdf
from PIL import Image
from scipy import ndimage as nd
from staff import staves,yl
import asm
PDFJ={1:'/mnt/user-data/uploads/overnight/wip/ven/antiphonarium-1862-jandel-t1.pdf',2:'/mnt/user-data/uploads/overnight/wip/ven/antiphonarium-1862-jandel-t2.pdf'}
def page(t,n,dpi=250):
    pm=pymupdf.open(PDFJ[t])[n-1].get_pixmap(dpi=dpi); im=Image.frombytes('RGB',(pm.width,pm.height),pm.samples).convert('L')
    def score(a):
        r=(np.array(im.resize((im.width//3,im.height//3)).rotate(a,fillcolor=255))<128).sum(1).astype(float); return ((r[1:]-r[:-1])**2).sum()
    A=max(np.arange(-1.5,1.51,.1),key=score); return np.array(im.rotate(A,fillcolor=255,resample=Image.BICUBIC))<128
def rows(B):
    out=[]
    for S in staves(B):
        a=int(min(S['ys'])-40); b=int(max(S['ys'])+3*S['sp']+45); C=B[max(0,a):b]; a=max(0,a)
        O=nd.binary_opening(C,np.ones((17,17))); lab,n=nd.label(O); G=[]
        for i,sl in enumerate(nd.find_objects(lab),1):
            x0,x1,y0,y1=sl[1].start,sl[1].stop,sl[0].start,sl[0].stop; xc=(x0+x1)/2; p=(yl(S,3,xc)-a-(y0+y1)/2)/(S['sp']/2)
            if not -2.6<p<8.6: continue
            G.append([x0,x1,p,y1-y0])
        # bars: long thin upright strokes not touching a head
        V=nd.binary_opening(C,np.ones((int(S['sp']*1.5),1))); V&=~nd.binary_dilation(O,np.ones((3,11))); lb,m=nd.label(V); bars=[]
        for sl in nd.find_objects(lb):
            h=sl[0].stop-sl[0].start
            if sl[1].stop-sl[1].start<=9 and h>S['sp']*1.2 and not any(g[0]-9<=sl[1].start<=g[1]+9 for g in G) and sl[1].start>S['x0']+60 and sl[1].start<S['x1']-12: bars.append((sl[1].start,h/S['sp']))
        out.append((S,sorted(G),sorted(bars)))
    return out
L='abcdefghijklmnop'
def seq(B,off=3):
    for k,(S,G,bars) in enumerate(rows(B)):
        ev=[(g[0],'n',g) for g in G]+[(b[0],'b',b) for b in bars]; s='';last=None
        for x,t,v in sorted(ev,key=lambda e:e[0]):
            if t=='b': s+=' |%.1f@%d '%(v[1],x); last=None; continue
            r=round(v[2]); c=L[r+off]+('!' if abs(v[2]-r)>.3 else '')+('#%d'%(v[1]-v[0]) if not 19<=v[1]-v[0]<=32 or v[3]>32 else '')
            s+=('' if last is not None and v[0]-last<=5 else ' ')+c; last=v[1]
        yield k,S['x0'],S['x1'],s
if __name__=='__main__':
    t=int(sys.argv[1])
    for n in map(int,sys.argv[2:]):
        B=page(t,n); print('== p',n,B.shape)
        for k,a,b,s in seq(B): print(k,s)
