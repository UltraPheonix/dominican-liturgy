#!/usr/bin/env python3
"""Tunes of Te lucis which GregoBase has not as a hymn of the Antiphonarium, transcribed from the pages (the lead, 23 Dec 2026):
the Completorium O.P. of 1949 (Suarez) and that of 1911 (Cormier). Each line of the first strophe, one group for each syllable.
usage: python3 tools/chant/telucis_more.py   (writes data/chant/op/C49-telucis-*.gabc, C11-telucis-*.gabc)
js/office.js sings the page's own strophes to the first one (OPChant.hymn, js/chant.js)."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'chant', 'op')
S1 = "Te lu-cis an-te tér-mi-num, Re-rum Cre-á-tor, pó-sci-mus, Ut só-li-ta cle-mén-ti-a Sis præ-sul ad cu-stó-di-am."
S2 = "Pro-cul re-cé-dant sóm-ni-a, Et nó-cti-um phan-tás-ma-ta: Ho-stém-que no-strum cóm-pri-me, Ne pol-lu-án-tur cór-po-ra."
PRAESTA = "Præ-sta, Pa-ter om-ní-po-tens, Per Je-sum Chri-stum Dó-mi-num, Qui te-cum in per-pé-tu-um Re-gnat cum San-cto Spí-ri-tu."
MARIA = "Ma-rí-a, Ma-ter grá-ti-æ, Ma-ter mi-se-ri-cór-di-æ, Tu nos ab ho-ste pró-te-ge, Et ho-ra mor-tis sú-sci-pe."
NATUS = "Gló-ri-a ti-bi, Dó-mi-ne, Qui na-tus es de Vír-gi-ne, Cum Pa-tre et San-cto Spí-ri-tu, In sem-pi-tér-na sǽ-cu-la."
T = {
 # St Augustine (28 Aug.), St Rose (30 Aug.): C49 pp. 99-100; 1911 pp. 146-147, the same
 'C49-telucis-aug': ('8', 'Completorium O.P. 1949, pp. 99-100 (transcribed from the page; 1911, pp. 146-147, the same)',
   'g hi j ih g h f g|i k j i k ji h g|g h f g e fe d c|g hi j ih g h f g', 'ghg fg', [PRAESTA]),
 # St Louis Bertrand (10 Oct.): C49 pp. 109-110; 1911 pp. 156-157, the same
 'C49-telucis-ber': ('6', 'Completorium O.P. 1949, pp. 109-110 (transcribed from the page; 1911, pp. 156-157, the same)',
   'f ghg f e f g e f|hj ixi h g h jkj iyi j|j h f g h ixih g h|h j fe f gh g f f', 'fgf ef', [PRAESTA]),
 # Our Lady, Mediatrix of all graces (31 May), outside Easter time: C49 p. 93
 'C49-telucis-med': ('8', 'Completorium O.P. 1949, p. 93 (transcribed from the page)',
   'e g h g h j j i|j k j h i h h g|g k l j i h j k|g h g f e d g g', 'ghg fg', [MARIA, NATUS]),
 # the Commemoration of the Passion: 1911 pp. 87-88
 'C11-telucis-pas': ('1', 'Completorium O.P. 1911 (Cormier), pp. 87-88 (transcribed from the page)',
   'f gh ixi hvGF g ghg f ed|g g h fvED f ef dc cd|d d f dc f f!gh g gf|f fh/ixivHG h fvED f ef dc cd', 'ded cd', [PRAESTA]),
 # the Translation of St Peter Martyr (4 June), after Trinity: 1911 pp. 130-131
 'C11-telucis-pmt': ('1', 'Completorium O.P. 1911 (Cormier), pp. 130-131 (transcribed from the page)',
   'd ixhiHG f ed c f g h|h j k ixjvIH g j ixihi h|j k j hgh f g gfg h|d f!gh g fvED c f ede d', 'ded cd', [PRAESTA]),
}
for name, (mode, book, mel, amen, extra) in T.items():
    L = [l.split() for l in mel.split('|')]; assert [len(l) for l in L] == [8] * 4, (name, [len(l) for l in L]); out = []
    for si, st in enumerate([S1, S2] + extra):
        syl = [x + (' ' if i == len(w.split('-')) - 1 else '') for w in st.split() for i, x in enumerate(w.split('-'))]
        M = [list(l) for l in L]
        if st is NATUS: M[2].insert(3, M[2][2])               # 'tre et': a note for each, as printed
        assert len(syl) == sum(map(len, M)), (name, si, len(syl)); it = iter(syl); t = ''
        for li, l in enumerate(M):
            for n in l: x = next(it); t += x.rstrip() + '(' + n + ')' + (' ' if x.endswith(' ') else '')
            t += ['(::) ', '(:) ', '(;) ', '(::) '][li]
        out.append(('%d. ' % (si + 1) if si else '') + t.strip())
    a, m = amen.split()
    open(os.path.join(OUT, name + '.gabc'), 'w', encoding='utf-8').write('name:Te lucis ante terminum;\noffice-part:Hymnus;\nmode:%s;\nbook:%s;\n%%%%\n(c4) %s A(%s)men.(%s) (::)\n' % (mode, book, ' '.join(out), a, m))
    print(name)
