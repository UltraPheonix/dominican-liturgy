import json,sys,os
from PIL import Image,ImageDraw
keep=[r for r in json.load(open('keep_rows.json')) if r['sheet']]
keep.sort(key=lambda r:-r['places'])
B='/mnt/user-data/uploads/overnight/results/eyesheets/'
sel=[int(x) for x in sys.argv[2:]]
cells=[]
for n in sel:
    r=keep[n]; s,i=r['sheet']
    im=Image.open(B+s+'.png').convert('RGB'); W,H=im.size
    cw=W//2; ch=H/6; col=i%2; row=i//2
    c=im.crop((col*cw,int(row*ch)-8,(col+1)*cw,int((row+1)*ch)+4))
    d=ImageDraw.Draw(c); d.rectangle((0,0,60,22),fill=(255,255,0)); d.text((4,4),'#%d'%n,fill=(0,0,0))
    cells.append(c)
w,h=cells[0].size
out=Image.new('RGB',(2*w,((len(cells)+1)//2)*h),'white')
for j,c in enumerate(cells): out.paste(c,((j%2)*w,(j//2)*h))
out.save(sys.argv[1])
