import sys,re,datetime
from tab import load,secs
a,b=sys.argv[1:3]; d=datetime.date.fromisoformat(a)
while str(d)<=b:
    r=load(str(d)); print(d,d.strftime('%a'),r['t'][:60])
    for h in 'MLV':
        for s,B in secs(r.get(h,[])):
            for x in B:
                if x.startswith('HYM'):
                    q=x.split(' // '); print('   ',h,q[0][4:34],'|',' || '.join(y[:48] for y in q[2:]))
    d+=datetime.timedelta(1)
