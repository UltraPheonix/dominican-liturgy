from vmodel2 import *
def orat_vesp_winner(d):
    """which Office the site's Vespers belong to: compare the collect of Vespers with Lauds collect of d and d+1"""
    def coll(x,h):
        for hd,ls in blocks(x,h):
            if hd=='Oratio':
                for f,l in ls:
                    if not l.startswith(('<n>','<r>')) and nk(l) not in('oremus','') : return nk(l)[:60]
    x=day(d);n=day(d+T1)
    return coll(x,'Vespera'),coll(x,'Laudes'),coll(n,'Laudes')
def expected(d):
    n=d+T1; ca,cb=cls(d),cls(n); r=rule(d,n); a,b=day(d),day(n)
    tca,tcb=tc(ca),tc(cb); out=[]; k=fe(d)
    # winner
    if r in(1,3): w='seq'
    elif r in(2,4): w='prec'
    elif r==5: w='cap'
    elif r==6: w='prec' if nobler(d,n)[0]<0 else 'seq'
    elif r==0: w='prec'
    else: w=None
    # Sundays within privileged octaves lack I Vespers (§ XXXI.4)
    if cb=='SUN' and any(kk in('ss','pr') for kk,nm,i in octaves(n)) : w='prec'; r='4*'
    # Sunday major yields only to TD1/TD2 (XXXI.3); feasts of the Lord vs Sunday minor
    if cb in('SUN',) and tca in('TD',) and LORD.search(a.title) and not 'Purissimi' in a.title: w='prec'; r=4
    # ferial cases
    if w is None:
        order={'FER':0,'VIG':0,'VIGP':0,'BVM':0,'FERM':0,'FERP':0}
        if tca in('FER','VIG','FERM','FERP','BVM','3L','DEF','VIGP'):
            w='seq' if cb not in('FER','VIG','FERM','FERP') else 'prec'; r='F1'
            if tca in('BVM','3L') and cb in('FER','FERM'): w='seq'
            if tca=='3L': w='seq'
        else:
            # after a feast, a feria / vigil follows: Vespers of the feast (SD+); after Simplex too? § XV.1: 3L ends at None; Simplex has II Vespers
            w='prec'; r='F2'
    win = cls(d) if w=='prec' else cls(n)
    W_={'TD1':9,'TD2':8}.get(tc(win),0); wt=(a if w=='prec' else b).title
    # concurring office
    conc=[]
    ra=tca; rb=tcb
    def nm(x): return stem(x.title)
    def isoct(x): return x.rank.startswith(('Infra Oct','Dies Oct'))
    if w=='prec' and r in(4,5,6):
        if cb in('SUN','SUN1','SUN2'): conc.append((0,'domin'))
        elif cb in('BVM',): conc.append((12,'maria'))
        elif cb in('3L',): conc.append((14,nm(b)))
        elif not cb.startswith(('IN',)): conc.append((0,[q for k_,q,i in octaves(n) if i][0] if isoct(b) and [q for k_,q,i in octaves(n) if i] else nm(b)))
    if w!='prec' and r in(3,5,6):
        if ca in('SUN','SUN1','SUN2'): conc.append((0,'domin'))
        elif not ca.startswith('IN'): 
            if not (W_==8 and ca in('SD','S','OCTSI')) and not (W_==9 and ca in('TD','D','SD','S','OCTSI','OCTSO')): conc.append((0,[q for k_,q,i in octaves(d) if i][0] if isoct(a) and [q for k_,q,i in octaves(d) if i] else nm(a)))
    # impeded of today (II Vesp) and tomorrow (I Vesp)
    oth=[]
    for s,rr,t in imp(d):
        if rr in('3L','M','ML','OCT3L'): continue
        if W_==9 and rr not in('TD1','TD2'): continue
        if W_==8 and w!='prec' and rr in('SD','S'): continue
        oth.append((NUM[rr],s))
    lect_after= ca in('TD1','TD2','TD','D','OCTSO','OCTPR','OCTCC','OCTPS')
    for s,rr,t in imp(n):
        if rr=='ML': continue
        if rr in('3L','M','OCT3L') and W_: continue
        if rr=='3L' and lect_after: continue
        if W_==9 and w!='prec' and rr not in('TD1','TD2'): continue
        oth.append((NUM[rr]-0.01,s))
    # temporal
    for q,dd in((temporal(d),d),(temporal(n),n)):
        own=(dd==d and w=='prec') or (dd==n and w!='prec')
        c=cls(dd)
        if q=='SUN' and c not in('SUN','SUN1','SUN2') and fe(dd) not in(0,49,56) and not day(dd).title.startswith(('Sanctae Fam','SS. Nominis','Festum SS. T')): oth.append((1,'domin'))
    if temporal(n)=='FERM' or temporal(d)=='FERM':
        # feria major commemorated daily: Vespers belongs to the feria of day d (or n if d is Sunday/impeded)
        if n.weekday()!=6 and not (d.weekday()==6) and temporal(d)=='FERM' and not (w=='prec' and ca in('FERM','FERP','VIG')) and not (w!='prec' and cb in('FERM','FERP')): oth.append((11,'feria'))
        elif d.weekday()==6 and False: pass
        elif n.weekday()==6 and w=='prec' and ca not in('FERM','FERP','VIG'): pass
    # octaves
    seen=set()
    for dd,offs in((d,octaves(d)),(n,octaves(n))):
        for kk,q,isday in offs:
            own=(dd==d and w=='prec' and rank_is_oct(a,q)) or (dd==n and w!='prec' and rank_is_oct(b,q))
            if own or q in seen: 
                seen.add(q); continue
            if q in [c[1] for c in conc]: continue
            if isday:
                if dd==n and W_==9 and kk!='pr' : pass
                if W_==9 and kk not in('pr','ss') and dd==d: continue
                oth.append((3 if kk!='si' else 8,q)); seen.add(q); continue
            if kk in('so','si') and W_: continue
            if q=='trini' and fe(dd)>=60 and not(fe(d)==61): continue
            oth.append((2 if kk in('pr','ss') else 9 if kk=='so' else 10,q)); seen.add(q)
    oth=[o for o in oth if not any(p[1]==o[1] and p[0]<o[0] for p in oth)]
    # an octave memoria is dropped when Vespers is of that octave
    if w=='prec': oth=[o for o in oth if not(o[1] in [q for kk,q,i in octaves(d)] and rank_is_oct(a,o[1]))]
    else: oth=[o for o in oth if not(o[1] in [q for kk,q,i in octaves(n)] and rank_is_oct(b,o[1]))]
    # BVM in Sabbato at Friday Vespers
    solemn=any(kk in('so','ss','pr') for kk,q,i in octaves(d)+octaves(n))
    dupl_v = tc(win) in('TD1','TD2','TD','D','OCTSO','OCTPR')
    if n.weekday()==5 and cb!='BVM' and not dupl_v and ca not in('DEF',) and not solemn and not(n.month==1 and 2<=n.day<=13) and not(-3<=fe(n)<=7 or 48<=fe(n)<=56): oth.append((12,'maria'))
    if n.weekday()==5 and cb!='BVM' and False: pass
    # Sunday BVM
    for dd,own in((d,w=='prec'),(n,w!='prec')):
        if own and cls(dd) in('SUN','SUN1','SUN2') and not any(kk in('so','ss','pr') for kk,q,i in octaves(dd)) and not any(rr in('TD','D') for s,rr,t in imp(dd)) and fe(dd) not in(-7,7) and not(dd.month==1 and dd.day<14): oth.append((19,'maria'))
    if d.month==1 and (d.day in(4,) or 7<=d.day<=11) and w=='prec' and d.day!=10: oth.append((19,'maria'))
    # Cross
    if (0<=k<=37) and not dupl_v and not any(kk in('so',) for kk,q,i in (octaves(d) if w=='prec' else octaves(n))):
        dd=d if w=='prec' else n
        if not(cls(dd)=='SUN' and any(rr in('TD','D') for s,rr,t in imp(dd))) and fe(n)<39: oth.append((18,'cruce'))
    elif 0<=k<=2: oth.append((18,'cruce'))
    if 0<=k<=2: oth.append((19,'maria'))
    oth=sorted(set(oth))
    return w,r,[c[1] for c in conc]+[o[1] for o in oth if o[1] not in [c[1] for c in conc]]
def rank_is_oct(x,q):
    if not x.rank.startswith(('Infra Oct','Dies Oct')): return False
    n=nk(x.title); keys={'omniu':'omnium','conce':'concept','epiph':'epiph','josep':'ioseph','ascen':'ascens','trini':'trinit','corpo':'corpus','cordi':'cor iesu','ioann':'ioannis','petri':'petri','domin':'dominici','assum':'assumpt','rosar':'rosar','dedic':'dedicat'}
    return keys[q] in n
if __name__=='__main__':
    bad=tot=0
    for d in dates():
        n=d+T1
        if n>D.date(2027,12,31): continue
        if day(d).src!='b24a' or day(n).src!='b24a' or (d.month,d.day)>=(12,24) or (d.month,d.day)==(1,1): continue
        tot+=1
        w,r,e=expected(d); s=[norm_site(m,d) for m in mems(day(d),'Vespera')]
        v,l,m=orat_vesp_winner(d)
        sw='prec' if v==l and v!=m else 'seq' if v==m and v!=l else '='if v==l else '?'
        flag=[]
        if sw in('prec','seq') and (sw=='prec')!=(w=='prec'): flag.append('WINNER')
        if e!=s: flag.append('ORDER' if sorted(e)==sorted(s) else 'SET')
        if sw=='?' : flag.append('collect?')
        if flag and not(flag==['collect?']):
            bad+=1; print(' '.join(flag),d,d.strftime('%a'),day(d).title[:40],cls(d),'->',day(n).title[:40],cls(n),'| rule',r,w,'site',sw,'\n    exp ',e,'\n    site',mems(day(d),'Vespera'))
    print(tot,bad)
