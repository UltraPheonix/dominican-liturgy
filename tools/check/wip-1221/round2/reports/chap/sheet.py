# sheet.py PAGE S0 S1 [Z] : staves S0..S1 of a 1913 page, stacked, unlabelled but with a scale at the left margin (letters d f h j on lines) -> img/s_PAGE_S0.png
import sys, numpy as np, subprocess, os
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,'/home/claude/dominican-liturgy/tools/pdfomr')
from m39app import staves
pp,s0,s1=map(int,sys.argv[1:4]); Z=float(sys.argv[4]) if len(sys.argv)>4 else .8
c='gt/proc_%d.npy'%(pp+16)
if not os.path.exists(c): subprocess.run(['python3','grid.py',str(pp),'-1'],check=True)
g=np.load(c); st=staves(g); print(len(st),'staves')
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); ims=[]
for si in range(s0,min(s1,len(st)-1)+1):
    L=st[si]; s=(L[3]-L[0])/3; y0=max(0,int(L[0]-2.0*s)); y1=int(L[3]+2.6*s)
    im=Image.fromarray(g[y0:y1].astype(np.uint8)).convert('RGB'); im=im.resize((int(im.width*Z),int(im.height*Z)),Image.LANCZOS); d=ImageDraw.Draw(im)
    for xx in list(range(0,im.width,300)):
        for k in range(-1,8):
            y=(L[3]-k*s/2-y0)*Z
            if k%2==0 or k in(-1,7): d.text((xx,y-9),chr(100+k),fill=(0,140,0) if k%2==0 else (230,110,0),font=F)
    d.text((im.width-60,4),'%d:%d'%(pp,si),fill=(200,0,0),font=F); ims.append(im)
W=max(i.width for i in ims); H=sum(i.height for i in ims); o=Image.new('RGB',(W,H),'white'); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
f='img/s_%d_%d.png'%(pp,s0); o.save(f); print(f,o.size)
