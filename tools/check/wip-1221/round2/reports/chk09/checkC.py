#!/usr/bin/env python3
"""Test C: how many psalms, antiphons, versicles, lessons, responsories in each Nocturn; psalms at the other Hours (§ X n. 2-4, § XVI n. 1; Psalter)   python3 checkC.py BASE"""
import sys, re, collections; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from vesp09 import cls; import datetime
from place09 import key
def run(base, a='2026-12-22', b='2027-12-31'):
    L = loader(base); G = collections.defaultdict(list)
    for d in days(a, b):
        t, h = L(d); dd = datetime.date.fromisoformat(d); k = cls((t or ['-'])[0], dd)[0]; tp = '2027-03-28' <= d <= '2027-05-22'
        noc = 0; ps = collections.Counter(); an = collections.Counter(); ve = collections.Counter(); le = collections.Counter(); re_ = collections.Counter(); inl = False
        for p in h['Matutinum']:
            m = re.search(r'<h>In (I+) Nocturno</h>', p)
            if m: noc = len(m.group(1)); inl = False
            elif re.search(r'<h>In (unico )?Nocturno|<h>In uno', p): noc = 1; inl = False
            if '<h>Lectio' in p: le[noc] += 1; inl = True
            elif '<h>Respons' in p: re_[noc] += 1
            elif noc and not inl or (noc and re.search(r'<r>Psalmus', p)):
                ps[noc] += len(re.findall(r'<r>Psalmus \d+', p)); A = [key(x) for x in re.findall(r'<r>Ant\.</r>\s*(.*)', p)]; an[noc] += len(set(A))
                ve[noc] += len([1 for x in re.findall(r'<r>℣\.</r>\s*(.*)', p) if 'Et ne nos' not in x and 'Glória P' not in x])
        lau = [x for p in h['Laudes'] for x in re.findall(r'<r>(Psalmus \d+|Canticum trium)', p)]
        sig = (k, 'TP' if tp else '', 'ps %s' % [ps[i] for i in (1, 2, 3) if ps[i]], 'ant %s' % [an[i] for i in (1, 2, 3) if an[i]], 'V %s' % [ve[i] for i in (1, 2, 3) if ve[i]], 'L %s' % [le[i] for i in sorted(le)], 'R %s' % [re_[i] for i in sorted(re_)], 'Laud %d' % len(lau))
        G[sig].append(d[5:])
    return G
if __name__ == '__main__':
    for s, v in sorted(run(sys.argv[1]).items(), key=lambda x: (x[0][0], -len(x[1]))): print(len(v), *s, v[:9])
