"""notes on the page that ours do not have, between two matched ones (the twenty files; 'all' for every file)"""
import sys; al='all' in sys.argv; sys.argv=['x']; sys.path.insert(0,'/tmp/qc/lq'); from odd import *
FX=json.load(open('/tmp/qc/lq/pages_fixed.json'))
def one(f):
    n=8 if 'sanctitatis' in f else 5 if f in FX else 4
    if f not in FX:
        nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',open(W+f,encoding='utf-8').read().partition('%%')[2]),re.I)); n=3 if nn<420 else 4+nn//160
    r=run(W+f,tuple(P[f]),M,n); D=r['D']; R=r['R']; b=r['b']; T=[t for t in r['T'] if t[0]=='n']; o=[]
    prev=None
    for i,x in enumerate(R):
        if x is None: continue
        if prev is not None and x-prev[1]>1:
            un=sum(1 for q in range(prev[0]+1,i)); E=[D[j] for j in range(prev[1]+1,x) if D[j][3]>.3]
            if len(E)>un: o.append((b[max(0,T[prev[0]][2]-12):T[i][2]+6].replace('\n',' '),[(d[0],round(d[1]),chr(97+d[2])) for d in E][:8],len(E)))
        prev=(i,x)
    u=[b[max(0,T[i][2]-8):T[i][2]]+'['+b[T[i][2]]+']'+b[T[i][2]+1:T[i][2]+5] for i,x in enumerate(R) if x is None]
    return f,r['q'],o,u
if __name__=='__main__':
    for i,(f,v) in enumerate(FX.items()): P[f]=(9000+i,''); M[(9000+i,'')]=tuple(v)
    L=sorted(P) if al else sorted(FX)
    from multiprocessing import Pool
    with Pool(3) as po: A=po.map(one,[f for f in L if tuple(P[f]) in M and os.path.exists(W+f)])
    for f,q,o,u in A:
        if o or (not al and u): print(f.split('/')[-1],round(q,3),'EXTRA',o,'' if al else 'OURS '+str(u[:12]))
