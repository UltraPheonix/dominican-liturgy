"""crop.py OUT ITEMS.json: [[label, pages [a,b], word, prevword]] -> one picture of each place on the page (vol. 1), for reading by eye"""
import sys,json,re,unicodedata,pymupdf
from PIL import Image,ImageDraw,ImageFont
P='/mnt/user-data/uploads/black-and-white version/Breviarium_Cormier_1909_prior_cropped (5.18x6.5) pg 1-1577 (vol. 1)_text.pdf'
D=pymupdf.open(P); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def n(s): return re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('æ','ae').replace('œ','oe').replace('j','i'))
WC={}
def words(p):
    if p not in WC: WC[p]=D[p-1].get_text('words')
    return WC[p]
def find(pages,w,prev):
    q=n(w)[:6]; pq=n(prev or '')[:5]; best=None
    for p in range(pages[0],pages[1]+1):
        W=words(p)
        for i,x in enumerate(W):
            t=n(x[4]).replace('i','i')
            if q and (t.startswith(q[:max(3,len(t))]) or (len(t)>=3 and q.startswith(t))) :
                sc=(2 if pq and i and n(W[i-1][4]).startswith(pq[:3]) else 0)+(1 if t[:4]==q[:4] else 0)
                if best is None or sc>best[0]: best=(sc,p,x)
    return best
items=json.load(open(sys.argv[2])); tiles=[]
for lab,pages,w,prev in items:
    b=find(pages,w,prev)
    if not b: tiles.append((lab+' ?',None)); continue
    _,p,x=b; r=pymupdf.Rect(x[0]-70,x[1]-4,x[2]+70,x[3]+4)
    pix=D[p-1].get_pixmap(dpi=300,clip=r); im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples); tiles.append((lab+' p%d'%p,im))
W_=700; H=sum((t[1].height if t[1] else 0)+22 for t in tiles); o=Image.new('RGB',(W_,H),'white'); d=ImageDraw.Draw(o); y=0
for lab,im in tiles:
    d.text((2,y+2),lab,fill=(200,0,0),font=F); y+=20
    if im: o.paste(im.resize((min(W_,im.width),int(im.height*min(W_,im.width)/im.width))),(0,y)); y+=int(im.height*min(W_,im.width)/im.width)+2
o.save(sys.argv[1]); print(o.size,len(tiles))
