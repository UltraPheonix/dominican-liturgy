"""The raw page readings of the Breviarium S.O.P. 1924 (b24pages/breviarium_1924/pNNNN.json: the laptop reader's blocks in
reading order) as one stream of blocks, each with its pdf page, for the places where the labels lack something or label it
wrongly (16 Dec 2026).

  - running heads and pictures are left out;
  - pdf 89 and 90 are second, worse scans of book pp. 13 and 12 (pdf 91 and 88): left out;
  - the text is cleaned as the labels are (src24.clean: words broken at a line end joined, the flex written †) and Joseph's
    eye-check answers for that pdf page are applied (src24.apply_eye).

book(pdf) gives the printed page number: pdf 78-89 -> pp. 2-13, pdf 91 on -> p. pdf-78 (pdf 134 = p. 56, pdf 293 = p. 215);
the Rubricae generales (pdf <= 72) carry bracketed numbers and are cited by their own § and page.
"""
import json, os, re
import src24
PAGES = os.environ.get('B24PAGES', '/home/claude/b24pages/breviarium_1924')
DUP = {89, 90, 767, 768, 769}          # 767: p. 689 under a pasted leaf (its text: fix/t1909.json "766.5"); 768, 769: the same leaf scanned again

def book(pg):
    if pg == 77: return 1           # p. 1, "PSALTERIUM DAVID" (advent helper 16 Dec 2026: opening() cited "pdf 77")
    if 78 <= pg <= 89: return pg - 76
    # f1c, 17 Dec 2026, from the running heads (the reader's Page-header, every page; pdf 829 seen on the image = p. 749):
    # pdf 768-769 are second scans of pp. 688-689 (pdf 766-767); pp. 868-869, 928-929 and 936-937 are missing from the scan
    if 768 <= pg <= 947: return pg - 80
    if 948 <= pg <= 1005: return pg - 78
    if 1006 <= pg <= 1011: return pg - 76
    if 1012 <= pg <= 1087: return pg - 74           # pdf 1036-1087: every running head read (38 pages, 17 Dec 2026)
    if pg >= 91: return pg - 78          # pdf 91-767 (running heads); pdf 1036 on: NOT verified (the Saints: sancti24.book)
    return None

_PH = None
def pnum(pg):
    """the page number as printed in the running head (tools/check/data/pagehead1924.json, '2*' for the Commons), else book()"""
    global _PH
    if _PH is None:
        f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'check', 'data', 'pagehead1924.json')
        _PH = json.load(open(f))['pages'] if os.path.exists(f) else {}
    v = _PH.get(str(pg))
    if v and pg >= 1898: return v          # starred pages of the Commons (pdf 1902 = p. 2*)
    return str(book(pg))

def geometric(bl, split=None):
    """the page's blocks in reading order by their place on the page: the reader's own order is sometimes wrong where a
    column ends in a heading (pdf 250: the Sext hymn of the left column read after the right column). Two columns: the page
    is cut into bands at any block that spans both columns; in each band the left column, then the right, top to bottom."""
    body = [b for b in bl if b.get('category') not in ('Page-header', 'Picture', 'Page-footer')]
    if not body: return bl
    lo = min(b['bbox'][0] for b in body); W = max(b['bbox'][2] for b in body) - lo     # scans differ in scale
    xr = [b['bbox'][0] for b in body if b.get('category') == 'Text' and b['bbox'][0] > lo + 0.4 * W and len(b.get('text', '').strip()) > 2] or \
        [b['bbox'][0] for b in body if b.get('category') == 'Text' and b['bbox'][0] > lo + 0.4 * W]          # (a stain read as "I" between the columns is not the right column: pdf 1541)
    if not xr: return sorted(bl, key=lambda b: b['bbox'][1])
    split = split or min(xr) - 10                                  # where the right column begins
    # a block over both columns, or a heading centred on the gutter ("APPENDIX", pdf 285)
    full = lambda b: (b['bbox'][0] < split - 0.15 * W and b['bbox'][2] > split + 0.04 * W) or \
        (b.get('category') == 'Section-header' and abs((b['bbox'][0] + b['bbox'][2]) / 2 - split) < 0.12 * W
         and b['bbox'][0] < split + 0.01 * W and b['bbox'][2] > split)   # ("Duplex" at the left of the right column is not one: pdf 1476, 1800)
    out = []; band = []
    def flush():
        L = sorted([b for b in band if b['bbox'][0] < split], key=lambda b: b['bbox'][1])
        R = sorted([b for b in band if b['bbox'][0] >= split], key=lambda b: b['bbox'][1])
        out.extend(L + R); band.clear()
    for b in sorted(bl, key=lambda b: b['bbox'][1]):
        if full(b): flush(); out.append(b)
        else: band.append(b)
    flush()
    return out

_VOC = None
def vocab():
    """the words of the whole book as read (lower case), to tell a drop capital set apart ("E cce", "C ónditor") from a word
    of one letter ("A solis ortu", "E sursum")"""
    global _VOC
    if _VOC is None:
        _VOC = {}
        for f in os.listdir(PAGES):
            if not f.endswith('.json'): continue
            try: bl = json.loads(open(os.path.join(PAGES, f), encoding='utf-8').read(), strict=False)
            except ValueError: continue
            for b in bl:
                for w in re.findall(r'[^\W\d_]+', b.get('text', '')): _VOC[w.lower()] = _VOC.get(w.lower(), 0) + 1
    return _VOC

def dropcap(t):
    m = re.match(r'^([A-Z]) ([a-zæœáéíóúýǽ][^\W\d_]*)(.*)$', t, re.S)
    if m and vocab().get((m.group(1) + m.group(2)).lower(), 0) >= max(5, 10 * vocab().get(m.group(2), 0)):
        return m.group(1) + m.group(2) + m.group(3)
    return t

_RAW = {}
def page(pg):
    """the blocks of one pdf page: [{'pg', 'cat', 't', 'x'}]"""
    if pg in _RAW: return _RAW[pg]
    out = []
    p = os.path.join(PAGES, 'p%04d.json' % pg)
    if pg not in DUP and os.path.exists(p):
        raw = open(p, encoding='utf-8').read()
        try: J = json.loads(raw, strict=False)
        except ValueError:      # SHARED (f1b, 16 Dec 2026): a line break whose n the reader lost ("qui\\egréssus", pdf 841;
            J = json.loads(re.sub(r'\\(?![\\"/bfnrtu])', r'\\n', raw), strict=False)   # "delí-\\cta", pdf 906): read as the line break
        for b in geometric(J):
            if b.get('category') in ('Page-header', 'Picture', 'Page-footer', 'Table') or not b.get('text', '').strip(): continue      # Table: the library's stamp (pdf 111)
            used = []
            t = src24.apply_eye(dropcap(src24.clean(b['text'])), pg, pg, used)
            t = re.sub(r'^(#+ *)?FERÍA\b', r'\1FERIA', t)          # "FERÍA QUARTA" (p. 800, pdf 880)
            t = re.sub(r'\. -- (?=[A-ZÆŒ])', '. — ', t)      # the dash of a repeated half of a responsory (pdf 479)
            out.append({'pg': pg, 'cat': b['category'], 't': t, 'x': b['bbox'][0], 'eye': used})
    _RAW[pg] = out
    return out

def blocks(a, b):
    out = []
    for pg in range(a, b + 1):
        out.extend(page(pg))
        for v, x in T09.items():          # a page missing from the scan: the 1909 text (Joseph's ruling), under its own number for cite()
            if x['after'] == pg < b: out.extend({'pg': float(v), 'cat': c, 't': t, 'x': 0, 'eye': None} for c, t in x['blocks'])
    return out

# fix/t1909.json: {"947.5": {"after": 947, "cite": ..., "blocks": [[category, text]]}} : the text of pages missing from the 1924 scan, from the Breviary of 1909
T09 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 't1909.json'), encoding='utf-8'))

# fix/t1962.json: the Offices of 1954 that the book of 1924 does not have, from the 1962 Breviary (Joseph's ruling), read on its page images
T62 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 't1962.json'), encoding='utf-8'))
for _k, _x in T62.items(): T09[_x['key']] = {'after': None, 'cite': _x['cite'], 'blocks': [], 'own': True}

def cite(pages, machine=True):
    pages = sorted(set(p for p in pages if p))
    if not pages: return ''
    own = [T09[str(p)]['cite'] for p in pages if T09.get(str(p), {}).get('own')]          # texts of the 1962 Breviary: their own source
    pages = [p for p in pages if not T09.get(str(p), {}).get('own')]
    if own: return '; '.join(([cite(pages, machine)] if pages else []) + own)
    v9 = [T09[str(p)]['cite'] for p in pages if str(p) in T09]; pages = [p for p in pages if str(p) not in T09]
    if v9: return '; '.join(([cite(pages, False)] if pages else []) + v9) if pages else 'Brev. S.O.P. 1924, ' + '; '.join(v9)
    def one(r):
        a, b = r
        bp = book(a), book(b)
        pdf = 'pdf %d' % a if a == b else 'pdf %d-%d' % (a, b)
        if bp[0] is None: return pdf
        return ('p. %s' % pnum(a) if a == b else 'pp. %s-%s' % (pnum(a), pnum(b))) + ' (' + pdf + ')'
    rs = []
    for p in pages:
        if rs and p == rs[-1][1] + 1: rs[-1][1] = p
        else: rs.append([p, p])
    s = 'Brev. S.O.P. 1924, ' + '; '.join(one(r) for r in rs)
    return s + (' — machine reading, not yet checked against the book' if machine else '')

def find(a, b, start, end=None, incl_end=True, after=0):
    """the blocks from the first whose text matches start (regex) to the first after it matching end; None if absent"""
    bl = blocks(a, b)
    i = next((k for k, x in enumerate(bl) if k >= after and re.search(start, x['t'])), None)
    if i is None: return None
    if end is None: return bl[i:i + 1]
    j = next((k for k in range(i + 1, len(bl)) if re.search(end, bl[k]['t'])), None)
    if j is None: return None
    return bl[i:j + 1] if incl_end else bl[i:j]
