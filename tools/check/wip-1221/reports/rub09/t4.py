"""Alleluia from Septuagesima to Holy Saturday (must be absent) and in Paschaltide (must be on every antiphon, versicle, responsory) (II)."""
from load import *
import json
A=json.load(open('/tmp/qc/out/rub09/facts.json'))
from t1 import rank
print('--- Septuagesima to Good Friday: Alleluia in what is said')
for d in days('2027-01-24','2027-03-26'):
    X=load(d)
    for h in H:
        for r in rows(X,h):
            hd=head(r)
            if hd in('Martyrologium',): continue
            for f,l in r:
                if 'llel' in l and not l.startswith('<n>') and 'f' not in f:
                    print(d,h,hd,'|',f,re.sub(r'<[^>]+>','',l)[:150])
# eve: Vespers of Sat 23 Jan: no Alleluia after
