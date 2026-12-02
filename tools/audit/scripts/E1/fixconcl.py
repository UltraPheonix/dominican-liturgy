"""Chained entries: the conclusions already written in E1.json (batches 1-3) in the site's 'world without end' form -> the 1959 wording (e1.FULL)."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e1 import FULL, OLD_FULL
F = '/home/claude/dominican-liturgy/tools/audit/fixes/E1.json'
E = json.load(open(F))
last = {}
for e in E: last[(e['file'], json.dumps(e['path']))] = e
pairs = []
for t in OLD_FULL:
    for same in (False, True):
        a, b = OLD_FULL[t], FULL[t]
        if same: a, b = a.replace('unity of the Holy', 'unity of the same Holy'), b.replace('unity of the Holy', 'unity of the same Holy')
        pairs += [(a, b), (a[0].upper() + a[1:], b[0].upper() + b[1:])]
out = []
for key, e in last.items():
    v = e['new']
    if not isinstance(v, str): continue
    w = v
    for a, b in pairs:
        if w.endswith(a): w = w[:-len(a)] + b; break
    if w != v:
        out.append({'file': e['file'], 'path': e['path'], 'old': v, 'new': w, 'src': 'St Dominic Missal 1959, pdf pp. 25, 402',
                    'why': "conclusion in the 1959 Missal's own wording ('… God, forever and ever', as it prints it in full: Adv1 Collect pdf p. 25; Holy Saturday pdf p. 402); coordinator 2 Dec"})
E += out
json.dump(E, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('chained', len(out), 'total', len(E))
