import sys; sys.path[:0]=['/tmp/qc/out/revlat','/tmp/qc/out/revrest']
from marg import *
from crop import words
def loc(p,ph):
    from crop import find
    r,w=find('m',p,ph); return (r,(w[0][2]+w[0][4])/2) if w else (0,None)
def strips(items,out,w=780,cap=1500):
    """items (label,pdf,phrase or y,dy_up,dy_dn)"""
    T=[]
    for l,p,ph,u,dn in items:
        r,y=(1,ph) if isinstance(ph,float) else loc(p,ph)
        if y is None: print('??',l); continue
        im=pic('m',p,(.02,max(0,y-u),.985,min(1,y+dn)),w); T.append(('%s pdf%d %.2f'%(l,p,r),im))
    cols=[0,0]; P=[]
    for l,c in T:
        k=0 if cols[0]+c.height+16<=max(cap,0) and cols[0]<=cols[1]+400 else 1; P.append((k*(w+20),cols[k],l,c)); cols[k]+=c.height+16
    S=Image.new('L',(2*w+20,max(cols)),255); D=ImageDraw.Draw(S)
    for x,y,l,c in P: S.paste(c,(x,y+15)); D.rectangle((x,y,x+260,y+14),fill=210); D.text((x,y-1),l,fill=0,font=F)
    if cols[1]==0: S=S.crop((0,0,w,max(cols)))
    S.save(out); print(out,S.size)
