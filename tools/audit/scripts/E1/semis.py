"""mosaics of every ';' the OCR read in the matched DM English (Tesseract word boxes), to check by eye: semis.py -> /tmp/E1/semi_NN.png + semis.json"""
import json, glob, csv, os, sys, fitz, warnings, pickle
warnings.filterwarnings('ignore')
from PIL import Image, ImageDraw
W = '/home/claude/dominican-liturgy/tools/orat39/dm1959/work/crops/'
P = json.load(open('/tmp/E1/plan.json'))
used = sorted({x['i'] for x in P.values() if x['s'] == 'dm'})
doc = fitz.open('/tmp/en_sources/dl/musicasacra/dm.pdf')
items = []
for i in used:
    for tsv in sorted(glob.glob(W + '%04d_e_*.tsv' % i)):
        meta = json.load(open(tsv[:-4] + '.json')); r = meta['rect']; sc = 72 / meta['dpi']; pad = meta['pad']
        for d in csv.DictReader(open(tsv, newline=''), delimiter='\t', quoting=csv.QUOTE_NONE):
            if d['level'] != '5' or ';' not in d['text']: continue
            L, T, Wd, H = (int(d[k]) for k in ('left', 'top', 'width', 'height'))
            x0 = r[0] + (L - pad) * sc; y0 = r[1] + (T - pad) * sc
            items.append({'i': i, 'p': meta['p'], 'w': d['text'], 'rect': [max(0, x0 + Wd * sc - 70), y0 - 5, x0 + Wd * sc + 30, y0 + H * sc + 5]})
json.dump(items, open('/tmp/E1/semis.json', 'w'))
print(len(items))
per = 36
for b in range(0, len(items), per):
    ims = []
    for n, it in enumerate(items[b:b + per]):
        pm = doc[it['p']].get_pixmap(dpi=260, clip=fitz.Rect(*it['rect'])); fn = '/tmp/E1/_s.png'; pm.save(fn)
        ims.append((b + n, Image.open(fn).copy()))
    cols = 3; cw = 380; ch = max(im.height for _, im in ims) + 14
    o = Image.new('RGB', (cols * cw, ((len(ims) + cols - 1) // cols) * ch), 'white'); dr = ImageDraw.Draw(o)
    for k, (n, im) in enumerate(ims):
        x, y = (k % cols) * cw, (k // cols) * ch
        dr.text((x + 2, y), str(n), fill='red'); o.paste(im.crop((0, 0, min(im.width, cw - 4), im.height)), (x + 2, y + 12))
    o.save('/tmp/E1/semi_%02d.png' % (b // per))
