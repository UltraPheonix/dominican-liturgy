import datetime,collections
from s import Day
c=collections.OrderedDict()
d=datetime.date(2027,3,28)
while d<=datetime.date(2027,6,30):
    N=Day('new',str(d)); k=[]
    for h in ['Laudes','Prima','Vespera','Completorium']:
        t=[l for r in N.D['h'][h] for l in N.g(r[0]).split('\n') if 'Benedicámus Dómino' in l and '<n>' not in l]
        k.append(' | '.join(x.replace('⟦s⟧','').replace('<r>℣.</r> ','') for x in t))
    c.setdefault(tuple(k),[]).append(str(d)[5:]); d+=datetime.timedelta(1)
for k,v in c.items(): print(len(v),' '.join(v)); print('   ',k)
