#!/usr/bin/env python3
"""The meditations of Mézard's Medulla S. Thomæ Aquinatis: src/<key>.txt -> the site's data and the PDF.

  python3 tools/medulla/build.py data                 -> data/medulla/<fname(key)>.json (one meditation each) and data/medulla/index.json
  <venv with weasyprint>/python tools/medulla/build.py pdf OUT.pdf [KEY ...]     (all, in the order of the book, or the keys given)

One source file is one meditation. KEY is MMDD (e.g. 1228), or e-063 ... e+070 (days from Easter), or v2-1127 / v2-1128 (the last two days of
volume 2, which volume 1 has too), or v1-1130, v1-0325, v1-0524, v1-0624 (feasts, at the end of volume 1), oct-1 ... oct-3 and v2-ded (feasts, in volume 2).
  vol, pp      the volume and the pages of the book
  la, en       the title
  src A | B    the work of St Thomas as the book prints it | in English
  by ai | op | mix   who made the English: AI, or the Fathers of the English Dominican Province (Summa, 1920; Contra Gentiles, 1923-29),
               shortened or joined where Mézard shortens or joins St Thomas; mix: both, and then the AI's paragraphs are marked A, not E
  read ocr     the Latin is the Internet Archive's machine reading, put right and compared with St Thomas's own text and the Vulgate, but not
               yet read against the page; without this line it has been read on the page
  L ... / E .. (or A ..) a paragraph in Latin, as printed, and its English; *...* is the book's italic
  N ...        a note, on a slip of the book for instance; the Latin itself is never changed
"""
import datetime, html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(HERE, 'src')
MLA = 'Januarii Februarii Martii Aprilis Maii Junii Julii Augusti Septembris Octobris Novembris Decembris'.split()
MEN = 'January February March April May June July August September October November December'.split()
BY = {'ai': 'AI translation',
      'op': 'English Dominican Fathers, fitted to this Latin',
      'mix': 'English Dominican Fathers, fitted to this Latin; the paragraphs marked AI are an AI translation'}


def read(key):
    m = {'k': key, 't': [], 'n': [], 'a': []}
    for i, l in enumerate(open(os.path.join(SRC, key + '.txt'), encoding='utf-8'), 1):
        l = l.rstrip('\n')
        if not l.strip():
            continue
        a, _, b = l.partition(' ')
        if a in ('vol', 'pp', 'la', 'en', 'by', 'read'):
            m[a] = b
        elif a == 'src':
            m['src'] = [x.strip() for x in b.split('|')]
        elif a == 'L':
            m['t'].append([b, None])
        elif a in ('E', 'A'):
            if a == 'A':
                m['a'].append(len(m['t']) - 1)
            assert m['t'] and m['t'][-1][1] is None, '%s line %d: English without its Latin' % (key, i)
            m['t'][-1][1] = b
        elif a == 'N':
            m['n'].append(b)
        else:
            raise SystemExit('%s line %d: %r' % (key, i, a))
    for la, en in m['t']:
        assert en, key + ': a paragraph has no English: ' + la[:40]
        for x in (la, en):
            assert x.count('*') % 2 == 0, key + ': italic left open: ' + x[:50]
    for f in ('vol', 'pp', 'la', 'en', 'src', 'by'):
        assert f in m, key + ' lacks ' + f
    assert m['by'] in BY
    assert bool(m['a']) == (m['by'] == 'mix'), key + ': A lines belong to by mix'
    return m


def order(k):
    """The order of the book: 27 November to 20 February, the days from Easter, the feasts of volume 1, then July to November."""
    if k.startswith('e'):
        return (1, int(k[1:]))
    if k.startswith('v1-'):
        return (2, ['v1-1130', 'v1-0325', 'v1-0524', 'v1-0624'].index(k))
    if k.startswith('oct') or k == 'v2-ded':
        return (3, 930.1 + ['oct-1', 'oct-2', 'oct-3', 'v2-ded'].index(k) / 10)
    n = int(k[-4:])
    if k.startswith('v2-'):
        return (3, n)
    return (0, n - 1200) if n >= 1127 else (0, n) if n < 300 else (3, n)


def keys():
    return sorted((f[:-4] for f in os.listdir(SRC) if f.endswith('.txt')), key=order)


def fname(k):
    """The day's file on the site: no + in an address (js/meditation.js, file())."""
    return k.replace('e-', 'b').replace('e+', 'a')


def data():
    out = os.path.join(ROOT, 'data', 'medulla')
    os.makedirs(out, exist_ok=True)
    idx, wrote = {}, {'index.json'}
    for k in keys():
        m = read(k)
        m['d'] = dayname(k)
        json.dump(m, open(os.path.join(out, fname(k) + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        wrote.add(fname(k) + '.json')
        idx[k] = [m['la'], m['en'], m['d'][1], part(k)]
    # (keys such as 1127 look like numbers, and a browser would put those first: JSON keeps the order only with a letter)
    json.dump([[k] + v for k, v in idx.items()], open(os.path.join(out, 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    for f in os.listdir(out):
        if f not in wrote:
            os.unlink(os.path.join(out, f))
    print(len(idx), 'meditations ->', os.path.relpath(out, ROOT))


def tx(s):
    s = html.escape(s, quote=False).replace("'", '’')
    s = re.sub(r' ([:;?!»])', '\u202f\\1', s).replace('« ', '«\u202f')
    s = re.sub(r'\*(.+?)\*', r'<i>\1</i>', s)
    # the number at the head of a paragraph, in red
    s = re.sub(r'^((?:<i>)?)(\d+°|\d+\.|I{1,3}V?\. —|IV\. —|II, —|I{1,3}\.|IV\.) ', r'\1<b>\2</b> ', s)
    return s


FER_LA = ['', 'Feria II', 'Feria III', 'Feria IV', 'Feria V', 'Feria VI', 'Sabbato']
FER_EN = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
R = ['', 'I', 'II', 'III', 'IV', 'V', 'VI']
O = ['', 'first', 'second', 'third', 'fourth', 'fifth', 'sixth']
ONE = {-46: ('Feria IV Cinerum', 'Ash Wednesday'), -3: ('Feria V in Cœna Domini', 'Maundy Thursday'), -2: ('Feria VI in Parasceve', 'Good Friday'),
       -1: ('Sabbato Sancto', 'Holy Saturday'), 38: ('In Vigilia Ascensionis', 'The eve of the Ascension'), 39: ('In Ascensione Domini', 'Ascension Day'),
       60: ('In festo Corporis Christi', 'Corpus Christi'), 68: ('In festo Sacratissimi Cordis Jesu', 'The Sacred Heart of Jesus')}
FEAST = {'v1-1130': ('30 Novembris, S. Andreæ Apostoli', '30 November, St Andrew'), 'v1-0325': ('25 Martii, Annuntiationis B. V. M.', '25 March, the Annunciation'),
         'v1-0524': ('24 Maii, B. V. M. Auxilii Christianorum', '24 May, Our Lady, Help of Christians'),
         'v1-0624': ('24 Junii, Nativitatis S. Joannis Baptistæ', '24 June, the Birthday of St John the Baptist'),
         'oct-1': ('Dominica I Octobris', 'The first Sunday of October'), 'oct-2': ('Dominica II Octobris', 'The second Sunday of October'),
         'oct-3': ('Dominica III Octobris', 'The third Sunday of October'), 'v2-ded': ('In festo Dedicationis', 'For the feast of the Dedication')}


def dayname(k):
    """The day's name, in Latin and in English."""
    if k in FEAST:
        return FEAST[k]
    if k[0] == 'e':
        n = int(k[1:])
        if n in ONE:
            return ONE[n]
        w, f = divmod(n + 63, 7)      # the week, counted from Septuagesima, and the day in it (0 = Sunday)
        if w < 3:
            la, en = [('Septuagesima', 'Septuagesima'), ('Sexagesima', 'Sexagesima'), ('Quinquagesima', 'Quinquagesima')][w]
            if not f:
                return 'Dominica in ' + la, en + ' Sunday'
            if w == 2 and f > 3:
                return FER_LA[f] + ' post Cineres', FER_EN[f] + ' after Ash Wednesday'
            return FER_LA[f] + ' infra hebdomadam ' + la[:-1] + 'æ', FER_EN[f] + ' in ' + en + ' week'
        if w < 7:
            return ('Dominica ' + R[w - 2] + ' Quadragesimæ', 'The ' + O[w - 2] + ' Sunday of Lent') if not f else (
                '%s post Dominicam %s Quadragesimæ' % (FER_LA[f], R[w - 2]), '%s of the %s week of Lent' % (FER_EN[f], O[w - 2]))
        if w == 7:
            return ('Dominica Passionis', 'Passion Sunday') if not f else (FER_LA[f] + ' post Dominicam Passionis', FER_EN[f] + ' in Passion week')
        if w == 8:
            return ('Dominica in Palmis', 'Palm Sunday') if not f else (FER_LA[f] + ' Majoris Hebdomadæ', FER_EN[f] + ' in Holy Week')
        if w == 9:
            return ('Dominica Resurrectionis', 'Easter Sunday') if not f else (FER_LA[f] + ' infra Octavam Paschæ', FER_EN[f] + ' in Easter week')
        if w < 15:
            x = w - 9
            if not f:
                return ('Dominica in Albis', 'Low Sunday') if x == 1 else ('Dominica %s post Pascha' % R[x], 'The %s Sunday after Easter' % O[x])
            if w == 14 and f > 4:
                return FER_LA[f] + ' post Ascensionem', FER_EN[f] + ' after the Ascension'
            return '%s post Dominicam %s' % (FER_LA[f], 'in Albis' if x == 1 else R[x] + ' post Pascha'), FER_EN[f] + (' after Low Sunday' if x == 1 else ' of the %s week after Easter' % O[x])
        if w == 15:
            return ('Dominica infra Octavam Ascensionis', 'The Sunday after the Ascension') if not f else (
                FER_LA[f] + ' ante Pentecosten', FER_EN[f] + ' before Pentecost')
        if w == 16:
            return ('Dominica Pentecostes', 'Pentecost Sunday') if not f else (FER_LA[f] + ' infra Octavam Pentecostes', FER_EN[f] + ' in Whitsun week')
        if w == 17:
            return ('In festo Sanctissimæ Trinitatis', 'Trinity Sunday') if not f else (
                FER_LA[f] + (' post Trinitatem' if f < 4 else ' infra Octavam Corporis Christi'), FER_EN[f] + (' after Trinity Sunday' if f < 4 else ' after Corpus Christi'))
        if w == 18:
            return ('Dominica infra Octavam Corporis Christi', 'The Sunday after Corpus Christi') if not f else (
                (FER_LA[f] + ' infra Octavam Corporis Christi', FER_EN[f] + ' in the octave of Corpus Christi') if f < 5 else ('Sabbato post festum Sacratissimi Cordis', 'The day after the Sacred Heart'))
        return 'Dominica post festum Sacratissimi Cordis', 'The Sunday after the Sacred Heart'
    n = k[-4:]
    mo, d = int(n[:2]), int(n[2:])
    return '%d %s' % (d, MLA[mo - 1]), '%d %s' % (d, MEN[mo - 1])


def easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e = divmod(b, 4)
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    m = (a + 11 * h) // 319
    r = (2 * e + 2 * i - k - h + m + 32) % 7
    n = (h - m + r + 90) // 25
    return datetime.date(y, n, (h - m + r + n + 19) % 32)


def key_for(t):
    """The day's meditation, by the note on p. viii of volume 1 (and p. 485): from Septuagesima the days go by Easter; the meditations of
    January and February left out for that are read after the Sacred Heart, until 1 July. js/meditation.js has the same rule."""
    day = datetime.timedelta(1)
    y, md = t.year, '%02d%02d' % (t.month, t.day)
    if md in ('1127', '1128'):        # both volumes have these two days: volume 1 once Advent has begun, volume 2 before it
        x = datetime.date(y, 11, 30)
        adv = x - day * ((x.weekday() + 1) % 7) if (x.weekday() + 1) % 7 <= 3 else x + day * (7 - (x.weekday() + 1) % 7)
        return md if t >= adv else 'v2-' + md
    off = (t - easter(y)).days
    if -63 <= off <= 70:
        return 'e%+04d' % off
    if off > 70 and md < '0701':
        s = easter(y) - 63 * day + (off - 71) * day
        return '%02d%02d' % (s.month, s.day)
    return md


def feast_for(t):
    k = {(11, 30): 'v1-1130', (3, 25): 'v1-0325', (5, 24): 'v1-0524', (6, 24): 'v1-0624'}.get((t.month, t.day))
    if not k and t.month == 10 and t.weekday() == 6 and t.day < 22:
        k = 'oct-%d' % ((t.day + 6) // 7)
    return k


CSS = '''
@font-face{font-family:EB;src:url(%(f)s/ebg/eb-garamond-latin-400-normal.woff2);unicode-range:U+0-FF,U+131,U+152-153,U+2BB-2DC,U+2000-206F,U+20AC,U+2122}
@font-face{font-family:EB;src:url(%(f)s/ebg/eb-garamond-latin-ext-400-normal.woff2);unicode-range:U+100-130,U+132-151,U+154-2BA,U+1E00-1EFF}
@font-face{font-family:EB;font-style:italic;src:url(%(f)s/ebg/eb-garamond-latin-400-italic.woff2);unicode-range:U+0-FF,U+131,U+152-153,U+2BB-2DC,U+2000-206F,U+20AC,U+2122}
@font-face{font-family:EB;font-style:italic;src:url(%(f)s/ebg/eb-garamond-latin-ext-400-italic.woff2);unicode-range:U+100-130,U+132-151,U+154-2BA,U+1E00-1EFF}
@font-face{font-family:CG;font-weight:500;src:url(%(f)s/cg/cormorant-garamond-latin-500-normal.woff2)}
@font-face{font-family:CG;font-weight:400;font-style:italic;src:url(%(f)s/cg/cormorant-garamond-latin-400-italic.woff2)}
@font-face{font-family:SC;font-weight:600;src:url(%(f)s/cg/cormorant-sc-latin-600-normal.woff2)}
@page{size:168mm 240mm;margin:15mm 15mm 16mm;@bottom-center{content:counter(page);font:10pt EB;color:#6b5d50}}
@page:first{margin:0;@bottom-center{content:none}}
html{font:10.4pt/1.4 EB,serif;color:#221c17}
body{margin:0}
.cover{height:240mm;box-sizing:border-box;padding:62mm 22mm 0;text-align:center}
.cover .x{color:#9c1b26;font:600 13pt SC;letter-spacing:.12em}
.cover h1{font:500 33pt/1.08 CG;margin:9mm 0 5mm}
.cover h2{font:italic 400 17pt/1.3 CG;margin:0 0 16mm;color:#4a3f36}
.cover p{margin:0 auto 3mm;max-width:104mm;font-size:11pt;color:#4a3f36}
.day{break-before:page}
.fm{break-before:page}
.fm h1{font:500 21pt/1.15 CG;margin:0 0 5mm;text-align:center;bookmark-level:1}
.fm h3{font:600 11.5pt SC;letter-spacing:.07em;color:#9c1b26;margin:5mm 0 1.5mm;break-after:avoid}
.fm p{margin:0 0 2.6mm}
.fm table.yr{font-size:9.6pt;margin:3mm 0}.fm .yr th{font-weight:400;font-style:italic;text-align:left;padding:0 2mm 1.4mm 0;color:#6b5d50}.fm .yr td{padding:1mm 2mm 1mm 0;border-top:.35pt solid #d8c9b6;hyphens:none}
.toc{columns:2;column-gap:8mm;font-size:8.6pt;line-height:1.32}
.toc h3{margin:3.2mm 0 1mm;font-size:10pt}.toc h3:first-child{margin-top:0}
.toc p{position:relative;margin:0 0 .5mm;padding:0 7mm 0 3mm;text-indent:-3mm;break-inside:avoid}
.toc a{color:inherit;text-decoration:none}.toc a::after{content:target-counter(attr(href),page);position:absolute;right:0;bottom:0;text-indent:0;color:#8b7c6d}
.toc i{color:#6b5d50}
sup.ai{font:600 6.5pt SC;letter-spacing:.06em;color:#8b7c6d;margin-left:.6mm}
.day header{text-align:center;margin:0 0 6.5mm}
.day .d{font:600 11.5pt SC;letter-spacing:.09em;color:#9c1b26;margin:0 0 1.5mm}
.day .d span{color:#6b5d50}
.day h1{font:500 22pt/1.12 CG;margin:0;bookmark-level:2;string-set:t content()}
.day h2{font:italic 400 14.5pt/1.25 CG;margin:1mm 0 0;color:#4a3f36;bookmark-level:none}
table{width:100%%;border-collapse:collapse;table-layout:fixed}
td{vertical-align:top;padding:0 0 2.3mm;text-align:left;hyphens:auto;hyphenate-character:'-';hyphenate-limit-chars:7 3 3}
[lang=la]{font-feature-settings:'locl' 0} /* EB Garamond writes a Latin u as v otherwise */
td.l{width:47%%;padding-right:3.6mm}td.e{padding-left:3.6mm;border-left:.35pt solid #d8c9b6}
td b{font-weight:400;color:#9c1b26}
tr{break-inside:auto}td{orphans:2;widows:2}
footer{margin-top:3mm;padding-top:2.2mm;border-top:.35pt solid #d8c9b6;font-size:8.7pt;line-height:1.4;color:#5d5147;break-inside:avoid}
footer p{margin:0 0 .8mm}
'''


PARTS = [('Advent and Christmas', lambda k: k[0] in '01' and ('1127' <= k <= '1231' or k <= '0105') and len(k) == 4),
         ('After the Epiphany', lambda k: len(k) == 4 and '0106' <= k <= '0220'),
         ('Septuagesima and Lent', lambda k: k[0] == 'e' and int(k[1:]) < -7),
         ('Holy Week', lambda k: k[0] == 'e' and -7 <= int(k[1:]) < 0),
         ('Easter to Pentecost', lambda k: k[0] == 'e' and 0 <= int(k[1:]) < 49),
         ('Pentecost to the Sacred Heart', lambda k: k[0] == 'e' and int(k[1:]) >= 49),
         ('Four feasts, from volume 1', lambda k: k.startswith('v1-'))] + [
         (MEN[m - 1], (lambda m: lambda k: len(k) == 4 and k[:2] == '%02d' % m)(m)) for m in (7, 8, 9)] + [
         ('October', lambda k: k[:2] == '10' or k.startswith('oct') or k == 'v2-ded'), ('November', lambda k: k[:2] == '11' or k.startswith('v2-11'))]


def part(k):
    return next(n for n, f in PARTS if f(k))


def front(ks):
    d1 = datetime.timedelta(1)
    fd = lambda t: '%d %s' % (t.day, MEN[t.month - 1])
    rows = ''
    for y in range(2027, 2032):
        e = easter(y); s = e - 63 * d1; h = e + 71 * d1; x = datetime.date(y, 6, 30)
        left = [s + n * d1 for n in range((x - h).days + 1)]
        rows += '<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (
            y, fd(s), fd(e), fd(e + 68 * d1), '%s to 30 June: read %s to %s' % (fd(h), fd(left[0]), fd(left[-1])) if left else 'None are read')
    ocr = sum(1 for k in ks if read(k).get('read') == 'ocr')
    a = ['<section class="fm"><h1>How the book goes through the year</h1>',
         '<p>From 27 November to the eve of Septuagesima the days go by the calendar. From Septuagesima Sunday to the Sunday after the Sacred Heart they go by Easter. '
         'The meditations of January and February that Septuagesima leaves out are read after that, until 1 July; then the days go by the calendar again, to the end of November. '
         'This is Fr Mézard’s own rule, in volume 1, page viii.</p>',
         '<table class="yr"><tr><th style="width:9%%">Year</th><th style="width:19%%">Septuagesima</th><th style="width:14%%">Easter</th><th style="width:18%%">Sacred Heart</th><th>The days left out</th></tr>%s</table>' % rows,
         '<p>Volume 1 and volume 2 both have 27 and 28 November: take volume 1 once Advent has begun, and volume 2 before it. The feasts have a meditation of their own beside the day’s.</p>',
         '<h1 style="margin-top:9mm">The texts</h1>',
         '<p><b>The Latin</b> is Fr Mézard’s, from the first edition, Paris, Lethielleux, 1906 and 1907. Of the %d meditations %d have been read on the printed page. '
         'The others come from the Internet Archive’s machine reading of the same copy, put right and compared with St Thomas’s own text and the Vulgate; they still have to be read on the page. '
         'Numbers of chapters and verses that the book misprints have been put right. The division into paragraphs follows the sense.</p>' % (len(ks), len(ks) - ocr),
         '<p><b>The English</b> of the <i>Summa Theologiæ</i> (second edition, 1920) and the <i>Summa contra Gentiles</i> (1923 to 1929) is that of the Fathers of the English Dominican Province, '
         'cut and joined where Fr Mézard cuts and joins St Thomas. The rest, chiefly the commentaries on Scripture and the sermons, is an AI translation, and the foot of each day says so; '
         'where a day has both, the AI’s paragraphs are marked AI. Scripture is in the Douay version.</p>',
         '<p>The digital text of the <i>Contra Gentiles</i> in English is Andrew McAlorum’s (doi.org/10.5281/zenodo.24762095), used under the licence CC BY 4.0 and cut as said above.</p></section>',
         '<section class="fm"><h1>Contents</h1><div class="toc">']
    was = ''
    for k in ks:
        if part(k) != was:
            was = part(k); a.append('<h3>%s</h3>' % was)
        a.append('<p><a href="#d%s"><i>%s.</i> %s</a></p>' % (k, dayname(k)[1], tx(read(k)['en'])))
    return ''.join(a) + '</div></section>'


def pdf(out, only):
    from weasyprint import HTML
    ks = [k for k in keys() if not only or k in only]
    if only:
        ks.sort(key=lambda k: only.index(k))
    b = ['<section class="cover"><div class="x">Ordo Prædicatorum</div><h1>Medulla<br>S. Thomæ Aquinatis</h1>'
         '<h2>A meditation from St Thomas<br>for each day of the Church’s year</h2>'
         '<p>Chosen from his works by Fr D. Mézard of the Order of Preachers, Paris 1906 and 1907. The Latin as he printed it, with English beside it.</p>'
         + ('<p>%s to %s</p>' % (dayname(ks[0])[1], dayname(ks[-1])[1]) if only else '') + '</section>']
    if not only:
        b.append(front(ks))
    was = ''
    for k in ks:
        m = read(k)
        la, en = dayname(k)
        rows = ''.join('<tr><td class="l" lang="la">%s</td><td class="e" lang="en">%s%s</td></tr>' % (tx(a), tx(e), '<sup class="ai">AI</sup>' if i in m['a'] else '')
                       for i, (a, e) in enumerate(m['t']))
        foot = ['<p>%s. <i>Medulla</i>, vol. %s, pp. %s. English: %s.%s</p>' % (
            tx(m['src'][1]), m['vol'], m['pp'].replace('-', '–'), BY[m['by']], '' if m.get('read') else ' Latin read on the page.')]
        foot += ['<p>%s</p>' % tx(n) for n in m['n']]
        lab = (en + ': ' + m['en']).replace("'", '’')
        p = '' if only or part(k) == was else '<a style="bookmark-level:1;bookmark-label:\'%s\'"></a>' % part(k)
        was = part(k)
        b.append('<section class="day" id="d%s">%s<header><p class="d">%s <span>·</span> %s</p><h1 lang="la" style="bookmark-label:\'%s\'">%s</h1><h2 lang="en">%s</h2></header>'
                 '<table>%s</table><footer>%s</footer></section>' % (k, p, la, en, lab, tx(m['la']), tx(m['en']), rows, ''.join(foot)))
    page = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Medulla S. Thomæ Aquinatis: a meditation for each day</title><style>%s</style></head><body>%s</body></html>' % (
        CSS % {'f': 'file://' + os.path.join(ROOT, 'fonts')}, ''.join(b))
    HTML(string=page, base_url=ROOT).write_pdf(out)
    print(len(ks), 'meditations ->', out)


if __name__ == '__main__':
    if sys.argv[1:2] == ['pdf']:
        pdf(sys.argv[2], sys.argv[3:])
    else:
        data()
