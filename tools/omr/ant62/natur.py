import numpy as np,glob,cv2,json,sys
from PIL import Image
z=np.load('/tmp/r3/strips/t1_0149.npz'); T=z['k1'][20:48,434:452].astype(np.float32)
Image.fromarray(255-z['k1'][:,420:470]).resize((500,800)).save('/tmp/omr36/h.png')
out=[]
for f in sorted(glob.glob('/tmp/r3/strips/*.npz')):
    z=np.load(f); k=f.split('/')[-1][1:-4]
    for i in range(len(z['m'])):
        a=z['k%d'%i].astype(np.float32)
        for dy in (-12,-6,0,6,12):
            pass
        R=cv2.matchTemplate(a,T,cv2.TM_CCOEFF_NORMED)
        while True:
            _,v,_,(x,y)=cv2.minMaxLoc(R)
            if v<.62: break
            out.append((round(float(v),2),k,i,int(x+9),int(y+14))); R[max(0,y-10):y+10,max(0,x-12):x+12]=-1
json.dump(out,open('/tmp/r3/nat.json','w')); out.sort(reverse=True); print(len(out)); print(out[:8]); import collections; print(sorted(collections.Counter(int(o[0]*20)/20 for o in out).items())); print(collections.Counter(o[4] for o in out if o[0]>.75).most_common(12))
