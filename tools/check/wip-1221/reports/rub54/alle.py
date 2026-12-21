from mat import *
def rows(x,h):
    for hd,ls in blocks(x,h):
        for f,l in ls: yield hd,f,l
bad=defaultdict(list)
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    k=fe(d); c=cls(d)
    sept=-63<=k<0; pas=0<=k<56
    for h in HRS:
        t0=[(hd,f,l) for hd,f,l in rows(x,h) if not l.startswith('<n>') and 'n' not in f]
        inc=[l for hd,f,l in t0 if hd=='Incipit']
        # Incipit
        if not(-3<=k<0) and c!='DEF' :
            j=' '.join(inc)
            s = sept or (k==-64 and h=='Completorium') 
            if h=='Vespera' and k==-1: s=False
            if h=='Completorium' and k==-1: s=False
            if (('Laus tibi' in j)!=s) or (('Allelúia' in j)==s): bad[('INCIPIT',h)].append((str(d),j[-80:]))
        # alleluia present in Septuagesima
        if sept and not(k==-1 and h in('Vespera','Completorium')):
            for hd,f,l in t0:
                if re.search('llel[uú]',l) and not hd.startswith('Lectio') : bad[('ALLELUIA in Sept',h)].append((str(d),hd,l[:90]))
        if k==-64 and h=='Completorium':
            for hd,f,l in t0:
                if re.search('llel[uú]',l): bad[('ALLELUIA after Septuag I Vesp',h)].append((str(d),hd,l[:90]))
        # paschal: antiphons, versicles
        if pas or (k==-1 and h in('Vespera','Completorium')):
            if k==55 and h in('Vespera','Completorium'): continue
            for hd,f,l in t0:
                q=re.sub('</?r>','',l).strip()
                if l.startswith('<r>Ant.') and not re.search(r'[Aa]llel[uú]i?a\W*$',re.sub('<.*?>','',l)): bad[('ANT w/o alleluia T.P.',h)].append((str(d),hd,q[:100]))
bv=defaultdict(int)
for k,v in bad.items(): 
    print(k,len(v)); 
    seen=set()
    for q in v:
        s=q[1:]
        if s in seen: continue
        seen.add(s); print('    ',q,sum(1 for z in v if z[1:]==s))
        if len(seen)>14: break
