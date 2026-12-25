"""rd.py pdfpage L|R: reads the notes of one half page of the Benediction book (1909): for every staff the heads in order with their place on the staff
(letters d f h j = the lines from below; clef letter not applied), bars, flats seen as small open shapes. A second reading beside my own eyes."""
import pymupdf,sys,cv2,numpy as np
D=None
def half(n,s,dpi=180):
    global D
    D=D or pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/1909_Cantus_pro_Benedictionibus_SS_Sacramenti.pdf')
    p=D[n-1].get_pixmap(dpi=dpi,colorspace=pymupdf.csGRAY); i=np.frombuffer(p.samples,np.uint8).reshape(p.height,p.stride)[:,:p.width].copy(); b=(i<128).astype(np.uint8); w=b.shape[1]
    a,z=int(b.shape[0]*.15),int(b.shape[0]*.85); prof=np.convolve(b[a:z].sum(0),np.ones(30),'same'); lo,hi=int(w*.40),int(w*.62); m=lo+int(np.argmin(prof[lo:hi]))
    return b[:,:m] if s=='L' else b[:,m:]
def staves(b):
    """rows of long horizontal runs -> staves of four lines: list of four functions y(x)"""
    h,w=b.shape; k=cv2.getStructuringElement(cv2.MORPH_RECT,(40,1)); ln=cv2.morphologyEx(b,cv2.MORPH_OPEN,k)
    # in many strips over the page find the lines (one strip can miss a staff where the scan is broken), follow them to both sides
    best=[]
    for x0 in [int(w*q/100) for q in (45,55,35,65,50,40,60,30,70,75,25)]:
        pr=ln[:,x0-30:x0+30].sum(1); ys=[]; y=0
        while y<h:
            if pr[y]>25:
                q=y
                while q<h and pr[q]>12: q+=1
                ys.append((y+q-1)/2); y=q
            y+=1
        i=0
        while i+3<len(ys):
            d=np.diff(ys[i:i+4])
            if d.min()>18 and d.max()<60 and d.max()-d.min()<6:
                if not any(abs(np.mean(ys[i:i+4])-np.mean(g))<60 for _,g in best): best.append((x0,ys[i:i+4]))
                i+=4
            else: i+=1
    best.sort(key=lambda q:np.mean(q[1]))
    out=[]
    for x0,g in best:
        tr={x0:np.array(g)}
        for st in (-1,1):
            cur=np.array(g,float); x=x0
            miss=0
            while 20<x+st*20<w-20 and miss<12:
                x+=st*20; new=cur.copy(); hit=0
                for j in range(4):
                    y=cur[j]; seg=ln[int(y)-7:int(y)+8,max(0,x-12):x+12].sum(1)
                    if seg.max()>10: new[j]=int(y)-7+np.average(np.arange(15),weights=seg+1e-6); hit+=1
                if hit>=2:
                    sh=np.median([new[j]-cur[j] for j in range(4) if new[j]!=cur[j]] or [0]); new=np.array([new[j] if new[j]!=cur[j] and abs(new[j]-cur[j]-sh)<2.5 else cur[j]+sh for j in range(4)]); miss=0; cur=new; tr[x]=cur.copy()
                else: miss+=1
        xs=np.array(sorted(tr)); Y=np.array([tr[x] for x in xs]); out.append((xs,Y))
    return out
def read(b,st):
    xs,Y=st; sp=np.median(np.diff(Y,axis=1)); w=b.shape[1]; X=np.arange(int(xs[0])-10,int(xs[-1])+10); L=np.array([np.interp(X,xs,Y[:,j]) for j in range(4)])
    top=int(L[0].min()-2.6*sp); bot=int(L[3].max()+2.4*sp); c=b[max(0,top):bot,X[0]:X[-1]+1].copy(); y0=max(0,top)
    # take the lines out where only a line stands
    t=5
    for i in range(c.shape[1]):
        for j in range(4):
            y=int(round(L[j][i]-y0)); a=y
            seg=c[max(0,y-9):y+10,i]; 
            if seg.sum()==0: continue
            r=np.flatnonzero(np.diff(np.concatenate([[0],seg,[0]])))
            for p,q in zip(r[::2],r[1::2]):
                if q-p<=t+2 and abs((p+q)/2-9)<6: c[max(0,y-9)+p:max(0,y-9)+q,i]=0
    hs=int(round(sp*.36)); k=np.ones((hs,hs),np.uint8); o=cv2.morphologyEx(c,cv2.MORPH_OPEN,k)
    n,lab,sta,cen=cv2.connectedComponentsWithStats(o,8); H=[]
    for i in range(1,n):
        x,y,ww,hh,ar=sta[i]
        if ar<hs*hs: continue
        cx,cy=cen[i]; ps=[3-(np.interp(cx,np.arange(c.shape[1]),L[0])-0)]  # placeholder
        ly=np.array([L[j][int(cx)]-y0 for j in range(4)]); pos=2*(ly[3]-cy)/sp if cy>ly[3] else np.interp(-cy,-ly[::-1],[0,2,4,6]) if cy>=ly[0] else 6+2*(ly[0]-cy)/sp
        H.append((int(cx)+X[0],round(float(pos),2),ww/sp,hh/sp,ar/sp/sp,int(cy)+y0))
    # the smaller diamonds (and what is left of the flats): a finer opening away from the heads found
    o2=cv2.morphologyEx(c,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(round(sp*.27))|1,int(round(sp*.27))|1))); n,lab,sta,cen=cv2.connectedComponentsWithStats(o2,8)
    for i in range(1,n):
        x,y,ww,hh,ar=sta[i]; cx,cy=cen[i]
        if ar<(sp*.25)**2 or any(abs(cx+X[0]-q[0])<.36*sp and abs(cy+y0-q[5])<.36*sp for q in H) or o[lab==i].any(): continue
        ly=np.array([L[j][int(cx)]-y0 for j in range(4)]); pos=2*(ly[3]-cy)/sp if cy>ly[3] else np.interp(-cy,-ly[::-1],[0,2,4,6]) if cy>=ly[0] else 6+2*(ly[0]-cy)/sp
        H.append((int(cx)+X[0],round(float(pos),2),-1,hh/sp,ar/sp/sp,int(cy)+y0))
    # bars: thin tall runs
    v=cv2.morphologyEx(b[max(0,top):bot,X[0]:X[-1]+1],cv2.MORPH_OPEN,np.ones((int(sp*1.6),1),np.uint8)); n,lab,sta,cen=cv2.connectedComponentsWithStats(v,8); B=[]
    for i in range(1,n):
        x,y,ww,hh,ar=sta[i]; lx=np.array([L[j][min(int(cen[i][0]),L.shape[1]-1)]-y0 for j in range(4)]); B.append((int(cen[i][0])+X[0],round((lx[3]-y)/sp*2,1),round((lx[3]-(y+hh))/sp*2,1),ww))
    return sorted(H),sorted(B),sp
NM='abcdefghijklm'
def show(n,s):
    b=half(n,s)
    for r,st in enumerate(staves(b)):
        H,B,sp=read(b,st); it=[(x,'note',p,w,h,a) for x,p,w,h,a,_ in H]+[(x,'bar',t,bo,ww) for x,t,bo,ww in B]
        out=[]
        for q in sorted(it):
            if q[1]=='note':
                x,_,p,w,h,a=q
                if w<0: out.append(NM[max(0,min(12,int(round(p))+3))].upper())
                elif h>1.15 or w>1.0: out.append('<%s w%.1f h%.1f>'%(NM[max(0,min(12,int(round(p))+3))],w,h))
                else: out.append(NM[max(0,min(12,int(round(p))+3))]+('?' if abs(p-round(p))>.33 else ''))
            else: out.append('|%g,%g|'%(q[2],q[3]))
        print('row',r,'y',int(st[1][0][0]),'sp %.1f'%sp,' '.join(out))
if __name__=='__main__': show(int(sys.argv[1]),sys.argv[2])
