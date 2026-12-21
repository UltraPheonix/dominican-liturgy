#!/usr/bin/env python3
"""Martyrologium S.O.P. 1925 (bc.dominikanie.pl edition 293): the two readings (the Mac's Vision, Tesseract Latin) put together word by word.
  python3 read25.py VISION_DIR TESS_DIR OUT.json     days[MM-DD] = {date_line, paras, pages, doubt: [[word, vision, tesseract]]}
A word both readers give alike stands. Where they differ: the diphthong æ (Vision reads a or x, Tesseract z, ze, ae, e) by the two together; else the
word known from the Breviary texts of the site (accents and all); else Vision's, and the word goes on the list read by eye on the page (fix25.json)."""
import collections, csv, difflib, glob, json, os, re, sys, unicodedata
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); V, T, OUT = sys.argv[1:4]
nfd = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
key = lambda s: re.sub('[^a-z]', '', nfd(s.lower()).replace('æ', 'a').replace('œ', 'a').replace('ǽ', 'a'))
LEX = collections.Counter()
for f in glob.glob(R + '/data/office/20??/*.json') + [R + '/data/office1909/common.json']:
    d = json.load(open(f, encoding='utf-8')); B = d.get('b') or d
    if d.get('fin'): B = {k: v for k, v in B.items() if not v.startswith('<h>Martyrolog')}      # not this book's own text, put there by martyr54.py
    for k, x in B.items():
        if isinstance(x, str) and not re.search(r'\b(the|and|of)\b', x): LEX.update(w.lower().replace('ǽ', 'æ') for w in re.findall(r'[^\W\d_]+', re.sub(r'<[^>]+>', ' ', x)))
MON = 'janu|febr|mart|mált|apri|maji|maii|juni|juli|augu|sept|octo|nove|dece'
DATE = re.compile(r'(?:Kal[ée]nd|N[óo]n[ai]|Id[uú]|Idib|Pr[íi]die).{0,40}Lun', re.I)
def tess(n):
    W = []
    for r in csv.DictReader(open('%s/p%04d.tsv' % (T, n)), delimiter='\t', quoting=csv.QUOTE_NONE):
        if r['level'] == '5' and r['text'].strip(): W.append((int(r['left']), int(r['top']), int(r['width']), int(r['height']), r['text'], (r['block_num'], r['par_num'], r['line_num'])))
    return W
def columns(n):
    d = json.load(open('%s/p%04d.json' % (V, n))); X = [x for x in d if len(x['text']) > 25]
    if not X: return []
    cs = sorted(x['box'][0] + x['box'][2] / 2 for x in X); mid = (cs[0] + cs[-1]) / 2 if cs[-1] - cs[0] > 500 else None
    out = []
    for side in (0, 1):
        L = [x for x in d if (mid is None and side == 0) or mid is not None and (x['box'][0] + x['box'][2] / 2 > mid) == bool(side)]
        if not [x for x in L if len(x['text']) > 25]: continue
        L.sort(key=lambda x: x['box'][1] + x['box'][3] / 2); rows = []
        for x in L:                                                              # fragments of one line together
            y = x['box'][1] + x['box'][3] / 2
            if rows and abs(y - rows[-1]['y']) < 14: rows[-1]['p'].append(x)
            else: rows.append({'y': y, 'p': [x]})
        for r in rows: r['p'].sort(key=lambda x: x['box'][0]); r['t'] = ' '.join(x['text'] for x in r['p']); r['x'] = r['p'][0]['box'][0]; r['r'] = r['p'][-1]['box'][0] + r['p'][-1]['box'][2]
        out.append((n, side, rows))
    return out
doubt = []
AE = re.compile(r'(?:ze|ae|z:|z|e|w|c|s|æ)')
def merge(v, t, where):
    """one printed word, read v (Vision) and t (Tesseract)"""
    if v == t or not t: return v
    pre, w, post = re.match(r'^(\W*)(.*?)(\W*)$', v).groups(); tw = re.sub(r'^\W*(.*?)\W*$', r'\1', t); tw = tw.replace('ü', 'ú').replace('ö', 'ó').replace('ä', 'á').replace('Ü', 'U')
    if not w: return v
    L = lambda x: LEX[x.lower().replace('ǽ', 'æ')]
    N = lambda x: re.sub(r'[^a-zæœ]', '', nfd(x.lower().replace('ǽ', 'æ')))                              # letters only
    def norm(x): return re.sub(r'ze|ae|z|æ|œ|oe|ee|ce|&|e|c|w|s(?=$)|x', 'E', nfd(x.lower().replace('ǽ', 'æ')))
    cand = []
    for i, c in enumerate(w):                                                     # Vision's a, á, x, e, o for a printed æ, ǽ, œ
        for n_ in (2, 1):
            if w[i:i + n_].lower() in ('ae', 'oe', 'a', 'á', 'x', 'e', 'é', 'o', 'ó', 'ø'):
                q = 'ǽ' if c in 'áé' else 'œ' if c in 'oóø' else 'æ'; q = q if c.islower() else q.upper(); x = w[:i] + q + w[i + n_:]
                if x not in cand: cand.append(x)
    # Tesseract never writes a plain a for æ: where it has z, ze, ae, &, e against Vision's a, the print has æ
    def seen(x):
        m = re.search('[æǽœÆŒ]', x); a, b = x[:m.start()], x[m.end():]
        return re.fullmatch('%s(?:z:|ze|ae|z|&|w|e|é|c|ce|oe|ee|[(]e|7E|ZE|JE|s)%s' % (re.escape(nfd(a)), re.escape(nfd(b))), nfd(tw)) is not None
    ae = [x for x in cand if seen(x)]; best = None
    if w != tw and ae:
        k = [x for x in ae if L(x)]; w_a = re.search('[aáxoó]', w)
        if k and not (L(w) and nfd(w) == nfd(tw)): best = max(k, key=L)
        elif not L(w) and 'æ' not in w and 'ǽ' not in w and nfd(w) != nfd(tw): best = ae[0]
    if best is None:
        k = [x for x in cand if L(x) > 1]
        if L(w): best = w
        elif L(tw): best = tw
        elif k: best = max(k, key=L)
        else: best = w
    same = norm(best) == norm(tw) or nfd(best.lower()) == nfd(tw.lower())
    if not same and not (L(best) > 2 and not (L(tw) > 2 and nfd(tw) != nfd(best))): doubt.append([where, best, v, t])
    return pre + best + post
def lined(n, side, rows, W, scale):
    """Vision's lines with each word set against Tesseract's at the same place"""
    out = []
    for r in rows:
        x0, x1, y = r['x'] * scale, r['r'] * scale, r['y'] * scale
        tw = sorted([w for w in W if abs(w[1] + w[3] / 2 - y) < 26 and x0 - 60 < w[0] + w[2] / 2 < x1 + 60], key=lambda w: w[0])
        a = r['t'].split(); b = [w[4] for w in tw]; ka, kb = [key(x) for x in a], [key(x.replace('ze', 'a').replace('z', 'a')) for x in b]; res = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ka, kb, autojunk=False).get_opcodes():
            if op == 'equal' or op == 'replace' and i2 - i1 == j2 - j1: res += [(a[i], b[j]) for i, j in zip(range(i1, i2), range(j1, j2))]
            else: res += [(a[i], None) for i in range(i1, i2)]
        out.append(dict(r, w=res, t2=' '.join(b)))
    return out
def main():
    days = {}; cur = None; order = []
    for n in range(17, 192):
        W = tess(n); cols = columns(n)
        for n, side, rows in cols:
            # a short line (often the last of a paragraph) that Vision left out: Tesseract's line at that place
            TL = {}
            for w in W: TL.setdefault(w[5], []).append(w)
            big = [r for r in rows if len(r['t']) > 45]
            if big:
                lo, hi = min(r['x'] for r in big), max(r['r'] for r in big)
                for L_ in TL.values():
                    L_.sort(); x0 = L_[0][0] * 220 / 300; y0 = sum(w[1] + w[3] / 2 for w in L_) / len(L_) * 220 / 300; t = ' '.join(w[4] for w in L_)
                    if not lo - 15 < x0 < hi or not rows[0]['y'] < y0 < rows[-1]['y'] + 60 or any(abs(r['y'] - y0) < 17 for r in rows): continue
                    if sum(LEX[re.sub(r'\W', '', w[4]).lower()] > 0 and len(w[4]) > 2 for w in L_) < 1: continue
                    rows.append({'y': y0, 'p': [], 't': t, 'x': x0, 'r': (L_[-1][0] + L_[-1][2]) * 220 / 300, 'tess': 1})
                rows.sort(key=lambda r: r['y'])
            for r in lined(n, side, rows, W, 300 / 220):
                t = r['t']
                if DATE.search(t) or DATE.search(r['t2']): cur = {'date_line': t, 'y': r['y'], 'd2': r['t2'], 'lines': [], 'pages': [], 'at': (n, side)}; order.append(cur); continue
                if cur is None or r is None: continue
                cur['lines'].append((n, side, r)); 
                if (n, 'LR'[side]) not in cur['pages']: cur['pages'].append((n, 'LR'[side]))
    json.dump([{'date_line': c['date_line'], 'd2': c['d2'], 'at': c['at'], 'pages': c['pages'], 'n': len(c['lines'])} for c in order], open('/tmp/f54/m25/order.json', 'w'), ensure_ascii=False)
    print(len(order), 'date lines')
    import pickle; pickle.dump(order, open('/tmp/f54/m25/order.pkl', 'wb'))
if __name__ == '__main__': main()
