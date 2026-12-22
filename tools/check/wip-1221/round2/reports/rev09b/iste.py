import datetime,re
from s import Day
d=datetime.date(2027,3,28)
while d<=datetime.date(2027,6,30):
    N=Day('new',str(d)); o=[]
    for h in('Matutinum','Laudes','Vespera'):
        for r in N.D['h'][h]:
            t=re.sub('<br>',' ',N.g(r[0])); 
            if '<h>Hymnus' in t:
                t=re.sub('<.*?>','',t); st=[x.strip() for x in re.split(r'\n\s*\n',t.replace('Hymnus\n','',1)) if x.strip()]
                o.append(h[0]+': '+st[0][:(75 if 'Iste Conf' in st[0] else 26)].replace('\n',' ')+(' (%d)'%len([x for x in st if len(x)>20]))+'…'+[x for x in st if len(x)>20][-1][:36].replace('\n',' '))
    print(str(d)[5:],' | '.join(o)); d+=datetime.timedelta(1)
