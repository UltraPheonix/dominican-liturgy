"""prayers with no 1959 candidate: search the whole 1959 text layer (every page, not only the paired prayers) for their Latin"""
import json, sys, os, pickle, re, collections, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e1 import cur
P = json.load(open('/tmp/E1/plan.json'))
ROWS = pickle.load(open('/home/claude/dominican-liturgy/tools/orat39/dm1959/work/rows.pkl', 'rb'))
def F(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()
    s = s.replace('æ', 'e').replace('œ', 'e').replace('ae', 'e').replace('oe', 'e')
    return re.sub(r'[^a-z]', '', s).replace('j', 'i').replace('v', 'u').replace('y', 'i')
PG = [F(' '.join(' '.join(o['t'] for o in r) for r in rows)) for rows in ROWS]
idx = collections.defaultdict(set)
for p, t in enumerate(PG):
    for k in range(0, max(1, len(t) - 10), 4): idx[t[k:k + 10]].add(p)
N = [k for k, x in P.items() if x['s'] is None and x['why'] == 'none']
res = {}
for k in N:
    la = cur(k)[0]; m = re.search(r'\s*(Per D|Qui vivis|Qui tecum|qui tecum|Per e)', la); body = F(la[:m.start()] if m else la)
    c = collections.Counter()
    for q in range(0, max(1, len(body) - 10), 3):
        for p in idx.get(body[q:q + 10], ()): c[p] += 1
    tot = max(1, (len(body) - 10) // 3)
    best = [(p, round(n / tot, 2)) for p, n in c.most_common(3)]
    res[k] = best
    print(k, best)
json.dump(res, open('/tmp/E1/none.json', 'w'), ensure_ascii=False)
