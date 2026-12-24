import sys; sys.path.insert(0,'/tmp/qc/abl'); import t27; from t27 import *; from al50 import page
# z.py OUT scale p:row[:x0:x1] ...
R=[]
for a in sys.argv[3:]:
    q=a.split(':'); s=page(1,int(q[0]))[int(q[1])]; im=s['img']; x0=int(q[2]) if len(q)>2 else 0; x1=int(q[3]) if len(q)>3 else im.shape[1]
    c=cv2.cvtColor(im[60:335,x0:x1],cv2.COLOR_GRAY2BGR); cv2.putText(c,a,(3,14),cv2.FONT_HERSHEY_SIMPLEX,.5,(0,0,220),1); R.append(c)
w=max(c.shape[1] for c in R); R=[np.hstack([c,np.full((c.shape[0],w-c.shape[1],3),255,np.uint8)]) for c in R]
f=float(sys.argv[2]); cv2.imwrite(sys.argv[1],cv2.resize(np.vstack(R),None,fx=f,fy=f,interpolation=cv2.INTER_AREA))
