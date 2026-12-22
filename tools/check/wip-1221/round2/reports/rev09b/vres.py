# responsory verses at I Vespers/Matins in Paschal time that end in alleluia although the page has none? list all vesper responsories
import datetime,re
from s import Day
d=datetime.date(2027,4,4)
while d<=datetime.date(2027,6,29):
    N=Day('new',str(d))
    for r in N.D['h']['Vespera']:
        t=N.g(r[0])
        if '<h>Capitulum' in t and '℣.' in t:
            L=[re.sub('<.*?>','',l) for l in t.split('\n') if '<n>' not in l and re.match(r'^(⟦\w+⟧)?<r>(℟|℣)',l)]
            print(str(d)[5:],' / '.join(l[:44]+('…'+l[-30:] if len(l)>74 else l[44:]) for l in L if 'Deo grátias' not in l)[:420])
    d+=datetime.timedelta(1)
