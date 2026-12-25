"""publish62.py: the finished days of the draft (tools/office/o62/done62.txt: FROM TO in a line) -> data/office1962, with their own common texts, the psalms they need and the range of dates.
A day stands in done62.txt only when it has been compared with the pages of the book and every check is clean."""
import json, os, re, shutil, datetime, collections, glob
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, '..', '..', '..', 'data', 'office1962'); D = os.environ.get('O62', '/tmp/w62/draft')
C = json.load(open(D + '/common.json', encoding='utf-8')); days = []
for l in open(H + '/done62.txt'):
    m = re.match(r'(\d{4}-\d\d-\d\d) (\d{4}-\d\d-\d\d)', l)
    if m:
        a, b = map(datetime.date.fromisoformat, m.groups())
        while a <= b: days.append(a.isoformat()); a += datetime.timedelta(1)
days = sorted(set(days)); T = {}; use = collections.Counter(); O = {}; ps = set()
for d in days:
    o = json.load(open('%s/%s/%s.json' % (D, d[:4], d[5:]), encoding='utf-8')); O[d] = o; ks = {k for R in o['h'].values() for r in R for k in r}
    for k in ks: T[k] = o['b'].get(k) or C[k]; use[k] += 1; ps |= set(re.findall(r'^§([\w.]+)', T[k], re.M))
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + '/psalter')
com = {k: T[k] for k in T if use[k] > max(5, len(days) // 12)}; w = lambda p, x: json.dump(x, open(OUT + '/' + p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for d, o in O.items(): o['b'] = {k: T[k] for R in o['h'].values() for r in R for k in r if k not in com}; os.makedirs(OUT + '/' + d[:4], exist_ok=True); w('%s/%s.json' % (d[:4], d[5:]), o)
w('common.json', com); S = {}
for k in ps: S.setdefault(k[:2], {})[k] = json.load(open('%s/psalter/%s.json' % (D, k[:2]), encoding='utf-8'))[k]
for k in S: w('psalter/%s.json' % k, S[k])
w('psalter/index.json', sorted(S)); w('range.json', {'from': days[0], 'to': days[-1]}); hole = [d for a, d in zip(days, days[1:]) if (datetime.date.fromisoformat(d) - datetime.date.fromisoformat(a)).days > 1]
print(len(days), 'days', days[0], days[-1], 'common', len(com), 'holes', hole, '%.1f MB' % (sum(os.path.getsize(f) for f in glob.glob(OUT + '/**/*.json', recursive=True)) / 1e6))
