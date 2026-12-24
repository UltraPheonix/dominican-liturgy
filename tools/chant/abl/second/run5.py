import sys; sys.path.insert(0,'/tmp/qc/abl'); import run4 as R4; from run4 import *
W='/tmp/qc/abl/clip/'; os.makedirs(W,exist_ok=True); J={}
def clip(i,a,z,upto=None,frm=None):
    s=open('/tmp/wt-push2/gabc/%s.gabc'%i,encoding='utf-8').read(); h,_,b=s.partition('%%\n')
    if upto: 
        k=b.find(upto); assert k>0,(i,upto); b=b[:k]
    p=W+i+'.gabc'; open(p,'w',encoding='utf-8').write(h+'%%\n'+b); J[p]=(a,z)
for i in ('abhominibus','calicem','cenantibus','considerabam','cumhis','custodi'): clip('op-hv-'+i,75,79)
clip('op-pange-iii',72,73,' 2. '); clip('op-pange-vi',72,73,' 2. '); clip('op-pange-v',73,73,' 2. '); clip('op-tantum-iii',72,72); clip('op-lit-1',275,277)
if __name__=='__main__':
    with Pool(4) as po: po.starmap(page,[(1,p) for p in sorted({q for a,z in J.values() for q in range(a,z+1)})])
    out=[]
    for f,(a,z) in J.items():
        RR.PG[f]=(a,z); g,r,o=one(f); o=[x for x in o if not(x[0]=='page' and x[4]>=12)]; S=[s for p in range(a,z+1) for s in page(1,p)]
        d=cmpb(f,r,S); out.append((f,(a,z),{k:r[k] for k in ('T','G','D','R','q','b')},o,d)); print(os.path.basename(f)[:-5],len(r['G']),'%.3f'%r['q'],[(x[0][0],chr(97+x[4]),x[1]) for x in o][:12],d[:6])
    pickle.dump(out,open('/tmp/qc/abl/d.pkl','wb'))
