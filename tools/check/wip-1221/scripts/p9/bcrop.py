"""bcrop.py OUT JSON [[label,vol,pdf,substring],...]: crop the reader's text block containing substring (whole block, 400 dpi)"""
import sys,json,pymupdf
sys.path.insert(0,'/tmp/w09'); import rd
from PIL import Image,ImageDraw
P={1:'/mnt/user-data/uploads/black-and-white version/Breviarium_Cormier_1909_prior_cropped (5.18x6.5) pg 1-1577 (vol. 1)_text.pdf',2:'/mnt/user-data/uploads/black-and-white version/Breviarium_Cormier_1909_posterior_cropped (5.18x6.5) pg 1-1374 (vol. 2)_text.pdf'}
D={k:pymupdf.open(v) for k,v in P.items()}; ims=[]
for lab,vol,n,sub in json.load(open(sys.argv[2])):
    b=[x for x in rd.page(vol,n) if sub in x['text']]
    if not b: print('no',lab); continue
    x0,y0,x1,y1=b[0]['bbox']; s=72/300
    i=b[0]['text'].find(sub); frac=i/max(1,len(b[0]['text']))
    h=y1-y0; yc=y0+h*frac; ya=max(y0,yc-130); yb=min(y1,yc+160)
    pix=D[vol][n-1].get_pixmap(dpi=400,clip=pymupdf.Rect(x0*s-4,ya*s-4,x1*s+4,yb*s+4))
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    c=Image.new('RGB',(im.width,im.height+18),'white'); c.paste(im,(0,18)); ImageDraw.Draw(c).text((2,2),lab,fill='red'); ims.append(c)
W=max(i.width for i in ims); o=Image.new('RGB',(W,sum(i.height+4 for i in ims)),'white'); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height+4
o.save(sys.argv[1]); print(o.size)
