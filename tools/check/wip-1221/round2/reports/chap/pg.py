# pg.py N... : page N of the Caeremoniale 1869 -> img/c_NNN.png cropped to its text
import sys,pymupdf
from PIL import Image
import numpy as np
O='/tmp/qc/out/chap/img/'
d=pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/1869_Caeremoniale_juxta_ritum_OP_IA_Google_copy2.pdf')
for n in map(int,sys.argv[1:]):
    p=d[n+27-1]; pm=p.get_pixmap(dpi=int(1000/ (p.rect.width/72)),colorspace=pymupdf.csGRAY); im=Image.frombytes('L',(pm.width,pm.height),pm.samples)
    g=np.array(im)<110; ys=np.where(g.sum(1)>12)[0]; xs=np.where(g.sum(0)>12)[0]
    im=im.crop((max(0,xs[0]-10),max(0,ys[0]-10),min(im.width,xs[-1]+10),min(im.height,ys[-1]+10)))
    f=O+'c_%03d.png'%n; im.save(f); print(f,im.size)
