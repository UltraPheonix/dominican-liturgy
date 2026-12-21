import json,glob,pymupdf,sys,re
from PIL import Image,ImageDraw
from util import na
D={1:pymupdf.open(glob.glob('/mnt/user-data/uploads/black-and-white version/*prior*')[0]),2:pymupdf.open(glob.glob('/mnt/user-data/uploads/black-and-white version/*posterior*')[0])}
cache={}
def page(v,p):
    if (v,p) not in cache:
        pm=D[v][p-1].get_pixmap(dpi=330);pm.save('/tmp/qc/out/lat09/_p.png');cache[(v,p)]=Image.open('/tmp/qc/out/lat09/_p.png').convert('RGB').copy()
        if len(cache)>6: cache.pop(next(iter(cache)))
    return cache[(v,p)]
def vis(v,p):
    try: return json.load(open('/tmp/qc/out/lat09/vis/vision_breviarium_1909_v%d/p%04d.json'%(v,p)))
    except: return []
def find(v,p,word):
    k=na(word)
    for pp in (p,p-1,p+1):
        for b in vis(v,pp):
            if k in na(b['text']).replace(' ',''): 
                return v,pp,b
    return None
def make(items,out):
    # items: (label,v,p,word)
    rows=[]
    for lab,v,p,w in items:
        r=find(v,p,w)
        if not r: rows.append((lab,None));continue
        vv,pp,b=r;x,y,ww,hh=b["box"];im=page(vv,pp);s=330/200;x,y,ww,hh=[int(t*s) for t in (x,y,ww,hh)]
        rows.append((lab+' [%d.%d]'%(vv,pp),im.crop((max(0,x-10),max(0,y-8),min(im.width,x+ww+10),min(im.height,y+hh+8)))))
    H=sum((c.height+22) if c else 22 for l,c in rows);W=max([c.width for l,c in rows if c]+[300])
    S=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(S);y=0
    for l,c in rows:
        d.text((2,y+2),l+('' if c else '  NOT FOUND'),fill=(200,0,0));y+=20
        if c: S.paste(c,(0,y));y+=c.height+2
    S.save(out);print(out,S.size,sum(1 for l,c in rows if c))
