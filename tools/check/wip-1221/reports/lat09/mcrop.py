import re,pymupdf,sys,json
from PIL import Image,ImageDraw
d=pymupdf.open('/tmp/mart/m.pdf')
S=open('/tmp/mart/m.xml',encoding='utf-8',errors='replace').read()
O=re.split(r'<OBJECT ',S)[1:]
def na(s):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('æ','ae')
def crop(pg,rx,pad=0.035,dpi=130,nth=0):
    o=O[pg-1];W,H=int(re.search(r'width="(\d+)"',o).group(1)),int(re.search(r'height="(\d+)"',o).group(1))
    ms=[m for m in re.finditer(r'<WORD coords="(\d+),(\d+),(\d+),(\d+)[^"]*">([^<]+)</WORD>',o) if re.search(rx,na(m.group(5)),re.I)]
    if not ms: return None
    m=ms[min(nth,len(ms)-1)];l,b,r,t=map(int,m.groups()[:4])
    pm=d[pg-1].get_pixmap(dpi=dpi);pm.save('/tmp/qc/out/lat09/_m.png');im=Image.open('/tmp/qc/out/lat09/_m.png').convert('RGB')
    y=(b+t)/2*im.height/H
    return im.crop((0,max(0,int(y-pad*im.height*1.6)),im.width,min(im.height,int(y+pad*im.height*1.6))))
def sheet(items,out):
    rows=[]
    for lab,pg,rx,*n in items:
        c=crop(pg,rx,nth=(n[0] if n else 0));rows.append((lab+' p%d'%pg,c))
    H=sum((c.height+18) if c else 18 for l,c in rows);W=max([c.width for l,c in rows if c]+[300])
    S=Image.new('RGB',(W,H),'white');dr=ImageDraw.Draw(S);y=0
    for l,c in rows:
        dr.text((2,y+2),l+('' if c else ' NOT FOUND'),fill=(200,0,0));y+=18
        if c:S.paste(c,(0,y));y+=c.height
    S.save(out);print(out,S.size)
