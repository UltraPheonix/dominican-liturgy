# z.py NAME spec... ; spec = YEAR:PAGE:x0,y0,x1,y1 (fractions of the framed page as shown by pp.py) stacked, width 1500
import sys,pymupdf,numpy as np
from PIL import Image
P='/mnt/user-data/uploads/overnight/pdfs/'; D={}; C={}
def page(b,n):
    if (b,n) in C: return C[b,n]
    d=D.setdefault(b,pymupdf.open(P+('1913_Processionarium_Cormier.pdf' if b=='1913' else '1930_Processionarium.pdf')))
    if b=='1913': p=d[n+15]; clip=p.rect
    else:
        k=(n+26)//2; p=d[k-1]; r=p.rect; left=n%2==0
        clip=pymupdf.Rect(r.x0+(0.09 if left else .5)*r.width,r.y0,r.x0+(.5 if left else .92)*r.width,r.y1)
    pm=p.get_pixmap(dpi=284 if b=='1913' else 244,clip=clip,colorspace=pymupdf.csGRAY); im=Image.frombytes('L',(pm.width,pm.height),pm.samples)
    g=np.array(im)<128; ys=np.where(g.sum(1)>60*(1.0))[0]; xs=np.where(g.sum(0)>60)[0]
    C[b,n]=im.crop((max(0,xs[0]-8),max(0,ys[0]-8),min(im.width,xs[-1]+8),min(im.height,ys[-1]+8))); return C[b,n]
W=int(__import__('os').environ.get('W',1500)); ims=[]
for s in sys.argv[2:]:
    b,n,r=s.split(':'); im=page(b,int(n)); x0,y0,x1,y1=map(float,r.split(',')); c=im.crop((int(x0*im.width),int(y0*im.height),int(x1*im.width),int(y1*im.height))); ims.append(c.resize((W,int(c.height*W/c.width)),Image.LANCZOS))
o=Image.new('L',(W,sum(i.height+12 for i in ims)),200); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height+12
o.save('img/z_%s.png'%sys.argv[1]); print(o.size)
