from flags import *
import numpy as np
from scipy import ndimage
out=[]
# position of entries: map line (n,s,y)->entry via date lines in vision
order=[]
for n in range(17,186):
    im=np.asarray(page(n))<128
    H,W=im.shape; s=8
    b=im[:H//s*s,:W//s*s].reshape(H//s,s,W//s,s).mean((1,3))>0.9
    b=ndimage.binary_opening(b,np.ones((3,6)))
    lab,m=ndimage.label(b)
    for sl in ndimage.find_objects(lab):
        y0,y1,x0,x1=sl[0].start*s,sl[0].stop*s,sl[1].start*s,sl[1].stop*s
        if x1-x0<90 or y1-y0>400 or y1-y0<16: continue
        side='L' if (x0+x1)/2<W/2 else 'R'; out.append((n,side,y0,y1,x0,x1))
json.dump(out,open('blots.json','w')); print(len(out))
