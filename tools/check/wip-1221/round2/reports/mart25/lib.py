import json,re,os,subprocess,difflib,unicodedata
from PIL import Image,ImageDraw,ImageFont
Image.MAX_IMAGE_PIXELS=None
S='/tmp/claude-0/s/397270239298/scratchpad/'
PDF='/mnt/user-data/uploads/overnight/pdfs/martyrologium_1925.pdf'
SITE='/tmp/wt-mart/tools/office/mart25/mart1925.json'
nfd=lambda s:''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
key=lambda s:re.sub('[^a-z0-9]','',nfd(s.lower().replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('j','i')))
_pg={}
def page(n):
    f=S+'pg/%d.png'%n
    if not os.path.exists(f):
        subprocess.run(['pdftoppm','-r','220','-f',str(n),'-l',str(n),'-gray','-png','-singlefile',PDF,f[:-4]],check=True)
    if n not in _pg:
        if len(_pg)>4:_pg.clear()
        _pg[n]=Image.open(f).convert('L')
    return _pg[n]
def vis(n,s):
    """Vision lines of half page: [(y,x0,x1,text)] scale 220dpi"""
    d=json.load(open('/tmp/m25/vision_martyrologium_1925/p%04d.json'%n)); W=page_w(n); rows=[]
    L=[x for x in d if (x['box'][0]+x['box'][2]/2>W/2)==(s=='R')]
    L.sort(key=lambda x:x['box'][1]+x['box'][3]/2)
    for x in L:
        y=x['box'][1]+x['box'][3]/2
        if rows and abs(y-rows[-1][0])<14: rows[-1][1].append(x)
        else: rows.append((y,[x]))
    out=[]
    for y,p in rows:
        p.sort(key=lambda x:x['box'][0]); out.append((y,p[0]['box'][0],p[-1]['box'][0]+p[-1]['box'][2],' '.join(x['text'] for x in p)))
    return out
def page_w(n): return 3837
def words(n,s):
    """vision words with line number and approx x"""
    out=[]
    for i,(y,a,b,t) in enumerate(vis(n,s)):
        pos=0
        for w in t.split():
            j=t.index(w,pos); out.append((w,n,s,i,y,a+(b-a)*j/max(1,len(t)),a+(b-a)*(j+len(w))/max(1,len(t)),a,b)); pos=j+len(w)
    return out
FN=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
def sheet(items,out,w=1700,cols=1):
    """items: (label,n,x0,y0,x1,y1,scale)"""
    ims=[]
    for lab,n,x0,y0,x1,y1,sc in items:
        im=page(n).crop((int(x0),int(y0),int(x1),int(y1))); im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
        c=Image.new('L',(max(im.width,int(len(lab)*13)),im.height+28),255); ImageDraw.Draw(c).text((2,0),lab,fill=0,font=FN); c.paste(im,(0,28)); ims.append(c)
    cw=w//cols; rows=[];H=0;pl=[]
    hs=[0]*cols
    for im in ims:
        c=hs.index(min(hs)); 
        if im.width>cw-10: im=im.crop((0,0,cw-10,im.height))
        pl.append((im,c*cw,hs[c])); hs[c]+=im.height+8
    o=Image.new('L',(w,max(hs)),255)
    for im,x,y in pl:o.paste(im,(x,y))
    o.save(out)
