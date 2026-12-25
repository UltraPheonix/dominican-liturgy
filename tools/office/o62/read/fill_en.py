"""fill_en.py: the English that the 1954 and 1909 Offices of the site already have for a Latin line, or for a part of one (a responsory is written in parts), wherever the draft of 1962 has none or still Latin.
Writes tools/office/o62/en62.json {key of the Latin: English}; build62.other_en asks it first after hand62.EN. Lines are taken word for word, never put together."""
import json, re, glob, os, sys, collections, pickle
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'); sys.path.insert(0, os.path.join(R, 'tools/office/o62'))
import unicodedata
nz = lambda t: re.sub('[^a-z]', '', ''.join(c for c in unicodedata.normalize('NFD', re.sub(r'<[^>]*>', ' ', t).lower().replace('æ', 'ae').replace('œ', 'oe').replace('ǽ', 'ae')) if not unicodedata.combining(c)).replace('j', 'i'))
LAT = re.compile(r'(?<![\w])[a-zæœ]*[áéíóúǽý][a-zæœáéíóúǽ]*')
def rows(base):
    P = os.environ.get('O62', '/tmp/w62/draft') if base == 'office1962' else R + '/data/' + base; C = json.load(open(P + '/common.json', encoding='utf-8')); C = C.get('b', C); done = set()
    for f in sorted(glob.glob(P + '/202*/*.json')):
        D = json.load(open(f, encoding='utf-8')); B = D.get('b') or {}
        for h, L in D['h'].items():
            for r in L:
                if len(r) > 1 and (r[0], r[1]) not in done: done.add((r[0], r[1])); yield f[-15:-5].replace('/', '-'), h, B.get(r[0]) or C.get(r[0]) or '', B.get(r[1]) or C.get(r[1]) or ''
def index():
    X = {}
    def put(a, e, w):
        k = nz(a); e = re.sub(r'\s+', ' ', re.sub(r'⟦\w*⟧|<(?!br)[^>]*>', '', e)).strip()
        if len(k) > 11 and e and not LAT.search(e): X.setdefault(k, collections.Counter())[e] += w
    for base in ('office', 'office1909'):
        for d, h, la, en in rows(base):
            A, E = la.split('\n'), en.split('\n')
            if len(A) != len(E): continue
            for a, e in zip(A, E):
                if a[:1] == '§' or a.startswith('<h>'): continue
                a = re.sub(r'⟦\w*⟧|<n>.*?</n>|<r>.*?</r>', '', a); e = re.sub(r'⟦\w*⟧|<n>.*?</n>|<r>.*?</r>', '', e); put(a, e, 2); P, Q = a.split(' * '), e.split(' * ')
                if len(P) == len(Q) > 1:
                    for x, y in zip(P, Q): put(x, y, 1)
    return X
def main():
    X = index(); out = {}; miss = collections.OrderedDict()
    for d, h, la, en in rows('office1962'):
        if la.startswith('<h>Martyrolog'): continue
        for a, e in zip(la.split('\n'), en.split('\n')):
            if a[:1] == '§' or a.startswith('<h>') or not nz(a): continue
            if e.strip() and not LAT.search(re.sub('<[^>]*>', '', e)): continue
            b = re.sub(r'<r>.*?</r>|<n>.*?</n>', '', a); k = nz(b); P = b.split(' * ')
            if k in X: out[k] = X[k].most_common(1)[0][0]
            elif len(P) == 2 and all(nz(p) in X for p in P): out[k] = ' * '.join(X[nz(p)].most_common(1)[0][0] for p in P)
            else: miss.setdefault(a, []).append(d + h[:2])
    p = R + '/tools/office/o62/en62.json'; old = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}; old.update(out)
    json.dump(old, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True); print(len(out), 'found,', len(miss), 'not'); json.dump(miss, open('/tmp/w62/en_miss.json', 'w'), ensure_ascii=False)
if __name__ == '__main__': main()
