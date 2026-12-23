# txz.py PAGE:STAFF@x0@x1 ... : the words under a staff, enlarged (x in overlay px at .42), stacked -> tmp/tx.png
import sys,os
av=sys.argv[1:]; sys.argv=['x']
exec(open('/tmp/qc/out/revproc/ov.py').read().rsplit('run(sys.argv',1)[0])
from PIL import Image
ims=[]
if av[0]=='-30': ED='30'; av=av[1:]
for a in av:
    ps,x0,x1=a.split('@'); p,s=map(int,ps.split(':')); g=page(p); L=staves(g.astype(float))[s]; sp=L[-1]-L[0]
    c=g[int(L[-1]+sp*.05):int(L[-1]+sp*1.15),int(int(x0)/.42):int(int(x1)/.42)]
    ims.append(Image.fromarray(c.astype('uint8')))
ims=[i.resize((int(i.width*float(os.environ.get("Z",".75"))),int(i.height*float(os.environ.get("Z",".75"))))) for i in ims]
W=1100;x=y=0;rh=0;o=Image.new('L',(W,2000),255)
for i in ims:
    if x+i.width>W: x=0;y+=rh+4;rh=0
    o.paste(i,(x,y));x+=i.width+8;rh=max(rh,i.height)
o.crop((0,0,W,y+rh)).save('/tmp/qc/out/revproc/tmp/tx.png');print(W,y+rh)
