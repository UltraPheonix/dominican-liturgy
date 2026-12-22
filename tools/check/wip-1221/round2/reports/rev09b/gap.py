import json,re,datetime,glob
from s import Day
from corp import norm
F=json.load(open('/tmp/qc/out/gaps09/fills_r3.json')); C=json.load(open('/tmp/qc/out/revgaps/corrections.json'))
print(len(F)); 
T={}
d=datetime.date(2027,4,1)
while d<=datetime.date(2027,6,30):
    N=Day('new',str(d)); la='|'.join(N.g(r[0]) for R in N.D['h'].values() for r in R); en='|'.join(N.g(r[1]) for R in N.D['h'].values() for r in R if len(r)>1 and r[1])
    T[str(d)]=(N.D['t'][0],la,en); d+=datetime.timedelta(1)
cl=lambda x: re.sub(r'\s+',' ',re.sub('<.*?>|⟦.*?⟧','',x)).strip()
def chk(src,k,v):
    day=v.get('day',''); feast=k.split('|')[0]
    ds=[x for x in T if T[x][0].split(' ~')[0].replace(' (translatum)','')[:22]==feast.replace(' (translatum)','')[:22]] or ([day] if day in T else [])
    if not ('2027-04'<=day<='2027-06-31' or ds): return
    for g,(la,en) in v['gaps'].items():
        for x in ds or [day]:
            L=cl(T[x][1]);E=cl(T[x][2])
            ml=[l for l in la if len(cl(l))>8 and cl(l) not in L]; me=[l for l in en if len(cl(l))>8 and cl(l) not in E]
            print(src,day,'->',x[5:],k[:62],'| Latin missing',len(ml),'of',len(la),'| Eng differs',len(me),('| '+cl(ml[0])[:90]) if ml else '',('| E '+cl(me[0])[:70]) if me else '')
for k,v in F.items():
    if k in C: continue
    chk('G',k,v)
for k,v in C.items(): chk('C',k,v)
