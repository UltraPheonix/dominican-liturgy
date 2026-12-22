import json,re,datetime,sys
from s import Day
from corp import norm
S=json.load(open('/tmp/claude-0/s/397270239298/scratchpad/sections.json'))
T={'04-05':'','04-06':'04-05','04-07':'02-07','04-08':'02-10','04-16':'02-14','04-19':'02-19','04-22':'02-15','04-27':'02-28','06-07':'03-12','06-15':'03-21','06-16':'03-22','06-17':'03-24','06-21':'04-02','06-25':'04-03','06-28':'04-04'}
def site(d):
    N=Day('new',str(d)); P=Day('new',str(d-datetime.timedelta(1))); s=''
    for D,hs in((P,('Vespera','Completorium')),(N,N.D['h'].keys())):
        for h in hs:
            for r in D.D['h'].get(h,[]): s+=norm(re.sub('<n>.*?</n>|<.*?>|⟦.*?⟧',' ',D.g(r[0])))+'|'
    return s
d=datetime.date(2027,4,6)
want=sys.argv[1:] 
while d<=datetime.date(2027,6,30):
    k=str(d)[5:]; src=T.get(k,k); d0=d; d+=datetime.timedelta(1)
    if want and k not in want: continue
    keys=[x for x in ('1-'+src,'2-'+src) if x in S]
    if not keys: continue
    st=site(d0); 
    for key in keys:
        miss=[]; tot=0
        for n,t in S[key]:
            # pieces
            for m in re.finditer(r'(Aña\.|Ana\.|\bR\.|\b[VXYS]\.|℣\.|℟\.|^\d\.)\s*(?:[ivxj]+\.\s*)?([^|]{12,})',t):
                x=m.group(2)
                x=re.split(r'\s—|(?:Aña|\bR|\b[VXYS])\. ',x)[0]
                q=norm(x)[:26]
                if len(q)<13: continue
                tot+=1
                if q not in st: miss.append((n,m.group(1),x[:56]))
            if re.match(r'^[A-ZÆŒ]{3,}[ ,]|^[A-Z] ?[A-Z]{2,}',t) and len(t)>50 and not re.match(r'^(DIE|AD |IN |T EMP|TEMP|DUPL|TOTUM|CONF|PAPÆ)',t):
                q=norm(t)[3:30]; tot+=1
                if q not in st: miss.append((n,'TXT',t[:56]))
        print(k,key,'pieces',tot,'missing',len(miss))
        for m in miss[:60]: print('     ',m)
