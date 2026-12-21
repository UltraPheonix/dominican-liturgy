import sys,datetime,re
from tab import load,secs
a,b=sys.argv[1:3]; w=int(sys.argv[3]) if len(sys.argv)>3 else 34
SK=re.compile(r'^(℟\. Amen|Benedictio)')
d=datetime.date.fromisoformat(a)
while str(d)<=b:
    r=load(str(d)); print('==',d,d.strftime('%a'),r['t'])
    for s,B in secs(r.get('M',[])):
        if s=='Incipit': continue
        B=[re.sub('Psalmus ','Ps ',x)[:w] if not x.startswith('HYM') else x[:200] for x in B if not x.startswith('{')]
        if s.startswith('Lectio'): B=[x for x in B if not x.startswith('℟. Amen')]
        if s=='Invitatorium': B=B[:1]
        print('  %s: %s'%(s,' | '.join(B)))
    o=secs(r.get('L',[]))
    for s,B in secs(r.get('V',[])):
        if s in('Psalmi','Capitulum','Hymnus') or s.startswith('Resp') : print('  V',s,' | '.join(re.sub('Psalmus ','Ps ',x)[:w] if not x.startswith('HYM') else x[:230] for x in B))
    for s,B in o:
        if s in('Psalmi','Capitulum','Hymnus','Versus ante Laudes'): print('  L',s,' | '.join(re.sub('Psalmus ','Ps ',x)[:w] if not x.startswith('HYM') else x[:230] for x in B))
    d+=datetime.timedelta(1)
