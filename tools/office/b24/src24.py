"""The 1924 sources for the assembler (Joseph, 16 Dec 2026): the laptop's labelled units of the Breviarium S.O.P. 1924, with
Joseph's eye-check answers applied, and the text exactly as machine-read except:
  - words broken at a line end joined (labels24.clean), markdown marks dropped;
  - the flex mark, which the reader gives as "ᾧ", "ᾗ" or "&" between words, written †;
  - a word Joseph read on the page (eyecheck_breviarium_1924.jsonl: page, dots = the reader's word, chosen = the word on the
    page, ctx = the words around it) replaces the reader's word in a unit printed on that page, where the words around agree.
Every piece keeps its unit file and pdf pages, so that it can be cited and marked "machine reading, not yet checked".
"""
import json, os, re, glob, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.environ.get('LABELS', '/home/claude/labels')
EYE = os.environ.get('EYECHECK', '/mnt/user-data/uploads/Desktop/overnight/results/eyecheck_breviarium_1924.jsonl')
import labels24 as L24

def plain(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower().replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i')

FLEX = re.compile(r'(?<=\S) [ᾧᾗ&†ζð\u0303] (?=\S)')   # the reader's ways of reading the flex mark (16 Dec 2026: ζ, ð, a lone tilde too)
def clean(t):
    t = re.sub(r'(?<=[^\W\d_])-(?=[a-zæœáéíóúýǽ])', '', L24.clean(t))     # a line-end hyphen kept inside the word ("Dó-mino", p. 149)
    return FLEX.sub(' † ', t)

_EYE = None
def eyecheck():
    global _EYE
    if _EYE is None:
        _EYE = []
        if os.path.exists(EYE):
            for l in open(EYE, encoding='utf-8'):
                try: x = json.loads(l)
                except ValueError: continue
                if x.get('book') == 'breviarium_1924' and x.get('chosen') and x.get('dots'): _EYE.append(x)
    return _EYE

WORD = re.compile(r'[^\W\d_]+')
def apply_eye(text, page_lo, page_hi, used):
    """replace the reader's word by the word read on the page, where the context agrees (one word either side)"""
    for x in eyecheck():
        if not (page_lo <= int(x['page']) <= page_hi) or x['dots'] == x['chosen']: continue
        cw = WORD.findall(x['ctx']); i = next((k for k, w in enumerate(cw) if w == x['dots']), None)
        if i is None: continue
        before = plain(cw[i - 1]) if i > 0 else None; after = plain(cw[i + 1]) if i + 1 < len(cw) else None
        ws = list(WORD.finditer(text))
        for k, m in enumerate(ws):
            if m.group(0) != x['dots']: continue
            okb = bool(before) and k > 0 and plain(ws[k - 1].group(0)) == before
            oka = bool(after) and k + 1 < len(ws) and plain(ws[k + 1].group(0)) == after
            if not (okb or oka): continue          # at least one neighbour agrees (the other may be a word the reader split)
            text = text[:m.start()] + x['chosen'] + text[m.end():]
            used.append('%s p.%s: %s -> %s' % (x.get('id'), x['page'], x['dots'], x['chosen']))
            break
    return text

_UNITS = {}
def unit(d, name):
    """a labelled unit: blocks [(label, text)] cleaned, eye-check applied; None if absent"""
    key = (d, name)
    if key in _UNITS: return _UNITS[key]
    p = os.path.join(LAB, d, name if name.endswith('.json') else name + '.json')
    if not os.path.exists(p): _UNITS[key] = None; return None
    x = json.load(open(p, encoding='utf-8'))
    if 'blocks' not in x: _UNITS[key] = None; return None
    used = []
    a, b = x['pages']
    x['bl'] = [(bk[0], apply_eye(clean(bk[2]), a, b, used)) for bk in x['blocks']]
    x['file'] = os.path.relpath(p, LAB); x['eye'] = used
    x['cite'] = 'Brev. S.O.P. 1924, pdf p%s %d%s — machine reading, not yet checked against the book' % ('p.' if a != b else '.', a, '-%d' % b if a != b else '')
    _UNITS[key] = x
    return x

def units(d):
    out = []
    for f in sorted(glob.glob(os.path.join(LAB, d, '*.json'))):
        u = unit(d, os.path.basename(f))
        if u: out.append(u)
    return sorted(out, key=lambda u: u['pages'][0])
