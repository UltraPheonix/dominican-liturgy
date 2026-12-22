#!/usr/bin/env python3
"""which Memoriae, and in what order: § XII, XIII, XIX-XXIII, XXXII, XXXIII, and Lauds/Vespers of each day.   python3 mem09.py BASE [FROM TO]
The Office of each day is taken from the site's title, the rest from the book."""
import sys, re, datetime, collections; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from place09 import key, na; from checkA import feast; from vesp09 import cls; import vesp09
from cal09 import easter, sun_on_or_after, load as calload, RK
D = datetime.date; T = datetime.timedelta
SOLN = {'F12-08': 'Concept', 'F03-25': 'Annunt', 'F08-15': 'Assumpt', 'F10-01': 'Rosar', 'F03-19': 'Joseph', 'F06-29': 'Petri et Pauli', 'F08-04': 'Dominici', 'F11-01': 'Omn', 'F08-28': 'Augustini', 'F03-07': 'Thomae', 'F10-04': 'Francisci', 'F04-30': 'Catharinae Sen'}
SIMN = {'F09-08': 'Nativitatis B', 'F07-02': 'Visitat', 'F06-24': 'Baptist', 'F08-10': 'Laurent', 'F11-11': 'Martini', 'F09-29': 'Michael', 'F07-22': 'Magdal', 'F11-25': 'Catharinae Virg. et Mart', 'F04-29': 'Petri Mart', 'F07-09': 'Joannis', 'F05-05': 'Pii', 'F05-10': 'Antonini', 'F04-05': 'Vincentii', 'F08-16': 'Hyacinthi',
        'F01-23': 'Raymundi', 'F10-10': 'Ludovici', 'F02-13': 'Ricciis', 'F04-20': 'Agnetis', 'F08-30': 'Rosae'}
MEMN = {'F11-30': 'Andreae', 'F01-22': 'Vincentii'}
def tok(h):
    """token of a heading"""
    n = na(h)
    if re.search(r'Domini(cae|ca)\b', n) and not re.search('Patris|P\. N|Beati|S\. P', n): return 'DOM'
    if re.search(r'[Ff]eriae?\b|Advent|Quadrag|Rogat', n) and 'Octav' not in n: return 'FER'
    if 'Cruce' in n: return 'CRUX'
    m = re.search(r'Octav\w*\s*(diei|die)?\s*(.*)', n)
    if m:
        x = m.group(2)
        for z, k in (('ASC', 'Ascens'), ('TRI', 'Trinit'), ('CC', 'Corpor'), ('NAT', 'Nativitatis D|Nativitate D'), ('EPI', 'Epiph'), ('STE', 'Steph'), ('JOE', 'Joannis Ap|Joannis Ev'), ('INN', 'Innoc')):
            if re.search(k, x): return 'O:' + z
        for A in (SOLN, SIMN, MEMN):
            for z, k in A.items():
                if re.search(k, x) and not (k == 'Catharinae Sen' and 'Mart' in x) and not (z == 'F01-22' and re.search('Ferr|O\. ?P', x)) and not (z == 'F04-05' and 'Mart' in x): return 'O:' + z
        return 'O:' + x[:20]
    z, t = feast(re.sub(r'^(Ad )?Memori(a|am)\s*(de)?\s*|^Et fiat Memoria\s*(de)?', '', h))
    if z: return z[0]
    if re.search(r'B(eata|eatae|eatæ|\.) (M|V)', n) or 'Mariae V' in n: return 'BMV'
    return '?' + h[:30]
def heads_(rows): return [re.sub(r'<[^>]*>', '', m) for p in rows for m in re.findall(r'<h>(Memoria.*?|Ad Memoria.*?|Et fiat Memoria.*?)</h>', p)]
def run(base, a, b):
    L = loader(base); X = {}
    for d in days('2026-12-01', '2027-12-31'): t, h = L(d); X[D.fromisoformat(d)] = ((t or ['-'])[0], h)
    K = {d: cls(X[d][0], d) for d in X}; Z = {d: (feast(X[d][0])[0] or ['']) [0] for d in X}
    C = calload('--old' not in sys.argv); out = []; ok = 0
    octs = []                                                     # (zone, first day, kind)
    for d in sorted(X):
        if K[d][0] in ('TD',) and Z[d] and not re.match('Octava|Dies', X[d][0]):
            if Z[d] in SOLN and not re.match('Transl|Commem|Conv', X[d][0]): octs.append((Z[d], d, 'sol'))
            elif Z[d] in SIMN and not re.match('Transl|Commem', X[d][0]): octs.append((Z[d], d, 'sim'))
            elif Z[d] in MEMN: octs.append((Z[d], d, 'mem'))
    E = easter(2027); W = lambda n: E + T(n); octs += [('ASC', W(39), 'sol'), ('TRI', W(56), 'sol')]
    adv = {y: sun_on_or_after(D(y, 11, 27)) for y in (2026, 2027)}
    def season(d): return 'adv' if adv[d.year] <= d < D(d.year, 12, 24) else 'lent' if W(-46) <= d < W(-3) else 'rog' if W(36) <= d <= W(38) else ''
    def inoct(d):
        """octaves running on d: (token, kind, last day?)"""
        r = []
        for z, f, k in octs:
            n = (d - f).days
            if 0 < n <= 7:
                if k == 'sol' and f < W(-7) <= d: continue                    # § XXII n. 5
                if W(-7) <= d <= W(7) or W(48) <= d <= W(55): continue
                if W(60) <= d <= W(67) and z not in ('F06-24', 'F06-29', 'TRI'): continue
                r.append((('O:' + z), k, n == 7))
        return r
    import collections as c
    for d in sorted(X):
        if not a <= str(d) <= b or D(2026, 12, 24) <= d <= D(2027, 1, 13) or d >= D(2027, 12, 24) or W(-7) <= d <= W(7): continue
        k = d.strftime('%m-%d'); kd, _ = K[d]; big = kd in ('TD', 'D'); wd = d.weekday()
        assum = Z[d] in ('F08-15',) and kd == 'TD'; asc = d == W(39)
        # ---- Lauds
        need = c.OrderedDict()
        fx = [(t, r) for t, r in C.get(k, []) if r == 'Memoria' and not t.startswith('Octava')]
        l3 = [(t, r) for t, r in C.get(k, []) if r == 'Tres Lectiones' and Z[d] != 'F' + k]
        blockL3 = W(39) <= d <= W(46) or W(49) <= d <= W(68)                   # § XIII n. 7-8, § XXII n. 3
        sx = [(t, r) for t, r in C.get(k, []) if r == 'Simplex' and not t.startswith('Octava') and feast(t)[0] and feast(t)[0][0] != Z[d] and feast(t)[0][0] not in {Z[d + T(i)] for i in range(-1, 16) if d + T(i) in Z}]
        for t, r in l3 + fx:
            if not blockL3: need[feast(t)[0][0] if feast(t)[0] else '?' + t] = 'L3'
        for t, r in sx: need[feast(t)[0][0]] = 'S'
        if wd == 6 and kd != 'DOM' and not (W(39) <= d <= W(39)) and d != W(49) and d != W(56) and not (kd == 'IO' and 'Octava' in X[d][0] and False): need['DOM'] = 'DOM'
        if season(d) and kd not in ('F', 'DOM') and wd != 6: need['FER'] = 'FER'
        for z, kk, last in inoct(d):
            if z == 'O:' + Z[d] or z[2:] in ('ASC', 'TRI') and re.search('Ascens|Trinit', X[d][0]) and kd in ('IO', 'OS'): continue
            if kk == 'mem' and not last and (big or any(q == 'sol' for _, q, _ in inoct(d)) or kd in ('OS',)): continue   # § XIX n. 2
            if kk in ('sim', 'mem') and (assum or asc): continue
            need[z] = kk + ('!' if last else '')
        if kd == 'DOM' and not any(z in ('O:F09-08', 'O:F07-02') for z, _, _ in inoct(d)): need['BMV'] = 'BMV'
        if D(2027, 4, 4) <= d < W(38) and kd in ('F', 'IO', 'S', 'O1', 'DOM', 'L3'): need['CRUX'] = 'CRUX'
        got = [tok(h) for h in heads_(X[d][1].get('Laudes', []))]
        G = [g for g in got]; miss = [n for n in need if n not in G]; sup = [g for g in G if g not in need]; dup = [g for g, n in c.Counter(G).items() if n > 1]
        if miss or sup or dup: out.append((str(d), 'L', X[d][0][:34], 'missing', miss, 'superfluous', sup, 'twice', dup, 'site', got))
        else: ok += 1
        # order, § XXXIII
        def rank(g):
            q = need.get(g, '')
            if g == 'CRUX': return 8
            if g == 'BMV': return 9
            if q == 'S': return 3
            if q.startswith('sol'): return 1
            if q == 'DOM': return 2
            if q == 'sim!': return 2.5
            if q.startswith('sim'): return 4
            if q == 'FER': return 5
            if q == 'L3': return 6.5 if g in need else 7
            if q == 'mem!': return 6
            if q == 'mem': return 7.5
            return None
        r = [rank(g) for g in got if rank(g) is not None]
        if r != sorted(r): out.append((str(d), 'L', X[d][0][:34], 'ORDER', got, r))
    return out, ok
if __name__ == '__main__':
    A = [x for x in sys.argv[2:] if x[0] == '2']; a, b = A if len(A) == 2 else ('2026-12-22', '2027-12-23')
    out, ok = run(sys.argv[1], a, b); print('Lauds without fault', ok, 'faults', len(out))
    for o in out: print(*o)
