"""b28.py OUT W pdf(0-based)L|R:y0:y1[:x0:x1] ... : pieces of the Graduale of 1928 (a spread per sheet)"""
import sys,pymupdf
from PIL import Image
D=pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/graduale_1928.pdf'); I=[]; W=int(sys.argv[2]); C={}
def spread(n):
    if n not in C:
        x=pymupdf.Pixmap(D,D[n].get_images()[0][0]); C[n]=Image.frombytes('L' if x.n==1 else 'RGB',(x.width,x.height),x.samples).convert('L')
    return C[n]
if __name__=='__main__':
    for a in sys.argv[3:]:
        q=a.split(':'); i=spread(int(q[0][:-1])); w=i.width//2; i=i.crop((0,0,w,i.height) if q[0][-1]=='L' else (w,0,i.width,i.height)); f=[float(z) for z in q[1:]]+([0,1] if len(q)<5 else [])
        i=i.crop((int(f[2]*i.width),int(f[0]*i.height),int(f[3]*i.width),int(f[1]*i.height))); I.append(i.resize((W,int(i.height*W/i.width)),Image.LANCZOS))
    c=Image.new('L',(W,sum(i.height+8 for i in I)),128); y=0
    for i in I: c.paste(i,(0,y)); y+=i.height+8
    c.save(sys.argv[1]); print(c.size)
