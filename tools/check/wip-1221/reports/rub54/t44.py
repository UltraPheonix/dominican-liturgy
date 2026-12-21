import sys; sys.path.insert(0,'/tmp/qc/out/rub54')
from memfer import *
import json
j=json.load(open('/tmp/wt-qc/tools/check/out/office54_days.json')); r=j if isinstance(j,list) else j.get('days',j); it=r if isinstance(r,list) else list(r.values())
R={}
V={('2026-11-03','vesp_mem'):('XXXII.1c, 2c, 5; XXXIII.1','miscount: the Ordo lists three'),
('2026-11-04','lauds_mem'):('XXVI.3; XIV.1','miscount: the Ordo lists two; the rest is the evening'),
('2026-12-27','lauds_mem'):('XXVII; XXXIII.1, 2nd','miscount: one ("m. Nat."), the rest is the Mass'),
('2026-12-29','lauds_mem'):('XXII.5; XXIV.1; XXXIII.1','miscount: the Ordo names four (Nativity, S. Stephen, S. John, Innocents)'),
('2027-01-04','vesp_mem'):('XXXII.9','miscount: "m. B. V." is one'),
('2027-01-08','lauds_mem'):('XXXII.9','miscount: one'),('2027-01-09','lauds_mem'):('XXXII.9','miscount: one'),
('2027-01-11','vesp_mem'):('XXXII.9','miscount: one'),
('2027-01-18','vesp_mem'):('XXXII.2a, c','S. Margaret (19 Jan.) is 2nd class now; in the Ordo of 1944 not yet: the Cathedra as preceding and B. Andrew impeded'),
('2027-01-22','vesp_mem'):('XXXII.2a; XXXII.3','1944 was a Saturday, 2027 is a Friday: no Sunday'),
('2027-02-27','vesp_mem'):('XXXII.8, 9; XXXIII.1','in 1944 an impeded Duplex (S. Gregory) shut out our Lady; in 2027 only a Semiduplex, so our Lady is added'),
('2027-03-01','vesp_mem'):('XXXII.4, 5; XXXIII.1','S. Helena is a Polish feast'),
('2027-03-17','lauds_mem'):('XXXII.4','miscount: "m. fer." is one, the rest is the Mass'),('2027-03-18','lauds_mem'):('XXXII.4','the same'),
('2027-03-28','vesp_mem'):('XXXII.9, 10','miscount: "Cruc. et B. M. V." are two'),
('2027-04-03','vesp_mem'):('XXXII.10; XXIX.7','the Ordo refers to the Breviary; the Cross every day from here, S. Isidore impeded by the Sunday in 2027'),
('2027-04-24','vesp_mem'):('XXXII.2a, 3','2027 is a Saturday: the Sunday impeded by S. Mark is added'),
('2027-04-29','vesp_mem'):('XXXII.1a','1944 was a Saturday (with the Sunday), 2027 a Thursday'),
('2027-05-27','vesp_mem'):('XXVII; XXXII.1c','miscount: one Memoria, "BB. Dianae et Sod."; in 2027 another feast stands on the next day'),
('2027-06-28','lauds_mem'):('XXV.4','miscount: "m. S. Joan. Bapt." is one'),
('2027-07-01','vesp_mem'):('XXXII.1c; XXXII.3','1944 was a Saturday'),
('2027-07-19','vesp_mem'):('XXXII.5','a Polish feast on 20 July impeded S. Jerome in 1944; he has his own Office in 2027'),
('2027-07-20','vesp_mem'):('XV.3','the same'),('2027-07-20','lauds_mem'):('XIV.1; XXXII.5','the same'),
('2027-07-27','lauds_mem'):('XIV.1','the words belong to 28 July; SS. Nazarius and comp. are there on the site too'),
('2027-07-31','lauds_mem'):('XIV.1','miscount: one, then a note on a lesson'),
('2027-08-17','lauds_mem'):('XXIII.2; XXXII.2b','S. Hyacinth is 1st class with octave in Poland; as 2nd class he admits the octave day of S. Lawrence'),
('2027-08-18','vesp_mem'):('XXXI.7; XXXII.5','Polish octave of S. Hyacinth'),('2027-08-19','lauds_mem'):('XXVI.3; XXXII.5','Polish octave of S. Hyacinth'),
('2027-08-21','vesp_mem'):('XXIX.9; Notanda 7','the difference comes from S. Hyacinth\'s Polish octave and the new feast of 22 Aug.; but of the three on the site the octave day of the Assumption does not belong: it is of the same Person as the feast (finding 11)'),
('2027-08-21','lauds_mem'):('XXVI.3','Polish octave of S. Hyacinth; words of the evening counted too'),('2027-08-23','vesp_mem'):('XXXII.2a','Polish octave'),('2027-08-23','lauds_mem'):('XXXII.5','Polish octave'),
('2027-08-24','vesp_mem'):('XXXII.2c','Polish octave'),('2027-08-24','lauds_mem'):('XXXII.2b','Polish octave'),
('2027-08-30','lauds_mem'):('XIV.1','miscount: one, SS. Felix and Adauctus'),
('2027-08-31','vesp_mem'):('XV.3; Notanda 12','B. Bronislava (Polish, 1 Sept.) put S. Giles into a Memoria; in 2027 he has his own Office, and after a Duplex a three-lesson feast has none at I Vespers'),
('2027-09-01','vesp_mem'):('XV.1','the same: the feast of three lessons ends at None'),('2027-09-01','lauds_mem'):('XV.1','the same'),
('2027-09-27','vesp_mem'):('XXXI.7','miscount: "m. praec." is one'),
('2027-11-03','vesp_mem'):('XXXII.5; XXXIII.1','miscount, as 2026'),('2027-11-04','lauds_mem'):('XXVI.3; XIV.1','miscount, as 2026'),
('2027-12-27','lauds_mem'):('XXVII; XXXIII.1','miscount, as 2026'),('2027-12-29','lauds_mem'):('XXII.5; XXIV.1; XXXIII.1','miscount, as 2026')}
rows=[]
for e in it:
    for k in('vesp_mem','lauds_mem'):
        c=e.get('checks',{}).get(k)
        if c and c.get('agree') is False:
            d=D.date.fromisoformat(e['date']); h='Laudes' if k[0]=='l' else 'Vespera'
            site=[m[0].replace('Memoria ','') for m in memo(day(d),h)]
            rows.append((d,k,site,re.sub(r'\s+',' ',c['ordo_words'].replace('\xad','')).strip()[:110],c['ordo1944'])+V[(e['date'],k)])
assert len(rows)==44
rows.sort(key=lambda r:(r[0]<D.date(2026,12,21),r[0],r[1]))
o=['| # | Date | Hour | Site | Ordo 1944 (count of the checker) | §§ | Verdict |','|---|---|---|---|---|---|---|']
for i,r in enumerate(rows,1):
    verdict='**one Memoria too many**' if (str(r[0]),r[1])==('2027-08-21','vesp_mem') else 'site right'
    o.append('| %d | %s | %s | %d: %s | "%s" (%d) | %s | %s: %s |'%(i,r[0],'Lauds' if r[1][0]=='l' else 'Vespers',len(r[2]),'; '.join(r[2]) or 'none',r[3].replace('|',' ') or '(nothing)',r[4],r[5],verdict,r[6]))
open('t44.md','w').write('\n'.join(o)+'\n'); print('\n'.join(o))
