"""look3.py OUT key...: the book's lines of a piece, with the reader's syllables written over their first note, over the printed words"""
import sys,json,re,os; sys.path.insert(0,'/tmp/omr36')
from al62 import *
import numpy as np
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
R=json.load(open('/tmp/r3/prod.json')); BK={}
def rows(key,mx=3,skip=0):
    r=R[key]; t=r['best']['t']; B=BK.setdefault(t,Book(t)); txt=re.sub(r'℟\.(?:br\.)?','',r['txt']); txt=txt.split('℣')[0] if r['part']=='R' else txt
    T=nfd(re.sub(r'[℟℣]\.?','',txt)); h=[q for q in B.find(T,4)]; z=None
    for q in h:
        x=build(B,txt,q)
        if 'err' not in x and x['rows'][0][0]==r['best']['at']: z=x; break
    if not z: return []
    out=[]; si=0
    for (at,c),cu in zip(z['rows'],z['cuts']):
        row=next(x for x in B.rows if x['at']==at); H=sorted(row['H'],key=lambda h:h['x']); 
        # the heads of the piece in this row
        n=cu[0][-1] if cu[0] else 0; import bisect
        out.append((at,row,cu,si,len(cu[0]))); si+=len(cu[0])
    I=[]
    for at,row,cu,s0,k in out[skip:skip+mx]:
        z_=np.load('/tmp/r3/strips/t%d_%04d.npz'%tuple(at[:2])); a=255-z_['k%d'%at[2]]; x0,sc=z_['m'][at[2]]
        import b62
        B_=b62.page(*at[:2]); S=b62.segs(B_)[at[2]]; y0=max(0,min(S['ys'])-45); y1=max(S['ys'])+175; X0=max(0,S['x0']-40); im=Image.fromarray(np.where(B_[y0:y1,X0:S['x1']+30],0,255).astype('uint8')); im=im.resize((im.width*6//10,im.height*6//10)).convert('RGB'); o=Image.new('RGB',(im.width,im.height+16),'white'); o.paste(im,(0,16)); d=ImageDraw.Draw(o)
        H=sorted(row['H'],key=lambda h:h['x']); tot=cu[0][-1] if cu[0] else 0
        # the piece may begin after a double bar in the row: shift so that the last head used is right
        off=0
        if at==out[0][0]:
            bars=row['bars']; dbl=[(p[0]+q[0])/2 for p,q in zip(sorted(bars),sorted(bars)[1:]) if q[0]-p[0]<26]; 
            for x in dbl:
                c=sum(h['x']<x for h in H)
                if len(H)-c==tot or (at==out[-1][0] and False): off=c
        for h in H:
            x=((h['x']+h['x1'])/2-X0)*.6; y=16+(np.interp(h['x'],S['xs'],S['ys'])+3*S['sp']-h['r']*S['sp']/2-y0)*.6; d.ellipse((x-3,y-3,x+3,y+3),fill=(230,0,0) if h['e']<.35 else (0,200,0))
            if h['e']>=.35: d.ellipse((x-11,y-11,x+11,y+11),outline=(0,170,0),width=2)
        e=cu[1]
        for j in range(k):
            h=H[off+e] if off+e<len(H) else H[-1]; d.text(((h['x']-X0)*.6,1),z['SY'][s0+j][0],fill=(200,0,0),font=F); e=cu[0][j]
        d.text((2,o.height-14),'%d.%d.%d'%tuple(at),fill=(0,0,255)); I.append(o)
    return I
if __name__=='__main__':
    I=[]
    for k in sys.argv[2:]: I+=rows(k)
    w=max(i.width for i in I); o=Image.new('RGB',(w,sum(i.height+4 for i in I)),'white'); y=0
    for i in I: o.paste(i,(0,y)); y+=i.height+4
    o.save(sys.argv[1]); print(o.size)
