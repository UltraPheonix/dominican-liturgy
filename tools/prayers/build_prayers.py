"""Build prayers.html: the prayers of the Missale O.P. (1939) at the vesting, and before and after Mass, Latin and English.
Usage: python3 tools/prayers/build_prayers.py"""
import html, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from prayers_data import PARTS
from prayers_published import SOURCES, PUB
import prayers_brev
PARTS = PARTS + prayers_brev.PARTS   # the preparation and the thanksgiving of the Order's Breviaries (1909, 1924)
ROOT = os.path.join(H, '..', '..')
E = html.escape
import re
DAY = re.compile(r'^(Die Dominica|Feria [IV]+|Sabbato|Sunday|Monday|Tuesday|Wednesday|Thursday|Friday|Saturday)\. ')
def txt(t):
    m = DAY.match(t); lead = ''
    if m: lead = '<span class="pr-day">%s</span> ' % E(m.group(1)); t = t[m.end():]
    return lead + E(t).replace('\n', '<br>')
# style.css gives each prayer content-visibility: auto, so the browser lays out and paints only the prayers near the screen; a
# prayer not yet drawn takes the height estimated here, for a phone (--cp, one column) and a computer (--cd, two columns), so
# that the scrollbar keeps still. The numbers were fitted to the heights Chromium draws; once drawn, the real height is kept.
def est(paras):
    def lines(t, n): return sum(-(-len(x) // n) for x in t.split('\n') if x) if t else 0
    p, dk = 94, 82                                                    # the heading and the line naming the translation
    for a, b in paras:
        p += (lines(a, 42) + lines(b, 48)) * 28 + 18
        dk += max(lines(a, 50), lines(b, 57)) * 26 + 14
    return int(round(p, -1)), int(round(dk, -1))
toc, body, HAVE = [], [], {}     # HAVE: which prayers each published English is of (named once, at the foot; 26 Dec 2026)
for pid, la, en, rub, items in PARTS:
    sub = []
    body.append('<h2 class="pr-ph" id="%s">%s<span class="pr-h-en">%s</span></h2>' % (pid, E(la), E(en)))
    if rub: body.append('<div class="pr-pair pr-rub"><p lang="la">%s</p><p class="pr-en" lang="en">%s</p></div>' % (E(rub[0]), E(rub[1])))
    for i, (hla, hen, r, paras) in enumerate(items):
        iid = '%s-%d' % (pid, i + 1)
        sub.append('<li><a href="#%s">%s <span class="pr-toc-en">%s</span></a></li>' % (iid, E(hla), E(hen)))
        s = ['<section class="pr-sec" id="%s"><h3>%s<span class="pr-h-en">%s</span></h3>' % (iid, E(hla), E(hen))]
        if r: s.append('<div class="pr-pair pr-rub"><p lang="la">%s</p><p class="pr-en" lang="en">%s</p></div>' % (E(r[0]), E(r[1])))
        pub = PUB.get(hla)
        if pub:
            assert len(pub[1]) == len(paras), hla
            paras = [(a, b) for (a, _), b in zip(paras, pub[1])]
            src = ''; HAVE.setdefault(SOURCES[pub[0]], []).append((iid, hen))
        else:
            dr = re.match(r'Psalmus|Aña Trium', hla); src = '' if dr else '<p class="pr-srcline ai">AI translation</p>'
            if dr: HAVE.setdefault('The Douay-Rheims Bible', []).append((iid, hen))
        verse = any('\n' in a for a, b in paras)
        for a, b in paras:
            s.append('<div class="pr-pair%s"><p class="pr-la" lang="la">%s</p><p class="pr-en" lang="en">%s</p></div>' % (' pr-verse' if verse else '', txt(a), txt(b)))
        s.append(src)      # after the prayer, not between the rubric and the words (25 Dec 2026)
        s.append('</section>'); s[0] = s[0].replace('<section class="pr-sec"', '<section class="pr-sec" style="--cp:%dpx;--cd:%dpx"' % est(([r] if r else []) + paras), 1)
        body.append(''.join(s))
    toc.append('<li class="pr-part"><a href="#%s">%s <span class="pr-toc-en">%s</span></a><ol>%s</ol></li>' % (pid, E(la), E(en), ''.join(sub)))
# The body carries from the start the classes that js/shell.js (shell: the side menu on a computer, the tab bar on a phone) and
# js/pages.js (pg-lib: a page of the Library) give it: those scripts run only once the whole page has been read, and the page
# drawn before them moved when they came.
page = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Dominican Rite — Prayers of the Priest</title>
<script>try{if(matchMedia('(prefers-color-scheme: dark)').matches)document.documentElement.setAttribute('data-theme','dark')}catch(e){}</script>
<script>try{var h=document.documentElement;if(sessionStorage.getItem('pt')&&localStorage.getItem('anim')!=='off')h.classList.add('pt-in');if(localStorage.getItem('anim')==='off')h.classList.add('no-anim');var z=localStorage.getItem('textSize');if(z)h.classList.add('ts-'+z)}catch(e){}</script>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Cormorant+SC:wght@500;600&display=swap">
  <link rel="stylesheet" href="style.css">
  <link rel="stylesheet" href="shell.css">
  <link rel="manifest" href="manifest.webmanifest">
  <link rel="apple-touch-icon" href="icon-180.png">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-title" content="Dominican Rite">
  <meta name="apple-mobile-web-app-status-bar-style" content="default">
  <link rel="icon" href="icon.svg" type="image/svg+xml">
  <meta name="theme-color" content="#F1EADD">
</head>
<body class="pr shell pg-lib">
<header class="top hide-print">
  <div class="top-in">
    <a class="brand" href="./" aria-label="Dominican Rite, today's Mass"><svg width="26" height="26" viewBox="0 0 40 40" aria-hidden="true"><rect x="17" y="3" width="6" height="34" fill="currentColor"/><rect x="3" y="17" width="34" height="6" fill="currentColor"/><circle cx="20" cy="4" r="3.6" fill="currentColor"/><circle cx="20" cy="36" r="3.6" fill="currentColor"/><circle cx="4" cy="20" r="3.6" fill="currentColor"/><circle cx="36" cy="20" r="3.6" fill="currentColor"/></svg>
      <span class="t1">Dominican Rite</span></a>
    <nav class="nav" aria-label="Main"><a href="./">Mass</a><a href="office.html">Office</a><a href="holyweek.html">Holy Week</a><a href="rubrics.html">Rubrics</a><a href="prayers.html" aria-current="page">Prayers</a><a href="about.html">About</a></nav>
    <div class="top-tools"></div>
  </div>
</header>
<div class="content"><div class="inner">
  <main class="prose">
    <h1>Orationes Sacerdotis</h1>
    <details class="lib-toc hide-print"><summary>Contents</summary><ol class="pr-toc">%s</ol></details>
    <script>/* on a computer the contents are open from the first paint (js/pages.js opens them too, but only once the whole page has been read, and then everything under them jumped down) */try{if(matchMedia('(min-width: 1000px)').matches)document.currentScript.previousElementSibling.open=true}catch(e){}</script>
    <details class="lib-toc pr-about hide-print"><summary>About these prayers and their English</summary><div>
    <p class="pr-src">The prayers of the priest from the <i>Missale juxta ritum Sacri Ordinis Praedicatorum</i> (Rome, 1939), pp. 57&ndash;64:
      at the washing of the hands and the vesting, and before and after Mass, with English translations; and the preparation and the thanksgiving of the Order&rsquo;s Breviaries of 1909 (vol. 1, pp. 226*&ndash;232*) and 1924 (pp. 189*&ndash;196*).</p>
    <!--have--><p class="ai-note">Where a published English translation exists it is given; a few words, which a version made for the laity leaves out, are ours. The rest is marked <b>AI translation</b> (made with Claude) and is not yet checked by a human translator. The Latin is the text of the Missal and of the Breviary; where the two differ, follow the Latin.
      The rubrics of the vesting are in the <a href="rubrics.html#praeparatio">Rubrics</a>.</p>
    </div></details>
    %s
  </main>
</div></div>
<script src="js/ui.js"></script>
<script src="js/ask.js"></script>
  <script src="js/shell.js"></script>
<script src="js/pages.js"></script>
<script src="js/settings.js"></script>
</body>
</html>
''' % (''.join(toc), '\n    '.join(body))
# The page has been changed by hand since (the head, the splash screens, the scripts): what stands there stays, and only the introduction, the contents and the prayers are put in anew.
F = os.path.join(ROOT, 'prayers.html')
if os.path.exists(F):
    old = open(F, encoding='utf8').read()
    def cut(t): a = t.index('<p class="pr-src">'); return a, t.index('</p>', a) + 4
    def toc_(t): a = t.index('<ol class="pr-toc">'); return a, t.index('</ol></details>', a)
    def body_(t): a = t.index('<h2 class="pr-ph"'); e = t.find('    <!-- the end of the prayers -->', a); return a, e if e > 0 else t.index('</main>', a)
    for f in (body_, toc_, cut): (a, b), (c, d) = f(old), f(page); old = old[:a] + page[c:d] + old[b:]
    page = old.replace('The Latin is the text of the Missal; where', 'The Latin is the text of the Missal and of the Breviary; where')
have = '<p class="pr-src">The published English:</p><ul class="pr-have">%s</ul>' % ''.join('<li>%s: %s.</li>' % (E(k), ', '.join('<a href="#%s">%s</a>' % (i, E(n)) for i, n in v)) for k, v in HAVE.items())
page = re.sub(r'<!--have-->[\s\S]*?(?=<p class="ai-note")', '', page) if '<!--have-->' in page else re.sub(r'<p class="pr-src">The published English:[\s\S]*?</ul>\s*(?=<p class="ai-note")', '', page)
page = page.replace('<p class="ai-note">', have + '\n    <p class="ai-note">', 1)
page = re.sub(r'(<(script|style)[\s\S]*?</\2>)|\[([^\[\]<>]{1,140})\](?![^<]*>)', lambda m: m[1] or m[3], page)   # no square brackets on the page (25 Dec 2026)
open(F, 'w', encoding='utf8').write(page)
