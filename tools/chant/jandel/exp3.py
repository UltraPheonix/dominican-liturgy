"""exp3.py: note by note. What stands beside a note (its neighbours in the printed group) and what the book prints there; look only where the reading is rare or unsure"""
import sys,io,contextlib,json,collections; sys.path.insert(0,'/tmp/qc/jd')
with contextlib.redirect_stdout(io.StringIO()): import exp2 as X
O=X.O; Q=X.Q; low=lambda x:{'R':'r','L':'l'}.get(x,x)
def d(q,a,b):
    v=ord(q[b])-ord(q[a]); return ('^' if v>2 else '/') if v>0 else ('v' if v<-2 else '\\') if v<0 else '-'
def ctx(i,c,m):
    q=Q[i]; S=O[i][0]; z=c[m]; o=[]
    for w in (-2,-1,1,2):
        k=m+w
        if 0<=k<len(c): o.append(d(q,z,c[k])+('d' if S[c[k]][-1]=='d' else 'n'))
        else: o.append('.')
    if len(c)==1: o.append(O[i][2].get(z,'?'))
    return ' '.join(o),' '.join(o[1:3]+o[4:])
T=collections.defaultdict(collections.Counter); U=collections.defaultdict(collections.Counter); N=[]
for i,c in X.G:
    for m,z in enumerate(c):
        x=O[i][0][z][-1]
        if x=='d': continue
        k,k2=ctx(i,c,m); T[k][low(x)]+=1; U[k2][low(x)]+=1; N.append((i,c,m,z,k,k2,x))
look=[]; C=collections.Counter()
for i,c,m,z,k,k2,x in N:
    t=T[k] if sum(T[k].values())>=60 else U[k2]; n=sum(t.values()); share=t[low(x)]/n; D=O[i][1].get(z); D=D if D and D[1][0]!='w' else None
    bad=x=='?' or share<.06 or (D and share<.75)
    C[('bad' if bad else 'good',bool(D))]+=1
    if bad: look.append((i,z,z,x,round(share,3),n,k,D[1] if D else '',max(t,key=t.get)))
if __name__=='__main__':
    print(len(N),C); print(collections.Counter((e[6],e[3],e[8]) for e in look).most_common(40)); json.dump(look,open('/tmp/qc/jd/look3.json','w')); print(len(look),len({e[0] for e in look}))
