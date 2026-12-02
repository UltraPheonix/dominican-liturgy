"""Prayers whose Latin the 1959 Missal prints in several places with different English: take the text of the 1959 Common of the
Saints (pdf pp. 660-762) when it is among the candidates (the saint's own page prints none near it), else the nearest to the Mass.
Writes overrides into /tmp/E1/review.json (new, i, p) and clears the 'alts' flag."""
import json, pickle, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e1 import assemble, cur
L = json.load(open('/tmp/E1/left.json')); R = json.load(open('/tmp/E1/review.json'))
res = pickle.load(open('/tmp/E1/res.pkl', 'rb'))
for k, x in L.items():
    if not (x['fl'] and x['fl'][0].startswith('alts')): continue
    file, rest = k.split('|', 1); mk, f = rest.rsplit('|', 1)
    oks = [c[2] for c in res[(file, mk, f)]['cands'] if c[0] and c[2]['typ'] == f]
    com = [r for r in oks if 660 <= r['p'] <= 762]
    r = com[0] if com else min(oks, key=lambda r: abs(r['p'] - (x['med'] or r['p'])))
    la, en, _, _ = cur(k)
    new, fl = assemble(r['en'], la)
    R[k].update({'new': new, 'i': r['i'], 'p': r['p'], 'flags': [f for f in R[k]['flags'] if not f.startswith('alts')] + ([fl] if fl else []),
                 'alt_pick': 'common' if com else 'nearest'})
    print(k, R[k]['alt_pick'], r['p'], R[k]['flags'], (new or '')[:70])
json.dump(R, open('/tmp/E1/review.json', 'w'), ensure_ascii=False, indent=0)
