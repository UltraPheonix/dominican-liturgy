"""XV.1: the responsory with verse and Gloria Patri after the Chapter at I Vespers of a Duplex or Totum Duplex kept 'ab Antiphona'; none when 'a Capitulo' of a Duplex/Simplex (Ordo 1913: 'sine R.')."""
import sys;sys.path.insert(0,'/tmp/qc/out/rub09')
from conc import *
from collections import Counter
c=Counter();L=[]
for d in DD[:-1]:
    n=nxt(d);o=site(d);x=A[d]['Vespera'];cap=' '.join(x.get('caplines') or [])
    has='Glória Patri' in cap
    if o[0]=='sequ' and LV[n]>=30 or o[0]=='?' and LV[n]>=40:
        own=o[1]=='Y' or LV[n]>=40
        e= own
        c[(own,has)]+=1
        if has!=own: L.append((d,o[:2],A[d]['t'][:40],'->',A[n]['t'][:46],'own antiphon',own,'responsory',has))
    elif has: c[('other',has)]+=1;L.append((d,o[:2],A[d]['t'][:40],'->',A[n]['t'][:46],'responsory',has))
print(c);[print(x) for x in L]
