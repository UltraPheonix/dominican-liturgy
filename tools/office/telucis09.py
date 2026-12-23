#!/usr/bin/env python3
"""The tune of Te lucis at Compline in the 1909 Office, by the Completorium O.P. of 1911 (Cormier): each day file gets
'tl': [tune, page of the rule]. The rule for every feast is printed in the book (pp. 9-14 the common tunes, pp. 38-92 the
Proper of the Time, pp. 92-164 the Proper of Saints). js/office.js sings the page's own words, strophe by strophe, to the first
strophe of that tune (data/chant/op/C49-telucis-<tune>.gabc: compared with the print of 1911; C11-telucis-<tune>.gabc where the
book of 1949 has it not).      Usage: telucis09.py [--list] [--check]"""
import json, glob, re, datetime as dt, sys, os, unicodedata, collections
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'; BASE = W + 'data/office1909/'
C = json.load(open(BASE + 'common.json', encoding='utf-8')); C = C.get('b', C)
def nz(s): return ''.join(c for c in unicodedata.normalize('NFD', s.replace('æ', 'ae').replace('œ', 'oe').replace('ǽ', 'ae').replace('Æ', 'Ae')) if not unicodedata.combining(c))
def easter(y):
    a, b, c = y % 19, y // 100, y % 100; d, e = divmod(b, 4); f = (b + 8) // 25; g = (b - f + 1) // 3; h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451; return dt.date(y, (h + l - 7 * m + 114) // 31, (h + l - 7 * m + 114) % 31 + 1)
# (words of the title, tune, page). Feasts with a tune of their own
OWN = [(r'Nominis Jesu', 'hn', 102), (r'Cordis Jesu', 'hn', 91), (r'Commemoratio(nis)? Passionis', 'pas', 87), (r'Translatio(nis)? S\. Thomae|S\. Thomae? de Aquino', 'tom', 104),
       (r'Catharinae de Ric', 'crc', 110), (r'Septem.*(Fundator|Servorum)', 'alb', 111), (r'(Translatio.*S\. Petri Mart)|S\. Petri Mart\w* O', 'pmt', 130), (r'Mariae Magdalen', 'mm', 134),
       (r'^(Octava |Dies infra Octavam |Translatio |Commemoratio )?S\. P\. N\. Dominici', 'spd', 136), (r'Transfiguratio', 'spd', 137), (r'(S\. Augustini|Conversio.*Augustini)', 'aug', 146),
       (r'Rosarii', 'ros', 150), (r'Angelorum Custod', 'ang', 152), (r'S\. (P\. N\. )?Francisci (Conf|$|~)|Octava S\. P\. N\. Francisci', 'fra', 154), (r'Ludovici Bertrand', 'ber', 156),
       (r'Teresiae', 'ter', 158), (r'Omnium Sanctorum', 'os', 161)]
# feasts of our Lady sung 'ut in Conceptione Immaculata' or 'ut in Assumptione' (the same tune, pp. 95, 139)
MARY = r'B\. Mariae V|Beatae Mariae V|B\. Mariae ~|Nominis Mariae|Domus Lauretan|Mariae ad Nives|Mariae de Mercede|Cordis B\. Mariae|Monte Carmelo'
NOTMARY = r'(Sponsi|Matris|Patris|Servorum) B\. Mariae|Joseph|Joachim|Annae'
SOLEMN = r'Nativitas? S\. Joannis Bapt|Nativitatis? S\. Joannis Bapt|SS\. (Apostolorum )?Petri et Pauli|S\. Michaelis Arch|Catharinae Senensis V'
II = r"""Andreae Apost|S\. Nicolai Ep|S\. Thomae Apost|S\. Vincentii Mart|Raymundi|Conversio(nis)? S(ancti|\.) Pauli|Mathiae|Matthiae|Barnabae|Joannis.*Soc(iorum|\.)|S\. Jacobi Apost|S\. Annae|Bartholomaei Apost|
Exaltatio(nis)? [Ss](anctae|\.) Crucis|Matthaei Apost|S\. Lucae|Simonis et Judae|Reliquia|S\. Martini Ep|S\. Catharinae V(irg)?\.? et M|Vincentii Ferrer|S\. Marci|Philippi et Jacobi|Inventio(nis)? [Ss](anctae|\.) Crucis|S\. Joachim|Joseph""".replace('\n', '')
def tune(d, D):
    eve = bool(D.get('tv')); t = nz((D.get('tv') or D['t'])[0]); fd = d + dt.timedelta(1) if eve else d        # the Office of this Compline, and its day
    name, _, rank = [x.strip() for x in (t + ' ~ ').partition(' ~ ')][:3]; rank = rank.strip(' ~'); md = d.month * 100 + d.day; f = (d - easter(d.year)).days; wd = d.weekday(); we = wd >= 5
    octv = bool(re.match(r'(Dies )?(infra )?Octava|In Octava|Dies infra|(Prima|Secunda|Tertia|Quarta|Quinta|Sexta) die infra', name, re.I))
    if re.search(r'Nominis Jesu', name): return 'hn', 102
    if md >= 1224 or md <= 104: return 'nat', 41
    if md <= 113: return 'epi', 45 if re.search('Inventio|Familia', name) else 43
    own = next(((k, p) for rx, k, p in OWN if re.search(rx, name) and not (k == 'os' and re.search('Commemoratio', name)) and not (k == 'fra' and re.search('Xaverii|Borgia|Sales|Hieronymi|Paula|Carac|Capillas|Regis|Solan', name))), None)
    mary = re.search(MARY, name) and not re.search(NOTMARY, name)
    if mary and not own:
        if re.search(r'Mariae ad Nives', name): return ('bvma' if we else 'bvmb'), 137
        if not octv: return 'bvma', 95
    if re.search(SOLEMN, name) and not octv and not re.search('Cathedra|Vincul|Dedicatio|Translatio', name): return 'i', 9
    if 59 <= f <= 67 and not own: return 'cc', 85
    if own: return own
    if 55 <= f <= 58: return 'tri', 83                       # Monday and Tuesday too, 'etiam in festis Sanctorum, nisi aliter notetur'
    # within the Octaves which have a tune of their own: every day, the feasts of Saints too (p. 14)
    if 1208 <= md <= 1215: o8 = we or octv and 'Dies infra' not in name; return ('bvma', 97) if o8 else ('bvmb', 96)
    if 803 <= md <= 811: return 'spd', 137
    if 815 <= md <= 822:
        if re.search('Hyacinthi', name): return 'bvma', 142
        if md >= 821 or re.search('Joachim', name): return 'bvma', 145
        return 'bvmb', 141
    if 827 <= md <= 904: return 'aug', 146
    ros = dt.date(d.year, 10, 1); ros += dt.timedelta((6 - ros.weekday()) % 7)
    if ros <= d <= ros + dt.timedelta(7): return 'ros', 151
    if md >= 1031 or 1101 <= md <= 1108:
        if md == 1031 or 1101 <= md <= 1108: return 'os', 162
    if mary: return ('bvma' if we else 'bvmb'), 96
    if re.search(II, name) and rank.lower().startswith('totum'): return 'tdii', 10
    if octv: return ('td', 14) if rank == 'Solemnis' or we else ('d', 14)
    if we and (625 <= md <= 706): return 'td', 14            # the Octaves of St John the Baptist, and of SS. Peter and Paul
    if rank.lower().startswith('totum'): return 'td', 11
    if rank == 'Duplex' or rank.startswith('Officium celebratur'): return ('td', 12) if fd.weekday() >= 5 else ('d', 12)
    if rank in ('Simplex', 'Tres Lectiones', 'Novem Lectiones'): return ('td', 13) if fd.weekday() == 5 else ('sd', 13)
    adv1 = dt.date(d.year, 12, 25); adv1 -= dt.timedelta((adv1.weekday() + 1) % 7 or 7); adv1 -= dt.timedelta(21)
    adv = d >= adv1 - dt.timedelta(1) and md < 1224
    return ('adv', 38) if adv and we else ('sab', 47) if wd == 5 else ('dom', 48) if wd == 6 else ('fer', 49)
def hymn(D):
    for r in D['h'].get('Completorium', []):
        t = D.get('b', {}).get(r[0]) or C.get(r[0]) or ''
        if '<h>Hymnus' in t: return t
    return ''
def strophes(d, D):
    """the last strophes of our Lady where an old day file has the common one: the same hymn as on her other days ('Maria Mater gratiae', 'Gloria tibi
    Domine': 1911 pp. 95-97, 163; the Exspectation 'Laus, honor, virtus': pp. 99-100). Found by the second reader, 23 Dec 2026 (Nov. and Dec. 2026)"""
    src = BASE + ('2027/12-17.json' if 'Exspect' in nz((D.get('tv') or D['t'])[0]) else '2027/11-20.json'); S = json.load(open(src, encoding='utf-8'))
    row = next(r for r in S['h']['Completorium'] if '<h>Hymnus' in (S.get('b', {}).get(r[0]) or C.get(r[0]) or ''))
    for r in D['h']['Completorium']:
        if '<h>Hymnus' in (D.get('b', {}).get(r[0]) or C.get(r[0]) or ''):
            r[:] = list(row)
            for i in row:
                if isinstance(i, str) and i in S.get('b', {}): D.setdefault('b', {})[i] = S['b'][i]
                if isinstance(i, str) and i in S.get('k', {}): D.setdefault('k', {})[i] = S['k'][i]
if __name__ == '__main__':
    n = ch = 0; cnt = collections.Counter(); odd = []
    for f in sorted(glob.glob(BASE + '20*/*.json')):
        d = dt.date.fromisoformat(f[-15:-11] + '-' + f[-10:-5]); D = json.load(open(f, encoding='utf-8')); h = hymn(D); tl = None
        if 'Te lucis' in h:
            tl = list(tune(d, D)); cnt[tl[0]] += 1; n += 1; m = bool(re.search('Mar[ií]a Mater', h))
            if not m and tl[0] in ('bvma', 'bvmb') and '--check' not in sys.argv: strophes(d, D); D['tl'] = None; m = bool(re.search('Mar[ií]a Mater', hymn(D)))
            if m != (tl[0] in ('bvma', 'bvmb', 'ros')): odd.append((str(d), tl, 'María' if m else 'no María', (D.get('tv') or D['t'])[0]))
            if '--list' in sys.argv: print(d, 'Mon Tue Wed Thu Fri Sat Sun'.split()[d.weekday()], '%-5s p.%-4d' % tuple(tl), 'eve ' if D.get('tv') else '    ', (D.get('tv') or D['t'])[0][:86], '| M' if m else '')
        if D.get('tl') != tl:
            ch += 1
            if '--check' not in sys.argv:
                if tl: D['tl'] = tl
                else: D.pop('tl', None)
                json.dump(D, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('telucis09: days', n, 'changed', ch, dict(cnt)); [print('   ', *o) for o in odd]
