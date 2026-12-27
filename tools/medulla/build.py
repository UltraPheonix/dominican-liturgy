#!/usr/bin/env python3
"""The meditations of Mézard's Medulla S. Thomæ Aquinatis: src/<key>.txt -> the site's data and the PDF.

  python3 tools/medulla/build.py data                 -> data/medulla/<key>.json (one meditation each) and data/medulla/index.json
  <venv with weasyprint>/python tools/medulla/build.py pdf OUT.pdf [KEY ...]     (all, in the order of the book, or the keys given)

One source file is one meditation. KEY is MMDD (e.g. 1228), or e-063 ... e+070 (days from Easter), or v2-1127 / v2-1128.
  vol, pp      the volume and the pages of the book
  la, en       the title
  src A | B    the work of St Thomas as the book prints it | in English
  by ai | op   who made the English: AI, or the Fathers of the English Dominican Province (Summa, 1920; Contra Gentiles, 1923-29),
               shortened or joined where Mézard shortens or joins St Thomas
  L ... / E .. a paragraph in Latin, as printed, and its English; *...* is the book's italic
  N ...        a note, on a slip of the book for instance; the Latin itself is never changed
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(HERE, 'src')
MLA = 'Januarii Februarii Martii Aprilis Maii Junii Julii Augusti Septembris Octobris Novembris Decembris'.split()
MEN = 'January February March April May June July August September October November December'.split()
BY = {'ai': 'AI translation',
      'op': 'English Dominican Fathers, 1920, fitted to this Latin'}


def read(key):
    m = {'k': key, 't': [], 'n': []}
    for i, l in enumerate(open(os.path.join(SRC, key + '.txt'), encoding='utf-8'), 1):
        l = l.rstrip('\n')
        if not l.strip():
            continue
        a, _, b = l.partition(' ')
        if a in ('vol', 'pp', 'la', 'en', 'by'):
            m[a] = b
        elif a == 'src':
            m['src'] = [x.strip() for x in b.split('|')]
        elif a == 'L':
            m['t'].append([b, None])
        elif a == 'E':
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
    return m


def order(k):
    """The order of the book: 27 November to 20 February, the days from Easter, then July to November."""
    if k.startswith('e'):
        return (1, int(k[1:]))
    n = int(k[-4:])
    if k.startswith('v2-'):
        return (2, n)
    return (0, n - 1200) if n >= 1127 else (0, n) if n < 300 else (2, n)


def keys():
    return sorted((f[:-4] for f in os.listdir(SRC) if f.endswith('.txt')), key=order)


def data():
    out = os.path.join(ROOT, 'data', 'medulla')
    os.makedirs(out, exist_ok=True)
    idx = {}
    for k in keys():
        m = read(k)
        json.dump(m, open(os.path.join(out, k + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        idx[k] = [m['la'], m['en']]
    json.dump(idx, open(os.path.join(out, 'index.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(len(idx), 'meditations ->', os.path.relpath(out, ROOT))


def tx(s):
    s = html.escape(s, quote=False).replace("'", '’')
    s = re.sub(r' ([:;?!»])', '\u202f\\1', s).replace('« ', '«\u202f')
    s = re.sub(r'\*(.+?)\*', r'<i>\1</i>', s)
    # the number at the head of a paragraph, in red
    s = re.sub(r'^((?:<i>)?)(\d+°|\d+\.|I{1,3}V?\. —|IV\. —|II, —|I{1,3}\.|IV\.) ', r'\1<b>\2</b> ', s)
    return s


def dayname(k):
    n = k[-4:]
    mo, d = int(n[:2]), int(n[2:])
    return '%d %s' % (d, MLA[mo - 1]), '%d %s' % (d, MEN[mo - 1])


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


def pdf(out, only):
    from weasyprint import HTML
    ks = [k for k in keys() if not only or k in only]
    if only:
        ks.sort(key=lambda k: only.index(k))
    b = ['<section class="cover"><div class="x">Ordo Prædicatorum</div><h1>Medulla<br>S. Thomæ Aquinatis</h1>'
         '<h2>A meditation from St Thomas<br>for each day of the Church’s year</h2>'
         '<p>Chosen from his works by Fr D. Mézard of the Order of Preachers, Paris 1906 and 1907. The Latin as he printed it, with English beside it.</p>'
         + ('<p>%s to %s</p>' % (dayname(ks[0])[1], dayname(ks[-1])[1]) if only else '') + '</section>']
    for k in ks:
        m = read(k)
        la, en = dayname(k)
        rows = ''.join('<tr><td class="l" lang="la">%s</td><td class="e" lang="en">%s</td></tr>' % (tx(a), tx(e)) for a, e in m['t'])
        foot = ['<p>%s. <i>Medulla</i>, vol. %s, pp. %s. English: %s.</p>' % (tx(m['src'][1]), m['vol'], m['pp'].replace('-', '–'), BY[m['by']])]
        foot += ['<p>%s</p>' % tx(n) for n in m['n']]
        b.append('<section class="day" id="d%s"><header><p class="d">%s <span>·</span> %s</p><h1 lang="la" style="bookmark-label:\'%s\'">%s</h1><h2 lang="en">%s</h2></header>'
                 '<table>%s</table><footer>%s</footer></section>' % (k, la, en, (en + ': ' + m['en']).replace("'", '’'), tx(m['la']), tx(m['en']), rows, ''.join(foot)))
    page = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Medulla S. Thomæ Aquinatis: a meditation for each day</title><style>%s</style></head><body>%s</body></html>' % (
        CSS % {'f': 'file://' + os.path.join(ROOT, 'fonts')}, ''.join(b))
    HTML(string=page, base_url=ROOT).write_pdf(out)
    print(len(ks), 'meditations ->', out)


if __name__ == '__main__':
    if sys.argv[1:2] == ['pdf']:
        pdf(sys.argv[2], sys.argv[3:])
    else:
        data()
