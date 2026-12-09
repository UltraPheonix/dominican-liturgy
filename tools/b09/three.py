#!/usr/bin/env python3
"""three.py VOL PDFPAGE [PDFPAGE2]: the three machine readings of a page of the 1909 Breviary, for the eye pass.
A = tools/b09/ocr (two-column OCR), B = tools/b09/ocr_json/perfect (careful re-OCR, Dec 2026), C = tools/b09/text (IA text layer).
None is authoritative: the PAGE IMAGE is (render it: pdftoppm -f N -l N -r 130 -gray -png /tmp/b09/b{VOL}.pdf out)."""
import sys, gzip, json, re, os
B09 = __import__('os').path.dirname(__import__('os').path.abspath(__file__))
vol, p1 = sys.argv[1], int(sys.argv[2]); p2 = int(sys.argv[3]) if len(sys.argv) > 3 else p1
def pages(path):
    out, cur, buf = {}, None, []
    for line in gzip.open(path, 'rt', encoding='utf8', errors='replace'):
        m = re.match(r'\f?### (\d+)\s*$', line)
        if m:
            if cur is not None: out[cur] = ''.join(buf)
            cur, buf = int(m.group(1)), []
        else: buf.append(line)
    if cur is not None: out[cur] = ''.join(buf)
    return out
A = pages(f'{B09}/ocr/v{vol}.txt.gz'); C = pages(f'{B09}/text/v{vol}.txt.gz')
P = {pg['pdf_page']: pg['text'] for pg in json.load(open(f'{B09}/ocr_json/perfect/v{vol}.json'))['pages']}
for p in range(p1, p2 + 1):
    print(f'================ vol {vol} pdf page {p} ================')
    print('--- A (ocr) ---'); print(A.get(p, '(none: this OCR covers only part of the volume)'))
    print('--- B (perfect) ---'); print(P.get(p, '(none)'))
    print('--- C (IA layer) ---'); print(C.get(p - 1, '(none)')[:3000])
