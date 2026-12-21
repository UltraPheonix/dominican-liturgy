exec(open('/tmp/qc/out/rub54/scan.py').read())
import re,sys
def go(rx,a,b,w=250):
    for n in range(a,b):
        k=re.sub(r'\s+',' ',na(pt(n)))
        for m in re.finditer(rx,k): print(n,'|',k[max(0,m.start()-80):m.start()+w]); print()
