import pymupdf,glob,sys
def page(b,n):
    if b=='24':
        R=[(1,380),(381,701),(702,1030),(1031,1351),(1352,1665),(1666,1978),(1979,2192)]
        i=next(i for i,(x,y) in enumerate(R) if x<=n<=y); f='/mnt/user-data/uploads/overnight/b1924/b1924_part%02d.pdf'%(i+1); return pymupdf.open(f)[n-R[i][0]]
    f=glob.glob('/mnt/user-data/uploads/black-and-white version/*prior*')[0]; return pymupdf.open(f)[n-1]
def img(b,n,w=1100,crop=(0,0,1,1),out=None):
    p=page(b,n); r=p.rect; c=pymupdf.Rect(r.x0+crop[0]*r.width,r.y0+crop[1]*r.height,r.x0+crop[2]*r.width,r.y0+crop[3]*r.height)
    z=w/c.width; pm=p.get_pixmap(matrix=pymupdf.Matrix(z,z),clip=c,colorspace=pymupdf.csGRAY); o=out or 'img/b%s_%d.png'%(b,n); pm.save(o); print(o,pm.width,pm.height)
if __name__=='__main__':
    b=sys.argv[1]; w=int(sys.argv[2])
    for a in sys.argv[3:]:
        q=a.split(':'); img(b,int(q[0]),w,tuple(float(x) for x in q[1].split(',')) if len(q)>1 else (0,0,1,1))
