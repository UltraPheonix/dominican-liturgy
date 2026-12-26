"""look39.py out.png 'pdfpage:word:ctx' ... : crops of the Missal of 1939 round a word of its text layer"""
import pymupdf,sys,unicodedata,re
from PIL import Image,ImageDraw,ImageFont
D=pymupdf.open('/home/claude/dl/missal/M39.pdf'); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def n(t): return ''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('œ','oe').replace('j','i')) if c.isalpha())
def crops(spec,w=230,h=34,z=3.2):
    a=spec.split(':'); out=[]
    for pg in ([int(x) for x in a[0].split(',')]):
        p=D[pg-1]; W=p.get_text('words')
        for i,x in enumerate(W):
            if n(x[4]).startswith(n(a[1])) and (len(a)<3 or not a[2] or n(a[2]) in n(''.join(y[4] for y in W[max(0,i-6):i+8]))):
                r=pymupdf.Rect((x[0]+x[2])/2-w/2,(x[1]+x[3])/2-h/2,(x[0]+x[2])/2+w/2,(x[1]+x[3])/2+h/2)&p.rect
                m=p.get_pixmap(matrix=pymupdf.Matrix(z,z),clip=r); im=Image.frombytes('RGB',(m.width,m.height),m.samples); out.append((spec+' p'+str(pg),im))
    return out
if __name__=='__main__':
    L=[c for s in sys.argv[2:] for c in (crops(s) or [(s+' NOT FOUND',Image.new('RGB',(300,60),'#fdd'))])]
    cols=2; cw=max(i.width for _,i in L)+8; ch=max(i.height for _,i in L)+22
    o=Image.new('RGB',(cw*cols,ch*((len(L)+cols-1)//cols)),'white'); d=ImageDraw.Draw(o)
    for k,(t,i) in enumerate(L): x,y=(k%cols)*cw,(k//cols)*ch; d.text((x+2,y+1),t,font=F,fill='#00f'); o.paste(i,(x,y+20))
    o.save(sys.argv[1]); print(len(L),o.size)
