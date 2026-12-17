"""the notes of the Nocturnale beside GregoBase's scores of the same words (Jandel 1862, Matutinum 1936, Antiphonarium 1933)"""
import json, sys, re, os, difflib, collections
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..')); import match_offices as mo
def notes(g):
    g = g.split('%%')[-1]; clef = 4; F = False; out = []
    for m in re.findall(r'\(([^)]*)\)', g):
        c = re.match(r'^([cf])b?([1-4])$', m.strip())
        if c: base = (int(c.group(2)) - 1) * 2 + 3 - (0 if c.group(1) == 'c' else 3); continue
        m = re.sub(r'[ixgkelfh]x|[a-m][y#]', '', m); m = re.sub(r'\[[^\]]*\]', '', m)
        for q in re.findall(r'[a-mA-M]', m): out.append(ord(q.lower()) - 97 - base)
    return out
def main(D):
    A = json.load(open(D + '/pieces.json')); GB = json.load(open(os.path.join(H, '../../gregobase/gb_op.json'))); ix = collections.defaultdict(list)
    for x in GB:
        k = mo.Y(mo.noTP(x['gabc'].split('<sp>V/')[0])); ix[k[:14]].append((k, x))
    n = ex = 0; R = []
    for a in A:
        k = mo.Y(mo.noTP(a['gabc'].split('<sp>V/')[0]))
        for q, x in ix.get(k[:14], []):
            if difflib.SequenceMatcher(None, q[:60], k[:60]).ratio() < .9 or abs(len(q) - len(k)) > 12: continue
            u = notes(mo.re.split(r'<i>\s*T\. ?P|<sp>V/', a['gabc'])[0]); v = notes(mo.re.split(r'<i>\s*T\. ?P|<sp>V/', x['gabc'])[0]); r = difflib.SequenceMatcher(None, u, v, False).ratio(); R.append((r, a['label'], a['page'], x['id'], x['book'][:24], len(u), len(v), k[:30]))
    R.sort(reverse=True); print(len(R), 'pairs; same notes >=.95:', sum(r[0] >= .95 for r in R), ' >=.85:', sum(r[0] >= .85 for r in R))
    for r in R[::max(1, len(R) // 45)]: print('%.2f' % r[0], *r[1:])
if __name__ == '__main__': main(sys.argv[1])
