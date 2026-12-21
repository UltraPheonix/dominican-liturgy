"""Independent occurrence and transfer engine from Rubr. gen. 1909 §§ III, IX, XIV.5-6, XXI.7, XXII.2, XXII.9, XXIII, XXIV. Input: the Calendarium (vol. 2 pdf 23-35)."""
import datetime,sys,json,re
sys.path.insert(0,'/tmp/qc/out/rub09')
T=datetime.timedelta
def easter(y):
    a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4;l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451
    mo=(h+l-7*m+114)//31;da=(h+l-7*m+114)%31+1
    return datetime.date(y,mo,da)
CAL={}
for l in open('/tmp/wt-qc/tools/b09/calendar1909.txt'):
    if l.startswith('#') or not l.strip(): continue
    k,t,r=l.rstrip('\n').split('|')
    if k=='10-19': r='Simplex'   # Calendarium and p. 895: SIMPLEX
    CAL.setdefault(k,[]).append((t,r))
RK={'Totum Duplex':4,'Duplex':3,'Simplex':2,'Tres Lectiones':1,'Memoria':0}
APOST=('Matthíæ','Philíppi et Jacóbi','Bárnabæ','Petri et Pauli Ap','Jacóbi Ap','Bartholom','Matth','Simónis et Judæ','Andréæ Ap','Thomæ Ap','Joánnis Apóstoli et')
ORDS=('Raymúndi Conf','Catharínæ de Ríciis V','Thomæ Aquinátis Conf. et Eccl. Doct. O.P.','Vincéntii Ferr','Agnétis de Monte','Petri Mártyris','Catharínæ Senénsis Virg','Pii Quinti','Antoníni','Joánnis O.P. et Soc','P. N. Domínici Conf','Hyacínthi Conf','Rosæ a Lima','Ludovíci Bertr')
OCT=('Raymúndi','Ríciis','Vincéntii Ferr','Agnétis de Monte','Pii Quinti','Antoníni','Martíni Ep','Catharínæ Virg. et Mart','Hyacínthi','Rosæ a Lima','Ludovíci Bertr','Joánnis O.P.','Petri Márt','Catharínæ Senénsis Virg')
PASSN=('Commemoratio Passionis','Oratio D. N.','Lanceæ','Sindonis','Quinque Vuln','Pretiosissimi','Compassio')
def tb(t):
    # equal rite on one day: the feasts of the Passion keep their day (XXIV.2), Rosary over S. Francis (XXIV.13), Our Lord's over B. Gundisalvus
    if any(p in t for p in ('Purificátio','Annuntiátio','Joseph Conf. Spon','Thomæ Aquinátis Conf. et Eccl. Doct. O.P.')) and 'Translá' not in t: return -1   # first class (XI.2b)
    return 0 if any(p in t for p in PASSN) or 'Rosarii' in t or 'Inventio D' in t else 1
def prio(t,r):
    if any(p in t for p in PASSN): return -1    # must find a place within Lent (XXIV.2); Ordo 1913, 11 Mar.
    if r==4 and any(a in t for a in APOST): return 0
    if r==4 and not t.startswith(('Translá','Commemorá','B.')) and any(a in t for a in ORDS): return 1
    return 5
def year(y,pending=None,log=None,only_strict=True):
    E=easter(y);W=lambda n:E+T(n)
    A1=[d for d in (datetime.date(y,11,27)+T(i) for i in range(7)) if d.weekday()==6][0]
    SEP=W(-63);ASH=W(-46)
    mov={}
    def m(d,t,r=4): mov.setdefault(d,[]).append((t,r))
    m(W(-61),'Oratio D. N. J. C. in Monte Oliveti');m(W(-54),'Commemoratio Passionis D. N. J. C.');m(W(-52),'Translatio S. Catharinæ Senensis V. O. P.')
    m(W(-37),'SS. Lanceæ et Clavorum D. N. J. C.');m(W(-30),'SS. Sindonis D. N. J. C.');m(W(-23),'SS. Quinque Vulnerum D. N. J. C.');m(W(-16),'Pretiosissimi Sanguinis D. N. J. C.');m(W(-9),'Compassio B. Mariæ')
    m(W(21),'Patrocinium S. Joseph')
    m(W(68),'SS. Cordis Jesu');m(W(70),'Purissimi Cordis B. Mariæ V.')
    sun=lambda a,b:[d for d in (datetime.date(y,a,b)+T(i) for i in range(7)) if d.weekday()==6][0]
    m(sun(8,16),'S. Joachim Conf. Patris B. Mariæ V.')
    m(sun(9,9),'SS. Nominis B. Mariæ')
    m(sun(11,8),'Patrocinium B. Mariæ V.')
    # SS. Rosarii: first Sunday of October
    m(sun(10,1),'Festivitas SS. Rosarii B. Mariæ V.')
    ic=[d for d in (datetime.date(y,1,7)+T(i) for i in range(7)) if d.weekday()==6]
    if ic[0]!=datetime.date(y,1,13): m(ic[0],'Inventio D. N. J. C. in medio Doctorum')
    out={};pend=list(pending or [])   # (arrival date, title, rank, prio)
    seats={}
    PRIV=('Purificátio','Concéptio immac','Thomæ Aquinátis Conf. et Eccl. Doct. O.P.','Joseph Conf. Spon','Annuntiátio')
    d=datetime.date(y,1,1)
    while d.year==y:
        k=d.strftime('%m-%d');wd=d.weekday();items=[(t,RK[r]) for t,r in CAL.get(k,[]) if r in RK]
        octs=[(t,r) for t,r in CAL.get(k,[]) if t.startswith('Octava') or r=='Solemnis']
        items=[(t,r) for t,r in items if not t.startswith('Octava')]
        if 'Translátio S. Thomæ' in str(items) and False: pass
        items=[(t,r) for t,r in items]+mov.get(d,[])
        for s in seats.pop(d,[]): items.append((s,9))
        feasts=sorted([x for x in items if x[1]>=2],key=lambda x:(-x[1],))
        blocked=None;allowpriv=False
        if d in(ASH,) or W(-7)<=d<=W(7): blocked='hebd'
        elif d in(W(39),W(46)) or W(48)<=d<=W(56): blocked='asc/pent'
        elif W(60)<=d<=W(67): blocked='CC'; 
        elif d==W(68): blocked='SCJ'
        elif k in('01-01','01-02','01-03','01-04','01-05','01-06','01-13','11-02','12-24','12-25','12-26','12-27','12-28','12-29','12-30','12-31'): blocked='nat'
        elif wd==6 and (d>=A1 or SEP<=d<=W(7)): blocked='sun';allowpriv=True
        keep=None
        if d==W(56): keep=('Festum SS. Trinitatis',9)
        elif d==W(60): keep=('In Festo Corporis Christi',9)
        elif blocked in('CC','SCJ') and any(('Natívitas S. Joánnis' in t or 'SS. Petri et Pauli Ap' in t) for t,r in feasts) and d!=W(60): 
            keep=[x for x in feasts if 'Natívitas S. Joánnis' in x[0] or 'SS. Petri et Pauli Ap' in x[0]][0]
        elif blocked=='SCJ': keep=[x for x in feasts if 'Cordis Jesu' in x[0]][0]
        elif blocked=='nat': keep=feasts[0] if feasts and k!='01-05' and k!='01-02' else ('(tempus %s)'%k,9)
        elif blocked=='sun':
            c=[x for x in feasts if any(p in x[0] for p in PRIV)]
            if c and not(d==A1 or d in(W(-42),W(-14)) and 'Purificátio' not in c[0][0]): keep=c[0]
        elif not blocked and not keep:
            c=[x for x in feasts]
            # Simplex on a Sunday outside solemn octaves is transferred; Duplex/Simplex on a solemn octave day
            if any(r=='Solemnis' for t,r in octs): c=[x for x in c if x[1]>=4]
            if wd==6: c=[x for x in c if x[1]>=3]
            if c: 
                c.sort(key=lambda x:(-x[1], tb(x[0]), prio(*x)))
                keep=c[0]
        kept=None
        if keep: kept=keep[0]
        for x in feasts:
            if x is keep: continue
            t,r=x
            if r>=2 and 'Cordis Jesu' in t: seats.setdefault(d+T(1),[]).append(t);continue
            if 'Annuntiátio' in t: seats.setdefault(W(8) if d>=W(-7) else d+T(1),[]).append(t);continue
            if 'S. Joseph Conf. Spon' in t: seats.setdefault(W(10) if d>=W(-7) else d+T(1),[]).append(t);continue
            if 'P. N. Francísci Conf' in t: seats.setdefault(d+T(1),[]).append(t);continue
            if 'Compassio' in t: seats.setdefault(d+T(1),[]).append(t);continue
            pend.append((d,t,r if r<9 else 4,prio(t,r)))
        simploct=any(t.startswith('Octava') and r=='Simplex' for t,r in octs) or any(r=='Solemnis' for t,r in octs)
        if not kept and not blocked and wd!=6 and not simploct and not(W(-7)<=d<=W(7)):
            # vacant feria: Simplex that cannot be moved later is not modelled; Duplex and above by order
            q=[p for p in pend if p[2]>=3 and not(p[3]==-1 and not(ASH<d<W(-7)))]
            if q:
                hasoct=lambda p: p[2]==4 and any(o in p[1] for o in OCT)
                q.sort(key=lambda p:(p[3],p[0]))
                c=q[0];pend.remove(c);kept=c[1]+' (e %s)'%c[0].strftime('%d %b')
        # simplex feast expires after 15 days
        pend=[p for p in pend if not(p[2]==2 and (d-p[0]).days>15)]
        out[d]=kept or ('Octava: '+'; '.join(t for t,r in octs if r!='Memoria') if octs and not all(r=='Memoria' for t,r in octs) else None) or ('Dominica' if wd==6 else None)
        d+=T(1)
    return out,pend
if __name__=='__main__':
    from load import na
    p=None
    o26,p=year(2026)
    print('pending at the end of 2026:',[(str(a),b) for a,b,c,e in p])
    print('transferred in 2026 (from Aug):')
    for d in sorted(o26):
        if '(e ' in str(o26[d]) and d>=datetime.date(2026,4,1): print('  ',d,o26[d])
    A=json.load(open('/tmp/qc/out/rub09/facts.json'))
    o27,p27=year(2027)
    print('pending at the end of 2027:',[(str(a),b) for a,b,c,e in p27])
    n=0
    for d in sorted(A):
        dd=datetime.date.fromisoformat(d);x=(o26 if dd.year==2026 else o27).get(dd);t=A[d]['t']
        a=set(w for w in re.findall(r'\w{5,}',na(x or '')) if w not in('confessoris','octava','martyris','virginis'))
        b=set(re.findall(r'\w{5,}',na(t)))
        if x is None or x.startswith('(tempus') or x=='Dominica':
            if not('Dominica' in t or 'infra Oct' in t or 'Officium' in t or 'Fer' in t or 'Sabb' in t or 'Oct' in t or 'Vigilia' in t or 'Tres' in t): print('DIFF',d,dd.strftime('%a'),'| RUBRIC:',x,'| SITE:',t);n+=1
        elif not a&b: print('DIFF',d,dd.strftime('%a'),'| RUBRIC:',x,'| SITE:',t);n+=1
    print(n)
