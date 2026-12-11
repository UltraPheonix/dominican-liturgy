# Reads the notation of every page of the 1862 Antiphonarium (both tomes) with omr_read.py.
# Writes omr_out/<tome>/<page>.json (the staves: clef, notes with their pitch and place, bars, marks not recognised)
# and omr_out/summary.json. Nothing is guessed: a staff with an unknown clef or unknown marks is listed for checking.
import pymupdf, numpy as np, json, os, sys, time
from omr_read import read_page
out = 'omr_out'; summ = {}
for tome in ('t1', 't2'):
    d = pymupdf.open(f'../pdfs/antiphonarium_1862_{tome}.pdf'); os.makedirs(f'{out}/{tome}', exist_ok=True)
    S = summ[tome] = {'pages': 0, 'staves': 0, 'notes': 0, 'clef_unknown': 0, 'marks_unknown': 0, 'custos': 0, 'worst': []}
    t0 = time.time()
    for i in range(len(d)):
        pix = d[i].get_pixmap(dpi=300, colorspace=pymupdf.csGRAY)
        g = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w)
        st = read_page(g)
        if not st: continue
        clean = []
        for s in st:
            clean.append({'ys': [round(float(y), 1) for y in s['ys']], 'x0': int(s['x0']), 'x1': int(s['x1']), 's': round(float(s['s']), 2), 'clef': s['clef'],
                          'notes': [{'p': n['p'], 'x': round(float(n['x']), 1), 'shape': n['shape']} for n in s['notes']],
                          'custos': [round(float(n['x']), 1) for n in s['items'] if n['t'] == 'custos'],
                          'unknown': [[int(n['x']), int(n['y']), int(n['w']), int(n['h'])] for n in s['items'] if n['t'] == '?'],
                          'vlines': [[int(v) for v in b] for b in s['vlines']]})
        json.dump(clean, open(f'{out}/{tome}/{i:04d}.json', 'w'))
        S['pages'] += 1; S['staves'] += len(clean); S['notes'] += sum(len(c['notes']) for c in clean)
        cu = sum(1 for c in clean if c['clef'] == '?'); mu = sum(len(c['unknown']) for c in clean)
        S['clef_unknown'] += cu; S['marks_unknown'] += mu; S['custos'] += sum(len(c['custos']) for c in clean)
        if cu or mu: S['worst'].append([i, cu, mu])
        if i % 50 == 0: print(tome, i, '%.0fs' % (time.time() - t0), flush=True)
    S['worst'].sort(key=lambda w: -(w[1] + w[2]))
    S['worst'] = S['worst'][:40]
json.dump(summ, open(f'{out}/summary.json', 'w'))
print(json.dumps({t: {k: v for k, v in s.items() if k != 'worst'} for t, s in summ.items()}))
