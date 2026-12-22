# crop.py OUT spec... ; spec = a|m:PAGE:y0:y1[:x0:x1] in vision px ; stacks crops
import sys,subprocess
from PIL import Image,ImageDraw
P='/mnt/user-data/uploads/overnight/pdfs/'; W=[]
for sp in sys.argv[2:]:
    f=sp.split(':'); b={'a':'antiphonarium_1933','m':'matutinum_1936'}[f[0]]; n=int(f[1]); y0,y1=int(f[2]),int(f[3])
    o='/tmp/claude-0/s/397270239298/scratchpad/pg_%s%d'%(f[0],n)
    import os
    if not os.path.exists(o+'.png'): subprocess.run(['nice','pdftoppm','-r','200','-f',str(n),'-l',str(n),'-gray','-png','-singlefile',P+b+'.pdf',o])
    im=Image.open(o+'.png'); k=im.width/float(SC[f[0]]) if False else None
    W.append((im,f,sp))
import json
out=[]
for im,f,sp in W:
    vw=json.load(open('/tmp/claude-0/s/397270239298/scratchpad/vw.json'))[f[0]]
    k=im.width/vw
    x0,x1=(int(f[4]),int(f[5])) if len(f)>5 else (0,vw)
    c=im.crop((int(x0*k),int(int(f[2])*k),int(x1*k),int(int(f[3])*k)))
    if c.width>1150: c=c.resize((1150,int(c.height*1150/c.width)))
    d=Image.new('L',(max(c.width,300),c.height+16),255); d.paste(c,(0,16)); ImageDraw.Draw(d).text((2,2),sp,fill=0); out.append(d)
o=Image.new('L',(max(c.width for c in out),sum(c.height for c in out)),255); y=0
for c in out: o.paste(c,(0,y)); y+=c.height
o.save(sys.argv[1]); print(o.size)
