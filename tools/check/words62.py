"""words62.py [DATE …]: words of the 1962 Office that stand nowhere in the 1909 and 1954 Offices nor in the Vulgate of the site, and English words that are Latin: a misreading or litter shows here first."""
import json, re, sys, os, glob, collections, pickle
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); W = re.compile(r"[A-Za-zÀ-ÿœŒǽǼýÝ]+"); K = '/tmp/w62/words62.pkl'
clean = lambda t: re.sub(r'<br>', ' ', re.sub(r'<[rn]>.*?</[rn]>', ' ', t))
nj = lambda w: w.lower().replace('j', 'i')
def base():
    if os.path.exists(K): return pickle.load(open(K, 'rb'))
    la = collections.Counter(); en = collections.Counter()
    for b in ('office', 'office1909'):
        C = json.load(open(R + '/data/%s/common.json' % b)); C = C.get('b', C); LA = set(); EN = set(); T = {}
        for f in glob.glob(R + '/data/%s/202*/*.json' % b):
            D = json.load(open(f)); B = D.get('b') or {}
            for h, rows in D['h'].items():
                for r in rows:
                    for i, S in ((0, LA), (1, EN)):
                        if len(r) > i: S.add(B.get(r[i]) or C.get(r[i]) or '')
        for t in LA: la.update(nj(w) for w in W.findall(clean(t)))
        for t in EN: en.update(w.lower() for w in W.findall(clean(t)))
    v = collections.Counter()
    for f in glob.glob(R + '/bible/la/*.txt'): v.update(nj(w) for w in W.findall(open(f, encoding='utf-8').read()))
    pickle.dump((la, en, v), open(K, 'wb')); return la, en, v
def main():
    la, en, v = base(); D0 = sys.argv[1:]; B = os.environ.get('O62', '/tmp/w62/draft'); C = json.load(open(B + '/common.json')); C = C.get('b', C); out = collections.OrderedDict(); eo = collections.OrderedDict()
    un = lambda w: re.sub('[áéíóúýǽ]', lambda m: 'aeiouyæ'['áéíóúýǽ'.index(m[0])], w)
    lu = {un(w) for w in la} | {un(w) for w in v}
    for f in sorted(glob.glob(B + '/202*/*.json')):
        d = f[-15:-5].replace('/', '-')
        if D0 and d not in D0: continue
        D = json.load(open(f)); g = lambda k: D['b'].get(k) or C.get(k) or ''
        for h, rows in D['h'].items():
            for r in rows:
                if g(r[0]).startswith('<h>Martyrol'): continue
                for l in re.sub(r'§\S+', '', clean(g(r[0]))).split('\n'):
                    for m in W.finditer(l):
                        w = nj(m[0])
                        if la[w] or v[w]: continue
                        out.setdefault(m[0] + ('' if un(w) in lu else ' !'), [d + ' ' + h[:4], l[max(0, m.start() - 45):m.end() + 30]])
                if len(r) > 1:
                    for l in re.sub(r'§\S+', '', clean(g(r[1]))).split('\n'):
                        for m in W.finditer(l):
                            w = m[0].lower()
                            if en[w] or len(w) < 2: continue
                            eo.setdefault(m[0], [d + ' ' + h[:4], l[max(0, m.start() - 45):m.end() + 30]])
    print('Latin', len(out)); [print('  ', k, *x) for k, x in out.items()]; print('English', len(eo)); [print('  ', k, *x) for k, x in eo.items()]
main()
