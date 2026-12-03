"""ocrop.py VOL PAGE STEM [N] : crop the N-th (default 1st) 'Oratio' after the heading line containing STEM (case-insensitive)
on pdf page PAGE of the 1909 Breviary; writes /tmp/b09/eye/o-VOL-PAGE-STEM.png (230 dpi). Uses tesseract TSV at 150 dpi."""
import sys, subprocess, csv, io, os, re
vol, page, stem = sys.argv[1], int(sys.argv[2]), sys.argv[3].lower()
nth = int(sys.argv[4]) if len(sys.argv) > 4 else 1
pdf = '/tmp/b09/b%s.pdf' % vol[-1]
tmp = '/tmp/b09/eye/_t%d' % page
subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '150', '-gray', '-png', '-singlefile', pdf, tmp], check=True)
tsv = subprocess.run(['tesseract', tmp + '.png', '-', '-l', 'lat', '--psm', '1', 'tsv'], capture_output=True, text=True).stdout
rows = [r for r in csv.DictReader(io.StringIO(tsv), delimiter='\t', quoting=csv.QUOTE_NONE) if r.get('text', '').strip()]
for r in rows:
    for k in ('left', 'top', 'width', 'height'): r[k] = int(r[k])
W = max(r['left'] + r['width'] for r in rows); H = max(r['top'] + r['height'] for r in rows)
head = [r for r in rows if stem in r['text'].lower() and r['top'] > 0.06 * H] or [r for r in rows if stem in r['text'].lower()]
if not head: print('stem not found'); sys.exit(1)
h0 = head[0]
mid = (min(r['left'] for r in rows) + W) / 2
col = 0 if h0['left'] + h0['width'] / 2 < mid else 1
cands = [r for r in rows if re.match(r'Orat', r['text']) and ((r['top'] > h0['top'] and (r['left'] > mid) == (col == 1)) or (col == 0 and r['left'] > mid))]
cands.sort(key=lambda r: ((r['left'] > mid) != (col == 1), r['top']))
if len(cands) < nth: print('no Oratio after heading'); sys.exit(1)
o = cands[nth - 1]
c1 = o['left'] > mid
x0 = int(mid) - 8 if c1 else max(0, min(r['left'] for r in rows) - 8)
x1 = W + 8 if c1 else int(mid) + 8
y0 = max(0, o['top'] - 6); y1 = min(H + 20, y0 + 230)
s = 230 / 150.0
out = '/tmp/b09/eye/o-%s-%d-%s' % (vol, page, stem)
subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page), '-r', '230', '-gray', '-png', '-singlefile', '-x', str(int(x0 * s)), '-y', str(int(y0 * s)),
                '-W', str(int((x1 - x0) * s)), '-H', str(int((y1 - y0) * s)), pdf, out], check=True)
print(out + '.png', 'col', 'R' if c1 else 'L', 'y', o['top'], '/', H, ('(near bottom: prayer may continue)' if y0 + 200 > H else ''))
