import sys,os,subprocess
from PIL import Image,ImageDraw
from mfind import find
def img(p):
    f='/tmp/qc/out/lat54/w/mm_%d.png'%p
    if not os.path.exists(f): subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-r','200','-png','-singlefile','/mnt/user-data/uploads/overnight/pdfs/martyrologium_1925.pdf',f[:-4]])
    return Image.open(f)
def lines(items,out):
    # items: (page,word)
    ims=[]
    for p,w in items:
        r=find(p,w)
        if not r: print('nf',p,w); continue
        pp,x,y,ww,h,t=r[0]; im=img(pp); s=im.size[0]/5233.0
        x0=max(0,int((x-900)*s)); x1=int((x+ww+900)*s); y0=max(0,int((y-60)*s)); y1=int((y+h+90)*s)
        c=im.crop((x0,y0,x1,y1)); d=ImageDraw.Draw(c); ims.append((w,c))
    if not ims: return
    W=max(c.size[0] for _,c in ims); H=sum(c.size[1]+14 for _,c in ims)
    can=Image.new('RGB',(W,H),'white'); yy=0
    for w,c in ims: can.paste(c,(0,yy)); yy+=c.size[1]+14
    can.save(out); print(out,can.size)
if __name__=='__main__':
    its=[(int(a.split(':')[0]),a.split(':')[1]) for a in sys.argv[2:]]
    lines(its,sys.argv[1])
