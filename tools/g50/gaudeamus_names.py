#!/usr/bin/env python3
"""gaudeamus_names.py: the Introit Gaudeamus with the names that the Graduale itself sets to notes.
Graduale O.P. 1950 (and 1928), pp. 52*-53*: "In praecedenti Officio, nomina Sanctorum diversimode cantantur prout infra notatur".
Only the names printed there; every other name stays as the Missal's text without notes (tools/handoff/RULINGS.md: "use notated chant
only where a Dominican book prints the melody with that name, never adapt it ourselves"). Read on the enlarged pages of both books,
24 Dec 2026. The rest is gabc/4291.gabc (p. 51*). The flat holds to the end of the printed line (tools/chant/FLATS.md), so it stands on
Mariae, Monicae, Zedislavae and Magdalenae too, as Joseph ruled for Elisabeth.
Writes gabc/op-g50-gaudeamus-*.gabc and data/masses.js (chants, trans, the Introit of each Mass). Can be run again."""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
V = ' Vír(h)gi(ixhih)nis,(h) (:)'; BV = 'be(f)á(g)tæ(f) '; BM = 'be(fh)á(h)tæ(gjjv) '
# file: (name in Latin, Mass, notes from "beatae" to the bar, English name, page and heading)
VM, VN, NN = 'In Festo S. Agathæ, Virg. et Mart.', 'In Festo Virg. non Mart.', 'In Festo nec Virg. nec Mart.'
N = {
 'agathae': ('Agathae', 'S0205', BV + 'A(fh)ga(h)thæ(h) Vír(gj)gi(j)nis(j) et(h) Már(h)ty(ixhih)ris,(h) (:)', 'Agatha, Virgin and Martyr', '52*', VM),
 'rosae': ('Rosae', 'S0830', BV + 'Ro(fh)sæ(gjjv)' + V, 'Rose, Virgin', '52*', VN),
 'stephanae': ('Stephanae', 'S0102b', BV + 'Sté(fh)pha(h)næ(gjjv)' + V, 'Stephana, Virgin', '52*', VN),
 'agnetis': ('Agnetis', 'S0420', BV + 'A(fh)gné(h)tis(gjjv)' + V, 'Agnes, Virgin', '52*', VN),
 'margaritae': ('Margaritae Virginis', 'S0413b', BV + 'Mar(fh)ga(h)rí(h)tæ(gjjv)' + V, 'Margaret, Virgin', '52*', VN),
 'scholasticae': ('Scholasticae', 'S0210', BV + 'Scho(fh)lá(h)sti(g)cæ(gjjv)' + V, 'Scholastica, Virgin', '52*', VN),
 'bartholomaeae': ('Mariae Bartholomaeae', 'S0528b', BV + 'Ma(fh)rí(h)æ(h) Bar(gj)tho(j)lo(j)mǽ(j)æ(j)' + V, 'Mary Bartholomew, Virgin', '52*', VN),
 'annae': ('Annae', 'S0726', BM + 'An(ixhih)næ,(h) (:)', 'Anne', '52*', NN),
 'mariae': ('Mariae', 'S0130b', BM + 'Ma(h)rí(ixhih)æ,(h) (:)', 'Mary', '52*', NN),
 'monicae': ('Monicae', 'S0504', BM + 'Mó(h)ni(ixhih)cæ,(h) (:)', 'Monica', '52*', NN),
 'margaritae-viduae': ('Margaritae', 'S1127b', BM + 'Mar(h)ga(h)rí(ixhih)tæ,(h) (:)', 'Margaret', '52*', NN),
 'magdalenae': ('Mariae Magdalenae', 'S0722', BV + 'Ma(fh)rí(h)æ(gjjv) Mag(h)da(h)lé(ixhih)næ,(h) (:)', 'Mary Magdalen', '52*', NN),
 'franciscae': ('Joannae Franciscae', 'S0821', BV + 'Jo(fh)án(h)næ(gjjv) Fran(h)cí(ixhih)scæ,(h) (:)', 'Jane Frances', '53*', NN),
 'zedislavae': ('Zedislavae', 'S0103b', BM + 'Ze(h)dís(h)la(ixhih)væ,(h) (:)', 'Zdislava', '53*', NN),
}
SEG = 'be(f)á(g)tæ(f) <i>N</i>...,(fh////h////gjjv) Vír(h)gi(ixhih)nis,(h) (:)'
SOL = 'so(f)lem(f)ni(g)tá(gh/jh)te(ghg)'; PAS = 'pas(f)si(g)ó(gh/jh)ne(ghg)'          # St Agatha: "de cujus passione"
src = open(R + '/gabc/4291.gabc', encoding='utf-8').read(); base = src.partition('%%')[2]
assert base.count(SEG) == 1 and base.count(SOL) == 1
F = R + '/data/masses.js'; s = open(F, encoding='utf-8').read(); head, js = s.split('var DOMINICAN = ', 1)
D, end = json.JSONDecoder().raw_decode(js); tail = js[end:]
T0 = D['trans']['4291']; assert 'blessed N., Virgin' in T0['t']
if 'P.T.' not in T0['t']: T0['t'] = T0['t'].replace('the Son of God. ℣', 'the Son of God. (P.T. Alleluia, alleluia.) ℣')
for k, (la, mass, seg, en, pg, hd) in N.items():
    i = 'op-g50-gaudeamus-' + k; b = base.replace(SEG, seg)
    if k == 'agathae': b = b.replace(SOL, PAS)
    note = '% p. 52* prints "Magdaléne"; the Missal of 1939 has Magdalénæ, as here.\n' if k == 'magdalenae' else ''
    h = ('name:Gaudeamus (beatae %s);\noffice-part:Introitus;\nmode:1;\nbook:Graduale O.P., 1950, p. 51*, with the name as p. %s prints it ("%s");\n'
         'transcriber:p. 51*: GregoBase 4291 (Innocent Smith OP), checked against the page; the name read from p. %s of the Graduales of 1950 and 1928, 24 Dec 2026;\n%s%%%%' % (la, pg, hd, pg, note))
    open(R + '/gabc/%s.gabc' % i, 'w', encoding='utf-8').write(h + b)
    D['chants'][i] = {'p': 'in', 'i': 'Gaudeamus... beatae ' + la.replace(' Virginis', ''), 'pg': '51*-' + pg}
    t = T0['t'].replace('blessed N., Virgin', 'blessed ' + en)
    if k == 'agathae': t = t.replace('at whose solemnity', 'at whose passion')
    D['trans'][i] = dict(T0, t=t)
    for x in D['masses'][mass]['parts']['in']:
        if x['id'] in (4291, i):
            x['id'] = i; x.pop('m39text', None); x.pop('m39en', None); x['v50'] = 'G50 (and G28) p. %s, "%s": the name with its own notes' % (pg, hd)
# the Crown of Thorns (24 April, always in Easter time): the book prints the three Alleluias as part of the Introit (p. 453)
t = D['trans']['4290']; t['t'] = t['t'].replace('the Son of God. ℣', 'the Son of God, alleluia, alleluia, alleluia. ℣')
new = head + 'var DOMINICAN = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + tail
print(len(s), len(new), tail[:20])
if '--dry' not in sys.argv: open(F, 'w', encoding='utf-8').write(new)
