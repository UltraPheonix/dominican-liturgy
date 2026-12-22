import sys
from PIL import Image
import subprocess
# mon.py OUT width p[:x0,y0,x1,y1] ...
out=sys.argv[1]; w=int(sys.argv[2]); ims=[]
import pymupdf
R=[(1,380),(381,701),(702,1030),(1031,1351),(1352,1665),(1666,1978),(1979,2192)]
for a in sys.argv[3:]:
    p,_,c=a.partition(':'); n=int(p); i=next(i for i,(x,y) in enumerate(R) if x<=n<=y)
    pg=pymupdf.open('/mnt/user-data/uploads/overnight/b1924/b1924_part%02d.pdf'%(i+1))[n-R[i][0]]
    r=pg.rect; x=[float(v) for v in c.split(',')] if c else [0,0,1,1]
    clip=pymupdf.Rect(r.x0+x[0]*r.width,r.y0+x[1]*r.height,r.x0+x[2]*r.width,r.y0+x[3]*r.height)
    px=pg.get_pixmap(dpi=200,clip=clip); im=Image.frombytes('RGB',(px.width,px.height),px.samples).convert('L')
    im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); ims.append(im)
W=sum(i.width for i in ims)+8*(len(ims)-1); H=max(i.height for i in ims); M=Image.new('L',(W,H),255); x=0
for i in ims: M.paste(i,(x,0)); x+=i.width+8
M.save(out); print(M.size)
