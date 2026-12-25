"""wcrop.py OUT LINES page_s:word[:n] ... : the column strip around a word of the page (n-th time), LINES lines above and below"""
import sys,json; sys.path.insert(0,'/tmp/wt-push2/tools/office/o62/read'); import cols,pymupdf
from rd import fold
from PIL import Image,ImageDraw
D={};I=[]; nl=int(sys.argv[2])
for a in sys.argv[3:]:
    p=a.split(':'); pg,s=p[0].split('_'); v='prior'
    if pg[0]=='a': v,pg='altera',pg[1:]
    n=int(p[2]) if len(p)>2 else 0
    D.setdefault(v,pymupdf.open(cols.BK%v)); im=cols.page(D[v],int(pg),int(s)); W=[]
    for g in json.load(open('/tmp/w62/c/%s_%03d_%s.json'%(v,int(pg),s))):
        for w in g:
            if isinstance(w,list) and fold(w[0]).lower().startswith(p[1].lower()): W.append(w)
    if len(W)<=n: print('not found',a,len(W)); continue
    w=W[n]; h=17; x0,x1=(0,im.width//2+12) if w[3]<im.width*.47 else (im.width//2-12,im.width)
    c=im.crop((x0,max(0,w[4]-h*nl),x1,min(im.height,w[4]+h*(nl+1)+2))); c=c.resize((c.width*2,c.height*2),Image.LANCZOS)
    o=Image.new('RGB',(c.width,c.height+16),'white'); o.paste(c,(0,16)); ImageDraw.Draw(o).text((2,1),a,fill='red'); I.append(o)
N=4; R=[I[k:k+N] for k in range(0,len(I),N)]; cw=max(i.width for i in I)+6
o=Image.new('RGB',(cw*min(N,len(I)),sum(max(i.height for i in r)+4 for r in R)),'white'); y=0
for r in R:
    for k,i in enumerate(r): o.paste(i,(cw*k,y))
    y+=max(i.height for i in r)+4
o.save(sys.argv[1]); print(o.size)
