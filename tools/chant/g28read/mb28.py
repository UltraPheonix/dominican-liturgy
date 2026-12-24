"""mb.py: the bars of the Mass chants (Graduale 1950) against the page. out: mb.pkl = [(file, q, [(note index, ours, page, context, staff, x)])]"""
import sys,json,re,pickle,os
sys.path.insert(0,'/tmp/qc/fl'); from al28 import *
sys.path.insert(0,'/tmp/qc/bur')
src=open('/tmp/qc/abl/bars.py').read().replace("out.append(((a+c)/2,':' if r>=108 else ';'))","out.append(((a+c)/2,':' if r>=108 else ';',r,t))").replace("out.append(((a+keep[i+1][1])/2,'::'))","out.append(((a+keep[i+1][1])/2,'::',r,t))").replace(">=52",">=34").replace(">=45",">=30"); src=src.replace("b=im<150; H=","b=im<int(__import__('os').environ.get('BT','190')); H=").replace("np.ones((5,1),np.uint8)","np.ones((11,1),np.uint8)").replace("v=cv2.morphologyEx(b.astype(np.uint8)","v=cv2.morphologyEx((im<150).astype(np.uint8)"); ns={}; exec(src,ns)
SH={';':(5,1),';3':(5,2),';4':(4,1),';1':(3,0),';2':(2,-1),';6':(6,3),';5':(7,4)}
def cls(t,b):
    """the shape of a stroke by its two ends; '?' where the print is broken"""
    d,k=min((max(abs(t-T),abs(b-B)),k) for k,(T,B) in SH.items())
    return k if d<=.27 else '?'
BAR=re.compile(r'::|:|;\d?|,\d?|`')
def fbars(b):
    out=[]
    for m in re.finditer(r'\(([^()]*)\)',b):
        t=re.sub(r'\[[^\]]*\]',lambda q:' '*len(q[0]),m[1])
        for q in BAR.finditer(t): out.append((q[0],m.start(1)+q.start()))
    return out
def side(im,x,t,r):
    """ink beside the stroke, between the lines of the staff: the bowl of a flat, the other stem of a natural"""
    x=int(x); R=[y for y in range(max(0,t-4),min(im.shape[0],t+r+5)) if all(abs(y-l)>5 for l in (110,150,190,230))]
    b=im<150; return max(b[R][:,x+4:x+14].mean(),b[R][:,max(0,x-14):x-4].mean())
def one(a):
    f,pg,M=a
    try: nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',open(W+f,encoding='utf-8').read().partition('%%')[2]),re.I)); r=run(W+f,tuple(pg),M,3 if nn<420 else 4+nn//160)
    except Exception as e: return f,None,str(e),None
    T=[t for t in r['T'] if t[0]=='n']; D=r['D']; P=[None if x is None else (D[x][0],D[x][1]) for x in r['R']]; b=r['b']; S=r['S']
    fb={}
    for q,pos in fbars(b): fb.setdefault(sum(1 for t in T if t[2]<pos),[]).append((q,pos))
    pos=[p for p in P if p]
    if not pos: return f,0,[],None
    a0,z0=min(pos),max(pos); pb={}
    for n in range(a0[0],z0[0]+1):
        s=S[n][2]; N=[(p[1],0,0) for p in P if p and p[0]==n]
        for x,q,rr,t in ns['bars'](s['img'],s['x0'],s['x1']):
            tp,bt=(230-t)/20,(230-t-rr)/20
            if x>s['x1']-6 and q!='::': continue
            if (n,x)<a0: continue
            if q==';':
                if tp-bt<1.95 or any(abs(z-x)<(15 if tp-bt>3.5 else 22) for z,k,c in N): continue
                q=cls(tp,bt)
                if side(s['img'],x,t,rr)>.1: continue
            k=max([i+1 for i,p in enumerate(P) if p and p<(n,x)],default=0)
            if n==z0[0] and k==len(T) and pb.get(k): continue
            pb.setdefault(k,[]).append((q,n,x,round(tp,1),round(bt,1)))
    for k in sorted(pb):                      # a small note that the reader does not see: the bar slides over it
        for j in (k+1,k+2,k-1,k-2):
            if k in pb and k not in fb and j in fb and j not in pb and all(P[i] is None for i in range(min(j,k),max(j,k)) if i<len(P)): pb[j]=pb.pop(k); break
    for k in sorted(pb):                      # the same bar one or two notes away, over a small note
        for j in (k+1,k+2,k-1,k-2):
            if k in pb and k not in fb and j in fb and j not in pb and any('~' in b[T[i][2]:T[i][2]+3] or '>' in b[T[i][2]:T[i][2]+3] for i in range(max(0,min(j,k)-2),min(len(T),max(j,k)))): pb[j]=pb.pop(k); break
    out=[]
    for k in range(0,len(T)+1):
        x=[q for q,_ in fb.get(k,[])]; y=[q[0] for q in pb.get(k,[])]
        if len(x)==len(y)==1 and y[0]=='?' and x[0] in SH and SH[x[0]][0]>=pb[k][0][3]-.4 and SH[x[0]][1]<=pb[k][0][4]+.4: continue
        if x==['::'] and len(y)==2 and ':' in y: continue            # a double bar, one line of it broken
        if x!=y:
            i=T[k-1][2] if k else 0; out.append((k,x,pb.get(k,[]),b[max(0,i-18):i+14].replace('\n',' '),[p for _,p in fb.get(k,[])],P[k-1] if k else None))
    return f,r['q'],out,[(q,p) for q,p in S[0:0]]
if __name__=='__main__':
    from multiprocessing import Pool; sys.path.insert(0,'/tmp/qc/g28'); from run28 import pg; import glob
    P=json.load(open('/tmp/qc/fl/g50_pages.json')); P.update(json.load(open('/tmp/qc/fl/g50_pages2.json')))
    L=[('gabc/'+os.path.basename(f),pg(f),M28()) for f in sorted(glob.glob(W+'gabc/op-g28*.gabc')) if pg(f)]
    with Pool(3) as po: A=po.map(one,L,chunksize=4)
    pickle.dump(A,open('/tmp/qc/g28/mb28.pkl','wb')); import collections; c=collections.Counter()
    for f,q,o,_ in A:
        if q is None: print('ERR',f,o); continue
        for k,x,y,ctx,_,_ in o: c[(''.join(x) or '-')+'|'+(''.join(z[0] for z in y) or '-')]+=1
    print(len(A),sum(1 for a in A if a[2]==[]),c.most_common(60))
