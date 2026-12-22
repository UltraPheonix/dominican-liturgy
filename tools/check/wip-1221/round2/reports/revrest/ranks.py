import json,sys,re,datetime,difflib
sys.path[:0]=['/tmp/qc/out/revlat','/tmp/qc/out/revrest']
from crop import words,na; from pg import pic; from cells import cells
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
M=json.load(open('/tmp/m25/meta.json')); d=json.load(open('/tmp/qc/out/revlat/la_restore.json'))
R=[(i,x) for i,x in enumerate(d) if x['office']=='1954' and x['verdict'].startswith('rank')]
K=[]
for i,x in R:
    m=re.search(r'pdf (\d+) ([LR])',x['page']); p=int(m[1]); s=int(m[2]=='R')
    dt=(datetime.date.fromisoformat(x['dates'][0])+datetime.timedelta(1)).strftime('%m-%d'); M0=M[dt]
    J=json.load(open('/tmp/m25/vision_martyrologium_1925/p%04d.json'%p))
    q=na(x['old']).replace(' ','')[-34:]; best=(0,None)
    L=sorted([z for z in J if int(z['box'][0]>1872)==s],key=lambda z:z['box'][1])
    for k,z in enumerate(L):
        # join of this line and the one before
        t=na((L[k-1]['text'] if k else '')+z['text']).replace(' ','')
        t2=na(z['text']).replace(' ','')
        r=max(difflib.SequenceMatcher(None,q,t2[-34:],autojunk=False).ratio(),difflib.SequenceMatcher(None,q,t[:len(t)][-34:],autojunk=False).ratio(), 1.0*(q[-12:] in t2))
        if r>best[0]: best=(r,z['box'])
    y=best[1][1]; X=(.155,.495) if s==0 else (.51,.86)
    # last para containing the rank on the site: its beginning
    para=[l for c in cells('1954',x['dates'][0]) for l in c[0].split('\n') if x['new'].strip()[-60:] in l]
    b=(X[0],max(0,(y-130)/2496),X[1],min(1,(y+165)/2496)); im=pic('25',p,b,650)
    hd=None
    if M0[0]==p and M0[1]==s: hd=pic('25',p,(X[0],max(0,(M0[2]-45)/2496),X[1],(M0[2]+75)/2496),650)
    K.append((i,dt,p,'LR'[s],round(best[0],2),M0,para,im,hd))
n=0; cols=[0,0]; S=None; items=[]
def flush():
    global n,items,cols
    if not items: return
    S=Image.new('L',(1310,max(cols)),255); D=ImageDraw.Draw(S)
    for x,y,k in items:
        D.text((x,y),'#%d day %s p%d%s m%.2f %s'%(k[0],k[1],k[2],k[3],k[4],'' if k[8] else 'heading at p%d%s y%d'%(k[5][0],'LR'[k[5][1]],k[5][2])),fill=0,font=F)
        y+=17
        if k[8]: S.paste(k[8],(x,y)); y+=k[8].height; D.line((x,y,x+650,y),fill=0); y+=2
        S.paste(k[7],(x,y))
    S.save('pic/r%d.png'%n); n+=1; items=[]; cols=[0,0]
for k in K:
    h=17+(k[8].height+2 if k[8] else 0)+k[7].height+10; c=cols.index(min(cols))
    if cols[c]+h>1900: flush(); c=0
    items.append((c*660,cols[c],k)); cols[c]+=h
flush()
print(n)
for k in K: print(k[0],k[1],k[2],k[3],k[4],[ (l[:45]+' ... '+l[-60:]) for l in k[6]])
