# Test of the chant reader: every piece GregoBase has from the 1862 Antiphonarium, read from the scan and compared note for note.
import json, re, sys, difflib, pymupdf, numpy as np, time
from omr_read import read_page
GB = json.load(open('jandel_gb.json'))
def gbnotes(g):
    g = re.sub(r'\s[EeÆ]\([^)]*\)\s*u\([^)]*\)\s*o\([^)]*\)\s*u\([^)]*\)\s*a\([^)]*\)\s*e\.?\([^)]*\).*$', '', g)
    out = []
    for grp in re.findall(r'\(([^)]*)\)', g):
        if re.fullmatch(r'[cf]b?[1-4]', grp.strip()): continue
        grp = re.sub(r'[a-mA-M][xy#]', '', grp); grp = re.sub(r'\[[^\]]*\]', '', grp)
        out += [c.lower() for c in grp if c.lower() in 'abcdefghijklm']
    return ''.join(out)
docs = {35: pymupdf.open('../pdfs/antiphonarium_1862_t1.pdf'), 36: pymupdf.open('../pdfs/antiphonarium_1862_t2.pdf')}
cache = {}
def page_notes(src, i):
    if (src, i) in cache: return cache[(src, i)]
    d = docs[src]
    if not (0 <= i < len(d)): return ''
    pix = d[i].get_pixmap(dpi=300, colorspace=pymupdf.csGRAY)
    g = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w)
    st = read_page(g)
    cache[(src, i)] = ''.join(''.join(n['p'] for n in S['notes']) for S in st)
    return cache[(src, i)]
def sw(page, want):
    """Local alignment (match +2, mismatch -1, gap -2): the piece's notes found in the page's, and how many agree."""
    if not page: return 0, 0
    P = np.frombuffer(page.encode(), np.uint8); n = len(P)
    H = np.zeros(n + 1); M = np.zeros(n + 1, int)       # score and matches along the best path
    best = (0, 0)
    for c in want.encode():
        sub = np.where(P == c, 2, -1)
        diag = H[:-1] + sub; dm = M[:-1] + (P == c)
        up = H[1:] - 2
        Hn = np.zeros(n + 1); Mn = np.zeros(n + 1, int)
        pick = diag >= up
        Hn[1:] = np.where(pick, diag, up); Mn[1:] = np.where(pick, dm, M[1:])
        # left gaps (a note read that the book has not): a running pass
        idx = np.arange(n + 1)
        arr = Hn + 2 * idx; run = np.maximum.accumulate(arr)
        src = np.maximum.accumulate(np.where(arr >= run, idx, 0))
        cand = np.full(n + 1, -1e9); cand[1:] = run[:-1] - 2 * idx[1:]
        csrc = np.zeros(n + 1, int); csrc[1:] = src[:-1]
        take = cand > Hn
        Mn = np.where(take, Mn[csrc], Mn); Hn = np.where(take, cand, Hn)
        neg = Hn < 0; Hn[neg] = 0; Mn[neg] = 0
        H, M = Hn, Mn
        j = int(H.argmax())
        if H[j] > best[0]: best = (H[j], int(M[j]))
    return best
rows = []
for x in GB:
    if x['page'].startswith('*') or not x['page'].isdigit(): continue
    want = gbnotes(x['gabc'] or '')
    if len(want) < 8: continue
    best = None
    for off in (range(3, 6) if x['source'] == 35 else range(-3, 4)):
        i = int(x['page']) + off
        page = ''.join(page_notes(x['source'], k) for k in range(i - 1, i + 4))
        sc, b = sw(page, want)
        if not best or sc > best[0]: best = (sc, b, off, want in page)
    rows.append({'src': x['source'], 'page': x['page'], 'inc': x['incipit'], 'n': len(want), 'ok': best[1], 'off': best[2], 'exact': best[3]})
    print(x['source'], x['page'], x['incipit'][:30], len(want), best[1:], flush=True)
json.dump(rows, open('omr_eval.json', 'w'), ensure_ascii=False)
tot = sum(r['n'] for r in rows); ok = sum(r['ok'] for r in rows)
print('pieces', len(rows), 'exact', sum(r['exact'] for r in rows), 'notes', tot, 'matched', ok, '%.1f%%' % (100.0 * ok / tot))
