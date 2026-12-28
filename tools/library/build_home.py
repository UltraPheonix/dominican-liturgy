#!/usr/bin/env python3
"""build_home.py: the front page of the Library (shelves.html): an altarpiece of nine panels. Saint Dominic, large, in the middle (the Daily Ordo); a saint on
gold for each of the other eight books. (Joseph, 28 Dec 2026: "Add pictures to each thing", "Make it unique", "I like the altarpiece more"; of a painted frame:
"It looks really sloppy and like a png image"; of a web of thin lines: "Still looks terrible, please make it look cleaner ... I like the idea, the implementation is mad" [bad].) Keep it so: one figure to a panel, all on gold and of one size; one plain arch; the name under it; nothing else.
Look: shelves.css.   python3 tools/library/build_home.py"""
import html, os, re
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
def rd(f): return open(f, encoding='utf-8').read()
def e(s): return html.escape(s, quote=True)

# address, name, its painting (art/pd/lib/: parts of paintings named in art/pd/CREDITS.md); the first is the one in the middle
BOOKS = [('ordo.html', 'Daily Ordo', 'dominic'), ('library.html', 'Chants', 'chants'), ('booklet.html', 'Booklets', 'booklets'), ('meditation.html', 'Meditations', 'meditations'), ('rubrics.html', 'Rubrics', 'rubrics'),
         ('psalms.html', 'Psalm tones', 'tones'), ('processions.html', 'Processions', 'processions'), ('prayers.html', 'Prayers of the priest', 'prayers'), ('holyweek.html', 'Holy Week', 'holyweek')]
for u, n, p in BOOKS: assert os.path.exists(u) and os.path.exists('art/pd/lib/%s.webp' % p), u
L = '\n'.join('<li><a href="%s"><span class="pa"><img alt="" decoding="async" src="art/pd/lib/%s.webp"></span><b>%s</b></a></li>' % (u, p, e(n)) for u, n, p in BOOKS)

T = rd('library.html'); head = T[:T.index('<body')]; top = re.search(r'<header class="top hide-print">.*?</header>', T, re.S)[0]   # the head and the menu of the page of the chants
head = head.replace('<title>Dominican Rite — Chant library</title>', '<title>Dominican Rite — The Library</title>\n  <meta name="description" content="The library of the Dominican Rite: chants, booklets, meditations, rubrics, psalm tones, processions and prayers.">')
head = re.sub(r'  <link rel="preload" href="data/library.js" as="script">\n|  <link rel="stylesheet" href="min/(?:play|versiculum)\.css">\n', '', head).replace('<link rel="stylesheet" href="min/shell.css">', '<link rel="stylesheet" href="min/shell.css">\n  <link rel="stylesheet" href="min/shelves.css">')
open('shelves.html', 'w', encoding='utf-8').write(head + '<body class="shell ph-cv">' + top + '''
<div class="content"><div class="inner">
  <main class="lh" id="lh">
<h1>The Library</h1>
<ul class="lh-l">
%s
</ul>
  </main>
</div></div>
<script src="min/ui.js"></script>
<script src="min/ask.js"></script>
  <script src="min/art.js"></script>
  <script src="min/shell.js"></script>
<script src="min/pages.js"></script>
<script src="min/settings.js"></script>
<script src="min/shelves.js"></script>
<i id="vt-ready" hidden></i>
</body>
</html>
''' % L)
print('shelves.html:', len(BOOKS), 'books')
