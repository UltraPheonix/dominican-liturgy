import sys; sys.path.insert(0,'/tmp/omr36')
from train import *
R,G=rows(); cur=None; A=[];W=[];K=[];PP=[];BB=[]
for k,r in sorted(G.items()):
    f='/tmp/r3/strips/t%d_%04d.npz'%k[:2]
    if not os.path.exists(f): continue
    if f!=cur: cur=f; z=np.load(f); m=z['m']
    if k[2]>=len(m): continue
    a=z['k%d'%k[2]]; x0,sc=m[k[2]]; P,B=target(r,x0,sc,a.shape[1]); i=len(W); A.append(a); W.append(a.shape[1]); K.append(k); PP+=[(i,)+tuple(p) for p in P]; BB+=[(i,)+tuple(b) for b in B]
off=np.concatenate([[0],np.cumsum(W)]); X=np.concatenate(A,1); X=(X//16).astype(np.uint8)
X=X[:, :X.shape[1]//2*2]; X=(X[:,::2]<<4|X[:,1::2])          # four bits a point
np.savez_compressed('/mnt/user-data/outputs/lap62/chant_data.npz',x=X,off=off,key=np.array(K),p=np.array(PP,np.float32),b=np.array(BB,np.float32)); print(len(W),X.shape,os.path.getsize('/mnt/user-data/outputs/lap62/chant_data.npz')/1e6)
