"""zz.py OUT v:pdf:row:xa:xb ...  (x in the coordinates of the straightened staff) magnified"""
import sys; sys.path.insert(0,'/tmp/qc/bur'); from pr import *
I=[]
for a in sys.argv[2:]:
    v,p,n,xa,xb=map(int,a.split(':')); im=al50.page(v,p)[n]['img'][70:345,xa:xb]; im=cv2.resize(im,None,fx=2.2,fy=2.2,interpolation=cv2.INTER_CUBIC); im=cv2.cvtColor(im,cv2.COLOR_GRAY2BGR); cv2.putText(im,a,(4,24),0,.7,(0,0,220),2); I.append(cv2.copyMakeBorder(im,0,8,0,12,cv2.BORDER_CONSTANT,value=(200,160,0)))
R=[];cur=[];w=0
for i in I:
    if w+i.shape[1]>2300: R.append(np.hstack(cur)); cur=[];w=0
    cur.append(i); w+=i.shape[1]
R.append(np.hstack(cur)); W=max(r.shape[1] for r in R); im=np.vstack([np.hstack([r,np.full((r.shape[0],W-r.shape[1],3),255,np.uint8)]) for r in R]); cv2.imwrite(sys.argv[1],im); print(im.shape)
