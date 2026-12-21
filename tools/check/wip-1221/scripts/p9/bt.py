import sys,os; sys.path.insert(0,'/tmp/wt-push2/tools/office/b24'); os.chdir('/tmp/wt-push2')
import build_year54 as BY, sancti24
for y in (2026,2027):
    E=BY.engine(y)
    for d in (['2026-11-02','2026-11-08','2026-11-10','2026-11-22','2026-11-27','2026-11-28','2026-11-29','2026-12-05','2026-12-06','2026-12-09','2026-12-15'] if y==2026 else ['2027-11-02','2027-11-21','2027-11-27','2027-11-28','2027-12-04','2027-12-09','2027-12-15','2027-11-26']):
        e=E[d]; print(d, e['key'], e['kind'], e.get('cls'), e.get('season'), sancti24.builds(e), BY.builder(e))
