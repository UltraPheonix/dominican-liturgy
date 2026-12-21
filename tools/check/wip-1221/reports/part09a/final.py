import glob,re,unicodedata as u
N=lambda s:''.join(c for c in u.normalize('NFD',s) if u.category(c)!='Mn').replace('æ','ae').replace('œ','oe').lower()
T={p[-14:-4]:open(p,encoding='utf-8').read() for p in sorted(glob.glob('/tmp/qc/out/part09a/d/*.txt'))}
def hr(d,h):
    m=re.search(r'###### '+h+r'\w*\n(.*?)(?=\n###### |\Z)',T[d],re.S);return m.group(1) if m else ''
W=[('perp','benedictione perpetua'),('alma','alma virgo virginum'),('deuspater','deus pater omnipotens'),('illenos','ille nos benedicat')]
def blesses(d):
    M=N(hr(d,'Matutinum'));return sorted((M.find(w),k) for k,w in W if w in M)
A2='2027-02-02 2027-02-11 2027-05-24 2027-07-02 2027-07-16 2027-08-05 2027-08-15 2027-08-22 2027-09-08 2027-09-24 2027-11-21 2027-12-08 2027-12-10 2027-12-15 2027-12-18 2026-11-21 2026-12-08 2026-12-10 2026-12-11 2026-12-12 2026-12-15 2026-12-18'.split()
print('A2a first blessing:',[(d,blesses(d)[0][1]) for d in A2 if blesses(d)])
print('alma days:',[d for d in T if 'alma virgo virginum intercedat' in N(hr(d,'Matutinum'))])
print('BVM titled, no alma:',[d for d in T if re.search(r'mariae v|b\. mariae',N(T[d].split('\n')[0])) and 'alma virgo virginum intercedat' not in N(hr(d,'Matutinum')) and d not in A2])
print('A2b:',[(d,T[d].split(chr(10))[0][6:50],blesses(d)) for d in ('2027-03-22','2027-03-23','2027-03-24','2026-11-10','2026-11-28')])
r={}
for d in T:
    L=[N(x) for x in hr(d,'Matutinum').split('\n')]
    c=sum(1 for i,x in enumerate(L) if 'convertimini ad me' in x and any('tu autem' in y for y in L[i:i+4]))
    if c:r[d]=(c,sum('convertimini ad me' in x for x in L))
print('A4 double/all:',r)
def st(d,h):
    x=N(hr(d,h));return [k for k,w in (('Quaes','quaesumus auctor'),('surr','gloria tibi domine,<br> qui surrexisti'),('TuEsto','tu esto nostrum'),('scandis','qui scandis'),('deopatri','deo patri sit gloria'),('praesta','praesta,? pater piissime')) if re.search(w,x)]
for d,hs in (('2027-04-28',['Vespera']),('2027-04-29',['Matutinum','Laudes']),('2027-05-04',['Vespera']),('2027-05-05',['Matutinum','Laudes']),('2027-05-09',['Vespera']),('2027-05-10',['Matutinum','Laudes'])): print(d,[(h,st(d,h)) for h in hs])
bad=[(d,h) for d in T if '2027-04-04'<=d<='2027-05-05' for h in ('Prima','Tertia','Sexta','Nona') if 'Quaes' not in st(d,h)]
print('A3 little hours without Quaesumus:',len(bad),len({d for d,_ in bad}))
print('A8 amen:',[(d,h) for d in ('2027-03-25','2027-03-26','2027-03-27') for h in ('Matutinum','Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium') if re.search(r'respice,? quaesumus',N(hr(d,h))) and re.search(r'respice,? quaesumus.*?amen',N(hr(d,h)),re.S)])
print('A6 preces:',[(d,'dne deus omn' if re.search('domine deus omnipotens',N(hr(d,'Prima'))) else '-', 'in hac hora' in N(hr(d,'Prima')),'preces' in N(hr(d,'Prima'))) for d in ('2027-03-22','2027-03-23','2027-03-24','2027-05-15','2027-03-08')])
print('11 Jan ch:',{h:re.findall(r'(dilectus deo|directus est|justus cor suum|justum deduxit illum|dedit in celeb|non superavit|iste confessor domini|amavit eum)',N(hr('2027-01-11',h)))[:3] for h in ('Laudes','Tertia','Sexta','Nona','Vespera')})
print('10 Jan V memoriae:',[x[:90] for x in hr('2027-01-10','Vespera').split('\n') if re.search('memoria|<h>',N(x))][-8:])
