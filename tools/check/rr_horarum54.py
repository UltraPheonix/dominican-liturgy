#!/usr/bin/env python3
"""rr_horarum54.py: every short responsory of Prime, Terce, Sext and None of the 1954 Office, with or without the double Allelúia, against the rule
(1924, General rubrics § III, § XIX.2, § XX.1, § XXIV, § XXVI.2; tools/office/allel24.py). 25 Dec 2026: 1,645 responsories, 12 without it where the
short rule would have it, all three days right: the Innocents on a weekday (p. 294, "absque Allelúia, nisi Dominica fuerit") and the simple octave day of
the Dedication, 29 Oct 2027 (Ordo 1944, 27 Oct.: "RR. Horarum sine Alleluja")."""
import json,re,subprocess,datetime,sys
import os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); sys.path.insert(0,R+'/tools/office'); import allel24 as A
W=R+'/data/office/'; C=json.load(open(W+'common.json')); C=C.get('b',C)
D=A.days([2026,2027]); A.own_sundays(D); n=0; bad=[]
for x,o in sorted(D.items()):
    if not '2026-11-01'<=x<='2027-12-31': continue
    if o['season'] in('sept','quad','pass','pasch') and o['season']!='pasch': want=False
    elif o['season']=='pasch': want=True
    elif x[5:]>='12-25' or x[5:]<='01-13': want=True
    else: want=bool(A.rule(o)) or (o['cls']=='OCTD')
    d=json.load(open(W+x.replace('-','/',1)+'.json')); g=lambda i:d['b'].get(i) or C.get(i) or ''
    for h in ('Prima','Tertia','Sexta','Nona'):
        for r in d['h'].get(h,[]):
            t=re.sub(r'⟦[^⟧]*⟧|<n>.*?</n>','',g(r[0])); m=re.search(r'Responsorium breve</h>\s*<r>℟\.(?:br\.)?</r>([^\n]*)',t)
            if not m: continue
            n+=1; has=bool(re.search('allel.{1,3}ia, allel',m[1],re.I))
            if has!=want: bad.append((x,h[:3],o['cls'],o['grade'],(o['title'] or o['key'])[:32],'has' if has else 'without',m[1][:40]))
print(n,len(bad)); seen=set()
for b in bad:
    if b[0] not in seen: seen.add(b[0]); print(*b,sep=' | ',end='  '+','.join(z[1] for z in bad if z[0]==b[0])+'\n')
