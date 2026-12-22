import sys; sys.path[:0]=['/tmp/qc/out/revlat','/tmp/qc/out/revrest']
from marg import *
G={8:34,9:36,10:38,11:41,12:44,13:54,14:57,15:62,16:65,17:72,18:76,19:80,20:82,21:92,22:94,23:107,24:(111,112),25:118,26:120,27:126,28:138,29:154,30:159,31:162,32:162,33:168,34:187,35:190,36:192,37:207,38:226,39:237,40:240,41:242,42:258,43:270,44:274,45:282,46:293}
R=[]
for i,ps in G.items():
    for p in (ps if isinstance(ps,tuple) else (ps,)):
        im=pic('m',p,(0,0,1,1),1500); a=np.array(im)<128; H,W=a.shape
        # text block: columns with much ink
        col=a[int(.13*H):int(.93*H)].mean(0); cs=np.convolve(col,np.ones(9)/9,'same'); xs=np.where(cs>.35*np.percentile(cs,80))[0]
        # longest run
        g=np.split(xs,np.where(np.diff(xs)>14)[0]+1); g=max(g,key=len); L,Rr=g[0],g[-1]
        odd=True
        cl=[]
        for side,(x0,x1) in (('L',(int(.01*W),max(L-6,1))),('R',(min(Rr+6,W-2),int(.985*W)))):
            m=a[:,x0:x1]; rows=m.sum(1); ys=np.where(rows>1)[0]
            if not len(ys): continue
            for g in np.split(ys,np.where(np.diff(ys)>16)[0]+1):
                if len(g)<9: continue
                y0,y1=g[0],g[-1]; cc=np.where(m[y0:y1+1].sum(0)>0)[0]; w=cc[-1]-cc[0]
                if y1-y0>28 or w>95:
                    if y1-y0<400 and .1*H<y0<.95*H: cl.append((side,y0,y1,w))
        R.append((i,p,L,Rr,W,H,cl,im))
        print(i,p,L,Rr,[(s,int(y0),int(y1),int(w)) for s,y0,y1,w in cl])
import pickle; pickle.dump([(r[:-1]) for r in R],open('w_marg.pkl','wb'))
