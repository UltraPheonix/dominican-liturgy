"""un28.py: our notes that the page does not show, and marks of the page that we have not"""
import sys; sys.path[:0]=['/tmp/qc/g28','/tmp/qc/fl']; from al28 import *; from run28 import pg; import glob,collections
def one(f):
    b0=open(f,encoding='utf-8').read(); nn=len(re.findall('[a-m]',re.sub(r'\)[^(]*\(','',b0.partition('%%')[2]),re.I)); r=run(f,pg(f),M28(),3 if nn<420 else 4+nn//160); T=[t for t in r['T'] if t[0]=='n']; R=r['R']; D=r['D']; b=r['b']; o=[]
    for i,t in enumerate(T):
        if R[i] is None: o.append((i,b[max(0,t[2]-14):t[2]]+'['+b[t[2]:t[2]+2]+']'+b[t[2]+2:t[2]+12]))
    U=[x for x in R if x is not None]; e=[]
    if U:
        S=set(U)
        for j in range(min(U),max(U)):
            if j not in S and D[j][3]>.3:
                i=max(k for k,x in enumerate(R) if x is not None and x<j); e.append((i,D[j][:3],b[max(0,T[i][2]-10):T[i][2]+10]))
    return f,r['q'],o,e
if __name__=='__main__':
    from multiprocessing import Pool; import pickle
    L=[f for f in sorted(glob.glob('/tmp/wt-push2/gabc/op-g28*.gabc')) if pg(f)]
    with Pool(3) as p: A=p.map(one,L,chunksize=4)
    pickle.dump(A,open('/tmp/qc/g28/un28.pkl','wb')); print(sum(len(a[2]) for a in A),sum(len(a[3]) for a in A))
    c=collections.Counter()
    for f,q,o,e in A:
        for i,x in o: c['liq' if re.search(r'\][~<>]|\[.[~<>]\]',x) else 'other']+=1
    print(c)
