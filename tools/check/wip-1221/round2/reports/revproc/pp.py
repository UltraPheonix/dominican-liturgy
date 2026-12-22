# pp.py PAGE [a|b|full] width -> tmp/pPAGE.png  (1913 page cropped)
import sys,pymupdf,numpy as np
from PIL import Image
d=pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/1913_Processionarium_Cormier.pdf')
n=int(sys.argv[1]); part=sys.argv[2] if len(sys.argv)>2 else 'full'; W=int(sys.argv[3]) if len(sys.argv)>3 else 900
pm=d[n+15].get_pixmap(dpi=220,colorspace=pymupdf.csGRAY); im=Image.frombytes('L',(pm.width,pm.height),pm.samples)
g=np.array(im)<128; ys=np.where(g.sum(1)>40)[0]; xs=np.where(g.sum(0)>40)[0]; im=im.crop((max(0,xs[0]-6),max(0,ys[0]-6),xs[-1]+6,ys[-1]+6))
h=im.height
if part=='a': im=im.crop((0,0,im.width,h//2+20))
if part=='b': im=im.crop((0,h//2-20,im.width,h))
im=im.resize((W,int(im.height*W/im.width)),Image.LANCZOS); im.save('tmp/p%d%s.png'%(n,part if part!='full' else '')); print(im.size)
