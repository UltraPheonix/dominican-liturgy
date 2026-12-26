import sys
from PIL import Image
o,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ims=[Image.open(f).convert('RGB') for f in sys.argv[4:]]
ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]; h=max(i.height for i in ims); rows=-(-len(ims)//cols)
c=Image.new('RGB',((w+8)*cols,(h+8)*rows),'#888')
for k,i in enumerate(ims): c.paste(i,((k%cols)*(w+8),(k//cols)*(h+8)))
c.save(o); print(c.size)
