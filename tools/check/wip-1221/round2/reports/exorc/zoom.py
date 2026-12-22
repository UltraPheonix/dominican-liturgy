import pymupdf,glob,sys
b,n,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]; x=[float(v) for v in sys.argv[4:8]]; dpi=int(sys.argv[8]) if len(sys.argv)>8 else 300
R=[(1,380),(381,701),(702,1030),(1031,1351),(1352,1665),(1666,1978),(1979,2192)]
if b=='1924':
    i=next(i for i,(p,q) in enumerate(R) if p<=n<=q); f='/mnt/user-data/uploads/overnight/b1924/b1924_part%02d.pdf'%(i+1); n0=n-R[i][0]
elif b[:4]=='1909': f=glob.glob('/mnt/user-data/uploads/black-and-white version/*%s*'%('prior' if b[-1]=='1' else 'posterior'))[0]; n0=n-1
elif b=='form': f='/tmp/qc/formularium_1913.pdf'; n0=n-1
elif b=='p13': f='/mnt/user-data/uploads/overnight/pdfs/1913_Processionarium_Cormier.pdf'; n0=n-1
elif b=='p30': f='/mnt/user-data/uploads/overnight/pdfs/1930_Processionarium.pdf'; n0=n-1
p=pymupdf.open(f)[n0]; r=p.rect
px=p.get_pixmap(dpi=dpi,clip=pymupdf.Rect(r.x0+x[0]*r.width,r.y0+x[1]*r.height,r.x0+x[2]*r.width,r.y0+x[3]*r.height)); px.save(out); print(out,px.width,px.height)
