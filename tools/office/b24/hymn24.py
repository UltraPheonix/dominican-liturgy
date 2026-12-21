# The verses and strophes of a hymn (Joseph, 17 Dec 2026: "things should be formatted nicely"). The reader of the 1924 scan
# gave the hymns in runs of two to six verses, cut where the column of the page ended. verses(text) finds the verses again:
# every verse begins with a capital letter in the book, and the metre gives the number of syllables; nothing is added, left
# out or moved. No verse is read from another book: metre and capitals are enough, and the result is compared with the 1909
# Office (tools/check/qc_office.py).
import re
from functools import lru_cache
V = 'aeiouyæœáéíóúýàèìòùëïüǽö'
@lru_cache(None)
def syl(s):
    """syllables of a Latin verse, with the elisions: (without elision, with every elision)"""
    n = e = 0; prev = False
    for w in re.findall(r"[A-Za-zÀ-ÿœŒæÆǽǼýÝ]+", s):
        w = w.lower()
        w = re.sub(r'^j|(?<=[%s])j' % V, 'ʝ', w)
        w = re.sub(r'^i(?=[aeouáéóú])', 'ʝ', w)
        w = re.sub(r'qu(?=[%s])' % V, 'q', w); w = re.sub(r'(?<=n)gu(?=[%s])' % V, 'g', w)
        w = re.sub(r'^su(?=[aáeé](?:[vsd]|t|$))', 's', w)
        v = re.sub(r'au|áu|^(?:eu|héu|heu|ceu|seu|neu|éu)', 'a', w)
        c = len(re.findall('[%s]' % V, v))
        n += c
        if prev and re.match(r'h?[%s]' % V, w): e += 1
        prev = bool(re.search(r'[%s]m?$' % V, w)) and c > 0
    return n, n - e
METRES = {'8888': [8]*4, '8787': [8,7]*2, '878787': [8,7]*3, '887887': [8,8,7]*2, '11115': [11,11,11,5], '1212128': [12,12,12,8], '121278': [12,12,7,8],
          '6666': [6]*4, '12x4': [12]*4, '888x8': [8]*8, '7x4': [7]*4, '11x5': [11]*5, '6x6':[6]*6, '8x6': [8]*6, '767x': [7,6]*4, '4x6': [4,4,7]*2, '10x4':[10]*4, '13x':[13]*4, '12x5':[12]*5, '8x5':[8]*5, '12x8':[12,8]*2, '8x2':[8]*2, '887':[8,8,7], '7777776':[7]*6}
def late(W, i, j):
    """a stop before the last word of a verse, and none after it: the verse ends at the stop, where the syllables allow both ("Qui apparuísti
    hódie, | Cum Patre et Sancto Spíritu", p. 347, pdf 425; the elisions had let in "hódie, Cum | Patre")"""
    return 0.03 if j - i > 1 and re.search(r'[,;:.!?]$', W[j - 2]) and not re.search(r'[,;:.!?]$', W[j - 1]) else 0.0
def split(text, metre=None, small=False, stops=False):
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
                    q = (j, (p + 1) % len(M)); c = c0 + low + d * d * 1.0 + (0.0 if (hi == want) else 0.02) + (late(W, i, j) if stops else 0.0)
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
    if not small and (not best or best[3] > 5): return split(text, metre, True, stops)
    if not best: return None
    st = best[1]
    if am: st.append([am])
    return st, best[2], best[3]
