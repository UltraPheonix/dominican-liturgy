from feat import *
def dt(s): return D.date.fromisoformat(s)
OLD={dt(z) for z in('2026-11-08','2026-11-10','2026-11-22','2026-11-27','2026-11-28','2026-12-16')}
S=dict(adv1=dt('2026-11-29'),nat=dt('2026-12-25'),epi=dt('2027-01-06'),octepi=dt('2027-01-13'),septu=dt('2027-01-24'),cin=dt('2027-02-10'),quad1=dt('2027-02-14'),quad3=dt('2027-02-28'),quad4=dt('2027-03-07'),pas=dt('2027-03-14'),palm=dt('2027-03-21'),cena=dt('2027-03-25'),pascha=dt('2027-03-28'),albis=dt('2027-04-04'),asc=dt('2027-05-06'),pent=dt('2027-05-16'),trin=dt('2027-05-23'),cc=dt('2027-05-27'),adv27=dt('2027-11-28'))
def all_days():
    for d in dates():
        if d not in OLD: yield day(d)
def isdom(x): return x.title.startswith('Dominica') 
def isfer(x): return bool(re.match(r'(Feria|Sabbatum|Sabbato)',x.title))
