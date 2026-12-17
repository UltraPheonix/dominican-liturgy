"""b62.py: a page of the Antiphonarium O.P. 1862 -> rows: staff, clef, heads (x0,x1,pitch row,square/lozenge), bars, flats, custos, letters of the words under it"""
import sys,os,re,json,subprocess,numpy as np,pymupdf
from PIL import Image
from scipy import ndimage as nd
from scipy.signal import fftconvolve as fc
from staff import yl
PDF={1:'/mnt/user-data/uploads/overnight/wip/ven/antiphonarium-1862-jandel-t1.pdf',2:'/mnt/user-data/uploads/overnight/wip/ven/antiphonarium-1862-jandel-t2.pdf'}
D='/tmp/omr36/b62'; os.makedirs(D,exist_ok=True)
def page(t,n,dpi=250):
    f='%s/%d_%04d.npz'%(D,t,n)
    if os.path.exists(f): return np.unpackbits(np.load(f)['a'],axis=1).astype(bool)
    pm=pymupdf.open(PDF[t])[n-1].get_pixmap(dpi=dpi,colorspace=pymupdf.csGRAY); im=Image.frombytes('L',(pm.width,pm.height),pm.samples); im=im.crop((0,0,im.width//8*8,im.height))
    def score(a):
        r=(np.array(im.resize((im.width//3,im.height//3)).rotate(a,fillcolor=255))<128).sum(1).astype(float); return ((r[1:]-r[:-1])**2).sum()
    A=max(np.arange(-1.6,1.61,.1),key=score); B=np.array(im.rotate(A,fillcolor=255,resample=Image.BICUBIC))<128
    np.savez_compressed(f,a=np.packbits(B,axis=1)); return B
def segs(B):
    """staff pieces: four parallel lines; each a list of y per x-window. A row may hold two pieces (a gap between them)."""
    h,w=B.shape; sp=None; L=nd.binary_opening(B,np.ones((1,24))).astype(np.float32); st=24; xs=np.arange(st//2,w,st); H=np.zeros((len(xs),h),np.float32)
    for i,x in enumerate(xs): H[i]=L[:,max(0,x-24):x+24].mean(1)
    H=nd.maximum_filter1d(H,3,axis=1); best=np.zeros_like(H); bs=np.zeros_like(H)
    for q in np.arange(29.6,33.01,.4):
        R=np.zeros_like(H); n=np.zeros_like(H)
        for k in range(4):
            d=int(round(k*q)); R[:,:h-d]+=H[:,d:]; n[:,:h-d]+=H[:,d:]>.45
        R=np.where(n>=3,R+(n==4)*.5,0)
        m=R>best; best[m]=R[m]; bs[m]=q
    out=[]; best=best.copy()
    while len(out)<40:
        i,y=np.unravel_index(best.argmax(),best.shape)
        if best[i,y]<3.2: break
        P={i:y}
        for dr in (1,-1):
            y0=y; miss=0; j=i+dr
            while 0<=j<len(xs) and miss<3:
                a=max(0,y0-4); c=best[j,a:y0+5]
                if c.size and c.max()>1.9: y0=a+int((c-abs(np.arange(a,a+len(c))-y0)*.05).argmax()); P[j]=y0; miss=0
                else: miss+=1
                j+=dr
        ks=sorted(P); q=float(np.median([bs[k,P[k]] for k in ks]))
        for k in range(max(0,ks[0]-1),min(len(xs),ks[-1]+2)): y_=int(np.interp(k,ks,[P[z] for z in ks])); best[k,max(0,y_-int(q*3.6)):y_+int(q*3.6)]=0
        if len(ks)*st>110: out.append({'xs':[int(xs[k]) for k in ks],'ys':[int(P[k]) for k in ks],'sp':q,'x0':int(xs[ks[0]])-st//2,'x1':int(xs[ks[-1]])+st//2})
    return sorted(out,key=lambda S:(round(np.mean(S['ys'])/60),S['x0']))
def unline(B,S):
    """the strip of a staff with its lines taken out"""
    sp=S['sp']; a=max(0,int(min(S['ys'])-2.6*sp)); b=int(max(S['ys'])+5.4*sp); x0=max(0,S['x0']-40); x1=min(B.shape[1],S['x1']+40); C=B[a:b,x0:x1].copy(); h,w=C.shape
    for k in range(4):
        Y=np.interp(np.arange(x0,x1),S['xs'],S['ys'])+k*sp-a
        for x in range(w):
            y0=int(round(Y[x]))
            for yy in (y0,y0-1,y0+1,y0-2,y0+2,y0-3,y0+3,y0-4,y0+4):
                if 0<=yy<h and C[yy,x]: break
            else: continue
            t=yy
            while t>0 and C[t-1,x]: t-=1
            u=yy
            while u<h-1 and C[u+1,x]: u+=1
            if u-t+1<=8: C[t:u+1,x]=False
    return C,a,x0
def notes(B,S):
    sp=S['sp']; C,a,xo=unline(B,S); h,w=C.shape; yb=lambda x:np.interp(x+xo,S['xs'],S['ys'])+3*sp-a
    C2=nd.binary_closing(np.pad(C,3),np.ones((3,3)))[3:-3,3:-3]
    O=nd.binary_opening(C2,np.ones((11,11))); lab,n=nd.label(O); big,_=nd.label(C2,np.ones((3,3))); bo=nd.find_objects(big); H=[]
    for i,sl in enumerate(nd.find_objects(lab),1):
        y0,y1,x0,x1=sl[0].start,sl[0].stop,sl[1].start,sl[1].stop; xc=(x0+x1)/2; p=(yb(xc)-(y0+y1)/2)/(sp/2)
        if not -2.7<p<8.9: continue
        m=lab[sl]==i; H.append([x0,x1,y0,y1,int(m.sum()),m])
    G=[]
    for x0,x1,y0,y1,ar,m in H:
        W,Hh=x1-x0,y1-y0
        # runs of heads grown together: cut into columns of one head's width, each with its own height
        n=max(1,int(round(W/24.5)))
        for q in range(n):
            u=int(W*q/n); v=int(W*(q+1)/n); M=m[:,u:v]; r=np.where(M.any(1))[0]
            if not len(r): continue
            c=M.sum(1); ya,yb_=r[0],r[-1]+1
            # the rows that are black for most of the column
            f=np.where(c>=.55*max(1,c.max()))[0]; 
            if len(f): ya,yb_=f[0],f[-1]+1
            G.append({'x':x0+u,'x1':x0+v,'y':y0+(ya+yb_)/2,'h':yb_-ya,'w':v-u,'fill':float(M[ya:yb_].mean()) if yb_>ya else 0})
    G.sort(key=lambda g:g['x'])
    for g in G:
        xc=(g['x']+g['x1'])/2; g['p']=(yb(xc)-g['y'])/(sp/2); g['r']=int(round(g['p'])); g['e']=round(abs(g['p']-g['r']),2)
    return G,C2,a,xo
TF=None
def flats(C,S,a,xo):
    """the flats, by their shape (tome I, pdf p. 164, sixth staff)"""
    global TF
    if TF is None:
        f=D+'/tf.npy'
        if os.path.exists(f): TF=np.load(f)
        else: return []
    G=nd.gaussian_filter(C.astype(float),1.2); t=nd.gaussian_filter(TF.astype(float),1.2); t=t-t.mean(); n=np.sqrt((t**2).sum()); one=np.ones_like(t)
    num=fc(G,t[::-1,::-1],'same'); m=fc(G,one,'same')/t.size; v=fc(G*G,one,'same')-t.size*m*m; R=num/(n*np.sqrt(np.maximum(v,1e-2))); out=[]
    while len(out)<8:
        y,x=np.unravel_index(R.argmax(),R.shape)
        if R[y,x]<.77: break
        out.append([int(x),int(y),round(float(R[y,x]),2)]); R[max(0,y-40):y+40,max(0,x-22):x+22]=0
    return out
def row(B,S):
    G,C,a,xo=notes(B,S); sp=S['sp']; h,w=C.shape; yb=lambda x:np.interp(x+xo,S['xs'],S['ys'])+3*sp-a
    ALL=list(G)
    G=[g for g in G if S['x0']-12<=g['x']+xo and g['x1']+xo<=S['x1']+14 and g['h']>=12 and -2<=g['r']<=8]
    FL=flats(C,S,a,xo); F=[]
    for x,y,v in FL: F.append([x+xo,round(float((yb(x)-(y+OFF))/(sp/2)),2),v])
    G=[g for g in G if not any(abs((g['x']+g['x1'])/2+xo-f[0])<16 and g['w']<21 for f in F)]
    # the clef: two slanted blocks one above the other at the left end (a third before them: the F clef)
    clef=None; L=[g for g in ALL if S['x0']-50<g['x']+xo<S['x0']+75 and g['h']>=10]
    for p in L:
        for q in L:
            if p is not q and 1.5<p['p']-q['p']<2.6 and abs(p['x']-q['x'])<8 and clef is None: clef=['c',round(float((p['p']+q['p'])/4+1),2),int(p['x']+xo)]
    if clef is None:
        for p in L:
            if p['h']>=42 and p['w']<30: clef=['c',round(float(p['p']/2+1),2),int(p['x']+xo)]; break
    if clef is None:                                                         # one block alone (the other broken): which one, the custos must say
        for p in L:
            if p['x']+xo<S['x0']+22 and p['w']<24 and p['h']>=12: clef=['?',round(float(p['p']/2+1),2),int(p['x']+xo)]; break
    if clef and clef[0]=='c' and any(abs(z['p']-(clef[1]-1)*2)<.8 and clef[2]-48<z['x']+xo<clef[2]-5 for z in L): clef[0]='f'
    if clef: G=[g for g in G if g['x']+xo>clef[2]+20]
    cu=None
    G.sort(key=lambda g:(g['x'],))
    if G and G[-1]['x1']+xo>S['x1']-22 and G[-1]['w']<=21: cu=G.pop()
    out=[]
    for g in G:
        if g['w']<16: continue
        x0,x1,y=int(g['x']),int(g['x1']),int(g['y']); m=(x0+x1)//2; q=C[max(0,y-11):y+12,max(0,m-11):m+12]; cr=[q[:5,:5],q[:5,-5:],q[-5:,:5],q[-5:,-5:]]; z=sum(float(c.mean())<.4 for c in cr if c.size)
        out.append({'x':x0+xo,'x1':x1+xo,'r':g['r'],'e':g['e'],'k':'d' if z>=3 else 's','w':int(g['w']),'h':int(g['h'])})
    # bars
    V=nd.binary_opening(C,np.ones((int(sp*1.15),1))); lb,m=nd.label(V); bars=[]
    for sl in nd.find_objects(lb):
        x0,x1,y0,y1=sl[1].start,sl[1].stop,sl[0].start,sl[0].stop; xc=(x0+x1)/2; t=yb(xc)-3*sp; u=yb(xc)
        if x1-x0>9 or y0>u-8 or y1<t+8 or any(g['x']-7<=xc+xo<=g['x1']+7 for g in out): continue
        if cu and xc>cu['x']-7: continue
        bars.append([int(x0)+xo,round((y1-y0)/sp,2),round((y0-t)/sp,2)])
    M=[]
    for b in sorted(bars):
        if M and b[0]-M[-1][0]<=5: M[-1][1]=round(M[-1][1]+b[1],2)
        else: M.append(b)
    M=[b for b in M if b[0]>S['x0']+12]
    return {'clef':clef,'H':out,'bars':M,'flats':F,'custos':None if cu is None else [cu['r'],cu['e']],'x0':S['x0'],'x1':S['x1'],'sp':sp,'y':int(np.mean(S['ys']))}
OFF=13.2
def lyric(B,S,key,nxt=None):
    """the words under the staff: [(letter, x)]"""
    f='%s/t%s.tsv'%(D,key)
    if not os.path.exists(f):
        sp=S['sp']; a=int(min(S['ys'])+3*sp+.5*sp); b=int(max(S['ys'])+3*sp+3.1*sp); x0=max(0,S['x0']-30); x1=min(B.shape[1],S['x1']+45); C=B[a:b,x0:x1].copy(); h,w=C.shape
        # what hangs down from the staff (stems, bars, notes) goes: it touches the top of the strip and does not reach the writing line
        lab,n=nd.label(C,np.ones((3,3)))
        for i,sl in enumerate(nd.find_objects(lab),1):
            if sl[0].start<=1 and sl[0].stop<1.1*sp: C[sl][lab[sl]==i]=False
        p='%s/t%s.png'%(D,key); Image.fromarray(np.pad(np.where(C,0,255).astype('uint8'),24,constant_values=255)).save(p)
        r=subprocess.run(['tesseract',p,'-','-l','lat','--psm','7','makebox'],capture_output=True,text=True,env={**os.environ,'TESSDATA_PREFIX':'/tmp/tessdata','OMP_THREAD_LIMIT':'1'}).stdout
        open(f,'w').write('%d\n'%(x0-24)+r); os.remove(p)
    L=open(f).read().split('\n'); o=int(L[0]); R=[]
    for l in L[1:]:
        q=l.split(' ')
        if len(q)>=6: R.append((q[0],(int(q[1])+int(q[3]))/2+o))
    return R
if __name__=='__main__':
    t,n=int(sys.argv[1]),int(sys.argv[2]); B=page(t,n); V=np.where(B,0,255).astype('uint8'); V=np.stack([V]*3,-1)
    from PIL import ImageDraw
    im=Image.fromarray(V); dr=ImageDraw.Draw(im)
    for k,S in enumerate(segs(B)):
        G,C,a,xo=notes(B,S); print(k,' '.join('%s%d%s'%('defghijklm'[g['r']] if 0<=g['r']<10 else 'cba'[-g['r']-1],g['w'],'' if g['h']<30 and .8<g['fill'] else '(%d,%.2f)'%(g['h'],g['fill'])) for g in G))
        for g in G: dr.rectangle((g['x']+xo,g['y']+a-12,g['x1']+xo,g['y']+a+12),outline=(255,0,0) if g['fill']>.8 else (0,120,255),width=2)
    im.crop((100,0,2000,int(sys.argv[3]) if len(sys.argv)>3 else 1400)).resize((1140,int((int(sys.argv[3]) if len(sys.argv)>3 else 1400)*.6))).save('/tmp/omr36/h.png')
