import sys;sys.path.insert(0,'/tmp/qc/out/part09a')
from ft import *
def rng(ds):
    ds=sorted(ds);out=[];s=p=None
    for x in ds:
        y=datetime.date.fromisoformat(x)
        if p and (y-p).days==1: p=y;continue
        if s: out.append((s,p))
        s=p=y
    if s: out.append((s,p))
    return ' '.join(str(a)[2:] if a==b else str(a)[2:]+'..'+str(b)[5:] for a,b in out)
if __name__=='__main__':
    T=collections.OrderedDict()
    for d in days():
        F=feats(load(d),'Prima');g=dict()
        for k,v in F: g.setdefault(k,v)
        R=g.get('Responsorium breve')
        v=re.search(r'℣\. (.{0,40}?)¦',R).group(1) if R else 'NO RESP'
        T.setdefault('V '+v+(' [cum All]' if R and 'Allel' in R else ''),[]).append(d)
        T.setdefault('CAP '+g.get('Capitulum','-')[:45],[]).append(d)
        T.setdefault('EXS '+('x' if any('Exsúrge' in v for k,v in F) else 'none'),[]).append(d)
        T.setdefault('ORAT '+g.get('Oratio','-')[:40],[]).append(d)
        T.setdefault('CONF '+('Confiteor' in g and 'yes' or 'in preces/none'),[]).append(d)
        T.setdefault('PRECES '+('yes' if 'row:Preces' in g else 'no'),[]).append(d)
        T.setdefault('SYMB '+('yes' if any('Symbolum' in v for k,v in F) else 'no'),[]).append(d)
        T.setdefault('HYMN '+g.get('hymn','-')[:20],[]).append(d)
    for k,v in sorted(T.items()): print(k,'|',len(v),'|',rng(v)[:700])
