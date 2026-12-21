"""Expected Memoriæ at Lauds and Vespers (§§ XII, XIII, XIX, XXI.6-8, XXII.3, XXIII, XXXII) against the site's lists."""
import json,datetime,re,sys
sys.path.insert(0,'/tmp/qc/out/rub09')
from load import na
from t1 import rank
from conc import A,DD,LV,nxt,site,level
T=lambda d,n:str(datetime.date.fromisoformat(d)+datetime.timedelta(n))
CAL={}
for l in open('/tmp/wt-qc/tools/b09/calendar1909.txt'):
    if l.startswith('#') or not l.strip(): continue
    k,t,r=l.rstrip('\n').split('|');CAL.setdefault(k,[]).append((t,r))
SOL={'Conceptiónis':('12-08','12-15'),'Joseph':('03-19','03-26'),'Annuntiatiónis':None,'Assumptiónis':('08-15','08-22'),'Augustíni':('08-28','09-04'),'P. N. Domínici':('08-04','08-11'),'Omnium Sanctórum':('11-01','11-08'),'Petri et Pauli':('06-29','07-06'),'Francísci':('10-04','10-11'),'Rosarii':'ros','Thomæ Aquinátis':('03-07','03-14'),'Catharínæ Senénsis':('04-30','05-07'),'Ascens':('05-06','05-13'),'Trinit':('05-23','05-30')}
SIM={'Raymúndi':('01-23','01-30'),'Catharínæ de Rí':('02-13','02-20'),'Vincéntii O':('04-06','04-13'),'Agnétis Virg. O':('04-20','04-27'),'Petri Mart':('04-29','05-06'),'Pii Quinti':('05-05','05-12'),'Antoníni':('05-10','05-17'),'Joánnis Baptístæ':('06-24','07-01'),'Visitatiónis':('07-02','07-09'),'Joánnis et Soc':('07-09','07-16'),'Maríæ Magd':('07-22','07-29'),'Lauréntii':('08-10','08-17'),'Hyacínthi':('08-16','08-23'),'Rosæ a Lima':('08-30','09-06'),'Nativitátis B':('09-08','09-15'),'Michaélis':('09-29','10-06'),'Ludovíci':('10-10','10-17'),'Martíni':('11-11','11-18'),'Catharínæ Virg. et M':('11-25','12-02'),'Epiphaníæ':('01-06','01-13')}
SOLO={'Vincéntii Mart':('01-22','01-29'),'Andréæ':('11-30','12-07')}
def octs(d):
    """octaves running on day d: (name, kind, position 0=feast ... 7=octave day)"""
    y=d[:4];o=[]
    for D,kind in((SOL,'sol'),(SIM,'sim'),(SOLO,'solo')):
        for n,sp in D.items():
            if sp is None: continue
            if sp=='ros': sp=('10-04','10-11') if y=='2026' else ('10-03','10-10')
            if n=='Vincéntii O' and y=='2026': continue
            if y=='2026' and n in('Ascens','Trinit'): continue
            a=y+'-'+sp[0]
            i=(datetime.date.fromisoformat(d)-datetime.date.fromisoformat(a)).days
            if 0<=i<=7:o.append((n,kind,i))
    return o
def noOct(d,simp=True):
    """days on which no Memoria of (simple) octaves is made"""
    k=d
    if '2027-03-21'<=d<='2027-04-04' : return True
    if d in('2027-05-06',) and simp: return True
    if d.endswith('-08-15') and simp: return True
    if '2027-05-16'<=d<='2027-05-23' : return True
    if '2027-05-27'<=d<='2027-06-03': return True
    return False
def sunday(d): return datetime.date.fromisoformat(d).weekday()==6
def expL(d):
    e=[];k=d[5:];t=A[d]['t'];r=rank(t)
    for x,rr in CAL.get(k,[]):
        if rr=='Memoria' and not x.startswith('Octava') and x[:14] not in t: e.append(('F',x))
        if rr=='Tres Lectiones' and not x.startswith('Octava') and x[:14] not in t: e.append(('3L',x))
    for n,kind,i in octs(d):
        if noOct(d,kind!='sol') or i==0: continue
        if kind=='sol' and n in('Ascens',) and i==7: continue
        if rank(t) in('solemnis','simplex','infra octavam solemnem','infra octavam simplicem') and n.split()[0] in t and 'Oct' in t: continue
        if kind=='solo' and LV[d]>=30 and i<7: continue
        e.append(('O%d'%i,n))
    if sunday(d) and 'Dominica' not in t: e.append(('SUN','Dominicæ'))
    adv='2026-11-29'<=d<='2026-12-23' or '2027-11-28'<=d<='2027-12-23'; len_='2027-02-10'<=d<='2027-03-20'
    if (adv or len_ or d in('2027-05-03','2027-05-04')) and not sunday(d) and not(rank(t)=='tempus'): e.append(('FER','Feriæ'))
    return e
if __name__=='__main__':
    def norm(s): return na(re.sub(r'^Memoria (de |diei )*','',s))
    for d in DD:
        e=expL(d);got=[m['h'] for m in A[d]['Laudes']['mem']]
        g=[norm(x) for x in got];miss=[]
        for k,x in e:
            w=na(x).split()
            key=[z for z in w if len(z)>4 and z not in('conf.','virg.','mart.','octava')][:2] or w[:2]
            if x=='Omnium Sanctórum' : key=['omnium']
            hit=[i for i,q in enumerate(g) if all(z.strip('.,') [:6] in q for z in key[:1])]
            if hit: g[hit[0]]='#'
            else: miss.append((k,x))
        extra=[got[i] for i,q in enumerate(g) if q!='#']
        extra=[x for x in extra if x not in('Memoria de Beata Maria','Memoria de Cruce')]
        if miss or extra: print(d,datetime.date.fromisoformat(d).strftime('%a'),A[d]['t'][:60],'| MISSING',miss,'| EXTRA',extra)
