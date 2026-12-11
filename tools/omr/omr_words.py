"""The words under the staves, joined to the notes: GABC for every staff of a page.

usage: python3 omr_words.py t1 PAGEINDEX [PAGEINDEX ...]     (writes omr_out/<tome>/<page>.gabc.json)
       python3 omr_words.py t1 all

Words: ./vocr (the Mac's own text recogniser, Vision), with the place of every letter. A word printed with hyphens
(SER-VI-TE) is cut where the book cuts it; any other word by the rules of Latin syllables (below).
Notes go to the syllable they stand over: from a little before the syllable's first letter up to the next syllable.
Bars from the vertical strokes that are not stems: their height on the staff gives , ; : and :: (two side by side).
Nothing is guessed: what does not fit (no words found under a staff, notes before any syllable, an unread clef) is
written into the result's "check" list for the proof sheet.
"""
import json, os, re, subprocess, sys, unicodedata, tempfile
import numpy as np, pymupdf, cv2
from omr_read import read_page

ANCHOR = 'start'     # a syllable's place: its first vowel ('vowel') or its first letter ('start')
OFF = 0.0            # notes from this many spaces before that place belong to it
DP = None             # (tried: a best-fit cut, every syllable at least one note; it did worse)  (where a run begins, after the letter; weight of a wide gap inside a run; how wide is wide) in spaces
GAP = None           # (before, after) in spaces: look for the widest gap between notes there and break the syllables at it
VOW = set('aeiouyáéíóúýæœǽàèìòùäëïöüAEIOUYÁÉÍÓÚÝÆŒǼ')


def base(c): return unicodedata.normalize('NFD', c)[0].lower()


def vowels(w):
    """vowel groups (start, end) of a Latin word: ae oe au as one; u after q, and gu before a vowel, not a vowel;
    i at the start before a vowel, and between vowels, a consonant (Jam, ejus written iam, eius)."""
    out, i, n = [], 0, len(w)
    def isv(k):
        c = w[k]
        if c not in VOW: return False
        b = base(c)
        if b == 'u' and k > 0 and base(w[k - 1]) == 'q': return False
        if b == 'u' and k > 1 and base(w[k - 1]) == 'g' and base(w[k - 2]) == 'n' and k + 1 < n and w[k + 1] in VOW: return False
        if b == 'i' and k == 0 and n > 1 and w[1] in VOW: return False
        if b == 'i' and 0 < k < n - 1 and w[k - 1] in VOW and w[k + 1] in VOW: return False
        return True
    while i < n:
        if isv(i):
            j = i + 1
            if j < n and isv(j) and (base(w[i]) + base(w[j])) in ('ae', 'oe', 'au') and w[j] not in 'äëïöü': j += 1
            out.append((i, j)); i = j
        else:
            i += 1
    return out


def syllables(w):
    """The syllables of a Latin word as liturgical books divide them: one consonant goes with the next vowel; of two,
    the first stays (san-ctus) unless they are a mute and a liquid or ch ph th gn qu (pa-tris, a-gnus); x stays."""
    vs = vowels(w)
    if len(vs) <= 1: return [w]
    cuts = []
    for k in range(1, len(vs)):
        a, b = vs[k - 1][1], vs[k][0]
        cons = w[a:b]
        letters = [base(c) for c in cons if c.isalpha()]
        if len(letters) <= 1:
            cut = a if not (letters and letters[0] == 'x') else b
        else:
            pair = letters[-2] + letters[-1]
            if pair in ('bl', 'br', 'cl', 'cr', 'dr', 'gl', 'gr', 'pl', 'pr', 'tr', 'ch', 'ph', 'th', 'gn', 'qu'):
                cut = b - 2
            else:
                cut = b - 1
        cuts.append(cut)
    out, p = [], 0
    for c in cuts:
        out.append(w[p:c]); p = c
    out.append(w[p:])
    return [s for s in out if s]


def vocr(images):
    with tempfile.TemporaryDirectory() as td:
        out = os.path.join(td, 'o.json')
        subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vocr'), out] + images, check=True)
        return json.load(open(out))


def bars_of(S, notes):
    """The vertical strokes that are bars (not a note's stem), with their kind."""
    s = S['s']; L = S['ys']; out = []
    for (x, y, w, h) in S['vlines']:
        xc = x + w / 2.0; yt, yb = y, y + h
        if yb < L[0] + 0.3 * s or yt > L[3] - 0.3 * s: continue        # not on the staff (a letter's stroke, a stem beyond)
        top, bot = (yt - L[0]) / s, (yb - L[0]) / s        # in spaces from the top line
        full = top < 0.3 and bot > 2.7
        stem = not full and any(abs(n['x'] - xc) < 0.75 * s and (abs(yt - n['yc']) < 0.7 * s or abs(yb - n['yc']) < 0.7 * s) for n in notes)
        if stem: continue
        # the 1862 book's bars, measured on its pages: the whole staff (:), the middle (from about the first space to
        # below the third line) or the upper three lines (;), the upper part only (,)
        if full: k = ':'
        elif (0.3 <= top <= 0.85 and 2.15 <= bot <= 2.85) or (top < 0.3 and 1.7 <= bot <= 2.45): k = ';'
        elif top < 0.3 and bot < 1.6: k = ','
        else: k = '?'
        out.append({'x': xc, 'k': k})
    out.sort(key=lambda b: b['x'])
    merged = []                                             # two full bars close together: the double bar
    for b in out:
        if merged and b['k'] == ':' and merged[-1]['k'] in (':', '::') and b['x'] - merged[-1]['x'] < 0.9 * s:
            merged[-1]['k'] = '::'; continue
        merged.append(b)
    return merged


# rough widths of the book's letters (in units of an n), for placing letters where the ink cannot be split one by one
WID = {c: 1.0 for c in 'abcdeghknopqsuvxyzáéóúý'}
WID.update({'i': .5, 'í': .5, 'j': .5, 'l': .5, 'f': .55, 't': .6, 'r': .7, 'm': 1.5, 'w': 1.4, 'æ': 1.5, 'œ': 1.5, 'ǽ': 1.5,
            '-': .6, ',': .4, '.': .4, ':': .4, ';': .4, '*': .7, '?': .8, "'": .3})


def letter_boxes(g, box, word):
    """Where each letter of a word stands: the word's ink cut into pieces left to right; one piece per letter when the
    count agrees, else the letters spread by their widths and each moved to the nearest piece's edge."""
    x, y, w, h = [int(round(v)) for v in box]
    if w <= 0 or h <= 0: return [[] for _ in word]
    crop = (g[max(0, y):y + h, max(0, x):x + w] < 150).astype(np.uint8)
    col = crop.any(0)
    runs, i = [], 0
    while i < len(col):
        if col[i]:
            j = i
            while j < len(col) and col[j]: j += 1
            runs.append([i, j]); i = j
        else: i += 1
    if len(runs) == len(word):
        return [[x + a, y, b - a, h] for a, b in runs]
    ws = [WID.get(c.lower(), 1.0) * (1.25 if c.isupper() else 1.0) for c in word]
    tot = sum(ws); acc = 0.0; out = []
    edges = [a for a, b in runs]
    for c, wd in zip(word, ws):
        a = acc / tot * w; acc += wd; b = acc / tot * w
        if edges:
            e = min(edges, key=lambda e: abs(e - a))
            if abs(e - a) < 0.35 * (b - a) + 2: a = e
        out.append([x + a, y, max(1.0, b - a), h])
    return out


def words_under(S, ocr, W, g=None):
    """The words printed under a staff: recogniser lines whose middle falls in the band below it, letters with places."""
    s = S['s']; y0, y1 = S['ys'][3] + 1.1 * s, S['ys'][3] + 3.8 * s
    toks = []
    for o in ocr:
        bx = o['box']
        if not bx or bx[2] <= 0: continue
        yc = bx[1] + bx[3] / 2.0
        if not (y0 <= yc <= y1): continue
        if bx[0] + bx[2] < S['x0'] - 3 * s or bx[0] > S['x1'] + s: continue
        text = o['text']; ch = o['chars']
        i = 0
        while i < len(text):                               # words: runs without spaces
            if text[i] == ' ': i += 1; continue
            j = i
            while j < len(text) and text[j] != ' ': j += 1
            boxes = [ch[k] for k in range(i, j) if k < len(ch) and ch[k]]
            if boxes:
                wb = [min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[0] + b[2] for b in boxes), max(b[1] + b[3] for b in boxes)]
                wb = [wb[0], wb[1], wb[2] - wb[0], wb[3] - wb[1]]
                lb = letter_boxes(g, wb, text[i:j]) if g is not None else [ch[k] if k < len(ch) else [] for k in range(i, j)]
                toks.append({'w': text[i:j], 'x': wb[0], 'x1': wb[0] + wb[2], 'chars': lb, 'conf': o['conf']})
            i = j
    toks.sort(key=lambda t: t['x'])
    return toks


def sylls_of(tok):
    """A word's syllables with the place each begins: cut at the book's hyphens, else by the rules."""
    w = tok['w']; ch = tok['chars']; out = []
    parts = re.split(r'(-)', w)
    pos = 0
    pieces = []
    for p in parts:
        if p == '-': pos += 1; continue
        if p: pieces.append((pos, p))
        pos += len(p)
    hyph = '-' in w
    for (p0, p) in pieces:
        subs = syllables(p)                 # the book hyphenates only where it must: the rest by the rules
        q = p0
        for sy in subs:
            # the syllable's place: its first vowel if it has one (the notes stand over the vowel), else its first letter
            vi = next((k for k, c in enumerate(sy) if c in VOW), 0)
            bx = ch[q + vi] if q + vi < len(ch) and ch[q + vi] else (ch[q] if q < len(ch) and ch[q] else None)
            x0b = ch[q] if q < len(ch) and ch[q] else bx
            out.append({'t': sy, 'x': bx[0] if bx else tok['x'], 'x0': x0b[0] if x0b else tok['x']})
            q += len(sy)
    if out and w.endswith('-'): out[-1]['t'] += ''
    return out


def initial_box(g, S, toks):
    """The large initial letter of a piece: a tall mark at the staff's head, beside the first words."""
    s = S['s']; L = S['ys']
    xa = int(max(0, S['x0'] - 2.5 * s)); xb = int(toks[0]['x']) if toks else int(S['x0'] + 4 * s)
    ya, yb = int(L[0] + 0.5 * s), int(min(g.shape[0], L[3] + 4.2 * s))
    if xb - xa < s: return None
    reg = (g[ya:yb, xa:xb] < 150).astype(np.uint8)
    reg = cv2.morphologyEx(reg, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(reg, 8)
    best = None
    for j in range(1, n):
        x, y, w, h, a = st[j]
        # an initial stands two lines of text high, its top at about the staff's bottom line (not the clef, on the staff)
        if h >= 2.2 * s and w >= 0.9 * s and y + ya >= L[3] - 0.6 * s and y + ya + h >= L[3] + 2.0 * s:
            if best is None or h > best[3]: best = [x + xa, y + ya, w, h]
    return best


def staff_gabc(S, ocr, W, g=None, initials=None):
    s = S['s']; check = []
    notes = sorted(S['notes'] + [dict(it) for it in S['items'] if it['t'] == 'flat'], key=lambda n: n['x'])   # flats go in where they stand
    for k, n in enumerate(notes):            # a flat belongs with the note it stands before (and that note's syllable)
        if n.get('t') == 'flat':
            nx = next((m for m in notes[k + 1:] if m.get('t') != 'flat'), None)
            if nx is not None and nx['x'] - n['x'] < 2.5 * S['s']: n['x'] = nx['x'] - 0.01
    if S['clef'] == '?': check.append('clef not read')
    toks = words_under(S, ocr, W, g)
    # the first word in small capitals may come in pieces (D  O-MI-NE, M  IT  TENS, UX 1 LI-UM): joined, 1 read as I
    capsy = lambda w: re.fullmatch(r'[A-ZÆŒ1\-]+[.,;:!?]?', w) is not None
    if toks and capsy(toks[0]['w']):
        k = 1
        while k < len(toks) and capsy(toks[k]['w']) and toks[k]['x'] - toks[k - 1]['x1'] < (3.2 if k == 1 and len(toks[0]['w']) == 1 else 1.3) * S['s'] and not re.search(r'[.,;:!?]$', toks[k - 1]['w']):
            k += 1
        if k > 1:
            t0 = toks[0]
            for t in toks[1:k]: t0['w'] += t['w']; t0['chars'] += t['chars']; t0['x1'] = t['x1']
            del toks[1:k]
        if len(toks[0]['w']) > 1: toks[0]['w'] = toks[0]['w'].replace('1', 'I')
        w0 = toks[0]['w']
        if len(w0.replace('-', '')) > 1: toks[0]['w'] = w0[0] + w0[1:].lower()
    if toks:      # HO-ra: the small capitals of the first syllable in lower case
        m0 = re.match(r'^([A-ZÆŒ])([A-ZÆŒ]+)(-?[a-zæœáéíóú].*)$', toks[0]['w'])
        if m0: toks[0]['w'] = m0.group(1) + m0.group(2).lower() + m0.group(3)
    # a piece's large initial: read apart, and joined to the first word (S + ER-VI-TE = Ser-vi-te)
    ib = initials.get(id(S)) if initials else None
    if ib and toks and ib.get('text'):
        t0 = toks[0]; first = t0['w']
        rest = first.lower() if first.replace('-', '').isupper() else first
        t0['w'] = ib['text'] + rest
        t0['chars'] = [[ib['box'][0], ib['box'][1], ib['box'][2], ib['box'][3]]] + t0['chars']
        t0['x'] = ib['box'][0]
    elif ib and not ib.get('text'): check.append('initial letter not read')
    syl = []
    for t in toks:
        clean = re.sub(r'[^\wæœǽÆŒáéíóúýÁÉÍÓÚ\-*.,;:?!¿]', '', t['w'])
        if not clean: continue
        if re.fullmatch(r'[ýỳyYV℣][.]?', clean) and t['x1'] - t['x'] < 1.6 * s:      # the versicle sign
            syl.append({'t': '<sp>V/</sp>.', 'x': t['x'], 'x0': t['x'], 'first': True, 'nonote': True}); continue
        if not re.search(r'[A-Za-zæœÆŒáéíóúýÁÉÍÓÚ]', clean):                    # * : , and the like: with the syllable before
            if syl: syl[-1]['t'] += clean if clean != '*' else ' *'
            continue
        t['w'] = clean
        for k, sy in enumerate(sylls_of(t)):
            sy['first'] = (k == 0); syl.append(sy)
    bars = bars_of(S, notes)
    if notes: bars = [b for b in bars if b['x'] > min(n['x'] for n in notes)]     # strokes before the first note: the initial's
    if not syl:
        if notes: check.append('no words found under the staff')
        return {'clef': S['clef'], 'syl': [], 'gabc': '', 'check': check, 'ys': S['ys'], 'x0': S['x0'], 'x1': S['x1'], 's': S['s'],
                'place': [{'t': '', 'x': S['x0'], 'notes': [[n['x'], n['yc'], n['p']] for n in notes]}], 'bars': bars_of(S, notes),
                'unknown': [[i['x'], i['y'], i['w'], i['h']] for i in S['items'] if i['t'] == '?']}
    # notes to syllables: each note to the last syllable that begins (less a little) at or before it
    starts = [(sy['x'] if ANCHOR == 'vowel' else sy['x0']) - OFF * s for sy in syl]
    for i in range(len(syl) - 1, -1, -1):            # a sign without notes (the versicle) takes none
        if syl[i].get('nonote'): starts[i] = starts[i + 1] if i + 1 < len(syl) else 1e9
    if GAP:
        # between two syllables the notes break at the widest gap near where the next syllable begins
        xs = sorted(n['x'] for n in notes)
        for i in range(1, len(starts)):
            lo, hi = starts[i] - GAP[0] * s, starts[i] + GAP[1] * s
            cand = [(xs[k + 1] - xs[k], (xs[k] + xs[k + 1]) / 2.0) for k in range(len(xs) - 1) if lo <= (xs[k] + xs[k + 1]) / 2.0 <= hi]
            if cand:
                gw, mid = max(cand)
                if gw > 0.9 * s: starts[i] = mid
    groups = [[] for _ in syl]; pre = []
    if DP and 0 < len(syl) <= len(notes):
        # every syllable has at least one note: the notes cut into that many runs, in order, each run beginning as near
        # its syllable's first letter as can be, and no run with a wide gap inside it
        xs = [n['x'] for n in notes]; N, M = len(syl), len(xs)
        anc = [sy['x0'] for sy in syl]
        INF = 1e18
        gapin = [[0.0] * (M + 1) for _ in range(M + 1)]
        for a in range(M):
            g = 0.0
            for b in range(a + 1, M + 1):
                if b - 1 > a: g = max(g, xs[b - 1] - xs[b - 2])
                gapin[a][b] = g
        dp = [[INF] * (M + 1) for _ in range(N + 1)]; bk = [[0] * (M + 1) for _ in range(N + 1)]
        dp[0][0] = 0.0
        for i in range(1, N + 1):
            for j in range(i, M - (N - i) + 1):
                best, arg = INF, 0
                for k in range(i - 1, j):
                    if dp[i - 1][k] >= INF: continue
                    c = dp[i - 1][k] + abs(xs[k] - anc[i - 1] - DP[0] * s) / s + DP[1] * max(0.0, gapin[k][j] - DP[2] * s) / s
                    if c < best: best, arg = c, k
                dp[i][j] = best; bk[i][j] = arg
        j = M
        for i in range(N, 0, -1):
            k = bk[i][j]; groups[i - 1] = notes[k:j]; j = k
        notes_left = []
    else:
        notes_left = notes
    for n in notes_left:
        k = max([i for i, x in enumerate(starts) if x <= n['x']], default=-1)
        if k < 0: pre.append(n)
        else: groups[k].append(n)
    if pre:
        groups[0] = pre + groups[0]
        if not syl[0]['first'] or True: check.append('%d notes before the first syllable' % len(pre))
    # bars between syllables: after the syllable whose notes come before the bar
    out = []
    bi = 0
    for i, sy in enumerate(syl):
        g = ''.join((n['p'] + 'x') if n.get('t') == 'flat' else (n['p'].upper() if n.get('shape') == 'rh' else n['p']) for n in groups[i])
        sep = ' ' if sy['first'] else ''
        out.append(sep + sy['t'].replace('-', '') + '(' + g + ')')
        nxt = starts[i + 1] if i + 1 < len(syl) else 1e9
        last = max([n['x'] for n in groups[i]], default=sy['x0'])
        while bi < len(bars) and bars[bi]['x'] < nxt + 0.3 * s:
            k = bars[bi]['k']
            # the book's thin line through the whole staff between words, where the text has no stop: left out, as
            # GregoBase does (Joseph, 11 Dec 2026: "Remove it"); a full bar after a stop (, ; : . ? !) or * is a bar
            divider = k == ':' and not re.search(r'[,;:.?!*]\s*$', sy['t'])
            if bars[bi]['x'] > last - 0.2 * s and not divider:
                out.append(' (' + k + ')')
            bi += 1
    gabc = '(' + S['clef'] + ')' + ''.join(out)
    if any(sy['t'] and not any(c in VOW for c in sy['t']) for sy in syl): check.append('a syllable without a vowel')
    place = [{'t': sy['t'], 'x': sy['x0'], 'notes': [[n['x'], n['yc'], n['p']] for n in groups[i]]} for i, sy in enumerate(syl)]
    return {'clef': S['clef'], 'syl': [sy['t'] for sy in syl], 'gabc': gabc.strip(), 'check': check,
            'ys': S['ys'], 'x0': S['x0'], 'x1': S['x1'], 's': S['s'], 'place': place, 'bars': bars,
            'unknown': [[i['x'], i['y'], i['w'], i['h']] for i in S['items'] if i['t'] == '?']}


def page_parts(tome, i, d=None):
    """The slow parts of a page: the image, the staves, the words (and the initials read apart)."""
    d = d or pymupdf.open(f'../pdfs/antiphonarium_1862_{tome}.pdf')
    pix = d[i].get_pixmap(dpi=300, colorspace=pymupdf.csGRAY)
    g = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w)
    st = read_page(g)
    if not st: return None
    tmp = os.path.join(tempfile.gettempdir(), f'omr_{tome}_{i}.png'); cv2.imwrite(tmp, g)
    ocr = vocr([tmp])[os.path.basename(tmp)]
    os.remove(tmp)
    # the initials: cut out with a white margin and read in one go
    boxes = {}; crops = []
    for k, S in enumerate(st):
        toks = words_under(S, ocr, g.shape[1], g)
        ib = initial_box(g, S, toks)
        if ib:
            x, y, w, h = ib; m = int(0.6 * S['s'])
            c = np.full((h + 2 * m, w + 2 * m), 255, np.uint8); c[m:m + h, m:m + w] = g[y:y + h, x:x + w]
            f = os.path.join(tempfile.gettempdir(), 'omr_ini_%d_%d.png' % (i, len(crops))); cv2.imwrite(f, cv2.resize(c, None, fx=0.5, fy=0.5))
            crops.append(f); boxes[k] = {'box': ib, 'file': os.path.basename(f)}
    known = INITIALS()
    if crops:
        if known is None:
            r = vocr(crops)
        for k, v in boxes.items():
            if known is not None:      # read once for the whole book against the book's own letters (omr_initials.py)
                e = known.get(f'{tome}/{i:04d}/{k}', {})
                v['text'] = e.get('letter', ''); v['how'] = e.get('how', 'not found')
            else:
                t = ''.join(o['text'] for o in r.get(v['file'], [])).strip()
                v['text'] = t if re.fullmatch(r'[A-ZÆŒ]', t) else ''
        for f in crops: os.remove(f)
    return {'g': g, 'st': st, 'ocr': ocr, 'ini': boxes}


_INI = []
def INITIALS():
    if not _INI:
        f = 'omr_out/initials.json'
        _INI.append(json.load(open(f)) if os.path.exists(f) else None)
    return _INI[0]


def join(P):
    import copy
    return [staff_gabc(S, copy.deepcopy(P['ocr']), P['g'].shape[1], P['g'], {id(S): P['ini'][k]} if k in P['ini'] else None) for k, S in enumerate(P['st'])]


def page(tome, i, d=None, save=True):
    P = page_parts(tome, i, d)
    if not P: return None
    res = join(P)
    if save:
        os.makedirs(f'omr_out/{tome}', exist_ok=True)
        json.dump(res, open(f'omr_out/{tome}/{i:04d}.gabc.json', 'w'), ensure_ascii=False, indent=0, default=lambda o: o.item())
    return res


if __name__ == '__main__':
    tome = sys.argv[1]
    d = pymupdf.open(f'../pdfs/antiphonarium_1862_{tome}.pdf')
    pages = range(len(d)) if sys.argv[2] == 'all' else [int(x) for x in sys.argv[2:]]
    for i in pages:
        r = page(tome, i, d)
        if r and sys.argv[2] != 'all':
            for st in r: print(st['gabc'], st['check'])
