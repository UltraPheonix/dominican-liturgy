"""A staff of the Processionarium O.P. 1913 scan (/mnt/user-data/uploads/overnight/pdfs/1913_Processionarium_Cormier.pdf, pdf page = printed + 16), enlarged, with every
line and space labelled by its gabc letter (d = bottom line ... j = top line, k above) -- for checking a gabc by eye.
usage: grid.py PRINTEDPAGE STAFF [x0 x1]  -> /tmp/qc/out/proc2/gt/pg_<page>_<staff>[_x0].png   (STAFF counted from the top, 0-based;
x0 x1 in pixels of the 1.5x image, width ~2620). Prints the staff count. (Mass helper C, 3 Dec 2026, after tools/g50/grid.py)"""
import sys, subprocess, glob, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/pdfomr')
from m39app import staves, deskew
pp, si = int(sys.argv[1]), int(sys.argv[2]); pg = pp + 16
os.makedirs('/tmp/qc/out/proc2/gt', exist_ok=True)
cache = '/tmp/qc/out/proc2/gt/proc_%d.npy' % pg
if os.path.exists(cache): g = np.load(cache)
else:
    subprocess.run(['pdfimages', '-f', str(pg), '-l', str(pg), '-png', '/mnt/user-data/uploads/overnight/pdfs/1913_Processionarium_Cormier.pdf', '/tmp/qc/out/proc2/gt/pnat'], check=True)
    f = max(glob.glob('/tmp/qc/out/proc2/gt/pnat-*.png'), key=lambda x: Image.open(x).size[0])
    g0 = np.array(Image.open(f).convert('L')).astype(float)
    for x in glob.glob('/tmp/qc/out/proc2/gt/pnat-*.png'): os.remove(x)
    im = Image.fromarray(g0.astype(np.uint8)).resize((int(g0.shape[1] * 1.5), int(g0.shape[0] * 1.5)), Image.LANCZOS)
    g = np.array(im).astype(float); g, ang = deskew(g); np.save(cache, g)
st = staves(g)
if si < 0: print(len(st), 'staves', [int(L[0]) for L in st]); sys.exit()
L = st[si]; s = (L[3] - L[0]) / 3
x0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0; x1 = int(sys.argv[4]) if len(sys.argv) > 4 else g.shape[1]
y0 = max(0, int(L[0] - 2.6 * s)); y1 = int(L[3] + 2.9 * s)
c = Image.fromarray(g[y0:y1, x0:x1].astype(np.uint8)).convert('RGB')
Z = float(os.environ.get('Z', 1)); c = c.resize((int(c.width * Z), int(c.height * Z)), Image.LANCZOS)
d = ImageDraw.Draw(c); font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 16)
for k in range(-3, 9):   # positions: 0 = bottom line
    y = (L[3] - k * s / 2 - y0) * Z
    col = (0, 150, 0) if k % 2 == 0 else (230, 120, 0)
    for xx in range(0, c.width, 110):
        d.text((xx, y - 9), chr(ord('d') + k), fill=col, font=font)
    if k % 2 == 1: d.line([(0, y), (c.width, y)], fill=(255, 210, 150), width=1)
out = '/tmp/qc/out/proc2/gt/pg_%d_%d%s.png' % (pp, si, '_%d' % x0 if x0 else '')
c.save(out); print(len(st), 'staves; size', c.size, out)
