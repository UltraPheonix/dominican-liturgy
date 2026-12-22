from known import *
import numpy as np
from scipy import ndimage
res=[];items=[]
for k in sorted(T):
    p=T[k]['paras'][0]; c=' '.join(p.split()[1:7])
    r=loc(k,c); 
    if not r: res.append((k,'noloc')); continue
    n,s,_,y,a,b,t=r; L=[v for v in vis(n,s) if len(v[3])>40]; x0=sorted(v[1] for v in L)[len(L)//6]
    im=np.asarray(page(n).crop((int(x0-40),int(y-45),int(x0+130),int(y+95))))<128
    lab,m=ndimage.label(im); ok=False
    for sl in ndimage.find_objects(lab):
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        if h>=60 and 10<w<130 and w<h*2.2: ok=True
    if not ok: res.append((k,'%d%s'%(n,s),p[:50],t[:40])); items.append((k,n,x0-60,y-110,x0+700,y+50,0.62))
print(len(res)); 
for r in res: print(*r)
json.dump(items,open('dcitems.json','w'))
sheet(items,'dci.png',1500,cols=3)
