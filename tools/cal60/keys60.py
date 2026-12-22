#!/usr/bin/env python3
"""Match each entry of the 1960 Kalendarium (kal60.json) to a Mass of the site (data/masses.js) or a 1939 Kalendarium entry
(data/kalendar39.js), by the saint's name: first on the same day, then anywhere in the 1939 Kalendarium (feasts moved in 1960).
Writes kal60.json back with 'key' and 'kal39' (the 1939 day and title) and prints what found no Mass."""
import json, re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kal60 import tokens
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
s = open(os.path.join(ROOT, 'data/masses.js')).read(); M = json.loads(s[s.index('{'):s.rindex('}') + 1])['masses']
s = open(os.path.join(ROOT, 'data/kalendar39.js')).read(); K39 = json.loads(s[s.index('{'):s.rindex('}') + 1])
kal = json.load(open(os.path.join(HERE, 'kal60.json')))
# the Commune Sanctorum of the Missal of 1939 (tools/orat39/m39lin.txt 70030-73620), page -> (site Mass, name)
COMMON_M39 = {'1': ('C1bvm', 'Commune festorum B. Mariae Virg. (Salve sancta Parens)'),
              '2': ('Dedicatio', 'Commune Dedicationis Ecclesiae'),
              '5': ('C11s', 'Commune unius Martyris Pontificis (Sacerdotes Dei)'),
              '6': ('C11s', 'Commune unius Martyris Pontificis (Sacerdotes Dei)'),
              '8': ('C7s', 'Commune unius Martyris (Laetabitur), as the Ordo cites M39 p. 8*'),
              '10': ('C18s', 'Commune unius Martyris non Pontificis (In virtute)'),
              '13': ('C21s', 'Commune plurimorum Martyrum (Salus autem)'),
              '14': ('C25s', 'Commune plurimorum Martyrum (Intret)'),
              '17': ('C30s', 'Commune Confessoris Pontificis (Sacerdotes tui)'),
              '18': ('C32s', 'Commune Confessoris Pontificis (Statuit)'),
              '20': ('C35s', 'Commune Doctorum (In medio Ecclesiae)'),
              '22': ('C39s', 'Commune Confessoris non Pontificis (Iustus ut palma)'),
              '23': ('C42s', 'Commune Confessoris non Pontificis (Os iusti)'),
              '25': ('C25abb', 'Commune unius Abbatis (Os iusti), M39 p. 25*'),   # St Columba, Youngstown (C2, 2 Dec.)
              '26': ('C45s', 'Commune Virginis et Martyris (Loquebar); M39 p. 26*, as the Ordo cites'),
              '30': ('C51s', 'Commune unius Virginis non Martyris (Gaudeamus)'),
              '31': ('C55s', 'Commune unius Virginis non Martyris, alia Missa (Dilexisti)'),
              '33': ('C33s', 'Commune unius Martyris non Virginis'),
              '36': ('C36s', 'Commune nec Virginis nec Martyris'),
              '37': ('C36s', 'Commune nec Virginis nec Martyris'),
              '38': ('C36s', 'Commune nec Virginis nec Martyris')}
SPECIAL = {'Commemoratio Baptismatis Domini': 'S0113', 'B. Henrici Suso': 'S0215', 'S. Pauli a Cruce': 'S0428_2'}   # S0428_2: tools/cal60/m65_masses.py

def score(a, b):
    ta, tb = tokens(a), tokens(b)
    if not ta or not tb or len(ta & tb) < min(2, len(ta), len(tb)): return 0
    return len(ta & tb) / min(len(ta), len(tb))

def mtitle(k): return re.sub(r'^\d+ \w+\.? — ', '', M[k]['title'])

miss = []
for md, es in sorted(kal.items()):
    for e in es:
        best = (0, None, None)
        for k in M:
            if k.startswith('S' + md):
                sc = score(e['title'], mtitle(k))
                if sc > best[0]: best = (sc, k, md)
        for md2, rows in K39.items():
            for r in rows:
                sc = score(e['title'], r[0])
                if md2 != md:      # another day: only a full match of two names or more (a feast moved in 1960)
                    if tokens(e['title']) != tokens(r[0]) or len(tokens(r[0])) < 2: continue
                    sc -= .05
                if sc > best[0] and (r[2] or md2 == md): best = (sc, r[2], md2)
        sp = [v for k, v in SPECIAL.items() if e['title'].startswith(k)]
        if sp: best = (1, sp[0], md)
        if best[1] in M and not sp and score(e['title'], mtitle(best[1])) < .5: best = (0, None, None)   # the 1939 row matched, its Mass is another's
        if best[0] >= .5:
            e['key'] = best[1]; e['kal39'] = best[2]
        else:
            e['key'] = None; e['kal39'] = None
        # no Mass of its own: the Common the Ordo cites (Joseph, 29 Nov: "The Common it cites"), by its M39 page
        e.pop('common', None)
        if not (e['key'] and e['key'] in M):
            p = re.search(r'M39:?\s*(\d+)\*', ' '.join(e.get('allrefs') or [e['refs'] or '']))
            if p and p.group(1) in COMMON_M39:
                e['common'] = {'m39': p.group(1) + '*', 'key': COMMON_M39[p.group(1)][0], 'name': COMMON_M39[p.group(1)][1]}
        if not e['key'] or e['key'] not in M: miss.append((md, e['cls'], e['title'], e['key'], e['kal39'], (e.get('common') or {}).get('key')))
# feasts never seen winning because their day always falls in Lent or in 17-23 Dec (Codex nn. 24-25: those ferias outrank
# them, so the Ordo prints a Memoria): their class is that of the Calendarium reformatum, as masses.js has it
for md, es in kal.items():
    for e in es:
        if not e['cls'] and not e['won'] and e.get('key') in M and M[e['key']].get('rank') in ('I', 'II', 'III') and ('0225' <= md <= '0410' or '1217' <= md <= '1223'):
            e['cls'] = M[e['key']]['rank']; e['clsFrom'] = 'masses.js'
json.dump(kal, open(os.path.join(HERE, 'kal60.json'), 'w'), ensure_ascii=False, indent=1)
print('no Mass on the site:', len(miss))
for m in miss: print(' ', *m)
moved = [(md, e['title'], e['kal39']) for md, es in kal.items() for e in es if e.get('kal39') and e['kal39'] != md]
print('moved since 1939:', len(moved))
for m in sorted(moved): print(' ', *m)
