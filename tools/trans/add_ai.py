"""English for the Mass chants that had none (Joseph, 3 Dec 2026: "Make sure translations of all the propers are there, ai
translations are fine for now"): tools/trans/ai_propers_*.json {chant id: English} into data/masses.js D.trans with
s:'own', which the Mass page and the booklets label "AI translation". Idempotent; an existing English is never replaced.
usage: python3 tools/trans/add_ai.py"""
import json, glob
F = 'data/masses.js'
s = open(F, encoding='utf8').read()
i = s.index('var DOMINICAN = '); head = s[:i]
D = json.loads(s[i + len('var DOMINICAN = '):].rstrip().rstrip(';'))
n = 0
for f in sorted(glob.glob('tools/trans/ai_propers_*.json')):
    for cid, t in json.load(open(f, encoding='utf8')).items():
        if cid not in D['chants']: print('not a chant:', cid); continue
        if (D['trans'].get(cid) or {}).get('t'): continue
        D['trans'][cid] = {'t': t, 'r': '', 's': 'own'}; n += 1
open(F, 'w', encoding='utf8').write(head + 'var DOMINICAN = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';\n')
miss = [c for c, x in D['chants'].items() if x.get('p') in ('in', 'gr', 'al', 'tr', 'se', 'of', 'co') and not (D['trans'].get(c) or {}).get('t')]
print('added', n, '; propers still without English:', len(miss), miss[:10])
