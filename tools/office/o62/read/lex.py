"""lex.py: the Latin words of the site's checked Offices (1909, 1954) and of the November text, with the accents, in the spelling of 1962 (i for j): lex.pkl"""
import json, glob, re, unicodedata, collections, pickle, sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')); W = re.compile(r"[^\W\d_]+"); OUT = '/tmp/w62/lex.pkl'
def fold(t): return ''.join(c for c in unicodedata.normalize('NFD', t.lower().replace('æ', 'ae').replace('œ', 'oe').replace('ǽ', 'ae')) if not unicodedata.combining(c)).replace('j', 'i')
i62 = lambda t: t.replace('j', 'i').replace('J', 'I')
def texts():
    for base in (ROOT + '/data/office', ROOT + '/data/office1909', '/tmp/w62/data/office'):
        C = json.load(open(base + '/common.json')); C = C.get('b', C); seen = set()
        for f in sorted(glob.glob(base + '/202*/*.json')):
            D = json.load(open(f)); B = D.get('b') or {}
            for h in D['h'].values():
                for r in h:
                    if r[0] in seen: continue
                    seen.add(r[0]); yield base, re.sub(r'<[^>]*>|⟦\w*⟧|⟨\w*⟩', lambda m: '' if m[0] in ('<c>', '</c>') else ' ', B.get(r[0]) or C.get(r[0]) or '')
        for f in glob.glob(base + '/psalter/[0-9][0-9].json'):
            for v in json.load(open(f)).values(): yield base, re.sub(r'<[^>]*>', ' ', v) if isinstance(v, str) else ' '.join(map(str, v))
if __name__ == '__main__':
    F, NV, B2 = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter), collections.Counter()
    for base, t in texts():
        ws = [i62(w).lower() for w in W.findall(t)]; k = 1 if '/tmp/w62' in base else 3
        for w in ws:
            if k == 3: F[fold(w)][w] += k
            else: NV[fold(w)][w] += 1
        for a, b in zip(ws, ws[1:]): B2[(fold(a), fold(b))] += 1
    for q, c in NV.items():   # (words of the November text alone weigh little)
        if q not in F: F[q] = {w: 1 for w in c}
    pickle.dump((dict(F), dict(B2)), open(OUT, 'wb')); print(len(F), len(B2))
