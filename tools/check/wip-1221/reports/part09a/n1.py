import sys,re
sys.path.insert(0,'/tmp/qc/out/part09a')
from load import *
for d in days(*sys.argv[1:3]):
    D=load(d);o=[]
    n=0
    for r in D['h'].get('Matutinum',[]):
        L=lines(txt(D,r[0]));hd=head(L) or ''
        if re.match(r'Lectio i+v?j?$|Lectio (j|ij|iij)$',hd):
            b=[re.sub('<.*?>','',l) for f,l in L if 'c' not in f and not l.startswith('<h>') and l.strip()]
            b=[x for x in b if not re.match(r'Benedictio\.|℟\.|Tu autem|℣\.',x)]
            o.append(' / '.join(x[:48] for x in b[:3]))
    print(d,datetime.date.fromisoformat(d).strftime('%a'),(D.get('t') or [''])[0][:38],'||',' || '.join(o)[:230])
