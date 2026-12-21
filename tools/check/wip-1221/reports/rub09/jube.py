"""Every lesson: Jube domne (choir) / Jube Domine (alone), Benedictio, Amen, Tu autem, Deo gratias (XXXVI ff., p. 294-295)."""
from load import *
from collections import Counter
c=Counter();bad=[]
import json
A=json.load(open('/tmp/qc/out/rub09/facts.json'))
for d in days():
    X=load(d)
    for h in('Matutinum','Prima','Completorium'):
        for r in rows(X,h):
            hd=head(r) or ''
            if not hd.startswith('Lectio'): continue
            t=[l for f,l in r];T=' '.join(t)
            tri='2027-03-25'<=d<='2027-03-27'; ds=d[5:]=='11-02'
            m=[]
            if h=='Matutinum' or (h=='Prima'):
                if 'Jube' not in T: m.append('Jube')
                if 'Benedictio.' not in T: m.append('Benedictio')
                if 'miserére nostri' not in T and 'miserere nostri' not in T: m.append('Tu autem')
                if 'Deo gr' not in T: m.append('Deo gratias')
            if m: bad.append((d,h,hd,m,A[d]['t'][:40]))
for b in bad: print(b)
print(len(bad))
