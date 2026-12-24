"""alb.py: every score of the burial set on its staves. python3 alb.py b13|b30 [draw OUT keys...]"""
import os,sys,importlib,tempfile,unicodedata; sys.path.insert(0,'/tmp/qc/bur'); from pr import *; from bh import bh
def cls(t,b):
    if t>=5.4: return ';6'
    if b<=.4 and t<4.2: return ';2' if b<=-.5 else ';1'
    if t-b>=3.6 and b<1.45: return ';'
    if t>=4.6: return ';3'
    return ';4'
def run(v,key,rows,g,body=False):
    f='/tmp/qc/bur/t_%d_%s.gabc'%(v,key); open(f,'w',encoding='utf-8').write(g); h,b,T=al50.gabc(f); G=[t[1] for t in T if t[0]=='n']
    S=[(p,n) for p,a,z in rows for n in range(a,z+1)]; D=[]
    for i,(p,n) in enumerate(S):
        s=al50.page(v,p)[n]; o=al50.order(s['n'])
        for m,(x,k,ff) in enumerate(o):
            c=.35 if ff<.75 else .6
            if x-s['x0']<int(os.environ.get('CL','62')): c=.05
            if x>s['x1']-34: c=.05
            if k<1 and ff<.8: c=.05
            D.append((i,x,k,c))
    R,qq=al50.align(G,D); N=[t for t in T if t[0]=='n']; pos=[None if r is None else (D[r][0],D[r][1]) for r in R]; bad=[]
    ctx=lambda k: b[max(0,N[k][2]-14):N[k][2]+7]
    for k,p in enumerate(pos):
        if p is None: bad.append(('OURS',chr(97+G[k]),ctx(k)))
    us={r for r in R if r is not None}; lo,hi=min(us),max(us)
    for j in range(lo,hi+1):
        if j in us or D[j][3]<=.36: continue
        n,x,k,_=D[j]
        if any(D[u][0]==n and D[u][2]==k and abs(D[u][1]-x)<16 for u in us if abs(u-j)<9): continue
        z=max(u for u in range(len(R)) if R[u] is not None and R[u]<j); bad.append(('PAGE',S[n],int(x),chr(97+k),ctx(z)))
    # bars
    fb={}
    for m in re.finditer(r'\((::|:|;\d?)\)',b):
        k=sum(1 for t in N if t[2]<m.start()); fb.setdefault(k,[]).append(m[1])
    pb={}; inn=[p for p in pos if p]
    for i,(p,n) in enumerate(S):
        s=al50.page(v,p)[n]; xs=[x for j,x in inn if j==i]
        if not xs: continue
        for x,q,t,bo in bh(v,p,n):
            if x>s['x1']-14 and q!='::': continue
            k=max([j+1 for j,z in enumerate(pos) if z and z<(i,x)],default=0)
            if k==0 or (k==len(N) and q!='::' and '::' in pb.get(k,[])): continue
            if q==';':
                if t-bo<1.95: continue                      # a tail, not a bar
                # tails of notes: a bar has no note within 9 of it
                if any(j==i and abs(z-x)<24 for j,z in inn): continue
                if any(D[u][0]==i and abs(D[u][1]-x)<20 and D[u][3]>.36 for u in range(len(D))): continue
                q=cls(t,bo)
            pb.setdefault(k,[]).append((q,t,bo))
    br=[]
    for k in sorted(set(fb)|set(pb)):
        a=fb.get(k,[]); c=[z[0] for z in pb.get(k,[])]
        if a!=c: br.append((a,pb.get(k,[]),ctx(k-1) if k else ''))
    return dict(q=qq,bad=bad,bars=br,pos=pos,N=N,S=S,b=b,T=T)
def draw(v,out,L,f=.72):
    I=[]
    for key,r in L:
        im={}
        def get(i):
            if i not in im: p,n=r['S'][i]; im[i]=cv2.cvtColor(al50.page(v,p)[n]['img'],cv2.COLOR_GRAY2BGR); cv2.putText(im[i],'%s %d:%d'%(key,p,n),(5,60),0,.6,(0,0,220),2)
            return im[i]
        N,pos,b=r['N'],r['pos'],r['b']
        pos=list(pos); est=set()
        for k in range(len(N)):
            if pos[k] is None:
                a=pos[k-1] if k else None; c=next((pos[j] for j in range(k+1,len(N)) if pos[j]),None); m=next((j for j in range(k+1,len(N)) if pos[j]),k)
                if a and c and a[0]==c[0]: pos[k]=(a[0],a[1]+(c[1]-a[1])/(m-k+1))
                elif a: pos[k]=(a[0],a[1]+22)
                elif c: pos[k]=(c[0],c[1]-22)
                est.add(k)
        for k,t in enumerate(N):
            if pos[k]: cv2.putText(get(pos[k][0]),chr(97+t[1])+(b[t[2]+1] if b[t[2]+1] in '~<>v' else ''),(int(pos[k][1])-7,56 if k%2 else 76),0,.65,(0,0,255) if k in est else (200,60,0),2)
        for t in r['T']:
            if t[0] in 'sb':
                q=[k for k,u in enumerate(N) if u[2]<t[2] and pos[k]] if t[0]=='b' else [k for k,u in enumerate(N) if u[2]>t[3] and pos[k]]
                if not q: continue
                k=q[-1] if t[0]=='b' else q[0]; w=('|'+b[t[2]:t[2]+2].strip(')')) if t[0]=='b' else chr(97+t[1])+t[2]
                cv2.putText(get(pos[k][0]),w,(int(pos[k][1])+(18 if t[0]=='b' else -36),104),0,.75,(0,130,0),2)
        for m in re.finditer(r'([^()]*)\(([^()]*)\)',b):
            ks=[k for k,u in enumerate(N) if m.start(2)<=u[2]<m.end(2) and pos[k]]; w=re.sub(r'<[^>]*>','',m[1]).strip(); w=''.join(ch for ch in unicodedata.normalize('NFD',w.replace('æ','ae').replace('ǽ','ae')) if ord(ch)<128)
            if ks and w: cv2.putText(get(pos[ks[0]][0]),w,(int(pos[ks[0]][1])-10,338),0,.65,(0,0,230),2)
        I+=[im[i][30:348] for i in sorted(im)]
    w=max(c.shape[1] for c in I); I=[np.hstack([c,np.full((c.shape[0],w-c.shape[1],3),255,np.uint8)]) for c in I]
    for s in range(0,len(I),8):
        z=np.vstack(I[s:s+8]); xs=np.where((z.min(2)<128).mean(0)>.01)[0]; z=z[:,max(0,xs[0]-10):xs[-1]+10]; cv2.imwrite('%s%d.png'%(out,s//8),cv2.resize(z,None,fx=f,fy=f,interpolation=cv2.INTER_AREA))
    print(len(I),'staves')
if __name__=='__main__':
    M=importlib.import_module(sys.argv[1]); v=int(sys.argv[1][1:3]); keys=sys.argv[4:] if len(sys.argv)>4 else list(M.B); L=[]
    for k in keys:
        r=run(v,k,M.B[k][1],M.B[k][2]); L.append((k,r))
        if 'draw' not in sys.argv: print(k,len(r['N']),'%.3f'%r['q'],*r['bad'],sep='\n    '); print('   bars',*r['bars'],sep='\n      ')
    if 'draw' in sys.argv: draw(v,sys.argv[3],L)
