"""crop.py OUT h f[:y] f[:y] ... : parts of pictures side by side"""
import sys
from PIL import Image
o,h=sys.argv[1],int(sys.argv[2]); ims=[]
for a in sys.argv[3:]:
    f,_,y=a.partition(':'); i=Image.open('img/'+f+'.png').convert('RGB'); y=int(y or 0); ims.append(i.crop((0,y,i.width,min(i.height,y+h))))
W=sum(i.width for i in ims)+10*len(ims); r=Image.new('RGB',(W,h),'grey'); x=0
for i in ims: r.paste(i,(x,0)); x+=i.width+10
r.save('img/'+o+'.png'); print(r.size)
