import sys,json,re,unicodedata,pymupdf
from PIL import Image,ImageDraw,ImageFont
D=pymupdf.open('/mnt/user-data/uploads/black-and-white version/Breviarium_Cormier_1909_posterior_cropped (5.18x6.5) pg 1-1374 (vol. 2)_text.pdf'); Fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',13)
n=lambda s:re.sub(r'[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('æ','ae').replace('œ','oe').replace('j','i'))
tiles=[]
for lab,vol,pdf,w,prev in json.load(open(sys.argv[2])):
    hits=[]
    for p in range(pdf-4,pdf+5):
        for x in D[p-1].get_text('words'):
            t=n(x[4]);q=n(w)
            if q and t and (t==q or (len(t)>=4 and q.startswith(t)) or (len(q)>=4 and t.startswith(q))): hits.append((p,x))
    if not hits: tiles.append((lab+' ?',[])); continue
    ims=[]
    for p,x in hits[:2]:
        r=pymupdf.Rect(x[0]-70,x[1]-3,x[2]+70,x[3]+3); pix=D[p-1].get_pixmap(dpi=300,clip=r); ims.append(Image.frombytes('RGB',(pix.width,pix.height),pix.samples))
    tiles.append((lab+' p%s'%','.join(str(p) for p,_ in hits[:2]),ims))
Wd=720; H=sum(sum(i.height+2 for i in t)+18 for _,t in tiles); o=Image.new('RGB',(Wd,H),'white'); d=ImageDraw.Draw(o); y=0
for lab,ims in tiles:
    d.text((2,y+2),lab[:105],fill=(200,0,0),font=Fo); y+=18
    for im in ims:
        im=im.resize((min(Wd,im.width),int(im.height*min(Wd,im.width)/im.width))); o.paste(im,(0,y)); y+=im.height+2
o.save(sys.argv[1]); print(o.size,len(tiles))
