from psal import *
DOMP=('4','90','133')
print('--- Prime psalms')
g=defaultdict(list)
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    g[('FEST' if festive(d) else d.strftime('%a'),ptuple(x,'Prima'))].append(d)
for k,v in sorted(g.items(),key=lambda q:(q[0][0],-len(q[1]))): print(k[0],len(v),k[1],[f'{str(q)[2:]} {cls(q)}' for q in v[:6]] if len(v)<8 else '')
print('--- Compline')
for d in dates():
    x=day(d); n=d+T1
    if x.src!='b24a' or n>D.date(2027,12,31) or day(n).src!='b24a': continue
    v,l,m=orat_vesp_winner(d); w='prec' if v==l and v!=m else 'seq' if v==m and v!=l else None
    if w is None:
        e=expected(d)[0]; w='prec' if e=='prec' else 'seq'
    who=d if w=='prec' else n
    f=festive(who) and not cls(who)=='SUN1' 
    if cls(who).startswith('SUN') : f= who.weekday()==6 and w=='prec' and True
    if cls(who).startswith('SUN') and w=='seq': f=False
    s=ptuple(x,'Completorium')[:3]==DOMP
    if f!=s: print('COMPL',d,d.strftime('%a'),x.title[:30],cls(d),'->',day(n).title[:30],cls(n),'vesp',w,'exp dom',f,'site',ptuple(x,'Completorium')[:3])
