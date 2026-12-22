# zo.py PAGE:STAFF X0 X1 (x in overlay px at Z=.5) [zoom] -> tmp/z.png with line letters
import sys,numpy as np
sys.argv,av=['x'],sys.argv
import importlib.util,re
src=open('ov.py').read().rsplit('run(sys.argv',1)[0]; exec(src)
ims=[]
for a in av[1:]:
    ps,x0,x1=a.split('@'); pp,si=map(int,ps.split(':')); x0,x1=int(x0)*2,int(x1)*2
    g=page(pp); L=staves(g)[si]; s=(L[3]-L[0])/3; y0=max(0,int(L[0]-1.6*s)); y1=int(L[3]+2.6*s)
    im=Image.fromarray(g[y0:y1,x0:x1]).convert('RGB'); Z=min(3,1100/(x1-x0)); im=im.resize((int(im.width*Z),int(im.height*Z)),Image.LANCZOS)
    o=Image.new('RGB',(im.width+30,im.height),'white'); o.paste(im,(30,0)); d=ImageDraw.Draw(o); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14)
    for k in range(-1,8): d.text((2+(k%2)*13,(L[3]-k*s/2-y0)*Z-8),chr(100+k),fill=(0,120,0) if k%2==0 else (220,90,0),font=F)
    d.text((o.width-90,2),a.split('@')[0],fill=(200,0,0),font=F); ims.append(o)
W=max(i.width for i in ims); o=Image.new('RGB',(W,sum(i.height for i in ims)),'white'); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
o.save('tmp/z.png'); print(o.size)
