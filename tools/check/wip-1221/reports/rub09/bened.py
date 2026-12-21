"""Benedicamus Domino in Paschaltide at Lauds and Vespers: double Alleluia on Sundays, Simplex feasts and above (§ XIII.3, XIV.3, XVII.8, v1 pdf 569)."""
import sys; sys.path.insert(0,'/tmp/qc/out/rub09')
from load import *
from t3d import rng
R={}
for d in days():
    X=load(d)
    for h in('Laudes','Vespera'):
        L=[l for q in rows(X,h) for f,l in q if 'Benedicámus Dómino' in l and l.startswith('<r>')]
        if not L: R.setdefault((h,'none'),[]).append(d);continue
        n=max(l.lower().count('llel') for l in L)
        R.setdefault((h,n),[]).append(d)
for k,v in sorted(R.items(),key=str): print(k,len(v),rng(v)[:900])
