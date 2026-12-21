"""Prime: Pretiosa — Gospel or Constitutions, day by day (p. 25-27, 300)."""
from load import *
import json
A=json.load(open('/tmp/qc/out/rub09/facts.json'));out={}
from t1 import rank
for d in days():
    X=load(d);k='-'
    for r in rows(X,'Prima'):
        hd=head(r) or ''
        T=' '.join(l for f,l in r)
        if hd in('Lectio','Evangelium'):
            k='EV: '+(re.search(r'secúndum (\w+\.?( ?Cap\. ?\d+)?)',T).group(0) if re.search(r'secúndum (\w+\.?( ?Cap\. ?\d+)?)',T) else '?') if 'Evang' in T and 'Constitutiónibus' not in T and 'Constitutionibus' not in T else 'CONST'
            break
    out.setdefault((rank(A[d]['t']),k[:2]),[]).append((d,k))
for a,b in sorted(out.items()): print(a,len(b),[x[0] for x in b[:12]])
