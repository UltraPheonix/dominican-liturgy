"""words of one Office that neither its own readings nor the other book's readings support as a pair"""
import pickle,re,glob,json,sys,collections,os
sys.argv=['x','1909']; src=open('/tmp/qc/tri/tri.py').read().split('# the site')[0]
def pairs(R):
    c='/tmp/qc/tri/pairs_%s.pkl'%R
    if os.path.exists(c): return pickle.load(open(c,'rb'))
    ns={}; exec(src.replace("R=sys.argv[1]","R='%s'"%R),ns); pickle.dump((ns['P'],dict(ns['V'])),open(c,'wb')); return ns['P'],dict(ns['V'])
P9,V9=pairs('1909'); P4,V4=pairs('1954')
for R in ('1909','1954'):
    B,V=pickle.load(open('/tmp/qc/tri/%s.pkl'%R,'rb')); own=[]; O=P4 if R=='1909' else P9; OV=V4 if R=='1909' else V9
    n=collections.Counter()
    for (a,p,q),v in B.items():
        other=((p,a) in O) or ((a,q) in O); seen=v[1]>0 or OV.get(a,0)>0
        n[('other book has the pair' if other else 'no pair anywhere','word known' if seen else 'word never seen')]+=1
        if not other: own.append((seen,a,p,q,v))
    print(R,len(B),n); pickle.dump(own,open('/tmp/qc/tri/left_%s.pkl'%R,'wb'))
