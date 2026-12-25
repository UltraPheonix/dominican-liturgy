#!/usr/bin/env python3
"""The Nocturnale O.P. of H. P. Sandhofe (typeset PDFs on Joseph's Drive: Adventus, Cantus Communium, Cantus Novi, Cantus Veteres)
read straight from its chant fonts: no OCR, the notes are the glyphs of "Gregorianik1-5".
  python3 noct.py DIR            DIR holds adv.pdf comm.pdf nov.pdf vet.pdf -> DIR/pieces.json
  (inv.pdf: his Invitatoria in Dominicis, O.P., 2003, also on Joseph's Drive, read on 25 Dec 2026; the books that are not in DIR are passed over)
Each glyph is read by its outline: the staff lines lie at y = 0, 185, 370, 554 (gabc d f h j), one step = 92.3.
The custos at the end of each staff must be the first note of the next one: that checks the reading (count printed)."""
import pymupdf as fitz, sys, os, io, re, json, collections, logging
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
logging.disable(50)
L = 'abcdefghijklmnop'
def pit(y): return L[3 + round(y / 92.3)]
def contours(font, g):
    gs = font.getGlyphSet(); pen = DecomposingRecordingPen(gs); gs[g].draw(pen); out = []; cur = []
    for op, a in pen.value:
        if op == 'moveTo': cur = [a[0]]
        elif op in ('lineTo', 'curveTo', 'qCurveTo'): cur += [p for p in a if p]
        elif op in ('closePath', 'endPath'): out.append(cur); cur = []
    return out
def bb(c): xs = [p[0] for p in c]; ys = [p[1] for p in c]; return min(xs), min(ys), max(xs), max(ys)
def read(no, cs):
    """a glyph -> ('n', gabc) | ('clef', x) | ('bar', x) | ('cust', p) | ('acc', x) | None (staff lines, stems)"""
    B = [(bb(c), c) for c in cs]
    B = [(b, c) for b, c in B if not b[3] - b[1] <= 11]                      # staff and ledger lines
    if not B: return None
    if all(b[2] - b[0] <= 13 for b, c in B):
        if all(abs(b[2] - b[0] - 12) < 1.5 and b[0] < 0 for b, c in B): return None       # a stem
        h = B[0][0][3] - B[0][0][1]
        return ('bar', '::' if len(B) == 2 else ':' if h > 500 else ';' if h > 250 else ',')
    x0, y0, x1, y1 = min(b[0] for b, c in B), min(b[1] for b, c in B), max(b[2] for b, c in B), max(b[3] for b, c in B); w, h = x1 - x0, y1 - y0
    if no == '1' and abs(w - 84) < 4 and h > 240: return ('clef', 'c%d' % (round((y0 + y1) / 2 / 184.7) + 1))
    if no == '1' and len(B) == 2 and w > 130: b = max(B, key=lambda q: q[0][0])[0]; return ('clef', 'f%d' % (round((b[1] + b[3]) / 2 / 184.7) + 1))
    if no == '4' and w <= 90 and h < 200 and len(B) == 1 and x1 <= 36: lo = next(p[0] for p in B[0][1] if p[1] == y0); return ('cust', pit(y1 - 52) if 20 < lo < 32 else pit(y0 + 52))
    if no == '4' and len(B) == 2 and w < 72: b = max(B, key=lambda q: q[0][2] - q[0][0])[0]; c = min(B, key=lambda q: q[0][3] - q[0][1])[0]; return ('acc', pit((c[1] + c[3]) / 2) + ('x' if b[2] - b[0] > 66 else 'y'))
    if no == '1' and len(B) == 1 and 200 < w < 230: return ('n', pit(y1 - 52) if h > 150 else pit((y0 + y1) / 2).upper() if h > 115 else pit((y0 + y1) / 2))     # on a ledger line
    if len(B) == 1 and no in '14' and h < 200 and w < 110:
        c = B[0][1]
        if h > 150: return ('n', pit(y1 - 52))                                   # with a tail
        lo = [p[0] for p in c if p[1] == y0]
        return ('n', pit((y0 + y1) / 2).upper() if h > 115 and all(x0 + w * .3 < x < x0 + w * .7 for x in lo) else pit((y0 + y1) / 2))
    if no == '4' and len(B) == 2 and h < 110 and w < 96: return ('n', pit((y0 + y1) / 2) + 'r')
    if no == '2' and w < 195 and (w < 91 or 180 < w): return ('n', pit(y0 + 48) + pit(y1 - 50))          # podatus
    if no == '2' and w > 195: return ('n', pit(y1 - 45) + pit(y0 + 52))                                    # oblique: two notes
    if no == '3':
        c = B[0][1]; lo = next(p[0] for p in c if p[1] == y0)
        return ('n', (pit(y1 - 50) + pit(y0 + 40) if lo - x0 > 30 else pit(y0 + 40) + pit(y1 - 50)) + '~')
    if no == '4' and w > 200: low = pit(y0 + 52); return ('n', pit(y1 - 55) + low + L[L.index(low) + 1])   # porrectus
    return ('?', (no, round(w), round(h), len(B)))
TX = str.maketrans({'ª': 'ǽ', 'º': 'œ', 'µ': ' ', '\u2009': ' '})
def pages(path):
    d = fitz.open(path); F = {}; cache = {}
    for i, p in enumerate(d):
        for ft in d.get_page_fonts(i):
            n = ft[3].split('+')[-1].replace('greg3', 'Gregorianik3')
            if n.startswith('Gregorianik') and n not in F: f = F[n] = TTFont(io.BytesIO(d.extract_font(ft[0])[3])); f.setGlyphOrder(['g%05d' % k for k in range(f['maxp'].numGlyphs)])
        G = []; T = []
        for s in p.get_texttrace():
            fn = s['font'].split('+')[-1].replace('greg3', 'Gregorianik3')
            for u, g, (x, y), box in s['chars']:
                if fn.startswith('Gregorianik'):
                    if (fn, g) not in cache:
                        f = F[fn]; cache[fn, g] = read(fn[-1], contours(f, f.getGlyphOrder()[g]))
                    G.append((y, x, cache[fn, g], chr(u), fn[-1], s['size']))
                else: T.append((y, x, chr(u), fn, s['size'], box[2]))
        yield i, G, T, cache

VOW = 'aeiouyàáâäãåèéêëìíîïòóôöùúûüýæœǽ'
def syllables(w):
    """Latin word -> [(start, end, vowel index)]; v is always a consonant in this book, j too"""
    lw = w.lower(); V = []; i = 0
    if re.sub(r'\W', '', lw) in ('eu', 'heu'): return [(0, len(w), lw.index('e'))]
    while i < len(lw):
        c = lw[i]
        if c in VOW:
            if c in 'uú' and i and lw[i - 1] == 'q': i += 1; continue
            if c == 'u' and i > 1 and lw[i - 2:i] == 'ng' and i + 1 < len(lw) and lw[i + 1] in VOW: i += 1; continue
            if c in 'aá' and i + 1 < len(lw) and lw[i + 1] == 'u' and not (lw.endswith('us') and i + 3 == len(lw)) and not (lw.endswith('um') and i + 3 == len(lw)): V.append(i); i += 2; continue   # au
            if c == 'e' and lw[i:i + 2] == 'eu' and (i == 0 or lw[:i] == 'h') and lw not in ('eum',) and i + 2 < len(lw) and lw[i + 2] not in 'm': V.append(i); i += 2; continue        # euge, heu
            V.append(i)
        i += 1
    if not V: return []
    out = []; st = 0
    for k, v in enumerate(V):
        if k + 1 == len(V): out.append((st, len(w), v)); break
        n = V[k + 1]; e = v + 1
        while e < n and lw[e] in VOW: e += 1                # the second letter of au
        c = lw[e:n]
        if len(c) <= 1: cut = e
        elif c == 'qu': cut = e
        elif c[-2:] in ('bl', 'br', 'cl', 'cr', 'dr', 'fl', 'fr', 'gl', 'gr', 'pl', 'pr', 'tr', 'ch', 'ph', 'th', 'qu', 'gn'): cut = n - 2
        elif len(c) > 2 and c[-3:] in ('chr', 'thr', 'phr', 'str', 'scr', 'spl', 'spr', 'str'): cut = n - 3 if c[-3:-1] in ('ch', 'th', 'ph') else n - 2
        else: cut = n - 1
        out.append((st, cut, v)); st = cut
    return out
def lines(G, T):
    """the staves of a page with the line of words under each: [(y, clef x, glyphs, words, left label)]"""
    ys = []
    for y in sorted({round(g[0], 1) for g in G if g[2]}):
        if not ys or y - ys[-1] > 3: ys.append(y)
    out = []
    for k, y in enumerate(ys):
        g = sorted(((x, r, u) for yy, x, r, u, n, sz in G if abs(yy - y) <= 3), key=lambda q: q[0])
        nx = min([z for z in ys if z > y + 3] or [1e9])
        cand = collections.defaultdict(list)
        for t in T:
            if 11.5 < t[0] - y < 36 and t[0] < nx - 12 and 11 < t[4] < 13 and 'Cister' not in t[3]: cand[round(t[0])].append(t)
        x0 = min(q[0] for q in g); ty = None
        for yy in sorted(cand):
            if any(t[2].strip() and t[1] >= x0 - 2 for t in cand[yy]): ty = yy; break
        tx = sorted((t for t in T if ty is not None and abs(t[0] - ty) < 2.2 and t[1] >= x0 - 3 and t[4] > 8), key=lambda t: t[1]) if ty else []
        lab = sorted((round(t[0]), t[1], t[2]) for t in T if t[1] < x0 - 1 and y - 34 < t[0] < y + 8 and 'Bold' in t[3]) if x0 > 85 else []
        ini = ''.join(t[2] for t in sorted((t for t in T if t[4] > 24 and t[1] < x0 and abs(t[0] - y - 19) < 14), key=lambda t: t[1])) if x0 > 85 else ''
        out.append((y, x0, g, tx, ' '.join(''.join(c for _, _, c in sorted(q for q in lab if q[0] == yy)) for yy in sorted({q[0] for q in lab})), ini))
    return out
def units(g):
    """the glyphs of a staff -> [x, kind, gabc]: the neumes (glyphs with no space between), bars, accidentals; the clef; the custos"""
    out = []; clef = cust = None; br = True
    for x, r, u in g:
        if u == ' ': br = True; continue
        if r is None: continue
        k, v = r
        if k == 'clef':
            if clef: out.append([x, 'clef', v])
            else: clef = v
            br = True
        elif k == 'cust': cust = v
        elif k == 'bar': out.append([x, 'bar', v]); br = True
        elif k == 'acc': out.append([x, 'n', v, []]); br = False; out[-1].append('acc')
        elif k == 'n':
            if br or not out or out[-1][1] != 'n': out.append([x, 'n', v, [(x, v)]])
            else:
                if not out[-1][3]: out[-1][0] = x
                out[-1][2] += v; out[-1][3].append((x, v))
            br = False
    return clef, cust, out
def words(tx):
    """the characters under a staff -> tokens: ('s', x, text, starts a word, ends with a hyphen) and ('m', x, mark)"""
    cs = []; tp = False
    for y, x, c, fn, sz, x1 in tx:
        if fn.startswith('HPSGaramondLig'): c = {'l': 'fl', 'i': 'fi', 'f': 'ff'}.get(c, c)
        for c1 in (c.translate(TX) if c not in 'µμ' else ' '[:0] or '\0'): cs.append((c1 if c1 != '\0' else '', x, 'Italic' in fn and 'Lig' not in fn, sz))
    out = []; w = []
    def flush():
        nonlocal w
        if w:
            out.append(('w', w)); w = []
    i = 0
    while i < len(cs):
        c, x, it, sz = cs[i]
        if c == '': i += 1; continue
        if it and sz < 11:                                              # t.p. (tempore paschali), or a rubric in small italics
            j = i; s = ''
            while j < len(cs) and (cs[j][2] and cs[j][3] < 11 or not cs[j][0].strip()): s += cs[j][0]; j += 1
            flush(); out.append(('m', x, 'tp' if re.sub(r'\W', '', s) == 'tp' else '{' + s.strip() + '}')); i = j; continue
        if c in '*†‡¶<>§$': flush(); out.append(('m', x, {'<': 'V', '>': 'R'}.get(c, c))); i += 1; continue
        if c == ' ':
            if w and w[-1][0] == '-': i += 1; continue
            flush(); i += 1; continue
        w.append((c, x, it)); i += 1
    flush(); return out
def pieces(path, book):
    P = []; cur = None; opened = None; chk = [0, 0]
    for i, G, T, _ in pages(path):
        for y, x0, g, tx, lab, ini in lines(G, T):
            clef, cust, U = units(g); W = words(tx)
            if cur and not (lab or ini or x0 > 85) and cur.get('cust'):
                f = next((q[3][0][1][0].lower() for q in U if q[1] == 'n' and q[3]), None)
                if f:
                    chk[0] += 1; chk[1] += f == cur['cust'] or clef != cur['clef1']
                    if '-c' in sys.argv and not (f == cur['cust'] or clef != cur['clef1']): print('custos', book, i + 1, round(y), cur['cust'], f)
            lab = re.sub(r'[µμ\s]+', ' ', lab).strip()
            if x0 > 85 and (lab or not cur or not cur.get('ind')):
                cur = {'book': book, 'page': i + 1, 'label': lab, 'ini': ini.strip(), 'clef': clef, 'rows': []}; P.append(cur)
            elif not cur: continue
            elif lab: cur['label'] += ' ' + lab
            elif ini and x0 > 85: cur['ini'] = cur['ini'] or ini.strip()
            cur['ind'] = x0 > 85
            cur['rows'].append((clef, U, W, x0)); cur['cust'] = cust; cur['clef1'] = clef
    return P, chk
def vowel_ok(s): return any(c in VOW for c in s.lower())
def align(sx, gx, ws, ab):
    """each syllable gets its first neume, in order; the cost is the distance. ws: the syllable begins a word; ab: a bar stands
    before the neume (a bar does not divide a word, and seldom a syllable)"""
    n, m = len(sx), len(gx); INF = 1e9
    cb = [0]
    for q in ab: cb.append(cb[-1] + bool(q))                            # bars before the neumes 0..j-1
    D = [[INF] * (m + 1) for _ in range(n + 1)]; B = {}
    D[0][0] = 0
    for a in range(1, n + 1):
        best = INF; bj = None
        for j in range(a, m + 1):
            if a == 1: base = 0.15 * (j - 1); bj = 0                    # neumes before the first syllable end the syllable of the staff above
            else:
                c = D[a - 1][j - 1] - 8 * cb[j - 1]
                if c < best: best = c; bj = j - 1
                if best >= INF / 2: continue
                base = best + 8 * cb[j - 1]
            D[a][j] = base + abs(gx[j - 1] - sx[a - 1]) ** 1.5 + (60 if ab[j - 1] and not ws[a - 1] else 0); B[a, j] = bj
    if not n: return []
    e = min(range(n, m + 1), key=lambda j: D[n][j] + 8 * (cb[m] - cb[j]), default=None)
    if e is None or D[n][e] >= INF / 2: return None
    r = []; a, j = n, e
    while a: r.append(j - 1); j = B[a, j]; a -= 1
    return r[::-1]
def gabc(p):
    """a piece -> its GABC, and a list of doubts"""
    doubt = []; toks = []                                       # toks: the whole piece, in order: ['s', text, first of word, last of word, gabc] or ['m', mark] or ['c', clef]
    chars = []                                                  # (row, char, x, italic) with None between words, ('m', row, x, mark)
    ini = p['ini']
    for ri, (clef, U, W, x0) in enumerate(p['rows']):
        for t in W:
            if t[0] == 'm': chars.append(('m', ri, t[1], t[2]))
            else:
                w = t[1]
                if ini and not any(c[0] == 'w' for c in chars):
                    while w and w[0][0] == '-': w = w[1:]
                    if w and w[0][0].isupper() and len(w) > 1 and w[1][0] in '-' : pass
                    w = [(ini[0], x0 + 2, False)] + [((c.lower() if k == 0 else c), x, it) for k, (c, x, it) in enumerate(w)]
                    if w[0][0] == 'A' and len(w) > 1 and w[1][0] == 'e': w[:2] = [('Æ', w[1][1], False)]
                if chars and chars[-1][0] == 'w' and chars[-1][1][-1][1] == '-': chars[-1][1].extend((ri, c, x, it) for c, x, it in w)
                else:
                    # a mark between the two parts of a word (the alternative sign before a syllable) does not happen in this book
                    chars.append(('w', [(ri, c, x, it) for c, x, it in w]))
    S = []                                                      # the syllables: [row, x of the vowel, text, word start, word end]
    items = []
    for c in chars:
        if c[0] == 'm': items.append(('m', c[1], c[2], c[3])); continue
        w = c[1]; chunks = [[]]
        for q in w:
            if q[1] == '-': chunks.append([])
            else: chunks[-1].append(q)
        sy = []
        for ch in chunks:
            if not ch: continue
            s = ''.join(q[1] for q in ch); mask = ''.join('#' if q[3] and q[1].lower() in VOW else q[1] for q in ch)     # a vowel in italics is elided
            SS = syllables(re.sub(r'[^\w#]', '.', mask))
            if not SS:
                if sy: sy[-1][2] += s
                else: items.append(('pre', s)) if re.search(r'\w', s) else None
                continue
            for a, b, v in SS: sy.append([ch[v][0], ch[v][2], s[a:b]])
        for k, z in enumerate(sy): items.append(('s', z[0], z[1], z[2], k == 0, k == len(sy) - 1)); S.append(items[-1])
    # the neumes of each staff to its syllables
    G = collections.defaultdict(list); lead = {}
    for ri, (clef, U, W, x0) in enumerate(p['rows']):
        ss = [k for k, z in enumerate(S) if z[1] == ri]
        N = [q for q in U if q[1] == 'n' and q[3]]
        if len(N) < len(ss):                                    # fewer neumes than syllables: divide the neumes
            N2 = []
            for q in U:
                if q[1] == 'n' and q[3]: N2 += [[x, 'n', ('' if j else q[2][:q[2].index(v)]) + v, [(x, v)]] for j, (x, v) in enumerate(q[3])]
                else: N2.append(q)
            U = N2; N = [q for q in U if q[1] == 'n' and q[3]]
        gx = [q[0] for q in N]; sx = [S[k][2] for k in ss]
        if not ss: at = []
        elif len(N) < len(ss): doubt.append('row %d: %d neumes, %d syllables' % (ri, len(N), len(ss))); at = list(range(len(N)))
        else:
            ab = []; pr = None
            for q in U:
                if q[1] == 'n' and q[3]: ab.append(pr == 'bar')
                if not (q[1] == 'n' and not q[3]): pr = q[1]
            at = align(sx, gx, [S[k][4] for k in ss], ab)
        if ri == 0 and at: at[0] = 0
        own = {}; cur = None
        for j in range(len(N)):
            if j in at: cur = ss[at.index(j)]
            own[id(N[j])] = cur
        cur = None
        for q in U:
            if q[1] == 'n' and q[3]: cur = own[id(q)]
            (lead.setdefault(ri, []) if cur is None else G[cur]).append(q)
            if q[1] == 'n' and q[3] and cur is not None: d = abs(q[0] - S[cur][2]) if G[cur][-1] is q and sum(1 for z in G[cur] if z[1] == 'n') == 1 else 0; doubt.append('row %d: %s %d pt away' % (ri, S[cur][3], d)) if d > 14 and not (ri == 0 and cur == 0) else None
    out = '(%s)' % p['rows'][0][0]; clef = p['rows'][0][0]; k = 0; lastrow = 0; first = None
    def put(qs):
        s = ''; tail = ''
        for q in qs:
            if q[1] == 'bar': s += ('(' if not s.endswith('(') and s.count('(') == s.count(')') else '') if 0 else '\x01' + q[2] + '\x02'
            elif q[1] == 'clef': s += '\x01' + q[2] + '\x02'
            else: s += ('/' if s and s[-1] not in '\x02' and not q[2].startswith('/') else '') + q[2]
        return s
    res = []
    for z in items:
        if z[0] == 'm': res.append(['m', z[3]]); continue
        if z[0] == 'pre': res.append(['pre', z[1]]); continue
        ri = z[1]
        if ri != lastrow:
            for r in range(lastrow + 1, ri + 1):
                if p['rows'][r][0] and p['rows'][r][0] != clef: clef = p['rows'][r][0]; res.append(['g', '\x01' + clef + '\x02'])
                if lead.get(r): res.append(['g', put(lead[r])])
            lastrow = ri
        res.append(['s', z[3], z[4], z[5], put(G.get(k, []))]); k += 1
    for r in range(lastrow + 1, len(p['rows'])):
        if lead.get(r): res.append(['g', put(lead[r])])
    # write
    pre = ''
    for z in res:
        if z[0] == 'pre': pre += z[1] + ' '; continue
        if z[0] == 'm': m = z[1]; out += ' ' + {'V': '<sp>V/</sp>.', 'R': '<sp>R/</sp>.', 'tp': '<i>T. P.</i>'}.get(m, m if len(m) == 1 else '<i>' + m.strip('{}') + '</i>') + ' '; continue
        g = z[-1]
        if z[0] == 'g':
            if out.endswith(') '): out = out[:-1]
            if '\x01' not in g.lstrip('\x01')[:0] and out.endswith(')') and not g.startswith('\x01'): out = out[:-1] + '/' + g + ')'
            else: out += '(' + g + ')'
            out += ' '; continue
        if z[2] and not out.endswith(' '): out += ' '
        out += ('{' + '}' if 0 else '') + pre + z[1] + '(' + g + ')'; pre = ''
        if z[3]: out += ' '
    out = re.sub(r'\x01([^\x02]*)\x02', r')(\1)(', out); out = out.replace('()', ''); out = re.sub(r'\((/+)', '(', out); out = re.sub(r'/+\)', ')', out)
    return re.sub(r' +', ' ', out).strip(), doubt
if __name__ == '__main__':
    D = sys.argv[1]; A = []
    for b in ('comm', 'adv', 'nov', 'vet', 'inv'):
        if not os.path.exists('%s/%s.pdf' % (D, b)): continue
        P, chk = pieces('%s/%s.pdf' % (D, b), b); print(b, len(P), 'pieces; custos', chk)
        for p in P:
            try: g, d = gabc(p)
            except Exception as e: print('ERR', p['page'], p['label'], repr(e)); continue
            A.append({'book': b, 'page': p['page'], 'label': p['label'], 'gabc': g, 'doubt': d})
    json.dump(A, open(D + '/pieces.json', 'w'), ensure_ascii=False, indent=0); print(len(A), sum(1 for a in A if a['doubt']), 'with doubts')
