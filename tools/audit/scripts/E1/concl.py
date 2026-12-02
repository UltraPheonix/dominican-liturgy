"""Latin conclusion (after canon()) -> the site's English conclusion in the 1959 style ('You', 'Holy Spirit'), as most used on the site."""
import json, re, collections, sys
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/orat39')
import dm_verbatim as V
ST = '/tmp/E1/state/'
def latin_concl(la):
    m = V.CONCL_LA.search(la); return m.group(0).strip() if m else None
def en_concl(en):
    m = V.CONCL_EN.search(en or ''); return re.sub(r'^[;:,.]?\s*', '', m.group(0)) if m else None
def table():
    O = json.load(open(ST + 'orations.json')); M = json.load(open(ST + 'memoriae.json'))
    c = collections.defaultdict(collections.Counter)
    for D in (O, M):
        for k, v in D.items():
            for f in ('or', 'se', 'pc', 'sp'):
                x = v.get(f) if isinstance(v, dict) else None
                if not x or not isinstance(x, list) or len(x) < 2: continue
                lc, ec = latin_concl(x[0]), en_concl(x[1])
                if lc and ec and re.search(r'\bYou\b|Holy Spirit', ec): c[lc][ec[0].lower() + ec[1:]] += 1
    return c
if __name__ == '__main__':
    c = table()
    for lc, cc in sorted(c.items(), key=lambda t: -sum(t[1].values())):
        print(sum(cc.values()), lc[:90]); [print('    ', n, e) for e, n in cc.most_common(3)]
