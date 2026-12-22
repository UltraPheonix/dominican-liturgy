# pp.py 1913|1930 P1 P2 : two printed pages side by side, cropped to the text -> img/pp_YYYY_P1.png
import sys,pymupdf,numpy as np
from PIL import Image
P='/mnt/user-data/uploads/overnight/pdfs/'; b=sys.argv[1]
d=pymupdf.open(P+('1913_Processionarium_Cormier.pdf' if b=='1913' else '1930_Processionarium.pdf')); ims=[]
W=int(sys.argv[4]) if len(sys.argv)>4 else 960
for n in map(int,sys.argv[2:4]):
    if b=='1913': p=d[n+15]; clip=p.rect
    else:
        k=(n+26)//2; p=d[k-1]; r=p.rect; left=n%2==0
        clip=pymupdf.Rect(r.x0+(0.09 if left else .5)*r.width,r.y0,r.x0+(.5 if left else .92)*r.width,r.y1)
    pm=p.get_pixmap(dpi=284 if b=='1913' else 200,clip=clip,colorspace=pymupdf.csGRAY); im=Image.frombytes('L',(pm.width,pm.height),pm.samples)
    g=np.array(im)<128; ys=np.where(g.sum(1)>60)[0]; xs=np.where(g.sum(0)>60)[0]
    im=im.crop((max(0,xs[0]-8),max(0,ys[0]-8),min(im.width,xs[-1]+8),min(im.height,ys[-1]+8)))
    ims.append(im.resize((W,int(im.height*W/im.width)),Image.LANCZOS))
o=Image.new('L',(2*W+10,max(i.height for i in ims)),255); o.paste(ims[0],(0,0)); o.paste(ims[1],(W+10,0)); f='img/pp_%s_%s.png'%(b,sys.argv[2]); o.save(f); print(f,o.size)
