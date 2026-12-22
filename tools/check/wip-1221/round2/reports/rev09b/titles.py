import datetime,sys
from s import Day
d=datetime.date(2027,3,28)
while d<=datetime.date(2027,6,30):
    n=Day('new',str(d)).D['t']; l=Day('live',str(d)).D['t']
    print(d.strftime('%m-%d %a'),' / '.join(n)[:150], '' if n==l else '   <<< '+' / '.join(l)[:120]); d+=datetime.timedelta(1)
