import s,re,datetime,sys
def cl(x): return re.sub(r'<[^>]+>','',re.sub(r'^⟦\w+⟧','',x)).strip()
def memos(D,h):
    o=[]
    for la,en in s.rows(D,h):
        for l in la.split('\n'):
            if l.startswith('<h>') and re.search('Memor|Prosa|Preces|Litani|Suffrag',l): o.append(cl(l))
    return o
def ps(D,h):
    o=[]
    for la,en in s.rows(D,h): o+=re.findall(r'<r>Psalmus (\d+)',la)
    return ','.join(o)
def firstant(D,h,k=1):
    a=[]
    for la,en in s.rows(D,h):
        for l in la.split('\n'):
            if l.startswith('<r>Ant.'): 
                if not a or a[-1]!=cl(l): a.append(cl(l))
    return a
d=datetime.date.fromisoformat('2027-'+sys.argv[1]);e=datetime.date.fromisoformat('2027-'+sys.argv[2])
while d<=e:
    D=s.load('new',str(d)); 
    print('=====',str(d)[5:],d.strftime('%a'),D['t'][0][:60])
    L=memos(D,'Laudes'); print('  L:',' | '.join(L))
    P=memos(D,'Prima')
    V=memos(D,'Vespera'); a=firstant(D,'Vespera')
    cap=''
    for la,en in s.rows(D,'Vespera'):
        if 'Capitulum' in la: cap=cl(' '.join([q for q in la.split('\n')[1:] if '<n>' not in q][:2]))[:45]
    mag=''
    for la,en in s.rows(D,'Vespera'):
        if 'Magnificat' in la:
            q=[l for l in la.split('\n') if l.startswith('<r>Ant.')]; mag=cl(q[0])[:60] if q else mag
    print('  P:',P,'| V: ps',ps(D,'Vespera'),'|',a[0][:50] if a else '','| cap',cap,'| Mag',mag)
    print('     mem:',' | '.join(V))
    C=s.rows(D,'Completorium'); br=[cl(l) for la,en in C for l in la.split('\n') if l.startswith('<r>℟.br.')]
    ant=firstant(D,'Completorium')
    print('  C:',memos(D,'Completorium'),'| br:',br[0][:60] if br else '-','|', ' / '.join(x[:38] for x in ant[:4] if 'Salve Reg' not in x and 'O lumen' not in x))
    d+=datetime.timedelta(1)
