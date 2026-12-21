"""crop2.py OUT ITEMS: [[label, vol, pdf, word, prev]] -> pictures of each word on its page (vol 1 or 2), pdf page +-1"""
import sys,json,re,unicodedata,pymupdf
from PIL import Image,ImageDraw,ImageFont
P={1:'/mnt/user-data/uploads/black-and-white version/Breviarium_Cormier_1909_prior_cropped (5.18x6.5) pg 1-1577 (vol. 1)_text.pdf',
   2:'/mnt/user-data/uploads/black-and-white version/Breviarium_Cormier_1909_posterior_cropped (5.18x6.5) pg 1-1374 (vol. 2)_text.pdf'}
D={v:pymupdf.open(p) for v,p in P.items()}; Fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
n=lambda s:re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('æ','ae').replace('œ','oe').replace('ǽ','ae').replace('j','i'))
tiles=[]
for lab,vol,pdf,w,prev in json.load(open(sys.argv[2])):
    best=None
    for p in ([pdf-1,pdf,pdf+1] if pdf else []):
        W=D[vol][p-1].get_text('words')
        for i,x in enumerate(W):
            t=n(x[4]); q=n(w)
            if q and t and (t==q or (len(t)>=4 and q.startswith(t)) or (len(q)>=4 and t.startswith(q))):
                sc=(2 if prev and i and n(W[i-1][4])[:4]==n(prev)[:4] else 0)+(1 if t==q else 0)
                if best is None or sc>best[0]: best=(sc,p,x)
    if not best: tiles.append((lab+' ?',None)); continue
    _,p,x=best; r=pymupdf.Rect(x[0]-80,x[1]-4,x[2]+80,x[3]+4); pix=D[vol][p-1].get_pixmap(dpi=300,clip=r)
    tiles.append((lab+' p%d'%p,Image.frombytes('RGB',(pix.width,pix.height),pix.samples)))
Wd=720; H=sum((t.height if t else 0)+20 for _,t in tiles); o=Image.new('RGB',(Wd,H),'white'); d=ImageDraw.Draw(o); y=0
for lab,im in tiles:
    d.text((2,y+2),lab[:100],fill=(200,0,0),font=Fo); y+=18
    if im: im=im.resize((min(Wd,im.width),int(im.height*min(Wd,im.width)/im.width))); o.paste(im,(0,y)); y+=im.height+2
o.save(sys.argv[1]); print(o.size,len(tiles))
