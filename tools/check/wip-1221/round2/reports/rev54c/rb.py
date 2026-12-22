from lib import *
import sys
# rb.py DATE HOUR : rubrics only (la), with position; option all
s,h=sys.argv[1:3]; full=len(sys.argv)>3
D=day(s)
for i,r in enumerate(D['h'][h]):
    for L in T(D,r[0]).split('\n'):
        if '<n>' in L or full: print(i,L[:int(sys.argv[3]) if full else 600])
