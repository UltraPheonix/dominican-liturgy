import json,subprocess,sys
from PIL import Image
Q=[(46,'etiam extra tempus Paschale'),(47,'semper dicuntur cum duplici'),(50,'quod etiam servetur'),(1938,'extra Dominicas'),(326,'Non fiant Prostr'),(328,'Hac die in Laudibus'),(344,'Non dicatur Capitulum'),(361,'verba eórum. Allel'),(362,'Mémores'),(371,'Sub throno'),(424,'Legendum est'),(2026,'De Virginibus et non')]
O=[]
for n,w in Q:
    s=json.load(open('/home/claude/b1924/breviarium_1924/p%04d.json'%n),strict=False)
    b=next((b for b in s if w.replace(' ','') in b.get('text','').replace('\n','').replace('-','').replace(' ','').replace('*','')),None)
    if not b: print('no',n,w); continue
    mx=max(x['bbox'][2] for x in s); my=max(x['bbox'][3] for x in s)
    subprocess.run(['python3','/tmp/qc/t/q.py','img','1924',str(n),'/tmp/f54/_t.png'],capture_output=True); im=Image.open('/tmp/f54/_t.png').convert('RGB')
    O.append((n,b['bbox'],im.size,mx,my,im))
    print(n,b['bbox'],im.size,mx,my)
json.dump([o[:5] for o in O],open('_c.json','w'))
R=[]
for n,b,(w,h),mx,my,im in O:
    if n in (47,50): continue
    H=2046; W_=w/h*H; f=(max(0,b[0]/W_-.03),max(0,b[1]/H-.02),min(1,b[2]/W_+.03),min(1,b[3]/H+.03))
    subprocess.run(['python3','/tmp/qc/t/q.py','img','1924',str(n),'/tmp/f54/_t.png']+[str(x) for x in f],capture_output=True); R.append(Image.open('/tmp/f54/_t.png').convert('RGB').resize((620,int(620*Image.open('/tmp/f54/_t.png').size[1]/Image.open('/tmp/f54/_t.png').size[0]))))
cols=[[],[],[]]
for r in R: min(cols,key=lambda c:sum(x.size[1]+12 for x in c)).append(r)
H=max(sum(x.size[1]+12 for x in c) for c in cols); m=Image.new('RGB',(3*640,H),'grey')
for i,c in enumerate(cols):
    y=0
    for x in c: m.paste(x,(i*640,y)); y+=x.size[1]+12
m.save('m5.png'); print(m.size)
P=[]
for n in (46,47,50):
    subprocess.run(['python3','/tmp/qc/t/q.py','img','1924',str(n),'/tmp/f54/_t.png','0','0','1','1'],capture_output=True); P.append(Image.open('/tmp/f54/_t.png').convert('RGB'))
m=Image.new('RGB',(sum(x.size[0] for x in P),max(x.size[1] for x in P)),'white'); x0=0
for x in P: m.paste(x,(x0,0)); x0+=x.size[0]
m.save('m6.png'); print(m.size)
