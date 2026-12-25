"""coverr.py VOLUME RANGE DATE1 DATE2: what the pages print that stands in no Office of those days (book -> site). A run of words is shown when three long ones in it stand in no pair of ours."""
import sys, os, json, re, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from rd import fold
B = os.environ.get('O62', '/tmp/w62/draft'); C = json.load(open(B + '/common.json')); W = re.compile('[a-z]+')
v, rng, d1, d2 = sys.argv[1:5]; S = set(); V = set(); d = datetime.date.fromisoformat(d1)
def add(t):
    g = [w[:6] for w in W.findall(fold(re.sub('<[^>]*>', ' ', t)).lower())]; S.update(zip(g, g[1:])); V.update(g)
seen = set()
while d <= datetime.date.fromisoformat(d2):
    D = json.load(open('%s/%s.json' % (B, d.isoformat().replace('-', '/', 1)))); d += datetime.timedelta(1)
    for R in D['h'].values():
        for r in R:
            if r[0] not in seen: seen.add(r[0]); add(D['b'].get(r[0]) or C.get(r[0]) or '')
import glob
for f in glob.glob(B + '/psalter/*.json'):
    add(json.dumps(json.load(open(f)), ensure_ascii=False))
NEAR = {}
def known(a, b): return (a, b) in S
for a in rng.split(','):
    p, q = (a.split('-') + [a])[:2]
    for n in range(int(p), int(q) + 1):
        for s in (0, 1):
            f = '/tmp/w62/c/%s_%03d_%d.json' % (v, n, s)
            if not os.path.exists(f): continue
            t = ' '.join(w[0] for g in json.load(open(f)) for w in g if isinstance(w, list) and not w[1]).replace('- ', '')   # (black words only)
            ws = W.findall(fold(t).lower()); g = [w[:6] for w in ws]; ok = [any(known(*x) for x in ([g[i:i + 2]] if i + 1 < len(g) else []) + ([g[i - 1:i + 1]] if i else [])) for i in range(len(g))]; i = 0
            while i < len(ws):
                if ok[i]: i += 1; continue
                j = i
                while j < len(ws) and not all(ok[j:j + 3]): j += 1
                bad = [k for k in range(i, j) if not ok[k] and len(ws[k]) > 3]
                if len(bad) >= 3 and sum(g[k] in V for k in bad) >= 2 or len(bad) > 7: print(n, s, ' '.join(ws[max(0, i - 2):j + 1])[:330])
                i = j
