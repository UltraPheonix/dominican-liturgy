"""audit.py: the settled words of every slot against the words read on the page. What differs is cut from the page image and laid on a sheet with a number, for a reader to settle.
python3 audit.py SHEET.png VOLUME RANGE NAME [NAME ...]     -> the list, and the sheet; the reader's answers go into seen62.json as {id: word or null (null: ours stands)}"""
import sys, os, re, json, difflib, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import day, slots, cols
from day import nf, W
from rd import i62, N, fold
SEEN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'seen62.json')
eq = lambda a, b: a == b or re.sub('[ao]e', 'a', a) == re.sub('[ao]e', 'a', b) or re.sub('ph|f', 'f', a) == re.sub('ph|f', 'f', b) and a[:1] == b[:1]
def audit(la, T):
    """[(ours, page's, place, tokens)] where the settled words and the page's differ"""
    A = W.findall(la); a = [nf(x) for x in A]; T = [t for t in T if nf(t.get('v') or t['w'])]; b = [nf(t.get('v') or t['w']) for t in T]; out = []; M = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in M.get_opcodes():
        if op == 'equal': continue
        x, y = a[i1:i2], b[j1:j2]
        if len(x) == len(y) and all(eq(p, q) for p, q in zip(x, y)): continue
        if ''.join(x) == ''.join(y): continue
        k = [t for t in T[j1:j2] if N.get(nf(t.get('v') or t['w']), 0) >= 3 or len(t['w']) > 4]
        if not x and not k: continue      # litter of the reading
        if len(x) == len(y) and x and all(eq(p, q) or (N.get(q, 0) < 3 and difflib.SequenceMatcher(None, p, q).ratio() >= .72) for p, q in zip(x, y)): continue   # a word misread that is no word
        if i1 == 0 and i2 - i1 == 1 and j2 - j1 <= 2 and j1 == 0 and N.get(x[0], 0) >= 3 and all(N.get(q, 0) < 400 or len(q) < 4 or q[:1] == x[0][:1] for q in y): continue   # the drop capital
        if len(x) == 1 and len(y) == 1 and any(eq(x[0], nf(q)) for t in T[j1:j2] for q in re.split('[~ ]', t.get('raw') or '')): continue   # another reading has our word
        c = [t for t in T[max(0, j1 - 2):j2 + 2]]; out.append((' '.join(A[max(0, i1 - 2):i1]) + ' [' + ' '.join(A[i1:i2]) + '] ' + ' '.join(A[i2:i2 + 2]), ' '.join((t.get('v') or t['w']) for t in T[j1:j2]), c, ' '.join(A[i1:i2])))
    return out
PG = {}
def crop(v, t, c):
    """the line(s) of the page where these words stand"""
    import pymupdf
    pg = next((x['page_'] for x in c if x.get('page_')), None)
    if not pg: return None
    p, s = pg[2:].split('_') if pg[1] == '_' else pg.split('_')[-2:]; d = PG.setdefault('doc' + v, None) or PG.__setitem__('doc' + v, pymupdf.open(cols.BK % v)) or PG['doc' + v]; im = PG.get((v, p, s)) or PG.setdefault((v, p, s), cols.page(d, int(p), int(s)))
    z = [x for x in c if x.get('page_') == pg]; xs = [x['x'] for x in z]; ys = [x['y'] for x in z]; hs = max(x.get('h', 20) for x in z); mid = im.width // 2; l = min(xs) < mid * .97; x0, x1 = (0, mid + 12) if l and max(xs) < mid * 1.02 else (mid - 14, im.width) if not l else (0, im.width)
    return im.crop((x0, max(0, min(ys) - 10), x1, min(im.height, max(ys) + hs + 12)))
if __name__ == '__main__':
    from PIL import Image, ImageDraw, ImageFont
    sheet, v, rng = sys.argv[1:4]; J = json.load(open(SEEN, encoding='utf-8')) if os.path.exists(SEEN) else {}; I = []; F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17); n = 0
    for name in sys.argv[4:]:
        slots.AUD.clear(); S, no = slots.find(v, rng, name)
        for sl, ours, page, c, own in slots.AUD:
            id_ = '%s|%s|%s' % (c[0].get('page_', '?') if c else '?', ours, page)
            if id_ in J: continue
            n += 1; print('%d %s %s | %s   <- page: %s' % (n, name, sl, ours, page)); im = crop(v, None, c) if c else None; J['#%d' % n] = id_
            if im is not None: im = im.resize((430, max(20, int(im.height * 430 / im.width)))) if im.width < 900 else im.resize((620, int(im.height * 620 / im.width))); I.append((n, im))
    json.dump(J, open('/tmp/w62/audit_ids.json', 'w'), ensure_ascii=False)
    if I:
        col, y, X, PL, H = 0, 0, 0, [], 1900; w = max(i.width for _, i in I) + 46
        for k, i in I:
            if y + i.height > H: X += w; y = 0
            PL.append((X, y, k, i)); y += i.height + 6
        o = Image.new('RGB', (X + w, H), 'white'); D = ImageDraw.Draw(o)
        for x, y, k, i in PL: o.paste(i, (x + 40, y)); D.text((x + 2, y + 6), str(k), font=F, fill='#0033cc')
        o.save(sheet); print(o.size)
