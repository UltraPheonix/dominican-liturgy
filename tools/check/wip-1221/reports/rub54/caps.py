from compall import *
def first(x,h,hd0):
    for hd,ls in blocks(x,h):
        if hd==hd0:
            for f,l in ls:
                t=nk(l)
                if hd0=='Hymnus' and '<br>' in l: return t[:34]
                if hd0=='Capitulum' and not l.startswith('<n>') and len(t)>30: return t[:34]
    return '-'
g=defaultdict(list)
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    c=cls(d)
    if c in('FER','FERM','FERP','VIG','SUN','SUN1','SUN2'):
        for h in('Matutinum','Laudes','Tertia','Sexta','Nona'):
            g[(h[:4],c if c.startswith('SUN') else 'FER',season(d),first(x,h,'Hymnus') if h in('Matutinum','Laudes') else '',first(x,h,'Capitulum') if h!='Matutinum' else '')].append(str(d)[2:])
    else:
        # feasts: the chapter of Terce = Lauds
        a,b=first(x,'Laudes','Capitulum'),first(x,'Tertia','Capitulum')
        if a!=b: g[('TERCE!=LAUDS','','',a,b)].append(str(d)[2:]+' '+x.title[:20])
for k,v in sorted(g.items()): print(k,len(v),v[:5])
