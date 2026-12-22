import datetime,re,collections
from s import Day
d=datetime.date(2027,4,4)
while d<=datetime.date(2027,6,30):
    N=Day('new',str(d));L=Day('live',str(d)); o=[]
    for h in('Matutinum','Vespera'):
        f=lambda D:' '.join(re.findall(r'Psalmus (\d+)',' '.join(l for r in D.D['h'][h] for l in D.g(r[0]).split('\n') if l.startswith('<r>Psalmus') or '<r>Psalmus' in l)))
        a,b=f(N),f(L); o.append(h[0]+': '+a+('' if a==b else '  [live '+b+']'))
    print(str(d)[5:],d.strftime('%a'),N.D['t'][0][:22],'|',' | '.join(o)); d+=datetime.timedelta(1)
