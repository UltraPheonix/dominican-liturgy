from mat import *
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    L,R=lessons(x)
    for hd,ls in L:
        t=[l for f,l in ls if not l.startswith('<n>')]
        j='\n'.join(t)
        if re.search(r'In illo témpore|Et réliqua',j) :
            if not re.search(r'[Ll][ée]ctio sancti Evang',j): print('no title',d,x.title[:30],hd,[re.sub('<.*?>','',q)[:60] for q in t if not re.search('Jube|Amen|Bened',q)][:3])
            if not re.search(r'Hom[ií]l[ií]a|Sermo|Comment|Expos',j): print('no homily',d,x.title[:30],hd)
            m=re.search(r'Cap\.? ?([\d-]+)',j)
            if not m: print('no cap',d,x.title[:30],hd)
