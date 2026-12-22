#!/usr/bin/env python3
"""Test V2: second Vespers (and the Hours) by the cues of the feast's own page: "Capitulum X., Hymnus Y. et V. Z. ut in j. Vesperis".  python3 checkV2.py BASE"""
import sys, re, collections, datetime; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from book import *; from place09 import key, na, pieces; from checkA import feast; from checkB import segs
HN = {'V2': 'Vespera', 'L': 'Laudes', 'T': 'Tertia', 'S': 'Sexta', 'N': 'Nona'}
CUE = [('hymn', re.compile(r'Hymnus ([A-ZÆŒ][^.,;]{4,60}?)[.,;]')), ('chapter', re.compile(r'Capitulum\.? ([A-ZÆŒ][^.,;0-9]{4,60}?)[.,;]')), ('versicle', re.compile(r'(?:℣|V|X|Y|F|Yv|W)\. ([A-ZÆŒ][^.,;*]{6,60}?)[.,;]')), ('antiphon', re.compile(r'A[ñn]a\.? ([A-ZÆŒ][^.;]{8,60}?)[.,;:]'))]
def run(base, a='2026-12-22', b='2027-12-31'):
    L = loader(base); S = collections.defaultdict(lambda: collections.defaultdict(list))
    for cur, hour, v, n, raw, t in segs():
        if hour in HN and cur: S[cur][hour].append((v, n, raw))
    out = []; ok = collections.Counter(); X = {d: L(d) for d in days(a, b)}
    for d in X:
        t, h = X[d]; ti = (t or ['-'])[0]
        if re.match('Dies infra|Fer|Dom|Octava', ti): continue
        zs, _ = feast(ti); nx = str(datetime.date.fromisoformat(d) + datetime.timedelta(1)); tp = '2027-03-28' <= d <= '2027-05-22'
        for z in zs:
            for hour, items in S.get(z, {}).items():
                H = HN[hour]
                P = [(k, key(x)) for m, k, x in pieces(h.get(H, [])) if not m]
                if hour == 'V2':
                    def orat(hh, HH):
                        for m, k, x in pieces(hh.get(HH, [])):
                            if not m and k == 'or' and len(key(x)) > 25: return key(x)[:60]
                    if nx in X and orat(h, 'Vespera') and orat(h, 'Vespera') == orat(X[nx][1], 'Laudes'): continue          # the evening belongs to the next day
                full = '|'.join(x for k, x in P)
                for v, n, raw in items:
                    if tp and v == 2 or not tp and v == 1 and z in ('F04-20', 'F04-29', 'F04-30', 'F05-05', 'F05-10'): continue
                    for name, rx in CUE:
                        for m in rx.finditer(raw):
                            c = m.group(1); k = key(c)[:16]
                            if len(k) < 7 or re.search(r'\bde Com|\but\b|prima|ultima|pag|ejusd|propri|supra|infra', c): continue
                            before = raw[max(0, m.start() - 90):m.start()]
                            if re.search(r'Memoria|Septuag|Si |Post |Tempore|evenerit|S\. [A-Z]', before + raw[m.end():m.end() + 30]): continue
                            if k in full: ok[name] += 1
                            else:
                                have = [x for kk, x in P if kk == {'hymn': 'hym', 'chapter': 'cap', 'versicle': 'V', 'antiphon': 'ant'}[name]][:2]
                                out.append((d, ti[:34], H, name, 'BOOK', c[:44], 'v%d pdf %d' % (v, n), 'SITE', [x[:24] for x in have]))
    return out, ok
if __name__ == '__main__':
    out, ok = run(sys.argv[1]); print(dict(ok), 'differ', len(out))
    for o in out: print(*o)
