"""dmimg.py OUT.png I [I...]: render the English rows of DM pairs (St Dominic Missal 1959 scan) stacked, for checking by eye"""
import sys, pickle, fitz, warnings; warnings.filterwarnings('ignore')
from PIL import Image, ImageDraw
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/orat39/dm1959'); from dmpaths import *
pairs, _, _ = pickle.load(open(W_('pairs.pkl'), 'rb')); doc = fitz.open(PDF)
out = sys.argv[1]; ims = []
extra = float(__import__('os').environ.get('EXTRA', '0'))
for i in map(int, sys.argv[2:]):
    byp = {}
    for p, g, lab in pairs[i]['erows'][:20]: byp.setdefault(p, []).extend(g)
    for p, gs in byp.items():
        r = fitz.Rect(min(g[0] for g in gs) - 4, min(g[1] for g in gs) - 2, max(g[2] for g in gs) + 4, max(g[3] for g in gs) + 2 + extra) & doc[p].rect
        pm = doc[p].get_pixmap(dpi=130, clip=r); fn = f'/tmp/E1/_c{len(ims)}.png'; pm.save(fn)
        ims.append((f'pair {i} pdf p.{p+1}', Image.open(fn)))
w = max(im.width for _, im in ims); h = sum(im.height + 16 for _, im in ims)
o = Image.new('RGB', (w, h), 'white'); d = ImageDraw.Draw(o); y = 0
for t, im in ims: d.text((3, y), t, fill='red'); o.paste(im, (0, y + 14)); y += im.height + 16
o.save(out); print(out, o.size)
