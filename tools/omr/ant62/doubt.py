"""doubt.py: the notes on which the two readers differ, in the good pieces: a small picture each, the model's reading marked; the measuring reader's blue"""
import sys,json; sys.path.insert(0,'/tmp/omr36')
from al62 import *
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=json.load(open('/tmp/r3/prod.json')); B={1:Book(1),2:Book(2)}; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13); IT=[];seen=set(); SZ={}
for k,r in R.items():
    if not r['good'] or not r['h']: continue
    b=r['best']; i=next(i for i,x in enumerate(B[b['t']].rows) if x['at']==b['at'])
    for row in B[b['t']].rows[i:i+b['rows']]:
        for h in row['H']:
            q=tuple(row['at'])+(round(h['x']),)
            if h['e']>=.35 and q not in seen: seen.add(q); IT.append((q,h,row))
print(len(IT)); json.dump([list(q) for q,_,_ in IT],open('/tmp/r3/doubt.json','w'))
def pic(q,h,row):
    z=np.load('/tmp/r3/strips/t%d_%04d.npz'%q[:2]); a=255-z['k%d'%q[2]]; x0,sc=z['m'][q[2]]; x=int(((h['x']+h['x1'])/2-x0)/sc); P=np.full((80,44),255,np.uint8); l=max(0,x-22); s=a[:,l:x+22]; P[:,l-(x-22):l-(x-22)+s.shape[1]]=s
    im=Image.fromarray(P[8:76]).resize((88,136)).convert('RGB'); d=ImageDraw.Draw(im)
    for g in row['H']:
        gx=(((g['x']+g['x1'])/2-x0)/sc-(x-22))*2; gy=(62-6*g['r']-8)*2
        if -2<gx<90: d.ellipse((gx-3,gy-3,gx+3,gy+3),fill=(255,0,0) if g is h else (255,160,160))
    for g in row['old']['H']:
        gx=(((g['x']+g['x1'])/2-x0)/sc-(x-22))*2; gy=(62-6*g['r']-8)*2
        if -2<gx<90: d.rectangle((gx-8,gy-8,gx+8,gy+8),outline=(0,90,255))
    return im
n0,n1=int(sys.argv[2]),int(sys.argv[3]); W=16; S=IT[n0:n1]; o=Image.new('RGB',(W*92,((len(S)+W-1)//W)*152),'white'); d=ImageDraw.Draw(o)
for j,(q,h,row) in enumerate(S): x,y=(j%W)*92,(j//W)*152; o.paste(pic(q,h,row),(x,y+14)); d.text((x+2,y),str(n0+j),fill=(0,0,0),font=F)
o.save(sys.argv[1]); print(o.size)
