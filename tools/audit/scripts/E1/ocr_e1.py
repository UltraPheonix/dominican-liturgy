# E1 re-OCR of English pair halves whose first crop stopped too early (ocr.py's END regex also stops at 'through the ...' inside a
# prayer). Rows up to the row holding the prayer's real conclusion (strict cue), at most 18. usage: ocr_e1.py PART N JOBS
import os, sys; sys.path.insert(0, '/home/claude/dominican-liturgy/tools/orat39/dm1959'); from dmpaths import *
import fitz, pickle, subprocess, json, warnings, collections, re, glob
warnings.filterwarnings('ignore')
from PIL import Image, ImageOps
doc = fitz.open(PDF)
pairs, _, _ = pickle.load(open(W_('pairs.pkl'), 'rb'))
part, n = int(sys.argv[1]), int(sys.argv[2])
jobs = [int(l.split()[0]) for l in open(sys.argv[3])]
END = re.compile(r'\b(through\W*(?:our|the same|Christ|etc)\b|through\.\s*$|[Ww]ho\s+live)')
def rows_to_end(rows, lines):
    out = []; last = None
    for k, t in enumerate(lines[:18]):
        if END.search(t): last = k
    stop = last if last is not None else min(len(rows), 18) - 1
    return rows[:stop + 1]
for j, i in enumerate(jobs):
    if j % n != part: continue
    x = pairs[i]
    for f in glob.glob(W_(f'crops/{i:04d}_e_*')): os.remove(f)
    byp = collections.OrderedDict()
    for p, g, lab in rows_to_end(x['erows'], x['elines']): byp.setdefault(p, []).extend(g)
    for k, (p, gs) in enumerate(byp.items()):
        out = W_(f'crops/{i:04d}_e_{k}')
        r = fitz.Rect(min(g[0] for g in gs) - 3, min(g[1] for g in gs) - 1.5, max(g[2] for g in gs) + 3, max(g[3] for g in gs) + 1.5) & doc[p].rect
        png = W_(f'crops/tmpE{part}.png'); doc[p].get_pixmap(dpi=300, clip=r).save(png)
        im = ImageOps.expand(Image.open(png).convert('L'), border=24, fill=255); im.save(png)
        subprocess.run(['tesseract', png, out, '-l', 'eng', '--psm', '6', 'tsv'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        json.dump({'p': p, 'rect': [r.x0, r.y0, r.x1, r.y1], 'dpi': 300, 'pad': 24, 'g': gs}, open(out + '.json', 'w'))
