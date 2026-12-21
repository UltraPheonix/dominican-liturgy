import sys;sys.path.insert(0,'/tmp/qc/out/part09a')
from ft import *
from pr import rng
T=collections.OrderedDict()
for d in days():
    F=feats(load(d),'Completorium');g=dict()
    for k,v in F: g.setdefault(k,v)
    ps=[v for k,v in F if k=='ps'];a=re.search('«(.*?)»',' '.join(ps))
    nums=' '.join(re.sub('«.*?»|\+','',x).strip() for x in ps)
    T.setdefault('1ANT '+(a.group(1) if a else 'none')+' / '+nums,[]).append(d)
    T.setdefault('2RESP '+g.get('Responsorium','-')[:22]+(' ALL' if 'Allel' in g.get('Responsorium','') else ''),[]).append(d)
    T.setdefault('3HYMN '+g.get('hymn','-')[:24]+' … '+g.get('hymn.ult','')[:44],[]).append(d)
    T.setdefault('4V '+g.get('V.hymn','-')[:40],[]).append(d)
    T.setdefault('5NUNC '+g.get('Canticum: Nunc dimittis','-')[:46],[]).append(d)
    T.setdefault('6PRECES '+('yes' if 'row:Preces' in g else 'no'),[]).append(d)
    T.setdefault('7ORAT '+g.get('Oratio','-')[:40],[]).append(d)
    T.setdefault('8SALVE '+('yes' if 'Salve Regina' in g else 'no'),[]).append(d)
    T.setdefault('9INC '+g.get('Incipit','-')[:60]+' CAP '+g.get('Capitulum','-')[:20],[]).append(d)
for k,v in sorted(T.items()): print(k,'|',len(v),'|',rng(v)[:330])
