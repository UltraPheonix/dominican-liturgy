"""findimg.py OUT.png 'pdfidx|phrase|lines_after' ...: crop the English column around each phrase (search_for), stacked"""
import sys, fitz, warnings; warnings.filterwarnings('ignore')
from PIL import Image, ImageDraw
doc = fitz.open('/tmp/en_sources/dl/musicasacra/dm.pdf'); ims = []
for spec in sys.argv[2:]:
    p, ph, n = spec.split('|'); p = int(p); n = int(n); pg = doc[p]
    r = pg.search_for(ph)
    if not r: ims.append((f'{p+1} NOT FOUND {ph}', Image.new('RGB', (300, 20), 'white'))); continue
    x = r[0]; half = pg.rect.width / 2
    x0, x1 = 10, pg.rect.width - 10
    clip = fitz.Rect(x0, max(0, x.y0 - 16), x1, min(pg.rect.height, x.y1 + 13.2 * n))
    fn = f'/tmp/E1/r/_{len(ims)}.png'; pg.get_pixmap(dpi=120, clip=clip).save(fn); ims.append((f'pdf p.{p+1} {ph}', Image.open(fn).copy()))
w = max(i.width for _, i in ims); h = sum(i.height + 14 for _, i in ims)
o = Image.new('RGB', (w, h), 'white'); d = ImageDraw.Draw(o); y = 0
for t, i in ims: d.text((2, y), t, fill='red'); o.paste(i, (0, y + 12)); y += i.height + 14
o.save(sys.argv[1]); print(o.size)
