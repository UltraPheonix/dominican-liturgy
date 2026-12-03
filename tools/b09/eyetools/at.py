"""at.py VOL PDF LINE [SPAN] : crop the column region of the re-OCR line LINE (1-based) on pdf page PDF"""
import sys, subprocess
v, p, ln = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); span = int(sys.argv[4]) if len(sys.argv) > 4 else 26
L = open('/tmp/b09/ocr/%s-%04d.txt' % (v, p)).read().split('\n')
nz = [j for j, x in enumerate(L) if x.strip()]; i = ln - 1
idx = sum(1 for j in nz if j <= i); half = len(nz) / 2.0
col = 'L' if idx < half else 'R'; y = (idx if idx < half else idx - half) / half * 100
y0 = max(0, int(y) - 6); y1 = min(100, y0 + span)
print(subprocess.run(['bash', '/home/claude/dominican-liturgy/tools/b09/eyetools/crop.sh', v, str(p), col, str(y0), str(y1), '200'], capture_output=True, text=True).stdout.strip())
