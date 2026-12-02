#!/usr/bin/env python3
"""E1: the prayer English from the St Dominic Missal 1959, as fix entries (tools/audit/fixes/E1.json).
Matching = tools/orat39/dm_verbatim.py (strict Latin match against the DM's own Latin), run on the simulated state after every
fixes file that sorts before E1.json (state.py -> /tmp/E1/state). Writes /tmp/E1/res.pkl and /tmp/E1/plan.json (no repo write)."""
import json, os, re, sys, pickle, collections
REPO = '/home/claude/dominican-liturgy'; ST = '/tmp/E1/state/'
sys.path.insert(0, REPO + '/tools/orat39'); sys.path.insert(0, REPO + '/tools/orat39/dm1959')
import dm_verbatim as V
NAMES = {'/data/orations.js': 'orations.json', '/data/memoriae.js': 'memoriae.json', '/data/addiv.js': 'addiv.json'}
V.load = lambda path, var: (None, json.load(open(ST + NAMES[path], encoding='utf8')), None)

FULL = {  # the conclusions in the 1959 Missal's own wording (coordinator 2 Dec): DM pdf p. 25 (Adv1 Collect, 'Qui vivis', printed in full)
 # and pdf p. 402 (Holy Saturday, 'Per eumdem' printed in full: "through the same Jesus Christ our Lord, Your Son, who lives and reigns with
 # You in the unity of the Holy Spirit God forever and ever", with the ', God,' of p. 25); 'Per Dominum' and 'qui tecum vivit' are never
 # printed in full in the 1959 Missal: the same wording without 'the same'
 'dom': 'through our Lord Jesus Christ, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, forever and ever.',
 'eum': 'through the same Jesus Christ our Lord, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, forever and ever.',
 'vivis': 'who live and reign with God the Father in the unity of the Holy Spirit, God, forever and ever.',
 'vivit': 'who lives and reigns with You in the unity of the Holy Spirit, God, forever and ever.',
}
OLD_FULL = {
 'dom': 'through our Lord Jesus Christ, Your Son, who lives and reigns with You in the unity of the Holy Spirit, God, world without end.',
 'eum': 'through the same Jesus Christ, Your Son, our Lord, who lives and reigns with You in the unity of the Holy Spirit, God, world without end.',
 'vivis': 'who live and reign with God the Father, in the unity of the Holy Spirit, God, world without end.',
 'vivit': 'who lives and reigns with You in the unity of the Holy Spirit, God, world without end.',
}
def ltype(la):
    m = V.CONCL_LA.search(la)
    if not m: return None
    c = m.group(0)
    t = ('eum' if re.match(r'\s*Per e[uú][nm]dem', c) else 'dom' if re.match(r'\s*Per D[oó]minum', c) else
         'vivis' if re.match(r'\s*Qui vivis', c) else 'vivit' if re.match(r'\s*(?:Qui|qui) (?:tecum )?vivit', c) else
         'christ' if re.match(r'\s*Per Christum', c) else 'other')
    return t, ('eiúsdem' in c or 'ejúsdem' in c), c
# the DM's own cue at the end of its English
CUE = re.compile(r'(?P<mark>[;:,.]?)\s*(?P<cue>(?:[Tt]hrough|[Ww]ho (?:live|lives))\b[^;:]*?)$')
def cue_type(c):
    c = c.lower()
    if re.match(r'through\W*(?:our|etc)\b', c) or re.match(r'through\W*$', c): return 'dom'
    if c.startswith('through the same'): return 'eum'
    if re.match(r'who live\b', c): return 'vivis'
    if c.startswith('who lives'): return 'vivit'
    if c.startswith('through christ'): return 'christ'
    return None
def assemble(dm_en, la):
    """DM body verbatim (with the DM's mark before its conclusion) + the conclusion of the Latin's type in the site's 1959-style wording.
    -> (en, flag or None)"""
    lt = ltype(la)
    if not lt: return None, 'no-latin-concl'
    t, same, _ = lt
    if re.search(r'(?:ever and ever|without end)\.?$', dm_en): return dm_en, None          # printed in full: verbatim
    m = None
    for mm in re.finditer(r'(?P<mark>[;:,.]?)\s*(?P<cue>(?:[Tt]hrough|[Ww]ho (?:live|lives))\b)', dm_en): m = mm
    if not m or len(dm_en) - m.start() > 60: return None, 'no-dm-cue'
    ct = cue_type(dm_en[m.start('cue'):])
    if ct != t: return None, f'cue:{ct}/latin:{t}'
    if t not in FULL: return None, 'type:' + t
    full = FULL[t]
    if same: full = full.replace('unity of the Holy Spirit', 'unity of the same Holy Spirit')
    body = dm_en[:m.start()].rstrip(); mark = m.group('mark') or ''
    if mark == '.': full = full[0].upper() + full[1:]
    sep = mark + ' ' if mark else (' ' if t in ('vivit', 'vivis') else ', ')
    return body + sep + full, None

def main():
    if '--table' in sys.argv or not os.path.exists('/tmp/E1/res.pkl'):  # build_table reads work/dmrec.pkl
        res, recs = V.build_table(); pickle.dump(res, open('/tmp/E1/res.pkl', 'wb'))
    res = pickle.load(open('/tmp/E1/res.pkl', 'rb'))
    pages = collections.defaultdict(list)
    for key, v in res.items():
        for c in v['cands']:
            if c[0]: pages[key[:2]].append(c[2]['p'])
    pm = {k: sorted(p)[len(p) // 2:len(p) // 2 + 1] for k, p in pages.items()}
    plan = {}
    for key, v in res.items():
        c, alts = V.choose(key, v, pm)
        if not c:
            why = 'none'
            if v['cands'] and v['cands'][0][1] >= 0.8: why = 'differs'
            plan['|'.join(key)] = {'s': None, 'why': why, 'real': v['cands'][0][3] if v['cands'] else None,
                                   'near': (v['cands'][0][2]['i'], v['cands'][0][2]['p'], v['cands'][0][2]['en']) if v['cands'] else None}
            continue
        r = c[2]; flags = []
        if not r['en_concl']: flags.append('no-concl')
        if r['unk']: flags.append('unk:' + ','.join(r['unk']))
        if not (0.8 <= len(r['en']) / max(1, len(v['la'])) <= 2.4): flags.append('len')
        if alts > 1: flags.append('alts:%d' % alts)
        if c[2]['typ'] != key[2] and not (key[2] == 'sp' and c[2]['typ'] == 'or'): flags.append('typ:' + c[2]['typ'])
        plan['|'.join(key)] = {'s': 'dm', 'dm': r['en'], 'p': r['p'], 'i': r['i'], 'flags': flags, 'la': v['la'], 'cur': v['en_old']}
    json.dump(plan, open('/tmp/E1/plan.json', 'w'), ensure_ascii=False, indent=0)
    cnt = collections.Counter((k.split('|')[0], x['s'] or x['why'], bool(x.get('flags'))) for k, x in plan.items())
    for x in sorted(cnt.items(), key=str): print(x)
if __name__ == '__main__': main()

_S = {}
def state(name):
    if name not in _S: _S[name] = json.load(open(ST + name + '.json', encoding='utf8'))
    return _S[name]
def cur(key):
    """(full latin, current english, path to the english, path to en_src or None) for a plan key 'file|id|field'"""
    file, rest = key.split('|', 1); k, f = rest.rsplit('|', 1)
    if file == 'addiv':
        x = state('addiv')['sets'][k][f]
        return x['la'] + ' ' + x.get('lc', ''), x['en'], ['sets', k, f, 'en'], ['sets', k, f, 's']
    x = state(file)[k][f]
    return x[0], x[1], [k, f, 1], [k, 'en_src', f]
