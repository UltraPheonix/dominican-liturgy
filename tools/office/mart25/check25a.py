"""Whether a word read from the Martyrology of 1925 is sure: read alike by both readers, or known; another edition's text of the day serves only as a check"""
import datetime, glob, json, os, re
import read25 as S
R = S.R; A = {}; N = {}
bare = lambda w: re.sub('[^a-z]', '', S.nfd(w.lower().replace('j', 'i').replace('æ', 'e').replace('ǽ', 'e').replace('œ', 'e')))
for f in sorted(glob.glob(R + '/tools/office/b24/orig/20??/*.json')):
    d = json.load(open(f)); B = d.get('b') or {}; k = (datetime.date.fromisoformat(f[-15:-5].replace('/', '-')) + datetime.timedelta(1)).strftime('%m-%d')
    for r in d['h'].get('Prima', []):
        a = B.get(r[0], '')
        if a.startswith('<h>Martyrologium'): A.setdefault(k, set()).update(re.findall(r'[^\W\d_]+', re.sub(r'<h>(.)</h>|<c>(.)</c>', lambda m: m.group(1) or m.group(2), a)))
ALLW = {}
for k, W in A.items(): N[k] = {bare(w): w for w in W}; ALLW.update(N[k])
L = lambda w: S.LEX[w.lower().replace('ǽ', 'æ')]
def core(w): return re.match(r'^(\W*)(.*?)(\W*)$', w).groups()
def sign(k, w):
    """the accent or æ a reader missed, by the same word in the day's other edition, when this word is not known as it stands"""
    a, c, z = core(w); o = N.get(k, {}).get(bare(c)) or ALLW.get(bare(c))
    if not c or L(c) or not o: return w
    o = o[0].upper() + o[1:] if c[0].isupper() else o[0].lower() + o[1:]
    if len(o) == len(c): o = ''.join(('j' if y == 'j' else 'J' if y == 'J' else x) if x in 'iI' else x for x, y in zip(o, c))
    return a + o + z
def ok(k, w, v, t, S_, nx, pv):
    a, c, z = core(w)
    if not c or w in ('I', 'II', '».', '»;', '«', '»', '»,', '('): return True
    if re.search(r'[^\wÀ-ž.,;:!?()«»\-\u2019]', w) or re.search(r'\d', c): return False
    if re.search(r'[.,;:][^\W\d]', c): return False
    b = bare(c)
    if nx:                                                                        # the two halves of a word divided at the line end
        j = c + core(nx)[1]
        if L(j) or bare(j) in ALLW: return True
    if pv and (L(core(pv)[1] + c) or bare(core(pv)[1] + c) in ALLW): return True
    tw = core(t or '')[1]; alike = bare(tw.replace('ze', 'e').replace('z', 'e').replace('ae', 'e')) == b.replace('ae', 'e') or S.nfd(tw) == S.nfd(c)
    if L(c) and (alike or L(c) > 2 and len(c) > 3 or b in N.get(k, {})): return True
    if b in N.get(k, {}) or b in ALLW: return True
    return bool(alike and len(c) > 2 and not re.search(r'[a-z][A-Z]', c))

def signs(k, p):
    """the accents and the æ that the readers missed, by the other edition's word where the letters are the same; a slip typed without accents stays so"""
    W = p.split(' '); long_ = [w for w in W if len(re.findall('[aeiouyáéíóúýæœǽ]', core(w)[1].lower())) > 2]; plain_ = sum(not re.search('[áéíóúýǽ]', w) for w in long_)
    if long_ and plain_ / len(long_) > .6: return p
    out = []
    for w in W:
        a, c, z = core(w); o = N.get(k, {}).get(bare(c)) or ALLW.get(bare(c)); n = c
        if o and c and len(o) == len(c):
            o = ''.join(('j' if y == 'j' else 'J' if y == 'J' else x) if x in 'iI' else x for x, y in zip(o, c)); o = o[0].upper() + o[1:] if c[0].isupper() else o[0].lower() + o[1:]
            if not re.search('[áéíóúýǽ]', c) and re.search('[áéíóúýǽ]', o) and S.nfd(o) == S.nfd(c): n = o
        if not (o and n != c):
            q = re.sub('æ', 'e', c)                                              # persæcutióne, Prǽsidæ: an æ too many
            if c and not L(c) and re.search('æ', c):
                for m in re.finditer('æ', c):
                    y = c[:m.start()] + 'e' + c[m.end():]
                    if bare(y) in N.get(k, {}) and S.nfd(N[k][bare(y)].lower().replace('æ', 'E').replace('ǽ', 'E')) == S.nfd(y.lower().replace('æ', 'E').replace('ǽ', 'E')): n = y; break
        out.append(a + n + z)
    return ' '.join(out)
