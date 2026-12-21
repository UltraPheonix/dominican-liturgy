exec(open('/tmp/p9/harn.py').read().split("d=datetime.date(2027,5,2)")[0])
import datetime
for dd in (10,11):
    d=datetime.date(2027,1,dd); print(dd,[ (c['title'],c['rank']) for c in G['ECAL'].get(d,[])], G['hard_proper'](d), G['season'](d), G['key9'](d))
print([ (c['title'],c['rank']) for c in G['CAL'].get('01-10',[])])
