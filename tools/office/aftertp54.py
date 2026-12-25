#!/usr/bin/env python3
"""aftertp54.py: the Allelúia of Paschaltide in the antiphons and versicles said after the Hours (Salve Regína, Pie Pater Domínice, Post partum,
Ora pro nobis, Fiat pax), in the 1954 Office (25 Dec. 2026).

"¶ In omni Officio usque ad festum Trinitatis exclusive addatur Allelúia in fine Invitatoriorum, Antiphonarum, Responsoriorum et Versiculorum"
(Breviarium S.O.P. 1924, p. 623, pdf 701, read on the page image); § III (p. [18], pdf 38): "in fine Invitatorii et omnium Antiphonarum, Versiculorum
et Responsoriorum, additur Alleluia". So the Compline of 1924 prints the same Salve Regína and its versicles with "T. P. Allelúia" (pp. 52-53, pdf 130-131), and the Office
of 1909 has them so (tools/b09/build.py, aftertp9, by the same rubric there). From Easter Day ("Salve Regina et Pie Pater ... omittantur usque ad Pascha
exclusive", p. 553, pdf 631) to None of the Saturday before the Trinity: its Vespers are the first of the Trinity.
Run in after.sh after posture.py; a second run changes nothing."""
import datetime, glob, hashlib, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
WORDS = ('Salve Regína, mater', 'Pie Pater Domínice', 'Post partum Virgo invioláta permansísti', 'Dei Génitrix intercéde pro nobis',
         'Ora pro nobis beáte Pater Domínice', 'Ut digni efficiámur promissiónibus Christi', 'Fiat pax in virtúte tua', 'Et abundántia in túrribus tuis')
CITE = ('; Paschaltide: "In omni Officio usque ad festum Trinitatis exclusive addatur Allelúia in fine Invitatoriorum, Antiphonarum, Responsoriorum et Versiculorum" '
        '(Brev. S.O.P. 1924, p. 623, pdf 701)')
def easter(y):
    a, b, c = y % 19, y // 100, y % 100; d, e = b // 4, b % 4; g = (8 * b + 13) // 25; h = (19 * a + b - d - g + 15) % 30; i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451; n = h + l - 7 * m + 114
    return datetime.date(y, n // 31, n % 31 + 1)
def add(la, en):
    j = la.index(WORDS[0]); L, E = la.split('\n'), en.split('\n'); q = la[:j].count('\n')
    if len(L) != len(E): raise SystemExit('aftertp54: Latin and English of unlike length: ' + la[:80])
    for n in range(q, len(L)):
        if any(w in L[n] for w in WORDS) and 'llelúia' not in L[n]:
            L[n] = re.sub(r'\.?\s*$', '', L[n]) + ', allelúia.'; E[n] = re.sub(r'\.?\s*$', '', E[n]) + ', alleluia.'
    return '\n'.join(L), '\n'.join(E)
def main():
    B = R + '/data/office/'; C = json.load(open(B + 'common.json', encoding='utf-8')); C = C.get('b', C); n = 0
    for f in sorted(glob.glob(B + '20??/*.json')):
        d = datetime.date.fromisoformat(f[-15:-5].replace('/', '-')); k = (d - easter(d.year)).days
        if not 0 <= k <= 55: continue
        D = json.load(open(f, encoding='utf-8')); ch = 0
        for h, rows in D['h'].items():
            if h == 'Completorium' or k == 55 and h == 'Vespera': continue
            for r in rows:
                la, en = (D['b'].get(r[0]) or C.get(r[0]) or ''), (D['b'].get(r[1]) or C.get(r[1]) or '') if len(r) > 1 and r[1] else ''
                if WORDS[0] not in la or WORDS[1] not in la: continue
                a, b = add(la, en)
                if a == la: continue
                i, j = hid(a), hid('en' + b); D['b'][i], D['b'][j] = a, b; c = (D.get('k') or {}).get(r[0])
                if c is not None: D['k'][i] = c + CITE
                r[0], r[1] = i, j; ch += 1
        if not ch: continue
        use = {y for rs in D['h'].values() for r in rs for y in r if isinstance(y, str)}
        D['b'] = {x: v for x, v in D['b'].items() if x in use}
        if 'k' in D: D['k'] = {x: v for x, v in D['k'].items() if x in use}
        json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); n += ch
    print('aftertp54: %d Hours of Paschaltide given their Allelúia after the Office' % n)
if __name__ == '__main__': main()
