from lib import *
import datetime
N=json.load(open('/tmp/wt-r54/tools/office/b24/natalis24.json'))
d=datetime.date(2026,12,22)
while d<=datetime.date(2027,12,31):
    s=str(d); D=day(s)
    o=[]
    for h in('Matutinum','Vespera','Laudes'):
        t='\n'.join(rows(D,h))
        if 'Hódie lætus' in t: o.append(h[:4]+' H')
        elif 'sacrátus<br> Sóbrius' in t: o.append(h[:4]+' s')
    if o:
        ti=D.get('t') or D.get('title') or ''
        print(s,o,str(ti)[:60],'|',str(N.get('days',N).get(s[5:],{}))[:130] if 'Matu H' in o else '')
    d+=datetime.timedelta(1)
