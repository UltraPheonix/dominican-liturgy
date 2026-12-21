"""Final test of the double Alleluia: reads the raw rows (also responsories that stand under 'Capitulum')."""
from t1 import *
from load import load,rows,na
import datetime as DT
SOLO=[('2026-11-01','2026-11-08'),('2026-12-08','2026-12-15'),('2026-12-25','2027-01-13'),('2027-05-06','2027-05-13'),('2027-05-23','2027-06-03'),('2027-06-29','2027-07-06'),('2027-08-04','2027-08-11'),('2027-08-15','2027-08-22'),('2027-08-28','2027-09-04'),('2027-10-03','2027-10-11'),('2027-11-01','2027-11-08'),('2027-12-08','2027-12-15'),('2027-12-25','2027-12-31')]
def rng(L):
    o=[]
    for d in sorted(L):
        x=DT.date.fromisoformat(d)
        if o and (x-o[-1][1]).days==1:o[-1][1]=x
        else:o.append([x,x])
    return ', '.join(a.isoformat()[2:] if a==b else a.isoformat()[2:]+'..'+b.isoformat()[5:] for a,b in o)
R={};none={}
for d in D:
    if '2027-03-24'<d<'2027-04-04': continue
    r=rank(A[d]['t']);ins=any(a<=d<=b for a,b in SOLO);X=load(d)
    if d in('2026-12-13','2027-12-12'): ins=False      # Sunday of Advent in the octave of the Conception: § XXII.5; Ordo 14 Dec 1913, 10 Dec 1916 'RR. hor. sine Allel.'
    e=True if pasch(d) else False if septu(d) else (r=='totum duplex' or ins)
    for h in('Prima','Tertia','Sexta','Nona','Completorium'):
        ee=(h=='Completorium') if d[5:]=='12-28' else e
        L=[l for q in rows(X,h) for f,l in q if '℟.br.' in l]
        if not L: none.setdefault(h,[]).append(d);continue
        al=any('llel' in x for x in L[:1])
        R.setdefault((h,ee,al),[]).append(d)
if __name__=='__main__':
    for h,v in none.items(): print('no ℟.br.',h,len(v),rng(v))
    for k,v in sorted(R.items(),key=str):
        print(k,len(v),'| from today',len([d for d in v if d>='2026-12-21']),'|',rng(v) if k[1]!=k[2] else '')
