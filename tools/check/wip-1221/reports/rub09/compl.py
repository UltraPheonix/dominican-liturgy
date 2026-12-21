"""Compline: on which evenings has ℟. In manus tuas the double Alleluia? Own count, 1909 sources only.
§ II; § XVI n. 2; § XX; § XXII n. 2, 5, 10; v1 p. 214 (pdf 300), p. 257 (343), p. 331 (417), p. 771 (857); v2 pdf 258;
Completorium 1911 pp. 7-8, 40, 42, 71; Ordo 1913 (18 Jan, 14 Dec, 28 Dec), Ordo 1916 (10 Dec, 28 Dec)."""
import sys; sys.path.insert(0,'/tmp/qc/out/rub09')
from t1 import *
from load import *
from t3d import rng
import datetime as DT
p=lambda d,n=1:(DT.date.fromisoformat(d)+DT.timedelta(n)).isoformat()
SOL=[('2026-11-01','2026-11-08','All Saints'),('2026-12-08','2026-12-15','Conception'),('2027-05-23','2027-06-03','Trinity, Corpus Christi'),('2027-06-29','2027-07-06','Peter and Paul'),('2027-08-04','2027-08-11','Dominic'),('2027-08-15','2027-08-22','Assumption'),('2027-08-28','2027-09-04','Augustine'),('2027-10-03','2027-10-10','Rosary'),('2027-10-04','2027-10-11','Francis'),('2027-11-01','2027-11-08','All Saints'),('2027-12-08','2027-12-15','Conception')]
T={d:rank(A[d]['t'])=='totum duplex' for d in A}
T['2028-01-01']=False
def rule(d,T=T):
    n=p(d)
    if '2027-03-28'<=d<='2027-04-02': return None,'no responsory in Easter week'
    if '2027-03-25'<=d<='2027-03-27': return None,'no responsory in the Triduum'
    if '2027-04-03'<=d<='2027-05-21': return True,'Paschaltide'
    if '2027-01-23'<=d<='2027-03-24': return False,'Septuagesima to Easter (from Compline of Saturday, p. 331)'
    if '2026-12-24'<=d<='2027-01-13' or d>='2027-12-24': return True,'Nativity to the octave day of the Epiphany'
    if d=='2026-12-12': return False,'Saturday, from the Chapter of Dominica III Adventus (§ XXII.5)'
    if T[d]: return True,'II Compline of a Totum Duplex'
    if T.get(n): return True,'I Compline of a Totum Duplex'
    for a,b,x in SOL:
        if a<=d<=b: return True,'solemn octave: '+x
    return False,''
site={}
for d in A:
    X=load(d);L=[l for q in rows(X,'Completorium') for f,l in q if '℟.br.' in l]
    site[d]=None if not L else ('In pace' in L[0],'llel' in L[0].lower())
if __name__=='__main__':
    Y={};N=[]
    for d in sorted(A):
        e,w=rule(d)
        if e: Y.setdefault(w,[]).append(d)
        elif e is False: N.append(d)
    al=sorted(x for v in Y.values() for x in v)
    print('WITH Alleluia',len(al),'| from today',len([d for d in al if d>='2026-12-21']));print(rng(al))
    for w,v in Y.items(): print(' ',w,len(v),':',rng(v))
    miss=[d for d in al if site[d] and not site[d][1]]
    print('\nMISSING on the site',len(miss),'from today',len([d for d in miss if d>='2026-12-21']),':',rng(miss))
    print('  of these with In pace:',rng([d for d in miss if site[d][0]]))
    print('has it, should not:',[d for d in N if site[d] and site[d][1]]);print('with it already:',rng([d for d in al if site[d] and site[d][1]]))
    # corrected calendar (report item 10, 8)
    T2=dict(T)
    for d,v in {'2027-06-15':0,'2027-06-17':1,'2027-09-12':1,'2027-10-20':1,'2027-11-14':1,'2027-12-17':1,'2027-04-07':0}.items(): T2[d]=bool(v)
    a2=[d for d in sorted(A) if rule(d,T2)[0]]
    print('\nif the calendar is corrected: added',rng(set(a2)-set(al)),'| dropped',rng(set(al)-set(a2)))
