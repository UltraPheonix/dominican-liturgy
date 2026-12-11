"""Proof sheets: every page of notation with what the reader made of it written on the scan, for checking by eye.
Above each note its pitch letter (blue); under the words each syllable as it will go into the GABC, red at the place
its notes begin; bars in green; marks not recognised boxed in orange; anything to check listed at the staff's end.
usage: python3 omr_proof.py t1 FIRST LAST   -> omr_proof/t1_FIRST-LAST.pdf"""
import sys, os, json, numpy as np, cv2, pymupdf
import omr_words as OW

tome, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
d = pymupdf.open(f'../pdfs/antiphonarium_1862_{tome}.pdf')
os.makedirs('omr_proof', exist_ok=True)
out = pymupdf.open()
for i in range(a, b + 1):
    P = OW.page_parts(tome, i, d)
    if not P: continue
    res = OW.join(P)
    json.dump(res, open(f'omr_out/{tome}/{i:04d}.gabc.json', 'w'), ensure_ascii=False, default=lambda o: o.item())
    im = cv2.cvtColor(P['g'], cv2.COLOR_GRAY2BGR)
    im = cv2.addWeighted(im, 0.55, np.full_like(im, 255), 0.45, 0)        # the scan paler, the reading stands out
    for st in res:
        s = st['s']; L = st['ys']
        for pl in st['place']:
            for (x, y, p) in pl['notes']:
                cv2.putText(im, p, (int(x) - 7, int(y - 0.55 * s)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 60, 0), 2)   # just over its note
            cv2.putText(im, pl['t'], (int(pl['x']) + 3, int(L[3] + 1.35 * s)), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 210), 2)
            cv2.line(im, (int(pl['x']), int(L[3] + 0.6 * s)), (int(pl['x']), int(L[3] + 1.5 * s)), (0, 0, 210), 2)
        for bb in st['bars']:
            cv2.putText(im, bb['k'], (int(bb['x']) - 5, int(L[0] - 1.6 * s)), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 150, 0), 2)
        for (x, y, w, h) in st['unknown']:
            cv2.rectangle(im, (int(x), int(y)), (int(x + w), int(y + h)), (0, 140, 255), 3)
        cv2.putText(im, st['clef'], (int(st['x0'] - 2.6 * s), int(L[1])), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 120, 0) if st['clef'] != '?' else (0, 140, 255), 2)
        if st['check']:
            cv2.putText(im, '; '.join(st['check'])[:60], (int(st['x0']), int(L[0] - 2.3 * s)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 140, 255), 2)
    ok, buf = cv2.imencode('.jpg', cv2.resize(im, None, fx=0.6, fy=0.6), [cv2.IMWRITE_JPEG_QUALITY, 70])
    pg = out.new_page(width=612, height=792)
    pg.insert_image(pg.rect, stream=buf.tobytes())
    pg.insert_text((20, 16), f'1862 Antiphonarium {tome}, pdf page {i + 1}', fontsize=8, color=(0.4, 0.4, 0.4))
if len(out): out.save(f'omr_proof/{tome}_{a}-{b}.pdf', garbage=3, deflate=True)
print('omr_proof/%s_%d-%d.pdf' % (tome, a, b), len(out), 'pages')
