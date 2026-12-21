import sys,datetime
from tab import load,secs
a,b=sys.argv[1:3]; hs=sys.argv[3] if len(sys.argv)>3 else 'LV'; w=int(sys.argv[4]) if len(sys.argv)>4 else 60
d=datetime.date.fromisoformat(a)
while str(d)<=b:
    r=load(str(d)); print('==',d,d.strftime('%a'),r['t'])
    for h in hs:
        o=[]
        for s,B in secs(r.get(h,[])):
            if s.startswith('Canticum: ') or s=='Oratio' : o.append(' '.join(x[:w] for x in B if not x.startswith('Canticum')))
            if s.startswith('Memoria'): o.append('\n      + '+s+': '+' | '.join(x[:w] for x in B))
        print('  ',h,' || '.join(o))
    d+=datetime.timedelta(1)
