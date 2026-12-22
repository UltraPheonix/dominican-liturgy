"""Note heads of a Processionarium O.P. 1913 staff (scan 1913, pdf = printed + 16) as gabc letters, left
to right (stacked heads read bottom-up), to compare a gabc with the page; every difference is then checked by eye on the
grid (tools/proc/grid.py). usage: heads.py PRINTEDPAGE [STAFF]   (needs grid.py's cache: run grid.py PAGE -1 first)
cmp mode: heads.py cmp PAGE:STAFF[,PAGE:STAFF...] GABCFILE  -> aligned diff of the page's heads vs the gabc's notes.
(Mass helper C, 3 Dec 2026.) Heads only: ligatures (porrectus, oblique clivis) give their ends only, rhombi may merge."""
class Bars:
    def __contains__(self, x): return isinstance(x, str) and x[:1] in ',;:'
import sys, os, re, difflib, subprocess, numpy as np
from scipy import ndimage as ndi
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/pdfomr')
from m39app import staves
def page(pp):
    c = '/tmp/qc/out/proc2/gt/proc_%d.npy' % (pp + 16)
    if not os.path.exists(c): subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grid.py'), str(pp), '-1'], check=True, stdout=subprocess.DEVNULL)
    return np.load(c)
def barkind(grp, L, y0, s):
    top = min(b[2] for b in grp) + y0; bot = max(b[2] + b[1] for b in grp) + y0
    a = 1 + (L[3] - bot) / (s / 2); z = 1 + (L[3] - top) / (s / 2)   # staff positions: 1 = bottom line ... 7 = top line
    n = z - a
    if os.environ.get('BH'): return '[%.1f-%.1f]' % (a, z)
    if n > 5: return ':'
    if z > 6.5: return ';6'
    if a <= 2.6 and z >= 5.5: return ';'
    if z >= 5.5: return ';3'
    if z >= 4.5: return ';4'
    if z >= 3.5: return ';1'
    return ';2'
def heads(g, L):
    s = (L[3] - L[0]) / 3; y0 = int(L[0] - 1.6 * s); y1 = int(L[3] + 1.25 * s)
    B = g[y0:y1] < 170
    # remove staff lines: keep pixels whose vertical run is longer than a line's thickness
    lab = B.copy(); H = B.shape[0]
    run = np.zeros(B.shape, int)
    for x in range(B.shape[1]):
        col = B[:, x]; i = 0
        while i < H:
            if col[i]:
                j = i
                while j < H and col[j]: j += 1
                run[i:j, x] = j - i; i = j
            else: i += 1
    C = B & (run > s * 0.2)
    C = ndi.binary_fill_holes(ndi.binary_closing(C, structure=np.ones((5, 5))))
    k = max(3, int(s * 0.32))
    C = ndi.binary_opening(C, structure=np.ones((k, k)))
    lb, n = ndi.label(C); out = []
    hw = s * 0.5   # a head is about half a staff space wide and high in this book
    for idx, sl in enumerate(ndi.find_objects(lb)):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        if w < s * 0.36 or w > s * 2.2 or h > s * 1.9: continue
        xa = max(0, sl[1].start - 70); xb = min(B.shape[1], sl[1].stop + 70)
        prof = (g[y0:y1, xa:xb] < 140).mean(1); LL = []
        for yl in L:   # the staff lines near this head (the page is not quite flat)
            a0 = int(yl - y0 - 9); seg = prof[a0:a0 + 19]; LL.append(a0 + int(np.argmax(seg)) + y0)
        sp = (LL[3] - LL[0]) / 3
        M = lb[sl] == idx + 1; nw = max(1, int(round(w / hw)))
        for c in range(nw):   # side-by-side heads (a clivis drawn touching): one slice each
            S = M[:, int(c * w / nw):int((c + 1) * w / nw)]
            rows = np.where(S.any(1))[0]
            if not len(rows): continue
            top, bot = rows[0], rows[-1] + 1; hh = bot - top
            nh = max(1, int(round(hh / hw)))   # stacked heads (a pes): read bottom-up
            for t in range(nh):
                yc = sl[0].start + bot - (t + 0.5) * hh / nh + y0
                pos = round((LL[3] - yc) / (sp / 2))
                x1 = int(sl[1].start + (c + 1) * w / nw); yb = int(sl[0].start + bot)
                # a stem going down from the head's right edge (virga): a long thin vertical run just below the head
                col = run[yb:min(run.shape[0], yb + int(s * 0.8)), max(0, x1 - 4):x1 + 4]
                stem = bool(col.size) and (col > s * 0.22).any(1).mean() > 0.75 and t == 0
                out.append((sl[1].start + (c + 0.5) * w / nw, pos, w / nw, stem))
    # bars: thin vertical strokes (from the raw image, staff lines kept out by the run length)
    V = B & (run > s * 0.6); lv, nv = ndi.label(V); bars = []
    for sl in ndi.find_objects(lv):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        if w > s * 0.35 or h < s * 0.95: continue
        x = (sl[1].start + sl[1].stop) / 2
        if any(abs(o[0] - x) < s * 0.45 for o in out): continue   # a note's stem
        bars.append((x, h, sl[0].start))
    bars.sort(); G = []
    for b in bars:
        if G and b[0] - G[-1][-1][0] < s * 0.75: G[-1].append(b)
        else: G.append([b])
    # the staff's extent (its lines dark across): bars outside it are the page frame
    rows = [int(round(y - y0)) for y in L]
    dark = np.array([sum(B[max(0, r - 3):r + 4, x].any() for r in rows) >= 3 for x in range(B.shape[1])])
    xs = np.where(dark)[0]; xmin, xmax = (xs[0], xs[-1]) if len(xs) else (0, B.shape[1])
    bars = []
    for grp in G:
        x = sum(b[0] for b in grp) / len(grp); h = max(b[1] for b in grp)
        if x < xmin + s * 0.3 or x > xmax - s * 0.2: continue
        kind = barkind(grp, L, y0, s)   # G28 De signorum usu: C (half) ~2 spaces, D (quarter) shorter
        xs2 = sorted(set(round(b[0] / 4) for b in grp))
        if kind == ':' and len(grp) > 1 and (max(b[0] for b in grp) - min(b[0] for b in grp)) > s * 0.2: kind = '::'
        bars.append((x, kind + ('%.1f' % (h / s) if os.environ.get('BH') else ''), 0))
    out = [o for o in out if xmin - s < o[0] < xmax + s]
    out += [(x, k, -1, False) for x, k, _ in bars]
    out.sort(key=lambda a: (round(a[0] / (s * 0.3)), a[1] if isinstance(a[1], int) else 99))
    return out, s
def letters(pp, si):
    g = page(pp); st = staves(g); L = st[si]; hs, s = heads(g, L)
    return [(int(x), p if isinstance(p, str) else (chr(ord('d') + p) if 0 <= p + 3 < 26 else '?')) for x, p, w, v in hs], s
def letters_v(pp, si):
    g = page(pp); st = staves(g); L = st[si]; hs, s = heads(g, L)
    return [(int(x), p if isinstance(p, str) else (chr(ord('d') + p) if 0 <= p + 3 < 26 else '?'), v) for x, p, w, v in hs], s
def gnotes(path, bars=False):
    t = open(path, encoding='utf8').read(); t = t.split('%%', 1)[-1]
    seq = []
    for grp in re.findall(r'\(([^)]*)\)', t):
        if re.match(r'^[cf]b?[1-4]$', grp): continue
        g2 = re.sub(r'\[[^\]]*\]', '', grp)
        if bars and g2.strip() in (';', ':', '::', ',', ';1', ';2', ';3', ';4', ';5', ';6', "'"): seq.append(g2.strip()); continue
        for m in re.finditer(r'([a-mA-M])', g2): seq.append(m.group(1).lower())
    return seq
def align(a, b):
    """global alignment (edit distance), opcodes like difflib"""
    n, m = len(a), len(b); D = np.zeros((n + 1, m + 1), int); D[:, 0] = range(n + 1); D[0, :] = range(m + 1)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i, j] = min(D[i - 1, j] + 1, D[i, j - 1] + 1, D[i - 1, j - 1] + (a[i - 1] != b[j - 1]))
    i, j, ops = n, m, []
    while i or j:
        if i and j and D[i, j] == D[i - 1, j - 1] + (a[i - 1] != b[j - 1]): ops.append(('equal' if a[i - 1] == b[j - 1] else 'replace', i - 1, i, j - 1, j)); i -= 1; j -= 1
        elif i and D[i, j] == D[i - 1, j] + 1: ops.append(('delete', i - 1, i, j, j)); i -= 1
        else: ops.append(('insert', i, i, j - 1, j)); j -= 1
    ops.reverse(); out = []
    for o in ops:
        if out and out[-1][0] == o[0] and out[-1][2] == o[1] and out[-1][4] == o[3]: out[-1] = (o[0], out[-1][1], o[2], out[-1][3], o[4])
        else: out.append(o)
    return out
def syl_at(path, k):
    """the gabc syllable holding note number k"""
    t = open(path, encoding='utf8').read().split('%%', 1)[-1]; n = 0
    for m in re.finditer(r'([^()\s]*)\(([^)]*)\)', t):
        if re.match(r'^[cf]b?[1-4]$', m.group(2)): continue
        c = len(re.findall(r'[a-mA-M]', re.sub(r'\[[^\]]*\]', '', m.group(2))))
        if n + c > k: return m.group(1) + '(' + m.group(2) + ')'
        n += c
    return '?'
if __name__ == '__main__':
    if sys.argv[1] == 'cmp':
        got = []; BARS = Bars()
        for ps in sys.argv[2].split(','):
            pp, si = map(int, ps.split(':')); hs, s = letters(pp, si)
            notes = [(x, l) for x, l in hs if l not in BARS]
            x0 = notes[0][0] if notes else 0; xl = notes[-1][0] if notes else 0
            hs = [(x, l) for x, l in hs if x > x0 + s * 0.7]   # the clef
            hs = [(x, l) for x, l in hs if not (l in BARS and x > xl and l != '::' and x > 2100)]   # the custos' stem / staff end
            got += [(l, '%d:%d@%d' % (pp, si, x)) for x, l in hs]
        want = gnotes(sys.argv[3], True)
        a = [l for l, w in got]
        print('page', len([x for x in a if x not in BARS]), 'heads; gabc', len([x for x in want if x not in BARS]), 'notes (the last head of a staff may be the custos; ligatures and rhombi are often misread)')
        print('PAGE:', ' '.join(a)); print('GABC:', ' '.join(want))
        for op, i1, i2, j1, j2 in align(a, want):
            if op != 'equal': print(op, 'page[%s]' % (got[i1][1] if i1 < len(got) else 'end'), ' '.join(a[i1:i2]), '| gabc', ' '.join(want[j1:j2]), ' ~ after:', ' '.join(want[max(0, j1 - 5):j1]), '| syllable:', syl_at(sys.argv[3], len([x for x in want[:j1] if x not in BARS])))
    else:
        pp = int(sys.argv[1]); g = page(pp); st = staves(g)
        for si in ([int(sys.argv[2])] if len(sys.argv) > 2 else range(len(st))):
            hs, s = letters(pp, si); print(si, ' '.join('%s@%d' % (l, x) for x, l in hs))
