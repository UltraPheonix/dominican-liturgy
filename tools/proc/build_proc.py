"""Build processions.html from the texts (proc_data.py, proc_book1.py, proc_saints.py, proc_monthly.py: Processionarium O.P. of 1913, and what the edition of 1930 and the Caeremoniale of 1869 add), the notes
(tools/proc/gabc) and the look of the page (page.css, page.js). Nothing is inferred.  python3 tools/proc/build_proc.py
The page is a list in groups; each procession has its own place on it (processions.html#ascensio), and only the one that is open is shown (page.js). Without JavaScript all stand one after another.
js/booklet.js reads the page too (loadProc): there each section must stay one row of siblings after its h2.pr-ph (rubrics .pr-rub, headings h3.pc-h, pieces .pc-piece, litanies .pc-lit), so only the sections in FOLD are folded."""
import json, os, re, html, sys, unicodedata
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(H)); sys.path.insert(0, H)
from proc_data import SECTIONS
from proc_saints import SECTIONS as SAINTS     # pp. 96-123: feasts of the Saints, time of war, Te Deum
from proc_monthly import SECTIONS as MONTHLY   # pp. 300-302, 304-327: every week and every month, the Canticle of the Passion; the Appendix of 1930
SECTIONS = sorted(SECTIONS + SAINTS + MONTHLY, key=lambda s: s['pages'][0])
E = html.escape

# ---- the list: group, then (section, name, what it is)
GROUPS = [
 ('Sundays', [
  ('aspersio', 'The sprinkling of holy water', 'Asperges me; in Paschaltide, Vidi aquam.')]),
 ('Our Lady', [
  ('salve', 'Salve Regina', 'The procession after Compline, with O lumen.'),
  ('lauretanae', 'The Litany of Loreto', 'On Saturdays, after Salve Regina.'),
  ('bmv', 'Chants to our Lady', 'Twelve responsories, hymns and antiphons for her other processions.')]),
 ('The seasons and feasts of the year', [
  ('purificatio', 'Candlemas', '2 February: the blessing of the candles and the procession.'),
  ('resurrectio', 'Easter Day', 'At dawn, and at Vespers.'),
  ('rogationes', 'The Rogation Days', 'The three days before the Ascension: the procession before Mass.'),
  ('ascensio', 'The Ascension', 'After Terce. The other processions after Terce follow its order.'),
  ('corpus', 'Corpus Christi', 'After Terce, and the hymns of the general procession.'),
  ('dominici', 'St Dominic', 'On his feast, after Terce.'),
  ('assumptio', 'The Assumption', '15 August, after Terce.'),
  ('sanctorum-ordinis', 'Saints of the Order', 'Fourteen feasts, from St Dominic to St Catherine de’ Ricci.'),
  ('sanctorum', 'Other Saints', 'Apostles, Martyrs, Confessors, Virgins and Widows; the feast of a Patron; relics.')]),
 ('The dead', [
  ('defuncti', 'All Souls', 'After Mass on the Commemoration of All the Faithful Departed: nine stations, with their Gospels.'),
  ('hebdomada', 'Every week for the dead', 'After the solemn Mass for the dead: four stations.')]),
 ('Every month', [
  ('rosarium', 'The Most Holy Rosary', 'First Sunday of the month, after Vespers.'),
  ('nomen', 'The Most Holy Name', 'Second Sunday of the month, after Vespers.'),
  ('sacramentum', 'The Blessed Sacrament', 'Third Sunday of the month: the procession, and the blessing with the Blessed Sacrament.')]),
 ('To the altars', [
  ('altare-rosarii', 'The altar of the Rosary', 'Every Saturday, after Salve Regina.'),
  ('altare-dominici', 'The altar of St Dominic', 'Fourth Sunday of the month, after Salve Regina.')]),
 ('For any need', [
  ('extraordinariae', 'In any need', 'The Church in tribulation, peace, rain, fair weather, pestilence, against the Turks and heretics, the Pope, the King.'),
  ('belli', 'In time of war', 'Against the enemies of the Catholic faith.'),
  ('litaniae', 'The Litany of the Saints', 'With its notes, and in Latin and English.'),
  ('tedeum', 'Te Deum', 'In thanksgiving, and at the election of the Master of the Order.')]),
 ('Rules and other chants', [
  ('genere', 'Rules for every procession', 'What is made ready, the order in which the friars go, and how they walk.'),
  ('passio', 'The Canticle of the Passion', 'Sung on the knees before the crucifix.'),
  ('appendix1930', 'Chants of the book of 1930', 'Adoro te, Ave verum, Tantum ergo, another chant for Salve Regina, and others.')]),
]
NAME = {i: n for _, g in GROUPS for i, n, _s in g}
assert sorted(NAME) == sorted(s['id'] for s in SECTIONS), set(NAME) ^ set(s['id'] for s in SECTIONS)

# ---- where a rubric sends to another place of this page: a link under it (section, first words of the Latin): [(id, name)]
LINKS = {
 ('corpus', 'Finíta Tértia'): [('ascensio', 'The Ascension')], ('corpus', 'Et quando'): [('sacramentum', 'The Blessed Sacrament')],
 ('purificatio', 'Sacrísta vero, postquam'): [('ascensio', 'The Ascension')], ('dominici', 'Finita Tertia'): [('ascensio', 'The Ascension')], ('dominici', '¶ Si vero'): [('purificatio', 'Candlemas')],
 ('assumptio', 'Finita Tertia'): [('ascensio', 'The Ascension')], ('sanctorum', 'In secunda Statione'): [('bmv-virgoparens', 'Virgo parens')], ('sanctorum', 'In tertia'): [('dominici', 'St Dominic')],
 ('rogationes', 'Póstea duo Fratres'): [('litaniae', 'The Litany of the Saints')], ('extraordinariae', 'Si cantándæ'): [('litaniae', 'The Litany of the Saints')],
 ('altare-dominici', '¶ Ubi vero'): [('dominici', 'St Dominic')], ('salve', '#end'): [('lauretanae', 'On Saturdays: the Litany of Loreto')],
}
# ---- what is folded under its name: 'h' = every heading, a number = only these headings (the others stand inside), a dict = the rubric or the score where a fold begins
OCC = {'Si fúerit tribulátio': 'The Church in tribulation', 'Si Procéssio fiat pro pace': 'For peace', 'Si Procéssio fiat pro peténda plúvia': 'For rain', 'Si Procéssio fiat pro serenitáte': 'For fair weather',
       'Si Procéssio fiat témpore pestiléntiæ': 'In time of pestilence', 'Si Procéssio fiat contra Turcas': 'Against the Turks and heretics', 'Si Procéssio fiat pro summo Pontífice': 'For the Pope', 'Si Procéssio fiat pro Rege': 'For the King, Duke or Prince'}
BMV = {'bmv_dumesset': ('Dum esset Rex', 'Responsory · p. 82'), 'bmv_avemaria': ('Ave María', 'Responsory · pp. 82-83'), 'bmv_virgoparens': ('Virgo parens Christi', 'Responsory · pp. 83-84'), 'bmv_avemaris': ('Ave maris stella', 'Hymn · p. 84'),
       'bmv_quemterra': ('Quem terra, pontus, æthera', 'Hymn · pp. 84-85'), 'bmv_ogloriosa': ('O gloriosa Dómina', 'Hymn · p. 85'), 'bmv_subtuum': ('Sub tuum præsídium', 'Antiphon · p. 85'), 'bmv_alma': ('Alma Redemptóris Mater', 'Antiphon · p. 86'),
       'bmv_avestella': ('Ave stella matutína', 'Antiphon · pp. 86-87'), 'bmv_recordare': ('Recordare Virgo mater', 'Antiphon · p. 87'), 'bmv_speciosa': ('Speciósa facta est', 'Antiphon · p. 88'), 'bmv_averegina': ('Ave Regína cælórum', 'Antiphon · pp. 88-89')}
INTRO = {'sanctorum-ordinis': 'The order of the procession', 'sanctorum': 'The stations'}   # what the book says of all of them, before the first: folded too, so that the list of the Saints is at hand
FOLD = {'sanctorum-ordinis': 'h', 'sanctorum': 'h', 'appendix1930': 'h', 'nomen': (0, 4, 5, 9), 'lauretanae': (1,), 'extraordinariae': OCC, 'bmv': BMV}

# ---- what the site has to say about a caption goes to "About this text"; the caption keeps its page
def caption(en):
    m = re.match(r'^(.*?) ?\((pp?\. [\d, –-]+); (.*)\)$', en)
    if m: return '%s (%s)' % (m.group(1), m.group(2)), m.group(3)
    for a, b, n in (('The Litany in chant: ', 'The Litany in chant', 1), ('The Litany in full (texts)', 'The Litany in Latin and English', 0), ('Tantum ergo, in the Roman chant (so the book calls it)', 'Tantum ergo, in the Roman chant', 0)):
        if en.startswith(a): return b, en[len(a):] if n else ''
    if 'the book prints this ending, ' in en: return en.replace('the book prints this ending, ', ''), ''
    en = re.sub(r'\(Processionarium, (pp?\. [\d-]+)\.\)$', r'(\1)', en)
    # each procession stands on its own place now: what a rubric sends to is a link under it, not "above" or "below"
    for a, b in ((' (above)', ''), (' (above, on the Purification)', ''), (' (p. 320: the section The Blessed Sacrament, below)', ', p. 320')): en = en.replace(a, b)
    return en, ''

# ---- the same words under the notes and beside them: then the words are not shown twice (they stand in the page all the same: with the words alone, for the booklets, and for whoever reads without notes)
def letters(s):
    s = unicodedata.normalize('NFD', s.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe')); return re.sub(r'[^a-z]', '', ''.join(c for c in s if not unicodedata.combining(c)).replace('j', 'i'))
def sungwords(g): return letters(re.sub(r'\([^)]*\)', '', re.sub(r'<sp>.*?</sp>|<i>[^<]*</i>\s*\(\)|</?\w+>', '', g)))
def same(la, gs):
    all_, at = ''.join(sungwords(g) for g in gs), 0
    la = re.sub(r'T\. ?P\.|Ant\.|Orátio\.|[℣℟]\.( [ivxj]+\.)?|\b\d+\.', ' ', la)   # (what is not sung)
    ws = la.split()
    for n, w in enumerate(ws):
        w = letters(w)
        if not w: continue
        k = all_.find(w, at)
        if k < 0 and at == len(all_) and n >= len(ws) - 2 and w != 'oremus': return True   # (the repeat at the very end, of which the notes give one word fewer)
        if k < 0:
            if '-v' in sys.argv: print('   ', w, '... in', all_[at:at + 40], '|', la[:40].replace('\n', ' '))
            return False
        at = k + len(w)
    return True

def pair(la, en, cls=''): return '<div class="pr-pair%s"><p lang="la">%s</p><p class="pr-en" lang="en">%s</p></div>' % (cls, la, en)
def vr(s): return re.sub(r'(℣\.|℟\.|Ant\.)', r'<span class="r">\1</span>', E(s)).replace('\n', '<br>')
def pages(s): p = s['pages']; return ('pp. %d–%d' % (p[0], p[-1])) if p[-1] != p[0] else 'p. %d' % p[0]
def head3(la, en, id_=''):
    if letters(la) == letters(en): en = ''   # (Cor Jesu, Parce Domine: the same in both)
    return '<h3 class="pc-h"%s>%s%s</h3>' % (' id="%s"' % id_ if id_ else '', '<span lang="en">%s</span>' % E(en) if not la else '<span class="pr-h-la" lang="la">%s</span>' % E(la), '<span class="pr-h-en">%s</span>' % E(en) if la and en else '')
def link(ls): return '<p class="pc-to hide-print">' + ''.join('<a href="#%s">%s</a>' % (i, E(n)) for i, n in ls) + '</p>'
used, unsame = set(), []

def section(s):
    out, notes, fold, nh, sid = [], [], FOLD.get(s['id']), 0, s['id']
    items = [i for i in s['items'] if i[0] != 'nav']   # (the list of the Saints: the folds are the list)
    st = {'piece': [], 'fold': False, 'at': '', 'id': 0}
    def close():
        if not st['piece']: return
        gs = [g for g, _ in st['piece'] if g]; t = [x for g, x in st['piece'] if not g]
        out.append('<div class="pc-piece">\n' + '\n'.join(x for _, x in st['piece']) + '\n</div>'); st['piece'] = []
    def openfold(la, en, id_):
        close()
        if st['fold']: out.append('</details>')
        out.append('<details class="rt-fold pc-fold"><summary>%s</summary>' % head3(la, en, id_)); st['fold'] = True; st['at'] = la if fold is BMV else re.sub(r' (· |\()pp?\. .*', '', en)
    def endfold():
        close()
        if st['fold']: out.append('</details>'); st['fold'] = False
    out.append('<section class="pc-sec" data-name="%s">' % E(NAME[sid]))
    out.append('    <h2 class="pr-ph" id="%s">%s<span class="pr-h-en">%s · %s</span></h2>' % (sid, E(s['la']), E(s['en']), pages(s)))
    if sid in INTRO: openfold('', INTRO[sid], ''); st['at'] = ''
    for k, it in enumerate(items):
        prev = items[k - 1][0] if k else ''; nxt = items[k + 1] if k + 1 < len(items) else ('',)
        if it[0] == 'rub':
            if fold is OCC:
                for a, b in OCC.items():
                    if it[1].startswith(a): openfold('', b, ''); break
            elif fold is BMV and nxt[0] == 'gabc' and nxt[1] in BMV: openfold(BMV[nxt[1]][0], BMV[nxt[1]][1], nxt[1].replace('_', '-'))
            en, note = caption(it[2])
            if note: notes.append((st['at'] or NAME[sid] if fold else re.sub(r' \(.*', '', en), note[0].upper() + note[1:] + ('' if note.endswith('.') else '.')))
            close(); out.append(pair(E(it[1]), E(en), ' pr-rub'))
            for (i, a), ls in LINKS.items():
                if i == sid and it[1].startswith(a): used.add((i, a)); out.append(link(ls))
        elif it[0] == 'txt':
            gs = [g for g, _ in st['piece'] if g]
            if gs and prev == 'gabc':
                ok = same(it[1], gs)
                if not ok: unsame.append((sid, it[1][:70]))
                st['piece'].append(('', pair(vr(it[1]), vr(it[2]), ' pc-txt' + (' pc-same' if ok else '')))); close()
            else: close(); out.append(pair(vr(it[1]), vr(it[2])))
        elif it[0] == 'gabc':
            # ('gabc', file in tools/proc/gabc, label, mode); op-* files (e.g. op-proc-olumen) live in the site's gabc/ folder
            g = open((R if it[1].startswith('op-') else H) + '/gabc/' + it[1] + '.gabc', encoding='utf8').read().split('%%', 1)[1].strip()
            st['piece'].append((g, '<div class="chant pc-gabc" data-label="%s" data-mode="%s"><script type="text/gabc">%s</script></div>' % (
                E(it[2] if len(it) > 2 else ''), E(str(it[3]) if len(it) > 3 else ''), g.replace('</script', '<\\/script'))))
        elif it[0] == 'html': close(); out.append(it[1])   # made ready in proc_monthly.py: a rubric of another book, a link
        elif it[0] == 'note': notes.append((st['at'], it[1]))
        elif it[0] == 'h':
            en, note = caption(it[2]); id_ = it[3] if len(it) > 3 else '%s-%d' % (sid, nh + 1)
            if fold == 'h' or (isinstance(fold, tuple) and nh in fold): openfold(it[1], en, id_)
            else: close(); out.append(head3(it[1], en, id_)); st['at'] = st['at'] if st['fold'] else re.sub(r'[,(].*', '', en).strip()
            if note: notes.append((en, note[0].upper() + note[1:] + '.'))
            nh += 1
        elif it[0] == 'lit':
            close(); rows = []
            for la, rl, en, re_ in it[1]:
                if la == '*': rows.append('<div class="pc-row pc-rr"><p lang="la">%s</p><p class="pr-en" lang="en">%s</p></div>' % (E(rl), E(re_))); continue
                rows.append('<div class="pc-row"><p lang="la">%s <span class="pc-resp">%s</span></p><p class="pr-en" lang="en">%s <span class="pc-resp">%s</span></p></div>' % (E(la), E(rl), E(en), E(re_)))
            out.append('<div class="pc-lit">' + ''.join(rows) + '</div>')
            if isinstance(fold, tuple) and st['fold']: endfold()   # (the litany in Latin and English is all that this fold holds)
        else: raise SystemExit('unknown item %r' % (it[0],))
    endfold()
    if (sid, '#end') in LINKS: used.add((sid, '#end')); out.append(link(LINKS[(sid, '#end')]))
    late = sid == 'appendix1930'
    p = [('Source.', '<i>Processionarium juxta ritum Sacri Ordinis Prædicatorum</i> (Rome, %s), %s.' % ('1930' if late else '1913, ed. Cormier', pages(s)) + (' Where the book of 1930 rules otherwise, or the Cæremoniale of 1869 adds something, its words stand beside a line, with its name and page.' if any(i[0] == 'html' and 'pr-from' in i[1] for i in items) else '')), ('English.', ENGLISH)]
    if any(i[0] == 'gabc' for i in items): p.append(('Chant.', CHANT if not late else 'Read from the pages of the book.'))
    p += [((a.rstrip('.') + '.') if a else '', E(t)) for a, t in notes]
    out.append('<footer class="pc-foot hide-print"><details class="rt-fold"><summary><span><b>About this text</b></span></summary>' + ''.join('<p>%s%s</p>' % ('<b>%s</b> ' % E(a) if a else '', t) for a, t in p) + '</details></footer>')
    out.append('</section>')
    return '\n'.join(out)

ENGLISH = 'The English is an AI translation from the Latin, not yet checked by a human translator.'
CHANT = ('Typeset from the book, note by note. Where the book prints a versicle, a prayer or a Gospel without notes, it is set here to the book’s own tones (Regulæ Cantus, pp. 395-396, 405, 407-408, 424-426); the stanzas of a hymn printed without notes are set to the notes of the first, and their Amen as on p. 401.')
out = ['<div class="content"><div class="inner">', '  <main id="proc">', '    <div class="pc-home">', '    <h1>Processions</h1>']
for g, xs in GROUPS:
    out.append('    <section class="hide-print"><h2>%s</h2><ul class="pc-items">%s</ul></section>' % (E(g), ''.join('<li><a href="#%s"><b>%s</b><span>%s</span></a></li>' % (i, E(n), E(t)) for i, n, t in xs)))
out.append('    <footer class="pc-foot"><details class="rt-fold"><summary><span><b>About this text</b></span></summary><p><b>Source.</b> <i>Processionarium juxta ritum Sacri Ordinis Prædicatorum</i> (Rome, 1913, ed. Cormier; scan by the Church Music Association of America). What the edition of 1930 has otherwise is said in its place, with its page.</p><p><b>Chant.</b> %s</p><p><b>English.</b> %s</p></details></footer>' % (CHANT, ENGLISH))
out.append('    </div>')
out += [section(s) for s in SECTIONS]
assert set(LINKS) == used, set(LINKS) - used
out.append('  ')

# ---- the frame (head, bars, foot) is that of prayers.html; the faces of the words are those of rites.html
shell = open(R + '/prayers.html', encoding='utf8').read().replace('src="min/', 'src="js/').replace('href="min/', 'href="')      # (tools/speed/min.js names the small copies)
head = shell[:shell.index('<div class="content">')].replace('Prayers of the Priest', 'Processions').replace('aria-current="page"', ''); tail = shell[shell.index('</main>'):]
FACES = '\n'.join(re.findall(r'@font-face \{ font-family: \'EB Garamond\';[^}]*\}', open(R + '/rites.html', encoding='utf8').read())); assert FACES
STYLE = '<script>document.documentElement.classList.add("pc-js");if(location.hash.length>1)document.documentElement.classList.add("pc-one")</script>\n<style>\n' + FACES + '\n' + open(H + '/page.css', encoding='utf8').read().strip() + '\n</style>'
# js/names.js: the Pope's name in the prayer for the Pope, p. 134 (OPNames.gabc; Joseph, RULINGS.md 3 Dec 2026 09:05: the chant sings the Pope's name). The chant is drawn before js/shell.js runs.
def dirs():
    """the short directions of tools/proc/dirs.txt; each must belong to a rubric of the page"""
    D = {}
    for l in open(H + '/dirs.txt', encoding='utf-8'):
        if ' => ' in l and not l.startswith('#'): a, b = l.rstrip('\n').split(' => ', 1); D[a] = b
    return D
RENDER = '<script src="js/exsurge.min.js"></script><script src="js/play.js"></script><script src="js/chant.js"></script><script src="js/names.js"></script>\n<script>\nvar DIR = ' + json.dumps(dirs(), ensure_ascii=False).replace('</', '<\\/') + ';\n' + open(H + '/page.js', encoding='utf8').read().strip() + '\n</script>'
def once(s, a, b): assert a in s, a; return s.replace(a, b, 1)
tail = once(tail, '<script src="js/shell.js"></script>', RENDER + '\n<script src="js/shell.js"></script>')
if 'versiculum.css' not in head: head = once(head, '<link rel="stylesheet" href="style.css">', '<link rel="stylesheet" href="versiculum.css">\n<link rel="stylesheet" href="style.css">')
if 'play.css' not in head: head = once(head, '<link rel="stylesheet" href="shell.css">', '<link rel="stylesheet" href="shell.css">\n  <link rel="stylesheet" href="play.css">')
head = re.sub(r'<body class="[^"]*">', '<body class="pc">', head, count=1)
head = once(head, '</head>', STYLE + '\n</head>')
page = head + '\n'.join(out) + tail
page = page.replace('href="processions.html"', 'href="processions.html" aria-current="page"', 1)
ids = re.findall(r'\sid="([^"]+)"', re.sub(r'<script.*?</script>', '', page, flags=re.S)); assert len(ids) == len(set(ids)), [i for i in ids if ids.count(i) > 1]
for a in re.findall(r'href="#([^"]+)"', page): assert a in ids, a
open(R + '/processions.html', 'w', encoding='utf8').write(page)
print('processions.html', len(page), 'sections', len(SECTIONS), 'chants', page.count('pc-gabc" data'))
if '-v' in sys.argv:
    print('words shown under the notes because they are not the same:'); [print('  ', a, '|', b.replace('\n', ' ')) for a, b in unsame]
