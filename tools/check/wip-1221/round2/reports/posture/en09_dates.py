import sys; sys.path.insert(0,'/tmp/qc/out/posture')
from lib import *
OWN=re.compile(r'^⟦\w+⟧<n>.*⟨\w+⟩</n>$|^⟦\w*⟧<n>In choir \(Cær|Benedíctio Dei|May the blessing|super vos|upon you|noster, secreto|Our Father, sil|Credo in Deum, sec|believe in God, sil')
D=collections.Counter()
for (dt,d,X),(d2,e,Y) in zip(days('1909'),days('1909','/tmp/wt-live')):
    for h in Y:
        n=[y for a,b in X[h] for y in (b or a) if not OWN.search(y)]; o=[y for a,b in Y[h] for y in (b or a) if not OWN.search(y)]
        k=sum(1 for p,q in zip(n,o) if p!=q)
        if k or len(n)!=len(o): D[dt+' '+h]+=k
print(sum(D.values()),'English lines on',len({x[:10] for x in D}),'days:',' '.join(sorted({x[:10] for x in D})))
