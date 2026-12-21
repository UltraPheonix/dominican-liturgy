"""wcrop.py OUT.png ITEMS.json: ITEMS [[label, pdf, word, prevword]] -> a sheet of line crops (tesseract word boxes, 1924 part01 pdf)"""
import sys,json,re,unicodedata,csv
import pymupdf
from PIL import Image,ImageDraw,ImageFont
D=pymupdf.open('/mnt/user-data/uploads/overnight/b1924/b1924_part01.pdf')
Fo=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
def b(s): return re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)).replace('æ','ae').replace('œ','oe'))
out=[]
for lab,n,w,prev in json.load(open(sys.argv[2])):
    rows=[r for r in csv.reader(open('/home/claude/b1924/breviarium_1924/p%04d.tsv'%n),delimiter='\t') if len(r)>=12 and r[0]=='5']
    W=[(r[11],int(r[6]),int(r[7]),int(r[8]),int(r[9])) for r in rows]
    pw,ph=861,1091
    try: hdr=[r for r in csv.reader(open('/home/claude/b1924/breviarium_1924/p%04d.tsv'%n),delimiter='\t') if r and r[0]=='1'][0]; pw,ph=int(hdr[8]),int(hdr[9])
    except Exception: pass
    best=None
    for i,x in enumerate(W):
        s=0
        if b(x[0]) and (b(x[0])==b(w) or (len(b(w))>3 and (b(x[0]).startswith(b(w)[:4]) or b(w).startswith(b(x[0])[:4])))): s=2
        if s and prev and i and b(W[i-1][0]).startswith(b(prev)[:3]): s+=1
        if s and (best is None or s>best[0]): best=(s,x)
    pg=D[n-1]; R=pg.rect
    if not best:
        out.append((lab+'  [not located]',None)); continue
    x=best[1]; sy=R.height/ph
    clip=pymupdf.Rect(0,max(0,(x[2]-x[4]*0.9)*sy),R.width,min(R.height,(x[2]+x[4]*1.9)*sy))
    pix=pg.get_pixmap(dpi=300,clip=clip); im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    out.append((lab,im))
Wd=max((im.width for _,im in out if im),default=600)
H=sum((im.height if im else 0)+26 for _,im in out); o=Image.new('RGB',(Wd,H),'white'); d=ImageDraw.Draw(o); y=0
for lab,im in out:
    d.text((4,y+2),lab,fill=(200,0,0),font=Fo); y+=24
    if im: o.paste(im,(0,y)); y+=im.height+2
o.save(sys.argv[1]); print(o.size,len(out))
