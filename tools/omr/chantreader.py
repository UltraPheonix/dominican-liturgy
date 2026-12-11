#!/usr/bin/env python3
"""chantreader — the chants of the 1862 Dominican Antiphonarium that GregoBase does not have, read from the scans.

Joseph, 11 Dec 2026: the site may use the chants GregoBase already has (any Dominican book); the reader is only for the
ones it lacks. So, for each tome:

  1. every page is read (omr_read.py: staves, clefs, notes; omr_words.py: the words, the syllables, the bars);
  2. the staves are put together into pieces: a piece begins at a large initial and runs, across staves and pages,
     to the next one; its heading (Ant. j. t. 8., Ad Magnif., R. iv. …) is the small text left of its first staff;
  3. each piece is looked for in GregoBase's Dominican books (gb_op.json: the 1862 Antiphonarium, the 1933
     Antiphonarium, the 1936 Matutinum, the 1949 Completorium, the 1950 Graduale, the 1913 Processionarium, the 1965
     Holy Week) by its first words and its notes; found = left alone;
  4. every piece not found is written out as a GABC draft, with a picture of its staves from the scan, and listed in
     report.html, where it is drawn as chant beside the scan for checking. Nothing is called checked until Joseph
     (or someone) has compared it with the scan.

usage:  python3 chantreader.py t1            (both: t1 then t2)
        python3 chantreader.py t1 150 200    (a range of pdf pages, 0-based, for a quick look)
Output: chants/<tome>/pieces.json, chants/<tome>/new/*.gabc, chants/<tome>/img/*.jpg, chants/report.html
"""
import sys, os, re, json, difflib, unicodedata, html, time
import numpy as np, cv2, pymupdf
import omr_words as OW

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'chants')
GB = json.load(open(os.path.join(HERE, 'gb_op.json')))


def norm(t):
    t = unicodedata.normalize('NFD', (t or '').lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    t = t.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i').replace('v', 'u')
    return re.sub(r'[^a-z ]', '', t)


def gabc_text_notes(g):
    """The words (normalised) and the pitch letters of a GABC."""
    g = re.sub(r'<[^>]*>', '', g or '')
    words, notes = [], []
    for syl, n in re.findall(r'([^()]*)\(([^)]*)\)', g):
        if re.fullmatch(r'\s*[cf]b?[1-4]\s*', n): continue
        n = re.sub(r'[a-mA-M][xy#]', '', n); n = re.sub(r'\[[^\]]*\]', '', n)
        notes.append(''.join(c.lower() for c in n if c.lower() in 'abcdefghijklm'))
        words.append(syl)
    text = norm(''.join(w if not w.startswith(' ') else ' ' + w.strip() for w in words))
    return ' '.join(text.split()), ''.join(notes)


# GregoBase, prepared once: first words and notes of every Dominican chant
GBX = []
for x in GB:
    t, n = gabc_text_notes(x['gabc'])
    if not t: continue
    GBX.append({'id': x['id'], 'book': x['book'], 'page': x['page'], 'inc': x['inc'], 'text': t, 'w3': ' '.join(t.split()[:3]), 'notes': n})


# an index for speed: each of a chant's first four words -> the GregoBase chants that have it there
GBI = {}
for x in GBX:
    for w in x['text'].split()[:4]: GBI.setdefault(w, set()).add(id(x))
GBID = {id(x): x for x in GBX}


def notes_agree(a, b):
    """How much of the shorter run of notes is found, in order, in the longer (0..1)."""
    if not a or not b: return 0.0
    s, l = (a, b) if len(a) <= len(b) else (b, a)
    m = difflib.SequenceMatcher(None, l, s, autojunk=False)
    return sum(t.size for t in m.get_matching_blocks()) / float(len(s))


def find_in_gb(text, notes):
    """The GregoBase chant this piece is, if any: same first words (nearly) and mostly the same notes."""
    w = text.split(); w3 = ' '.join(w[:3])
    if len(w) < 2: return None
    best = None
    cand = set()
    for ww in w[:4]: cand |= GBI.get(ww, set())
    for x in (GBID[c] for c in cand):
        r = difflib.SequenceMatcher(None, w3, x['w3']).ratio()
        if r < 0.8 and len(w3) > 4:      # the initial letter missed: the rest of the words
            r = max(r, difflib.SequenceMatcher(None, w3[1:], x['w3'][1:]).ratio() - 0.05)
        if r < 0.8: continue
        a = notes_agree(notes[:60], x['notes'][:60])
        sc = 0.5 * r + 0.5 * a
        if a >= 0.75 and (best is None or sc > best[0]): best = (sc, x, r, a)
    return best


def heading_of(P, S):
    """The small print left of a staff (Ant. j. t. 8., Ad Magnif., R. iv. …)."""
    s = S['s']; L = S['ys']; out = []
    for o in P['ocr']:
        b = o['box']
        if not b: continue
        if b[0] + b[2] <= S['x0'] + 0.5 * s and L[0] - 1.5 * s <= b[1] + b[3] / 2.0 <= L[3] + 1.5 * s:
            out.append((b[1], o['text']))
    return ' '.join(t for _, t in sorted(out))


def body(g):
    """A staff's GABC without its opening clef."""
    return re.sub(r'^\(([cf]b?[1-4]|\?)\)\s*', '', g or '').strip()


def run(tome, a=None, b=None):
    d = pymupdf.open(os.path.join(HERE, '..', 'pdfs', f'antiphonarium_1862_{tome}.pdf'))
    os.makedirs(os.path.join(OUT, tome, 'new'), exist_ok=True); os.makedirs(os.path.join(OUT, tome, 'img'), exist_ok=True)
    pieces, cur = [], None
    rng = range(a if a is not None else 0, (b + 1) if b is not None else len(d))
    t0 = time.time()
    for i in rng:
        P = OW.page_parts(tome, i, d)
        if not P: continue
        res = OW.join(P)
        margin = min(S['x0'] for S in P['st'])
        for k, (S, st) in enumerate(zip(P['st'], res)):
            # a piece's first staff is set in (its heading and initial stand in the margin), or has an initial
            starts = k in P['ini'] or S['x0'] > margin + 4 * S['s']
            if starts or cur is None:
                cur = {'tome': tome, 'pdf_page': i + 1, 'staves': [], 'heading': heading_of(P, S), 'clef': st['clef'],
                       'gabc': '(' + st['clef'] + ') ', 'check': [], 'initial': (P['ini'].get(k) or {}).get('text', '')}
                if starts and not cur['initial']: cur['check'].append('initial letter not read')
                pieces.append(cur)
            elif st['clef'] != cur['clef'] and st['clef'] != '?':
                cur['gabc'] += ' (' + st['clef'] + ') '; cur['clef'] = st['clef']        # a change of clef
            cur['gabc'] += body(st['gabc']) + ' '
            cur['staves'].append([i, k, [float(v) for v in S['ys']], int(S['x0']), int(S['x1']), float(S['s'])])
            cur['check'] += [c for c in st['check'] if c not in cur['check']]
        print(tome, 'page', i + 1, 'pieces', len(pieces), '%.0fs' % (time.time() - t0), flush=True)
    # look each piece up in GregoBase; write out the ones it lacks
    new = 0
    for n, p in enumerate(pieces):
        p['gabc'] = re.sub(r'\s+', ' ', p['gabc']).strip()
        text, notes = gabc_text_notes(p['gabc'])
        p['text'] = text; p['n_notes'] = len(notes)
        if len(notes) < 3:
            p['status'] = 'no chant'; continue
        f = find_in_gb(text, notes)
        if f:
            p['status'] = 'in GregoBase'; p['gregobase'] = {'id': f[1]['id'], 'book': f[1]['book'], 'page': f[1]['page'], 'incipit': f[1]['inc'],
                                                            'words': round(f[2], 2), 'notes': round(f[3], 2)}
            continue
        p['status'] = 'new'; new += 1
        name = '%04d_%s' % (n, re.sub(r'[^a-z]+', '_', ' '.join(text.split()[:3]))[:40])
        p['file'] = name
        hdr = ['name:' + ' '.join(text.split()[:4]).capitalize() + ';',
               'book:Antiphonarium Sacri Ordinis Praedicatorum (Jandel), 1862, %s, pdf page %d;' % ('pars prima' if tome == 't1' else 'pars secunda', p['pdf_page']),
               'commentary:%s;' % p['heading'].replace(';', ','), 'transcriber:chant reader (draft, not yet checked against the scan);', '%%']
        open(os.path.join(OUT, tome, 'new', name + '.gabc'), 'w').write('\n'.join(hdr) + '\n' + p['gabc'] + '\n')
        # the piece's staves from the scan, one under another
        crops = []
        for (pi, k, ys, x0, x1, s) in p['staves']:
            pix = d[pi].get_pixmap(dpi=200, colorspace=pymupdf.csGRAY)
            g = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w); z = 200 / 300.0
            y0 = int((ys[0] - 2.4 * s) * z); y1 = int((ys[3] + 3.8 * s) * z)
            xa = max(0, int((x0 - 3 * s) * z)); xb = min(g.shape[1], int((x1 + s) * z))
            crops.append(cv2.copyMakeBorder(g[max(0, y0):y1, xa:xb], 0, 0, 0, max(0, 1500 - (xb - xa)), cv2.BORDER_CONSTANT, value=255)[:, :1500])
        if crops: cv2.imwrite(os.path.join(OUT, tome, 'img', name + '.jpg'), np.vstack(crops), [cv2.IMWRITE_JPEG_QUALITY, 75])
    json.dump(pieces, open(os.path.join(OUT, tome, 'pieces.json'), 'w'), ensure_ascii=False, indent=0)
    print(tome, 'pieces', len(pieces), 'in GregoBase', sum(1 for p in pieces if p['status'] == 'in GregoBase'), 'new', new, flush=True)


def report():
    """report.html: the counts, then every new piece with the scan and the reader's chant drawn beside it."""
    rows, counts = [], {}
    for tome in ('t1', 't2'):
        f = os.path.join(OUT, tome, 'pieces.json')
        if not os.path.exists(f): continue
        for p in json.load(open(f)):
            counts[(tome, p['status'])] = counts.get((tome, p['status']), 0) + 1
            if p['status'] == 'new': rows.append(p)
    h = ['<!doctype html><meta charset=utf-8><title>chantreader: chants not in GregoBase</title>',
         '<style>body{font:16px Georgia,serif;margin:24px;max-width:1100px;color:#111}h1{font-weight:normal}.p{border-top:1px solid #ccc;padding:14px 0}'
         '.meta{color:#666;font-size:14px}.chk{color:#c05000;font-size:14px}img{max-width:100%;border:1px solid #eee}pre{white-space:pre-wrap;font-size:12px;background:#f6f6f6;padding:6px}'
         '.c svg{display:block}</style>',
         '<h1>Chants of the 1862 Antiphonarium not in GregoBase</h1>',
         '<p>' + ' · '.join('%s %s: %d' % (t, s, n) for (t, s), n in sorted(counts.items())) + '</p>',
         '<p class=meta>Each piece: the scan (above) and the chant as the reader wrote it (below). Drafts: nothing here is checked yet.</p>']
    for n, p in enumerate(rows):
        h.append('<div class=p><b>%s</b> <span class=meta>%s · pdf page %d · %s</span>' % (
            html.escape(' '.join(p['text'].split()[:6])), p['tome'], p['pdf_page'], html.escape(p['heading'])))
        if p['check']: h.append('<div class=chk>to check: %s</div>' % html.escape('; '.join(p['check'])))
        h.append('<img loading=lazy src="%s/img/%s.jpg"><div class=c data-g="%s"></div><pre>%s</pre></div>' % (
            p['tome'], p['file'], html.escape(p['gabc'], quote=True), html.escape(p['gabc'])))
    h.append('<script src="exsurge.min.js"></script><script>'
             'var q=[].slice.call(document.querySelectorAll(".c"));function nx(){var e=q.shift();if(!e)return;try{'
             'var c=new exsurge.ChantContext(exsurge.TextMeasuringStrategy.Canvas);c.setGlyphScaling(1/16);c.setFont("Georgia, serif",19);c.textStyles.dropCap.size=48;'
             'var g=e.getAttribute("data-g").replace(/\\(\\?\\)/g,"");var m=exsurge.Gabc.createMappingsFromSource(c,g);var s=new exsurge.ChantScore(c,m,true);'
             's.performLayoutAsync(c,function(){s.layoutChantLines(c,1000);e.innerHTML=s.createSvg(c);setTimeout(nx,0)});}catch(err){e.textContent="(could not draw: "+err+")";setTimeout(nx,0)}}nx();</script>')
    open(os.path.join(OUT, 'report.html'), 'w').write('\n'.join(h))
    print('report', os.path.join(OUT, 'report.html'), len(rows), 'new pieces')


if __name__ == '__main__':
    tomes = ['t1', 't2'] if len(sys.argv) < 2 or sys.argv[1] == 'all' else [sys.argv[1]]
    a = int(sys.argv[2]) if len(sys.argv) > 3 else None; b = int(sys.argv[3]) if len(sys.argv) > 3 else None
    for t in tomes: run(t, a, b)
    report()
