from hymn24 import *
from hymn24 import METRES, syl
import re
def new(text, metre=None, small=False):
    """(list of strophes, each a list of verses; the metre's name; how many syllables do not agree), or None"""
    t = re.sub(r'\s+', ' ', text).strip()
    am = ''
    m = re.search(r'\s(Amen\.?)$', t)
    if m: am = m.group(1); t = t[:m.start()]
    W = t.split(' ')
    cap = [bool(re.match(r'[«"(“]?(?:<c>)?[A-ZÀ-ÝŒÆǼ]', w)) for w in W]
    best = None
    for name, M in METRES.items():
        if metre and name != metre: continue
        # dynamic programme over (word, place in the strophe)
        INF = 10**6; S = {(0, 0): (0, None)}
        todo = [(0, 0)]; order = {0: [(0, 0)]}
        N = len(W)
        for i in range(N):
            for (a, p) in [k for k in S if k[0] == i]:
                c0 = S[(a, p)][0]
                for j in range(i + 1, min(N, i + 12) + 1):
                    low = 1.5 if j < N and not cap[j] else 0
                    if low and not small: continue              # a verse printed with a small letter ("crudélem mortem pátiens")
                    hi, lo = syl(' '.join(W[i:j])); want = M[p]
                    if lo > want + 2: break
                    d = 0 if lo <= want <= hi else min(abs(want - lo), abs(want - hi))
                    if d > 3: continue
                    q = (j, (p + 1) % len(M)); c = c0 + low + d * d * 1.0 + (0.0 if (hi == want) else 0.02) + (0.03 if j - i > 1 and re.search(r'[,;:.!?]$', W[j - 2]) and not re.search(r'[,;:.!?]$', W[j - 1]) else 0.0)
                    if q not in S or c < S[q][0]: S[q] = (c, (a, p))
        end = S.get((N, 0))
        if not end: continue
        c = end[0] + {'8x2': 3, '888x8': 2, '8x5': 2.5, '8x6': 2.5, '887': 2}.get(name, 0)
        if best is None or c < best[0]:
            path = []; k = (N, 0)
            while k != (0, 0):
                pk = S[k][1]; path.append((pk, k)); k = pk
            path.reverse(); st = []
            for (a, p), (b, q) in path:
                if p == 0: st.append([])
                st[-1].append(' '.join(W[a:b]))
            best = (c, st, name, end[0])
    if not small and (not best or best[3] > 5): return new(text, metre, True)
    if not best: return None
    st = best[1]
    if am: st.append([am])
    return st, best[2], best[3]
