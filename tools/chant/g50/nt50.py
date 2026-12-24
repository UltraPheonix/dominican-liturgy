"""nt50.py PAGES.json: all places where our notes and the printed ones differ (liquescent half-notes left out): text list and pictures"""
from un50 import *
from multiprocessing import Pool
M=pagemap(); PF=sys.argv[1]; P=json.load(open(PF))
def solid(im,x,k):
    y=int(230-20*(k-3)); x=int(x); c=im[max(0,y-13):y+14,max(0,x-13):x+14]<150
    if c.shape!=(27,27) or c[3:24,4:23].mean()<.78: return False
    rl=[]
    for yy in range(y-7,y+8):
        row=im[yy]<150; q0=q1=x
        if not row[x]: rl.append(0); continue
        while q0>0 and row[q0-1]: q0-=1
        while q1<len(row)-1 and row[q1+1]: q1+=1
        rl.append(q1-q0+1)
    return 14<=np.median(rl)<=27
def one(f):
    if tuple(P[f]) not in M and f not in OV: return []
    r=best(f,M,P); D=r['D']; T0=[t for t in r['T'] if t[0]=='n']; b=r['b']
    keep=[i for i,t in enumerate(T0) if b[t[2]+1:t[2]+2] not in ('~',)]; T=[T0[i] for i in keep]
    R,q=align([t[1] for t in T],D); used=[x for x in R if x is not None]
    if not used: return []
    us=set(used); lo,hi=min(us),max(us); out=[]; bv={i for i,t in enumerate(T) if b[t[2]+1:t[2]+3]=='vv'}
    liq=lambda i: any(q in b[T[i][2]+1:T[i][2]+2] for q in '~<>') or b[T[i][2]+1:T[i][2]+1]=='' and False
    for i,x in enumerate(R):
        if x is None and not (b[T[i][2]+1:T[i][2]+2] in ('~',)):
            n=next((D[R[j]] for j in list(range(i-1,-1,-1))+list(range(i,len(R))) if R[j] is not None)); out.append(('ours',keep[i],n[0],n[1],T[i][1]))
    for j in range(lo+1,hi):
        if j in us or D[j][3]<.1: continue
        n,x,k,_=D[j]; S=r['S'][n][2]
        if not solid(S['img'],x,k): continue
        if any(D[u][0]==n and D[u][2]==k and abs(D[u][1]-x)<16 for u in range(max(0,j-6),min(len(D),j+7)) if u in us): continue
        prev=max(u for u in range(len(R)) if R[u] is not None and R[u]<j)
        if any(u in bv and k==T[u][1] for u in (prev,prev+1)): continue                    # vv: two notes written with one letter

        ci=[t[2] for t in r['T'] if t[0]=='c'][1:]
        if any(T[prev][2]<c0 and (prev+2>=len(T) or T[min(len(T)-1,prev+2)][2]>c0) for c0 in ci): continue      # the custos before a new clef in mid-line
        if k<=1 or k>=12: continue
        out.append(('page',keep[prev],n,x,k))
    return [(f,)+o for o in out]
if __name__=='__main__':
    with Pool(4) as po: A=[x for y in po.map(one,sorted(P)) for x in y]
    # one picture for each place
    G=[]; 
    for a in A:
        if G and G[-1][0][0]==a[0] and any(abs(a[2]-g[2])<=3 and a[3]==g[3] for g in G[-1]): G[-1].append(a)
        else: G.append([a])
    I=[]; print(len(A),'marks',len(G),'places',len({a[0] for a in A}),'files')
    for m,g in enumerate(G):
        f=g[0][0]; r=best(f,M,P); T=[t for t in r['T'] if t[0]=='n']; b=r['b']; n=g[0][3]; x=np.mean([a[4] for a in g]); im=cv2.cvtColor(r['S'][n][2]['img'],cv2.COLOR_GRAY2BGR)
        for i,t in enumerate(T):
            j=r['R'][i]
            if j is not None and r['D'][j][0]==n: cv2.putText(im,chr(97+t[1]),(int(r['D'][j][1])-7,64 if i%2 else 46),cv2.FONT_HERSHEY_SIMPLEX,.6,(150,90,0),2)
        for a in g:
            if a[1]=='page': cv2.circle(im,(int(a[4]),230-20*(a[5]-3)),19,(0,0,255),2)
        i=g[0][2]; p=T[i][2]; q=T[g[-1][2]][2]; cap=re.sub(r'\s+',' ',b[max(0,p-20):p]+'['+b[p:q+1]+']'+b[q+1:q+18])
        w=470; c0=max(0,min(im.shape[1]-w,int(x)-w//2)); cr=im[24:290,c0:c0+w].copy(); cv2.rectangle(cr,(0,0),(w,17),(255,255,255),-1); cv2.putText(cr,'%d %s %s %s'%(m,f[5:-5][-15:],'+' if all(a[1]=='page' for a in g) else '-' if all(a[1]=='ours' for a in g) else '~',cap[-46:]),(2,13),cv2.FONT_HERSHEY_SIMPLEX,.41,(0,0,0),1); I.append(cr)
    import glob
    for o in glob.glob('/tmp/qc/r/nt?.png'): os.remove(o)
    for s in range(0,len(I),40):
        B=I[s:s+40]; B+=[np.full_like(I[0],255)]*((-len(B))%5); cv2.imwrite('/tmp/qc/r/nt%d.png'%(s//40),np.vstack([np.hstack(B[i:i+5]) for i in range(0,len(B),5)]))
    pickle.dump(G,open('nt50.pkl','wb')); print(sorted(glob.glob('/tmp/qc/r/nt?.png')))
