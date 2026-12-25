"""The Caeremoniale juxta ritum S. Ordinis Praedicatorum (Mechlin, 1869; Jandel), Latin and English, for rubrics.html.

Source texts: tools/caer/text/*.txt (read on the page images, one file per Article), in this format:
  ## <id> | <Latin heading> | <English heading>     an Article (id like p3-c2-a4)
  ### <id> | <Latin heading> | <English heading>    a section (§), id like p3-c2-a4-s1
  [<n> | <page>]                                    a paragraph: the next line is the Latin, the line after it the English
     n = the book's paragraph number (1273); 1273b, 1273c = further paragraphs of the same number;
     1275.n1 = footnote (1) of n. 1275.
  {372} inside the Latin = the page break of the book (p. 372 begins here); " ¶ " = a line break (the book's lists with dashes).
Anchors (stable; see tools/caer/ids.md): #caer-1273, #caer-1273b, #caer-1275-n1, sections #caer-p3-c2-a4-s1.
Citation form for the rest of the site: "Caer. O.P. 1869, n. 1273, p. 369".
"""
import glob, html, os, re
E = html.escape
H = os.path.dirname(os.path.abspath(__file__))
TEXT = os.path.join(H, '..', 'caer', 'text')
# the parts on the page, in the book's order (the Mass parts, then Holy Week); files missing are skipped
ORDER = ['p1c1a1', 'p1c1a2', 'p1c1a3', 'p1c1a4', 'p1c1a5', 'p1c1a6', 'p1c1a7', 'p1c1a8', 'p1c1a9', 'p1c1a10', 'p1c2a1', 'p1c2a2', 'p1c2a3', 'p1c2a4', 'p2c1a1', 'p2c1a2', 'p2c1a3', 'p2c1a4', 'p2c1a5', 'p2c2a1', 'p2c2a2', 'p2c2a3', 'p2c2a4', 'p2c2a5', 'p3c1a1', 'p3c1a2', 'p3c1a3', 'p3c1a4', 'p3c1a5', 'p3c1a6', 'p3c2a1', 'p3c2a2', 'p3c2a3', 'p3c2a4', 'p3c2a5', 'p4c1a1', 'p4c1a2', 'p4c1a3', 'p4c1a4', 'p4c1a5', 'p4c1a6', 'p4c1a7', 'p4c2a1', 'p4c2a2', 'p4c2a3', 'p4c2a4', 'p4c2a5', 'p4c2a6', 'p4c2a7']


def load(name):
    """-> (article, [section...]) where article = (id, la, en) and section = (id, la, en, [para...]),
    para = (key, page, la, en)."""
    art, secs, cur = None, [], None
    lines = open(os.path.join(TEXT, name + '.txt'), encoding='utf8').read().split('\n')
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith('### '):
            sid, la, en = [x.strip() for x in l[4:].split('|')]
            cur = (sid, la, en, []); secs.append(cur)
        elif l.startswith('## '):
            art = tuple(x.strip() for x in l[3:].split('|'))
        elif l.startswith('['):
            key, page = [x.strip() for x in l.strip('[] ').split('|')]
            la, en = lines[i + 1].strip(), lines[i + 2].strip()
            assert la and en, (name, key)
            if cur is None:
                cur = (art[0] + '-p', '', '', []); secs.append(cur)
            cur[3].append((key, page, la, en)); i += 2
        i += 1
    return art, secs


def anchor(key):
    return 'caer-' + key.replace('.', '-')


def pages(page, la):
    """the page span of a paragraph: its first page and any {N} breaks inside it"""
    br = re.findall(r'\{(\d+)\}', la)
    return ('p. ' + page) if not br else ('pp. %s-%s' % (page, br[-1]))


def cite(key, page, la):
    if not key[0].isdigit(): return 'Caer. O.P. 1869, ' + pages(page, la)   # a Part's title, the letter of the Master, the Appendix: no number in the book
    n = re.match(r'\d+', key).group(0)
    fn = re.search(r'\.n(\d+)$', key)
    return 'Caer. O.P. 1869, n. %s%s, %s' % (n, (', note %s' % fn.group(1)) if fn else '', pages(page, la))


def html_parts(mark, rx, rubtext):
    """-> (toc items, body html) for the whole Caeremoniale part"""
    toc, body = [], []
    body.append('<h2 class="rb-ph" id="caer">Cæremoniale O.P. (1869)<span class="rb-h-en">The Ceremonial of the Order of Preachers, 1869</span></h2>')
    body.append('<p class="rb-src">The parts of the <i>Cæremoniale juxta ritum S. Ordinis Prædicatorum</i> (Mechlin: H. Dessain, 1869), '
                'published by order of the Master of the Order, Fr Alexandre-Vincent Jandel, that concern the order of the Divine Office (the divisions of the Offices, the Office of the Season, the feasts of the Saints, occurrence and transfer, concurrence, the Memoriæ, Vespers and Compline, Matins, Lauds and the Hours, the daily Office of Our Lady, the Preces, Litanies and Disciplines, and the Gradual and Penitential Psalms), the order and bearing to be kept in the Office, the Mass (with the furnishings of the altar, the vestments and their colours, the organ and the bells), and the ceremonies of Ash Wednesday and Lent, Candlemas, Holy Week and Paschaltide, the processions, the Chapters and absolutions, and the Office, Mass and procession for the dead, read on the page images of the book. '
                'The numbers are the book\'s own; the page of the book is given under each paragraph, and [p. N] in the Latin marks where a new page begins. '
                'Quotation marks « » enclose the words the book quotes from the Missal or the Ordinarium. The English is an AI translation.</p>')
    sub = []
    for name in ORDER:
        if not os.path.exists(os.path.join(TEXT, name + '.txt')): continue
        art, secs = load(name)
        aid = 'caer-' + art[0]
        body.append('<h2 id="%s">%s<span class="rb-h-en">%s</span></h2>' % (aid, E(art[1]), E(art[2])))
        ss = []
        for sid, la, en, paras in secs:
            cid = 'caer-' + sid
            h = ('<h3 class="rb-h3">%s<span class="rb-h-en">%s</span></h3>' % (E(la), E(en))) if la else ''
            if la: ss.append('<li><a href="#%s">%s <span class="rb-toc-en">%s</span></a></li>' % (cid, E(la), E(en)))
            out = []
            for key, page, pla, pen in paras:
                pid = anchor(key)
                c = cite(key, page, pla)
                # a word divided over the page break is joined and the marker put after it
                pl = re.sub(r'(\w+)-\{(\d+)\}(\w+[.,;:)]*)', r'\1\3 {\2}', pla)
                lah = re.sub(r'\s*\{(\d+)\}\s*', r' <span class="caer-pg">[p. \1]</span> ', mark(pl, rx)).strip()
                enh = mark(re.sub(r'\{\d+\}', '', pen), rx).replace(' ¶ ', '<br>')
                lah = lah.replace(' ¶ ', '<br>')
                lah, enh = [x.replace('« ', '«\u00a0').replace(' »', '\u00a0»') for x in (lah, enh)]   # no line begins with a closing sign
                cls = 'rb-pair caer-fn' if '.n' in key else 'rb-pair'
                out.append('<div class="%s" id="%s"><p class="rb-la" lang="la">%s</p><p class="rb-en" lang="en">%s'
                           '<span class="caer-cite"><a href="#%s">%s</a></span></p></div>' % (cls, pid, lah, enh, pid, E(c)))
                if key[0].isdigit(): rubtext[pid] = [en or art[2], enh + ' <i>(' + E(c) + ')</i>']
            body.append('<section class="rb-sec" id="%s">%s%s</section>' % (cid, h, ''.join(out)))
        sub.append('<li><a href="#%s">%s <span class="rb-toc-en">%s</span></a>%s</li>' % (aid, E(art[1]), E(art[2]), ('<ol>' + ''.join(ss) + '</ol>') if ss else ''))
    toc.append('<li class="rb-part"><a href="#caer">Cæremoniale O.P. (1869) <span class="rb-toc-en">The Ceremonial of the Order, 1869</span></a><ol>' + ''.join(sub) + '</ol></li>')
    return toc, body


CSS = '''
    .rb .caer-pg { color: var(--rubric); font-size: .8em; font-style: normal; white-space: nowrap; }
    .rb .caer-cite { display: block; margin-top: 3px; font-size: .82em; font-style: normal; }
    .rb .caer-cite a { color: var(--muted); text-decoration: none; } .rb .caer-cite a:hover { color: var(--rubric); }
    .rb .caer-fn p { font-size: .9em; }
    .rb .rb-sources { margin: 56px 0 0; border-top: 1px solid var(--line); padding-top: 18px; }
    .rb .rb-sources li { margin: 0 0 8px; }'''

SOURCES = '''<section class="rb-sources" id="sources"><h2>Sources</h2><ul>
      <li><i>Missale juxta ritum Sacri Ordinis Prædicatorum</i> (Rome, 1939): the Rubricae generales, the Ritus servandus and De defectibus, cited
        by title and number (e.g. Rubr. gen. XVI.2) and page (M39 p. 54).</li>
      <li><i>Cæremoniale juxta ritum S. Ordinis Prædicatorum</i>, Rev.mi Patris Fr. Alexandri Vincentii Jandel ejusdem Ordinis Generalis
        Magistri jussu editum (Mechlin: H. Dessain, 1869), the parts on the Divine Office and the Mass: cited by the book's paragraph number and page,
        as <a href="#caer-1273">Caer. O.P. 1869, n. 1273, p. 369</a>.</li>
    </ul></section>'''
