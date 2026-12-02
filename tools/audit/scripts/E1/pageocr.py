"""OCR (Tesseract, eng, psm 4) of the English half and the text layer of the Latin half of the 1959 pages that hold a prayer
with no paired candidate (none.json score >= 0.18) -> /tmp/E1/pages/<p>.txt (English) and <p>.la (Latin layer)"""
import json, sys, os, pickle, subprocess, fitz, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, '/home/claude/dominican-liturgy/tools/orat39/dm1959')
from dmpaths import *
sys.argv = ['x']; exec(open('/home/claude/dominican-liturgy/tools/orat39/dm1959/seg.py').read().split("if __name__")[0])
doc = fitz.open(PDF); os.makedirs('/tmp/E1/pages', exist_ok=True)
NJ = json.load(open('/tmp/E1/none.json'))
pages = sorted({b[0][0] for b in NJ.values() if b and b[0][1] >= 0.18} | {b[0][0] + 1 for b in NJ.values() if b and b[0][1] >= 0.18})
part, n = int(os.environ.get('PART', 0)), int(os.environ.get('NP', 1))
for j, p in enumerate(pages):
    if j % n != part or os.path.exists(f'/tmp/E1/pages/{p}.txt'): continue
    e, l = split(ROWS[p])
    if not e: continue
    y0 = min(o['y'] for r in e for o in r) - 3; y1 = max(o['y1'] for r in e for o in r) + 3
    r = fitz.Rect(0, y0, doc[p].rect.width, y1)
    png = f'/tmp/E1/pages/_{part}.png'; doc[p].get_pixmap(dpi=300, clip=r).save(png)
    subprocess.run(['tesseract', png, f'/tmp/E1/pages/{p}', '-l', 'eng', '--psm', '4'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    open(f'/tmp/E1/pages/{p}.la', 'w').write('\n'.join(' '.join(o['t'] for o in row) for row in l))
print(len(pages))
