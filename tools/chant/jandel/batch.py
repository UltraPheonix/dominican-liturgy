"""batch.py: the shapes of every piece of 1862 of the site. A piece J<t>-<page>-<line>: its notes are found again from that line on"""
import sys,glob,re,json,os,difflib; sys.path[:0]=['/tmp/qc/jd','/tmp/qc/r']
from multiprocessing import Pool
import tails as TT
from rd62 import lines
from cmp62 import notes
W='/tmp/wt-push2/data/chant/op/'
def seq(t,p,k,need):
    """staff lines from (p,k) on, as many as the piece needs"""
    out=[]; n=0
    for q in range(p,p+6):
        try: L=lines(str(t),q)
        except Exception: continue
        for j,l in enumerate(L):
            if q==p and j<k: continue
            out.append((q,j,l)); n+=len(l['H'])
            if n>need*1.25+45: return out
    return out
def one(i):
    m=re.match(r'J(\d)-(\d+)-(\d+)',i); t,p,k=int(m[1]),int(m[2]),int(m[3])
    g=notes(open(W+i+'.gabc',encoding='utf-8').read().split('%%')[-1])
    if not g: return i,None
    best=None
    for k0 in (k,k-1,k+1,0):
        if k0<0: continue
        S=seq(t,p,k0,len(g)); M=[(a,b,j) for a,b,l in S for j in range(len(l['H']))]; ms=''.join('abcdefghijklmnop'[3+l['H'][j]['r']] if 3+l['H'][j]['r']>=0 else '?' for a,b,l in S for j in range(len(l['H'])))
        sm=difflib.SequenceMatcher(None,g,ms,autojunk=False); B=sm.get_matching_blocks(); ok=sum(b.size for b in B)
        if best is None or ok>best[0]: best=(ok,B,M)
        if ok>=len(g)*.985: break
    ok,B,M=best; at=[None]*len(g)
    for b in B:
        for z in range(b.size): at[b.a+z]=M[b.b+z]
    # a run of notes that differ, of the same number on both sides, is the same notes
    z=0
    while z<len(g):
        if at[z] is None:
            e=z
            while e<len(g) and at[e] is None: e+=1
            if z>0 and e<len(g):
                x,y=M.index(at[z-1]),M.index(at[e])
                if y-x-1==e-z:
                    for r in range(z,e): at[r]=M[x+1+r-z]
            z=e
        z+=1
    out=[]; D=[]; C={}
    for z,a in enumerate(at):
        if a is None: out.append('?'); D.append([z,'none']); continue
        key=a[:2]
        if key not in C:
            TT.weak.clear(); G,P,T,L=TT.tails(t,*key); x0,sc=TT.strip_of(t,key[0],L)[1:3]; C[key]=(P,T,L,TT.doubts(G,P,T,L,x0,sc)+[(w[4],w[1],'w'+{'rd':'r','ru':'R','ld':'l','lu':'L'}[w[2]+w[3]],w[0]) for w in TT.weak])
        P,T,L,dd=C[key]; j=a[2]; q=T[j]; gap=j==0 or P[j][0]-P[j-1][1]>5.5
        c='d' if L['H'][j]['k']=='d' else 's' if not q else {'rd':'r','ru':'R','ld':'l','lu':'L'}[q[1]+q[2]]
        out.append(('.' if gap else '')+c)
        for x in dd:
            if x[3]==j: D.append([z,x[2],key[0],key[1],x[0],x[1],j])
    return i,{'g':len(g),'ok':ok,'s':''.join(out),'d':D,'at':[list(a) if a else None for a in at]}
if __name__=='__main__':
    I=sorted(os.path.basename(f)[:-5] for f in glob.glob(W+'J*.gabc')); I.sort(key=lambda i:(int(i[1]),int(i.split('-')[1])))
    if len(sys.argv)>2: I=I[::int(sys.argv[2])]
    R={}
    with Pool(3,maxtasksperchild=40) as P:
        for n,(i,r) in enumerate(P.imap(one,I,chunksize=8)):
            R[i]=r
            if n%100==0: json.dump(R,open(sys.argv[1],'w')); print(n,flush=True)
    json.dump(R,open(sys.argv[1],'w')); print('end',len(R))
