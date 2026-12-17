"""fit(gabc, text): the notes of the Nocturnale under the words of our Breviary, when the two differ only by the spelling, a slip of
the Nocturnale, or a word with the same number of syllables. Returns (gabc, [words that differ as words]) or None: where a word is
added, left out or has other syllables nothing is made up."""
import re, os, sys, difflib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from noct import syllables
import match_offices as mo
S = lambda w: mo.SPELL(mo.Y(mo.K(w)))
def parse(g):
    """[('w', [[text, notes]...])] and ('x', raw) for clefs, bars, signs"""
    out = []; i = 0; cur = None
    for m in re.finditer(r'(<i>[^<]*</i>|<sp>[^<]*</sp>\.?|\*)|([^\s()<*]*)\(([^()]*)\)|(\s+)', g):
        if m.group(1): cur = None; out.append(('x', m.group(1)))
        elif m.group(4): cur = None
        else:
            t, n = m.group(2), m.group(3)
            if not t: out.append(('x', '(%s)' % n)); continue                # a bar: it may stand within a word
            if cur is None: cur = []; out.append(('w', cur))
            cur.append([t, n])
    return out
def fit(g, text):
    P = parse(g); W = [p[1] for p in P if p[0] == 'w']; a = [S(''.join(s[0] for s in w)) for w in W]
    T = [w for w in re.sub(r'[*†]', ' ', text).split() if mo.K(w)]; b = [S(w) for w in T]
    diff = []
    if len(a) != len(b):                                       # the words divided otherwise: by the syllables, when their number is the same
        sy = [(re.sub(r'^[^\wáéíóúǽœæ]+', '', t), syllables(re.sub(r'^[^\wáéíóúǽœæ]+', '', t))) for t in T]; n = sum(len(q) for _, q in sy)
        if not W or n != sum(len(w) for w in W) or difflib.SequenceMatcher(None, ''.join(a), ''.join(b), False).ratio() < .97: return None
        fl = [x for w in W for x in w]; w2 = []; k = 0
        for t, q in sy: w2.append([[t[p:e], fl[k + j][1]] for j, (p, e, v) in enumerate(q)]); k += len(q)
        out = []; left = [len(w) for w in w2]; it = iter(w2); cur = None; k = 0           # the signs stay after the syllable they stood after
        seq = [];
        for kind, v in P:
            if kind == 'x': seq.append(('x', v))
            else: seq += [('s',)] * len(v)
        flat = [(wi, si) for wi, w in enumerate(w2) for si in range(len(w))]; j = 0; res = []; open_ = None
        for q in seq:
            if q[0] == 'x':
                if open_ is not None and flat[j - 1][1] < len(w2[open_]) - 1: return None      # a bar within a word
                res.append(q)
            else:
                wi, si = flat[j]; j += 1
                if si == 0: res.append(('w', [])); open_ = wi
                res[-1][1].append(w2[wi][si]) if res[-1][0] == 'w' else None
        return res, [t for t, x in zip(T, b) if x not in a]
    for w, t, x, y in zip(W, T, a, b):
        core = re.sub(r'^[^\wáéíóúǽœæ]+', '', t); sy = syllables(core)
        if x != y or mo.K(''.join(s[0] for s in w)) != mo.K(t):
            if len(sy) != len(w): return None
            if x != y and difflib.SequenceMatcher(None, x, y).ratio() < .5: return None
            for s, (p, q, v) in zip(w, sy): s[0] = core[p:q]
            if x != y: diff.append((''.join(s[0] for s in w)))
    return P, diff
def write(P):
    out = ''
    for k, v in P:
        if k == 'x': out += (v if re.match(r'\((::|:|;|,|[cf][1-4]|)\)', v) and out.endswith(')') else ' ' + v) + ' '
        else: out += ('' if out.endswith(' ') or not out else ' ') + ''.join('%s(%s)' % (s[0], s[1]) for s in v) + ' '
    return re.sub(r' +', ' ', re.sub(r' +', ' ', out)).strip()
