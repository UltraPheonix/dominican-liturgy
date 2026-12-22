import datetime,re,collections
from s import Day
G=collections.OrderedDict()
d=datetime.date(2027,4,3)
while d<=datetime.date(2027,6,30):
    N=Day('new',str(d))
    for h in('Prima','Tertia','Nona','Completorium'):
        for r in N.D['h'][h]:
            t=N.g(r[0])
            if '<h>Hymnus' in t:
                t=re.sub(r'\s+',' ',re.sub('<.*?>',' ',re.sub(r'\n\s*\n','@@',t))); st=[x.strip() for x in t.split('@@') if len(x)>40]
                k=(h if h in('Completorium',) else 'Horae', ' + '.join(re.sub(r'\W+',' ',x)[:14]+'.'+' '.join(re.sub(r'\W+',' ',x).split()[3:7]) for x in st[(4 if h=='Prima' else 2 if h!='Completorium' else 0):]))
                G.setdefault(k,collections.OrderedDict()).setdefault(str(d)[5:],[]).append(h[0])
    d+=datetime.timedelta(1)
for k,v in G.items():
    print(k[0],'|',k[1][:260]); print('     ',' '.join(x+':'+''.join(y) for x,y in v.items())[:700])
