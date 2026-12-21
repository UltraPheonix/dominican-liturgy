# hymn first line at Matins, Lauds, Vespers per day (to catch a hymn of the wrong Common)
import sys; from L import *; from C import hymn
for d in dates(sys.argv[1],sys.argv[2]):
    D=day(d); print(d[2:],(D.get('t') or [''])[0][:44],'|',' | '.join((hymn(D,h) or ['-'])[0][:30] for h in ('Matutinum','Laudes','Vespera')))
