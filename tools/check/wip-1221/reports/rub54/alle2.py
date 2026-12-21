from alle import *
bad=defaultdict(list)
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    k=fe(d); c=cls(d); sept=-63<=k<0; pas=0<=k<56
    t=' '.join(l for hd,f,l in rows(x,'Completorium') if not l.startswith('<n>') and 'n' not in f)
    if not(-3<=k<0) and c!='DEF':
        s=sept or k==-64
        if ('Laus tibi Dómine, Rex' in t)!=s: bad['compl laus'].append(str(d))
    if pas and k<55:
        for h in HRS:
            for hd,ls in blocks(x,h):
                L=[(f,re.sub('</?r>','',l)) for f,l in ls if not l.startswith('<n>') and 'n' not in f]
                for i,(f,l) in enumerate(L):
                    if l.startswith('℣.') and hd not in('Incipit','Oratio','Preces','Confiteor','Conclusio','Martyrologium','Ad Pretiosa','Commemoratio Defunctorum','Lectio') and not hd.startswith(('Lectio','Responsorium')) :
                        if not re.search(r'llel[uú]',l) and not re.search('Dóminus vobíscum|exáudi oratiónem|Glória Patri|Et ne nos|adjutórium|lábia mea|Convérte|Jube|Dóminus sit|Orémus',l): bad[('V no all',h,hd)].append((str(d),l[:80]))
for k,v in bad.items():
    print(k,len(v)); seen={}
    for q in v:
        s=q[1] if isinstance(q,tuple) else q; seen.setdefault(s,[]).append(q)
    for s,z in list(seen.items())[:14]: print('     ',s,len(z),z[0][0] if isinstance(z[0],tuple) else '')
