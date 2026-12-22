from lib import *
import datetime
bare=lambda x: re.sub(r'[^a-záéíóúýæœǽ]','',re.sub(r'^℟\.(?:br\.)?','',x).lower())
def easter(y):
    import importlib.util
    s=importlib.util.spec_from_file_location('po','/tmp/wt-posture/tools/office/posture.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.easter(y)
E={y:easter(y) for y in (2026,2027)}
for rite in ('1954','1909'):
    K=collections.defaultdict(list)
    for date,d,X in days(rite):
        if rite=='1954' and not d.get('fin'): continue
        dt=datetime.date.fromisoformat(date); f=(dt-E[dt.year]).days
        for h in ('Prima','Tertia','Sexta','Nona','Completorium'):
            for A,_ in X[h]:
                P=[plain(a) for a in A if not re.search(r'⟨\w+⟩</n>$',a)]
                r0=next((i for i,p in enumerate(P) if re.match(r'^℟\.(?:br\.)? ?',p) and '*' in p),None)
                if r0 is None: continue
                v=next((i for i in range(r0+1,len(P)) if re.match(r'^℣\. (?!Glória Patri)',P[i])),None)
                sh=any(bare(P[k])==bare(P[r0]) for k in range(r0+1,v or r0+1))
                K[(h,'short' if sh else 'LONG' if v else 'nov')].append((f,dt.weekday(),date))
                break
    for k,v in sorted(K.items()):
        if k[1]!='short': print(rite,k,len(v),' '.join('%s(%d)'%(x[2][5:],x[0]) for x in v)[:900])
        else: print(rite,k,len(v))
