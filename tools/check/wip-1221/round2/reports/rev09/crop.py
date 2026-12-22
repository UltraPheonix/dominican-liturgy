# crop.py OUT v:page:x0,y0,x1,y1 ... -> montage side by side
import pymupdf,glob,sys
from PIL import Image
P={}
def pg(v,n):
    if v not in P: P[v]=pymupdf.open(glob.glob('/mnt/user-data/uploads/black-and-white version/*%s*'%('prior' if v=='1' else 'posterior'))[0])
    return P[v][n-1]
ims=[]
for a in sys.argv[2:]:
    v,n,b=a.split(':'); x=[float(q) for q in b.split(',')]
    p=pg(v,int(n)); r=p.rect; c=pymupdf.Rect(r.x0+x[0]*r.width,r.y0+x[1]*r.height,r.x0+x[2]*r.width,r.y0+x[3]*r.height)
    m=p.get_pixmap(dpi=190,clip=c); ims.append(Image.frombytes('RGB',(m.width,m.height),m.samples))
# columns up to 3 per row
k=3; rows=[ims[i:i+k] for i in range(0,len(ims),k)]
W=max(sum(i.width+8 for i in r) for r in rows); H=sum(max(i.height for i in r)+8 for r in rows)
o=Image.new('RGB',(W,H),(200,60,60)); y=0
for r in rows:
    x=0
    for i in r: o.paste(i,(x,y)); x+=i.width+8
    y+=max(i.height for i in r)+8
o.save(sys.argv[1]); print(o.size)
