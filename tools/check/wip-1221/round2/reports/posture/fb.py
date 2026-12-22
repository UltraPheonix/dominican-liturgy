import sys; sys.path.insert(0,'/tmp/qc/out/posture')
from lib import *
F=collections.defaultdict(list)
for rite in ('1954','1909'):
    for date,d,X in days(rite,'/tmp/wt-live'):
        if rite=='1954' and not d.get('fin'): continue
        for h,cells in X.items():
            A=[plain(a) for c,_ in cells for a in c]; raw=[a for c,_ in cells for a in c]
            T=' | '.join(A)
            if h=='Matutinum' and any(x.startswith('Invitatorium') for x in A):
                inv=[[plain(a) for a in c] for c,_ in cells if c[0].startswith('<h>Invitatorium')][0]
                if not any(re.match(r'(℣\. )?Ven[ií]te,? exsult[eé]mus',x) for x in inv) and rite=='1909' and not date[5:] in(): F['Ps 94 opening lost '+rite].append(date)
            if h=='Tertia' and re.search(r'peccávi tibi Sana\.',T): F['Sana '+rite].append(date)
            if h=='Vespera' and '⟨' in T:
                pass
            if h=='Vespera' and rite=='1909' and 'Canticum: Magnificat' not in A: F['no Magnificat '+rite].append(date)
            if h=='Laudes' and 'Mortem autem crucis' in T and T.count('Dómine miserére')<3: F['Domine miserere %s'%rite].append(date+':%d'%T.count('Dómine miserére'))
            if h=='Vespera' and '12-17'<=date[5:]<='12-23' and not re.search(r'(?i)Ant\. O (sapi|ad[oó]n|radix|clavis|oriens|rex|emm)',T): F['no O '+rite].append(date)
            if h=='Matutinum' and re.search(r'Quando cæli\. usque|\* Dum véneris judicáre sæculum per ignem\. \| ℣\. Tremens',T): F['Libera '+rite].append(date)
            if h=='Prima':
                for a in raw:
                    if 'Fidélium' in a and 'ánimæ' in a and '℣' in a: F['Prime Fidelium flag "%s" %s'%(re.match(r'^(⟦\w*⟧)?',a).group(0),rite)].append(date)
            if h=='Completorium' and any(x.startswith('Christe') and 'lux' in x for x in A) and not any('genuflectatur' in x for x in A): F['no genuflectatur '+rite].append(date)
            if h=='Completorium' and any('Média vita' in x for x in A) and not any('Ne projícias' in x for x in A): F['Media vita verse lost '+rite].append(date)
            if h=='Matutinum' and any('Aspíciens a longe' in x for x in A):
                n=sum('Aspíciens a longe' in x for x in A); F['Aspiciens x%d %s'%(n,rite)].append(date)
            if h=='Matutinum':
                for c,_ in cells:
                    P=[plain(a) for a in c if '⟨' not in a]
                    if re.match(r'Lectio (j|vij)$',P[0]) and any(p.startswith('In illo témpore') for p in P) and not any(re.match('L[eé]ctio sancti Ev',p) for p in P): F['no Gospel title '+rite].append(date)
for k,v in F.items(): print(k,len(v),' '.join(v[:18]))
