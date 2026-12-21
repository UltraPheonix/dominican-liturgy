"""zt.py OUT.png JSON: [[label,vol,pdf,wordprefix,prevprefix],...] -> top-half crops at 1200 dpi, labels"""
import sys,json,re,unicodedata,pymupdf
from PIL import Image,ImageDraw,ImageFont
P={1:'/mnt/user-data/uploads/black-and-white version/Breviarium_Cormier_1909_prior_cropped (5.18x6.5) pg 1-1577 (vol. 1)_text.pdf',2:'/mnt/user-data/uploads/black-and-white version/Breviarium_Cormier_1909_posterior_cropped (5.18x6.5) pg 1-1374 (vol. 2)_text.pdf'}
D={k:pymupdf.open(v) for k,v in P.items()}; Fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
n=lambda s:re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('æ','ae').replace('œ','oe'))
T=[]
for lab,vol,pdf,w,prev in json.load(open(sys.argv[2])):
    W=D[vol][pdf-1].get_text('words'); best=None
    for i,x in enumerate(W):
        if n(x[4]).startswith(n(w)[:max(4,len(n(w))-2)]):
            sc=1 if (prev and i and n(W[i-1][4]).startswith(n(prev)[:4])) else 0
            if best is None or sc>best[0]: best=(sc,x)
    if not best: T.append((lab+' ?',None)); continue
    x=best[1]; r=pymupdf.Rect(x[0]-2,x[1]-6,x[2]+2,x[1]+(x[3]-x[1])*0.55); pix=D[vol][pdf-1].get_pixmap(dpi=1000,clip=r)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    if im.width>700: im=im.resize((700,int(im.height*700/im.width)))
    T.append((lab,im))
H=sum((t[1].height if t[1] else 0)+22 for t in T); o=Image.new('RGB',(720,H),'white'); d=ImageDraw.Draw(o); y=0
for lab,im in T:
    d.text((2,y+2),lab,fill=(200,0,0),font=Fo); y+=22
    if im: o.paste(im,(0,y)); y+=im.height
o.save(sys.argv[1]); print(o.size)
