import json,re,datetime
from s import Day
S=json.load(open('/tmp/claude-0/s/397270239298/scratchpad/sections.json'))
for k,key in (('04-06','1-04-05'),('04-15','1-04-15'),('04-20','1-04-20'),('04-24','1-04-24'),('04-26','1-04-26'),('05-01','1-05-01'),('05-03','1-05-03'),('05-08','1-05-08'),('05-10','1-05-10'),('05-24','2-05-24'),('05-25','1-05-25'),('06-06',None),('06-11','2-06-11'),('06-17','1-03-24'),('06-24','2-06-24'),('06-26','2-06-26'),('06-29','2-06-29')):
    print('=====',k)
    if key:
        T=S[key]; on=0; o=[]
        for n,t in T:
            if re.search(r'II\. ?VESPERAS',t): on=1; o.append('[%d]'%n)
            elif on and re.match(r'^#* ?(AD |IN |PER|DIE|PRIMA|INFRA|TEMPORE|MEMOR)',t.strip('# ')) and 'VESP' not in t: on=0
            if on and not re.match(r'^[A-ZÆ][^|]*[,:] ?\*',t): o.append(t[:150])
        print(' BOOK:',' | '.join(o)[:1300])
    N=Day('new','2027-'+k); o=[]
    for r in N.D['h']['Vespera']:
        t=N.g(r[0])
        if '<h>Memoria' in t or 'Incipit' in t or 'Conclusio' in t: continue
        for l in t.split('\n'):
            if '<n>' in l or l.startswith(('Glória P','Sicut e')): continue
            l=re.sub('⟦.*?⟧|<.*?>','',l).strip()
            if re.match('(Ant|℣|Psalmus)',l) or '  ' in l[:60] or (len(l)>60 and 'Capit' in t): o.append(l[:44])
            elif t.startswith('<h>Hymn') and l and l!='Hymnus' and len([x for x in o if x.startswith('H:')])<1: o.append('H:'+l[:40])
    print(' SITE:',' | '.join(dict.fromkeys(o))[:620])
