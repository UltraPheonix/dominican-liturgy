import sys
import numpy as np
from pg import pic
from PIL import Image
def ink(im):
    a=np.asarray(im)<128; c=a.sum(0); r=a.sum(1); H,W=a.shape
    X=np.where(c>H*.008)[0]; Y=np.where(r>W*.008)[0]
    return (X[0]/W if len(X) else .1,(Y[0]/H if len(Y) else .05),X[-1]/W,Y[-1]/H)
def two(ns,out,b='m',w=745,half=None):
    I=[]
    for n in ns:
        h=None
        if isinstance(n,str): h=n[-1]; n=int(n[:-1])
        base=(0,0,1,1) if not h else ((0.02,0,.5,1) if h=='L' else (.5,0,.98,1))
        s=pic(b,n,base,600); x0,y0,x1,y1=ink(s); bw=base[2]-base[0]
        x0=max(0,x0-.05 if b=='m' else x0-.01); x1=min(1,x1+.05 if b=='m' else x1+.01); y0=max(0,y0-.01); y1=min(1,y1+.012)
        I.append(pic(b,n,(base[0]+x0*bw,y0,base[0]+x1*bw,y1),w))
    S=Image.new('L',(sum(i.width for i in I)+10*(len(I)-1),max(i.height for i in I)),255); x=0
    for i in I: S.paste(i,(x,0)); x+=i.width+10
    S.save(out); print(out,S.size)
if __name__=='__main__': two([int(x) for x in sys.argv[2:]],sys.argv[1])
