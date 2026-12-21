"""Paschaltide: antiphons, versicles, responsories without Alleluia (II), 28 Mar - 22 May 2027."""
from load import *
from collections import Counter
C2=Counter();ex={}
for d in days('2027-03-28','2027-05-22'):
    X=load(d)
    for h in H:
        for ri,r in enumerate(rows(X,h)):
            hd=head(r)
            if hd in('Martyrologium','Ad Pretiosa','Lectio','Commemoratio defunctorum','Incipit','Confiteor','Preces','Conclusio','Evangelium') : continue
            L=[(f,l) for f,l in r if not l.startswith('<n>')]
            for i,(f,l) in enumerate(L):
                if 'n' in f or 'f' in f: continue
                m=re.match(r'<r>(Ant\.|℟\.br\.|℣\.|℟\.)</r>(.*)',l)
                if not m: continue
                k,t=m.groups();t=t.strip()
                if 'llel' in t or 'præpar' in t: continue
                if k=='Ant.':
                    C2[(h,hd,'Ant')]+=1;ex.setdefault((h,hd,'Ant'),[]).append((d,t[:80]))
                elif k=='℟.br.':
                    C2[(h,hd,'br')]+=1;ex.setdefault((h,hd,'br'),[]).append((d,t[:80]))
                elif k=='℟.' and hd and hd.startswith('Responsorium ') : pass
                elif k=='℣.' and not re.match(r'(Dóminus vob|Dómine exáudi|Glória Patri|Benedicámus|Fidélium|Jube|Et ne nos|Deus in adj|Adjutórium|Convérte|Dómine lábia|Tu autem|Requiés|Exsúrge)',t) and (hd is None or hd.startswith('Memoria') or hd in('Capitulum','Hymnus')):
                    C2[(h,hd,'V')]+=1;ex.setdefault((h,hd,'V'),[]).append((d,t[:80]))
            if hd and re.match(r'Responsorium [ivxj]+$',hd):
                fr=[l for f,l in L if l.startswith('<r>℟.</r>')]
                if fr and 'llel' not in ' '.join(fr) and 'præpar' not in ' '.join(fr): C2[(h,'Resp','R')]+=1;ex.setdefault((h,'Resp','R'),[]).append((d,re.sub('<[^>]+>','',fr[0])[:80]))
for k,v in C2.most_common(): print(v,k,ex[k][:7])
print('---- dates')
by={}
for k,v in ex.items():
    if k[0]=='Completorium' or k[1] in('Canticum: Nunc dimittis',): continue
    for d,t in v: by.setdefault(d,set()).add(k[0][:4]+'/'+k[2])
for d in sorted(by): print(d,title(load(d))[:60],sorted(by[d]))
