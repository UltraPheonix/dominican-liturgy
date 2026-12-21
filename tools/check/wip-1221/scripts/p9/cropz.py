import sys,json,re,unicodedata,pymupdf
from PIL import Image,ImageDraw,ImageFont
P1='/mnt/user-data/uploads/black-and-white version/Breviarium_Cormier_1909_prior_cropped (5.18x6.5) pg 1-1577 (vol. 1)_text.pdf'
P2='/mnt/user-data/uploads/black-and-white version/Breviarium_Cormier_1909_posterior_cropped (5.18x6.5) pg 1-1374 (vol. 2)_text.pdf'
DD={1:pymupdf.open(P1),2:pymupdf.open(P2)}; Fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
n=lambda s:re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('æ','ae').replace('œ','oe').replace('j','i'))
tiles=[]
for lab,vol,pdf,w,prev in json.load(open(sys.argv[2])):
    D=DD[vol]; hits=[]
    for p in range(pdf-2,pdf+3):
        W=D[p-1].get_text('words')
        for i,x in enumerate(W):
            t=n(x[4]);q=n(w)
            if q and t and (t==q or (len(t)>=4 and q.startswith(t)) or (len(q)>=4 and t.startswith(q))):
                sc=(n(W[i-1][4])==n(prev)) if i and prev else 0
                hits.append((-sc,abs(p-pdf),p,x))
    hits.sort(key=lambda h:(h[0],h[1]))
    if not hits: tiles.append((lab+' ?',[])); continue
    ims=[]
    for _,_,p,x in hits[:1]:
        r=pymupdf.Rect(x[0]-3,x[1]-9,x[2]+3,x[3]-2); pix=D[p-1].get_pixmap(dpi=700,clip=r); ims.append(Image.frombytes('RGB',(pix.width,pix.height),pix.samples))
    tiles.append((lab+' p%s'%hits[0][2],ims))
Wd=700; H=sum(sum(i.height+2 for i in t)+18 for _,t in tiles); o=Image.new('RGB',(Wd,H),'white'); d=ImageDraw.Draw(o); y=0
for lab,ims in tiles:
    d.text((2,y+2),lab[:105],fill=(200,0,0),font=Fo); y+=18
    for im in ims:
        im=im.resize((min(Wd,im.width),int(im.height*min(Wd,im.width)/im.width)),Image.NEAREST); o.paste(im,(0,y)); y+=im.height+2
o.save(sys.argv[1]); print(o.size,len(tiles))
