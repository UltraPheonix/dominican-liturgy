"""al50.py: every note of a Mass chant (GABC) set on its printed staff in the Graduale of 1950"""
import zlib,json,re,os,sys,pickle,numpy as np,cv2
sys.path.insert(0,'/tmp/qc/fl'); import st50; from g50m import pagemap
W='/tmp/wt-push2/'; CA='/tmp/qc/fl/g28cache/'; os.makedirs(CA,exist_ok=True)
import pymupdf
_D={}; _C={}
def img28(p):
    """p = sheet (from 1) * 2 + (0 left, 1 right)"""
    n=p//2; k=os.getpid()
    if k not in _D: _D[k]=pymupdf.open('/mnt/user-data/uploads/overnight/pdfs/graduale_1928.pdf')
    D=_D[k]
    if n not in _C:
        _C.clear(); x=pymupdf.Pixmap(D,D[n-1].get_images()[0][0]); x=pymupdf.Pixmap(pymupdf.csGRAY,x) if x.n!=1 else x
        _C[n]=np.frombuffer(x.samples,np.uint8).reshape(x.height,x.stride)[:,:x.width].copy()
    a=_C[n]; w=a.shape[1]//2; a=a[:,:w] if p%2==0 else a[:,w:]; return cv2.resize(a,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA)
def where(p,star=False):
    """printed page -> p of img28"""
    if star: return (342+(p-51)//2)*2+1 if p%2 else (343+(p-52)//2)*2
    b=(193,364) if p<=371 else (254,480) if p<592 else (316,602)
    return (b[0]+(p-b[1])//2)*2+(p%2)
class M28(dict):
    def __getitem__(s,k): return (3,where(k[0],k[1]=='*'))
    def __contains__(s,k): return True
def notes_of(f):
    """f: straightened staff (grey). list of (x,k,fill) k = letter index (0=a, 3 = bottom line)"""
    b=(f<150).astype(np.uint8); v=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((11,1),np.uint8)); v=cv2.morphologyEx(v,cv2.MORPH_OPEN,np.ones((1,7),np.uint8))
    out=[]; F={}
    for k in range(-1,15):
        y=230-20*(k-3); 
        if y-7<0 or y+7>=f.shape[0]: continue
        q=v[y-6:y+7].mean(0); q=np.convolve(q,np.ones(15)/15,'same'); F[k]=q
        i=0; w=len(q)
        while i<w:
            if q[i]>.5:
                j=i
                while j<w and q[j]>.5: j+=1
                seg=q[i:j]; m=seg.max()
                # several notes side by side: split at the valleys
                pk=[p for p in range(i,j) if q[p]==q[max(i,p-9):p+10].max() and q[p]>.55]
                g=[]
                for p in pk:
                    if g and p-g[-1][-1]<=10: g[-1].append(p)
                    else: g.append([p])
                for z in g:
                    x=sum(z)/len(z); out.append((x,k,float(q[z[0]])))
                i=j
            else: i+=1
    return out,v
def page(v,p):
    c=CA+'%d_%d.pkl'%(v,p)
    if os.path.exists(c): return pickle.loads(zlib.decompress(open(c,'rb').read()))
    a,t=st50.deskew(img28(p)); S=[]
    for s in st50.staves(a):
        f=st50.flat(a,s); n,_=notes_of(f); n=[q for q in n if s['x0']+22<q[0]<s['x1']-2]
        S.append(dict(ys=s['ys'],x0=s['x0'],x1=s['x1'],img=f,n=n))
    t=c+'.%d'%os.getpid(); open(t,'wb').write(zlib.compress(pickle.dumps(S),1)); os.replace(t,c); return S
def order(n):
    n=sorted(n); out=[]; i=0
    while i<len(n):
        j=i
        while j<len(n) and n[j][0]-n[i][0]<=7: j+=1
        out+=sorted(n[i:j],key=lambda q:q[1]); i=j
    return out
def gabc(path):
    """tokens: ('n',k,pos) ('s',k,x|y,pos) ('c',clef,pos) ('b',bar,pos); pos = place in the body"""
    s=open(path,encoding='utf-8').read(); h,_,b=s.partition('%%'); out=[]
    if not b: b=h; h=''
    for m in re.finditer(r'\(([^()]*)\)',b):
        t=m[1]; o=m.start(1)
        if re.match(r'^\s*[cf]b?\d\s*$',t): out.append(('c',t.strip(),o)); continue
        t2=re.sub(r'\[[^\]]*\]',lambda q:' '*len(q[0]),t)
        for q in re.finditer(r'(?<![a-mA-M])([cf]b?[1-4])(?!\d)|([a-m])([xy#])|([a-m])[+]|z0|([a-mA-M])(?![xy#+0-9]?\+)(?![0-9])|([:;,`])',t2):
            if q[1]: out.append(('c',q[1],o+q.start()))
            elif q[2]: out.append(('s',ord(q[2])-97,q[3],o+q.start()))
            elif q[5]: out.append(('n',ord(q[5].lower())-97,o+q.start()))
            elif q[6]: out.append(('b',q[6],o+q.start()))
    return h,b,out
def align(G,D):
    """G: letter indices; D: list of (staff no,x,k). free ends in D. returns for every G the index in D or None, share matched"""
    n,m=len(G),len(D); INF=1e9; k=np.array([d[2] for d in D]); C=np.zeros((n+1,m+1),np.float32); B=np.zeros((n+1,m+1),np.int8); C[1:,0]=np.arange(1,n+1)*1.3; B[1:,0]=1
    sk=np.array([d[3] for d in D],np.float32)      # cost of leaving a mark of the page out
    for i in range(1,n+1):
        diag=C[i-1,:-1]+np.where(k==G[i-1],0,2.7); up=C[i-1]+1.3; row=up.copy(); bt=np.ones(m+1,np.int8)
        z=diag<row[1:]; row[1:][z]=diag[z]; bt[1:][z]=2
        # left: leave a mark out
        for j in range(1,m+1):
            l=row[j-1]+(sk[j-1] if i<n else 0)
            if l<row[j]: row[j]=l; bt[j]=3
        C[i]=row; B[i]=bt
    i,j=n,m; R=[None]*n
    while i>0:
        t=B[i,j] if j>0 else 1
        if t==2:
            if k[j-1]==G[i-1]: R[i-1]=j-1
            i-=1; j-=1
        elif t==1: i-=1
        else: j-=1
    return R,sum(r is not None for r in R)/max(1,n)
def run(path,key,M,span=3):
    h,b,T=gabc(path); G=[t[1] for t in T if t[0]=='n']; v,p=M[key]; S=[]; 
    for d in range(span):
        q=(v,p+d) if v==3 or p+d<=421 else (2,p+d-421) if v==1 else None
        if q: S+=[(q,i,s) for i,s in enumerate(page(*q))]
    D=[]
    cl={t[1] for t in T if t[0]=='c'}; li={3+2*(int(c[-1])-1) for c in cl}
    for n,(q,i,s) in enumerate(S):
        o=order(s['n'])
        for m,(x,k,f) in enumerate(o):
            c=.35 if f<.75 else .6
            pair=any(abs(z[0]-x)<5 and abs(z[1]-k)==2 and (z[1]+k)//2 in ({5,7,9} if x-s['x0']<75 else li) for z in o[max(0,m-2):m+3])
            if pair and (x-s['x0']<75 or len(cl)>1): c=.05          # a clef
            if x>s['x1']-34: c=.05                                    # the custos
            if k<1 and f<.8: c=.05
            D.append((n,x,k,c))
    R,q=align(G,D); return dict(T=T,G=G,S=S,D=D,R=R,q=q,h=h,b=b)
if __name__=='__main__':
    M=pagemap(); P=json.load(open('/tmp/qc/fl/g50_pages.json')); out={}
    from multiprocessing import Pool
    todo=sorted({(M[tuple(k)][0],M[tuple(k)][1]+d) for k in P.values() if tuple(k) in M for d in range(3) if M[tuple(k)][1]+d<=421})
    with Pool(4) as po: po.starmap(page,todo)
    Q={}
    def one(f): return f,run(W+f,tuple(P[f]),M)['q'] if tuple(P[f]) in M else None
    with Pool(4) as po: Q=dict(po.map(one,sorted(P)))
    json.dump(Q,open('/tmp/qc/fl/g50_q.json','w')); q=sorted((v if v is not None else -1,f) for f,v in Q.items()); print(len(q),[sum(1 for a in q if a[0]>=t) for t in (.99,.97,.95,.9,.8,.5)]); print(q[:40])
