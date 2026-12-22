import re,collections
exec(open('tests.py').read().split("R=collections")[0])
out=collections.OrderedDict()
def add(k,d): out.setdefault(k,[]).append(d)
nm=lambda x:re.sub(r'[^a-záéíóúýæœǽ]','',re.sub(r'^℟\.\s*(br\.)?','',x).lower())
for rite in('1954','1909'):
    for d,H in days(rite):
        if rite=='1954' and d in OLD54: continue
        S={h:[(i,f,re.sub(r'\s+',' ',x)) for i in sorted(c) for f,x in c[i]] for h,c in H.items()}
        for h,seq in S.items():
            T=[x for _,_,x in seq]; N=[x for x in T if '⟨' in x]
            # responsories
            for i,c in H[h].items():
                L=[re.sub(r'\s+',' ',x) for f,x in c]
                R=[k for k,x in enumerate(L) if x.startswith('℟') and '*' in x]
                if not R or h in('Matutinum','Laudes') or 'Memoria' in L[0]: continue
                nt=' '.join(x for x in L if '⟨' in x)
                if h=='Vespera' and '⟨659⟩' not in nt: add(rite+' Vespers: responsory without ⟨659⟩ ⟨661⟩',d)
                if h in('Prima','Tertia','Sexta','Nona','Completorium') and '⟨663⟩' not in nt and '⟨660⟩' not in nt: add(rite+' %s: responsory without its notes'%h,d)
            for k,x in enumerate(T):
                if re.match(r'Psalmus 112\b',x) and not any('⟨749⟩' in y for y in T[max(0,k-4):k]): add(rite+' Ps 112 without ⟨749⟩',d)
                if re.match(r'Psalmus 110\b',x): add(rite+' Ps 110 without ⟨749⟩',d)
                if rite=='1954' and h=='Laudes' and re.match(r'Psalmus 148\b',x): add('1954 Lauds Ps 148 without ⟨652⟩',d)
                if rite=='1954' and h=='Laudes' and re.match(r'Psalmus 149\b',x): add('1954 Lauds Ps 149-150 (Saturday) doubtful',d)
                if 'Sánguine mercátus' in x and h=='Completorium': add(rite+' Compline Christe qui lux without ⟨770⟩',d)
                if x.startswith('Ant. Sub tuum'):
                    if d not in out.get(rite+' %s Sub tuum without ⟨771⟩'%h,[]): add(rite+' %s Sub tuum without ⟨771⟩'%h,d)
                if h=='Completorium' and x.startswith('Ant. Média vita'):
                    if d not in out.get(rite+' Compline Media vita without ⟨656⟩',[]): add(rite+' Compline Media vita without ⟨656⟩',d)
            if h=='Matutinum':
                if any(re.match(r'(In illo t[eé]mpore|L[eé]ctio sancti Ev)',x) for x in T) and any(x.startswith('Homil') for x in T) and not any('⟨665c⟩' in x for x in N): add(rite+' Matins Gospel without ⟨665c⟩',d)
                if any('Canticum Te Deum<' in x for x in T): add(rite+' Matins Canticum Te Deum without ⟨654⟩ ⟨770⟩',d)
            for i,c in H[h].items():
                L=[re.sub(r'\s+',' ',x) for f,x in c]
                if any(re.match(r'℣\. Glória et hon',x) for x in L) and h in('Matutinum','Laudes','Vespera') and not L[0].startswith(('<h>Resp','<h>Mem')) and not any('⟨664⟩' in x for x in N):
                    if d not in out.get(rite+' %s versicle Gloria et honore without ⟨664⟩'%h,[]): add(rite+' %s versicle Gloria et honore without ⟨664⟩'%h,d)
            if h=='Prima' and any('<h>Evangelium' in x for x in T): add(rite+' Prime Pretiosa Gospel without ⟨665c⟩',d)
            if h in('Tertia','Sexta','Nona') and any('⟨783⟩' in x for x in N) and not any('⟨674⟩' in x and 'Prostern' in x for x in N): add(rite+' %s Preces without prostration ⟨674⟩'%h,d)
with open('/tmp/qc/out/caerA/dates.txt','w') as F:
    for k,v in out.items():
        v=sorted(set(v)); F.write('%s: %d\n%s\n\n'%(k,len(v),' '.join(v)))
        nxt=[x for x in v if '2026-12-21'<=x<='2027-01-13']; print(k,len(v),'| 21 Dec-13 Jan:',' '.join(x[5:] for x in nxt))
