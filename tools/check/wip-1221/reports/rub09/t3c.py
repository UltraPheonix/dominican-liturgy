"""Alleluia in the Responsories of the Hours (XVI.2, XXII.2, XXI.3, II) and at Compline."""
from t1 import *
from load import load,rows,na
SOLO=[('2026-11-01','2026-11-08'),('2026-12-08','2026-12-15'),('2026-12-25','2027-01-13'),('2027-05-06','2027-05-13'),('2027-05-23','2027-06-03'),('2027-06-29','2027-07-06'),('2027-08-04','2027-08-11'),('2027-08-15','2027-08-22'),('2027-08-28','2027-09-04'),('2027-10-03','2027-10-11'),('2027-11-01','2027-11-08'),('2027-12-08','2027-12-15'),('2027-12-25','2027-12-31')]
R={}
for d in D:
    o=A[d];t=o['t'];r=rank(t)
    if '2027-03-24'<d<'2027-04-04': continue
    insol=any(a<=d<=b for a,b in SOLO)
    if pasch(d): e=True
    elif septu(d): e=False
    elif r=='totum duplex' or insol: e=True
    else: e=False
    if d[5:]=='12-28': inn=True
    else: inn=False
    X=load(d)
    for h in('Prima','Tertia','Sexta','Nona','Completorium'):
        if inn: e=(h=='Completorium')
        rb=o[h].get('rb') or []
        raw=[l for q in rows(X,h) for f,l in q if ('llel' in l and 'esponsori' in l)]
        al=any('llel' in x for x in rb[:2])
        note=any('llel' in l for q in rows(X,h) if head(q) in('Responsorium breve','Responsorium') for f,l in q if l.startswith('<n>')) if False else None
        R.setdefault((h,e,al),[]).append(d)
for k,v in sorted(R.items(),key=str): print(k,len(v),v[:14] if k[1]!=k[2] else '')
import datetime as DT
def rng(L):
    o=[]
    for d in sorted(L):
        x=DT.date.fromisoformat(d)
        if o and (x-o[-1][1]).days==1:o[-1][1]=x
        else:o.append([x,x])
    return ', '.join(a.isoformat()[2:] if a==b else a.isoformat()[2:]+'..'+b.isoformat()[5:] for a,b in o)
print('----')
for k,v in sorted(R.items(),key=str):
    if k[1]!=k[2]: print(k,len(v),'from today',len([d for d in v if d>='2026-12-21']),rng(v))
