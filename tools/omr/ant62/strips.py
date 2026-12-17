"""strips.py: every staff of both volumes, straightened, lines at fixed rows, 12 px to a space -> /tmp/r3/strips/tT_PPPP.npz (k -> uint8 array 80 x W), x offset and scale"""
import sys,os; sys.path.insert(0,'/tmp/omr36')
import numpy as np,b62,cv2
from multiprocessing import Pool
SP=12; TOP=26; HH=80     # the top line at row 26, the lowest at row 62
def strip(B,S):
    x0,x1=S['x0']-48,S['x1']+24; sc=S['sp']/SP; W=int((x1-x0)/sc); X=x0+(np.arange(W)+.5)*sc; Y=np.interp(X,S['xs'],S['ys'])
    mx=np.tile(X.astype(np.float32),(HH,1)); my=(Y[None,:]+(np.arange(HH)[:,None]-TOP)*sc).astype(np.float32)
    G=cv2.blur((B*255).astype(np.uint8),(3,3)); return cv2.remap(G,mx,my,cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderValue=0),x0,sc
def one(a):
    t,n=a; f='/tmp/r3/strips/t%d_%04d.npz'%(t,n)
    if os.path.exists(f): return
    B=b62.page(t,n); o={}; m=[]
    for k,S in enumerate(b62.segs(B)): z,x0,sc=strip(B,S); o['k%d'%k]=z; m.append((x0,sc))
    np.savez_compressed(f,m=np.array(m,float),**o)
    try: os.remove('%s/%d_%04d.npz'%(b62.D,t,n))
    except OSError: pass
if __name__=='__main__':
    os.makedirs('/tmp/r3/strips',exist_ok=True); J=[(1,n) for n in range(5,910)]+[(2,n) for n in range(1,884)]
    with Pool(2) as P: list(P.imap_unordered(one,J,chunksize=8))
