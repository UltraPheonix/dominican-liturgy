import sys
from pg import crop
from PIL import Image,ImageOps
ps=[int(x) for x in sys.argv[2:]]; I=[]
for p in ps:
    im=crop(p,(0.05,0.08,0.97,0.98),1400); b=ImageOps.invert(im.point(lambda v:0 if v<128 else 255)).getbbox(); im=im.crop(b); im=im.resize((660,int(im.size[1]*660/im.size[0])),Image.LANCZOS); I.append(im)
W=sum(i.size[0]+15 for i in I); H=max(i.size[1] for i in I); c=Image.new('L',(W,H),255); x=0
for i in I: c.paste(i,(x,0)); x+=i.size[0]+15
c.save(sys.argv[1]); print(c.size)
