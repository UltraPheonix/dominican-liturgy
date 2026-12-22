#!/usr/bin/env python3
"""Test N: the antiphons, psalms and versicles of the three Nocturns, as printed on the feast's own pages, against the site.   python3 checkN.py BASE"""
import sys, re, collections; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from book import *; from place09 import key, na; from checkA import feast; import checkB
def printed():
    """zone -> {nocturn: [(antiphon, page)]}"""
    O = collections.defaultdict(lambda: collections.defaultdict(list))
    MOV = [(1, 667, 678, 'Olivet'), (1, 678, 692, 'Passio'), (1, 692, 700, 'TrCath'), (1, 700, 711, 'Lancea'), (1, 711, 723, 'Sindon'), (1, 723, 734, 'Vulnera'), (1, 734, 748, 'Sanguis'), (1, 748, 763, 'Compassio'), (2, 457, 470, 'Cor'), (2, 470, 477, 'CorBMV'), (1, 356, 367, 'Inventio'), (2, 906, 922, 'F10-01'), (2, 848, 855, 'F09-09')]
    for v, a, b, zz in [(1, 771, 1311, None), (2, 478, 1116, None), (1, 1563, 1577, None)] + MOV:
        cur = (v, zz) if zz else None; noc = 0; mat = False
        for n, L in pages(v, a, b):
            for x in L:
                if x.get('category') in ('Page-header', 'Page-footer', 'Picture', 'Caption'): continue
                raw = re.sub(r'-\n', '', x.get('text') or '').replace('\n', ' '); u = re.sub(r'^[#\s*]+', '', na(raw)).strip()
                m = re.match(r'(?:EADEM )?DIE ([IVXLCJivxlcj]+)\.?(?: VEL [IVX]+\.)?(?: \(ANNO[^)]*\))? *([A-Z]{3,10})', u)
                if not zz and m and (MO.get(m.group(2)[:4]) or m.group(2)[:2] == 'MA'):
                    cur = (v, 'F%02d-%02d' % (MO.get(m.group(2)[:4], 5), rom(m.group(1)))); mat = False; noc = 0
                    if re.search('OCTAVA', u[:70]): cur = (v, cur[1] + 'o')
                    continue
                if re.match(r'IN (OCTAVA|FESTO)|PER OCTAVAM|FERIA|DOMINICA', u) and len(u) < 100 and u.isupper(): noc = 0; mat = False
                if re.search(r'AD MATUTINUM', u) and len(u) < 60: mat = True; noc = 1; continue
                m = re.match(r'IN (III|II|I|IIJ|IJ|J|PRIMO|SECUNDO|TERTIO|I J)\.? NOCTURNO', u)
                if m: noc = {'III': 3, 'IIJ': 3, 'TERTIO': 3, 'II': 2, 'IJ': 2, 'SECUNDO': 2}.get(m.group(1), 1); mat = True; continue
                if re.match(r'AD LAUDES|AD PRIMAM|LAUDES', u): mat = False; noc = 0
                if mat and noc and cur:
                    for q in re.findall(r'A[ñn]a\.?\s+(.{14,160}?)(?=A[ñn]a\.|Psalm|[VRXY]\. |$)', raw):
                        if re.search(r'pag\.|ut in|dicatur|dicantur|Benedictus', q): continue
                        O[cur][noc].append((q.strip(), n))
    return O
def site(rows):
    out = collections.defaultdict(list); noc = 0
    for p in rows:
        m = re.search(r'<h>In (I+) Nocturno</h>', p)
        if m: noc = len(m.group(1))
        if '<h>In unico' in p or 'Nocturno</h>' in p and not m: noc = 1
        if '<h>Lectio' in p or '<h>Respons' in p or not noc or '<h>Invit' in p: continue
        for l in p.split('\n'):
            m = re.match(r'(?:⟦\w+⟧)?<r>Ant\.</r>\s*(.*)', l)
            if m and (not out[noc] or key(out[noc][-1]) != key(m.group(1))): out[noc].append(m.group(1))
    return out
def run(base, a='2026-11-01', b='2027-12-31'):
    L = loader(base); P = printed(); res = []; ok = 0
    for d in days(a, b):
        t, h = L(d); ti = t[0] if t else ''; tp = '2027-03-28' <= d <= '2027-05-22'
        if re.match('Dies infra|Fer|Dom', ti): continue
        zs, tt = feast(ti); S = site(h['Matutinum'])
        for z in zs:
            for v in (1, 2):
                q = P.get((v, z))
                if not q: continue
                allk = ''.join(key(x) + '|' for n in S for x in S[n])
                for n in q:
                    for x, pg in q[n]:
                        k = key(x); hit = any(k[i:i + 16] in allk for i in (0, 5, 12) if len(k[i:i + 16]) > 10)
                        if hit: ok += 1
                        elif not tp: res.append((d, ti[:44], 'v%d' % v, pg, n, x[:60], [y[:28] for y in S.get(n, [])]))
    return res, ok
if __name__ == '__main__':
    res, ok = run(sys.argv[1]); g = collections.OrderedDict()
    for r in res: g.setdefault((r[0], r[1], r[2], r[3], r[4]), []).append(r)
    print('printed antiphons found', ok, 'missing', len(res))
    for k, v in g.items(): print(*k, '|', ' / '.join(x[5][:34] for x in v), '| SITE:', ' / '.join(v[0][6])[:92])
