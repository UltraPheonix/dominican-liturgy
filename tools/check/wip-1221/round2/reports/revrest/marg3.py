import sys; sys.path[:0]=['/tmp/qc/out/revlat','/tmp/qc/out/revrest']
from marg import *
R=pickle.load(open('w_marg.pkl','rb')); T=[]; seen=set()
for i,p,L,Rr,W,H,cl in R:
    if p in seen: continue
    seen.add(p); im=pic('m',p,(0,0,1,1),1500)
    T.append(('p%d head'%p,im.crop((100,int(.095*H),1400,int(.125*H))).resize((780,int(.03*H*.6)))))
    for s,y0,y1,w in cl:
        if w<30: continue
        c=im.crop((60 if s=='L' else 150,max(0,y0-26),1360 if s=='L' else 1450,y1+30)); T.append(('#%d p%d %s'%(i,p,s),c.resize((780,int(c.height*.6)))))
n=0
cols=[0,0]; items=[]
def flush():
    global n,cols,items
    if not items: return
    S=Image.new('L',(1580,max(cols)),255); D=ImageDraw.Draw(S)
    for x,y,l,c in items: S.paste(c,(x,y+14)); D.rectangle((x,y,x+200,y+13),fill=210); D.text((x,y-2),l,fill=0,font=F)
    S.save('pic/g%d.png'%n); n+=1; cols=[0,0]; items=[]
for l,c in T:
    k=0 if cols[0]+c.height+16<=1500 else 1
    if cols[k]+c.height+16>1500: flush(); k=0
    items.append((k*800,cols[k],l,c)); cols[k]+=c.height+16
flush(); print(n)
