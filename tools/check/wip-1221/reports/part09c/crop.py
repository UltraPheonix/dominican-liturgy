import sys,pymupdf,glob
from PIL import Image
f=glob.glob('/mnt/user-data/uploads/black-and-white version/*prior*')[0]; D=pymupdf.open(f)
out=sys.argv[1]; ims=[]
for a in sys.argv[2:]:
    n,x0,y0,x1,y1=[float(v) for v in a.split(',')]; p=D[int(n)-1]; r=p.rect
    c=pymupdf.Rect(r.x0+x0*r.width,r.y0+y0*r.height,r.x0+x1*r.width,r.y0+y1*r.height)
    px=p.get_pixmap(dpi=170,clip=c); im=Image.frombytes('RGB',(px.width,px.height),px.samples); ims.append(im)
W=1500; x=y=h=0; pos=[]
for im in ims:
    if x+im.width>W: x=0;y+=h+12;h=0
    pos.append((x,y)); x+=im.width+12; h=max(h,im.height)
C=Image.new('RGB',(W,y+h),'white')
for im,p in zip(ims,pos): C.paste(im,p)
C.save(out); print(C.size)
