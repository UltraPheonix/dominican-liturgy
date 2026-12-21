# s.py DATE HOUR [from-regex] [n lines] : the Hour with line numbers, psalms cut
import sys; from L import *
D=day(sys.argv[1]); print(D.get('t'))
for h in sys.argv[2].split(','):
    H=[x for x in HR if x.lower().startswith(h.lower())][0]; print('##',H)
    t=hour(D,H).split('\n'); rx=re.compile(sys.argv[3]) if len(sys.argv)>3 else None; n=int(sys.argv[4]) if len(sys.argv)>4 else 9999; on=not rx; k=0
    for i,l in enumerate(t):
        if rx and rx.search(na(l)): on=True; k=0
        if on: print(i,l[:260]); k+=1
        if rx and k>=n: on=False
