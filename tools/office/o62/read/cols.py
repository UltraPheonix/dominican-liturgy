"""cols.py VOLUME A-B ... : reads the pages column by column (cut at the red rule between the columns) and keeps for every word whether it is printed in red.
Out: /tmp/w62/c/VOLUME_NNN_S.json = [[["word", red, conf], ...] per line, ...] with ["#"] lines between the blocks"""
import pymupdf, sys, os, subprocess, json, io, csv
import numpy as np
from PIL import Image, ImageOps
BK = '/mnt/user-data/uploads/overnight/pdfs/breviarium_1962_pars_%s.pdf'
def page(d, n, s):
    x = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.Pixmap(d, d[n - 1].get_images()[0][0])); a = Image.frombytes('RGB', (x.width, x.height), x.samples); w = a.width; return a.crop((0, 0, w // 2, a.height) if s == 0 else (w // 2, 0, w, a.height))
def rule(im):
    """the red rule between the columns: x and the stretches of rows where it stands"""
    A = np.asarray(im).astype(int); red = (A[:, :, 0] - (A[:, :, 1] + A[:, :, 2]) // 2) > 38; h, w = red.shape; a, b = int(w * .36), int(w * .64); best = None
    for t in range(-6, 7):   # (a page may lean a little)
        sh = np.zeros(b - a, int); R = [np.roll(red[y], -int(round(t * (y - h / 2) / h * 2)))[a:b] for y in range(h)]; sh = np.sum(R, axis=0); k = int(np.argmax(sh)); c = int(sh[k])
        if best is None or c > best[0]: best = (c, a + k, t, np.array(R))
    c, x, t, R = best
    if c < h * .06: return None
    col = R[:, max(0, x - a - 7):x - a + 8].any(axis=1); S, y = [], 0
    while y < h:
        if col[y]:
            z = y; last = y
            while z < h and z - last < 48:
                if col[z]: last = z
                z += 1
            if last - y > 45: S.append((y, last))
            y = z
        else: y += 1
    return x, t, S
def redm(im): A = np.asarray(im).astype(int); return (A[:, :, 0] - (A[:, :, 1] + A[:, :, 2]) // 2) > 38
def ocr(im, tag, psm=6, x0=0, y0=0):
    if im.width < 20 or im.height < 14: return []
    k = 3; g = im.resize((im.width * k, im.height * k), Image.LANCZOS); f = '/tmp/w62/c/_%s.png' % tag; ImageOps.autocontrast(g.convert('L'), cutoff=2).save(f)
    t = subprocess.run(['tesseract', f, '-', '-l', 'lat', '--tessdata-dir', '/tmp/tessdata', '--psm', str(psm), 'tsv'], env=dict(os.environ, OMP_THREAD_LIMIT='1'), stderr=subprocess.DEVNULL, capture_output=False, stdout=subprocess.PIPE).stdout.decode('utf-8', 'ignore')
    A = np.asarray(im).astype(int); L, cur = [], None
    for r in csv.DictReader(io.StringIO(t), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['level'] != '5' or not (r['text'] or '').strip(): continue
        key = (r['block_num'], r['par_num'], r['line_num']); x, y, w, h = (int(int(r[q]) / k) for q in ('left', 'top', 'width', 'height')); B = A[y:y + h + 1, x:x + w + 1].reshape(-1, 3)
        lum = B.sum(axis=1); D = B[lum <= np.percentile(lum, 22)] if len(B) else B; red = int(len(D) > 0 and (D[:, 0] - (D[:, 1] + D[:, 2]) / 2).mean() > 45)
        if key != cur: L.append([]); cur = key
        L[-1].append([r['text'].strip(), red, int(float(r['conf'])), x + x0, y + y0, h])
    return L
def read(im, tag):
    r = rule(im); W, H = im.size
    if not r or not r[2]: return ocr(im, tag, 3)
    x, t, S = r; out = []; y0 = 0; dx = lambda y: int(round(t * (y - H / 2) / H * 2))
    for a, b in S:
        if a - y0 > 14: out += [['#']] + ocr(im.crop((0, y0, W, a)), tag, 6, 0, y0)
        a2, b2 = max(y0, a - 4), min(H, b + 6)
        xs = np.where(redm(im)[a2:b2, x - 9:x + 10].sum(axis=0) > .25 * (b2 - a2))[0]; lo, hi = (x - 9 + int(xs.min()), x - 9 + int(xs.max())) if len(xs) else (x - 1, x + 1)
        Z = np.asarray(im).copy(); m = redm(im); band = np.zeros_like(m); band[:, max(0, lo - 2):hi + 3] = True; pap = np.median(Z[a2:b2].reshape(-1, 3), axis=0); Z[np.logical_and(m, band)] = pap; im2 = Image.fromarray(Z)
        for l, rr in ((0, hi + 1), (max(0, lo - 1), W)): out += [['|']] + ocr(im2.crop((l, a2, rr, b2)), tag, 6, l, a2)
        y0 = b2
    if H - y0 > 24: out += [['#']] + ocr(im.crop((0, y0, W, H)), tag, 6, 0, y0)
    return out
if __name__ == '__main__':
    v, k, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); d = pymupdf.open(BK % v); i = 0
    for a in sys.argv[4:]:
        p, q = map(int, a.split('-'))
        for y in range(p, q + 1):
            for s in (0, 1):
                i += 1
                if i % n != k: continue
                o = '/tmp/w62/c/%s_%03d_%d.json' % (v, y, s)
                if not os.path.exists(o): json.dump(read(page(d, y, s), v[0] + str(k)), open(o, 'w'), ensure_ascii=False)
