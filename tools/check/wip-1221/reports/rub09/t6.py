"""Last strophe of the hymns at Prime, Terce, Sext, None and Compline, and the Prime responsory's verse, day by day in runs."""
import json
from load import na
A=json.load(open('/tmp/qc/out/rub09/facts.json'))
prev=None;run=[]
def sig(d):
    o=A[d];g=lambda h:na(o[h].get('dox') or '-')[:44]
    v=na((o['Prima'].get('rb') or ['','','-'])[2] if len(o['Prima'].get('rb') or [])>2 else '-')[4:40]
    return (g('Prima'),g('Tertia'),g('Sexta'),g('Nona'),g('Completorium'),v)
def sh(s):
    a=s[0]; return 'all: '+a+' | V '+s[5] if len(set(s[:4]))==1 and s[4] in(a,) else 'Pr %s / T %s / S %s / N %s / C %s | V %s'%tuple(x[:34] for x in s)
S=None;st=None
for d in sorted(A):
    s=sig(d)
    if s!=S:
        if S: print(st,'→',last,sh(S))
        S=s;st=d
    last=d
print(st,'→',last,sh(S))
