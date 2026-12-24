"""a small note on the page that the file does not have: after the last note of every neume, under it (1-4 steps) or above"""
import sys; sys.path[:0]=['/tmp/qc/lq','/tmp/qc/fl']; from pair import *
def one(a):
    f,pg,M=a; nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',open(W+f,encoding='utf-8').read().partition('%%')[2]),re.I))
    try: r=run(W+f,tuple(pg),M,3 if nn<420 else 4+nn//160)
    except Exception as e: return f,None,[]
    R=r['R']; D=r['D']; b=r['b']; T=[t for t in r['T'] if t[0]=='n']; o=[]
    used=[(D[j][0],D[j][1],D[j][2]) for j in R if j is not None]
    for i in range(len(T)):
        t=T[i]
        if R[i] is None or b[t[2]].isupper() or b[t[2]+1:t[2]+2]=='~': continue
        d=D[R[i]]; im=r['S'][d[0]][2]['img']; full={(D[R[j]][2],) for j in (i-1,i+1) if 0<=j<len(T) and R[j] is not None and D[R[j]][0]==d[0] and abs(D[R[j]][1]-d[1])<26}
        for dk in (-1,-2,-3,-4,1,2,3):
            q=blob(im,t[1]+dk,d[1]-6,d[1]+16)
            if q and 8<=q[0]<=16 and q[2]>=6 and (t[1]+dk,) not in full and t[1]+dk>=1 and not any(u[0]==d[0] and abs(u[1]-q[1])<13 and u[2]==t[1]+dk for u in used): o.append((i,dk,q,d[0],d[1],t[2]))
    return f,r['q'],o
if __name__=='__main__':
    from multiprocessing import Pool
    M=pagemap(); P=json.load(open('/tmp/qc/fl/g50_pages.json')); P.update(json.load(open('/tmp/qc/fl/g50_pages2.json'))); L=[(f,p,M) for f,p in sorted(P.items()) if tuple(p) in M and os.path.exists(W+f)]
    with Pool(3) as po: A=po.map(one,L,chunksize=8)
    pickle.dump(A,open('/tmp/qc/lq/miss.pkl','wb')); c=collections.Counter(); e=collections.Counter()
    for f,q,o in A:
        if q and q>=.9:
            for x in o: c[x[1]]+=1; e[f]+=1
    print(c); print(len(e),e.most_common(30))
