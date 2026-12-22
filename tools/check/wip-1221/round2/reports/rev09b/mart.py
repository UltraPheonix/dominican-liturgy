import re,glob,os,sys
from s import Day
sys.stdout.reconfigure(line_buffering=True)
out=[]
for f in sorted(glob.glob('/tmp/qc/out/r09a/D2p1/data/office1909/2027/*.json')):
    d=os.path.basename(f)[:5]
    T={}
    for w in('new','live'):
        D=Day(w,'2027-'+d)
        for r in D.D['h'].get('Prima',[]):
            t=D.g(r[0])
            if re.search('Luna|Martyrolog',t[:400]):
                T[w]='\n'.join(x for x in t.split('\n') if '<n>' not in x); break
    out.append((d,T.get('new'),T.get('new')==T.get('live')))
open('mart.txt','w').write('\n\n'.join('%s same=%s\n%s'%o for o in out))
print(sum(o[2] for o in out),len(out),sum(len(o[1] or '') for o in out))
