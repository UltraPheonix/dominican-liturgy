"""crop.py OUT items.json: [[label, book '1909.1'|'1909.2'|'1924', page, fragment], ...]: the line of the book with that fragment, and one more above and below"""
import json,sys,re,unicodedata,pymupdf,os,difflib
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
def fold(t):
    t=t.lower().replace('ǽ','ae').replace('æ','ae').replace('œ','oe').replace('ë','e').replace('j','i'); return re.sub('[^a-z]','',''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c)))
V={'1909.1':'/tmp/w09/vision_breviarium_1909_v1','1909.2':'/tmp/w09/vision_breviarium_1909_v2','1924':'/home/claude/b1924/vision_breviarium_1924'}
import glob
def pdf(b,n,D={}):
    if b=='1924':
        R=[(1,380),(381,701),(702,1030),(1031,1351),(1352,1665),(1666,1978),(1979,2192)]; i=next(i for i,(x,y) in enumerate(R) if x<=n<=y); f='/mnt/user-data/uploads/overnight/b1924/b1924_part%02d.pdf'%(i+1); n0=n-R[i][0]
    else: f=glob.glob('/mnt/user-data/uploads/black-and-white version/*%s*'%('prior' if b[-1]=='1' else 'posterior'))[0]; n0=n-1
    if f not in D: D[f]=pymupdf.open(f)
    return D[f][n0]
VD={'1909.1':200,'1909.2':200,'1924':200}
WD=int(os.environ.get('WD','380'))
if __name__=='__main__':
    I=[]
    for lab,b,p,fr in json.load(open(sys.argv[2])):
        L=json.loads(open('%s/p%04d.json'%(V[b],p)).read(),strict=False); q=fold(fr); best=(0,None)
        for i,l in enumerate(L):
            t=fold(l['text']); r=1 if q in t else sum(x.size for x in difflib.SequenceMatcher(None,q,t,autojunk=False).get_matching_blocks() if x.size>2)/len(q)
            if r>best[0]: best=(r,i)
        pix=pdf(b,p).get_pixmap(dpi=260); im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples).convert('L'); k=260/VD[b]
        x,y,w,h=L[best[1]]['box'] if best[1] is not None else (0,0,900,100); w=max(w,360); h=min(h,34); c=im.crop((max(0,int((x-12)*k)),max(0,int((y-.9*h)*k)),int((x+w+14)*k),int((y+2.1*h)*k))); c=c.resize((WD,int(c.height*WD/c.width)))
        o=Image.new('L',(WD,c.height+22),255); o.paste(c,(0,22)); ImageDraw.Draw(o).text((2,2),'%s |%s p%d %.1f'%(lab,b,p,best[0]),fill=0,font=F); I.append(o)
    cols=int(os.environ.get('COLS','4')); H=sum(i.height+6 for i in I)/cols; C=[[]]; h=0
    for i in I:
        if h>=H and len(C)<cols: C.append([]); h=0
        C[-1].append(i); h+=i.height+6
    c=Image.new('L',(cols*(WD+6),max(sum(i.height+6 for i in q) for q in C)),120)
    for k,q in enumerate(C):
        y=0
        for i in q: c.paste(i,(k*(WD+6),y)); y+=i.height+6
    c.save(sys.argv[1]); print(c.size)
