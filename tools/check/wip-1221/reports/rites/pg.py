# pg.py 1913|1930 N... -> img/pr13_NNNx.png or pr30_...: page N of the printed book, cropped to its frame at native scale, top half a, lower half b
import sys,pymupdf
from PIL import Image
import numpy as np
P='/mnt/user-data/uploads/overnight/pdfs/'
b=sys.argv[1]; O='/tmp/qc/out/rites/img/'
d=pymupdf.open(P+('1913_Processionarium_Cormier.pdf' if b=='1913' else '1930_Processionarium.pdf'))
for n in map(int,sys.argv[2:]):
    if b=='1913': p=d[n+16-1]; clip=p.rect; dpi=283
    else:
        k=(n+26)//2; p=d[k-1]; r=p.rect; left=n%2==0
        clip=pymupdf.Rect(r.x0+(0.09 if left else .5)*r.width,r.y0,r.x0+(.5 if left else .92)*r.width,r.y1); dpi=170
    pm=p.get_pixmap(dpi=dpi,clip=clip,colorspace=pymupdf.csGRAY); im=Image.frombytes('L',(pm.width,pm.height),pm.samples)
    g=np.array(im)<128; ys=np.where(g.sum(1)>60)[0]; xs=np.where(g.sum(0)>60)[0]
    im=im.crop((max(0,xs[0]-8),max(0,ys[0]-8),min(im.width,xs[-1]+8),min(im.height,ys[-1]+8)))
    f=O+'pr%s_p%03d'%(b[2:],n); im.save(f+'.png'); h=im.height
    im.crop((0,0,im.width,h//2+35)).save(f+'a.png'); im.crop((0,h//2-35,im.width,h)).save(f+'b.png'); print(f,im.size)
