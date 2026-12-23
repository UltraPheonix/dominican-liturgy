# ov.py NAME PAGES(comma) GABC[@k][,GABC...]: page staves with the gabc's own notes written over the note heads. @k = only the first k bars '::' (first strophe)
import sys,re,os,numpy as np
sys.path.insert(0,'/tmp/qc/out/revproc'); sys.path.insert(0,'/tmp/qc/out/proc2'); sys.path.insert(0,'/home/claude/dominican-liturgy/tools/pdfomr')
import heads as H
from m39app import staves
from PIL import Image,ImageDraw,ImageFont
G=os.environ.get('GDIR','/tmp/wt-p/tools/proc/gabc/')
from pgcache import page as _pg
ED='13'
def page(pp): return _pg(pp,ED)
def toks(spec):
    n,_,k=spec.partition('@'); t=open(G+n+'.gabc',encoding='utf8').read().split('%%',1)[1]
    t=t.replace('<sp>V/</sp>','℣').replace('<sp>R/</sp>','℟'); t=re.sub(r'<[^>]*>','',t)
    out=[]; nb=0
    for m in re.finditer(r'([^()]*)\(([^)]*)\)',t):
        s,g=m.group(1),m.group(2)
        if re.match(r'^[cf]b?[1-4]$',g.strip()): out.append(('clef',g,s.strip())); continue
        if g.strip() in(';',':','::',',',';1',';2',';3',';4',';5',';6',"'"):
            out.append(('bar',g.strip(),s.strip())); nb+=g.strip()=='::'
            if k and nb>=int(k): break
            continue
        g2=re.sub(r'\[[^\]]*\]','',g); first=True
        for u in re.finditer(r'([a-mA-M])([xy])?|(;\d?|:)',g2):
            if u.group(3): out.append(('bar',u.group(3),'')); continue
            if u.group(2): out.append(('acc',u.group(1).lower()+u.group(2),'')); continue
            out.append(('n',u.group(1).lower(),s if first else '')); first=False
    return out
def run(name,pages,specs,Z=.5,sel=None):
    got=[];crops=[]
    for ps in pages.split(','):
        pp,_,r=ps.partition(':'); pp=int(pp); g=page(pp); st=staves(g)
        ids=range(len(st)) if not r else range(int(r.split('-')[0]),int(r.split('-')[-1])+1)
        for si in ids:
            L=st[si]; hs,s=H.heads(g.astype(float),L); ci=len(crops)
            hs=[(x,p if isinstance(p,str) else chr(100+p),v) for x,p,w,v in hs]
            nx=[x for x,l,v in hs if l[0] not in ',;:']
            x0=nx[0] if nx else 0
            row=(g[int(L[0])-3:int(L[0])+4]<128).any(0); xs=np.where(row)[0]; xe=xs[-1]
            # the staff's end: last x where three of the four lines are dark
            m=sum((g[int(y)-4:int(y)+5]<128).any(0).astype(int) for y in L)>=3; k=np.convolve(m,np.ones(60),'same')>45; xe=np.where(k)[0][-1]
            hs=[h for h in hs if h[0]>x0+s*.7 and not (h[0]>xe-28 and (h[1][0] in ',;:' and h[1][:2]!='::'))]
            for x,l,v in hs: got.append((l,ci,x,v))
            y0=max(0,int(L[0]-1.55*s)); y1=min(g.shape[0],int(L[3]+2.75*s))
            crops.append((g[y0:y1].copy(),L,y0,s,pp,si))
    want=[]
    for sp in specs.split(','):
        want+= [('piece',sp,sp)]+toks(sp)
    w=[(i,t[1]) for i,t in enumerate(want) if t[0] in('n','bar')]
    a=[('|' if l[0] in ',;:' else l) for l,_,_,_ in got]; b=[('|' if l[0] in ',;:' else l) for _,l in w]
    pos={}; bad=[]
    for op,i1,i2,j1,j2 in H.align(a,b):
        if op in('equal','replace'):
            for d in range(j2-j1): pos[w[j1+d][0]]=(got[i1+d][1],got[i1+d][2],op=='equal')
        if op!='equal': bad.append((op,'%d:%d@%d'%(crops[got[min(i1,len(got)-1)][1]][4:6]+(got[min(i1,len(got)-1)][2],)),' '.join(a[i1:i2]),'|',' '.join(b[j1:j2])))
    for k,(i,l) in enumerate(w):
        if l[0] in ',;:' and i in pos:
            pass
    K=[]
    for op,i1,i2,j1,j2 in H.align(a,b):
        if op=='equal':
            for d in range(i2-i1):
                if a[i1+d]=='|' and got[i1+d][0][:2]!=w[j1+d][1] and not(got[i1+d][0][0]==':'==w[j1+d][1][0]):
                    c=crops[got[i1+d][1]]; prev=[t[2] for t in want[:w[j1+d][0]] if t[2]][-3:]
                    K.append('BAR %d:%d@%d page %s gabc %s after %s'%(c[4],c[5],got[i1+d][2]//2,got[i1+d][0],w[j1+d][1],' '.join(prev)))
    for x in K: print(x)
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13); FS=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
    ims=[]; xa=int(min(np.where((c[int(L[0]-y0)-3:int(L[0]-y0)+4]<128).any(0))[0][0] for c,L,y0,s,_,_ in crops)); xa=max(0,xa-60)
    for c,L,y0,s,pp,si in crops:
        c=c[:,:2640]; im=Image.fromarray(c).convert('RGB').resize((int(c.shape[1]*Z),int(c.shape[0]*Z)),Image.LANCZOS)
        o=Image.new('RGB',(im.width,im.height+34),'white'); o.paste(im,(0,34)); ims.append(o)
        d=ImageDraw.Draw(o); d.text((2,2),'%d:%d'%(pp,si),fill=(200,0,0),font=F)
        for k in range(0,7,2): d.text((2,34+(L[3]-k*s/2-y0)*Z-8),chr(100+k),fill=(0,120,0),font=F)
    last=(0,60)
    for i,t in enumerate(want):
        if i in pos: ci,x,ok=pos[i]; last=(ci,x); X=x*Z-4
        else: ci,x=last; ok=False; X=x*Z+8; last=(ci,x+18)
        d=ImageDraw.Draw(ims[ci])
        if t[0]=='piece': continue
        lab=t[1]; col=(0,0,220) if ok else (230,0,0)
        if t[0] in('acc','clef'): col=(0,130,0)
        d.text((X,18),lab,fill=col,font=F)
        if t[2]: d.text((X-4,2),t[2].strip(),fill=(90,0,90),font=FS)
    W=max(i.width for i in ims); 
    n=0; cur=[];h=0
    def flush():
        nonlocal n,cur,h
        if not cur: return
        o=Image.new('RGB',(W,h),'white'); y=0
        for i in cur: o.paste(i,(0,y)); y+=i.height
        f='tmp/%s_%d.png'%(name,n); o.save(f); print(f,o.size); n+=1;cur=[];h=0
    SEL=os.environ.get('SEL','').split(',')
    if SEL!=['']: ims=[i for i,c in zip(ims,crops) if '%d:%d'%(c[4],c[5]) in SEL]
    for i in ims:
        if h+i.height>1560: flush()
        cur.append(i);h+=i.height
    flush()
    for b in bad: print(*b)
run(sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]) if len(sys.argv)>4 else .5)
