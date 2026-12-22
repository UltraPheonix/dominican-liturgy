import fitz, sys
B={'13':('/mnt/user-data/uploads/overnight/pdfs/1913_Processionarium_Cormier.pdf'),'30':('/mnt/user-data/uploads/overnight/pdfs/1930_Processionarium.pdf')}
ed=sys.argv[1]; d=fitz.open(B[ed])
for a in sys.argv[2:]:
    p=int(a)
    if ed=='13':
        pg=d[p+16-1]; r=pg.rect; clip=r
    else:
        e=p if p%2==0 else p-1; pg=d[(e+26)//2-1]; r=pg.rect; m=(r.x0+r.x1)/2
        clip=fitz.Rect(r.x0,r.y0,m+8,r.y1) if p%2==0 else fitz.Rect(m-8,r.y0,r.x1,r.y1)
    z=1000/clip.width; pm=pg.get_pixmap(matrix=fitz.Matrix(z,z),clip=clip,colorspace=fitz.csGRAY); pm.save(f'img/{ed}_{p:03d}.png'); print(ed,p,pm.width,pm.height)
