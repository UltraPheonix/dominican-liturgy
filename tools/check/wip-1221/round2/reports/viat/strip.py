# strip.py out width  book:pdf:x0,y0,x1,y1 ...   stacks crops
import sys,pymupdf
from PIL import Image
import io
exec(open('brv.py').read().split("if __name__")[0])
P={'13':'/mnt/user-data/uploads/overnight/pdfs/1913_Processionarium_Cormier.pdf','30':'/mnt/user-data/uploads/overnight/pdfs/1930_Processionarium.pdf'}
def crop(b,n,c,w):
    if b in('09','24'): p=page(b,n)
    else: p=pymupdf.open(P[b])[n-1]
    r=p.rect; q=pymupdf.Rect(r.x0+c[0]*r.width,r.y0+c[1]*r.height,r.x0+c[2]*r.width,r.y0+c[3]*r.height)
    z=w/q.width; pm=p.get_pixmap(matrix=pymupdf.Matrix(z,z),clip=q,colorspace=pymupdf.csGRAY); return Image.open(io.BytesIO(pm.tobytes('png')))
o,w=sys.argv[1],int(sys.argv[2]); L=[]
for a in sys.argv[3:]:
    b,n,c=a.split(':'); L.append(crop(b,int(n),[float(x) for x in c.split(',')],w))
H=sum(i.size[1]+14 for i in L); im=Image.new('L',(w,H),128); y=0
for i in L: im.paste(i,(0,y)); y+=i.size[1]+14
im.save('img/'+o+'.png'); print(im.size)
