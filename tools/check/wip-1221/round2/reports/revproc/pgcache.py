import os,subprocess,glob,sys,numpy as np
from PIL import Image
sys.path.insert(0,'/home/claude/dominican-liturgy/tools/pdfomr')
from m39app import staves,deskew
T='/tmp/qc/out/revproc/tmp/'
def page(pp,ed='13'):
    f=T+'pg%s_%03d.png'%(ed,pp)
    if os.path.exists(f): return np.array(Image.open(f))
    if ed=='13':
        pg=pp+16; b=T+'raw%d'%os.getpid()
        subprocess.run(['pdfimages','-f',str(pg),'-l',str(pg),'-png','/mnt/user-data/uploads/overnight/pdfs/1913_Processionarium_Cormier.pdf',b],check=True)
        fs=glob.glob(b+'-*.png'); g0=Image.open(max(fs,key=lambda x:Image.open(x).size[0])).convert('L'); g0.load()
        for x in fs: os.remove(x)
        im=g0.resize((int(g0.width*1.5),int(g0.height*1.5)),Image.LANCZOS)
    else:
        import pymupdf
        d=pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/1930_Processionarium.pdf'); p=d[(pp+26)//2-1]; r=p.rect; left=pp%2==0
        c=pymupdf.Rect(r.x0+(.085 if left else .5)*r.width,r.y0,r.x0+(.5 if left else .925)*r.width,r.y1)
        pm=p.get_pixmap(dpi=int(72*2600/c.width),clip=c,colorspace=pymupdf.csGRAY); im=Image.frombytes('L',(pm.width,pm.height),pm.samples)
    g,a=deskew(np.array(im).astype(float)); g=np.clip(g,0,255).astype(np.uint8); g=(g//32)*32+16*(g>=0); Image.fromarray(g.astype(np.uint8)).save(f,optimize=True)
    return g.astype(np.uint8)
