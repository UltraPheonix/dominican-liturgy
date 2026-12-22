#!/usr/bin/env python3
"""whose Vespers? (§ XXV; § XIII n. 5; § XIV n. 1; § XV n. 1; § XXII n. 10)   python3 vesp09.py BASE"""
import sys, re, datetime, collections; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from place09 import key, na, pieces; from cal09 import easter, is_ap, is_ord, F, TD, DU, SI, L3, load as calload, sun_on_or_after
T = datetime.timedelta
N4 = 'Epiph|Ascensione|Trinitatis ~|Festo SS. Trin|Corporis Christi ~ T|Conceptio immac|Purificatio B|Annuntiatio B|Assumptio B|Rosarii|^S. Thomae Aquin|^S. Joseph|^S. P. N. Dominici Conf|^Festivitas Omnium Sanctorum ~|Nativitate Domini|Circumcisione|Pascha|Pentecostes ~'
BVM = 'B. Mariae|Domus Lauretanae|Compassio'
def cls(t, d):
    """(kind, precedence) of an Office from the site's title; precedence only among Totum Duplex"""
    r = t.split('~')[-1].strip(); n = na(t); w = d.weekday() == 6
    if re.match('In Festo Corp|In Festo SS|In Ascens|In Epiph|In Nativ|In Circ', n): return 'TD', 6
    if re.search(r'Octava', n) and re.match('In Octava|Octava', n) and 'Totum' not in r:
        if re.search('Corporis|Solemnissim', n): return 'OX', 6
        if re.search('Solemn', n): return 'OS', 2.5
        if re.search('Epiph', n): return 'O1', 1
        return ('O3', 0) if re.search('Tres|Novem', r) else ('O1', 1)
    if r.lower().startswith('totum') or re.search('Totum', r):
        f = F(t.split(' ~')[0], TD)
        if re.search(N4, n) and not re.match('Transl|Commem', n): return 'TD', 6
        if re.search(BVM, n) and not re.search('Annae|Joseph|Joachim', n): return 'TD', (3.5 if re.search('Auxilium|Cordis|Carmelo|Mercede', n) else 5)
        if is_ap(f): return 'TD', 4.5
        if is_ord(f) and not re.match('B\\. ', n): return 'TD', 4
        return 'TD', 3
    if r.startswith('Duplex'): return 'D', 2
    if r.startswith('Simplex'): return 'S', 1
    if r.startswith('Solemn'): return 'OS', 2.5
    if r.startswith('Tres'): return 'L3', 0
    if w or re.match('Dominica', n): return 'DOM', 1.5
    if re.match('Dies infra|Die infra|Prima die|Secunda|Tertia die|Quarta die', n): return 'IO', 0
    return 'F', 0
def run(base, a='2026-12-22', b='2027-12-30'):
    L = loader(base); X = {}
    for d in days('2026-12-20', '2027-12-31'):
        t, h = L(d); dd = datetime.date.fromisoformat(d); X[dd] = ((t or ['-'])[0], h)
    K = {d: cls(X[d][0], d) for d in X}
    E = easter(2027); W = lambda n: E + T(n)
    def solemn(d):    # within a solemn octave
        return any('Memoria de Octava' in p and re.search(r'Octava (Ascens|SS\. Trin|Annunt|Assumpt|SS\. Ros|Concept|S\. Joseph|SS\. Petri|S\. P\. N\. D|S\. P\. N\. F|Omn|Ómn|S\. Aug|S\. Thom|S\. Cath)', p) for p in X[d][1].get('Laudes', []))
    def td_first(d):
        """does the Totum Duplex of d have its first Vespers? (n. 3-5)"""
        p = K[d - T(1)] if d - T(1) in K else ('F', 0); me = K[d]
        if p[0] == 'TD':
            if me[1] >= 4 and me[1] > p[1] or me[1] >= 4 and p[1] < 4: return True
            if me[1] == p[1] >= 4: q = K.get(d + T(1), ('F', 0)); return q[0] == 'TD' and q[1] > me[1]      # n. 6: S. Peter Martyr, S. Catherine, SS. Philip and James: first Vespers for each of the two
            if p[1] > me[1]: return False
            # ordinary after ordinary: first Vespers only if a greater one follows the chain
            e = d
            while K.get(e + T(1), ('F', 0))[0] == 'TD' and K[e + T(1)][1] < 4: e += T(1)
            return K.get(e + T(1), ('F', 0))[0] == 'TD' and K[e + T(1)][1] >= 4
        return True
    out = []; ok = collections.Counter()
    def D_imp_first(d):   # is the first Vespers of the Duplex d impeded?
        k = K.get(d - T(1), ('F', 0)); return k[0] in ('TD', 'OX', 'OS')
    def D_imp_second(d): k = K.get(d + T(1), ('F', 0)); return k[0] in ('TD',)
    for d in sorted(X):
        if not (a <= str(d) <= b) or d + T(1) not in X: continue
        A, B = K[d], K[d + T(1)]; ka, kb = A[0], B[0]; e = None; why = ''
        if ka == 'TD' and kb == 'TD': e = 'B' if td_first(d + T(1)) else 'A'; why = 'n. 3-8'
        elif ka == 'TD': e = 'A'; why = 'n. 2'
        elif kb == 'TD': e = 'B'; why = 'n. 2'
        elif ka == 'OX': e = 'A'; why = 'n. 9'
        elif kb == 'OX': e = 'B'
        elif ka == 'OS': e = 'A'; why = '§ XXII n. 10: after the octave day only a Memoria'
        elif kb == 'OS': e = 'B'; why = '§ XXII n. 10: the octave day from the Chapter'
        elif ka == 'D' and kb == 'D':
            f1, s2 = D_imp_first(d), D_imp_second(d + T(1)); chain = K.get(d - T(1), ('F', 0))[0] in ('D', 'DOM') or K.get(d + T(2), ('F', 0))[0] == 'D'      # n. 10, 12
            if d.weekday() == 5: e = 'A'; why = 'n. 12 Saturday'
            elif chain and not s2: e = 'A'; why = 'n. 10, three or more'
            elif s2: e = 'B'; why = 'n. 10, last of the row'
            elif not f1: e = 'B'; why = 'n. 10 from the Chapter'
            else: e = 'A'; why = 'n. 10'
        elif ka == 'D' and kb == 'DOM': e = 'A'; why = 'n. 12'
        elif ka == 'DOM' and kb == 'D': e = 'B'; why = 'n. 12 from the Chapter'
        elif ka == 'D': e = 'A'; why = 'n. 10'
        elif kb == 'D': e = 'B'; why = 'n. 13'
        elif kb == 'DOM': e = 'A' if ka in ('S', 'O1') and D_imp_first(d) else 'B'; why = 'n. 15'
        elif ka == 'DOM': e = 'A' if kb != 'S' else 'A'; why = 'n. 15'
        else: continue
        # the site: whose prayer?
        def orat(h, H):
            for m, k, x in pieces(h.get(H, [])):
                if not m and k == 'or' and len(key(x)) > 25: return key(x)[:60]
        v = orat(X[d][1], 'Vespera'); pa = orat(X[d][1], 'Laudes'); pb = orat(X[d + T(1)][1], 'Laudes')
        got = '?' if v is None else 'A' if v == pa and v != pb else 'B' if v == pb and v != pa else 'AB' if v == pa == pb else '?'
        if got in ('AB',): ok['same prayer'] += 1; continue
        if got == e: ok['ok'] += 1
        else: ok['differs'] += 1; out.append((d, d.strftime('%a'), X[d][0][:40], K[d], X[d + T(1)][0][:40], K[d + T(1)], 'due', e, why, 'site', got))
    return out, ok
if __name__ == '__main__':
    out, ok = run(sys.argv[1]); print(dict(ok))
    for o in out: print(*o)
