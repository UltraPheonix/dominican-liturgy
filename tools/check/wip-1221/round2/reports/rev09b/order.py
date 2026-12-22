import sys,re
from s import Day
from corp import *
C=corpus()
import bisect
def run(d,v,a,b):
    s,pos=C[v]; pg=dict((n,i) for i,n in pos); lo,hi=pg[a],pg[b+1]; seg=s[lo:hi]; N=Day('new',d); st=[p[0] for p in pos]
    print('==',d)
    for h in('Matutinum','Laudes','Tertia','Sexta','Nona','Vespera'):
        last=0;o=[];prev=None
        for r in N.D['h'][h]:
            t=N.g(r[0])
            if re.search('<h>(Memoria|Conclusio|Incipit|Te Deum|Salve)',t) and 'Incipit' not in t: continue
            for l in t.split('\n'):
                if '<n>' in l or '§' in l or l.startswith(('<h>','Glória Patri','Sicut','<r>Psalm','<r>Bened','Deo','Amen')): continue
                x=re.sub('⟦.*?⟧|<r>(Ant\\.|℟\\.|℣\\.|℟\\.br\\.)</r>|<.*?>','',l); q=norm(x)[:34]
                if len(q)<20 or q==prev: continue
                prev=q
                i=seg.find(q,last)
                if i<0:
                    j=seg.find(q); 
                    if j<0: o.append('ABSENT '+x[:40])
                    elif seg.find(q)<last and not l.startswith('<r>℟') : o.append('BACK p%d %s'%(pos[bisect.bisect_right(st,lo+j)-1][1],x[:40]))
                else: last=i
        print(h,'end p%d'%pos[bisect.bisect_right(st,lo+last)-1][1],'|',' ; '.join(o)[:900])
for a in(('2027-06-24','2',619,624),('2027-06-29','2',630,637),('2027-06-30','2',638,645),('2027-06-06','2',470,476),('2027-06-17','1',1079,1092),('2027-05-08','1',1230,1237),('2027-05-24','2',567,575),('2027-04-20','1',1178,1182),('2027-04-06','1',1155,1160),('2027-05-10','1',1238,1242),('2027-05-03','1',1216,1220),('2027-04-24','1',1187,1192),('2027-06-25','1',1130,1137),('2027-05-05','1',1221,1226),('2027-04-30','1',1205,1212),('2027-04-29','1',1200,1204),('2027-06-26','2',625,628)): run(*a)
