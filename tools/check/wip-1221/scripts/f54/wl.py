import json,pickle,subprocess,sys
from PIL import Image,ImageDraw
pairs=[a.split(':') for a in sys.argv[1:]]
o=pickle.load(open('/tmp/m25/order.pkl','rb')); D=json.load(open('/tmp/m25/days.json')); meta=json.load(open('/tmp/m25/meta.json'))
dayof={}
keys=sorted(meta,key=lambda k:(meta[k][0],meta[k][1],meta[k][2]))
L=[l for x in o if x for l in x['lines']] if isinstance(o[0],dict) or True else []
import re,unicodedata
def b(s): return ''.join(c for c in unicodedata.normalize('NFD',s.replace('æ','e').replace('ǽ','e')) if c.isalpha()).lower()
import os; OFF=int(os.environ.get("OFF","0"))
out=[];pg={}
for k,w in pairs:
    p0=meta[k][0]; best=None
    for n,c,l in L:
        if p0<=n<=p0+2:
            for t in l['t'].split():
                if b(t)==b(w) and best is None: best=(n,l)
    if not best: print('no',k,w); continue
    n,l=best
    if n not in pg:
        subprocess.run(['pdftoppm','-r','180','-f',str(n),'-l',str(n),'-gray','-png','-singlefile','/mnt/user-data/uploads/overnight/pdfs/martyrologium_1925.pdf','/tmp/m25/img/w']); pg[n]=Image.open('/tmp/m25/img/w.png').copy()
    s=180/220; x,y=l['x']*s,l['y']*s; out.append((k+' '+w.encode('ascii','ignore').decode(),pg[n].crop((int(x)-10+OFF,int(y)-18,int(x)+640+OFF,int(y)+20))))
H=(len(out)+1)//2; S=Image.new('L',(1560,H*40),255); d=ImageDraw.Draw(S)
for i,(t,im) in enumerate(out):
    X=(i//H)*780; Y=(i%H)*40; S.paste(im,(X+125,Y)); d.text((X+2,Y+12),t,fill=0)
S.save('/tmp/m25/wl.png'); print(len(out))
