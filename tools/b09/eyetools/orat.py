"""orat.py MM-DD STEM [nth] : find the feast heading (uppercase line containing STEM) in the re-OCR of the 1909 Sanctorale,
print the OCR'd text of the first 'Oratio' after it, and crop the column region around it (crop.sh, 200 dpi).
Locating aid only: the text is then read on the crop."""
import glob, re, sys, unicodedata, subprocess, os
def b(s):
    s = unicodedata.normalize('NFD', s); return ''.join(c for c in s if unicodedata.category(c) != 'Mn').upper().replace('Æ', 'AE').replace('Œ', 'OE')
md, stem = sys.argv[1], b(sys.argv[2]); nth = int(sys.argv[3]) if len(sys.argv) > 3 else 1
minp = int(sys.argv[4]) if len(sys.argv) > 4 else 0
mo = int(md[:2]); dd = int(md[3:])
vols = []
if (mo, dd) >= (4, 13) and (mo, dd) <= (12, 2): vols.append('v2')
if (mo, dd) >= (11, 29) or (mo, dd) <= (6, 15): vols.append('v1')
files = []
for v in vols: files += sorted(glob.glob('/tmp/b09/ocr/%s-*.txt' % v))
hits = []
for f in files:
    if int(f[-8:-4]) < minp: continue
    L = open(f).read().split('\n')
    for i, line in enumerate(L):
        if stem in b(line) and re.search(r'[A-ZÆŒ]{5,}', line) and stem in b(' '.join(re.findall(r'[A-ZÆŒ/]{3,}', line))) and len(line.strip()) > 3 and i > 2:
            hits.append((f, i)); break
if len(hits) < nth: print('no heading', md, stem, [h[0][-11:-4] for h in hits]); sys.exit(1)
f, i0 = hits[nth - 1]
vol = f.split('/')[-1][:2]; pg = int(f[-8:-4])
print('heading', vol, pg, 'other hits', [h[0][-11:-4] for h in hits[:6]])
pages = [(pg, open(f).read().split('\n'))]
nf = '/tmp/b09/ocr/%s-%04d.txt' % (vol, pg + 1)
if os.path.exists(nf): pages.append((pg + 1, open(nf).read().split('\n')))
# find Oratio after heading
found = None
for k, (p, L) in enumerate(pages):
    start = i0 if k == 0 else 0
    for i in range(start, len(L)):
        if re.search(r'\bOrat[il]o\b', L[i]): found = (p, L, i); break
    if found: break
if not found: print('no Oratio'); sys.exit(1)
p, L, i = found
out = []
for j in range(i + 1, min(len(L), i + 30)):
    out.append(L[j])
    if re.search(r'\b(Per|Qui vivis|Qui tecum)\b.*\.\s*$|\bPer\s*$|Per (Dóminum|eúmdem|eúndem)', L[j]) and len(' '.join(out)) > 60: break
print('OCR prayer (pdf %d, line %d):' % (p, i))
print(' '.join(x.strip() for x in out if x.strip()))
nz = [j for j, x in enumerate(L) if x.strip()]
idx = sum(1 for j in nz if j <= i); tot = len(nz)
half = tot / 2.0
col = 'L' if idx < half else 'R'
y = (idx if idx < half else idx - half) / half * 100
y0 = max(0, int(y) - 6); y1 = min(100, int(y) + 24)
print('estimate col', col, 'y%%', int(y))
r = subprocess.run(['bash', '/home/claude/dominican-liturgy/tools/b09/eyetools/crop.sh', vol, str(p), col, str(y0), str(y1), '200'], capture_output=True, text=True)
print(r.stdout.strip())
