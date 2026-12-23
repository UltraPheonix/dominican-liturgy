#!/usr/bin/env python3
"""scj54.py: the last strophe of the hymns in the Octave of the Sacred Heart, 1954 Office (23 Dec. 2026).

"Hic tonus et stropha Gloria tibi, Domine, Qui Corde, cantantur ad omnes Hymnos ejusdem metri per totam Octavam, etiam in festis Sanctorum, nisi aliter
notetur" (Antiphonarium S.O.P. 1933, supplement, p. 4**, pdf 1211, read on the page image; at Compline printed out with it: ibid. and Completorium S.O.P.
1949, pp. 72-73, "In festo et per Octavam"). From Compline of the eve to Compline of the octave day; the feasts of our Lady keep their own two strophes.
Before this script Prime, Terce, Sext, None, Compline and the Saints' hymns of the metre had the ordinary last strophe. Run by tools/office/after.sh."""
import datetime as dt, glob, hashlib, json, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/data/office/'
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
LA = 'Glória tibi, Dómine,<br> Qui Corde fundis grátiam,<br> Cum Patre et Sancto Spíritu<br> In sempitérna sǽcula.'
EN = 'Glory be to thee, O Lord, who from thy Heart pourest forth grace, with the Father and the Holy Ghost, unto everlasting ages.'
OLD = re.compile(r'\n(?:Deo Patri sit glória,|Præsta,? Pater piíssime,|Præsta,? Pater omnípotens,|Sit,? Christe,? Rex piíssime,?)<br>[^\n]*(?=\nAmen\.)')
OLDEN = re.compile(r'\n[^\n]+(?=\nAmen\.)')
WHY = ('; the last strophe: "Hic tonus et stropha Glória tibi, Dómine, Qui Corde, cantantur ad omnes Hymnos ejusdem metri per totam Octavam, etiam in festis Sanctorum" '
       '(Antiphonarium S.O.P. 1933, supplement, p. 4**, pdf 1211; Completorium S.O.P. 1949, pp. 72-73)')
def easter(y):
    a, b, c = y % 19, y // 100, y % 100; d, e = divmod(b, 4); f = (b + 8) // 25; g = (b - f + 1) // 3; h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451; return dt.date(y, (h + l - 7 * m + 114) // 31, (h + l - 7 * m + 114) % 31 + 1)
def main():
    C = json.load(open(R + 'common.json', encoding='utf-8')); C = C.get('b', C); n = 0; days = 0
    for f in sorted(glob.glob(R + '20*/*.json')):
        d = dt.date.fromisoformat(f[-15:-11] + '-' + f[-10:-5]); z = (d - easter(d.year)).days
        if not 67 <= z <= 75: continue
        D = json.load(open(f, encoding='utf-8')); ch = 0
        if D.get('src') != 'b24a': continue
        for H, rows in D['h'].items():
            if z == 67 and not (H in ('Vespera', 'Completorium') and 'Cordis Jesu' in (D.get('tv') or [''])[0]): continue
            if z == 75 and H in ('Vespera', 'Completorium') and 'Cor Jesu' not in (D.get('tv') or D['t'])[0]: continue
            for r in rows:
                la = D['b'].get(r[0]) or C.get(r[0]) or ''
                if not la.startswith('<h>Hymnus') or 'Qui natus es de V' in la: continue
                x = OLD.sub('\n' + LA, la)
                if x == la: continue
                en = D['b'].get(r[1]) or C.get(r[1]) or ''; y = OLDEN.sub('\n' + EN, en); assert y != en and y.count(EN) == 1, (f, H)
                k = D.get('k', {}).get(r[0], ''); r[0], r[1] = hid(x), hid(y); D['b'][r[0]] = x; D['b'][r[1]] = y; D.setdefault('k', {})[r[0]] = k + WHY; ch += 1
        if ch:
            use = {i for rs in D['h'].values() for r in rs for i in r if isinstance(i, str)}
            for q in ('b', 'k'): D[q] = {k: v for k, v in D[q].items() if k in use} if q in D else {}
            json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); n += ch; days += 1
    print('scj54: hymns', n, 'on', days, 'days')
if __name__ == '__main__': main()
