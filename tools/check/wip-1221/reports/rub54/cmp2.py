from psal import *
g=defaultdict(list)
def comp(x):
    o={}
    for hd,ls in blocks(x,'Completorium'): o.setdefault(hd,[l for f,l in ls if not l.startswith('<n>') and 'n' not in f])
    return o
if __name__=='__main__':
    for d in dates():
        x=day(d); n=d+T1
        if x.src!='b24a' or n>D.date(2027,12,31) or day(n).src!='b24a': continue
        v,l,m=orat_vesp_winner(d); w='prec' if v==l and v!=m else 'seq' if v==m and v!=l else expected(d)[0]
        if w=='cap': w='seq'
        who=d if w=='prec' else n
        o=comp(x); rb=o.get('Responsorium breve') or o.get('Responsorium') or []
        r=re.sub('<.*?>','',rb[0])[3:38] if rb else 'NONE'; al='ALL' if rb and 'llel' in rb[0] else '-'
        nd=[re.sub('<.*?>','',q)[5:40] for q in o.get('Canticum: Nunc dimittis',[]) if q.startswith('<r>Ant')]
        ps=[re.sub('<.*?>','',q)[5:35] for q in o.get('Psalmi',[]) if q.startswith('<r>Ant')]
        hy=[re.sub('<br>.*','',q)[:30] for q in o.get('Hymnus',[]) if '<br>' in q]
        g[(season(d),r,al,nd[0] if nd else 'NONE',hy[0] if hy else 'NONE')].append((d,cls(who),ps[0] if ps else ''))
    for k,v in sorted(g.items(),key=lambda q:(str(q[0]))):
        from collections import Counter
        print(k,len(v),dict(Counter(q[1] for q in v)),[str(q[0])[2:] for q in v[:5]] if len(v)<6 else '')
