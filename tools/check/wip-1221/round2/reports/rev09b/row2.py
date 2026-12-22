# row.py new|live MM-DD HOURS REGEX : full rows (la + en) whose Latin matches
import sys,re
from s2 import Day
w,d,hs,rx=sys.argv[1:5]; D=Day(w,'2027-'+d)
print(list(D.D['h'].keys()) if hs=='?' else '')
for h in (D.D['h'] if hs in('?','*') else hs.split(',')):
    for i,r in enumerate(D.D['h'].get(h,[])):
        t=D.g(r[0])
        if re.search(rx,t): print('##',d,h,i,r); print(t[:1800]); print('--EN'); print((D.g(r[1]) if len(r)>1 and r[1] else '(none)')[:1800])
