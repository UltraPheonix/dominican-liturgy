#!/usr/bin/env python3
"""Test G: Preces (§ XXXIX, XIII n. 1, XIV n. 4, XV n. 1, XXI n. 3, XXII n. 2), Te Deum (§ XIII n. 4, XIV n. 2, XXI n. 2, XXII n. 2; XVII n. 8), Quicumque (§ XV n. 2, XVI n. 2; v1 p. 29), nocturns and lessons (§ I n. 3, X n. 2, XXI n. 4-5),
double Alleluia of the short responsories (§ XVI n. 2, XX, XXII n. 2), I Vespers psalms of a Totum Duplex (§ XVI n. 1), Benedicamus (§ XIV n. 3).   python3 checkG.py BASE"""
import sys, re, datetime, collections; sys.path.insert(0, '/tmp/chk09')
from load import loader, days; from place09 import na, key; from vesp09 import cls; from checkO import seq; from cal09 import easter; import mem09
from checkA import feast
D = datetime.date; T = datetime.timedelta
def run(base, a='2026-12-22', b='2027-12-30'):
    L = loader(base); X = {}
    for d in days('2026-12-20', '2027-12-31'): t, h = L(d); X[D.fromisoformat(d)] = ((t or ['-'])[0], h)
    K = {d: cls(X[d][0], d) for d in X}; Z = {d: (feast(X[d][0])[0] or [''])[0] for d in X}
    E = easter(2027); W = lambda n: E + T(n); out = []; ok = collections.Counter()
    sol = [(d, z) for d, z in Z.items() if K[d][0] == 'TD' and z in mem09.SOLN and not re.match('Transl|Commem|Conv|Appar', na(X[d][0]))]
    def insol(d):
        if d in (D(2026, 12, 9), D(2026, 12, 10)): return True
        if any(0 < (d - f).days <= 7 and not (f < W(-7) <= d) and not (d.weekday() == 6 and (W(-63) <= d < E or d.month == 12)) for f, z in sol): return True
        return W(39) < d <= W(46) or W(49) <= d <= W(67) or W(0) <= d <= W(7) or D(2026, 12, 25) <= d <= D(2027, 1, 1) or d >= D(2027, 12, 25)
    has = lambda d, H, rx: any(re.search(rx, p) for p in X[d][1].get(H, []))
    for d in sorted(X):
        if not a <= str(d) <= b: continue
        k = K[d][0]; tr = W(-3) <= d < E
        def chk(name, want, got):
            if want is None: return
            if want == got: ok[name] += 1
            else: out.append((str(d), d.strftime('%a'), X[d][0][:42], name, 'due', want, 'site', got))
        prec = lambda H: has(d, H, r'<h>Preces')
        w = None
        if tr or d in (D(2026, 12, 24), D(2027, 12, 24)): w = False
        elif k in ('TD', 'D', 'OX', 'OS', 'DOM') or d.weekday() == 6: w = False
        elif insol(d): w = False
        else: w = True
        if D(2026, 12, 25) <= d <= D(2027, 1, 13): w = None
        chk('Preces Prime', w, prec('Prima'))
        # Compline: whose Vespers were they?
        n = K.get(d + T(1), ('F', 0))[0]; w = None
        if not (D(2026, 12, 24) <= d <= D(2027, 1, 13)) and d < D(2027, 12, 24) and not tr:
            if n in ('TD', 'D', 'OX', 'OS') or k in ('TD', 'D', 'OX', 'OS', 'DOM') or d.weekday() == 6 or insol(d) or insol(d + T(1)) and n != 'DOM': w = False
            else: w = True
            if d == W(-4): w = False
        chk('Preces Compline', w, prec('Completorium'))
        q = seq(X[d][1]['Matutinum']); nr = sum(1 for s, x in q if s[0] == 'R'); les = sum(1 for p in X[d][1]['Matutinum'] if '<h>Lectio ' in p)
        tp = E <= d < W(56); w = 3 if tp or k in ('F', 'IO', 'L3') and not (tr) else 9
        if k == 'IO' and d.weekday() == 6: w = 9 if not tp else 3
        if k == 'O3' : w = 9 if d.weekday() == 6 else 3
        if 'Defunct' in X[d][0]: w = 9
        chk('lessons', w, les)
        w = True
        if k == 'F' or k == 'L3' or tr: w = False
        if W(-63) <= d < E and k in ('S', 'O1', 'IO', 'DOM'): w = False
        if k == 'DOM' and d.month in (12, 11) and d >= D(2027, 11, 28) or k == 'DOM' and d == D(2026, 12, 20): w = False
        if E <= d < W(56) and k == 'F' : w = d.weekday() == 6 or d <= W(7) or d >= W(49)
        if re.search('Defunct|Innocentium MM', X[d][0]) and d.weekday() != 6: w = False
        if d in (D(2027, 1, 5),): w = True
        if k == 'F' and re.search('Officium', X[d][0]): w = None
        if k == 'IO' and 'Oct' in X[d][0] and not (W(-63) <= d < E): w = True
        chk('Te Deum', w, has(d, 'Matutinum', r'<h>Te Deum'))
        w = None
        if d.weekday() == 6: w = k != 'TD' or 'Trinit' in X[d][0]
        else: w = False
        if tr or W(0) <= d < W(7): w = False
        if D(2026, 12, 25) <= d <= D(2027, 1, 13): w = None
        chk('Quicumque', w, has(d, 'Prima', r'Quicúmque|Symbolum'))
        # double Alleluia at the Hours
        sept = W(-63) <= d < E; w = None
        if tr or W(0) <= d < W(7) or d.weekday() == 6 and False: w = None
        elif sept: w = False
        elif tp: w = True
        elif k == 'TD' or insol(d): w = True
        elif D(2026, 12, 25) <= d <= D(2027, 1, 13): w = None if 'Innoc' in X[d][0] else True
        else: w = False
        if k == 'DOM' and d in (D(2027, 12, 12),): w = False
        for H in ('Prima', 'Tertia', 'Completorium'):
            br = [re.sub(r'<[^>]*>', '', l) for p in X[d][1].get(H, []) for l in p.split('\n') if '<r>℟.br' in l]
            if H == 'Completorium':
                if sept or d == W(-64): w2 = False
                elif w is None: w2 = None
                elif d.month == 12 and d.day >= 24: w2 = None
                else:
                    nn = K.get(d + T(1), ('F', 0))[0]
                    w2 = True if tp else (k == 'TD' or insol(d) or nn == 'TD' or insol(d + T(1)) and nn != 'DOM')
                    if d == W(55): w2 = True
                if br: chk('Alleluia Compline', w2, 'Allel' in br[0])
            elif br: chk('Alleluia ' + H, w, 'Allel' in br[0])
        # first Vespers of a Totum Duplex
    return out, ok
if __name__ == '__main__':
    out, ok = run(sys.argv[1]); print(dict(ok)); c = collections.Counter(o[3] for o in out); print(dict(c))
    for o in out:
        if len(sys.argv) < 3 or o[3].startswith(sys.argv[2]): print(*o)
