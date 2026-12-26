"""put the voices (C, S, cross) into the English of Mark, Luke and John where the Latin of the Missal has them; proposal to be read"""
import re,sys,json
sys.path.insert(0,'/tmp/qc/hw'); from plat import W,D,find,text,N
def segs(la):
    out=[];m=None;cur=[]
    for x in text(la).split():
        if x.startswith('⟦'):
            if cur or m: out.append((m,cur))
            m=x[1];cur=[]
        else: cur.append(x)
    out.append((m,cur)); return [s for s in out if s[1]]
def place(b):
    S=segs(b['la']); en=b['en'].replace('^',''); w=en.split(' ')
    if len(S)==1: return S,[w]
    n=len(w); LT=sum(sum(len(N(x)) for x in s[1]) for s in S); LE=sum(len(x) for x in w); pos=[0]
    for x in w: pos.append(pos[-1]+len(x))
    # boundary before word i allowed?
    def cost(i,into):
        p=w[i-1]; c=p[-1] if p[-1] not in ')”"' else p[-2:-1]
        if into in('S','X'): return 0 if c==':' else (3 if c in ',;' else (6 if c=='.' else 9))
        return 0 if c in '?!' else 0 if c=='.' else 2 if c==':' else 5 if c==';' else 9
    INF=1e9; K=len(S); best=[[INF]*(n+1) for _ in range(K+1)]; bk=[[0]*(n+1) for _ in range(K+1)]; best[0][0]=0
    for k in range(1,K+1):
        L=sum(len(N(x)) for x in S[k-1][1])/LT*LE
        for j in range(k,n+1):
            if k==K and j!=n: continue
            for i in range(k-1,j):
                if best[k-1][i]>=INF: continue
                c=best[k-1][i]+abs((pos[j]-pos[i])-L)**1.0/ (6+.25*L)*2
                if i>0: c+=cost(i,S[k-1][0])
                if c<best[k][j]: best[k][j]=c;bk[k][j]=i
    cut=[n]
    for k in range(K,0,-1): cut.append(bk[k][cut[-1]])
    cut=cut[::-1]; return S,[w[cut[i]:cut[i+1]] for i in range(K)]
if __name__=='__main__':
    for c in sys.argv[1:]:
        print('#####',c)
        for n,b in enumerate([b for b in find(D[c][0]) if b['t']=='T' and b.get('pp')!='title']):
            S,E=place(b)
            for (m,l),e in zip(S,E): print('%2d %s %-34s | %s … %s'%(n+1,m or '-',' '.join(l[:4]),' '.join(e[:6]),' '.join(e[-4:])))
