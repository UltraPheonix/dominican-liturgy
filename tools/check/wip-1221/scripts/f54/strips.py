import json,subprocess,os,sys
from PIL import Image,ImageDraw,ImageFont
f=json.load(open('/tmp/m25/flag_frozen.json')); a,b=int(sys.argv[1]),int(sys.argv[2]); F=f[a:b]; S=[]; cache={}
font=ImageFont.load_default()
for i,x in enumerate(F):
    n=x['n']
    if n not in cache:
        cache.clear(); o='/tmp/m25/img/s%d'%n; os.makedirs('/tmp/m25/img',exist_ok=True); subprocess.run(['pdftoppm','-r','132','-f',str(n),'-l',str(n),'-gray','-png','-singlefile','/mnt/user-data/uploads/overnight/pdfs/martyrologium_1925.pdf',o]); cache[n]=Image.open(o+'.png')
    k=132/220; y=x['y']*k; im=cache[n].crop((int(x['x']*k)-14,int(y-13),int(x['x']*k)-14+640,int(y+14)))
    t=Image.new('L',(680,28),255); t.paste(im,(38,0)); ImageDraw.Draw(t).text((2,8),str(a+i),fill=0,font=font); S.append(t)
R=(len(S)+1)//2; c=Image.new('L',(1370,R*28),255)
for i,t in enumerate(S): c.paste(t,((i//R)*690,(i%R)*28))
c.save('/tmp/m25/sheet.png'); print(c.size)
for i,x in enumerate(F): print(a+i,x['k'],x['t'])
