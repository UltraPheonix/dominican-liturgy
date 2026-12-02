"""Write the resolutions of res1.py (the prayers whose 1959 Latin differs from the 1939 Latin) as E1.json entries:
'dm' (the difference is OCR or does not reach the English) or the 1959 wording adapted to the 1939 Latin, labelled AI translation."""
import json, sys, os, re, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import res1
from batch import clean, get, stateZ, FULL, ltype
from e1 import cur
from manual import force
P = json.load(open('/tmp/E1/plan.json'))
byi = {r['i']: r for r in pickle.load(open('/home/claude/dominican-liturgy/tools/orat39/dm1959/work/dmrec.pkl', 'rb')) if r}
F = '/home/claude/dominican-liturgy/tools/audit/fixes/E1.json'; E = json.load(open(F))
stateZ()
files = {'orations': 'data/orations.js', 'memoriae': 'data/memoriae.js', 'addiv': 'data/addiv.js'}
out = []; pending = {}; n = 0
for k, v in res1.R1.items():
    file, rest = k.split('|', 1); mk, f = rest.rsplit('|', 1); fn = files[file]
    i = P[k]['near'][0]
    lab = 'dm' if (v == 'dm' or k in res1.DMSET) else 'ai'
    text = byi[i]['en'] if v == 'dm' else v
    la = cur(k)[0]
    new = clean(force(text, la, k), i)
    src = f"St Dominic Missal 1959, pdf p. {P[k]['near'][1] + 1}"
    why = ("1959 English as printed (its Latin differs from the 1939 Latin only by OCR or in a way the English does not show; read on the scan where the OCR was damaged)"
           if lab == 'dm' else
           "1959 wording adapted to the 1939 Latin (the 1959 prints this prayer with another saint's name, N., or another word): AI translation (RULINGS 27 Nov 22:05, 28 Nov 08:45)")
    if file == 'addiv':
        base = ['sets', mk, f]; x = get('addiv', base)
        t, same, _ = ltype(x['la'] + ' ' + x['lc'])
        m = None
        for mm in re.finditer(r'(?P<mark>[;:,.]?)\s*(?:[Tt]hrough|[Ww]ho (?:live|lives))\b', new): m = mm
        body = new[:m.start()].rstrip(' ;:,.') if m else new
        ec = FULL[t]; ec = ec[0].upper() + ec[1:]
        if same: ec = ec.replace('unity of the Holy', 'unity of the same Holy')
        items = [(base + ['en'], body, x['en']), (base + ['ec'], ec, x.get('ec')), (base + ['s'], lab, x.get('s'))]
    else:
        vv = get(file, [mk]); items = [([mk, f, 1], new, vv[f][1])]
        es = vv.get('en_src')
        if es is None and (fn, mk) in pending: pending[(fn, mk)]['new'][f] = lab
        elif es is None: items.append(([mk, 'en_src'], {f: lab}, None))
        else: items.append(([mk, 'en_src', f], lab, es.get(f)))
    for path, val, old in items:
        if val == old: continue
        e = {'file': fn, 'path': path, 'old': old, 'new': val, 'src': src, 'why': why if path[-1] in (1, 'en') else 'label: ' + ('St Dominic Missal 1959' if lab == 'dm' else 'AI translation')}
        if old is None: e['op'] = 'add'
        out.append(e)
        if path[-1] == 'en_src': pending[(fn, mk)] = e
    n += 1
E += out; json.dump(E, open(F, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('prayers', n, 'entries', len(out), 'total', len(E))
