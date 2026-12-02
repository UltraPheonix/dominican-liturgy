"""dview.py A B: the non-matching prayers A..B (differs), with the nearest 1959 English (cleaned, conclusion cut) for adaptation"""
import json, sys, pickle, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import clean
P = json.load(open('/tmp/E1/plan.json'))
recs = [r for r in pickle.load(open('/home/claude/dominican-liturgy/tools/orat39/dm1959/work/dmrec.pkl', 'rb'))]
byi = {r['i']: r for r in recs if r}
D = [k for k, x in P.items() if x['s'] is None and x['why'] == 'differs']
json.dump(D, open('/tmp/E1/differs.json', 'w'))
a, b = int(sys.argv[1]), int(sys.argv[2])
for n, k in enumerate(D[a:b], a):
    x = P[k]; i = x['near'][0]; en = clean(byi[i]['en'], i) if i in byi else x['near'][2]
    m = None
    for mm in re.finditer(r'[;:,.]?\s*(?:[Tt]hrough|[Ww]ho (?:live|lives))\b', en): m = mm
    if m and len(en) - m.start() < 60: en = en[:m.start()]
    print(n, k, i, x['real'][:3]); print('    ', en)
