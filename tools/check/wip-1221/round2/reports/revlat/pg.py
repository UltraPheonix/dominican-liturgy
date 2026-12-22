"""pg.py BOOK PAGE OUT [x0 y0 x1 y1] [width]: BOOK m (1890 clean copy, IA), j (1890 Joseph's copy, spreads), 25 (1925 spreads), 1909.1, 1909.2, 1924"""
import sys,pymupdf,glob
def doc(b,n):
    if b=='m': return '/tmp/mart/m.pdf',n-1
    if b=='j': return '/mnt/user-data/uploads/overnight/pdfs/martyrologium_1890.pdf',n-1
    if b=='25': return '/mnt/user-data/uploads/overnight/pdfs/martyrologium_1925.pdf',n-1
    if b=='1924':
        R=[(1,380),(381,701),(702,1030),(1031,1351),(1352,1665),(1666,1978),(1979,2192)]
        i=next(i for i,(x,y) in enumerate(R) if x<=n<=y); return '/mnt/user-data/uploads/overnight/b1924/b1924_part%02d.pdf'%(i+1),n-R[i][0]
    return glob.glob('/mnt/user-data/uploads/black-and-white version/*%s*'%('prior' if b[-1]=='1' else 'posterior'))[0],n-1
D={}
def pic(b,n,box=(0,0,1,1),width=1000):
    f,i=doc(b,n); d=D.setdefault(f,None) or pymupdf.open(f); D[f]=d; p=d[i]; r=p.rect
    c=pymupdf.Rect(r.x0+box[0]*r.width,r.y0+box[1]*r.height,r.x0+box[2]*r.width,r.y0+box[3]*r.height)
    z=width/c.width; from PIL import Image
    px=p.get_pixmap(matrix=pymupdf.Matrix(z,z),clip=c,colorspace=pymupdf.csGRAY); return Image.frombytes('L',(px.width,px.height),px.samples)
if __name__=='__main__':
    a=sys.argv; bx=[float(x) for x in a[4:8]] if len(a)>7 else (0,0,1,1); w=int(a[8]) if len(a)>8 else 1000
    im=pic(a[1],int(a[2]),bx,w); im.save(a[3]); print(im.size)
