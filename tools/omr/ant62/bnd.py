"""bnd.py OUT n0 n1: every line end that disagrees, in the pieces held back: the end of the line and the start of the next"""
import sys,json; sys.path.insert(0,'/tmp/omr36'); from al62 import *
import numpy as np
from PIL import Image,ImageDraw,ImageFont
R=json.load(open('/tmp/r3/prod.json')); B={1:Book(1),2:Book(2)}; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12); st=lambda r,q:q-(r['clef'][1]-1)*2+(0 if r['clef'][0]=='c' else 4); IT=[]; seen=set()
for k,r in R.items():
    b=r['best']
    if r['good'] or not b or not b['start']: continue
    i=next(i for i,x in enumerate(B[b['t']].rows) if x['at']==b['at']); rows=B[b['t']].rows[i:i+b['rows']]
    for x,y in zip(rows,rows[1:]):
        if not x['custos'] and x['bars'] and x['x1']-x['bars'][-1][0]<45 and x['bars'][-1][1]>2.5: continue
        f=min(y['H'],key=lambda h:h['x']) if y['H'] else None
        if not(x.get('eye') or x['custos'] and f and st(x,x['custos'][0])==st(y,f['r'])) and tuple(x['at']) not in seen: seen.add(tuple(x['at'])); IT.append((x,y))
print(len(IT)); json.dump([(x['at'],y['at']) for x,y in IT],open('/tmp/r3/bnd.json','w'))
def cut(r,end):
    z=np.load('/tmp/r3/strips/t%d_%04d.npz'%tuple(r['at'][:2])); a=255-z['k%d'%r['at'][2]]; x0,sc=z['m'][r['at'][2]]; W=a.shape[1]; s=a[8:76,-95:] if end else a[8:76,:95]; o=W-s.shape[1] if end else 0
    im=Image.fromarray(s).resize((s.shape[1]*2-s.shape[1]//2,102)).convert('RGB'); d=ImageDraw.Draw(im); q=1.5
    for h in r['H']:
        x=(((h['x']+h['x1'])/2-x0)/sc-o)*q; y=(62-6*h['r']-8)*q
        if -2<x<im.width: d.ellipse((x-3,y-3,x+3,y+3),fill=(255,0,0))
    if end and r['custos']: y=(62-6*r['custos'][0]-8)*q; d.line((im.width-22,y,im.width,y),fill=(0,160,0),width=2)
    return im
n0,n1=int(sys.argv[2]),int(sys.argv[3]); S=IT[n0:n1]; o=Image.new('RGB',(5*296,((len(S)+4)//5)*120),'white'); d=ImageDraw.Draw(o)
for j,(x,y) in enumerate(S): X,Y=(j%5)*296,(j//5)*120; o.paste(cut(x,True),(X,Y+14)); o.paste(cut(y,False),(X+148,Y+14)); d.text((X+2,Y),'%d %d.%d.%d %s%d>%s%d'%((n0+j,)+tuple(x['at'])+(x['clef'][0],x['clef'][1],y['clef'][0],y['clef'][1])),fill=(0,0,0),font=F)
o.save(sys.argv[1]); print(o.size)
