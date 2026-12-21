from vesp import *
T1=D.timedelta(1)
def stem(n):
    n=nk(n); n=re.sub(r'^(memoria|de|die|diei|octavae?|octava|festivitatis|commemorationis) ','',n)
    while re.match(r'^(memoria|de|die|diei|octavae?|octava|ss?|bb?|s|p|n|m|v|iii?) ',n): n=n.split(' ',1)[1]
    return n[:5]
# octave memoria name for a day within octaves
E0=easter(2027)
OCT=[(D.date(2026,11,1),7,'so','omniu'),(D.date(2026,12,8),7,'so','conce'),(D.date(2027,1,6),7,'pr','epiph'),(E0+17*T1,7,'so','josep'),(E0+39*T1,7,'pr','ascen'),
 (E0+56*T1,7,'so','trini'),(E0+60*T1,7,'ss','corpo'),(E0+68*T1,7,'pr','cordi'),(D.date(2027,6,24),7,'si','ioann'),(D.date(2027,6,29),7,'so','petri'),(D.date(2027,8,4),7,'so','domin'),
 (D.date(2027,8,15),7,'so','assum'),(D.date(2027,10,3),7,'so','rosar'),(D.date(2027,10,22),7,'si','dedic'),(D.date(2027,11,1),7,'so','omniu'),(D.date(2027,12,8),7,'so','conce')]
def octaves(d):
    """[(kind,name,is_day)] octaves running on d, feast itself excluded"""
    o=[]
    for s,n,k,nm in OCT:
        i=(d-s).days
        if 0<i<=n: o.append((k,nm,i==n))
    # § XXVII / XXIX.10: within Corpus Christi octave the Trinity octave: memoria Friday L+V, Sat L only (S.Joannis n/a)
    return o
def imp(d):
    """impeded calendar offices of d [(stem,rank,name)]"""
    x=day(d); xs=stem(x.title); o=[]
    for t,r in cal(d):
        if r in('VIG','OCTEPI') or t.startswith(('S. Familiæ','Corpus','Octava Corporis','Octava SS. Cordis','SS. Rosarii','D. N. Jesu','SS. Cordis','Ascensio','Octava Ascen','Solemnitas S. J','Octava Solemnitatis','Purissimi','Octava SS. R')): continue
        if t.startswith('Octava') and r=='OCTSOL': continue
        if stem(t)==xs or stem(t) in nk(x.title): continue
        if t.startswith('S. Thomæ Aquin') and d.month==3: continue
        if t.startswith('Annuntiatio'): continue
        o.append((stem(t),r,t))
    # 3 lect / solius memoriae excluded (§ XV.5, XIV.2), simplices (§ XVI.4)
    k=fe(d); no3= -3<=k<=7 or 39<=k<=75 and not(47<=k<=48)
    if d in (E0+48*T1,): no3=False
    if no3: o=[q for q in o if q[1] not in('3L','M','ML','OCT3L')]
    if -3<=k<=-1 or k in(0,1,2,39,49,50,51,56,60): o=[]
    return o
NUM={'OCTDAY':3,'TD1':3.1,'TD2':3.2,'TD':4,'D':5,'SD':6,'S':7,'OCTSIMP':8,'OCTSI':8,'OCT3L':13,'3L':14,'M':16,'ML':17}
def quadadv(d):
    s=season(d); 
    return s in('ADV',) and d<D.date(d.year,12,24) or (s=='QUAD' and fe(d)>=-46)
def temporal(d):
    """'SUN' / 'FERM' / None : what the temporal cycle gives on d"""
    if d.weekday()==6: return 'SUN'
    if quadadv(d): return 'FERM'
    if fe(d) in(36,37,38): return 'FERM'
    if fe(d)==47: return 'FERM'
    return None
def isdupl(c): return c in('TD1','TD2','TD','D','OCTPR','OCTCC')
def lauds(d):
    c=cls(d); out=[]; x=day(d)
    if c=='DEF' or c=='FERP' and fe(d)>=-3: return []
    w=9 if c=='TD1' else 8 if c=='TD2' else 0
    # Sunday / major feria
    t=temporal(d)
    sunday_free = d.weekday()==6 and c not in('SUN','SUN1','SUN2')
    if t=='SUN' and sunday_free and fe(d) not in(0,49,56) and not x.title.startswith(('Sanctae Fam','SS. Nominis Jesu')): out.append((1,'domin'))
    if t=='FERM' and c not in('FERM','FERP','VIG','VIGP') : out.append((11,'feria'))
    if t=='FERM' and c=='VIG': out.append((11,'feria'))
    # octaves
    for k,nm,isday in octaves(d):
        own = nm in nk(x.title) and c[:2] in('IN','OC') or c in('OCTPR','INPR') and nm=='epiph'
        if own or (nm=='cordi' and x.title.startswith('Dies octava: SS. Cor')) or c in('INPR','OCTPS') and nm in('cordi','ascen') or c=='INSS' and nm=='corpo' or c=='OCTCC' and nm=='corpo': continue
        if c=='SUN' and False: continue
        if nm=='trini' and fe(d)>=60 and fe(d) not in(61,62): continue
        if isday:
            if w==9 and k!='pr' : out.append((3 if k!='si' else 8,nm)); continue
            out.append((3 if k!='si' else 8,nm)); continue
        if k in('ss','pr'): out.append((2,nm)); continue
        if w: continue
        out.append((9 if k=='so' else 10,nm))
    # impeded saints
    for s,r,n in imp(d):
        if w==9:
            if x.title.startswith(('Epiph','Ascens','Dominica Res','Dominica Pent','Festum SS. T','Festum SS. Corp','Nativitas Dom')): continue
            if r in('3L','M','ML','OCT3L'): continue
        out.append((NUM[r],s))
    # BVM
    solemnoct=any(k in('so','ss','pr') for k,nm,i in octaves(d))
    if d.weekday()==5 and c not in('BVM','DEF') and not isdupl(c) and not solemnoct and not(d.month==1 and 2<=d.day<=13) and c not in('VIGP','FERP') and not(0<=fe(d)<=7 or 49<=fe(d)<=56): out.append((12,'maria'))
    if c in('SUN','SUN1','SUN2') and not solemnoct and not any(r in('TD','D') for s,r,n in imp(d)) and fe(d) not in(-7,7) and not(d.month==1 and d.day<14): out.append((19,'maria'))
    if d.month==1 and (d.day in(2,4) or 7<=d.day<=12) and d.weekday()!=6: out.append((19,'maria'))
    k=fe(d)
    if 7<=k<=37 and not isdupl(c) and not any(kk in('so','ss','pr') for kk,nm,i in octaves(d)) and not (k>7 and c=='SUN' and any(r in('TD','D') for s,r,n in imp(d))): out.append((18,'cruce'))
    return sorted(out)
def norm_site(h,d):
    h=re.sub('^Memoria ','',h); n=nk(h)
    if n.startswith(('dominic',)): 
        if n.startswith('dominicae') or n=='dominica': return 'domin'
    if n in('feriae','de adventu','feriae rogationum','vigiliae ascensionis'): return 'feria'
    if n in('de s maria','de b maria v','de b maria virgine'): return 'maria'
    if n=='de cruce': return 'cruce'
    if 'octav' in n:
        for q in('omnium sanct','concept','epiph','ioseph','ascens','trinit','corporis','cordis','ioannis bapt','petri et p','p n domin','assumpt','rosar','dedicat'):
            if q in n: return {'omnium sanct':'omniu','concept':'conce','epiph':'epiph','ioseph':'josep','ascens':'ascen','trinit':'trini','corporis':'corpo','cordis':'cordi','ioannis bapt':'ioann','petri et p':'petri','p n domin':'domin','assumpt':'assum','rosar':'rosar','dedicat':'dedic'}[q]
    return stem(h)
if __name__=='__main__':
    bad=0;tot=0
    for d in dates():
        x=day(d)
        if x.src!='b24a' or (d.month,d.day)>=(12,24) or (d.month,d.day)==(1,1): continue
        tot+=1
        e=lauds(d); s=[norm_site(m,d) for m in mems(x,'Laudes')]; el=[a[1] for a in e]
        if el!=s:
            tag='ORDER' if sorted(el)==sorted(s) else 'SET'
            bad+=1; print(tag,d,d.strftime('%a'),x.title[:45],cls(d),'\n    exp',e,'\n    site',mems(x,'Laudes'))
    print(tot,bad)
