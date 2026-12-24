import sys; sys.path.insert(0,'/tmp/qc/abl'); from run import *; from bars import bars
def cmpb(f,r,S):
    """file bars against printed ones, as sequence over the aligned notes"""
    b=r['b']; T=[t for t in r['T'] if t[0]=='n']; P=[None if x is None else (r['D'][x][0],r['D'][x][1]) for x in r['R']]
    fb={}
    for m in re.finditer(r'\((::|[:;,`])\d?\)|([:;,])(?=[^()]*\))',b):
        k=sum(1 for t in T if t[2]<m.start()); q=m[1] or m[2]
        if m[1] is None and b[m.start()-1:m.start()+1]=='::' : continue
        fb.setdefault(k,[]).append(q)
    pos=[p for p in P if p]; used=sorted({p[0] for p in pos}); pb={}
    for n in range(used[0],used[-1]+1):
        s=S[n]
        for x,q in bars(s['img'],s['x0'],s['x1']):
            if x>s['x1']-14 and q!='::': continue
            k=max([i+1 for i,p in enumerate(P) if p and p<(n,x)],default=0)
            if k==0: continue
            if k==len(T) and q!='::' and any(z=='::' for z in pb.get(k,[])): continue
            pb.setdefault(k,[]).append(q)
    out=[]
    for k in sorted(set(fb)|set(pb)):
        a,c=fb.get(k,[]),pb.get(k,[])
        if a!=c: out.append((k,''.join(a) or '-',''.join(c) or '-',b[max(0,(T[k-1][2] if k else 0)-14):(T[k-1][2] if k else 0)+9].replace('\n',' ')))
    return out
if __name__=='__main__':
    A=pickle.load(open('/tmp/qc/abl/a.pkl','rb'))
    for f,r,o in A:
        a,z=PG[f]; S=[s for p in range(a,z+1) for s in page(1,p)]; d=cmpb(f,r,S)
        if d: print(os.path.basename(f)[7:-5],d)
