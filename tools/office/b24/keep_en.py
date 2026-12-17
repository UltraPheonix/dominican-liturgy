#!/usr/bin/env python3
"""After a rebuild: keep the English the site already shows (the en24 thread fills it line by line in the day files).
    python3 tools/office/b24/keep_en.py [REF] DATE...        REF: a git ref (default origin/main)
Every line of the rebuilt day that is "English in preparation" takes the English of the same Latin line of that day in REF (the
Latin compared after the reader's slips are corrected, slips24.fix). Only the English column is written."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); ROOT = os.path.join(HERE, '..', '..', '..')
import assemble24 as A, slips24
key = lambda l: re.sub(r'\s+', ' ', l).strip()
def main(a):
    ref = 'origin/main'
    if a and not re.match(r'^\d{4}-', a[0]): ref = a.pop(0)
    n = 0
    for d in a:
        f = 'data/office/%s/%s.json' % (d[:4], d[5:])
        r = subprocess.run(['git', 'show', '%s:%s' % (ref, f)], cwd=ROOT, capture_output=True, text=True)
        if r.returncode: continue
        o = json.loads(r.stdout); p = os.path.join(ROOT, f); new = json.load(open(p, encoding='utf-8'))
        if o.get('src') != 'b24a': continue
        ix = {}
        for H, rows in o['h'].items():
            for x in rows:
                if len(x) < 2: continue
                la, en = o['b'].get(x[0], ''), o['b'].get(x[1], '')
                for t in {la, slips24.fix(la)[0], slips24.fix(slips24.rubrics(la)[0])[0]}:
                    L, E = t.split('\n'), en.split('\n')
                    if len(L) == len(E):
                        for l, e in zip(L, E):
                            if A.EN_PREP not in e and key(l) != key(e): ix.setdefault((H, key(l)), e); ix.setdefault(key(l), e)
        c = 0
        for H, rows in new['h'].items():
            for x in rows:
                if len(x) < 2: continue
                L, E = new['b'].get(x[0], '').split('\n'), new['b'].get(x[1], '').split('\n')
                if len(L) != len(E): continue
                for i, (l, e) in enumerate(zip(L, E)):
                    if A.EN_PREP in e or (key(l) == key(e) and re.search('[a-z]{3}', l)):
                        e2 = ix.get((H, key(l)), ix.get(key(l)))
                        if e2 is not None and e2 != e: E[i] = e2; c += 1
                new['b'][x[1]] = '\n'.join(E)
        if c: json.dump(new, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); n += c
    print('%d English lines kept from %s' % (n, ref))
if __name__ == '__main__': main(sys.argv[1:])
