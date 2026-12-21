from psal import *
g=defaultdict(list)
for d in dates():
    x=day(d); n=d+T1
    if x.src!='b24a' or n>D.date(2027,12,31): continue
    if day(n).src!='b24a': w='?'
    else:
        v,l,m=orat_vesp_winner(d); w='prec' if v==l and v!=m else 'seq' if v==m and v!=l else expected(d)[0]
    who=d if w=='prec' else n
    if day(who).src!='b24a': continue
    c=cls(who); f=festive(who)
    k=('II ' if w=='prec' else 'I ')+(c)+(' F' if f else '')+('' if f else ' '+d.strftime('%a') if c not in('SUN','SUN1','SUN2','TD') or w=='prec' else '')
    ps=ptuple(x,'Vespera'); g[(k,ps[:-1] if ps and 'Mari' in ps[-1] else ps)].append(d)
for k,v in sorted(g.items(),key=lambda q:(q[0][0],-len(q[1]))): print(k[0],len(v),' '.join(k[1]).replace(' ','·')[:60],[str(q)[2:]+' '+day(q).title[:16] for q in v[:4]] if len(v)<7 else '')
