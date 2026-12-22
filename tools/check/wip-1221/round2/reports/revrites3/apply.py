"""python3 apply.py ROOT_OF_SITE : puts in fixes.json, after job1.patch, rites_js_need.patch, viaticum.py, commendation.py, burial.py and js-patch.py are in. Stops before writing anything if one place is not found exactly once."""
import json, os, sys
W = sys.argv[1]; T = {}
for x in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixes.json'), encoding='utf-8')):
    p = os.path.join(W, x['file']); s = T.get(p) or open(p, encoding='utf-8').read()
    assert s.count(x['old']) == 1, (x['file'], x['place'], s.count(x['old'])); T[p] = s.replace(x['old'], x['new'])
for p, s in T.items(): open(p, 'w', encoding='utf-8').write(s)
print('put in', len(T), 'files')
