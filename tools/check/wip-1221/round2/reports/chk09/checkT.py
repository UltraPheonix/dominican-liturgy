#!/usr/bin/env python3
"""Test T: for each day whose Office is of the Season: every piece printed under that Sunday or feria must be in the day (or in Vespers of the eve).  python3 checkT.py BASE"""
import sys, re, collections, datetime; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from book import *; from place09 import key; from season09 import info; from checkB import RUB, bits, HR
FN = [('DOMINICA', 0), (r'FERIA (SECUNDA|IJ?I?\b|II\b)', 1), (r'FERIA (TERTIA|IIJ|III)', 2), (r'FERIA (QUARTA|IV)', 3), (r'FERIA (QUINTA|V\b)', 4), (r'FERIA (SEXTA|VJ|VI\b)', 5), (r'SABBATO', 6)]
def wd(u):
    for rx, n in ((r'FERIA (TERTIA|III|IIJ)\b', 2), (r'FERIA (SECUNDA|II|IJ)\b', 1), (r'FERIA (QUARTA|IV)\b', 3), (r'FERIA (SEXTA|VI|VJ)\b', 5), (r'FERIA (QUINTA|V)\b', 4), (r'^(IN )?SABBATO', 6), (r'^(IN )?DOMINICA', 0)):
        if re.search(rx, u): return n
def blocks():
    out = []
    for v, a, b in ((1, 248, 666), (2, 244, 448)):
        w = 0; hour = None; hd = ''
        for n, L in pages(v, a, b):
            h = ' '.join(na(x.get('text') or '').replace('\n', ' ') for x in L if x.get('category') == 'Page-header'); h = re.sub(r'\s+', ' ', re.sub(r'[^A-Z ]', '', h.replace('Ae', 'AE').replace('ae', 'AE').upper())); h = re.sub(r'HEBDOM\w*|HEED|HERD|HEEDOM\w*|HERDOM\w*|HEBD', 'HEBD', h).strip(); hd = h or hd
            for x in L:
                if x.get('category') in ('Page-header', 'Page-footer', 'Picture', 'Caption'): continue
                raw = re.sub(r'-\n', '', x.get('text') or '').replace('\n', ' '); u = re.sub(r'^[#\s*]+', '', na(raw)).strip()
                if len(u) < 90 and (u.isupper() or x['category'] != 'Text'):
                    q = wd(u.upper()); 
                    if q is not None and not re.search('AD |ANTE|POST NOCT', u.upper()[:6]): w = q; hour = None
                    for rx, H in HR:
                        if re.search(rx, u.upper()): hour = H; break
                    continue
                out.append((v, n, hd, w, hour, raw))
    return out
def run(base, a='2026-12-20', b='2027-12-31'):
    L = loader(base); BL = blocks(); res = []; ok = 0; nd = 0
    PR = L(str(datetime.date.fromisoformat(a) - datetime.timedelta(1)))
    for d in days(a, b):
        t, h = L(d); pv, PR = PR, (t, h); ti = t[0] if t else ''
        if not re.match(r'Dom|Fer|In Vig|Sabb|In Oct|In Nat|In Circ|In Epi|In Asc|In Fest|In die|Prima die|Secunda die|Tertia die|Quarta die|Quinta die|Die inf|Dies infra Octavam (Asc|Pent)', ti): continue
        nd += 1
        dd = datetime.date.fromisoformat(d); rx, nm = info(dd); w = (dd.weekday() + 1) % 7
        full = ''.join(key(p) for rows in h.values() for p in rows) + ''.join(key(p) for p in pv[1]['Vespera'] + pv[1]['Completorium'])
        for v, n, hd, bw, hour, raw in BL:
            if bw != w or not re.search(rx, hd): continue
            for q in bits(raw, na(raw)):
                if RUB.search(na(q)) or RUB.search(na(raw)) and len(q) < 60 or ('*' in raw and not re.match(r'\s*(R|Rv|Invit|V)\b\.?', na(raw))) or re.match(r'\s*(Sermo|Hom|Ex |De Ep|L[eé]ctio|\(|T\.|¶|T )', q): continue
                k = key(q)
                if any(x and x in full for x in (k[:18], k[4:22], k[9:27], k[len(k) // 2:len(k) // 2 + 18])): ok += 1
                else: res.append((d, ti[:40], hour, 'v%d %d' % (v, n), q[:64]))
    return res, ok, nd
if __name__ == '__main__':
    res, ok, nd = run(sys.argv[1]); print('days', nd, 'pieces found', ok, 'absent', len(res)); g = collections.OrderedDict()
    for r in res: g.setdefault(r[:2], []).append(r[2:])
    for k, v in g.items(): print(*k, len(v), v[:int(sys.argv[2]) if len(sys.argv) > 2 else 3])
