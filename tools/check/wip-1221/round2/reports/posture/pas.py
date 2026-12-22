import sys; sys.path.insert(0,'/tmp/qc/out/posture')
from lib import *; import datetime
E=datetime.date(2027,3,28)
for rite in ('1954','1909'):
    for date,d,X in days(rite):
        f=(datetime.date.fromisoformat(date)-E).days
        if not 0<=f<=55: continue
        A=[a for c,_ in X['Matutinum'] for a in c]
        n='869' if any('⟨869⟩' in a for a in A) else '867' if any('⟨867⟩' in a for a in A) else '-'
        three=not any(a=='<h>Lectio iv</h>' for a in A)
        print(rite,date,'MTWtFSD'[datetime.date.fromisoformat(date).weekday()],n,three,(d.get('t') or [''])[0][:80])
