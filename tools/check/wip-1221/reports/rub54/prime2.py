from mat import *
g=defaultdict(list)
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    b={}
    for hd,ls in blocks(x,'Prima'): b.setdefault(hd,[l for f,l in ls if not l.startswith('<n>') and 'n' not in f and l.strip()])
    cap=nk(' '.join(b.get('Capitulum',[])))[:30]
    ora=[nk(l)[:26] for l in b.get('Oratio',[]) if not l.startswith('<r>') and nk(l)!='oremus']
    pre='REG' if 'Lectio de Regula' in b else 'EV' if ('Evangelium' in b or 'Lectio de Evangelio' in b) else 'LX' if 'Lectio' in b else '-'
    ev=''
    for k in('Evangelium','Lectio de Evangelio','Lectio'):
        if k in b: ev=' '.join(re.sub('<.*?>','',l) for l in b[k])[:60]; break
    sy='Q' if 'Symbolum Athanasianum' in b else ''
    g[(cls(d),season(d) if cls(d) in('SUN',) else '',cap,ora[0] if ora else '',pre,sy)].append((d,ev))
for k,v in sorted(g.items(),key=lambda q:str(q[0])): print(k,len(v),[str(q[0])[2:] for q in v[:6]])
