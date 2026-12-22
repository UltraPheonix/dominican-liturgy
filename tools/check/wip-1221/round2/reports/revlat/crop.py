"""sheet(items,out,width): items = (label, book, page, 'words near the place'[, lines before, lines after]) -> a sheet of crops of the page images."""
import sys,re,json,pickle,unicodedata,difflib,os
sys.path.insert(0,'/tmp/qc/out/revlat')
from pg import pic,doc,D
import pymupdf
from PIL import Image,ImageDraw,ImageFont
na=lambda s:re.sub(r'[^a-z0-9 ]','',''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('æ','ae').replace('œ','oe').replace('ﬁ','fi').replace('ﬂ','fl'))
MW=None; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
def page(b,n):
    f,i=doc(b,n); d=D.setdefault(f,None) or pymupdf.open(f); D[f]=d; return d[i]
def words(b,n):
    global MW
    if b=='m':
        MW=MW or pickle.load(open('/tmp/qc/out/revlat/w/mw.pkl','rb')); W,H,L=MW[n-1]
        p=page(b,n); R=p.rect; I=p.get_image_rects(p.get_images()[0][0])[0]
        fx=lambda x:(I.x0+I.width*x/W-R.x0)/R.width; fy=lambda y:(I.y0+I.height*y/H-R.y0)/R.height
        return [(na(w),fx(l),fy(min(a,c)),fx(r),fy(max(a,c))) for w,l,a,r,c in L]
    if b=='25':
        out=[]
        for x in json.load(open('/tmp/m25/vision_martyrologium_1925/p%04d.json'%n)):
            X,Y,w,h=x['box']; T=na(x['text']).split(); L=sum(map(len,T)) or 1; k=0
            for t in T: out.append((t,(X+w*k/L)/3744,Y/2496,(X+w*(k+len(t))/L)/3744,(Y+h)/2496)); k+=len(t)
        return out
    if b=='1924':
        out=[]; J=json.load(open('/home/claude/b1924/breviarium_1924/p%04d.json'%n)); r=page(b,n).rect
        for x in J:
            X0,Y0,X1,Y1=x['bbox']; L=x['text'].split('\n')
            for i,l in enumerate(L):
                T=na(l).split(); K=sum(map(len,T)) or 1; k=0
                for t in T: out.append((t,X0+(X1-X0)*k/K,Y0+(Y1-Y0)*i/len(L),X0+(X1-X0)*(k+len(t))/K,Y0+(Y1-Y0)*(i+1)/len(L))); k+=len(t)
        mx=(1531,2035)
        return [(t,a/mx[0],b_/mx[1],c/mx[0],d/mx[1]) for t,a,b_,c,d in out]
    p=page(b,n); R=p.rect
    return [(na(w[4]).replace(' ',''),(w[0]-R.x0)/R.width,(w[1]-R.y0)/R.height,(w[2]-R.x0)/R.width,(w[3]-R.y0)/R.height) for w in p.get_text('words')]
SC={}
def find(b,n,phrase):
    W=[w for w in words(b,n) if w[0]]; q=na(phrase).split(); m=len(q); J=''.join(q); best=(0,None)
    for i in range(len(W)):
        for k in (m,m+1,m+2):
            s=''.join(w[0] for w in W[i:i+k]); 
            if abs(len(s)-len(J))>6: continue
            r=difflib.SequenceMatcher(None,J,s,autojunk=False).ratio()
            if r>best[0]: best=(r,W[i:i+k])
    return best
def box(b,n,phrase,up=1.2,dn=1.2):
    r,w=find(b,n,phrase)
    if not w or r<0.45: return None,r
    y0=w[0][2]; y1=w[0][4]; x=(w[0][1]+w[0][3])/2; lh={'m':.0175,'25':.0205,'1924':.0155}.get(b,.0165); ym=(y0+y1)/2; ye=(w[-1][2]+w[-1][4])/2
    if ye<ym or ye-ym>.1: ye=ym
    if b=='m': X=(.1,.9)
    elif b=='25': X=(.16,.5) if x<.5 else (.5,.86)
    elif b=='1924':
        J=json.load(open('/home/claude/b1924/breviarium_1924/p%04d.json'%n)); C=[z['bbox'] for z in J if z['bbox'][2]-z['bbox'][0]<560 and z['bbox'][2]-z['bbox'][0]>380 and z['bbox'][0]/1531<=x<=z['bbox'][2]/1531]
        X=(max(0,min(c[0] for c in C)/1531-.02),min(1,max(c[2] for c in C)/1531+.02)) if C else (0,1)
    else: X=(.08,.53) if x<.5 else (.47,.95)
    return (X[0],max(0,ym-lh*(up+.6)),X[1],min(1,ye+lh*(dn+.6))),r
def sheet(items,out,width=760):
    R=[]
    for it in items:
        lab,b,n,ph=it[:4]; bx,r=box(b,n,ph,*(it[4:] or (1.2,1.2))) if isinstance(ph,str) else (ph,1)
        R.append(('%s [%s p%d]%s'%(lab,b,n,'' if bx else ' NOT FOUND %.2f'%r),pic(b,n,bx,width) if bx else None))
    H=sum((c.height if c else 0)+22 for l,c in R); S=Image.new('L',(width,H),255); d=ImageDraw.Draw(S); y=0
    for l,c in R:
        d.rectangle((0,y,width,y+20),fill=215); d.text((3,y+1),l,fill=0,font=F); y+=22
        if c: S.paste(c,(0,y)); y+=c.height
    S.save(out); print(out,S.size,[l for l,c in R if not c])
SCALE={'m':1500,'25':2900,'1924':1500,'1909.1':1250,'1909.2':1250,'j':2900}
def tight(items,out,cols=3,cw=420,up=.75,dn=.75):
    """grid of small crops at one scale: items = (label,book,page,phrase[,shift of the start in px[,cell width in cells]])"""
    C=[]
    for it in items:
        lab,b,n,ph=it[:4]; sh=it[4] if len(it)>4 else 25; r,w=find(b,n,ph) if isinstance(ph,str) else (1,[(0,ph[0],ph[1],ph[2],ph[3])])
        if not w or r<.5: C.append(('%s %s:%d NOT FOUND %.2f'%(lab,b,n,r),None)); continue
        p=page(b,n).rect; asp=p.height/p.width; s=SCALE[b]; lh={'m':.0175,'25':.0205,'1924':.0155}.get(b,.0165)
        x0=w[0][1]-sh/s; x1=x0+cw/s; ys=(w[0][2]+w[0][4])/2; two=w[-1][1]<w[0][1] or abs((w[-1][2]+w[-1][4])/2-ys)>.6*lh
        x0=max(0,x0); y0=max(0,ys-lh*(up+.5)); y1=min(1,ys+lh*(dn+.5))
        a=pic(b,n,(x0,y0,min(1,x1),y1),int((min(1,x1)-x0)*s)); C.append(('%s %s:%d'%(lab,b,n),a))
        if two:
            l=w[-1]; k=next(i for i in range(len(w)) if abs((w[i][2]+w[i][4])/2-ys)>.6*lh or w[i][1]<w[0][1]); u=w[k]; yy=(u[2]+u[4])/2
            C.append(('  ... '+lab,pic(b,n,(max(0,u[1]-20/s),max(0,yy-lh*(up+.5)),min(1,u[1]-20/s+cw/s),min(1,yy+lh*(dn+.5))),int((min(1,u[1]-20/s+cw/s)-max(0,u[1]-20/s))*s))))
    rows=[C[i:i+cols] for i in range(0,len(C),cols)]; H=sum(max([c.height for l,c in r if c] or [0])+20 for r in rows); S=Image.new('L',(cw*cols,H),255); d=ImageDraw.Draw(S); y=0
    for r in rows:
        d.rectangle((0,y,cw*cols,y+18),fill=210)
        for i,(l,c) in enumerate(r):
            d.text((i*cw+3,y),l[:48],fill=0,font=F)
            if c: S.paste(c,(i*cw,y+20)); d.line((i*cw,y,i*cw,y+20+c.height),fill=150)
        y+=max([c.height for l,c in r if c] or [0])+20
    S.save(out); print(out,S.size,[l for l,c in C if not c])
