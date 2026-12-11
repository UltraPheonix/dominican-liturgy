"""The large initial letters of the 1862 Antiphonarium, read from the book's own letters.

1. Every initial is found (omr_words.initial_box) and cut out.
2. The Mac's recogniser reads those it can; every letter it reads at least three times becomes a template
   (the book's own type, averaged).
3. Every initial is then matched against those templates. A letter is taken only when the best match is strong and
   clearly better than the next; when the recogniser and the templates disagree, or neither is sure, it is left
   for checking.
Writes omr_out/initials.json: {"t1/0034/0": {"letter": "S", "how": "vision+template", "score": 0.93}, ...}
usage: python3 omr_initials.py
"""
import json, os, re, sys, tempfile, collections
import numpy as np, cv2, pymupdf
from omr_read import read_page
import omr_words as OW

SZ = 48


def norm(c):
    """An initial on a square of SZ, its ink centred, the same size for every letter."""
    b = (c < 150).astype(np.uint8)
    ys, xs = np.where(b)
    if len(ys) == 0: return None
    b = b[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = b.shape; m = max(h, w)
    sq = np.zeros((m, m), np.uint8); sq[(m - h) // 2:(m - h) // 2 + h, (m - w) // 2:(m - w) // 2 + w] = b
    return cv2.resize(sq.astype(np.float32), (SZ, SZ), interpolation=cv2.INTER_AREA)


def ncc(a, b):
    a = a - a.mean(); b = b - b.mean()
    d = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / d) if d else 0.0


crops, keys, files = [], [], []
td = tempfile.mkdtemp()
for tome in ('t1', 't2'):
    d = pymupdf.open(f'../pdfs/antiphonarium_1862_{tome}.pdf')
    for i in range(len(d)):
        pix = d[i].get_pixmap(dpi=300, colorspace=pymupdf.csGRAY)
        g = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w)
        st = read_page(g)
        for k, S in enumerate(st):
            ib = OW.initial_box(g, S, [])
            if not ib: continue
            x, y, w, h = ib; m = int(0.6 * S['s'])
            c = np.full((h + 2 * m, w + 2 * m), 255, np.uint8); c[m:m + h, m:m + w] = g[y:y + h, x:x + w]
            key = f'{tome}/{i:04d}/{k}'
            f = os.path.join(td, key.replace('/', '_') + '.png'); cv2.imwrite(f, cv2.resize(c, None, fx=0.5, fy=0.5))
            crops.append(norm(c)); keys.append(key); files.append(f)
        if i % 100 == 0: print(tome, i, len(keys), flush=True)
print('initials found', len(keys), flush=True)
# 2. the recogniser, in batches
seen = {}
for a in range(0, len(files), 200):
    r = OW.vocr(files[a:a + 200])
    for f in files[a:a + 200]:
        t = ''.join(o['text'] for o in r.get(os.path.basename(f), [])).strip()
        seen[f] = t if re.fullmatch(r'[A-ZÆŒ]', t) else ''
by = collections.defaultdict(list)
for c, f in zip(crops, files):
    if c is not None and seen[f]: by[seen[f]].append(c)
T = {L: np.mean(v, 0) for L, v in by.items() if len(v) >= 3}
print('templates', {L: len(by[L]) for L in sorted(T)}, flush=True)
# 3. every initial against the templates
out = {}; stat = collections.Counter()
for c, f, key in zip(crops, files, keys):
    v = seen[f]
    if c is None: out[key] = {'letter': '', 'how': 'empty'}; stat['empty'] += 1; continue
    sc = sorted(((ncc(c, t), L) for L, t in T.items()), reverse=True)
    best, L1 = sc[0] if sc else (0.0, ''); second = sc[1][0] if len(sc) > 1 else 0.0
    sure = best >= 0.75 and best - second >= 0.08
    if v and sure and v == L1: out[key] = {'letter': v, 'how': 'vision+template', 'score': round(best, 3)}
    elif v and not sure: out[key] = {'letter': v, 'how': 'vision', 'score': round(best, 3)}
    elif not v and sure: out[key] = {'letter': L1, 'how': 'template', 'score': round(best, 3)}
    elif v and sure and v != L1: out[key] = {'letter': '', 'how': 'disagree', 'vision': v, 'template': L1, 'score': round(best, 3)}
    else: out[key] = {'letter': '', 'how': 'unsure', 'template': L1, 'score': round(best, 3)}
    stat[out[key]['how']] += 1
json.dump(out, open('omr_out/initials.json', 'w'), indent=0)
print(dict(stat))
