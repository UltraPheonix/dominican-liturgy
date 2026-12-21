"""Order of the Memoriæ (§ XXXIII) at Lauds and Vespers."""
import sys;sys.path.insert(0,'/tmp/qc/out/rub09')
from mem import *
SOLK=['conceptionis immac','joseph','assumptionis','octava s. augustini','p. n. domin','omnium sanct','petri et pauli','p. n. franc','rosarii','thomae aquin','catharinae senen']
def cls(h,d,where):
    n=na(re.sub(r'^Memoria ','',h));n0=n
    if 'officium' in n: return 6
    if n.startswith('feriae'): return 5
    if n.startswith('dominicae'): return 3
    if 'octava' in n:
        if 'andreae' in n or 'vincentii mart' in n: return 9 if 'diei' not in n else 4
        if any(k in n for k in SOLK): return 2
        if 'diei' in n: return 2.5 if False else 4
        return 4
    if n.startswith('de cruce'): return 10
    if n.startswith(('de b. maria','de beata')): return 11
    if n in('','de s. stephano','de s. joanne','de ss. innocentibus','de octava die s. joannis evangelistae','de octava die ss. innocentium'): return None
    # a feast: of today or tomorrow (principal) or a Memoria / three lessons
    m=[r for k in(d[5:],nxt(d)[5:]) for t,r in CAL.get(k,[]) if na(t)[:12]==n[:12]]
    if m and m[0] in('Memoria',): return 8
    if m and m[0]=='Tres Lectiones': return 7
    return 1
bad=0
for d in DD:
    for h in('Laudes','Vespera'):
        L=[(cls(m['h'],d,h),m['h'][8:44]) for m in A[d][h]['mem']]
        c=[x for x,_ in L if x is not None]
        if c!=sorted(c): bad+=1;print(d,h,A[d]['t'][:38],'|',[(x,y) for x,y in L])
print(bad)
