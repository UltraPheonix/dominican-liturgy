"""Preces, Alleluias, doxologies, Compline by season."""
from t1 import *
from load import load,rows,na,head,lines,txt
import datetime
def txtall(D,h): return [(f,l) for r in rows(D,h) for f,l in r]
def concl(d): # rank of the Office at Vespers for Compline
    pass
F2={}
def fail(k,d,m): F2.setdefault(k,[]).append((d,m))
from collections import Counter
comp=Counter();cl={}
for d in D:
    o=A[d];t=o['t'];r=rank(t);X=load(d);sun=dt(d).weekday()==6
    P=o['Prima'];C=o['Completorium']
    pp='preces' in P;pc=any('Kyri' in l for f,l in txtall(X,'Completorium'))
    feria=r=='tempus' and not sun
    insol=any(a<=d<=b for a,b in(('2026-12-08','2026-12-15'),('2027-03-07','2027-03-14'),('2027-03-19','2027-03-26'),('2027-04-30','2027-05-13'),('2027-06-29','2027-07-06'),('2027-08-04','2027-08-11'),('2027-08-15','2027-08-22'),('2027-08-28','2027-09-04'),('2027-10-03','2027-10-11'),('2026-11-01','2026-11-08'),('2027-11-01','2027-11-08'),('2027-12-08','2027-12-15'),('2027-05-16','2027-06-03'),('2026-12-25','2027-01-01'),('2027-12-25','2027-12-31'),('2027-03-28','2027-04-04')))
    e=(r in('simplex','tres lectiones','infra octavam simplicem') or feria) and not sun and not insol
    if pp!=e: fail('P1 Preces at Prime (XXXIX.4, XIII, XIV.4, XXI.3)',d,('site',pp,'rule',e,t))
    # ferial Preces at the other Hours
    ferH=[h for h in('Laudes','Tertia','Sexta','Nona','Vespera') if o[h].get('preces_fer')]
    if ferH or feria: fail('P2 ferial Preces (list) (XXXIX.1-3)',d,(ferH,t))
    # Compline
    k=(na(C.get('hym') or '')[:22],na(C.get('dox') or '')[:22],na((C.get('rb') or ['-'])[0])[:26],na((C['psant'][0] or ['-'])[0])[:32],na((C.get('canant') or ['-'])[0])[:30],pc)
    cl.setdefault(k,[]).append(d)
print('COMPLINE KINDS')
for k,v in cl.items(): print(len(v),k,v[:6],'…',v[-3:])
for k,v in F2.items():
    print('\n###',k,len(v))
    for d,m in v: print('  ',d,str(m)[:200])
