#!/usr/bin/env python3
"""NOT USED, and not to be joined: Joseph, 27 Dec 2026, "they don't all need Matthew's endings, keep their distinctive stuff".
en_point.py: the endings of the three voices on English words as Joseph's Matthew has them (26 Dec 2026, 10:16: "There's a lot of problems with
the English passion, can you do an error check and make them like Matthew. Each one should have their distinctive features").
Fr Innocent Smith's Mark, Luke and John use the same tones, but spread the notes of an ending over the syllables before the accent (the melisma before
Christ on "to", in "said to them"; f g f / e d c / e d for Christ's final). The book (Processionarium O.P. 1913, pp. 435-440; tools/passion/TONES.md)
and Joseph's Matthew put them on the accent. The rules here, with the stresses of the words, give back Matthew's own notes (python3
tools/passion/en_point.py test); his phrases, bars and beginnings are kept, and where two accents are possible, Fr Smith's choice.
  C the narrator (c3, on h):  ; g f h        . e f gf ed (B flat)    before S  i h d     before Christ  gi h gFE gFE ef
  + Christ (c3, on e):        ; d e fg f     . f g fEDCe d           ? b d ef           begins de fh giHGFE / gFE / hg iHGFE
  S the others (c2, on i):    ; h g i        . j h ih gf             ? h f g ji         ; before a question: the flexion to g"""
import re, json, os
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, '../../')
E = {}
for f in ('data/en_stress_ps.js', 'data/en_stress_of.js', 'data/en_stress.js'):
    for m in re.finditer(r'\{[^{}]*\}', open(W + f, encoding='utf-8').read()):
        try: E.update(json.loads(m[0]))
        except ValueError: pass
UN = set(re.search(r'var UNSTR = /\^\((.*?)\)\$/', open(W + 'js/entone.js', encoding='utf-8').read())[1].split('|')) - {'art', 'o'} | {'there', 'nor'}
HAND = json.load(open(os.path.join(HERE, 'en_src/stress.json'), encoding='utf-8'))
key = lambda w: re.sub(r"^'+|'+$", '', re.sub(r"[^a-z']", '', w.lower().replace('’', "'")))

def stress(cur):
    """cur: [(syllable with its spaces, notes)] -> the stress of each (0, 1, 2 secondary) and whether its word has one syllable"""
    out, w = [], []
    for i, (t, _) in enumerate(cur):
        if t.startswith(' ') and w: out.append(w); w = []
        w.append(i)
        if t.endswith(' '): out.append(w); w = []
    if w: out.append(w)
    S = [0] * len(cur); M = [False] * len(cur)
    for w in out:
        q = key(''.join(cur[i][0].strip() for i in w))
        if len(w) == 1: S[w[0]] = 0 if q in UN else 1; M[w[0]] = True; continue
        b = re.sub(r"'s$|s'$", '', q); p = HAND.get(q) or HAND.get(b)
        if not p or len(p) != len(w):
            e = E.get(q) or E.get(b); p = None
            if isinstance(e, str):
                x = e.split('|')
                if len(x[0].split('-')) == len(w):
                    p = [0] * len(w); p[int(x[1])] = 1
                    if len(x) > 2 and int(x[2]) >= 0: p[int(x[2])] = 2
        if not p: raise Exception('the stress of "%s" (%d syllables)? put it into tools/passion/en_src/stress.json' % (q, len(w)))
        for i, z in zip(w, p): S[i] = z
    return S, M

def last(S, M, maxp, monop):
    """the last accent: at most maxp syllables from the end, or monop when the last word is a little word ("in memory of her")"""
    n = len(S)
    for i in range(n - 1, -1, -1):
        if S[i]:
            if n - 1 - i <= (monop if M[-1] and not S[-1] else maxp): return i
            break
    return n - 1
def prev(S, A): return next((i for i in range(A - 1, -1, -1) if S[i]), None)

def point(v, kind, S, M, hint=None, words=''):
    """{index: notes} of the syllables that leave the reciting note, and the accent"""
    n = len(S); N = {}
    def put(i, x):
        if i >= 0: N[i] = x
    if v == 'c' and kind == 'med':
        A = last(S, M, 4, 2); put(A - 2, 'g'); put(A - 1, 'f')
        if A == 1: put(0, 'gf')
        for i in range(A, n): N[i] = 'h'
    elif v == 'c' and kind == 'fin':
        A = last(S, M, 3, 3)
        if A == n - 1 and n > 2 and S[n - 2] and S[n - 1]: A = n - 2                                   # two accents together: "in the SAME WAY"
        elif hint is not None and hint < A and S[hint] and n - 1 - hint <= 3: A = hint                  # "the FIELD of BLOOD", "HANDed Over"
        p = n - 1 - A
        if A >= 2: put(A - 2, 'e'); put(A - 1, 'f')
        elif A == 1: put(0, 'hef')
        for i, x in enumerate({0: ['gxgvFED'], 1: ['gxgf', 'ed'], 2: ['gxgf', 'e', 'd'], 3: ['gxg', 'f', 'e', 'd']}[p]): put(A + i, x)
    elif v == 'c' and kind == 'toS':
        A = last(S, M, 3, 3); put(A - 1, 'i')
        if A == n - 1: put(A, 'hd')
        else:
            put(A, 'h')
            for i in range(A + 1, n): put(i, 'd')
    elif v == 'c' and kind == 'toX':
        A = last(S, M, 2, 2); P = prev(S, A)
        if P is None and n - 1 - A == 2 and M[-1]: P, A = A, n - 1                                      # "he SAID to THEM"
        if P is None and A > 0: P = A - 1
        if P is not None:
            adj = A - P == 1; put(P, ('hgih' if adj else 'hgi') if P == 0 else ('gxgih' if adj else 'gxgi'))
        put(A, 'gxgvFEgvFE' if A < n - 1 else 'gxgvFEgvFE ef')
        for i in range(A + 1, n): put(i, 'ef' if i == n - 1 else 'e')
    elif v == 'x' and kind == 'med':
        A = last(S, M, 2, 1)
        if re.search(r'\bI (say|tell) (to )?you\W*$', words): A = n - 1
        put(A - 2, 'd'); put(A - 1, 'e'); put(A, 'gxfgf' if A == n - 1 else 'gxfg')
        for i in range(A + 1, n): put(i, 'f')
    elif v == 'x' and kind == 'fin':
        A = last(S, M, 2, 2)
        if re.search(r'\bthing for me\W*$', words): A = n - 1                                            # (as Matthew 26, 10)
        put(A - 2, 'f'); put(A - 1, 'gxg'); put(A, 'fvEDC ed' if A == n - 1 else 'fvEDCe')
        for i in range(A + 1, n): put(i, 'd')
    elif v == 'x' and kind == 'q':
        A = last(S, M, 2, 2)
        if A == n - 1: put(n - 3, 'b'); put(n - 2, 'd')
        else:
            put(A - 1, 'b')
            for i in range(A, n - 1): put(i, 'd')
        put(n - 1, 'ef')
    elif v == 's' and kind == 'med':
        A = last(S, M, 3, 1); put(A - 2, 'h'); put(A - 1, 'g')
        for i in range(A, n): N[i] = 'i'
    elif v == 's' and kind == 'flex':                                                                    # "ad ipsam fit flexio" (p. 439)
        A = last(S, M, 3, 3)
        for i in range(A, n): N[i] = 'i' if i == A and n > A + 1 else 'g' if i > A else 'ig'
    elif v == 's' and kind == 'fin':
        A = last(S, M, 3, 3)
        if A == n - 1 and n >= 4 and S[n - 3] and not S[n - 2] and prev(S, n - 3) is not None: A = n - 3      # "the PRICE of BLOOD"
        p = n - 1 - A; P = prev(S, A)
        if P is None and A == 1 and p: put(0, 'j'); put(1, 'hih')
        else:
            if P is None and A > 0: P = max(0, A - 2)
            if P is not None:
                put(P, 'jh' if A - P == 1 else 'j')
                for i in range(P + 1, A): put(i, 'h')
            put(A, {0: 'ivHGF', 1: 'ih'}.get(p, 'i'))
            if A == 0 and p: put(A, 'jhih' if p == 1 else 'jhi')
        if p == 1: put(n - 1, 'gf')
        elif p == 2: put(A + 1, 'h'); put(A + 2, 'gf')
        elif p == 3: put(A + 1, 'h'); put(A + 2, 'g'); put(A + 3, 'f')
    elif v == 's' and kind == 'q':
        A = last(S, M, 2, 2); put(A - 2, 'h'); put(A - 1, 'f')
        if A == 1: put(0, 'ihf')
        if A == n - 1: put(A, 'gji')
        else:
            for i in range(A, n - 1): put(i, 'g')
            put(n - 1, 'ji')
    else: raise Exception((v, kind))
    return N, A

TEN = {'c': 'h', 'x': 'e', 's': 'i'}; CLEF = {'c': 'c3', 'x': 'c3', 's': 'c2'}
plain = lambda x: re.sub(r'[a-m][xy]|[v/ !,\d]', '', x)
def like_matthew(L, log=None):
    """L: the pieces of one Passion, [('G', gabc) | ('R', words)]"""
    T = []                                                                                               # all tokens of all pieces
    for q, (z, t) in enumerate(L):
        if z != 'G': T.append([q, 'R', '', '']); continue
        for m in re.finditer(r'(\s*(?:<sc>(.)\.</sc>|(✠))\s*)|([^()<✠]*)\(([^)]*)\)', t):
            if m[1]: T.append([q, 'V', m[1], m[2] or 'x'])
            elif re.fullmatch(r'c\d', m[5]): T.append([q, 'C', m[4], m[5]])
            elif re.fullmatch(r'[,;:]+\d?', m[5]): T.append([q, 'B', m[4], m[5]])
            else: T.append([q, 'S', m[4], m[5]])
    v, cl, cur, mem, start = 'c', 'c3', [], [], True
    for i, (q, k, a, b) in enumerate(T):
        if k == 'V': v = b; start = True
        elif k == 'C': cl = b
        elif k == 'S': cur.append(i)
        elif k == 'B':
            if cur: mem.append([v, cl, b, cur, start]); cur = []; start = False
        elif k == 'R' and cur: mem.append([v, cl, 'R', cur, start]); cur = []; start = False
    if cur: mem.append([v, cl, 'R', cur, start])
    for x, (v, cl, bar, cur, first) in enumerate(mem):
        if cl != CLEF[v]: continue                                                                        # the ending in the tone of the Lamentations; Christ in c2
        syl = [(T[i][2], T[i][3]) for i in cur]; words = ''.join(a for a, _ in syl); old = [T[i][3] for i in cur]; po = [plain(o) for o in old]
        nx = mem[x + 1][0] if x + 1 < len(mem) else None
        if bar == ',': continue
        # the end of the sentence, to know a question
        end = words.strip(); y = x
        while v == 's' and mem[y][2] == ';' and y + 1 < len(mem): y += 1; end = ''.join(T[i][2] for i in mem[y][3]).strip()
        ask = '?' in end[-4:]
        kind = ('flex' if ask and v == 's' else 'med') if bar == ';' else 'q' if v != 'c' and ask else 'fin'
        if v == 'c' and bar == '::': kind = {'s': 'toS', 'x': 'toX'}.get(nx, 'fin')
        if v == 'c' and (any('j' in o for o in po) or (kind == 'toX' and 'ih' == po[-1]) or bar == 'R'):          # a loud cry, the death, before "Crucify", the last words before the ending
            if log is not None: log.append(('KEPT', v, kind, words.strip(), ' '.join(po), ''))
            continue
        S, M = stress(syl)
        if v == 's' and re.search(r'Crucify him!\W*$', words.strip()):
            N = {len(cur) - 4: 'lxl', len(cur) - 3: 'kvJIH', len(cur) - 2: 'j', len(cur) - 1: 'i'}               # (p. 440: the last four notes of "Tolle, tolle, crucifige eum"; Matthew 27, 22)
            A = len(cur) - 4
        else:
            hint = None
            if v == 'c' and kind == 'fin': hint = next((i for i, o in enumerate(po) if 'g' in o and any('f' in z for z in po[:i + 1]) and i >= len(po) - 4), None)
            N, A = point(v, kind, S, M, hint, words)
        new = []
        for i, o in enumerate(old):
            if v == 'x' and i == 0 and len(po[0]) >= 3 and po[0][:2] in ('de', 'gF', 'hg', 'hF', 'gi'):            # the beginning of a sentence of Christ
                if 0 in N:
                    new.append('de/gxfg' if po[0][:2] == 'de' and kind == 'fin' and A in (1, 2) else None if True else o); continue
                new.append(o); continue
            new.append(N.get(i, TEN[v]))
        if v == 'x' and any(z is None for z in new):                                                       # (too short for the beginning and the ending: as Fr Smith has it)
            if log is not None: log.append(('SHORT', v, kind, words.strip(), ' '.join(po), ''))
            continue
        for i, z in zip(cur, new): T[i][3] = z
        if log is not None: log.append(('same' if [plain(z) for z in new] == po else 'NEW', v, kind, words.strip(), ' '.join(po), ' '.join(plain(z) for z in new)))
    out = []
    for q, (z, t) in enumerate(L):
        if z != 'G': out.append((z, t)); continue
        out.append(('G', ''.join(a if k == 'V' else a + '(' + b + ')' for qq, k, a, b in T if qq == q)))
    return out

if __name__ == '__main__':
    # en_point.py [mt mc lc jo ...]: tries the rules on the scores as they stand and writes nothing: /tmp/en_point_<key>.txt has every ending, "same" or
    # "NEW" (old -> new). Matthew is the test: what is NEW there is where Joseph chose another accent.
    import sys, collections
    s = open(W + 'data/passion_en.js', encoding='utf-8').read(); D = json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
    for k in sys.argv[1:] or ['mt', 'mc', 'lc', 'jo']:
        L = [('R', b['en']) if b['t'] == 'R' else ('G', open(W + 'gabc/%s.gabc' % b['id'], encoding='utf-8').read().split('%%\n')[1].strip()) for b in D[k]['blocks']]
        log = []; like_matthew(L, log)
        with open('/tmp/en_point_%s.txt' % k, 'w', encoding='utf-8') as o:
            for a, v, kind, w, old, new in log: o.write('%-5s %s %-4s %-70s %s%s\n' % (a, v, kind, w[-70:], old, '  ->  ' + new if a == 'NEW' else ''))
        print(k, dict(collections.Counter(x[0] for x in log)), '-> /tmp/en_point_%s.txt' % k)
