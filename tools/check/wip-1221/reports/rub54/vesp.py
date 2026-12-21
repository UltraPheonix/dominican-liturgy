from engine import *
from mems import mems
def cls(d):
    x=day(d); r=x.rank; t=x.title; k=fe(d); wd=d.weekday()
    if d==D.date(2028,1,1): return 'TD2'
    m={'Totum Duplex I classis':'TD1','Totum Duplex II classis':'TD2','Totum Duplex':'TD','Duplex':'D','Semiduplex':'SD','Simplex':'S','Tres Lectiones':'3L',
       'Dominica major I classis':'SUN1','Dominica major II classis':'SUN2','Dominica minor':'SUN','Feria major':'FERM','Feria':'FER','Feria major privilegiata':'FERP',
       'Vigilia':'VIG','Vigilia privilegiata':'VIGP','Officium B. Mariæ V. in Sabbato':'BVM','Dies Octava (trium)':'OCT3L','Commemoratio Omnium Fidelium Defunctorum':'DEF'}
    if r in m: return m[r]
    if r.startswith('Infra'):
        if 'Pascha' in t or 'Pentecost' in t or 'Corpus' in t: return 'INSS'
        if 'Epiphan' in t or 'Ascens' in t or 'Cor Jesu' in t: return 'INPR'
        if 'solemnis' in r: return 'INSO'
        return 'INSI'
    if r.startswith('Dies Octava'):
        if 'Epiphan' in t: return 'OCTPR'
        if 'Corpus' in t: return 'OCTCC'
        if 'Ascens' in t or 'Cor Jesu' in t: return 'OCTPS'
        if 'solemnis' in r: return 'OCTSO'
        return 'OCTSI'
    return '?'+r
if __name__=='__main__':
    for d in dates():
        if day(d).src=='b24a' and cls(d)[0]=='?': print(d,cls(d))
    from collections import Counter
    print(Counter(cls(d) for d in dates() if day(d).src=='b24a'))
