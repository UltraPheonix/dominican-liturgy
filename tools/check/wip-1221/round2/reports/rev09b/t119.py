import re
from s2 import Day
R=[l.rstrip('\n').split('\t') for l in open('fixes.tsv')][1:]
def txt(d,h,k): D=Day('new','2027-'+d); return '\n'.join(D.g(r[k]) for r in D.D['h'][h] if len(r)>k and r[k])
for n,w,d,h,a,b,p in R:
    if not re.match(r'^\d\d-\d\d$',d): continue
    t=txt(d,h,0); e=txt(d,h,1)
    m=re.search(r'strophe "(.*?)"',a)
    if m:
        c=len(re.findall('Quæsumus,? Auctor ómnium',t)); ce=len(re.findall('Paschal joy',e))
        want=1 if 'twice' in a else 0
        if c!=want or ce!=want: print('STROPHE',n,d,h,c,ce)
    elif not re.match(r'\(|order|hymn|rows|Ant\.|EN|℟|℣|Invit|Psal|Memoria|"',a):
        if a in t: print('OLD STILL',n,d,h,a[:60])
        nn=b.split(' | ')[0]
        if not re.match(r'\.\.\.|\(|Take',nn) and re.sub(' \(in the.*','',nn) not in t: print('NEW NOT',n,d,h,nn[:80])
