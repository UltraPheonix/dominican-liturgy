# Cuts the book's flat sign from page 181 of tome 1 (pdf 186), first staff, before "nit" (Graduale: gxghv): t_flat.npy
import pymupdf, numpy as np, cv2
from omr_read import read_page
d = pymupdf.open('../pdfs/antiphonarium_1862_t1.pdf'); pix = d[185].get_pixmap(dpi=300, colorspace=pymupdf.csGRAY)
g = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w)
S = read_page(g)[0]
R, ox, top, s = S['R'], S['ox'], S['top'], S['s']
x0, x1, y0, y1 = 1280 - ox, 1325 - ox, 158 - top, 232 - top
c = (R[y0:y1, x0:x1] > 0).astype(np.uint8)
c[c.mean(1) > 0.8] = 0                      # staff-line rows left in the crop
c[-3:] = 0                                   # and the next line's top
k, lab, st, _ = cv2.connectedComponentsWithStats(c, 8)
keep = [j for j in range(1, k) if st[j, 4] >= 0.15 * st[1:, 4].max()]; c = np.isin(lab, keep).astype(np.uint8)    # the sign (stem and bowl)
rr = np.where(c.any(1))[0]; cc = np.where(c.any(0))[0]
c = c[rr[0]:rr[-1] + 1, cc[0]:cc[-1] + 1]
L = [y - top for y in S['ys']]
anchor = (L[1] + L[2]) / 2.0 - (y0 + rr[0])          # the flat stands on g: the space between the second and third lines
np.save('t_flat.npy', {'img': c, 'anchor': anchor, 's': s}, allow_pickle=True)
print(c.shape, anchor, s)
for r in c[::3]: print(''.join('#' if v else '.' for v in r))
