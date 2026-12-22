# thin strokes the reader of heads does not see: PAGE...
import sys; av=sys.argv[1:]; sys.argv=['x']
exec(open('ov.py').read().rsplit('run(sys.argv',1)[0])
from scipy import ndimage as ndi
for a in av:
    p=int(a); g=page(p)
    for si,L in enumerate(staves(g)):
        s=(L[3]-L[0])/3; hs,_=H.heads(g.astype(float),L)
        bars=[x for x,k,w,v in hs if isinstance(k,str)]; hx=[(x,k) for x,k,w,v in hs if not isinstance(k,str)]
        y0=int(L[0]-10); B=g[y0:int(L[3]+10)]<190
        found=[]
        for gap in (0,1,2):
            a0=int(L[gap]-y0+7); a1=int(L[gap+1]-y0-6); sub=B[a0:a1]
            # slanted by a pixel or two: smear 3 px
            sm=ndi.maximum_filter1d(sub.astype(np.uint8),3,axis=1); fr=sm.mean(0)
            col=fr>.72
            lb,n=ndi.label(col)
            for sl in ndi.find_objects(lb):
                x0,x1=sl[0].start,sl[0].stop
                if x1-x0>s*.35: continue
                x=(x0+x1)/2
                xi=int(x); up=B[max(0,a0-int(s*.75)):max(0,a0-12),max(0,xi-4):xi+5]; dn=B[a1+12:a1+int(s*.75),max(0,xi-4):xi+5]
                if (up.size and up.any(1).mean()>.3) or (dn.size and dn.any(1).mean()>.3): continue
                W=B[max(0,a0-8):a1+8,max(0,xi-int(s*.7)):xi+int(s*.7)]
                if W[:, :int(s*.7)-7].mean()>.27 or W[:, int(s*.7)+7:].mean()>.27: continue
                if any(abs(x-b)<s*.5 for b in bars): continue
                # not a stem: no dark blob within .5 s on either side in the gap or in the space above/below
                l=B[max(0,a0-int(s*.5)):a1+int(s*.5),int(max(0,x-s*.6)):int(x-6)]; r=B[max(0,a0-int(s*.5)):a1+int(s*.5),int(x+7):int(x+s*.6)]
                f=lambda q: (ndi.binary_opening(q,np.ones((int(s*.25),int(s*.25)))).any() if q.size else True)
                if f(l) or f(r): continue
                found.append((int(x)//2,{0:'6',1:'4',2:'2'}[gap]))
        m=sum((g[int(y)-4:int(y)+5]<128).any(0).astype(int) for y in L)>=3; kk=np.where(np.convolve(m,np.ones(60),'same')>45)[0]; found=[f for f in found if kk[0]/2+25<f[0]<kk[-1]/2-14]
        if found: print('%d:%d'%(p,si),found)
