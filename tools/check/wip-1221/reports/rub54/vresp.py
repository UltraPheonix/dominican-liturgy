from compall import *
g=defaultdict(list)
for d in dates():
    x=day(d); n=d+T1
    if x.src!='b24a' or n>D.date(2027,12,31) or day(n).src!='b24a': continue
    w=winner(d); who=d if w=='prec' else n
    has=[hd for hd,ls in blocks(x,'Vespera') if hd.startswith('Responsorium')]
    c=cls(who)
    g[(w,c,bool(has))].append(d)
for k,v in sorted(g.items()): print(k,len(v),[str(q)[2:] for q in v[:12]])
