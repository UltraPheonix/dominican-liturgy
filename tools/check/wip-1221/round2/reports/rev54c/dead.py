from lib import *
import hashlib
A={}
for s in ('2027-02-04','2027-07-12','2027-09-06','2027-11-10'):
    D=day(s); L=[(T(D,r[0]),T(D,r[1])) for r in D['h']['Defunctorum']]
    A[s]=L; print(s,D['t'],len(L),hashlib.md5(json.dumps(L).encode()).hexdigest()[:8], list(D['h']))
