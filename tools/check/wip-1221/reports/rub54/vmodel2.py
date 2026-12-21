from vmodel import *
W={'TD1':9,'TD2':8,'TD':7,'D':6,'SD':5,'S':4,'OCTSI':4,'3L':3,'OCT3L':3}
# Tabella II : rows preceding, columns following, -> rule
COL=['3L','BVM','INSI','INSO','INPR','S','SD','D','TD','OCTSO','TD2','TD1','SUN']
T2={'SUN':[4,0,4,4,4,4,4,4,4,4,3,3,0],'TD1':[2,2,2,2,4,4,4,4,4,4,4,6,4],'TD2':[2,2,2,2,4,4,4,4,4,4,6,3,4],'OCTPR':[2,2,4,4,4,4,4,4,4,4,3,3,4],
'OCTSO':[2,2,4,4,4,4,4,4,4,5,3,1,3],'TD':[2,2,4,4,4,4,4,4,6,3,3,1,3],'D':[2,2,4,4,4,4,4,5,3,3,3,1,3],'SD':[4,4,4,4,4,4,5,3,3,3,1,1,3],'S':[4,4,4,4,4,5,3,3,3,3,1,1,3],
'INPR':[0,0,0,0,0,3,3,3,3,3,3,3,3],'INSO':[0,0,0,0,0,3,3,3,3,3,1,1,3],'INSI':[0,0,0,0,0,3,3,3,3,3,1,1,3]}
def tc(c): return {'SUN1':'SUN','SUN2':'SUN','OCTSI':'S','OCTPS':'OCTPR','OCTCC':'OCTPR','INSS':'INPR','OCT3L':'3L'}.get(c,c)
FERIAT=['Circumcisio','Inventio S. Crucis','Purificatio','Annuntiatio','Conceptio','Assumptio','Nativitas','S. Michaelis','S. Joseph','Solemnitas S. Jos','S. Andreæ Ap','S. Thomæ Ap','S. Joannis Ap','S. Matthiæ','SS. Philippi','SS. Petri et Pauli Ap','S. Jacobi','S. Bartholomæi','S. Matthæi','SS. Simonis','S. Stephani Prot','SS. Innocent','S. Annæ','S. Laurentii Mart','S. Joachim','Festivitas Omnium Sanctorum ','Festivitas Omnium Sanctorum~']
SEC=['SS. Cordis','SS. Rosarii','Patrocinium S. Th','SS. Nominis','Inventio','Pretiosissimi','Septem Dol','Festivitas Omnium Sanctorum O. P','Apparitio','Compass','Commemoratio','B. Mariæ V. de Merc','Patrocinium B','S. Gabriel','S. Raphael','Cathedra','Conversio','S. Petri Ap. ad','Impressio','Sanctae Fam','Exaltatio']
def dig(t):
    if LORD.search(t): return 0
    if BVM.search(t) and not t.startswith(('S. Joachim','S. Annæ','S. Joseph','Solemnitas','SS. Septem')): return 1
    if re.search('Archang|Arch\\.|Angelorum',t): return 2
    if 'Joannis Bapt' in t and 'Salle' not in t: return 3
    if 'S. Joseph' in t and 'Calas' not in t: return 4
    if re.search('Apost|Ap\\.|S\\. Petri$',t): return 5
    if 'Evang' in t: return 6
    return 7
def nobler(a,b):
    """-1 if a (preceding) nobler, 1 if b, 0 parity: § XXVIII.1 b-d"""
    ta,tb=day(a).title+'~',day(b).title+'~'
    ka=(0 if ta.startswith(tuple(FERIAT)) else 1, 1 if ta.startswith(tuple(SEC)) else 0, dig(ta)); kb=(0 if tb.startswith(tuple(FERIAT)) else 1,1 if tb.startswith(tuple(SEC)) else 0,dig(tb))
    return (-1 if ka<kb else 1 if ka>kb else 0),ka,kb
def rule(a,b):
    ca,cb=tc(cls(a)),tc(cls(b))
    if ca in T2 and cb in COL: return T2[ca][COL.index(cb)]
    return None
if __name__=='__main__':
    for d in dates():
        n=d+T1
        if n>D.date(2027,12,31): continue
        if day(d).src!='b24a' or day(n).src!='b24a': continue
        r=rule(d,n)
        if r in(5,6): print(d,day(d).title,'->',day(n).title,'|',cls(d),cls(n),'rule',r,'nobler',nobler(d,n))
