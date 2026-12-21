import re,os,json
from hom import na,MO
t=open('book.txt').read()
pp=re.split(r'@@@ (\d+)\n?',t)
PG={int(pp[i]):re.sub(r'\s+',' ',re.sub(r'-\n','',pp[i+1])) for i in range(1,len(pp)-1,2)}
D=re.compile(r'(?:\[(?:Text|Sect|Titl|List)\]\s*(?:#+\s*)?)(?:Die|DIE)\s+(\d+|[IVX]+)\s+([A-Z][a-z]+)')
HD=re.compile(r'\[Page\][^\[]{0,12}?Die (\d+) ([A-Z][a-z]{2,4})\.? ?—|— ?S')
ab={k[:3]:v for k,v in MO.items()}
def mk(a): 
    r={'I':1,'II':2,'III':3,'IV':4,'V':5}
    return r.get(a) or (int(a) if a.isdigit() else None)
cur=None; marks={}
for n in sorted(PG):
    if not 1035<=n<=1905: continue
    x=PG[n]; marks[n]=[(0,cur)]
    for m in D.finditer(x):
        mo=MO.get(na(m.group(2)).strip()); a=mk(m.group(1))
        if mo and a: cur=(mo,a); marks[n].append((m.start(),cur))
def date(n,txt):
    if n not in marks: return None
    i=PG[n].find(re.sub(r'\s+',' ',txt)[:40]); c=marks[n][0][1]
    for s,k in marks[n]:
        if i<0 or s<=i: c=k if (i>=0 or len(marks[n])==1) else c
    return c
rows=[]
for f in ('s1.txt','s2.txt','s3.txt','s4.txt'):
    for l in open(f):
        m=re.match(r'(\d+) (.)\| (.*)',l.rstrip('\n'))
        if m: rows.append((int(m.group(1)),m.group(3)))
ty=[('hom',r'Homilia in Evang'),('mem',r'Memoria|Memoriam|commemor'),('lec1',r'Lectio(nes)? .*(Scriptura currenti|de Tempore|Beátus vir|de Feria currenti)|Post Cineres'),('pasch',r'(?i)tempore paschali|T\. ?P\.|Tempore Resurrectionis'),('cond',r'Sicubi|Ubi habentur|UBI HABENTUR|Si contingat|Si contigerit|Si Festum|Si Vigilia|Ubi vero|Si hoc'),('hor',r'Ad Horas|ad Horas|Ad utrumque Completorium|Utrumque Completorium|Completorium|ad omnes Horas'),('vers',r'utrisque Vesperis|Ante Laudes|ante Laudes'),('cap',r'Capitul|Horarum'),('ps',r'Psalm|Antiphon'),('hym',r'Stroph|Hymn'),('or',r'Oratio'),('gos',r'Evangelium|PRETIOSA')]
cnt={}; out=[]
for n,x in rows:
    k=next((a for a,p in ty if re.search(p,x)),'other')
    c=date(n,x); cnt[k]=cnt.get(k,0)+1; out.append((n,c,k,x))
json.dump(out,open('added.json','w'),ensure_ascii=False)
print(cnt)
sel=[o for o in out if o[2]=='other']
for o in sel: print(o[0],o[1],o[3][:130])
