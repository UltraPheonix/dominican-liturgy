"""p28.py OUT W page[*]:y0:y1 ... : a printed page of the Graduale of 1928"""
import sys; sys.path.insert(0,'/tmp/qc/fl'); from al28 import *
W=int(sys.argv[2]); I=[]
for a in sys.argv[3:]:
    p,t,b=a.split(':'); i=img28(where(int(p.strip('*')),'*' in p)); i=i[int(float(t)*i.shape[0]):int(float(b)*i.shape[0])]; I+=[cv2.resize(i,(W,int(i.shape[0]*W/i.shape[1])),interpolation=cv2.INTER_AREA),np.full((8,W),128,np.uint8)]
cv2.imwrite(sys.argv[1],np.vstack(I)); print(sum(i.shape[0] for i in I))
