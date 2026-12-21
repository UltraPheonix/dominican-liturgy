"""Expected Memoriæ at Vespers against the site's lists."""
import sys;sys.path.insert(0,'/tmp/qc/out/rub09')
from mem import *
LAUDONLY=set()
def expV(d):
    n=nxt(d)
    if n not in A: return []
    e=[];o=site(d);t=A[d]['t'];u=A[n]['t'];r=rank(t);q=rank(u)
    x,y=LV[d],LV[n]
    if o[0]=='praec' or (o[0]=='?' and o[1]=='X'):
        if q in('totum duplex','duplex','simplex','tres lectiones') : e.append(('Y',u))
    else:
        if r in('totum duplex','duplex','simplex'): e.append(('X',t))
    for a,rr in CAL.get(n[5:],[]):
        if rr=='Memoria' and not a.startswith('Octava') and a[:14] not in u: e.append(('F',a))
        if rr=='Tres Lectiones' and not a.startswith('Octava') and a[:14] not in u: e.append(('3L',a))
    for nm,kind,i in octs(d):
        if noOct(d,kind!='sol'): continue
        w=nm.split()[0]
        # tomorrow's Vespers excluded days (first Vespers of Ascension, Assumption, Pentecost, Corpus Christi)
        if noOct(n,kind!='sol') and not(kind=='sol' and n=='2027-05-06'): continue
        if ('Oct' in t and w in t and o[0]=='praec') or ('Oct' in u and w in u and o[0]=='sequ'): continue
        if i==0 and o[0]=='praec': continue
        if i==7 and kind=='solo': continue
        if kind=='solo' and LV[n]>=30 and i<6: continue
        e.append(('O%d'%i,nm))
    if sunday(n) and 'Dominica' not in u and n not in('2027-05-09','2027-05-30','2027-05-23') and not n.endswith('-12-27') and not n.endswith('-12-26') and n!='2027-01-03': e.append(('SUN','Dominicæ'))
    if sunday(d) and o[0]!='praec' and 'Dominica' in t: e.append(('SUN','Dominicæ'))
    if sunday(d) and 'Dominica' not in t and not d.endswith('-12-27')and not d.endswith('-12-26') and d!='2027-01-03': e.append(('SUN','Dominicæ'))
    adv='2026-11-29'<=d<='2026-12-23' or '2027-11-28'<=d<='2027-12-23'; len_='2027-02-10'<=d<='2027-03-19'
    if (adv or len_ or d in('2027-05-03','2027-05-04')) and not sunday(d) and not sunday(n) and not(r=='tempus' and o[0]=='praec'): e.append(('FER','Feriæ'))
    return e
if __name__=='__main__':
    def norm(s): return na(re.sub(r'^Memoria (de |diei )*','',s))
    cnt=0
    for d in DD[:-1]:
        e=expV(d);got=[m['h'] for m in A[d]['Vespera']['mem']]
        g=[norm(x) for x in got];miss=[]
        for k,x in e:
            x1=re.sub(r' ~.*','',x)
            w=[z.strip('.,()') for z in na(x1).split()]
            key=[z[:6] for z in w if len(z)>4 and z not in('conf','virg','mart','octava','sociorum','festivitas','translatum')]
            hit=[i for i,qq in enumerate(g) if key and key[0] in qq] or [i for i,qq in enumerate(g) if len(key)>1 and key[1] in qq]
            if hit: g[hit[0]]='#'
            else: miss.append((k,x1))
        extra=[got[i] for i,qq in enumerate(g) if qq!='#']
        extra=[x for x in extra if x not in('Memoria de Cruce',)]
        if miss or extra: cnt+=1;print(d,datetime.date.fromisoformat(d).strftime('%a'),site(d)[0],A[d]['t'][:45],'->',A[nxt(d)]['t'][:40],'| MISSING',miss,'| EXTRA',extra)
    print(cnt)
