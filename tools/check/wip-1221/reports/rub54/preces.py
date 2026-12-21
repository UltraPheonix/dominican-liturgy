from mat import *
def has(x,h): return any(hd=='Preces' for hd,_ in blocks(x,h))
T=defaultdict(list)
for d in dates():
    x=day(d); n=d+T1
    if x.src!='b24a' or n>D.date(2027,12,31) or day(n).src!='b24a': continue
    c=cls(d); s=season(d); k=fe(d)
    solemn=any(kk in('so','ss','pr') for kk,q,i in octaves(d)) or (d.month==12 and d.day>=25) or d.month==1 and d.day<=13
    impd=any(r in('TD','D') for st,r,t in imp(d))
    feria=c in('FER','FERM','FERP','VIG')
    pas=0<=k<56
    e={}
    trid=-3<=k<0
    e['Laudes']=feria and not pas and not trid and not impd and c!='VIGP'
    e['Tertia']=e['Sexta']=e['Laudes']
    e['Nona']=e['Laudes'] and (s=='QUAD' or (d.weekday()!=5 and not (cls(n) in('TD1','TD2') and c=='VIG') and c!='VIG'))
    hi=c in('TD1','TD2','TD','D','SUN','SUN1','SUN2','OCTPR','OCTCC','OCTPS','OCTSO','DEF','VIGP')
    e['Prima']=not hi and not solemn and not trid and not impd and not(0<=k<=7) and not (49<=k<=56)
    v,l,m=orat_vesp_winner(d); w='prec' if v==l and v!=m else 'seq' if v==m and v!=l else expected(d)[0]
    if w=='cap': w='seq'
    who=d if w=='prec' else n; cw=cls(who)
    sol2=any(kk in('so','ss','pr') for kk,q,i in octaves(d)+octaves(n)) and any(kk in('so','ss','pr') for kk,q,i in octaves(d)) or (d.month==12 and d.day>=24) or d.month==1 and d.day<=12
    hi2=cw in('TD1','TD2','TD','D','SUN','SUN1','SUN2','OCTPR','OCTCC','OCTPS','OCTSO','DEF')
    e['Vespera']=feria and not pas and not trid and not impd and w=='prec' and d.weekday()!=5 and c!='VIG'
    impn=any(r in('TD','D') for st,r,t in imp(n))
    e['Completorium']= not hi2 and not sol2 and not trid and not(0<=k<=6) and not (48<=k<=55) and d.weekday()!=5 and not (impd or impn)
    for h in e:
        if e[h]!=has(x,h): T[h].append((str(d),c,cw,x.title[:26],'site' if has(x,h) else 'missing'))
for h,v in T.items():
    print(h,len(v)); 
    for q in v: print('   ',q)
print('total preces',{h:sum(has(day(d),h) for d in dates() if day(d).src=='b24a') for h in HRS})
