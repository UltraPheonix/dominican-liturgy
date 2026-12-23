#!/usr/bin/env python3
"""The tunes of the hymns which are chosen by the Hour, the season and the rank (Antiphonarium O.P. 1933, pp. 14-15, "De tono
Hymnorum"), one strophe each and the Amen, for tools/office/hymntones54.js. The words of the day are set under them by
js/chant.js (OPChant.hymn). Most tunes are already here as the tunes of Te lucis (C49-telucis-*.gabc: the same melodies); this
file makes those that are not. Each is the first strophe of the Antiphonary's own hymn (GregoBase id), read again on the page.
usage: python3 tools/chant/hymn_tunes33.py GREGOBASE.sqlite   (writes data/chant/op/A33-hy-*.gabc)"""
import sqlite3, json, re, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', '..', 'data', 'chant', 'op')
# key: (GregoBase id, mode, page, what it is)
T = {
 'vox':  (6616, '1', 'p. 23', 'Vox clara: Lauds in Advent; the little Hours on the Sundays of Advent and on the Vigil of Christmas'),
 'adc':  (9947, '1', 'p. 79', 'Ad cenam Agni: Eastertide, Doubles and above, and the little Hours on Sundays'),
 'pam':  (5653, '8', 'p. 144', 'Eastertide, weekdays, Semidoubles and below'),
 'pent': (6856, '7', 'p. 516', 'Beata nobis gaudia: Pentecost and its octave'),
 'dom6': (9902, '2', 'p. 49', 'Sundays of the year, Sext and None'),
 'fer':  (4869, '8', 'p. 143', 'weekdays outside Eastertide, the little Hours'),
 'agn':  (6678, '5', 'p. 763', 'Agnetis almae: St Agnes of Montepulciano'),
 'ant':  (5548, '7', 'p. 817', 'Ut Antonini gloriam: St Antoninus'),
 'comp': (5681, '2', 'p. 614', 'Dum crimen Adae: the Compassion of Our Lady'),
 'istd': (6414, '1', 'p. 74*', 'Iste Confessor and Virginis proles, Totum Duplex'),
 'isd':  (5218, '1', 'p. 76*', 'Iste Confessor and Virginis proles, Duplex'),
 'issd': (6944, '8', 'p. 77*', 'Iste Confessor and Virginis proles, Semiduplex and below'),
 'smtd': (5015, '7', 'p. 60*', 'Sanctorum meritis, Totum Duplex'),
 'smd':  (6588, '2', 'p. 62*', 'Sanctorum meritis, Duplex and below'),
 'ave':  (10008, '1', 'p. 5*', 'Ave maris stella, on the feasts of Our Lady'),
 'avesab': (5133, '7', 'p. 130*', 'Ave maris stella, in the Saturday Office of Our Lady'),
 'ecd':  (6808, '1', 'p. 24 (the page has the number IV, but the tune ends on re, and the Antiphonary of 1862, t. I p. 57, gives the same melody as mode I: the Amen of mode I)', 'Ecce jam noctis, on the Sundays of the year'),
 'ecf':  (4935, '4', 'p. 140', 'Ecce jam noctis, on the weekdays of the year'),
}
# Modus cantandi Amen post Hymnos, p. 13, by mode, written in the clef of the tune
AMEN = {('1', 'c4'): ('ded', 'cd'), ('2', 'f3'): ('fgf', 'ef'), ('4', 'c4'): ('efe', 'de'), ('5', 'c3'): ('ded', 'cd'), ('7', 'c3'): ('efe', 'de'), ('8', 'c4'): ('ghg', 'fg'), ('8', 'c3'): ('efe', 'de'), ('2', 'c3'): ('fgf', 'ef')}
# bars the page has and the transcription has not (second reading, 23 Dec 2026)
BAR = {'adc': ('di,(h) (;)', 'di,(h) (::)'), 'smtd': ('di(f)a(e) (;)', 'di(f)a(e) (::)')}
def main(db):
    d = sqlite3.connect('file:%s?mode=ro' % db, uri=True)
    for k, (i, mode, page, what) in T.items():
        f = os.path.join(OUT, '%d.gabc' % i)
        if os.path.exists(f): g = open(f, encoding='utf-8').read().split('%%')[-1]          # with its flats already set (tools/chant/FLATS.md)
        else:
            g = json.loads(d.execute('select gabc from gregobase_chants where id=?', (i,)).fetchone()[0])
            if isinstance(g, list): g = ' '.join(x[1] if isinstance(x, list) else str(x) for x in g)
            g = g.split('%%')[-1]
        g = re.sub(r'\s+', ' ', g.replace('\\n', ' ')).strip()
        am = re.search(r'A\(([^()]*)\)\s*men\.?\(([^()]*)\)', g)
        one = re.split(r'\s2\.\s*\(::\)|\s2\. |<i>In fine|\sA\([^()]*\)\s*men', g)[0].strip()
        clef = re.match(r'\((\w\d)\)', one)[1]
        one = re.sub(r'^\((\w\d)\)\s*(\(\))?\s*', r'(\1) ', one)
        one = one.replace("<sp>'ae</sp>", 'ǽ').replace("<sp>'oe</sp>", 'œ́').replace('~', '')
        one = re.sub(r'\(([;,])\d\)', r'(\1)', one)
        one = re.sub(r'(\s*\((::|:|;|,)\))+\s*$', '', one) + ' (::)'
        if k in BAR: assert BAR[k][0] in one, k; one = one.replace(BAR[k][0], BAR[k][1], 1)
        a = (am[1], am[2]) if am and am[1] and am[2] and k != 'ecd' else AMEN[(mode, clef)]
        a = tuple(re.sub(r'[~V>]', '', x) for x in a)
        open(os.path.join(OUT, 'A33-hy-%s.gabc' % k), 'w', encoding='utf-8').write(
            'name:%s;\noffice-part:Hymnus;\nmode:%s;\nbook:Antiphonarium O.P. 1933, %s;\n%%%%\n%s A(%s)men.(%s) (::)\n' % (what.replace(';', ','), mode, page, one, a[0], a[1]))
        print(k, one[:400], 'A', a, '' if am else '(p. 13)')
main(sys.argv[1])
