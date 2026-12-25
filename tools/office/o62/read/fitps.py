"""fitps.py VOLUME RANGES: the psalm verses of the draft against the pages: words and the place of the star"""
import sys, re, json, os, glob, difflib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fit
from fit import W, nf
T = []
for r in sys.argv[2].split(','): T += fit.tokens(sys.argv[1], r)
X = fit.Fit(T); J = {}
for f in sorted(glob.glob(fit.B + '/psalter/[0-9][0-9].json')): J.update(json.load(open(f)))
n = ok = 0; seen = set()
for k, t in sorted(J.items()):
    for l in t.split('\n'):
        if not re.search('[áéíóú]|æ', l) or re.search(r'\b(the|and|of)\b', l): continue
        m = re.match(r'^<n>(\d+:\w+)</n> ', l); ref = m[1] if m else ''; body = re.sub(r'<[^>]*>', ' ', l[m.end() if m else 0:]); b = re.sub(r'[*†‡]', ' ', body)
        if b in seen: continue
        seen.add(b); r = X.fit(b); n += 1
        if r is None: print('NOWHERE', k, ref, body[:90]); continue
        new, pg, note, q, c = r
        if note or [nf(w) for w in W.findall(new)] != [nf(w) for w in W.findall(b)]:
            a, z = W.findall(b), W.findall(new); d = ['%s → %s' % (' '.join(a[max(0, i1 - 1):i2 + 1]), ' '.join(z[max(0, j1 - 1):j2 + 1])) for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [x.lower() for x in a], [x.lower() for x in z], autojunk=False).get_opcodes() if op != 'equal']
            print('%.2f' % q, pg, ref, body[:44], '|', ' ; '.join(note)[:160], '|', ' ; '.join(d)[:200])
        else: ok += 1
print(n, 'verses', ok, 'the same')
