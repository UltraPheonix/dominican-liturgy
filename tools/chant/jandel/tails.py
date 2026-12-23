"""tails.py: the tails of the notes of the Antiphonary of 1862, read on the straightened staff (24 px to a space).
tail of a head: 'r' = right side, 'l' = left side; down or up; length in spaces"""
import sys; sys.path[:0]=['/tmp/wt-push2/tools/omr/ant62','/tmp/qc/r','/tmp/omr36']
import numpy as np,cv2,b62,json
from rd62 import lines
SP=24; TOP=72; HH=216      # top line row 72, lowest row 144
_c={}
def strips(t,n):
    if (t,n) not in _c:
        B=b62.page(t,n); o=[]
        for S in b62.segs(B):
            x0,x1=S['x0']-48,S['x1']+24; sc=S['sp']/SP; W=int((x1-x0)/sc); X=x0+(np.arange(W)+.5)*sc; Y=np.interp(X,S['xs'],S['ys'])
            mx=np.tile(X.astype(np.float32),(HH,1)); my=(Y[None,:]+(np.arange(HH)[:,None]-TOP)*sc).astype(np.float32)
            o.append((cv2.remap((B*255).astype(np.uint8),mx,my,cv2.INTER_LINEAR,borderValue=0),x0,sc,float(np.mean(S['ys']))))
        _c[(t,n)]=o
    return _c[(t,n)]
def strip_of(t,n,L):
    s=strips(t,n); return min(s,key=lambda a:abs(a[3]-L['y'])*1+abs(a[1]+48-L['x0'])*.3)
def run(G,cs,r0,d,thr=70,cov=.6):
    """the tail that starts at row r0: its length, where enough of its rows are dark (the staff lines do not count)"""
    best=(0,None)
    for c in cs:
        if c<2 or c>=G.shape[1]-2: continue
        col=G[:,c-1:c+2].max(axis=1)>thr; n=dk=0; l=0; r=r0; miss=0
        while 52<=r<=166 and abs(r-r0)<54:
            if not lined(G)[r] and not ISL[r]:
                n+=1; dk+=col[r]; miss=0 if col[r] else miss+1
                if col[r] and dk>=cov*n and dk>=5: l=abs(r-r0)
                if miss>9: break
            r+=d
        if l>best[0]: best=(l,c)
    return best
def seat(G,a,b,y,k):
    """the note's own place on the picture, near the place the reading gives"""
    if k=='d' or not 15<y<200: return (a,b,y)
    w=int(round(b-a)); best=None
    for s in range(-9,10):
        x=int(round(a))+s
        if x<4 or x+w+4>=G.shape[1]: continue
        B=G[y-8:y+9,x+1:x+w-1].mean(); o=(np.minimum(G[y-8:y+9,x-3:x],255).mean()+G[y-8:y+9,x+w:x+w+3].mean())/2; v=B-.6*o-abs(s)*1.5
        if best is None or v>best[0]: best=(v,x)
    return (best[1],best[1]+w,y) if best else (a,b,y)
ISL=np.array([min(abs(r-x) for x in (72,96,120,144))<=2 for r in range(HH)])
_l={}
def lined(G):
    """the rows of the staff lines on this strip (thick where the print is heavy)"""
    k=id(G)
    if k not in _l:
        if len(_l)>50: _l.clear()
        m=(G[:,40:-20]>90).mean(axis=1); v=ISL.copy()
        for x in (72,96,120,144):
            for r in range(x-6,x+7): v[r]=v[r] or m[r]>.3
        _l[k]=(G,v)
    return _l[k][1]
def edge(G,cs,y,d,n=20):
    """how dark the place of a tail is (0 to 1), from the note's edge on; the staff lines do not count"""
    isl=lined(G); rows=[r for r in (y+d*(12+q) for q in range(n+4)) if 50<=r<=170 and not isl[r]][:n-2]; best=(0,None)
    if len(rows)<6: return best
    for c in cs:
        if 2<=c<G.shape[1]-2: best=max(best,(float((G[rows,c-1:c+2].max(axis=1)>40).mean())*(1 if (G[rows[:7],c-1:c+2].max(axis=1)>40).sum()>=2 else 0),c),key=lambda a:a[0])
    return best
def tails(t,n,k):
    """[(length in spaces, side, direction, column, doubtful, darkness) or None] for each note"""
    L=lines(str(t),n)[k]; G,x0,sc,_=strip_of(t,n,L); H=L['H']; out=[]
    P=[seat(G,(h['x']-x0)/sc,(h['x1']-x0)/sc,144-h['r']*12,h['k']) for h in H]
    bars=[(b[0]-x0)/sc for b in L['bars']]+[(f[0]-x0)/sc+z for f in L['flats'] for z in (-8,8)]+[(f[0]-x0)/sc+z for f in L['nat'] for z in (-7,0,7)]
    for i,(h,(a,b,y)) in enumerate(zip(H,P)):
        if h['k']=='d': out.append(None); continue
        R=[]
        for side,cs in (('r',range(int(b)-4,int(b)+3)),('l',range(int(a)-2,int(a)+5))):
            cs=[c for c in cs if not any(abs(c-x)<6 for x in bars)]; nb=i+1 if side=='r' else i-1; ny=None
            if 0<=nb<len(H) and (H[nb]['k']!='d' or side=='l') and (P[nb][0]-b if side=='r' else a-P[nb][1])<5: ny=P[nb][2]
            for d in (1,-1):
                l,c=run(G,cs,y+d*12,d)
                if ny is not None and (ny-y)*d>0:                                      # the neighbour stands there: only a stroke that goes well past it
                    pass                              # (a stroke between the two belongs to the higher of them for a tail down, to the lower for a tail up)
                    continue
                e,c2=edge(G,cs,y,d)
                if d>0 and y>=132 and e<.62: e=min(e,.2)               # under a low note stand the letters
                if e>=.12: R.append((e,max(l,18)/SP,side,'d' if d>0 else 'u',c2,e<.42))
        m=max(R) if R else None; out.append((m[1],m[2],m[3],m[4],m[5],round(m[0],2)) if m and (m[0]>=.28) else None)
        if m and m[0]<.28: out[-1]=None; weak.append((i,round(m[0],2),m[2],m[3],m[4]))
    for i in range(len(out)-1):                       # one stroke between two notes: it is drawn once, from the higher of them
        u,v=out[i],out[i+1]
        if u and v and u[1]=='r' and v[1]=='l' and u[2]==v[2] and abs(u[3]-v[3])<7: out[i if P[i][2]>P[i+1][2] else i+1]=None
    return G,P,out,L
weak=[]
def doubts(G,P,T,L,x0,sc):
    """what the reading does not explain: upright strokes that belong to no tail, bar, flat or joining stroke; and tails that are faint or short"""
    D=[]; bars=[(b[0]-x0)/sc for b in L['bars']]; fl=[(f[0]-x0)/sc for f in L['flats']]+[(f[0]-x0)/sc for f in L['nat']]
    K=(G>90).astype(np.uint8); 
    for a,b,y in P: K[max(0,int(y)-13):int(y)+14,max(0,int(a)-6):int(b)+3]=0
    for r in (72,96,120,144): K[r-3:r+4]=0
    for c in range(40,K.shape[1]-6):
        for d in (1,-1):
            pass
    V=cv2.morphologyEx(K,cv2.MORPH_CLOSE,np.ones((9,1),np.uint8)); n,lab,st,ce=cv2.connectedComponentsWithStats(V[52:167],connectivity=8)
    for q in range(1,n):
        x,yy,w,h,ar=st[q]; yy+=52
        if h<10 or w>7 or x<34: continue
        if any(abs(x+w/2-z)<7 for z in bars) or any(-10<x+w/2-z<14 for z in fl): continue
        if any(t and abs(t[3]-(x+w/2))<6 for t in T): continue
        near=[i for i,(a,b,y) in enumerate(P) if a-6<x+w/2<b+6]
        if near and len(near)>1 and min(P[i][2] for i in near)-6<yy and yy+h<max(P[i][2] for i in near)+8: continue      # the stroke that joins two notes
        if not near: continue
        D.append((int(x+w/2),int(yy+h/2),'?',near[0]))
    for i,t in enumerate(T):
        if t and t[4]: D.append((int(t[3]),int(P[i][2]+(12+t[0]*12)*(1 if t[2]=='d' else -1)),'t',i))
    return D
if __name__=='__main__':
    t,n=int(sys.argv[2]),int(sys.argv[3]); ks=[int(x) for x in sys.argv[4].split(',')]; O=[]
    for k in ks:
        G,P,T,L=tails(t,n,k); V=cv2.cvtColor(255-G,cv2.COLOR_GRAY2BGR)
        for (a,b,y),q,h in zip(P,T,L['H']):
            if q: cv2.line(V,(q[3],y+(11 if q[2]=='d' else -11)),(q[3],int(y+(11+q[0]*24)*(1 if q[2]=='d' else -1))),(0,0,255),2); cv2.putText(V,q[1],(int(a),205),0,.5,(0,0,200),1)
            elif h['k']=='d': cv2.circle(V,(int((a+b)/2),y),5,(0,160,0),-1)
        O.append(V)
    W=max(v.shape[1] for v in O); O=[cv2.copyMakeBorder(v,0,6,0,W-v.shape[1],cv2.BORDER_CONSTANT,value=(180,180,180)) for v in O]; cv2.imwrite(sys.argv[1],np.vstack(O)); print(np.vstack(O).shape)
