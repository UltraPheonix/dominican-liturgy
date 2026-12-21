"""Vespers of every day: whose are they (site), and whose should they be by §§ XXI.8, XXII.10, XXV (site's own calendar taken as given)."""
import json,datetime,re,sys
sys.path.insert(0,'/tmp/qc/out/rub09')
from load import na
A=json.load(open('/tmp/qc/out/rub09/facts.json'));DD=sorted(A)
from t1 import rank
nn=lambda s:re.sub(r'\W','',na(re.sub(r'^Ant\. ','',s or '')))[:60]
def key(d,h):
    x=A[d][h];p=x.get('prayer') or [''];return nn(p[0])
def ant1(d): 
    for a in A[d]['Laudes']['psant']:
        if a: return nn(a[0])
    return ''
APO=('Matthíæ','Philíppi et Jacóbi','Bárnabæ','SS. Petri et Pauli Apostolórum ~','Jacóbi Ap','Bartholom','S. Matth','Simónis et Judæ','S. Andréæ Ap','S. Thomæ Ap','S. Joánnis Apóstoli et','Convérsio S. Pauli')
ORD=('S. Raymúndi Conf. O.P','S. Catharínæ de Ríciis','S. Vincéntii Ferr','S. Agnétis de Monte','S. Petri Mártyris O.P','S. Catharínæ Senénsis Virg','S. Pii Quinti','S. Antoníni','SS. Joánnis O.P. et Soc','S. Hyacínthi Conf','S. Rosæ a Lima','S. Ludovíci Bertr','S. P. N. Francísci Conf')
EXC=('In Epiphania','In Ascensione','SS. Trinitatis','Corporis Christi ~ Totum','Concéptio immac','Purificátio','Annuntiátio','Assúmptio','Rosarii','S. Thomæ Aquinátis Conf. et Eccl. Doct. O.P. ~ T','S. Joseph Conf. Spon','S. P. N. Domínici Conf. ~','Festívitas Ómnium Sanctórum ~','In Nativitate','paschæ','Pentecostes ~','Cordis Jesu')
BVM=('Præsentátio B. M','Translátio almæ','Exspectátio','Auxílium','Visitátio B','Natívitas B. M','Compassio','Desponsátio','Carmélo','Mercéde','Purissimi')
def level(d):
    t=A[d]['t'];r=rank(t)
    if r=='totum duplex':
        if any(e in t for e in EXC): return 60
        if any(e in t for e in BVM): return 55 if not any(e in t for e in('Carmélo','Mercéde','Purissimi')) else 42
        if t.startswith(('Translá','Commemorá')): return 40
        if any(e in t for e in APO): return 50
        if any(e in t for e in ORD): return 45
        return 40
    if r=='duplex': return 30
    if 'Dominica' in t and r=='tempus': return 29
    if r=='solemnis': return 28
    if r=='infra octavam solemnem': return 27
    if r=='simplex': return 20
    if r=='infra octavam simplicem': return 19
    if r=='tres lectiones': return 10
    return 0
nxt=lambda d:str(datetime.date.fromisoformat(d)+datetime.timedelta(1))
def site(d):
    n=nxt(d);v=A[d]['Vespera'];pv=key(d,'Vespera');a=nn((v['psant'][0] or [''])[0]) if v['psant'] else ''
    o='?'
    if pv and pv==key(d,'Laudes'): o='praec'
    if n in A and pv and pv==key(n,'Laudes'): o='sequ' if o=='?' else 'both'
    ao='X' if a and a==ant1(d) else 'Y' if n in A and a and a==ant1(n) else '-'
    return o,ao,v['ps']
LV={d:level(d) for d in DD}
def td(d): return LV[d]>=40
def expect(d):
    n=nxt(d)
    if n not in LV: return None
    x,y=LV[d],LV[n]
    if x>=40 and y>=40:
        if x>y: return 'praec'
        if y>x: return 'sequ'
        # equal: first keeps, unless Y would have neither
        z=nxt(n)
        # does Y keep its second Vespers?
        if z in LV and LV[z]>=40 and expect(n)=='sequ': return 'sequ'
        return 'praec'
    if x>=40: return 'praec'
    if y>=40: return 'sequ'
    if x==30 and y==30:
        # length of the series of Duplex
        s=d
        while True:
            p=str(datetime.date.fromisoformat(s)-datetime.timedelta(1))
            if p in LV and LV[p]==30: s=p
            else: break
        e=n
        while nxt(e) in LV and LV[nxt(e)]==30: e=nxt(e)
        p=str(datetime.date.fromisoformat(s)-datetime.timedelta(1))
        ln=(datetime.date.fromisoformat(e)-datetime.date.fromisoformat(s)).days+1
        lastimp=nxt(e) in LV and LV[nxt(e)]>=40
        firstimp=p in LV and LV[p]>=40
        if ln==2:
            if not firstimp and not lastimp: return 'split'
            if firstimp and lastimp: return 'split'
            if firstimp and not lastimp: return 'praec'
            return 'sequ'
        if n==e and lastimp: return 'split'
        return 'praec'
    if x==30: return 'praec'
    if y==30 and x==29: return 'split'
    if y==30: return 'sequ'
    return None
if __name__=='__main__':
    bad=0
    for d in DD[:-1]:
        s=site(d);e=expect(d);n=nxt(d)
        got='split' if s[0]=='sequ' and s[1]=='X' else s[0]
        if got=='both': continue
        if e is None or (got!=e):
            bad+=1
            print(d,'LV',LV[d],LV[n],'| exp',e,'| site',got,s[1],'|',A[d]['t'][:52],'-->',A[n]['t'][:52],'| mem:',[m['h'][8:40] for m in A[d]['Vespera']['mem']])
    print(bad)
