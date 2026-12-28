#!/usr/bin/env python3
"""build_home.py: the front page of the Library (shelves.html): one painting and one list, a line for every book of the Library.
(Joseph, 28 Dec 2026: "Can you add a beautifully designed library landing page to show everything we have in the library"; of a first draft with
the books on shelves and all their contents under them: "make it much cleaner and less cluttered".) Keep it so: no second row of pictures, no
search of its own (the site's is in the menu), no contents (each book opens on its own). The numbers are read from the data.
Look: shelves.css; the painting of a book under the pointer: js/shelves.js; the painting of the page: tools/theme/covers.py.
Run after the chants or the meditations grow:   python3 tools/library/build_home.py && python3 tools/theme/covers.py"""
import html, json, os, re, subprocess
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R)
def rd(f): return open(f, encoding='utf-8').read()
def e(s): return html.escape(s, quote=True)
JS = """const vm = require('vm'), fs = require('fs'), run = f => { const c = {window: {}}; vm.runInNewContext(fs.readFileSync(f, 'utf8'), c); return c.window; };
const P = run('data/psalter_all.js').PSALTER_ALL; console.log(JSON.stringify([run('data/library.js').LIBRARY.chants.length, P.filter(x => +x[0] <= 150).length, P.filter(x => +x[0] > 150).length]));"""
chants, psalms, canticles = json.loads(subprocess.run(['node', '-e', JS], capture_output=True, text=True, check=True).stdout)

# address, name, what it is, its painting, the place in it for a tall room
BOOKS = [('library.html', 'Chants', format(chants, ',') + ', each with its score', 'aic45517', '0% 0%'),
         ('booklet.html', 'Booklets', 'To print, for the choir, the priest and the people', 'aic45507', '0% 0%'),
         ('meditation.html', 'Meditations', 'From Saint Thomas Aquinas, one for every day', 'met435617lib', '88% 50%'),
         ('rubrics.html', 'Rubrics', 'The Missal, the Breviary and the Cæremoniale', 'aic80906', '72% 50%'),
         ('psalms.html', 'Psalm tones', '%d psalms and %d canticles to sing' % (psalms, canticles), 'aic71543', '50% 50%'),
         ('processions.html', 'Processions', 'With their chants and prayers', 'nga41596', '22% 50%'),
         ('prayers.html', 'Prayers of the priest', 'Before and after Mass', 'met437722', '60% 50%'),
         ('holyweek.html', 'Holy Week', 'From Palm Sunday to Holy Saturday', 'cma108995', '50% 50%'),
         ('ordo.html', 'Daily Ordo', 'The Mass and the Office of each day', '', '')]
L = '\n'.join('<li><a href="%s"%s><b>%s</b><span>%s</span></a></li>' % (u, ' data-p="%s|%s"' % (p, q) if p else '', e(n), e(s)) for u, n, s, p, q in BOOKS)
for u, n, s, p, q in BOOKS: assert os.path.exists(u) and (not p or os.path.exists('art/pd/w/%s.webp' % p)), u

T = rd('library.html'); head = T[:T.index('<body')]; top = re.search(r'<header class="top hide-print">.*?</header>', T, re.S)[0]   # the head and the menu of the page of the chants
head = head.replace('<title>Dominican Rite — Chant library</title>', '<title>Dominican Rite — The Library</title>\n  <meta name="description" content="The library of the Dominican Rite: chants, booklets, meditations, rubrics, psalm tones, processions and prayers.">')
head = re.sub(r'  <link rel="preload" href="data/library.js" as="script">\n|  <link rel="stylesheet" href="min/(?:play|versiculum)\.css">\n', '', head).replace('<link rel="stylesheet" href="min/shell.css">', '<link rel="stylesheet" href="min/shell.css">\n  <link rel="stylesheet" href="min/shelves.css">')
open('shelves.html', 'w', encoding='utf-8').write(head + '<body class="shell">' + top + '''
<div class="content"><div class="inner">
  <main class="lh" id="lh"><h1>The Library</h1>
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
print('shelves.html:', len(BOOKS), 'books;', chants, 'chants,', psalms, 'psalms,', canticles, 'canticles')
