"""XXXII.6: the same antiphon or versicle twice at one Hour (Office and Memoriæ from one Common)."""
import json,re
from load import na
A=json.load(open('/tmp/qc/out/rub09/facts.json'))
k=lambda s:re.sub(r'\W|alleluia','',na(re.sub(r'^(Ant\.|℣\.) ?','',s or '')))[:70]
n=0;V=0;out=[];vo=[]
for d in sorted(A):
    for h in('Laudes','Vespera'):
        x=A[d][h];L=[];W=[]
        if x.get('canant'): L.append(('OFFICE',k(x['canant'][0])))
        for a in x['psant']:
            if a: L.append(('PSALM',k(a[0])))
        for v in x['vers']:
            if v: W.append(('OFFICE',k(v[0])))
        for m in x['mem']:
            if m['ant']: L.append((m['h'][8:46],k(m['ant'][0])))
            if m['v']: W.append((m['h'][8:46],k(m['v'][0])))
        seen={}
        for w,a in L:
            if a in seen and w!='PSALM' and not(seen[a]=='PSALM' and w=='PSALM'): out.append((d,h,seen[a],w,a[:40]))
            seen.setdefault(a,w)
        seen={}
        for w,a in W:
            if a in seen: vo.append((d,h,seen[a],w,a[:30]))
            seen.setdefault(a,w)
print('ANT',len(out),len({x[0] for x in out}));[print('  ',x) for x in out[:200]]
print('VERS',len(vo),len({x[0] for x in vo}));[print('  ',x) for x in vo[:30]]
