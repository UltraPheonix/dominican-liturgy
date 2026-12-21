import json,re,sys,glob,pymupdf,unicodedata
from PIL import Image,ImageDraw
def na(s): 
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe')
    return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception:
        o=[]
        for m in re.finditer(r'"bbox": ?\[([^\]]*)\], ?"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s): o.append(dict(bbox=[int(float(v)) for v in m.group(1).split(',')],category=m.group(2),text=m.group(3).replace('\\n','\n')))
        return o
doc=pymupdf.open(glob.glob('/mnt/user-data/uploads/black-and-white version/*posterior*')[0])
def crop(n,rx,extra=0,dpi=150):
    B=lj('/tmp/w09/breviarium_1909_v2/p%04d.json'%n); rx=re.compile(na(rx))
    mx=max(b['bbox'][2] for b in B); my=max(b['bbox'][3] for b in B)
    pg=doc[n-1]; 
    # machine image scale: guess 200 dpi
    sc=300/72.0
    for i,b in enumerate(B):
        t=na(re.sub(r'-\s*\n\s*','',b.get('text') or '')).replace('\n',' ')
        if rx.search(t):
            x0,y0,x1,y1=b['bbox']
            for e in B[i+1:i+1+extra]:
                bb=e['bbox']
                if abs(bb[0]-x0)<120: y1=max(y1,bb[3]); x1=max(x1,bb[2])
            r=pymupdf.Rect(x0/sc-6,y0/sc-4,x1/sc+6,y1/sc+4)&pg.rect
            px=pg.get_pixmap(dpi=dpi,clip=r); im=Image.frombytes('RGB',(px.width,px.height),px.samples); return im
    return None
def montage(items,out,W=1000):
    ims=[]
    for n,rx,ex in items:
        im=crop(n,rx,ex)
        if im is None: print('not found',n,rx); continue
        c=Image.new('RGB',(im.width,im.height+16),'white'); c.paste(im,(0,16)); ImageDraw.Draw(c).text((2,2),'pdf %d'%n,fill='red'); ims.append(c)
    cols=max(1,W//340); x=[i*340 for i in range(cols)]; H=[0]*cols; pos=[]
    for im in ims:
        k=H.index(min(H)); pos.append((x[k],H[k])); H[k]+=im.height+4
    o=Image.new('RGB',(W,max(H)),'white')
    for im,p in zip(ims,pos): o.paste(im,p)
    o.save(out); print(o.size)
if __name__=='__main__':
    items=[(int(a.split(':')[0]),a.split(':')[1],int(a.split(':')[2]) if a.count(':')>1 else 0) for a in sys.argv[2:]]
    montage(items,sys.argv[1])
