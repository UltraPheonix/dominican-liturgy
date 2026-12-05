"""Re-split the written syllables of data/en_stress.js by the TeX English hyphenation patterns (pyphen, en_US), keeping
each word's number of syllables and its stress from the CMU dictionary (tools/enchant/build_stress.py). The first build cut
the letters by the phonemes, which gave "the-reon", "im-me-dia-te-ly", "obe-di-en-t" in the booklets' English readings
(Joseph, 5 Dec 2026: "they look really messy"). A word whose count the patterns cannot meet keeps its old split.
  python3 tools/enchant/resyllabify.py [data/en_stress_ps.js]   (rewrites the file; pip install pyphen)"""
import json, re, sys, pyphen
P = sys.argv[1] if len(sys.argv) > 1 else 'data/en_stress.js'   # (or data/en_stress_ps.js)
src = open(P, encoding='utf-8').read()
a0 = src.index('{"'); a1 = src.rindex('}') + 1
data = json.loads(src[a0:a1])
H = pyphen.Pyphen(lang='en_US', left=1, right=1)
V = re.compile(r'[aeiouy]+')

def vowelled(p): return bool(V.search(p))

def merge_bare(parts):
    out = []
    for p in parts:
        if out and not vowelled(p): out[-1] += p
        elif out and not vowelled(out[-1]): out[-1] += p
        else: out.append(p)
    return out

ONSETS = set('bl br cl cr dr fl fr gl gr pl pr sc sk sl sm sn sp st tr tw th ch sh ph wh qu str spr scr thr shr'.split())
def split_one(p):
    """one more cut in a piece with two vowel groups: before a single consonant, or inside a cluster (keeping a good onset)"""
    g = list(V.finditer(p))
    if len(g) < 2: return None
    a, b = g[0].end(), g[1].start()
    if b == a:   # two vowel groups touching cannot happen (regex groups); vowels like "ia" are one group
        return None
    cons = p[a:b]
    if len(cons) == 1: cut = a
    else:
        cut = b - 1
        for k in range(len(cons)):
            if cons[k:] in ONSETS: cut = a + k; break
    return [p[:cut], p[cut:]]

def resplit(word, n):
    parts = H.inserted(word).split('-')
    parts = merge_bare([x for x in parts if x])
    while len(parts) > n:   # too many: join the shortest piece to its neighbour
        i = min(range(len(parts)), key=lambda j: len(parts[j]))
        if i == 0: parts[0:2] = [parts[0] + parts[1]]
        else: parts[i - 1:i + 1] = [parts[i - 1] + parts[i]]
    guard = 0
    while len(parts) < n and guard < 6:
        guard += 1
        best = None
        for i, x in enumerate(parts):
            s = split_one(x)
            if s and (best is None or len(x) > len(parts[best[0]])): best = (i, s)
        if not best: return None
        parts[best[0]:best[0] + 1] = best[1]
    if len(parts) != n or ''.join(parts) != word or not all(vowelled(x) for x in parts): return None
    return parts

changed = kept = 0
for w, v in list(data.items()):
    if v == 1 or not isinstance(v, str): continue
    x = v.split('|'); old = x[0].split('-'); n = len(old)
    if n < 2 or not re.fullmatch(r"[a-z]+", w): continue
    new = resplit(w, n)
    if not new: kept += 1; continue
    if new != old:
        x[0] = '-'.join(new); data[w] = '|'.join(x); changed += 1
open(P, 'w', encoding='utf-8').write(src[:a0] + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + src[a1:])
print('changed', changed, 'kept', kept, file=sys.stderr)
