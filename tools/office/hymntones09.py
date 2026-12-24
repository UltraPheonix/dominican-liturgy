#!/usr/bin/env python3
"""The tunes of the hymns in the 1909 Office, by the day, the season and the rank, after the Order's books of that time. Writes "ht" into the day
files, as tools/office/hymntones54.js does for the 1954 Office: {Hour: [score, mode, page, first letters of the hymn]}; js/office.js sets the page's
own strophes under that tune. Compline has its own tool (telucis09.py, Completorium of 1911).
MATINS, LAUDS AND THE LITTLE HOURS: the Antiphonary of 1862 (Jandel), the Order's book for these Hours until 1933.
  t. I pp. 74-75, t. II pp. 58-60 "TONI HYMNORUM AD PRIMAM, TERTIAM, SEXTAM ET NONAM": every season; "In Officio de Sanctis habentibus proprium cantum
     adhibetur tonus proprius eorum qui sit ejusdem metri ... Si vero nullus sit tonus ejusdem metri, adhibetur tonus de Communi, pro qualitate
     Festorum"; "Per Octavas Solemnes et supra ... assumitur tonus de Festo ad omnes Hymnos ejusdem metri, etiam in Festis SS. proprium tonum non
     habentibus. Per Octavas simplices (quæ non sunt de B. M. V.) adhibetur tonus sequens, quando fit de eis: In die autem Oct. cantatur tonus ut in
     Festo, si sit tonus proprius ejusdem metri"; t. I p. 89, t. II p. 70: another tune at Sext and None of the Sundays through the year.
  t. I p. *24  Apostles: "omnes Hymni ejusdem metri in omnibus Festis et Oct. Sol. Apostolorum, præterquam in utraque Cathedra S. Petri, tempore
               Nativitatis, et ad Horas tantum tempore Paschali".
  t. I p. *42  the other Commons: "ad omnes Hymnos ejusdem metri ... pro qualitate diei": T. D. t. 4, D. t. 7, S. t. 8.
  t. I p. *5   Our Lady: t. 1; "Tonus alter, in Sabbatis, et infra Oct. simplices, et (ad libit.) in minoribus solemnit. B. M. V. et infra Oct. solemnes
               ejusdem" (taken here within her octaves on weekdays, and on 5 August, as the Completorium of 1911 has it, pp. 96, 137); O gloriosa p. *20.
  t. I pp. *74, *75, *57, *58: Iste Confessor, Virginis proles, Hujus obtentu, Sanctorum meritis at Matins "ut supra ad Vesperas, pro qualitate diei".
  t. II pp. 337, 389, 411, 513, 543, 586, 623: the proper hymns of Matins printed without notes, "Hymnus cum tono ut supra".
VESPERS: Vesperarum Liber of 1900, whose Commons name the tune for every rank (pp. 787-870), the Saturdays and Sundays with their own.
Usage: hymntones09.py [--list]"""
import json, glob, re, os, sys, unicodedata, collections, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import telucis09 as TL
from telucis09 import nz, easter
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'; BASE = W + 'data/office1909/'
C = json.load(open(BASE + 'common.json', encoding='utf-8')); C = C.get('b', C)
key = lambda t: re.sub('[^a-z]', '', ''.join(c for c in unicodedata.normalize('NFD', t.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe')) if not unicodedata.combining(c)).replace('j', 'i'))
RANK = {'totum duplex': 'TD', 'solemnis': 'TD', 'infra octavam solemnem': 'TD', 'duplex': 'D', 'simplex': 'S', 'tres lectiones': 'S', 'novem lectiones': 'S', 'infra octavam simplicem': 'S'}
# ---- the melodies: key -> (score, mode)
S = {'nat': ('C49-telucis-nat', '4'), 'vox': ('A33-hy-vox', '1'), 'sun': ('J1-79-0', '8'), 'sex': ('J1-94-2', '2'), 'fer': ('4869', '8'), 'oct': ('J1-80-3', '3'), 'quad': ('J1-63-0', '8'),
     'pass': ('9946', '1'), 'pd': ('A33-hy-adc', '1'), 'ps': ('A33-hy-pam', '8'), 'asc': ('C49-telucis-cc', '8'), 'pent': ('A33-hy-pent', '7'), 'tri': ('J2-189-0', '1'),
     'TD': ('J1-847-5', '4'), 'D': ('J1-776-0', '7'), 'S': ('J1-776-2', '8'), 'ap': ('J1-757-4', '7'), 'bmv': ('J2-693-1', '1'), 'bmv2': ('J2-693-2', '2'),
     'i': ('C49-telucis-i', '7'), 'tdii': ('C49-telucis-tdii', '4'), 'td': ('C49-telucis-td', '7'), 'd': ('C49-telucis-d', '3'), 'sd': ('C49-telucis-sd', '8')}
A1, A2 = 'Ant. 1862, t. I p. %s', 'Ant. 1862, t. II p. %s'
# ---- feasts with a tune of their own in the metre of the hymns of the Hours: (words of the title, score, mode, page)
OWN = [(r'Nominis Jesu', 'J1-496-5', '4', A1 % '491'), (r'Oratio(nis)? D\. N\. J', '9946', '1', A1 % '656: tonus Hymnorum de Dominica in Passione'),
       (r'Commemoratio(nis)? Passionis', 'J1-675-0', '8', A1 % '670'), (r'Lanceae et Clavorum', 'J1-679-4', '8', A1 % '674'), (r'Sindonis', 'J1-689-3', '8', A1 % '684'),
       (r'Pretiosissimi Sanguinis', 'J1-716-4', '8', A1 % '711'), (r'Compassio', 'J1-719-4', '2', A1 % '714'),
       (r'S\. Thomae?,? (de )?Aquin', '5310', '1', A1 % '579'), (r'Catharinae de Ric', 'J1-574-6', '6', A1 % '569'),
       (r'Septem Conf.*(Fundator|Servorum)', '7203', '8', A1 % '75: tonus proprius (Laudum)'),
       (r'Catharinae Senen', '6678!k.0.79', '5', A1 % '27 (Suppl.): idem adhibetur in aliis Festis ejusdem Virginis et per ejusdem Octavam'),
       (r'Agnetis de Monte', '6678!k.0.79', '5', A2 % '336'), (r'S\. Petri Mart[\w.]* O', 'J2-358-6', '1', A2 % '351'), (r'Pii (V|Quinti)\b', '6387', '6', A2 % '373'),
       (r'S\. Antonini', '5548!k.0.76', '7', A2 % '388'), (r'Coronae Spineae', '5364', '7', A2 % '380'), (r'Cordis Jesu', 'J2-409-0', '4', A2 % '408'),
       (r'Joannis O\. ?P\. et Soc|Joannis (de Colonia )?et Sociorum', '5548!k.0.76', '7', A2 % '44 (Suppl.): tonus Hymn. ut in Festo S. Antonini'),
       (r'Mariae Magdalen', '6136', '2', A2 % '448'), (r'(?<!Matris )S\. P\. N\. Dominici', '4696', '7', A2 % '465'), (r'Transfiguratio', '6903', '7', A2 % '479'),
       (r'S\. Hyacinthi', 'J2-693-1', '1', A2 % '512'), (r'^(Octava )?S\. Augustini Ep\.,? Conf\. et Eccl|(Conversio|Translatio).*S\. Augustini|^Octava S\. Augustini', '4881', '8', A2 % '536'),
       (r'S\. Rosae a Lima', '4943!k.0.84', '8', A2 % '542'), (r'Rosarii', 'J2-596-0', '6', A2 % '585'), (r'Angelorum Custod', 'J2-606-12', '8', A2 % '604'),
       (r'^(Octava )?S\. P\. N\. Francisci', '6595', '5', A2 % '617'), (r'Ludovici Bertrand', '5168!k.0.76', '6', A2 % '622: ad alias Horas adhiberi potest'),
       (r'S\. Teresiae', '4866', '2', A1 % '75: tonus proprius'), (r'Omnium Sanctorum', 'J2-646-4', '1', A2 % '644')]
APOST = r'Apost|Evang|Petri ad Vincula|ante Portam|Conversio S\. Pauli|Commemoratio S\. Pauli|Petri et Pauli'
def isown(name):
    if re.search('Commemoratio Omnium|Dedicatio', name): return None
    return next(((s, m, p) for rx, s, m, p in OWN if re.search(rx, name)), None)
def isbmv(name): return bool(re.search(TL.MARY + r'|Auxilium Christ|Officium B\. Mariae|Apparitio B\. M|Matris Boni|Compassio', name) and not re.search(TL.NOTMARY + '|Rosari|Compassio|Servorum', name))
# ---- the solemn Octaves (calendar of 1909): days after the feast -> the tune of the feast
SOLOCT = r'^(S\. Catharinae Senensis|SS\. (Apostolorum )?Petri et Pauli Apost|S\. P\. N\. Dominici Conf|Assumptio|S\. Augustini Ep|Festivitas SS\. Rosarii|S\. P\. N\. Francisci|Festivitas Omnium Sanctorum(?! Ord)|Conceptio|Annuntiatio)'
OCT = {}
def split(t): name, _, rank = [x.strip() for x in (t + ' ~ ').partition(' ~ ')]; return nz(name), rank.strip(' ~')
files = sorted(glob.glob(BASE + '202*/*.json')); DAY = {}
for f in files:
    d = dt.date.fromisoformat(f[-15:-11] + '-' + f[-10:-5]); D = json.load(open(f, encoding='utf-8')); DAY[d] = f
    n, r = split(D['t'][0])
    if re.match(SOLOCT, n) and r.lower() == 'totum duplex':
        for i in range(1, 8): OCT.setdefault(d + dt.timedelta(i), (n, i))      # (the week of the Rosary goes before that of S. Francis, as at Compline: 1911, p. 151)
# (the octave of All Saints and of the Immaculate Conception in the first weeks of a year file whose feast is not in it: none is needed)
def fest(n):
    o = isown(n)
    if o: return o
    if isbmv(n): return S['bmv'] + (A1 % '*5',)
    if re.search(APOST, n): return S['ap'] + (A1 % '*24',)
def iamb(d, name, rank, H):
    """a hymn of the metre 8.8.8.8 at Matins, Lauds and the Little Hours"""
    f = (d - easter(d.year)).days; md = d.month * 100 + d.day; r = RANK.get(rank.lower()); hours = H in ('Prima', 'Tertia', 'Sexta', 'Nona'); sunday = d.weekday() == 6 and not r
    g = lambda k, p: S[k] + (p,)
    if md >= 1225 or md <= 113: return g('nat', A1 % '74')
    oct_ = re.search('Octav', name); own = isown(name); mary = isbmv(name)
    if rank.lower() == 'infra octavam simplicem' and not (7 <= f <= 48): return g('bmv2', A1 % '*5: infra Oct. simplices') if mary else g('oct', A1 % '75: per Octavas simplices')
    if own and r: return own
    if mary and r:
        if re.search('Auxilium', name): return g('bmv2', A2 % '23 (App.)')
        o = OCT.get(d)
        if r == 'S' or re.search('ad Nives', name) or (oct_ and o and o[1] < 7 and d.weekday() < 5): return g('bmv2', A1 % '*5: tonus alter')
        return g('bmv', A1 % '*5')
    ap = r and re.search(APOST, name) and not re.search('Cathedra|Dedicatio', name)
    def octave(p):                                                     # a feast of a Saint within a solemn Octave
        if not (d in OCT and r) or ap and not hours: return None
        n, i = OCT[d]; q = fest(n)
        if isbmv(n) and i < 7 and d.weekday() < 5: return g('bmv2', p + ', t. I p. *5: infra Oct. solemnes B. M. V.')
        return q and q[:2] + (p + ': tonus de Festo (infra Octavam)',)
    if 7 <= f <= 38:                                                   # "exceptis Festis et Oct. Sol. habentibus proprium cantum"
        o = octave(A2 % '58, 60')
        if o: return o
        if ap and not hours: return g('ap', A1 % '*24')
        return g('pd', A2 % '58') if d.weekday() == 6 and not r or r in ('TD', 'D') else g('ps', A2 % '59')
    if 39 <= f <= 48: return g('asc', A2 % '59, 146')                  # "etiam in Festis SS. ... exceptis Festis et Hymnis habentibus proprium cantum"
    if 49 <= f <= 55: return g('pent', A2 % '59, 164')
    if 56 <= f <= 59: return g('tri', A2 % '188')
    if 60 <= f <= 67: return g('asc', A2 % '203: per totam Octavam')
    o = octave(A1 % '75')
    if o: return o
    if ap: return g('ap', A1 % '*24')
    if r: return g(r, A1 % '*42')
    if md == 1224: return g('vox', A1 % '74')
    if d.weekday() == 6:
        x = dt.date(d.year, 12, 25); adv = x - dt.timedelta((x.weekday() + 1) % 7 or 7) - dt.timedelta(21)
        if d >= adv: return g('vox', A1 % '74')
        if -42 <= f <= -21: return g('quad', A1 % '75')
        if f in (-14, -7): return g('pass', A1 % '75')
        if not hours: return None
        return g('sun', (A1 % '74') if f < 0 else A2 % '59') if H in ('Prima', 'Tertia') else g('sex', (A1 % '89') if f < 0 else A2 % '70')
    return g('fer', A1 % '75')
# ---- Vespers: the Commons of the Vesperarum Liber of 1900
V = 'Vesp. 1900, p. %s'
def cat(d, D):
    """the five ranks of the tunes in the books of 1900 and 1911 (Completorium, pp. 9-13): d = the day whose Vespers these are"""
    eve = bool(D.get('tv')); name, rank = split((D.get('tv') or D['t'])[0]); fd = d + dt.timedelta(1) if eve else d; r = RANK.get(rank.lower())
    if re.search(TL.SOLEMN, name) and not re.search('Octav|Cathedra|Vincul|Dedicatio|Translatio', name): return 'i', name, fd
    if re.search(TL.II, name) and r == 'TD': return 'tdii', name, fd
    if r == 'TD': return 'td', name, fd
    if r == 'D': return ('td' if fd.weekday() >= 5 else 'd'), name, fd
    if r == 'S': return ('td' if fd.weekday() == 5 else 'sd'), name, fd
    return None, name, fd
SAPPH = {'i': ('A33-hy-istd', '1'), 'td': ('A33-hy-isd', '1'), 'd': ('A33-hy-issd', '8')}
def vesp(k, d, D):
    c, name, fd = cat(d, D); f = (fd - easter(fd.year)).days; md = fd.month * 100 + fd.day
    if not c: return None
    q = {'isteconf': ('827', '830', '832'), 'virginis': ('840', '842', '843'), 'huiusobt': ('855', '855', '856')}.get(k[:8])
    if q:
        nat = md >= 1226 or md <= 101
        solemn = c == 'i' or PROPER827 and re.search(PROPER827, name) or k.startswith('huius') and re.search('Annae', name)
        return SAPPH['i'] + (V % q[0],) if solemn else SAPPH['td'] + (V % q[1],) if c in ('td', 'tdii') or nat and k.startswith('iste') else SAPPH['d'] + (V % q[2],)
    if re.match('sanctorummeritis|quaevox', k): return ('A33-hy-smtd', '7', V % '815') if D and RANK.get(split((D.get('tv') or D['t'])[0])[1].lower()) == 'TD' else ('A33-hy-smd', '2', V % '818')
    if re.match('exsultetcaelum|deustuorummil', k):
        A = k.startswith('exs'); g = lambda x, a, m: S[x] + (V % (a if A else m),)
        if c == 'i': return g('i', '787', '799')
        if md >= 1225 or md <= 113: return S['nat'] + (V % '789, 802: infra Octavas Solemnes',)
        o = OCT.get(fd)
        if o and fest(o[0]) and not (A and re.search(APOST, name) and not isown(o[0]) and not isbmv(o[0])): q = fest(o[0]); return q[:2] + (V % '808: tono Octavæ',)
        if 7 <= f <= 38: return g('pd', '861', '868')
        if 39 <= f <= 48: return g('asc', '863', '871')
        if 49 <= f <= 55: return S['pent'] + (V % '808: tono Octavæ',)
        if 60 <= f <= 67: return S['asc'] + (V % '808: tono Octavæ',)
        return S['tdii'] + (V % '789',) if A else S[c] + (V % {'tdii': '802', 'td': '803', 'd': '805', 'sd': '806'}[c],)
PROPER827 = 'Joachim'       # 'Cantetur Hymnus Iste Confessor. ut in Festo Solemni' (1900, p. 655)
# ---- proper hymns of Matins, Lauds and Terce which the Antiphonary of 1862 prints with other notes than the later books
PROP = [('iesurexadmirab|iesudecusangel', 'J1-496-5', '4', A1 % '491, 499'), ('salvetechristivul', 'J1-716-4', '8', A1 % '711'), ('orbispatrator', 'J2-606-12', '8', A2 % '604'),
        ('exsultetclaro', 'J2-358-6', '1', A2 % '357'), ('laudibusvirgo', 'J1-631-4', '1', A1 % '626'), ('iesucoronacaelit|salvetecedri|iesusalvator', 'J2-646-4', '1', A2 % '644, 652, 661'),
        ('iammortevictor|inmonteolivis', 'J2-596-0', '6', A2 % '586, 594'), ('iamnoctisumbras', 'J1-574-6', '6', A1 % '569, 578'), ('iamchristesol', 'J1-63-0', '8', A1 % '58'),
        ('mentesiuvet|dumcrimen', 'J1-719-4', '2', A1 % '714, 726'), ('adestosancta|otrinitaslaud', 'J2-189-0', '1', A2 % '188, 198'), ('christifidelis|voxpuralaudet', 'J2-693-1', '1', A2 % '512, 521'),
        ('praeclaracustos', 'J1-875-6', '8', A1 % '2 (Suppl.)'), ('quicumquecertum', 'J1-496-5', '4', A2 % '398'), ('laudamaterecclesia', '5310', '1', A1 % '589'), ('venicreator', 'J2-176-2', '8', A2 % '175')]
# ---- the rest
SAPPH62 = {'TD': ('J1-807-1', '1', A1 % '*74'), 'D': ('J1-807-2', '1', A1 % '*74'), 'S': ('J1-808-1', '8', A1 % '*75')}
ASCL62 = {'TD': ('J1-790-1', '7', A1 % '*57'), 'D': ('J1-791-1', '2', A1 % '*58'), 'S': ('J1-791-1', '2', A1 % '*58')}
SUPRA = {'agnetisortum': ('6678!k.0.79', '5', 337), 'atraenoctis': ('5548!k.0.76', '7', 389), 'antradeserti': ('6764!k.0.87', '2', 411), 
         'limanaregum': ('4943!k.0.84', '8', 543), 'nocturnacaeli': ('5168!k.0.76', '6', 623)}      # the scores of Agnetis almae, Ut Antonini, Ut queant laxis, In hoc Hyacinthi, Telluris omnes, Caelestis aulae, Dum Ludovici
IAMB = 'iamlucisorto|nuncsancte|rectorpotens|rerumdeus|deustuorummil|exsultetcaelumlaud|martyrdei|aeternachristimunera|iesuredemptoromnium|iesucoronavirg|piamater|ogloriosadomina|quemterra'
def tune(k, h, d, D):
    name, rank = split((D.get('tv') if h == 'Vespera' and D.get('tv') else D['t'])[0]); r = RANK.get(rank.lower())
    if k.startswith('olivaebinae'): return ('5016!k.0.113', '1', 'Ant. 1862, t. II p. 426: a strophe of Aurea luce, sung to its tune')
    if h == 'Vespera':
        if k.startswith('avemarisstella'): return None if r == 'S' or re.search(r'(?i)Sabbato|ad Nives', name) else ('J2-690-1', '1', A2 % '*2')
        return vesp(k, d, D)
    if h == 'Matutinum':
        for x, t in SUPRA.items():
            if k.startswith(x): return (t[0], t[1], A2 % ('%d: cum tono ut supra' % t[2]))
    for rx, sc, m, p in PROP:
        if re.match(rx, k) and not (rx.startswith('laudam') and not re.search('Thom', name)): return (sc, m, p)
    if k.startswith('christeredemptoromnium') and re.search('Omnium Sanctorum', name): return ('J2-646-4', '1', A2 % '650')
    # "A Dom. I. post Oct. Epiph. usque ad Dom. I. Quadrages.", "Ab Oct. Trinit. usque ad Advent.": t. 1; "Tonus ferialis": t. 6
    if re.match('noctesurgentes|ecceiamnoctis', k):
        first = (d - easter(d.year)).days < 0; m = h == 'Matutinum'
        return SAPPH62['D'][:2] + ((A1 % ('26' if m else '57')) if first else A2 % ('24' if m else '52'),) if d.weekday() == 6 else ('J1-31-3', '6', A1 % ('26' if m else '57'))
    # the Seven Founders: the rule of t. I p. 75 (no tune of its metre of their own)
    if re.match('isteconfessor|virginisproles|huiusobtentu|sicpatresvitam', k): return SAPPH62.get(r) if h == 'Matutinum' else None
    if re.match('sanctorummeritis|quaevox', k): return ASCL62.get(r) if h == 'Matutinum' else None
    # Our Lady of Lourdes: no tune of its own; "Si vero nullus sit tonus ejusdem metri, adhibetur tonus de Communi, pro qualitate Festorum" (t. I p. 75)
    if k.startswith('tedicimus'): return S['bmv'] + (A1 % '75, *5: tonus de Communi',)
    if re.match(IAMB, k): return iamb(d, name, rank, h)
def main():
    n = collections.Counter(); ch = 0
    for d, f in sorted(DAY.items()):
        raw = open(f, encoding='utf-8').read(); D = json.loads(raw); B = D.get('b') or {}; ht = {}
        for h in ('Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera'):
            for r in D['h'].get(h, []):
                L = (B.get(r[0]) or C.get(r[0]) or '').split('\n')
                for i, l in enumerate(L):
                    if not re.match(r'^<[rh]>Hymnus</[rh]>', l.strip()): continue
                    j = i + 1
                    while j < len(L) and (not L[j].strip() or L[j].strip()[0] == '⟦' or re.match(r'^<n>.*</n>$', L[j].strip())): j += 1
                    k = key(re.sub(r'<[rnk]>.*?</[rnk]>|<[^>]+>', '', L[j] if j < len(L) else '')); t = tune(k, h, d, D)
                    if t:
                        ht[h] = [t[0], t[1], t[2], k[:14]]; n[(h, k[:10], t[0], t[2])] += 1
                        if '--list' in sys.argv: print(d, 'Mon Tue Wed Thu Fri Sat Sun'.split()[d.weekday()], h[:3], k[:14], t[0], t[2], '|', ((D.get('tv') if h == 'Vespera' and D.get('tv') else D['t'])[0])[:70], sep='\t')
        old = D.get('ht')
        if ht != (old or {}):
            if ht: D['ht'] = ht
            else: D.pop('ht', None)
            ch += 1
            if '--dry' not in sys.argv: open(f, 'w', encoding='utf-8').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ('\n' if raw.endswith('\n') else ''))
    print('hymntones09: hymns %d, days changed %d' % (sum(n.values()), ch))
if __name__ == '__main__': main()
