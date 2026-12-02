"""lview.py A B: the site's Latin around each difference (differs list)"""
import json, sys, re, os, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e1 import cur
P = json.load(open('/tmp/E1/plan.json')); D = json.load(open('/tmp/E1/differs.json'))
def F(s): return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower().replace('æ','e').replace('œ','e').replace('j','i')
a, b = int(sys.argv[1]), int(sys.argv[2])
for n, k in enumerate(D[a:b], a):
    la = cur(k)[0]; fl = F(la); out = []
    for s, t in P[k]['real'][:3]:
        w = s.split()[0] if s else (t.split()[0] if t else '')
        w2 = w.replace('ae','e')[:5]
        i = fl.find(w2[:5]) if w2 else -1
        out.append(la[max(0, i - 35): i + 45] if i >= 0 else '?' + s)
    print(n, k.split('|', 1)[1], ' || '.join(out))
