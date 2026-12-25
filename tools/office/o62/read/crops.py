"""crops.py OUT.png SPEC... : SPEC = v|n_s_c|words (v p/a): the lines of the page where these words stand (by the laptop's boxes), numbered, for the eye"""
import sys,re,json; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import lap,cols,pymupdf,functools,unicodedata
from PIL import Image,ImageDraw,ImageFont
from rapidfuzz import fuzz
K=1; D={}; f=lambda t:re.sub('[^a-z ]','',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('œ','oe').replace('j','i')) if not unicodedata.combining(c)))
@functools.lru_cache(8)
def img(v,n,s):          # cut as the laptop cut it (vision_62.py): the boxes fit as they are
    if v not in D: D[v]=pymupdf.open(cols.BK%v)
    pg=D[v][n-1]; im=pg.get_images()[0]; w,h=im[2],im[3]; r=pg.rect; c=pymupdf.Rect(r.x0+s*r.width/2,r.y0,r.x0+(s+1)*r.width/2,r.y1)
    x=pg.get_pixmap(matrix=pymupdf.Matrix(w*3/r.width,h*3/r.height),clip=c); return Image.frombytes('RGB',(x.width,x.height),x.samples)
def boxes(v,n,s): return [x for x in json.load(open('%s%s_%03d_%d.json'%(lap.D,v,n,s))) if x['box'][3]<150]
def crop(v,p,q,pad=0,Z=.62):
    n,s,c=p.split('_'); n,s=int(n),int(s); B=boxes(v,n,s); q=f(q); im=img(v,n,s); h=lap.half(v,n,s); m=h and h[1]
    if m and c in '01': B=[x for x in B if (x['box'][0]+x['box'][2]/2<m)==(c=='0') or x['box'][2]>560]
    B.sort(key=lambda x:x['box'][1]); best=(0,0)
    for i in range(len(B)):
        t=' '.join(f(x['text']) for x in B[i:i+2]); r=fuzz.partial_ratio(q,t)+(5 if fuzz.partial_ratio(q,f(B[i]['text']))>50 else 0)
        if r>best[0]: best=(r,i)
    i=best[1]; L=B[i:i+2]; x0=min(x['box'][0] for x in L)/K-8; y0=min(x["box"][1] for x in L)/K-4; y1=max(x["box"][1]+x["box"][3] for x in L)/K+4
    if m and c in '01': x0,x1=((x0,m/K+3) if c=="0" else (m/K-3,max(x["box"][0]+x["box"][2] for x in L)/K+4))
    else: x1=im.width
    a=im.crop((int(max(0,x0)),int(max(0,y0)),int(x1),int(y1))); return a.resize((int(a.width*Z),int(a.height*Z)),Image.LANCZOS)
def sheet(out,L,N=4,W=400,H=78):
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12); R=(len(L)+N-1)//N; c=Image.new('RGB',(N*W,R*H),'white'); d=ImageDraw.Draw(c)
    for k,(v,p,q,lab) in enumerate(L):
        a=crop(v,p,q); a.thumbnail((W-6,H-18)); x,y=(k%N)*W,(k//N)*H; c.paste(a,(x+2,y+15)); d.text((x+2,y+1),'%d %s'%(k,lab[:62]),fill=(0,0,200),font=F); d.line((x,y,x+W,y),fill=(200,200,200))
    c.save(out); print(c.size,len(L))
if __name__=='__main__': sheet(sys.argv[1],[tuple(a.split('|'))+(a.split('|')[2],) if len(a.split('|'))<4 else tuple(a.split('|')) for a in sys.argv[2:]])
