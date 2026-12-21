# pgs.py n:side[:y0-y1] ... crops of book pages at 100 dpi (side 0/1), side by side
import sys,subprocess
from PIL import Image,ImageDraw
T=[]
for a in sys.argv[1:]:
    b=a.split(':'); n,s=int(b[0]),int(b[1]); y0,y1=(map(int,b[2].split('-')) if len(b)>2 else (0,1200))
    subprocess.run(['pdftoppm','-r','105','-f',str(n),'-l',str(n),'-gray','-png','-singlefile','/mnt/user-data/uploads/overnight/pdfs/martyrologium_1925.pdf','/tmp/m25/img/q'])
    im=Image.open('/tmp/m25/img/q.png'); w=im.width//2; t=im.crop((s*w+ (170 if s==0 else 60),y0,s*w+(170 if s==0 else 60)+650,y1)); ImageDraw.Draw(t).text((3,3),a,fill=0); T.append(t)
c=Image.new('L',(650*len(T),max(t.height for t in T)),255)
for i,t in enumerate(T): c.paste(t,(650*i,0))
c.save('/tmp/m25/pgs.png'); print(c.size)
