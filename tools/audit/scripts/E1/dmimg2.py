"""dmimg2.py OUT.png I [I...]: like dmimg.py, with 3 more lines below the pair's last row and, near a page foot, the top of the next page"""
import sys, pickle, fitz, warnings; warnings.filterwarnings('ignore')
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/orat39/dm1959'); from dmpaths import *
pairs, _, _ = pickle.load(open(W_('pairs.pkl'), 'rb')); doc = fitz.open(PDF)
out = sys.argv[1]; ims = []
for i in map(int, sys.argv[2:]):
    byp = {}
    for p, g, lab in pairs[i]['erows'][:22]: byp.setdefault(p, []).extend(g)
    for p, gs in byp.items():
        pg = doc[p]; x0 = min(g[0] for g in gs) - 4; x1 = max(max(g[2] for g in gs) + 4, x0 + 300)
        r = fitz.Rect(x0, min(g[1] for g in gs) - 2, x1, max(g[3] for g in gs) + float(__import__("os").environ.get("EXTRA", "42"))) & pg.rect
        pm = pg.get_pixmap(dpi=120, clip=r); fn = f'/tmp/E1/_c{len(ims)}.png'; pm.save(fn); ims.append((f'pair {i} pdf p.{p+1}', Image.open(fn).copy()))
        if p == max(byp) and max(g[3] for g in gs) > pg.rect.height * 0.42 and len(byp) == 1:
            nx = doc[p + 1]; r2 = fitz.Rect(x0 - 30, 20, x1 + 30, 80) & nx.rect
            pm = nx.get_pixmap(dpi=120, clip=r2); fn = f'/tmp/E1/_c{len(ims)}.png'; pm.save(fn); ims.append((f'  next page p.{p+2} top', Image.open(fn).copy()))
w = max(im.width for _, im in ims); h = sum(im.height + 16 for _, im in ims)
o = Image.new('RGB', (w, h), 'white'); d = ImageDraw.Draw(o); y = 0
for t, im in ims: d.text((3, y), t, fill='red'); o.paste(im, (0, y + 14)); y += im.height + 16
o.save(out); print(out, o.size)
