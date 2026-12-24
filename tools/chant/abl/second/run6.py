import sys; sys.path.insert(0,'/tmp/qc/abl'); import run as RR; from run import *; from cbars import cmpb
J={}
for f in sorted(glob.glob('/tmp/wt-push2/gabc/op-ten-h-l0[4-9].gabc')):
    m=re.search(r'pp?\. (\d+)-(\d+)',open(f,encoding='utf-8').read()); J[f]=(int(m[1]),int(m[2]))
if __name__=='__main__':
    with Pool(4) as po: po.starmap(page,[(1,p) for p in sorted({q for a,z in J.values() for q in range(a,z+1)})])
    out=[]
    for f,(a,z) in J.items():
        RR.PG[f]=(a,z); g,r,o=one(f); o=[x for x in o if not(x[0]=='page' and x[4]>=12)]; S=[s for p in range(a,z+1) for s in page(1,p)]
        d=cmpb(f,r,S); out.append((f,(a,z),{k:r[k] for k in ('T','G','D','R','q','b')},o,d)); b=r['b']; T=[t for t in r['T'] if t[0]=='n']
        print(os.path.basename(f)[:-5],(a,z),len(r['G']),'%.3f'%r['q'],[(x[0][0]+chr(97+x[4]),b[max(0,T[x[1]][2]-10):T[x[1]][2]+6]) for x in o][:16]); print('   ',d)
    pickle.dump(out,open('/tmp/qc/abl/e.pkl','wb'))
