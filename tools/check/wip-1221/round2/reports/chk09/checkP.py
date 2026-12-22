#!/usr/bin/env python3
"""Test P: every psalm printed (number or first words) inside Matins, Lauds, the Hours or II Vespers of a feast's own pages must be said on the day in that Hour.  python3 checkP.py BASE"""
import sys, re, collections, json; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from checkB import segs, HR; from place09 import key, na; from checkA import feast; from book import *
# first words of the psalms, from the Psalter of the book itself (site's psalter files give number -> text)
import glob
INC = {}
def incipits(base):
    for f in glob.glob(base + '/psalter/*.json'):
        J = json.load(open(f))
        for k, v in (J.items() if isinstance(J, dict) else enumerate(J)):
            m = re.match(r'(?:\d+\.)?L(\d+)$', str(k)); 
            if m and int(m.group(1)) <= 150:
                t = v if isinstance(v, str) else ' '.join(map(str, v)); t = re.sub(r'<[^>]*>|\d+[:.]?\d*', ' ', t); INC[int(m.group(1))] = key(t)[:60]
    return INC
def run(base, a='2026-11-01', b='2027-12-31'):
    L = loader(base); incipits(base); S = collections.defaultdict(list)
    for v, x, y in ((1, 771, 1311), (2, 478, 1116), (1, 1563, 1577)):
        cur = None; hour = None
        for n, Lb in pages(v, x, y):
            for z in Lb:
                if z.get('category') in ('Page-header', 'Page-footer', 'Picture'): continue
                raw = re.sub(r'-\n', '', z.get('text') or '').replace('\n', ' '); u = re.sub(r'^[#\s*]+', '', na(raw)).strip()
                m = re.match(r'(?:EADEM )?DIE ([IVXLCJivxlcj]+)\.?(?: VEL [IVX]+\.)?(?: \(ANNO[^)]*\))? *([A-Z]{3,10})', u)
                if m and (MO.get(m.group(2)[:4]) or m.group(2)[:2] == 'MA'):
                    cur = 'F%02d-%02d' % (MO.get(m.group(2)[:4], 5), rom(m.group(1))); hour = 'V1'
                    if 'OCTAVA' in u[:70]: cur = None
                    continue
                if cur is None: continue
                if len(u) < 70 and (u.isupper() or z['category'] != 'Text'):
                    for rx, h in HR:
                        if re.search(rx, u.upper()): hour = h; break
                for q in re.finditer(r'Psalmus (\d{1,3})\b', raw): S[cur].append((hour, v, n, int(q.group(1)), 'number'))
                for q in re.finditer(r'Psalmus ([A-ZÆ][^.*]{6,60})', raw):
                    k = key(q.group(1))[:24]
                    c = [p for p, t in INC.items() if len(k) >= 8 and t.startswith(k)]
                    if len(c) == 1: S[cur].append((hour, v, n, c[0], q.group(1)[:30]))
    HN = {'M': 'Matutinum', 'L': 'Laudes', 'P': 'Prima', 'T': 'Tertia', 'S': 'Sexta', 'N': 'Nona', 'V2': 'Vespera', 'C': 'Completorium'}
    out = []; ok = 0
    for d in days(a, b):
        t, h = L(d); ti = t[0] if t else ''; tp = '2027-03-28' <= d <= '2027-05-22'
        if re.match('Dies infra|Fer|Dom|Octava', ti) or tp: continue
        zs, _ = feast(ti)
        for z in zs:
            for hour, v, n, p, how in S.get(z, ()):
                if hour not in HN: continue
                have = {int(x) for r in h[HN[hour]] for x in re.findall(r'<r>Psalmus (\d+)', r)}
                if p in have: ok += 1
                else: out.append((d, ti[:44], hour, 'v%d %d' % (v, n), 'Ps %d' % p, how, sorted(have)))
    return out, ok
if __name__ == '__main__':
    out, ok = run(sys.argv[1]); print('psalms found', ok, 'not said', len(out), 'incipits', len(INC))
    for o in out: print(*o)
