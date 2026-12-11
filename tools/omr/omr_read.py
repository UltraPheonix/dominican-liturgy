"""Chant reader for the 1862 Dominican Antiphonarium (Jandel): square notation on four-line staves.

read_page(gray) -> list of staves, each {y: [4 line ys], x0, x1, s (line spacing), clef: 'c4'|..., items: [...]}
items in reading order: {'t': 'n', 'p': gabc pitch letter, 'x', 'shape': 'sq'|'rh'|'virga'}  or  {'t': 'bar', 'k': ',' ';' ':' '::'}
gabc pitch letters are staff positions: lowest line d, then e f g h i j (top line), c b a below, k l m above.
Nothing is guessed: a mark that is not recognised is reported as {'t': '?'} with its box, for the proof sheet.
"""
import numpy as np, cv2

LET = 'abcdefghijklm'          # index 3 = 'd' = lowest line


def staves_of(bw):
    """Four evenly spaced long horizontal lines = a staff. Returns [(ys, x0, x1, s)]."""
    H, W = bw.shape
    # long horizontal runs: open with a wide flat kernel so that only lines survive
    k = cv2.getStructuringElement(cv2.MORPH_RECT, (max(30, W // 64), 1))   # short: some scans break the lines into pieces
    hl = cv2.morphologyEx(bw, cv2.MORPH_OPEN, k)
    row = hl.sum(1) / 255
    ys = np.where(row > W * 0.12)[0]
    groups = []
    for y in ys:
        if groups and y - groups[-1][-1] <= 5: groups[-1].append(y)
        else: groups.append([y])
    lines = [(float(np.average(g, weights=row[g])), g) for g in groups]
    # three evenly spaced lines with the fourth faint (a worn top or bottom line): look for it, weaker, where it must be
    weak = cv2.morphologyEx(bw, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (12, 1))).sum(1) / 255
    added = []
    for i in range(len(lines) - 2):
        q = [l[0] for l in lines[i:i + 3]]; d = np.diff(q)
        if not (abs(d[0] - d[1]) <= max(2.5, 0.1 * d.mean()) and 25 <= d.mean() <= 60): continue
        sp = d.mean(); cands = []
        for cand in (q[0] - sp, q[2] + sp):
            if any(abs(l[0] - cand) < 0.4 * sp for l in lines): continue
            lo, hi = int(cand - 0.15 * sp), int(cand + 0.15 * sp) + 1
            if lo < 0 or hi >= len(weak): continue
            seg = weak[lo:hi]; yy = lo + int(np.argmax(seg))
            if seg.max() >= W * 0.03 and abs(yy - cand) <= 3: cands.append((seg.max(), float(yy)))
        if cands:      # the stronger of the two places, if both have something
            yy = max(cands)[1]; added.append((yy, [int(yy)]))
    if added:
        lines = sorted(lines + added, key=lambda l: l[0])
    out, i = [], 0
    while i + 3 < len(lines):
        q = [l[0] for l in lines[i:i + 4]]; d = np.diff(q)
        if d.max() - d.min() <= max(2.5, 0.12 * d.mean()) and 12 <= d.min() <= 60:
            band = hl[int(q[0]) - 1:int(q[3]) + 2]
            cols = np.where(band.sum(0) > 0)[0]
            a, b = int(cols.min()), int(cols.max()); sp = float(d.mean())
            # the slope of the staff (a page scanned a little askew): line centres in ten strips, one common slope
            xs, dys = [], []
            for c in range(10):
                c0 = a + (b - a) * c // 10; c1 = a + (b - a) * (c + 1) // 10
                pr = hl[int(q[0] - 0.45 * sp):int(q[3] + 0.45 * sp), c0:c1].sum(1).astype(float)
                if pr.sum() == 0: continue
                yy = np.arange(len(pr)) + int(q[0] - 0.45 * sp)
                off = []
                for L in q:
                    m = np.abs(yy - L) < 0.4 * sp
                    if pr[m].sum() > 0: off.append(np.average(yy[m], weights=pr[m]) - L)
                if len(off) >= 3: xs.append((c0 + c1) / 2.0); dys.append(np.median(off))
            slope, xm = 0.0, (a + b) / 2.0
            if len(xs) >= 4:
                slope = float(np.polyfit(xs, dys, 1)[0])
            out.append((q, a, b, sp, [l[1] for l in lines[i:i + 4]], slope, xm))
            i += 4
        else:
            i += 1
    return out


import os
_T = {}
def _tmpl(n):
    if n not in _T: _T[n] = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 't_%s.npy' % n), allow_pickle=True).item()
    return _T[n]


def clef_by_template(R, L, s):
    """The clef by matching the book's own C and F clefs (cut from its pages) at each line: (clef, score, right edge)."""
    W = min(R.shape[1], int(4.6 * s))
    reg = (R[:, :W] > 0).astype(np.float32)
    sc_all = {}
    for n in ('C', 'F'):
        t = _tmpl(n); f = s / t['s']
        T = cv2.resize(t['img'].astype(np.float32), (max(3, int(round(t['img'].shape[1] * f))), max(3, int(round(t['img'].shape[0] * f)))), interpolation=cv2.INTER_AREA)
        anc = t['anchor'] * f
        for k in range(4):
            y0 = int(round(L[k] - anc)) - 3
            if y0 < 0 or y0 + T.shape[0] + 6 > reg.shape[0] or T.shape[1] >= W: continue
            band = reg[y0:y0 + T.shape[0] + 6]
            sc = cv2.matchTemplate(band, T, cv2.TM_CCOEFF_NORMED)
            _, mx, _, loc = cv2.minMaxLoc(sc)
            sc_all[(n, k)] = (float(mx), loc[0] + T.shape[1])
    return sc_all


def grid_heads(m, s, L0, half):
    """Square heads inside a joined mark, found on the staff's own grid: a head's centre is always on a line or a space.
    For each pitch row, windows of a head's size that are (nearly) all ink; runs of them give one head per head-width.
    None unless the heads found cover the whole mark (then it is left to be checked)."""
    H, W = m.shape
    hs = int(round(0.78 * s)); hw = 0.83 * s
    if H < hs or W < hs: return None
    ii = cv2.integral(m.astype(np.uint8))
    out = []
    k0 = int(np.floor((0 - L0[0]) / half)) - 1; k1 = int(np.ceil((H - L0[0]) / half)) + 1
    for k in range(k0, k1 + 1):
        yc = L0[0] + k * half
        ya = int(round(yc - hs / 2.0)); yb = ya + hs
        if ya < 0 or yb > H: continue
        row = (ii[yb, hs:] - ii[ya, hs:] - ii[yb, :-hs] + ii[ya, :-hs]) / float(hs * hs)
        ok = row >= 0.93
        x = 0
        while x < len(ok):
            if not ok[x]: x += 1; continue
            x2 = x
            while x2 < len(ok) and ok[x2]: x2 += 1
            span = (x2 - 1 - x) + hs                  # the ink this run of windows covers
            n = max(1, int(round(span / hw)))
            for q in range(n):
                out.append((int(round(x + q * (span - hs) / max(1, n - 1))) if n > 1 else int(round(x + (span - hs) / 2.0)), ya, hs, hs))
            x = x2
    if not out: return None
    cov = np.zeros_like(m, bool)
    g = max(3, int(round(0.13 * s)))       # the printed head is a little larger than the window
    for (x, y, w, h) in out: cov[max(0, y - g):y + h + g, max(0, x - g):x + w + g] = True
    rest = (m & ~cov).astype(np.uint8)
    rest = cv2.morphologyEx(rest, cv2.MORPH_OPEN, np.ones((max(3, int(0.3 * s)),) * 2, np.uint8))
    if rest.sum() > 0.12 * hs * hs: return None
    # two heads found at neighbouring pitches over the same place are one head read twice: refuse
    for a in range(len(out)):
        for b in range(a + 1, len(out)):
            if abs(out[a][0] - out[b][0]) < 0.5 * hs and abs(out[a][1] - out[b][1]) < 0.7 * hs: return None
    return out


def split_heads(m, s):
    """Square heads joined edge to edge (a torculus, a climacus …): the mark cut into columns one head wide, and in each
    column the runs of ink one (or two, stacked) heads high. None when the mark does not divide so cleanly."""
    H, W = m.shape
    rr = np.where(m.any(1))[0]; cc = np.where(m.any(0))[0]
    m = m[rr[0]:rr[-1] + 1, cc[0]:cc[-1] + 1]; oy, ox = rr[0], cc[0]; H, W = m.shape
    hw0 = 0.83 * s
    n = int(round(W / hw0))
    if n < 2 or abs(W / hw0 - n) > 0.22: return None
    hw = W / float(n); out = []
    for k in range(n):
        c0, c1 = int(round(k * hw + 0.2 * hw)), int(round((k + 1) * hw - 0.2 * hw))
        col = m[:, c0:c1].mean(1) > 0.8
        runs, y = [], 0
        while y < H:
            if col[y]:
                y1 = y
                while y1 < H and col[y1]: y1 += 1
                runs.append((y, y1 - y)); y = y1
            else: y += 1
        runs = [r for r in runs if r[1] >= 0.45 * hw]
        if not runs: return None
        for (y0, hh) in runs:
            nh = int(round(hh / hw))
            if nh < 1 or abs(hh / hw - nh) > 0.3: return None
            for q in range(nh):
                out.append((int(round(k * hw)) + ox, int(round(y0 + q * hh / nh)) + oy, int(round(hw)), int(round(hh / nh))))
    return out


def mid_clefs(R, L, s, x_from):
    """Clefs after the staff's head: (x0, x1, clef) where the C or F clef matches strongly at a line."""
    out = []
    reg = (R > 0).astype(np.float32)
    for n in ('F', 'C'):
        t = _tmpl(n); f = s / t['s']
        T = cv2.resize(t['img'].astype(np.float32), (max(3, int(round(t['img'].shape[1] * f))), max(3, int(round(t['img'].shape[0] * f)))), interpolation=cv2.INTER_AREA)
        anc = t['anchor'] * f
        for k in range(4):
            y0 = int(round(L[k] - anc)) - 3
            if y0 < 0 or y0 + T.shape[0] + 6 > reg.shape[0] or x_from + T.shape[1] >= reg.shape[1]: continue
            band = reg[y0:y0 + T.shape[0] + 6, x_from:]
            sc = cv2.matchTemplate(band, T, cv2.TM_CCOEFF_NORMED).max(0)
            xs = np.where(sc >= (0.66 if n == 'C' else 0.75))[0]
            for xx in xs:
                if sc[xx] < sc[max(0, xx - 5):xx + 6].max(): continue
                a = x_from + int(xx); b = a + T.shape[1]
                if any(not (b < c0 or a > c1) for c0, c1, _ in out): continue
                nm = n.lower()
                if nm == 'c' and f_square(R, L[k], s, a): nm = 'f'; a = int(a - 1.0 * s)
                out.append((a, b, nm + str(4 - k)))
    return sorted(out)


def flats_of(R, L, s, half, LET):
    """Flat signs: (x, y, pitch, score, w, h) where the book's flat matches strongly, its bowl on a line or space."""
    try: t = _tmpl('flat')
    except Exception: return []
    f = s / t['s']
    T = cv2.resize(t['img'].astype(np.float32), (max(3, int(round(t['img'].shape[1] * f))), max(3, int(round(t['img'].shape[0] * f)))), interpolation=cv2.INTER_AREA)
    anc = t['anchor'] * f
    reg = (R > 0).astype(np.float32); out = []
    for k in range(0, 14):                                  # the bowl at each line and space, from above the top line down
        yb = L[0] + (k - 3) * half
        y0 = int(round(yb - anc)) - 2
        if y0 < 0 or y0 + T.shape[0] + 4 > reg.shape[0]: continue
        sc = cv2.matchTemplate(reg[y0:y0 + T.shape[0] + 4], T, cv2.TM_CCOEFF_NORMED).max(0)
        for xx in np.where(sc >= 0.62)[0]:
            if sc[xx] < sc[max(0, xx - 6):xx + 7].max(): continue
            pos = 9 - int(round((yb - L[0]) / half))
            if 0 <= pos < len(LET): out.append((int(xx), y0, LET[pos], float(sc[xx]), T.shape[1], T.shape[0]))
    out.sort(key=lambda o: -o[3]); keep = []
    for o in out:                                           # one sign, one place: the best pitch for it
        if any(abs(o[0] - q[0]) < 0.6 * s for q in keep): continue
        keep.append(o)
    return keep


def f_square(R, y, s, wx):
    """The F clef's square: solid ink just before the wedges, on the clef's line."""
    if wx <= 0: return False
    a = R[int(y - 0.4 * s):int(y + 0.4 * s), max(0, int(wx - 1.0 * s)):max(0, int(wx - 0.05 * s))]
    if a.size == 0: return False
    a = cv2.morphologyEx(a, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (max(3, int(0.3 * s)), max(3, int(0.3 * s)))))
    return (a > 0).mean() > 0.45


def clef_of(R, L, s, slope, xm):
    W = min(R.shape[1], int(4.2 * s))
    reg = R[:, :W].copy()
    # thin vertical strokes out (the clef's joining stroke, stems, the staff's first bar)
    reg = cv2.morphologyEx(reg, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (max(3, int(0.22 * s)), 1)))
    reg = cv2.morphologyEx(reg, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (1, max(3, int(0.22 * s)))))
    n, lab, st, cen = cv2.connectedComponentsWithStats(reg, 8)
    comps = []
    for j in range(1, n):
        x, y, w, h, a = st[j]
        if h < 0.3 * s or w < 0.3 * s or h > 2.6 * s or w > 1.8 * s: continue
        if h > 1.4 * s:          # the two wedges touching: cut at the narrowest row between them
            m = (lab[y:y + h, x:x + w] == j).sum(1).astype(float)
            lo, hi = int(0.3 * h), int(0.7 * h)
            r = lo + int(np.argmin(m[lo:hi]))
            for (yy, hh) in ((y, r), (y + r + 1, h - r - 1)):
                sub = (lab[yy:yy + hh, x:x + w] == j)
                if hh < 0.3 * s or not sub.any(): continue
                rr = np.where(sub.any(1))[0]; cc = np.where(sub.any(0))[0]
                y2, h2, x2, w2 = yy + rr[0], rr[-1] - rr[0] + 1, x + cc[0], cc[-1] - cc[0] + 1
                comps.append({'x': x2, 'y': y2, 'w': w2, 'h': h2, 'fill': sub.sum() / float(w2 * h2), 'xc': x2 + w2 / 2.0, 'yc': y2 + h2 / 2.0})
            continue
        comps.append({'x': x, 'y': y, 'w': w, 'h': h, 'fill': a / float(w * h), 'xc': x + w / 2.0, 'yc': y + h / 2.0})
    comps.sort(key=lambda c: c['x'])
    best = None
    for i in range(len(comps)):
        for j in range(len(comps)):
            u, v = comps[i], comps[j]
            if u is v or not (u['yc'] < v['yc']): continue
            if abs(u['xc'] - v['xc']) > 0.45 * s: continue
            gap0, gap1 = u['y'] + u['h'], v['y']
            if not (-0.15 * s <= gap1 - gap0 <= 0.9 * s): continue
            if u['fill'] > 0.93 and v['fill'] > 0.93: continue          # two square notes (a pes), not a clef
            mid = (gap0 + gap1) / 2.0
            k = (mid - L[0] - slope * (u['xc'] - xm)) / s
            kr = int(round(k))
            if 0 <= kr <= 3 and abs(k - kr) < 0.3:
                if best is None or u['x'] < best[0]['x']: best = (u, v, kr)
    if not best: return '?', 0
    u, v, kr = best
    end = max(u['x'] + u['w'], v['x'] + v['w'])
    # a square note just before the wedges, on the clef's line: the F clef
    f = any(c['fill'] > 0.85 and c['x'] + c['w'] <= min(u['x'], v['x']) + 0.2 * s and abs(c['yc'] - (u['y'] + u['h'] + v['y']) / 2.0) < 0.6 * s
            for c in comps if c is not u and c is not v)
    return ('f' if f else 'c') + str(4 - kr), end


def read_page(gray):
    bw = ((gray < 150) * 255).astype(np.uint8)
    res = []
    for ys, x0, x1, s, rows, slope, xm in staves_of(bw):
        top, bot = int(ys[0] - 3.2 * s), int(ys[3] + 3.2 * s)
        top = max(top, 0)
        R = bw[top:bot, max(0, x0 - int(1.2 * s)):x1 + 2].copy()
        ox = max(0, x0 - int(1.2 * s))
        # take the staff lines out where nothing crosses them
        for g in rows:
            for y in g:
                yy = y - top
                for dy in (-1, 0, 1):
                    r = yy + dy
                    if 0 < r < R.shape[0] - 1:
                        lonely = (R[r - 2 if r >= 2 else 0] == 0) & (R[min(r + 2, R.shape[0] - 1)] == 0)
                        R[r, lonely] = 0
        # bars: thin vertical strokes at least as tall as most of the staff
        vk = cv2.getStructuringElement(cv2.MORPH_RECT, (1, int(1.2 * s)))
        vl = cv2.morphologyEx(R, cv2.MORPH_OPEN, vk)
        # note heads: what survives a square opening of ~0.55 s
        hk = int(round(0.55 * s))
        Rc = cv2.morphologyEx(R, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)))   # pinholes of the scan
        heads = cv2.morphologyEx(Rc, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (hk, hk)))
        n, lab, st, cen = cv2.connectedComponentsWithStats(heads, 8)
        items = []
        L = [y - top for y in ys]
        half = s / 2.0
        def pitch(yc):
            k = int(round((L[0] - yc) / half))          # 0 = lowest line? L[0] is the TOP line
            return k
        for j in range(1, n):
            x, y, w, h, a = st[j]
            if w < 0.5 * s or h < 0.5 * s: continue
            if y > L[3] + 0.75 * s or y + h < L[0] - 0.75 * s: continue   # wholly below or above the ledger notes: the words, an initial
            if w > 1.3 * s or h > 1.3 * s:            # heads touching (side to side, corner to corner, overlapping): the squares in it
                sq = grid_heads((lab[y:y + h, x:x + w] == j), s, [L[0] - y + slope * (x + w / 2.0 + ox - xm)], half)
                if sq is None and (w > 2.2 * s or h > 2.2 * s): sq = split_heads((lab[y:y + h, x:x + w] == j), s)
                if sq is None:
                    items.append({'t': '?', 'x': x + ox, 'y': y + top, 'w': w, 'h': h}); continue
                for (qx, qy, qw, qh) in sq:
                    yc2 = y + qy + qh / 2.0; xc2 = x + qx + qw / 2.0
                    k2 = int(round((yc2 - L[0] - slope * (xc2 + ox - xm)) / half)); pos2 = 9 - k2
                    if not (0 <= pos2 < len(LET)):
                        items.append({'t': '?', 'x': x + ox, 'y': y + top, 'w': w, 'h': h}); break
                    items.append({'t': 'n', 'p': LET[pos2], 'x': xc2 + ox, 'yc': yc2 + top, 'w': qw, 'h': qh, 'shape': 'sq', 'fill': 1.0, 'split': True})
                continue
            fill = a / float(w * h)
            yc = y + h / 2.0
            k = int(round((yc - L[0] - slope * (x + ox + w / 2.0 - xm)) / half))   # half spaces below the top line
            pos = 9 - k                               # top line = j = index 9
            if not (0 <= pos < len(LET)):
                items.append({'t': '?', 'x': x + ox, 'y': y + top, 'w': w, 'h': h}); continue
            shape = 'rh' if fill < 0.72 else 'sq'
            kind = 'n'
            if w < 0.68 * s and h > 0.9 * s: kind = 'custos'          # the small note with its tail at a line's end
            if x + ox < x0 + 1.1 * s: kind = 'clefpart'               # the clef's blocks at the staff's head
            items.append({'t': kind, 'p': LET[pos], 'x': x + ox + w / 2.0, 'yc': yc + top, 'w': w, 'h': h, 'shape': shape, 'fill': round(fill, 2)})
        # the rhombi (puncta inclinata): a diamond-shaped opening keeps them, which the square one takes away
        r = max(2, int(round(0.27 * s)))
        yy, xx = np.mgrid[-r:r + 1, -r:r + 1]
        dk = ((np.abs(yy) + np.abs(xx)) <= r).astype(np.uint8)
        dia = cv2.morphologyEx(Rc, cv2.MORPH_OPEN, dk)
        dia[cv2.dilate(heads, np.ones((5, 5), np.uint8)) > 0] = 0
        dia = cv2.morphologyEx(dia, cv2.MORPH_OPEN, dk)
        n3, lab3, st3, _ = cv2.connectedComponentsWithStats(dia, 8)
        for j in range(1, n3):
            x, y, w, h, a = st3[j]
            if not (0.5 * s <= w <= 1.25 * s and 0.5 * s <= h <= 1.25 * s): continue
            if y > L[3] + 0.75 * s or y + h < L[0] - 0.75 * s: continue
            fill = a / float(w * h)
            if not (0.4 <= fill <= 0.75): continue
            # a diamond narrows to points at its top and bottom (a clef's slanted wedge keeps its width)
            wid = (lab3[y:y + h, x:x + w] == j).sum(1).astype(float)
            q = max(1, h // 5)
            if (wid[:q].mean() + wid[-q:].mean()) / 2.0 > 0.5 * wid.max(): continue
            yc = y + h / 2.0; xc = x + w / 2.0
            if xc + ox <= x0 + 0.5 * s: continue
            k = int(round((yc - L[0] - slope * (xc + ox - xm)) / half)); pos = 9 - k
            if not (0 <= pos < len(LET)): continue
            kind = 'custos' if xc + ox > x1 - 1.0 * s else 'n'          # the guide at the line's end, not a note
            items.append({'t': kind, 'p': LET[pos], 'x': xc + ox, 'yc': yc + top, 'w': w, 'h': h, 'shape': 'rh', 'fill': round(fill, 2)})
        # flats: the book's own flat sign (t_flat.npy), matched at each pitch; what it covers is not a note
        for (fx, fy, fp, fsc, fw, fh) in flats_of(R, L, s, half, LET):
            if fx + ox < x0 + 1.5 * s: continue
            items = [it for it in items if not (it['t'] == 'n' and fx - 0.1 * s <= it['x'] - ox <= fx + fw + 0.1 * s and fy - 0.2 * s <= it['yc'] - top <= fy + fh + 0.2 * s)]
            items.append({'t': 'flat', 'p': fp, 'x': fx + ox + fw / 2.0, 'yc': fy + top + fh / 2.0, 'score': fsc})
        # bars from the vertical-line image, by their height in spaces
        n2, lab2, st2, _ = cv2.connectedComponentsWithStats(vl, 8)
        bars = []
        for j in range(1, n2):
            x, y, w, h, a = st2[j]
            if w > 0.35 * s: continue
            bars.append((x + ox, y + top, w, h))
        # the clef at the staff's head (1862 type): two slanted wedges, one above and one below the clef's line, joined by a
        # thin stroke on the left; the F clef has a square note before them. Line = the middle of the gap between the wedges.
        wedge, clef_end = clef_of(R, [y - top for y in ys], s, slope, xm - ox)
        tp = clef_by_template(R, [y - top for y in ys], s)
        best = max(tp.items(), key=lambda kv: kv[1][0]) if tp else None
        line = None
        if wedge != '?': line = 4 - int(wedge[1])
        elif best and best[1][0] >= 0.6: line = best[0][1]
        clef = '?'
        if line is not None:
            if wedge != '?' and best and best[1][0] >= 0.6 and best[0][1] != line: clef = '?'      # the two ways disagree: leave it to be checked
            else:
                cS = tp.get(('C', line), (0, 0))[0]; fS = tp.get(('F', line), (0, 0))[0]
                isF = wedge.startswith('f') or (fS >= 0.6 and fS >= cS - 0.08) or f_square(R, [y - top for y in ys][line], s, tp.get(('C', line), (0, 0))[1] - int(round(_tmpl('C')['img'].shape[1] * s / _tmpl('C')['s'])))
                clef = ('f' if isF else 'c') + str(4 - line)
                clef_end = max(clef_end, tp.get(('F' if isF else 'C', line), (0, 0))[1])
        for it in items:
            if it['t'] in ('n', 'clefpart') and it['x'] - ox <= clef_end + 0.15 * s: it['t'] = 'clefpart'
        # a clef in the middle of the staff (a new piece, or a change of clef): the book's clef shapes, matched along the staff
        changes = mid_clefs(R, [y - top for y in ys], s, int(clef_end + 1.0 * s))
        for (cx0, cx1, cname) in changes:
            for it in items:
                if it['t'] == 'n' and cx0 - 0.1 * s <= it['x'] - ox <= cx1 + 0.1 * s: it['t'] = 'clefpart'
        # the custos: the last mark, at the very end of a line that runs on (a piece's last note has its double bar after it)
        for it in items:
            if it['t'] == 'n' and it['x'] > x1 - 0.95 * s: it['t'] = 'custos'
        # stacked heads (the pes): the lower first
        notes = [i for i in items if i['t'] == 'n']
        notes.sort(key=lambda i: i['x'])
        k = 0
        while k + 1 < len(notes):          # two heads one above the other: the lower is sung first
            a, b = notes[k], notes[k + 1]
            if abs(a['x'] - b['x']) < 0.45 * s and a['yc'] < b['yc']: notes[k], notes[k + 1] = b, a
            k += 1
        res.append({'changes': [(int(a + ox), int(b + ox), c) for a, b, c in changes], 'R': R, 'ox': ox, 'clef_end': int(clef_end), 'clef': clef, 'notes': notes, 'ys': list(ys), 'x0': x0, 'x1': x1, 's': s, 'items': items, 'vlines': bars, 'top': top})
    return res
