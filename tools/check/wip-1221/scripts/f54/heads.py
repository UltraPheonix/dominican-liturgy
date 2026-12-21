import json,sys,subprocess,os,pickle
from PIL import Image,ImageDraw
sys.argv_=sys.argv[1:]; days=[a.split(':') for a in sys.argv[1:]]
meta=json.load(open('/tmp/m25/meta.json')); T=[]
for d in days:
    k=d[0]; h=int(d[1]) if len(d)>1 else 430; n,s,y,x,y2=meta[k]
    o='/tmp/m25/img/h%d'%n; os.makedirs('/tmp/m25/img',exist_ok=True)
    if not os.path.exists(o+'.png'): subprocess.run(['pdftoppm','-r','116','-f',str(n),'-l',str(n),'-gray','-png','-singlefile','/mnt/user-data/uploads/overnight/pdfs/martyrologium_1925.pdf',o])
    f=116/220; im=Image.open(o+'.png'); t=im.crop((int((x-60)*f),int((y+ (205 if len(d)<3 else int(d[2])))*f),int((x-60)*f)+575,int((y+205+h)*f))); c=Image.new('L',(580,t.height+14),255); c.paste(t,(0,12)); ImageDraw.Draw(c).text((3,0),k,fill=0); T.append(c)
cols=[[],[],[]]; H=[0,0,0]
for t in T:
    i=H.index(min(H)); cols[i].append((H[i],t)); H[i]+=t.height
c=Image.new('L',(1740,max(H)),255)
for i in range(3):
    for y,t in cols[i]: c.paste(t,(i*580,y))
c.save('/tmp/m25/heads.png'); print(c.size)
