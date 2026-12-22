import sys; sys.path.insert(0,'/tmp/qc/out/posture')
from lib import *
F=collections.defaultdict(list)
for rite in ('1954','1909'):
    for date,d,X in days(rite):
        if rite=='1954' and not d.get('fin'): continue
        for h,cells in X.items():
            allr=[a for c,_ in cells for a in c]; cnt=collections.Counter(re.findall(r'⟨(\w+)⟩',' '.join(allr))); tag=rite+' '+h
            for c,E in cells:
                P=[plain(a) for a in c]; hd=P[0] if c[0].startswith('<h>') else ''; has=lambda n: any('⟨%s⟩'%n in a for a in c)
                N_=[a for a in c if re.search(r'⟨\w+⟩</n>$',a)]
                if len(N_)!=len(set(N_)) and not all('⟨771⟩' in a for a in N_ if N_.count(a)>1): F['dup '+tag].append(date)
                if E is not None and len(E)!=len(c): F['lines la/en '+tag].append(date)
                if re.match(r'^(Hymnus |Canticum:? )?Te Deum',hd) and not has('770'): F['Te Deum '+tag].append(date)
                if any(p=='Te Deum' or p.startswith('Te Deum laudámus') for p in P) and not has('770'): F['Te Deum? '+tag].append(date)
                if h=='Prima' and re.match(r'^(Lectio|Evangelium)',hd) and not(has('665c') or has('743')): F['prima lectio '+tag].append(date)
                if h=='Matutinum' and re.match(r'^Lectio (j|vij)$',hd) and any('Benedictio. Evangélica léctio' in p for p in P) and not has('665c'): F['gospel '+tag].append(date)
                if any(re.match(r'^Psalmus 148\b',p) for p in P) and h=='Laudes' and not has('652'): F['148 '+tag].append(date)
                if any(re.match(r'^Psalmus 11[02]\b',p) for p in P) and not has('749') and date[5:] not in('11-02',): F['749 '+tag].append(date)
                if any(p.startswith('Ant. Sub tuum') for p in P) and not has('771'): F['sub tuum '+tag].append(date)
                if any('Quos Sánguine mercátus' in p for p in P) and not has('770'): F['quos '+tag].append(date)
                for i,p in enumerate(P):
                    if p.startswith('℣. Benedicámus Dómino') and '⟨668⟩' not in c[i-1]: F['668 '+tag].append(date)
                    if p.startswith('℣. Fidélium') and '⟨669⟩' not in c[i-1]: F['669 '+tag].append(date)
                r=[p for p in P if re.match(r'^℟\.(br\.)? ',p) and '*' in p]
                if r and any(re.match(r'^℣\.',p) for p in P) and h not in('Matutinum',) and not (has('757') or has('659') or has('660')) : F['resp '+tag].append(date)
            if cnt['664']+cnt['1428']+cnt['1686']>1+ (2 if date[5:]=='11-02' else 0): F['664>1 '+tag].append(date)
            if not cnt['664'] and h!='Prima': F['no 664 '+tag].append(date)
            if not cnt['664'] and h=='Prima': F['no 664 '+tag].append(date)
            if h!='Matutinum' and cnt['667b']+cnt['783']==0: F['no collect '+tag].append(date)
            if cnt['639']+cnt['640']!=1: F['639 '+tag].append(date+':%d'%(cnt['639']+cnt['640']))
            if cnt['655']!=1 and h in('Laudes','Vespera','Completorium'): F['655 '+tag].append(date+':%d'%cnt['655'])
            if cnt['651']!=1: F['651 '+tag].append(date+':%d'%cnt['651'])
for k,v in sorted(F.items()): print(k,len(v),' '.join(v[:14]))
