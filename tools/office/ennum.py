#!/usr/bin/env python3
"""The numbers of a reference or a psalm in the English must be the Latin's: python3 tools/office/ennum.py 1954|1909 (after the finishing; a
second run changes nothing). The English of a heading had been found by its words alone, so "Psalmus 4" showed "Psalm 61" (1909) and "(Hom. 17 in
Evang.)" showed "(Homily 8 on the Gospels)" (17 Dec 2026)."""
import glob, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
NUM = re.compile(r'\d+(?:\s*[(]\d+[^)]*[)])?')
OWN_ = {'(Tract. 115 in Joan. 18-36)': '<r>(Tractate 115 on John 18, 36)</r>'}
def numfix(la, en):
    """one line and its English -> the English with the Latin's numbers, or None when they cannot be matched"""
    if re.sub(r'<[^>]+>', '', la) in OWN_: return OWN_[re.sub(r'<[^>]+>', '', la)]
    ls = re.sub(r'<[^>]+>', '', la); m = re.match(r'^\s*Psalmus (.+?)\.?\s*$', ls)
    if m and re.match(r'^<r>Psalm\b[^<]*</r>$', en): return '<r>Psalm %s</r>' % re.sub(r'\bi*j\b|\bvi*j\b', lambda x: x.group(0).replace('j', 'i'), m.group(1))
    a = re.findall(r'\d+', re.sub(r'(?<![\w.])I(?![\w])', '1', ls)); b = re.findall(r'\d+', en)
    if a == b: return en
    if len(a) != len(b): 
        a = re.findall(r'\d+', ls)
        if a == b: return en
        if len(a) != len(b):
            m, q = re.match(r'^(?:[123I]+\.? )?[A-Z][a-zæ]+\.? (\d+)\.?$', ls), re.match(r'^(<r>(?:[123] )?[A-Z][a-z]+) \d+[^<]*</r>$', en)
            return '%s %s</r>' % (q.group(1), m.group(1)) if m and q else None
    it = iter(a); return re.sub(r'\d+', lambda _: next(it), en)
def main():
    rite = '1909' if '1909' in sys.argv else '1954'; base = R + '/data/office' + ('1909' if rite == '1909' else ''); cp = base + '/common.json'
    C = json.load(open(cp, encoding='utf-8')) if rite == '1909' else {}; new = dict(C); n = 0; bad = {}
    for f in sorted(glob.glob(base + '/20??/*.json')):
        d = json.load(open(f, encoding='utf-8')); B = d.get('b') or {}; ch = False
        if rite == '1954' and not d.get('fin'): continue
        for rows in d['h'].values():
            for r in rows:
                if len(r) < 2 or not r[1] or r[0] == r[1]: continue
                A, E = (B.get(r[0]) or C.get(r[0], '')).split('\n'), (B.get(r[1]) or C.get(r[1], '')).split('\n')
                if len(A) != len(E): continue
                F = list(E)
                for i, (x, y) in enumerate(zip(A, E)):
                    if not re.match(r'^(?:⟦\w*⟧)?<[rh]>[^<]*</[rh]>$', x) or 'in preparation' in y or not (re.search(r'\d', x) and re.search(r'\d', y)): continue
                    z = numfix(x, y)
                    if z is None: bad[(x, y)] = f[-15:-5]
                    else: F[i] = z
                if F != E:
                    t = '\n'.join(F); j = hid('en' + t); r[1] = j; (new if rite == '1909' else B)[j] = t; ch = True; n += 1
        if ch:
            if rite == '1954':
                use = {x for rows in d['h'].values() for r in rows for x in r if x}; d['b'] = {k: v for k, v in B.items() if k in use}
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if rite == '1909':
        use = {'_fin'}
        for f in glob.glob(base + '/20??/*.json'):
            for rows in json.load(open(f, encoding='utf-8'))['h'].values(): use |= {x for r in rows for x in r if x}
        json.dump({k: v for k, v in new.items() if k in use}, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('ennum %s: %d cells corrected; not matched %d' % (rite, n, len(bad)))
    for (x, y), d in list(bad.items())[:30]: print('  ', d, x[:100], '##', y[:100])
if __name__ == '__main__': main()
