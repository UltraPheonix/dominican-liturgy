#!/usr/bin/env python3
"""The two machine readings of the 1924 Breviary compared word by word (17 Dec 2026), to find the reader's slips.
    python3 tools/check/word_diff24.py scan [PAGES]        the differences with the same neighbours: class, pdf page, reading > second reading | context
    python3 tools/check/word_diff24.py days FILE...        of the given day files (data/office/Y/MM-DD.json): words the second reading of the
                                                           cited pages does not have, and long words without an accent
Classes of scan: B = -áti where the second reading has -átis (the reader loses the s); A = no word of the book > a word; C = both are words.
A difference proves nothing: the page image decides. Corrections go to tools/office/b24/fix/reading.json (applied by slips24.fix)."""
import collections, difflib, glob, json, os, re, sys, unicodedata
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'office')); from whole import day as whole
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'office', 'b24'))
RAW = os.environ.get('B24ALL', '/home/claude/b1924/breviarium_1924'); VIS = os.environ.get('B24VISION', '/home/claude/b1924/vision_breviarium_1924')
WORD = r"[^\W\d_]+"
def pl(w):
    w = w.lower().replace('æ', 'ae').replace('œ', 'oe').replace('ǽ', 'ae').replace('j', 'i')
    return ''.join(c for c in unicodedata.normalize('NFD', w) if unicodedata.category(c) != 'Mn')
def raw(p):
    try: bl = json.loads(open('%s/p%04d.json' % (RAW, p), encoding='utf-8').read(), strict=False)
    except Exception: return None
    return re.sub(r'-\s*\n\s*', '', ' \n '.join(b.get('text', '') for b in bl if isinstance(b, dict)))
def second(p):
    """the words of the second reading in column order, the words broken over two lines joined"""
    try: J = json.load(open('%s/p%04d.json' % (VIS, p), encoding='utf-8'))
    except Exception: return None
    if not J: return None
    mx = max(j['box'][0] for j in J) * .5
    t = '\n'.join(x[2] for x in sorted((0 if i['box'][0] < mx else 1, i['box'][1], i['text']) for i in J))
    return re.findall(WORD, re.sub(r'[-­¬–]\s*\n\s*', '', t))
def corpus():
    K = collections.Counter()
    for f in glob.glob(RAW + '/*.json'):
        t = raw(int(re.search(r'p(\d+)', os.path.basename(f)).group(1)))
        for w in re.findall(WORD, t or ''): K[pl(w)] += 1
    return K
def scan(pages):
    K = corpus(); n = collections.Counter()
    for p in pages:
        t, g = raw(p), second(p)
        if t is None or not g: continue
        L = re.findall(WORD, t); a = [pl(x) for x in L]; b = [pl(x) for x in g]; at = collections.defaultdict(list)
        for i in range(len(b)):
            if i: at['p', b[i - 1]].append(i)
            if i + 1 < len(b): at['n', b[i + 1]].append(i)
        for i, q in enumerate(a):
            if len(q) < 3: continue
            c = collections.Counter()
            if i:
                for j in at['p', a[i - 1]]: c[j] += 1 + (len(a[i - 1]) > 3)
            if i + 1 < len(a):
                for j in at['n', a[i + 1]]: c[j] += 1 + (len(a[i + 1]) > 3)
            if not c or any(b[j] == q for j in c): continue
            r = lambda j: difflib.SequenceMatcher(None, q, b[j]).ratio()
            cand = [j for j, s in c.items() if s >= 2 and r(j) >= .7]
            if not cand: continue
            j = max(cand, key=lambda j: (c[j], r(j))); x = b[j]
            k = 'B' if L[i].endswith('áti') and x == q + 's' else 'A' if K[q] <= 2 and K[x] >= 3 else 'C' if K[x] >= 3 else None
            if k: n[k] += 1; print(k, p, '%s>%s' % (L[i], g[j]), '|', ' '.join(L[max(0, i - 3):i + 4]))
    print(dict(n))
def days(files):
    K = corpus(); seen = set()
    for f in files:
        d = whole(f)
        if 'k' not in d: continue
        for rows in d['h'].values():
            for r in rows:
                pg = sorted({p for m in re.findall(r'pdf (\d+)(?:-(\d+))?', d['k'].get(r[0], '')) for p in range(int(m[0]), int(m[1] or m[0]) + 1)})
                t = re.sub(r'<[nrh]>.*?</[nrh]>', ' ', d['b'].get(r[0], ''), flags=re.S); t = re.sub(r'§\S+|</?\w>', '', t)
                S = [second(p) for p in pg]; V = ' '.join(pl(w) for s in S if s for w in s)
                for m in re.finditer(WORD, t):
                    w = m.group(0)
                    if w in seen or len(w) < 4: continue
                    why = 'not in the second reading' if S and all(S) and K[pl(w)] <= 2 and pl(w) not in V else None
                    s = re.sub(r'[æœ]|au', 'a', re.sub('qu', 'q', w.lower()))
                    if not why and len(re.findall('[aeiouy]', s)) >= 4 and s == pl(s).replace('i', 'i') and 'æ' not in w and not re.search('[áéíóúý]', w.lower()): why = 'no accent'
                    if why: seen.add(w); print(os.path.basename(f)[:5], why, '|', w, '|', t[max(0, m.start() - 30):m.end() + 20].replace('\n', '/'), '|', pg[:3])
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['scan']:
        q = []
        for x in a[1:] or ['79-2192']: i, _, j = x.partition('-'); q += range(int(i), int(j or i) + 1)
        scan(q)
    elif a[:1] == ['days']: days(a[1:])
    else: print(__doc__)
