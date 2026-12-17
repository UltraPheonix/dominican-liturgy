#!/usr/bin/env python3
"""1954: the misprints and the reader's slips settled on the page images (17 Dec 2026), on the finished days (after finish24.py, before
posture.py; a second run changes nothing). Each: the text as it stood, the text now, why, with the page that shows the right form.
Kept as printed, though they looked wrong (the same in the other books): "Simus perénnes cælibes" (1909 p. 2, 1962); "canéntes te duc laude" (1909
vol. 1, pdf 1147; 1962); "ut sole luna" (1909); "in illórum víncula súffici" (p. 1061: to be put in their place); "In te vite datur vitæ" (p. 1679: Christ the
vine); "Homilía sancti Robérti Bellarmíno Epíscopi" (1962 II p. 709)."""
import glob, hashlib, json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
FIX = [
 ('descéndere dignántur, quia scílicet non coram occidénte se obmútuit', 'descéndere dignátur, qua scílicet non coram tondénte, sed coram occidénte se obmútuit',
  'misprint of 1924 (p. 374: "dignántur, quia scílicet non coram occidénte", a line left out) corrected from the Breviary of 1962, I, the same lesson (pdf 119)'),
 ('quo templum dedicátum est. Judæi solémniter', 'quo templum dedicátum est, Judæi solémniter', 'misprint of 1924 (p. 519: "est. Judæi") corrected from the Breviary of 1909 (vol. 1, pdf 495)'),
 ('ramos palmárum. et processérunt', 'ramos palmárum, et processérunt', 'misprint of 1924 (p. 522: "palmárum. et") corrected from the Breviary of 1909 (vol. 1, pdf 498)'),
 ('numquid auferebátis. Dómino potestátem', 'numquid auferebátis Dómino potestátem', 'a speck read as a full stop (p. 522); so the Breviary of 1909 (vol. 1, pdf 498)'),
 ('erant omnes pári ter sedéntes', 'erant omnes páriter sedéntes', 'the word divided at the line end without a hyphen (pdf 778)'),
 ('<r>Ant.</r> Grátia super grátiam múlier$', '<r>Ant.</r> Grátia super grátiam múlier sancta et pudoráta: omnis autem ponderátio non est digna continéntis ánimæ.',
  'the antiphon runs on into the second column of p. 125* (pdf 2025)'),
 ('Et réliqua. Homilía sancti Gregórii Papæ', 'Et réliqua.\n<r>Homilía sancti Gregórii Papæ</r>', 'the title of the homily had run on to the Gospel (p. 892)'),
 ('Suavíssimâ fragrántiâ. O\n\nMargaríta, pátriæ', 'Suavíssimâ fragrántiâ.\n\nO Margaríta, pátriæ', 'the O of the strophe stood at the end of the one before (1962, I p. 873)'),
 ('(Sérmo 47 de diversis)', '(Sermo 47 de diversis)', 'a speck read as an accent (p. 1402)'),
 ('quæ in fine Hora rum dici', 'quæ in fine Horarum dici', "the reader's slip corrected: a word divided at the line end (p. 1749)"),
]
def main():
    n = {}
    for f in sorted(glob.glob(R + '/data/office/20??/*.json')):
        d = json.load(open(f, encoding='utf-8'))
        if not d.get('fin'): continue
        B, K, ch = d['b'], d.get('k') or {}, False
        for rows in d['h'].values():
            for r in rows:
                a = B.get(r[0], ''); w = a; why = []
                for o, x, y in FIX:
                    if o.endswith('$'): z = '\n'.join(x if l == o[:-1] else l for l in w.split('\n'))     # ($: a whole line)
                    else: z = w.replace(o, x)
                    if z != w: w = z; why.append(y); n[o] = n.get(o, 0) + 1
                if w == a: continue
                i = hid(w); B[i] = w; k = K.get(r[0]); ch = True
                note = '; '.join([k] if isinstance(k, str) else []) + ('; ' if isinstance(k, str) else '') + '; '.join(why)
                K[i] = note
                if len(r) > 1 and r[1] == r[0]: r[1] = i
                elif 'Et réliqua.\n<r>Homilía sancti Gregórii Papæ' in w:                 # its English line, the same place
                    E, A = B[r[1]].split('\n'), w.split('\n'); q = A.index('<r>Homilía sancti Gregórii Papæ</r>')
                    if len(E) == len(A) - 1: E.insert(q, '<r>Homily of Saint Gregory, Pope</r>'); j = hid('en' + '\n'.join(E)); B[j] = '\n'.join(E); r[1] = j
                r[0] = i
        if ch:
            use = {x for rows in d['h'].values() for r in rows for x in r if x}
            d['b'] = {k: v for k, v in B.items() if k in use}; d['k'] = {k: v for k, v in K.items() if k in use}
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    for k, v in n.items(): print(v, k)
    if not n: print('fix24: nothing to change')
if __name__ == '__main__': main()
