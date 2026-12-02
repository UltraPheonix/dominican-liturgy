#!/usr/bin/env python3
"""Write the 1928 Kyriale list into js/app.js (between // KY28-BEGIN and // KY28-END) from the
transcribers' manifests tools/g28/kyriale/{A,B,C}.json. Only files that exist in gabc/ are wired.

Names follow the site's pattern so that ordinaryIds() finds them: "Kyrie II", "Gloria IX", "Credo III", "Ite IV",
"Benedicamus VIII". A "vel" intonation is named "Gloria (vel) IX", so that it is never picked automatically.
Responses keep the names of the GregoBase pieces they replace (RESP below)."""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
H = os.path.join(R, 'tools/g28/kyriale')
ORDER = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'resp', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'credo']
PART = {'kyrie': 'Kyrie', 'gloria': 'Gloria', 'sanctus': 'Sanctus', 'agnus': 'Agnus', 'ite': 'Ite', 'benedicamus': 'Benedicamus'}
# GregoBase (1950) names each 1928 piece replaces, besides its own name
ALSO = {'Kyrie VIII': ['Kyrie VIII - Profestis diebus'], 'Gloria X': [], 'Sanctus X': [], 'Agnus X': []}

def entries():
    out = []
    for f in 'ABC':
        p = os.path.join(H, f + '.json')
        if os.path.exists(p):
            out += json.load(open(p, encoding='utf8'))
    return out

def name_of(e):
    file, mass, part = e['file'], e.get('mass', ''), (e.get('part') or '').lower()
    if file.startswith('op-g28-credo-'):
        return 'Credo ' + file.rsplit('-', 1)[1], []
    if file.startswith('op-g28-resp-'):
        return e['name'], e.get('replaces', [])
    base = PART.get(part.replace('-vel', ''), e['name'].split()[0])
    if file.endswith('-vel'):
        return '%s (vel) %s' % (base, mass), []
    n = '%s %s' % (base, mass)
    return n, ALSO.get(n, [])

def key(e):
    f = e['file']
    m = 'credo' if f.startswith('op-g28-credo') else 'resp' if f.startswith('op-g28-resp') else e.get('mass', '')
    return ORDER.index(m) if m in ORDER else 99

rows = []
for e in sorted(entries(), key=key):
    if not os.path.exists(os.path.join(R, 'gabc', e['file'] + '.gabc')):
        print('skip (no gabc):', e['file'], file=sys.stderr); continue
    n, also = name_of(e)
    rows.append('      [%s, %s, %s, %s],' % (json.dumps(e['file']), json.dumps(n, ensure_ascii=False),
                                             json.dumps(str(e.get('page', '')).replace(' ', '')), json.dumps(also, ensure_ascii=False)))
app = os.path.join(R, 'js/app.js')
s = open(app, encoding='utf8').read()
s2 = re.sub(r'(      // KY28-BEGIN\n).*?(      // KY28-END)', lambda m: m.group(1) + ''.join(r + '\n' for r in rows) + m.group(2), s, flags=re.S)
assert s2 != s or rows == [], 'markers not found'
open(app, 'w', encoding='utf8').write(s2)
print(len(rows), 'pieces wired')
