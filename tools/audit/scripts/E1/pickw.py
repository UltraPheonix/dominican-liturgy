"""write the 1959 texts found on the page for prayers the pairing had missed (pick.py; Latin compared word by word, OCR-only
differences; doubtful marks read on the scan) as E1.json entries labelled 'dm'"""
import json, sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import get, stateZ, FULL, ltype
from e1 import cur
from manual import force
T = json.load(open('/tmp/E1/picked_clean.json')); R = json.load(open('/tmp/E1/picked.json'))
FIXP = {'Pent5|or': [('which sur-: pass', 'which surpass')], 'S0131|or': [("flourish in' Your Church: grant", 'flourish in Your Church; grant')],
        'S0211|pc': [('Mother,.O', 'Mother, O')], 'G420|pc': [('Mother,.O', 'Mother, O')], 'S0118|pc': [('happiness; through', 'happiness: through')],
        'd38|se': [('predestined blessed through', 'predestined blessed: through')], 'S0612b|pc': [('neverending', 'never-ending')],
        'S0410b|or': [('efficient m deeds', 'efficient in deeds')]}
SKIP = {'orations|Quad4t|or'}   # 'O Lord;' not legible on the scan crop: left for a later look
F = '/home/claude/dominican-liturgy/tools/audit/fixes/E1.json'; E = json.load(open(F)); stateZ()
files = {'orations': 'data/orations.js', 'memoriae': 'data/memoriae.js', 'addiv': 'data/addiv.js'}
out = []; pending = {}; n = 0
for k, t in T.items():
    if k in SKIP: continue
    for kk, reps in FIXP.items():
        if k.endswith(kk):
            for a, b in reps: t = t.replace(a, b)
    file, rest = k.split('|', 1); mk, f = rest.rsplit('|', 1); fn = files[file]
    new = force(t, cur(k)[0], k)
    src = f"St Dominic Missal 1959, pdf p. {R[k]['p'] + 1}"
    why = "1959 English verbatim (prayer the automatic pairing had missed; its Latin on the same page compared word by word, OCR differences only)"
    if file == 'addiv':
        base = ['sets', mk, f]; x = get('addiv', base); tt, same, _ = ltype(x['la'] + ' ' + x['lc'])
        m = None
        for mm in re.finditer(r'(?P<mark>[;:,.]?)\s*(?:[Tt]hrough|[Ww]ho (?:live|lives))\b', new): m = mm
        body = new[:m.start()].rstrip(' ;:,.') if m else new
        ec = FULL[tt]; ec = ec[0].upper() + ec[1:]
        if same: ec = ec.replace('unity of the Holy', 'unity of the same Holy')
        items = [(base + ['en'], body, x['en']), (base + ['ec'], ec, x.get('ec')), (base + ['s'], 'dm', x.get('s'))]
    else:
        vv = get(file, [mk]); items = [([mk, f, 1], new, vv[f][1])]
        es = vv.get('en_src')
        if es is None and (fn, mk) in pending: pending[(fn, mk)]['new'][f] = 'dm'
        elif es is None: items.append(([mk, 'en_src'], {f: 'dm'}, None))
        else: items.append(([mk, 'en_src', f], 'dm', es.get(f)))
    for path, val, old in items:
        if val == old: continue
        e = {'file': fn, 'path': path, 'old': old, 'new': val, 'src': src, 'why': why if path[-1] in (1, 'en') else 'label: St Dominic Missal 1959'}
        if old is None: e['op'] = 'add'
        out.append(e)
        if path[-1] == 'en_src': pending[(fn, mk)] = e
    n += 1
E += out; json.dump(E, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('prayers', n, 'entries', len(out), 'total', len(E))
