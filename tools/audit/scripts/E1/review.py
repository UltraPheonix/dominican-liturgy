"""classify every DM match: auto (clean) or eye (to check on the DM scan)"""
import json, re, sys, difflib, pickle, collections
sys.path.insert(0, '.')
from e1 import assemble, cur, CUE
P = json.load(open('/tmp/E1/plan.json'))
pairs, _, _ = pickle.load(open('/home/claude/dominican-liturgy/tools/orat39/dm1959/work/pairs.pkl', 'rb'))
def L(s): return re.sub(r'[^a-z]', '', s.lower().replace('0 ', 'o '))
STRICT = re.compile(r"(?:through\W*(?:our|the same|Christ|etc)\b[^.]{0,40}\.|through\.|[Ww]ho\s+lives?\s+and\s+reigns?[^.]{0,120}\.)")
def agree(dm, layer):
    layer = re.sub(r'\s+', ' ', layer)
    m = STRICT.search(layer, max(0, int(len(dm) * 0.6)))
    if m: layer = layer[:m.end()]
    a, b = L(dm), L(layer)
    # layer may run on past the conclusion: compare against its prefix of the same length
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return sm.ratio()
def rows():
    out = {}
    for k, x in P.items():
        if x['s'] != 'dm': continue
        la, en, pe, ps = cur(k)
        if k.startswith('addiv'):
            new, fl = x['dm'], None
        else:
            new, fl = assemble(x['dm'], la)
        ag = agree(x['dm'], pairs[x['i']]['en'])
        flags = [f for f in x['flags'] if not f.startswith('no-concl')] + ([fl] if fl else [])
        if ag < 0.97: flags.append('agree:%.3f' % ag)
        out[k] = {'new': new, 'flags': flags, 'ag': ag, 'cur': en, 'p': x['p'], 'i': x['i']}
    return out
if __name__ == '__main__':
    R = rows()
    c = collections.Counter(); 
    for k, r in R.items():
        c['auto' if not r['flags'] else 'eye'] += 1
        for f in r['flags']: c['f:' + re.sub(r'[:,].*', '', f)] += 1
    print(c)
    json.dump(R, open('/tmp/E1/review.json', 'w'), ensure_ascii=False, indent=0)
