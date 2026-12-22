import sys,re,collections
for rite in('1954','1909'):
    T=dict(l.rstrip('\n').split('\t')[:2] for l in open('t%s.tsv'%rite)); C=collections.OrderedDict()
    for l in open('d%s.tsv'%rite,encoding='utf-8'):
        d,h,i,j,f,x,en=l.rstrip('\n').split('\t')
        if h=='Prima': C.setdefault((d,int(i)),[]).append((f,re.sub(r'</?[rn]>|<br>','',x)))
    pat=collections.defaultdict(list)
    for (d,i),L in C.items():
        head=L[0][1]
        txt=' '.join(x for f,x in L)
        if head.startswith('<h>Lectio') or re.search(r'Divínum auxílium|Reguláribus disc',txt) or re.search('⟨(665c|1347|1546|792)⟩',txt):
            nt=[x for f,x in L if '⟨' in x]; jube=[f for f,x in L if x.startswith('℣. Jube')]; gos=[x[:22] for f,x in L if re.match(r'(Secúndum|Léctio sancti|In illo témpore)',x)]
            pat[(head[:40],tuple(n[:60] for n in nt),bool(jube),bool(gos),'Benedictio' in txt)].append(d)
    print('=====',rite)
    for k,v in sorted(pat.items(),key=lambda kv:-len(kv[1])): print(len(v),k,v[:6])
