# z30.py PAGE Y0 Y1 (fractions) X0 X1 : piece of 1930
import sys,pymupdf
n=int(sys.argv[1]);y0,y1,x0,x1=map(float,sys.argv[2:6])
d=pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/1930_Processionarium.pdf');k=(n+26)//2;p=d[k-1];r=p.rect;left=n%2==0
a=(0.09 if left else .5)*r.width;b=(.5 if left else .92)*r.width
c=pymupdf.Rect(r.x0+a+(b-a)*x0,r.y0+r.height*y0,r.x0+a+(b-a)*x1,r.y0+r.height*y1)
z=1200/(c.width/72);pm=p.get_pixmap(dpi=int(z),clip=c,colorspace=pymupdf.csGRAY);pm.save('tmp/z30.png');print(pm.width,pm.height)
