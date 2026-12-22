import sys; sys.path[:0]=['/tmp/qc/out/revlat','/tmp/qc/out/revrest']
from marg import *
known={34,36,35,38,41,44,54,57,62,65,72,76,80,82,92,94,107,111,112,118,120,126,138,154,159,162,168,187,190,192,207,226,237,239,241,258,270,274,282,293}
out=[]
for p in range(16,296):
    im=pic('m',p,(0,0,1,1),1100); a=np.array(im)<128; H,W=a.shape
    col=a[int(.13*H):int(.93*H)].mean(0); cs=np.convolve(col,np.ones(9)/9,'same')
    if np.percentile(cs,80)<.01: continue
    xs=np.where(cs>.35*np.percentile(cs,80))[0]; g=np.split(xs,np.where(np.diff(xs)>12)[0]+1); g=max(g,key=len); L,R=g[0],g[-1]
    for side,(x0,x1) in (('L',(int(.02*W),max(L-5,1))),('R',(min(R+5,W-2),int(.975*W)))):
        m=a[:,x0:x1]; rows=m.sum(1); ys=np.where(rows>1)[0]
        if not len(ys): continue
        for q in np.split(ys,np.where(np.diff(ys)>10)[0]+1):
            y0,y1=q[0],q[-1]; cc=np.where(m[y0:y1+1].sum(0)>0)[0]; w=cc[-1]-cc[0]
            if 21<=y1-y0<300 and w>=25 and .1*H<y0<.94*H and m[y0:y1+1].mean()<.45: out.append((p,side,int(y0),int(y1),int(w),L,R))
print(len(out)); print([o for o in out if o[0] not in known]); print(sorted(known-{o[0] for o in out}))
import pickle; pickle.dump(out,open('w_all.pkl','wb'))
