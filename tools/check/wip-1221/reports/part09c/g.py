# g.py REGEX HOURS|- FROM TO [ctx]  : find accent-free text in Hours; prints date hour and context
import sys; from L import *
rx=re.compile(sys.argv[1]); hs=HR if sys.argv[2]=='-' else [h for h in HR if any(h.lower().startswith(x.lower()) for x in sys.argv[2].split(','))]
c=int(sys.argv[5]) if len(sys.argv)>5 else 60
for d in dates(sys.argv[3],sys.argv[4]):
    D=day(d)
    for h in hs:
        t=na(hour(D,h))
        for m in rx.finditer(t): print(d,h[:4],'…'+t[max(0,m.start()-c):m.end()+c])
