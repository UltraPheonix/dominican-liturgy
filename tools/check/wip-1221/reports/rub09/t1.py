"""Structural tests built from the Rubricæ generales 1909 (numbers in each message)."""
import json,datetime,re,collections
A=json.load(open('/tmp/qc/out/rub09/facts.json'))
D=sorted(A)
def dt(d): return datetime.date.fromisoformat(d)
def rank(t):
    r=t.split('~')[-1].strip().lower()
    for k in('totum duplex','infra octavam solemnem','infra octavam simplicem','tres lectiones','novem lectiones','duplex','simplex','solemnis'):
        if r.startswith(k): return k
    return 'tempus' 
SEP='2027-01-24';ASH='2027-02-10';PALM='2027-03-21';EAS='2027-03-28';TRI='2027-05-23'
def pasch(d): return EAS<=d<TRI
def septu(d): return SEP<=d<EAS
def advent(d): return '2026-11-29'<=d<='2026-12-24' or d>='2027-11-28' and d<='2027-12-24'
F=collections.OrderedDict()
def fail(k,d,m): F.setdefault(k,[]).append((d,m))
for d in D:
    o=A[d];t=o['t'];r=rank(t);M=o['Matutinum'];L=o['Laudes'];sun=dt(d).weekday()==6
    ps=[p for p in M['ps'] if not p.startswith('Canticum SS. Amb')]
    na=sum(1 for a in M['psant'] if a)-(1 if M['TD'] and M['psant'][-1] else 0)
    # T1
    if pasch(d):
        if (M['noct'],M['nles'],len(ps))!=(1,3,3): fail('T1 Paschal: 1 nocturn 3 pss 3 lessons (II, X.2)',d,(M['noct'],M['nles'],ps,t))
    elif r in('totum duplex','duplex','simplex','solemnis','novem lectiones'):
        if (M['noct'],M['nles'])!=(3,9) or len(ps)!=9: fail('T1 9 lessons 9 psalms (X.2, XXI.4)',d,(M['noct'],M['nles'],ps,t))
        elif len([a for a in M['psant'] if a])<9: fail('T1b 9 antiphons (X.2)',d,(len([a for a in M['psant'] if a]),t))
    elif r in('tres lectiones','infra octavam simplicem','infra octavam solemnem'):
        if (M['noct'],M['nles'],len(ps))!=(1,3,9): fail('T1c 1 nocturn 9 pss 3 lessons (XIII.2, XXI.2)',d,(M['noct'],M['nles'],ps,t))
        aa=[a[0] for a in M['psant'] if a]
        if len(set(aa))>2 : fail('T1d one antiphon over the 9 psalms (XIII.2, XXI.2)',d,(aa,t))
    else:
        fail('T1e tempus',d,(M['noct'],M['nles'],ps,t))
    # T2 Te Deum
    TD=M['TD']
    if pasch(d): exp=True if r in('totum duplex','duplex','simplex','solemnis','infra octavam simplicem','infra octavam solemnem') else None
    elif r in('totum duplex','duplex','solemnis','infra octavam solemnem'): exp=True
    elif r in('simplex','infra octavam simplicem'): exp=not (SEP<=d<=PALM)
    elif r=='tres lectiones': exp=False if ('MM' in t or 'Conf' in t or 'Mart' in t) else (not septu(d))
    else: exp=None
    if exp is None: fail('T2? Te Deum on tempus day (list)',d,(TD,t))
    elif exp!=TD: fail('T2 Te Deum (XIII.4 XIV.2 XV XVII.8 XXI.2 XXII.2)',d,(TD,t))
    # T12 Lauds psalms on feasts
    lp=[re.sub(r' \(.*','',p) for p in L['ps']]
    if r!='tempus' and lp!=['92','99','62','66','Canticum trium Puerorum','148','149','150']: fail('T12 Lauds psalms of a feast (X.3)',d,(L['ps'],t))
    la=[a[0] for a in L['psant'] if a]
    if r in('totum duplex','duplex','simplex','solemnis') and len(la)!=5: fail('T12b five Lauds antiphons (XIV.4)',d,(len(la),t))
    if r in('tres lectiones','infra octavam simplicem','infra octavam solemnem') and len(set(la))!=1: fail('T12c one Lauds antiphon (XIII.4, XXI.3)',d,(la,t))
    # T11 little hours = 1,2,3,5
    if r in('totum duplex','duplex','simplex','solemnis') and len(la)==5:
        for h,i in(('Prima',0),('Tertia',1),('Sexta',2),('Nona',4)):
            a=[x[0] for x in o[h]['psant'] if x]
            if not a or a[0]!=la[i]: fail('T11 antiphons of the Hours = Lauds 1,2,3,5 (X.4)',d,(h,a[:1],la[i],t))
    # T6 Quicumque
    q=any('Symb' in p or 'Quicumque' in p for p in o['Prima']['ps'])
    if sun:
        e=(r!='totum duplex') or 'Trinitatis' in t
        if q!=e: fail('T6 Quicumque on Sunday (XV.2, XVI.2)',d,(q,t))
    elif q: fail('T6 Quicumque on a weekday',d,t)
    # T10 prayer of the Hours
    pr=[(o[h]['prayer'] or [''])[0] if o[h].get('prayer') else '' for h in('Laudes','Tertia','Sexta','Nona')]
    k=[re.sub(r'\W','',p.lower())[:80] for p in pr]
    if len(set(k))>1: fail('T10 same prayer at Lauds, Terce, Sext, None (XXXIV, V)',d,([p[:50] for p in pr],t))
    # T9 memoriae complete
    for h in('Laudes','Vespera'):
        for m in o[h]['mem']:
            if not m['ant'] or not m['v'] or not m['pr'] or any('præparat' in x for x in m['ant']+m['v']+m['pr']): fail('T9 memoria without antiphon, versicle or prayer (XXXII.5)',d,(h,m['h'],bool(m['ant']),bool(m['v']),bool(m['pr']),[x[:60] for x in m['ant']+m['v']+m['pr'] if 'præparat' in x]))
    # T7 Alleluia in RR of the Hours
if __name__=='__main__':
    for k,v in F.items():
        print('\n###',k,len(v))
        for d,m in v[:70]: print('  ',d,str(m)[:260])
