import fitz,sys
# pg.py 13|30 page [x0 y0 x1 y1 fractions] [width]
B={'13':'1913_Processionarium_Cormier.pdf','30':'1930_Processionarium.pdf'}
D='/mnt/user-data/uploads/overnight/pdfs/'
def pic(ed,p,box=None,w=1100,name=None):
    d=fitz.open(D+B[ed]); n=p+16 if ed=='13' else (p-p%2+26)//2
    g=d[n-1]; r=g.rect
    if ed=='30':
        m=r.x0+r.width/2
        r=fitz.Rect(r.x0,r.y0,m,r.y1) if p%2==0 else fitz.Rect(m,r.y0,r.x1,r.y1)
    if box: r=fitz.Rect(r.x0+box[0]*r.width,r.y0+box[1]*r.height,r.x0+box[2]*r.width,r.y0+box[3]*r.height)
    z=w/r.width; name=name or 'img/%s_%03d%s.png'%(ed,p,'' if not box else '_'+'_'.join('%d'%(100*x) for x in box))
    g.get_pixmap(matrix=fitz.Matrix(z,z),clip=r).save(name); return name
if __name__=='__main__':
    a=sys.argv; ed=a[1]
    ps=[int(x) for x in a[2].split(',')]
    box=[float(x) for x in a[3].split(',')] if len(a)>3 and a[3]!='-' else None
    w=int(a[4]) if len(a)>4 else 1100
    for p in ps: print(pic(ed,p,box,w))
