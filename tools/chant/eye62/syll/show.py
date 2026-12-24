"""shw.py OUT id:rows ... : staves of the page with OUR syllables over the notes they are given (rows = offsets from the first staff, or - for the flagged ones)"""
import numpy as np, sys,os,pickle,json; sys.path.insert(0,'/tmp/omr36b'); os.chdir('/tmp/omr36b')
from al62 import *
import b62; from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17); A=pickle.load(open('/tmp/qc/sp/allq4.pkl','rb')); BK={}; I=[]; W=1500
for a in sys.argv[2:]:
    b,_,rs=a.partition(':'); t,i,Q=A[b][:3]; B=BK.setdefault(t,Book(t))
    for j in map(int,rs.split(',')):
        x=B.rows[i+j]; at=x['at']; P=b62.page(at[0],at[1]); S=b62.segs(P)[at[2]]
        y0=max(0,min(S['ys'])-30); y1=int(max(S['ys'])+min(5.6*S['sp'],165)); X0=max(0,S['x0']-60); X1=min(P.shape[1],S['x1']+30) if hasattr(P,'shape') else S['x1']+30
        im=Image.fromarray((np.asarray(P[y0:y1,X0:X1])==0).astype('uint8')*255).convert('RGB'); k=W/ max(im.width,1100); im=im.resize((int(im.width*k),int(im.height*k)))
        o=Image.new('RGB',(W,im.height+24),'white'); o.paste(im,(0,24)); d=ImageDraw.Draw(o); d.text((2,2),b+'/%d'%j,fill=(180,0,0),font=F)
        for n0,v0,w,g in Q:
            if not n0 and v0 and v0[0]==j: d.text(((v0[1]-X0)*k,2),w,fill=(220,0,0),font=F)
            if n0 and n0[0]==j: X=(n0[1]-X0)*k; d.text((X,2 if X>150 else 2),w,fill=(0,40,200),font=F); d.line((X+4,22,X+4,34),fill=(0,40,200))
        I.append(o)
c=Image.new('RGB',(W,sum(z.height+4 for z in I)),(120,120,120)); y=0
for z in I: c.paste(z,(0,y)); y+=z.height+4
c.save(sys.argv[1]); print(c.size)
