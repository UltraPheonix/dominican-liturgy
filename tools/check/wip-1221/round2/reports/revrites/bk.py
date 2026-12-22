# bk.py 09|24 width pdf[:x0,y0,x1,y1] ...   pictures of the two Breviaries
import pymupdf,glob,sys
def page(b,n):
    if b=='24':
        R=[(1,380),(381,701),(702,1030),(1031,1351),(1352,1665),(1666,1978),(1979,2192)]
        i=next(i for i,(x,y) in enumerate(R) if x<=n<=y); return pymupdf.open('/mnt/user-data/uploads/overnight/b1924/b1924_part%02d.pdf'%(i+1))[n-R[i][0]]
    return pymupdf.open(glob.glob('/mnt/user-data/uploads/black-and-white version/*prior*')[0])[n-1]
b=sys.argv[1]; w=int(sys.argv[2])
for a in sys.argv[3:]:
    q=a.split(':'); n=int(q[0]); c=tuple(float(x) for x in q[1].split(',')) if len(q)>1 else (0,0,1,1)
    p=page(b,n); r=p.rect; k=pymupdf.Rect(r.x0+c[0]*r.width,r.y0+c[1]*r.height,r.x0+c[2]*r.width,r.y0+c[3]*r.height); z=w/k.width
    o='img/b%s_%d%s.png'%(b,n,'' if len(q)<2 else '_'+'_'.join('%d'%(100*x) for x in c)); p.get_pixmap(matrix=pymupdf.Matrix(z,z),clip=k,colorspace=pymupdf.csGRAY).save(o); print(o)
