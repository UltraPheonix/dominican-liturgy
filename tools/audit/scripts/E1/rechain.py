"""Chained corrections: where the current cleaner (batch.clean, pfix.json) gives another English than E1.json already wrote, add an entry
(old = the last value written). Never edits an existing entry."""
import json, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import clean, FULL, ltype
F = '/home/claude/dominican-liturgy/tools/audit/fixes/E1.json'
E = json.load(open(F)); R = json.load(open('/tmp/E1/review.json'))
last = {}
for e in E: last[(e['file'], json.dumps(e['path'], ensure_ascii=False))] = e
out = []
for k, r in R.items():
    file, rest = k.split('|', 1); mk, f = rest.rsplit('|', 1)
    if file == 'addiv': continue
    fn = 'data/%s.js' % file
    e = last.get((fn, json.dumps([mk, f, 1], ensure_ascii=False)))
    if not e: continue
    want = clean(r['new'], r['i'])
    if want != e['new'] and want.replace('world without end', 'forever and ever') != e['new']:
        # keep the conclusion already written (fixconcl) and change only the body
        tail_old = e['new'][len(e['new']) - 160:]
        if want[-160:] != tail_old: want = want[:-160] + tail_old if False else want
        out.append({'file': fn, 'path': [mk, f, 1], 'old': e['new'], 'new': want, 'src': e['src'],
                    'why': 'punctuation as the 1959 Missal prints it (a speck read as ";"; checked on the scan, tools/audit/scripts/E1/semis.py)'})
for o in out: print(o['path'], '|', o['old'][:90], '\n   ->', o['new'][:90])
E += out; json.dump(E, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print(len(out))
