import re
exec(open('/tmp/qc/out/part09a/final.py').read().split("W=[")[0])
for d in ('2027-04-05','2027-04-18','2026-12-05','2026-12-22','2027-02-17','2027-03-19','2027-07-26','2027-11-10','2027-12-22','2027-04-12','2027-03-20'):
    L=hr(d,'Matutinum').split('\n')
    b=[x.strip()[:75] for x in L if 'benedictio.' in N(x) or 'benedictio</' in N(x)]
    print(d,T[d].split('\n')[0][6:95]);print('    ',len(b),b[:3])
for d in ('2027-03-22','2027-03-23','2027-03-24','2027-05-15','2027-03-08','2027-03-20'):
    x=hr(d,'Prima');print(d,'Preces:',[k for k in ('<h>preces','vivet anima mea','repleatur os meum','erravi sicut ovis','adjutorium nostrum','confiteor') if k in N(x)],[y[:60] for y in x.split('\n') if '<h>' in y][-8:])
