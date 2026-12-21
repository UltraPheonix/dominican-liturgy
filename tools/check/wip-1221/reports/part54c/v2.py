import re,os
from hom import na,MO
t=open('book.txt').read()
pages=re.split(r'@@@ (\d+)\n?',t)
P=[(int(pages[i]),pages[i+1]) for i in range(1,len(pages)-1,2)]
cur=None
D=re.compile(r'(?:Die|DIE)\s+(\d+)\s+([A-Z][a-z]+)')
for n,x in P:
    if not 1035<=n<=1905: continue
    ev=[(m.start(),'d',m) for m in D.finditer(x)]+[(m.start(),'v',m) for m in re.finditer(r'(II|ij|secúndis|secundis) (VESPER|Vesper)[A-Zaäæ]*',x)]
    for s,k,m in sorted(ev,key=lambda z:z[0]):
        if k=='d':
            mo=MO.get(na(m.group(2)).strip())
            if mo: cur=(mo,int(m.group(1)))
        else:
            c=re.sub(r'\s+',' ',x[s:s+260]); 
            if not re.search(r'Super Psalmos|super Psalmos|Magnificat',c): continue
            if not cur: continue
            y=2026 if cur[0]==12 and cur[1]>20 else 2027
            f='d/%d-%02d-%02d.txt'%((y,)+cur)
            st=''
            if os.path.exists(f):
                T=open(f).read(); V=re.search(r'^######Vespera(.*?)(?=^######|\Z)',T,re.S|re.M).group(1)
                a=re.findall(r'^<r>Ant\.</r> (.{0,46})',V,re.M); ps=re.findall(r'(?:Psalmus|Ps\.?) (\d+)',V)[:5]
                mg=re.search(r'Canticum: Magnificat</h>\n(?:.*<n>.*\n)*<r>Ant\.</r> (.{0,46})',V)
                st=T.split('\n',1)[0][6:40]+' || SUP '+(a[0] if a else '-')+' || MAG '+(mg.group(1) if mg else '-')
            print(n,cur,c[:235],'\n      SITE',st)
