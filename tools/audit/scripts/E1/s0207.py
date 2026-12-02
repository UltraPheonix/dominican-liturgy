# S0207 St Romuald (7 Feb): M39 p. 377 (pdf 228) 'S. ROMUALDI Abbatis (d.) Officium Os justi, ut in Communi Abbatis, pag. 25*'; the Common
# (pp. 25*-26*, pdf 380-381) prints the red N. for the name: the name put in, as the site does for every Common-based saint (S0321 'Benedíctus')
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import get
F = '/home/claude/dominican-liturgy/tools/audit/fixes/E1.json'; E = json.load(open(F)); OF = 'data/orations.js'
src = 'M39 p. 377 (pdf 228); pp. 25*-26* (pdf 380-381)'
why = ("rubric p. 377 'S. ROMUALDI Abbatis (d.) Officium Os justi, ut in Communi Abbatis, pag. 25*' (seen on the scan); the Common prints the red N. "
       "for the saint's name, put in as for every Common-based saint on the site (e.g. S0321 'Benedíctus'); coordinator 2 Dec")
LA = {'or': ('beáti N. Abbátis', 'beáti Romuáldi Abbátis'), 'se': ('sanctus N. Abbas', 'sanctus Romuáldus Abbas'), 'pc': ('beátus N. Abbas', 'beátus Romuáldus Abbas')}
out = []
for f, (a, b) in LA.items():
    la = get('orations', ['S0207', f, 0]); assert la.count(a) == 1
    out.append({'file': OF, 'path': ['S0207', f, 0], 'old': la, 'new': la.replace(a, b), 'src': src, 'why': why})
    en = get('orations', ['S0207', f, 1]); assert en.count('abbot N.,') == 1, en
    out.append({'file': OF, 'path': ['S0207', f, 1], 'old': en, 'new': en.replace('abbot N.,', 'abbot Romuald,'), 'src': 'St Dominic Missal 1959, pdf p. 734 (Common No. 15); its Feb. 7 page (pdf p. 842): "ST. ROMUALD, AB. Mass: No. 15, p. 710."',
                'why': "the 1959 Common's English with the saint's name for its N. (the 1959 Missal prints no proper text for him): labelled AI translation (coordinator 2 Dec)"})
    out.append({'file': OF, 'path': ['S0207', 'en_src', f], 'old': get('orations', ['S0207', 'en_src', f]), 'new': 'ai', 'src': 'St Dominic Missal 1959, pdf p. 842', 'why': 'label: the 1959 wording adapted (name for N.): AI translation'})
for o in out: print(o['path'], '|', str(o['new'])[:110])
E += out; json.dump(E, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
