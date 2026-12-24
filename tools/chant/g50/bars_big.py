"""big.py OUT SCALE page:y0:y1[:x0:x1] ... : pieces at 300 dpi"""
import sys,pymupdf
sys.path.insert(0,'/tmp/qc/fl'); from g50m import pagemap; from PIL import Image
M=pagemap(); D=[pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/graduale_1950_%d.pdf'%i) for i in (1,2)]; I=[]
for a in sys.argv[3:]:
    q=a.split(':'); p=q[0]; v,n=M[(int(p.strip('*')),'*' if '*' in p else '')]; x=D[v-1][n].get_pixmap(dpi=300); i=Image.frombytes('RGB',(x.width,x.height),x.samples).convert('L')
    f=[float(z) for z in q[1:]]+([0,1] if len(q)<5 else []); i=i.crop((int(f[2]*i.width),int(f[0]*i.height),int(f[3]*i.width),int(f[1]*i.height))); s=float(sys.argv[2]); I.append(i.resize((int(i.width*s),int(i.height*s))))
c=Image.new('L',(max(i.width for i in I),sum(i.height+8 for i in I)),128); y=0
for i in I: c.paste(i,(0,y)); y+=i.height+8
c.save(sys.argv[1]); print(c.size)
