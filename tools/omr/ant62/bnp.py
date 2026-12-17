"""bnp.py OUT n0 n1 : the same line ends, cut from the page itself, clef and all"""
import sys,json; sys.path.insert(0,'/tmp/omr36'); from al62 import *; import b62
import numpy as np
from PIL import Image,ImageDraw,ImageFont
IT=json.load(open('/tmp/r3/bnd.json')); B={1:Book(1),2:Book(2)}; by={tuple(r['at']):r for t in B for r in B[t].rows}; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',12)
sel=[int(x) for x in sys.argv[2].split(',')] if ',' in sys.argv[2] else list(range(int(sys.argv[2]),min(len(IT),int(sys.argv[3]))))
C={}
def pg(t,n):
    if (t,n) not in C: C.clear() if len(C)>3 else None; C[(t,n)]=np.asarray(b62.page(t,n)).astype(float)
    a=C[(t,n)]; return a
def cut(r,end):
    a=pg(*r['at'][:2]); a=a*(255 if a.max()<=1 else 1); s=r['sp']; y=r['y']
    x=r['x1']-130 if end else r['x0']-45; im=a[int(max(0,y-1.6*s)):int(y+5*s),int(max(0,x)):int(max(0,x))+(200 if end else 230)]
    im=Image.fromarray(np.clip(im,0,255).astype('uint8')).convert('RGB'); return im.resize((int(im.width*.95),int(im.height*.95)))
o=Image.new('RGB',(4*430,((len(sel)+3)//4)*215),'white'); d=ImageDraw.Draw(o)
for j,n in enumerate(sel):
    x,y=by[tuple(IT[n][0])],by[tuple(IT[n][1])]; X,Y=(j%4)*430,(j//4)*215; o.paste(cut(x,True),(X,Y+14)); o.paste(cut(y,False),(X+200,Y+14)); d.text((X+2,Y),'%d %d.%d.%d %s%s>%s%s cu%s f%s'%((n,)+tuple(x['at'])+(x['clef'][0],x['clef'][1],y['clef'][0],y['clef'][1],x['custos'] and x['custos'][0],y['H'][0]['r'])),fill=(200,0,0),font=F)
o.save(sys.argv[1]); print(o.size)
