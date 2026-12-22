import datetime,re,collections,bisect
from s import Day
from corp import *
C=corpus(); cache={}
def pages(q):
    if q in cache: return cache[q]
    o=[]
    for v in '12':
        s,pos=C[v]; st=[p[0] for p in pos]; i=s.find(q)
        while i>=0 and len(o)<60:
            o.append((v,pos[bisect.bisect_right(st,i)-1][1])); i=s.find(q,i+1)
    cache[q]=o; return o
d=datetime.date(2027,4,4); out=[]
comm={'1':range(1310,1435),'2':range(1205,1366)}
while d<=datetime.date(2027,6,30):
    N=Day('new',str(d)); T=' / '.join(N.D['t'])[:34]
    # home pages from oratio of Lauds
    home=set()
    for r in N.D['h']['Laudes']:
        t=N.g(r[0])
        if t.startswith('<h>Oratio'):
            q=norm(re.sub('<.*?>','',t.split('Orémus.\n')[-1]))[:60]; home=set(pages(q))
    fl=[]
    for h in ('Matutinum','Laudes','Tertia','Sexta','Nona','Vespera'):
        mem=False
        for r in N.D['h'][h]:
            t=N.g(r[0])
            if '<h>Memoria' in t: continue
            if re.search('<h>(Martyr|Conclusio|Incipit|Oratio|Psalmi$)',t) and not re.search('Incipit',t) : pass
            for l in t.split('\n'):
                l0=l; l=re.sub(r'⟦.*?⟧','',l)
                m=re.match(r'<r>(Ant\.|℣\.|℟\.)</r> (.*)',l)
                hy='<br>' in l
                cap='<h>Capitulum' in t and not l.startswith('<')
                if not(m or hy or cap): continue
                x=m.group(2) if m else l
                if re.match(r'(Glória Patri|Amen|Deo grátias|Dóminus vob|Et cum sp|Dómine|Deus in adj|Jube|Benedicámus Dómino|Fidél|Et ne nos|Sed líb|Et os|Allelúia|Salve Reg|Pie Pater|Post partum Virgo in|Dei Génitrix int|Ora pro nobis|Ut digni|Fiat pax|Et abund|Et clamor)',x): continue
                q=norm(re.sub(r'(,? ?[Aa]llelúi?a[.,]?)+$','',re.sub('<.*?>',' ',x)))
                if len(q)<14: continue
                p=pages(q[:45])
                if not p: fl.append((h[0],'?',x[:46])); continue
                ok=any(abs(n-hn)<=12 and v==hv for v,n in p for hv,hn in home)
                if not ok: fl.append((h[0],' '.join('%s:%d'%z for z in p[:3]),x[:46]))
    if str(d)[5:] not in '04-06 04-20 04-24 04-29 04-30 05-03 05-05 05-07 05-08 05-10 05-24 05-25 06-04 06-06 06-17 06-24 06-25 06-29 06-30'.split(): d+=datetime.timedelta(1); continue
    out.append((str(d)[5:],T,sorted(home)[:4],fl)); d+=datetime.timedelta(1)
for a,T,h,fl in out:
    print(a,T,h)
    seen=set()
    for f in fl:
        if f[2] in seen: continue
        seen.add(f[2]); print('     ',f)
