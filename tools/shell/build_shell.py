#!/usr/bin/env python3
"""build_shell.py: the one shell of the site, written into every page: the menu, the row of the Library's books, the foot and the way past the
menu for the keyboard. (Joseph, 28 Dec 2026: "Extract one shared navigation component/partial used identically on every page".) Until then each
page's file held a menu of its own, five different ones, which js/ui.js threw away and drew anew when the page came; whoever read the page
without its scripts (a search engine, a reader for the blind on a slow line) had the old one.
To change the menu, change the lists here and run it: python3 tools/shell/build_shell.py. tools/push_files.sh runs it too; a second run changes
nothing. js/ui.js, js/shell.js and js/settings.js only make it work (search, settings, folding); they draw none of it."""
import re, os, json
from html.parser import HTMLParser
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# ---- the lists
SVG = '<svg class="nav-ic" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true">%s</svg>'
S18 = 'fill="none" stroke="currentColor" stroke-width="1.8"'
NAV = [   # address, name, short name (the tabs at the foot of a phone), pages it is lit on, icon
    ('today.html', 'Today', '', 'today', '<circle cx="12" cy="12" r="8.5" %s/><circle cx="12" cy="12" r="3.2" fill="currentColor"/>' % S18),
    ('index.html?m', 'Mass', '', 'index', '<path fill="currentColor" d="M10.6 3h2.8v7.6H21v2.8h-7.6V21h-2.8v-7.6H3v-2.8h7.6z"/>'),
    ('office.html', 'Office', '', 'office', '<path fill="currentColor" d="M20 14.5A8.5 8.5 0 0 1 9.5 4a8.5 8.5 0 1 0 10.5 10.5z"/>'),
    ('holyweek.html', 'Holy Week', '', 'holyweek', '<path %s stroke-linecap="round" d="M12 21V8M12 8c0-3 2-5 5-5-0 3-2 5-5 5zM12 12c0-3-2-5-5-5 0 3 2 5 5 5zM12 16c0-3 2-5 5-5 0 3-2 5-5 5z"/>' % S18),
    ('rites.html', 'Rites &amp; Blessings', 'Rites', 'rites', '<path %s stroke-linecap="round" stroke-linejoin="round" d="M9 3h6M10 3v4.2C7.6 8.3 6 10.7 6 13.5V19a2 2 0 0 0 2 2h8a2 2 0 0 0 2-2v-5.500c0-2.800-1.600-5.200-4-6.300V3M12 11.500v5.500M9.500 14h5"/>' % S18),
    ('shelves.html', 'Library', '', 'shelves library booklet propers ordo psalms rubrics breviary-rubrics caeremoniale processions prayers meditation about status holyweek-set',
     '<path %s stroke-linejoin="round" d="M4 4.500A1.500 1.500 0 0 1 5.500 3H12v18H5.500A1.500 1.500 0 0 1 4 19.500zM20 4.500A1.500 1.500 0 0 0 18.500 3H12v18h6.500a1.500 1.500 0 0 0 1.500-1.500z"/>' % S18)]
BOOKS = [   # the Library's row, the same on every one of its pages
    ('library.html', 'Chants', '', 'library'), ('booklet.html', 'Booklets', '', 'booklet propers holyweek-set'), ('ordo.html', 'Daily Ordo', 'Ordo', 'ordo'), ('psalms.html', 'Psalm tones', 'Tones', 'psalms'),
    ('rubrics.html', 'Rubrics', '', 'rubrics breviary-rubrics caeremoniale'), ('processions.html', 'Processions', '', 'processions'), ('prayers.html', 'Prayers', '', 'prayers'),
    ('meditation.html', 'Meditations', '', 'meditation'), ('about.html', 'About &amp; status', 'About', 'about status')]
SUBS = {   # under a book of several pages, its own small row
    'rubrics breviary-rubrics caeremoniale': ('The books of rubrics', [('rubrics.html', 'Of the Missal', 'Missal', 'rubrics'), ('breviary-rubrics.html', 'Of the Breviary', 'Breviary', 'breviary-rubrics'), ('caeremoniale.html', 'Cæremoniale 1869', 'Cæremoniale', 'caeremoniale')]),
    'about status': ('About the site', [('about.html', 'About &amp; sources', 'About', 'about'), ('status.html', 'Project status', 'Status', 'status')])}
CROSS = '<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#B3261E"/><path fill="#fff" d="M10.3 5.500h3.400v4.800h4.800v3.400h-4.800v4.800h-3.400v-4.800H5.500v-3.400h4.800z"/></svg>'
BRAND = '<svg width="26" height="26" viewBox="0 0 40 40" aria-hidden="true"><rect x="17" y="3" width="6" height="34" fill="currentColor"/><rect x="3" y="17" width="34" height="6" fill="currentColor"/></svg>'
GEAR = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M19.4 13a7.5 7.5 0 0 0 0-2l2.1-1.6-2-3.5-2.5 1a7.6 7.6 0 0 0-1.7-1L15 3.3h-4L10.6 6a7.6 7.6 0 0 0-1.7 1l-2.5-1-2 3.5L6.6 11a7.5 7.5 0 0 0 0 2l-2.1 1.6 2 3.5 2.5-1a7.6 7.6 0 0 0 1.700 1l.4 2.600h4l.4-2.600a7.600 7.600 0 0 0 1.700-1l2.500 1 2-3.500zM13 15.500a3.500 3.500 0 1 1 0-7 3.500 3.500 0 0 1 0 7z" transform="translate(-1 0)"/></svg>'
LENS = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
BACK = '<svg width="%d" height="%d" viewBox="0 0 9 15" aria-hidden="true"><path d="M7.5 1.5 1.5 7.500 7.500 13.500" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
DONATE, SHOP, COFFEE = 'https://dominicanfriars.org/donate', 'http://www.lulu.com/spotlight/athompsonatdsptdotcom', 'https://www.buymeacoffee.com/jcampione'
NOTE = ('For private devotion and as a resource, not an authoritative liturgical text: if celebrating the Dominican rite, please consult the liturgical books. '
        'A private project, not affiliated with the Order of Preachers.')

# ---- the parts. A name is written once; where a narrow room wants a short one, the style sheet draws it from data-s (shell.css, "One shell"), and the
# link's own name (aria-label) stays the full one: no page holds two names for one thing
def link(href, name, short, on, cls=''):
    a = ' aria-label="%s"' % name if short else ''
    s = ' data-s="%s"' % short if short else ''
    return '<a href="%s"%s%s%s>%%s<span class="nl"%s>%s</span></a>' % (href, cls, a, ' aria-current="page"' if on else '', s, name)
def menu(p):
    L = []
    for h, n, s, pages, ic in NAV:
        on = p in pages.split(); x = link(h, n, s, on) % (SVG % ic)
        L.append(x.replace('</a>', '<i class="nav-mark" aria-hidden="true"></i></a>') if on else x)   # the bar on the lit entry, which glides from page to page
    return '<nav class="nav" aria-label="Main">' + ''.join(L) + '</nav>'
def head(p, main):
    skip = '<a class="skip hide-print" href="#%s">Skip to the text</a>\n' % main
    if p == 'emergency':   # nothing but the way back, the name and whether it is kept for use without a connection
        return skip + ('<header class="top top-em hide-print" id="siteMenu"><div class="top-in"><a class="em-back" href="today.html">' + BACK % (9, 15) + '<span>Back</span></a>'
                       '<h1 class="em-t">' + CROSS + '<span>Emergency Rites</span></h1><span class="em-off" id="emOff" role="status"></span></div></header>')
    return skip + ('<header class="top hide-print" id="siteMenu">\n  <div class="top-in">\n    <div class="rail-head"><button type="button" id="railBtn" class="rail-btn" aria-controls="siteMenu" aria-expanded="true" title="Fold the menu" aria-label="Fold the menu">'
        '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6.500h16M4 12h16M4 17.500h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>'
        '<a class="brand" href="today.html" aria-label="Dominican Rite, Today">' + BRAND + '<span class="t1">Dominican Rite</span></a></div>\n    ' + menu(p) +
        '\n    <div class="top-tools"><a class="em-cross" href="emergency.html" aria-label="Emergency Rites" title="Emergency Rites">' + CROSS + '<span>Emergency Rites</span></a>'
        '<button type="button" class="srch-btn" aria-label="Search" title="Search (Ctrl K)">' + LENS + '<span class="srch-l">Search</span><kbd aria-hidden="true">⌘K</kbd></button>'
        '<button type="button" class="us-btn" id="usBtn" aria-label="Settings" aria-haspopup="dialog" aria-expanded="false" title="Settings for the whole site">' + GEAR + '<span>Settings</span></button></div>\n  </div>\n</header>')
def row(p):   # the Library's books, with the way back that a phone shows in their place
    if p == 'rites':   # (one page, two halves by the address: js/ui.js marks the one shown)
        return '<nav class="lib-nav rt-tabs hide-print" aria-label="Rites and blessings">' + link('rites.html#rites', 'Sacraments + Rites', 'Rites', 1) % '' + link('rites.html#blessings', 'Blessings', '', 0) % '' + '</nav>'
    if p == 'shelves' or not any(p in b[3].split() for b in BOOKS): return ''
    up = '<a href="shelves.html" class="ln-up">' + BACK % (8, 13) + 'Library</a>'
    t = '<nav class="lib-nav ln-one hide-print" aria-label="Library">' + up + ''.join(link(h, n, s, p in pages.split()) % '' for h, n, s, pages in BOOKS) + '</nav>'
    for k, (label, L) in SUBS.items():
        if p in k.split(): t += '<nav class="lib-sub hide-print" aria-label="%s">' % label + ''.join(link(h, n, s, p == q) % '' for h, n, s, q in L) + '</nav>'
    return t
def foot(p):
    if p in ('booklet', 'propers', 'emergency'): return ''   # (a page to work in, and the page of a sickroom)
    own = p == 'about'   # (its text says the same at length)
    L = ['<a href="about.html">About</a>' if not own else '', '<a href="status.html">Project status</a>' if p != 'status' else '', '<button type="button" data-do="new">What’s new</button>',
         '' if own else '<a href="%s" target="_blank" rel="noopener">Support this site</a><a href="%s" target="_blank" rel="noopener">Support the Friars</a><a href="%s" target="_blank" rel="noopener">The Order’s books</a>' % (COFFEE, DONATE, SHOP),
         '<button type="button" data-do="report">Report an error</button>']
    return '<footer class="site-foot hide-print"><nav aria-label="About the site">' + ''.join(L) + '</nav>' + ('' if own else '<p>' + NOTE + '</p>') + '</footer>'

# ---- where they stand
class Find(HTMLParser):   # the end of <div class="content">
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
    def __init__(s, t): super().__init__(convert_charrefs=False); s.t = t; s.lines = [0]; [s.lines.append(m.end()) for m in re.finditer('\n', t)]; s.depth = None; s.end = None; s.feed(t)
    def pos(s): l, c = s.getpos(); return s.lines[l - 1] + c
    def handle_starttag(s, tag, a):
        if tag != 'div': return
        if s.depth is not None: s.depth += 1
        elif s.end is None and 'content' in (dict(a).get('class') or '').split(): s.depth = 1
    def handle_endtag(s, tag):
        if tag == 'div' and s.depth is not None:
            s.depth -= 1
            if s.depth == 0: s.end = s.pos(); s.depth = None
def put(t, name, body, at):   # between its marks; the first time at the place given
    b = '<!-- shell:%s -->%s<!-- /shell:%s -->' % (name, body, name); m = re.search(r'<!-- shell:%s -->.*?<!-- /shell:%s -->' % (name, name), t, re.S)
    if m: return t[:m.start()] + b + t[m.end():]
    if not body: return t
    i = at(t); return t[:i] + b + t[i:]
PAGES = sorted(f[:-5] for f in os.listdir(R) if f.endswith('.html'))
def build(p):
    f = os.path.join(R, p + '.html'); t = old = open(f, encoding='utf-8').read()
    m = re.search(r'<main\b([^>]*)>', t); i = m and re.search(r'\bid="([^"]+)"', m[1]); main = i[1] if i else 'text'
    if m and not i: t = t[:m.start()] + '<main id="text"' + m[1] + '>' + t[m.end():]
    if not m: main = 'hws'   # (the Holy Week set, which js/hwset.js fills)
    if p == 'booklet': main = 'bld'   # (its maker; the booklet itself is drawn elsewhere)
    if '<!-- shell:top -->' not in t:   # the page's own old menu goes; a control in it that the page's script needs is kept beside it
        h = re.search(r'<header class="top.*?</header>', t, re.S); keep = re.findall(r'<button[^>]*class="(?:gear|en-toggle)".*?</button>', h[0], re.S)
        keep = ''.join(re.sub(r'\s*(?:hidden|style="display:none")(?=[\s>])', '', k) for k in keep)
        t = t[:h.start()] + '<!-- shell:top --><!-- /shell:top -->' + ('\n<div class="pg-own" hidden>' + keep + '</div>' if keep else '') + t[h.end():]
    t = put(t, 'top', head(p, main), None)
    t = put(t, 'books', row(p), lambda x: re.search(r'<div class="content">\s*(?:<div class="inner">|<main class="inner[^>]*>)', x).end())
    if p == 'today': t = re.sub(r'<footer class="td-support.*?</footer>', '<!-- shell:foot --><!-- /shell:foot -->', t, flags=re.S)
    t = put(t, 'foot', foot(p), lambda x: Find(x).end)
    m = re.search(r'<body([^>]*)>', t); c = re.search(r'class="([^"]*)"', m[1])   # the page has the shell's shape from its first moment
    if 'shell' not in (c[1].split() if c else []): a = m[1].replace(c[0], 'class="shell %s"' % c[1]) if c else ' class="shell"' + m[1]; t = t[:m.start()] + '<body' + a + '>' + t[m.end():]
    if p == 'rites':   # how many blessings there are: counted in the book itself, never written by hand
        n = len({q['id'] for e in json.load(open(os.path.join(R, 'data/rites/blessings.json'), encoding='utf-8'))['editions'].values() for q in e['parts']})
        t = re.sub(r'(<main id="rites")(?: data-bless="\d+")?', r'\1 data-bless="%d"' % n, t)
    if t != old: open(f, 'w', encoding='utf-8').write(t); print('shell written:', p)
if __name__ == '__main__':
    for p in PAGES: build(p)
