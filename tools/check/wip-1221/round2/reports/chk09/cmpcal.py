#!/usr/bin/env python3
"""my calendar against the site's titles.  python3 cmpcal.py BASE [--old]"""
import sys, re, datetime; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from cal09 import *; from place09 import key, na
new = '--old' not in sys.argv; L = loader(sys.argv[1])
SE = {datetime.date.fromisoformat(x) for a in sys.argv if a.startswith('--seats=') for x in a[8:].split(',')}
Y = {y: Year(y, new=new, seats17=SE) for y in (2026, 2027)}
if __name__ == '__main__':
    n = 0
    for d in days('2026-11-01', '2027-12-31'):
        dd = datetime.date.fromisoformat(d); o = Y[dd.year].off.get(dd); t = (L(d)[0] or ['-'])[0]
        a = re.sub(r'\(translatum\)|~.*', '', t).strip()
        if o is None:
            if re.search(r'Duplex|Simplex', t) and not re.match(r'(In )?Oct|Dom|Fer|Dies|In ', t): print(d, dd.strftime('%a'), 'SITE', a[:44], '| BOOK: no feast', Y[dd.year].day[dd]['soct'] or Y[dd.year].day[dd]['sol'] or ''); n += 1
        else:
            A, B = key(a), key(o.t)
            W = [w for w in re.findall(r'[a-z]+', na(o.t).lower()) if len(w) > 5]
            if A[:12] != B[:12] and sum(w[:6] in na(a).lower() for w in W) < max(1, len(W) * .5): print(d, dd.strftime('%a'), 'SITE', a[:44], '| BOOK', o.t[:44], '' if o.d == dd else '<- %s' % o.d.strftime('%m-%d')); n += 1
    print('differences', n, '| still waiting on 31 Dec:', {y: [f.t for f in Y[y].left] for y in Y})
