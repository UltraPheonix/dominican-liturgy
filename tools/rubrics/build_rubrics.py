"""Build rubrics.html (Rubricae generales Missarum, Missale O.P. 1939, Latin and English) from rubrics_data.py.
Usage: python3 tools/rubrics/build_rubrics.py"""
import html, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from rubrics_data import PROLOGUE, TITLES, COLOURS
ROOT = os.path.join(H, '..', '..')
E = html.escape

def slug(n): return 'tit-' + n.lower()

# the words of prayers and chants named in the rubrics (said or not said), set in bold in both columns
INC = ['Gloria in excelsis Deo', 'Gloria in excelsis', 'Gloria Patri', 'Gloria tibi Domine', 'Te Deum laudamus', 'Kyrie eleison',
  'Christe eleison', 'Credo', 'Oremus', 'Dominus vobiscum', 'Et cum spiritu tuo', 'Domine exaudi orationem meam: et clamor meus ad te veniat',
  'Domine exaudi orationem meam', 'Orate fratres', 'Per omnia saecula saeculorum', 'Per Dominum nostrum', 'Qui vivis et regnas cum Deo Patre',
  'Per eumdem Dominum nostrum', 'Per eumdem Dominum', 'Qui tecum vivit', 'in unitate ejusdem Spiritus Sancti', 'Ite Missa est', 'Ite missa est',
  'Benedicamus Domino', 'Deo gratias', 'Requiescant in pace', 'Amen', 'Placeat', 'In principio erat Verbum', 'In principio',
  'Initium sancti Evangelii', 'Cum natus esset Jesus', 'Sequentia sancti Evangelii secundum', 'Memento', 'Communicantes', 'Hanc igitur',
  'Cum sanctificatus fuero', 'Omnipotens sempiterne Deus, qui vivorum', 'Omnipotens', 'Deus qui de beatae Mariae', 'Deus qui caritatis',
  'Deus, qui caritatis', 'Deus qui salutis', 'Deus qui pro nobis Filium', 'A cunctis', 'Deus, qui inter summos', 'Deus, qui inter apostolicos',
  'Deus, qui inter Apostolicos', 'Deus, cui proprium', 'Quaesumus Domine, ut animae', 'Deus, veniae largitor', 'Inclina, Domine',
  'Quaesumus, Domine, pro tua', 'Fidelium Deus', 'Animabus, quaesumus', 'Propitiare, quaesumus', 'Deus, qui nos Patrem',
  'Deus Indulgentiarum', 'Deus, cujus miseratione', 'pontificali', 'sacerdotali', 'Gloria']
INC_RE = re.compile('(?<![\\w>])(' + '|'.join(re.escape(x) for x in sorted(INC, key=len, reverse=True)) + ')(?![\\w<])')
def mark(t, rx=None): return (rx or INC_RE).sub(r'<b class="rb-inc">\1</b>', E(t))
# the words of the prayers quoted in the Ritus (the Order of Mass, the ministers, Communion), bold in both columns
INC2 = INC + ["In nomine Patris, et Filii, et Spiritus Sancti. Amen", "In nomine Patris, et Filii, et Spiritus Sancti", "In nomine Patris, et Filii, etc.",
  "In nomine Patris, etc.", "In nomine Patris", "Confitemini Domino quoniam bonus", "Confitemini Domino, quoniam bonus", "Confitemini, etc.",
  "Quoniam in saeculum misericordia ejus", "Confiteor Deo, etc.", "Confiteor Deo", "Confiteor", "mea culpa", "Misereatur tui", "Misereatur vestri",
  "Misereatur, etc.", "Absolutionem, etc.", "Absolutionem", "et tibi, Pater", "vobis fratres", "tibi Pater", "vos fratres", "te Pater",
  "Adjutorium nostrum in nomine Domini", "Adjutorium, etc.", "Adjutorium", "Qui fecit caelum et terram", "Aufer a nobis, etc.", "Aufer a nobis",
  "Per Christum Dominum nostrum", "Per Christum", "Actiones nostras, quaesumus Domine, aspirando praeveni, et adjuvando prosequere: ut cuncta nostra operatio a te semper incipiat, et per te coepta finiatur. Per Christum Dominum nostrum. Amen.",
  "Actiones nostras", "Da Domine virtutem manibus meis ad abstergendam omnem maculam, ut sine pollutione mentis et corporis valeam tibi servire. Amen.",
  "Impone Domine capiti meo galeam salutis, ad expugnandos omnes diabolicos incursus. Amen.",
  "Dealba me Domine, et munda cor meum, ut in sanguine Agni dealbatus, gaudiis perfruar sempiternis. Amen.",
  "Praecinge me Domine cingulo puritatis, et exstingue in lumbis meis humorem libidinis, ut maneat in me virtus continentiae et castitatis. Amen.",
  "Merear Domine portare manipulum fletus et doloris, ut cum exsultatione recipiam mercedem laboris. Amen.",
  "Redde mihi Domine, obsecro, stolam immortalitatis, quam perdidi in praevaricatione primi parentis, et quamvis indignus accedo ad tuum sacrum mysterium, merear tamen gaudium sempiternum. Amen.",
  "Domine, qui dixisti: Jugum meum suave est, et onus meum leve: fac ut istud portare sic valeam, quod consequar tuam gratiam. Amen.",
  "Adoramus te", "Gratias agimus tibi", "Jesu Christe, suscipe deprecationem nostram", "Jesu Christe", "in excelsis", "Flectamus genua", "Levate",
  "Dominus sit in corde meo, et in labiis meis, ad pronuntiandum sanctum Evangelium pacis",
  "Dominus sit in corde tuo, et in labiis tuis, ad pronuntiandum sanctum Evangelium pacis", "Dominus sit in corde meo", "Jube domne benedicere",
  "Sequentia sancti Evangelii", "Sequentia", "Initium sancti Evangelii", "Initium, etc.", "Gloria tibi Domine", "Et procidentes adoraverunt eum",
  "Et procidens adoravit eum", "In nomine Jesu omne genu flectatur", "Adjuva nos Deus salutaris noster", "Veni Sancte Spiritus", "Veni sancte Spiritus",
  "exspiravit", "emisit spiritum", "Et incarnatus est, etc.", "Et incarnatus est", "Homo factus est", "simul adoratur, etc.", "simul adoratur",
  "Et vitam venturi saeculi", "in unum", "Jesum Christum", "Per Evangelica dicta deleantur nostra delicta", "Per Evangelica dicta, etc.",
  "Per Evangelica dicta", "Credo in unum Deum", "Quid retribuam Domino pro omnibus, quae retribuit mihi?", "Quid retribuam",
  "Calicem salutaris accipiam, et nomen Domini invocabo", "Calicem salutaris", "Immola Deo sacrificium laudis, et redde Altissimo vota tua",
  "Suscipe sancta Trinitas", "Suscipe, etc.", "Lavabo inter innocentes", "Domine dilexi decorem domus tuae, et locum habitationis gloriae tuae",
  "Lavabo, etc.", "In spiritu humilitatis", "In spiritu, etc.", "et placeat tibi", "ut meum, ac vestrum pariter in conspectu Domini sit acceptum sacrificium",
  "Domine exaudi orationem meam, et clamor meus ad te veniat", "Sursum corda", "Habemus ad Dominum", "Gratias agamus Domino Deo nostro", "Gratias agamus",
  "Deo nostro", "Dignum et justum est", "supplici confessione dicentes", "supplici confessione, etc.", "Sanctus, Sanctus, Sanctus", "Sanctus, etc.",
  "Benedictus, qui venit", "Benedictus qui venit", "Te igitur", "In primis", "Memento Domine", "Per eumdem Christum", "Quam oblationem",
  "Qui pridie", "elevatis oculis in caelum", "benedixit", "Accipite, et bibite", "Accipite", "Simili modo", "accipiens et hunc praeclarum Calicem",
  "Item tibi gratias agens", "Hic est enim calix Sanguinis mei", "Haec quotiescumque feceritis, in mei memoriam facietis", "Unde et memores",
  "Hostiam puram", "Panem sanctum", "Calicem salutis", "Supra quae", "Supplices te rogamus", "ut quotquot", "altaris participatione",
  "benedictione caelesti", "Per eumdem", "Memento etiam", "Nobis quoque peccatoribus", "Per quem haec omnia", "sanctificas", "et praestas nobis",
  "Per ipsum", "Deo Patri", "Oremus. Praeceptis salutaribus moniti", "Praeceptis salutaribus moniti", "Pater noster", "Et ne nos inducas in tentationem",
  "Sed libera nos a malo", "Libera nos, quaesumus Domine", "Da propitius pacem", "da propitius pacem", "et ab omni perturbatione securi", "Pax Domini sit semper vobiscum",
  "Pax Domini", "Agnus Dei, etc.", "Agnus Dei", "Haec sacrosancta commixtio, etc.", "Haec sacrosancta commixtio", "Pax tibi, et Ecclesiae sanctae Dei",
  "Domine Jesu Christe, Fili Dei vivi", "Domine Jesu Christe, etc.", "Corpus et Sanguis Domini nostri Jesu Christi custodiant me in vitam aeternam. Amen",
  "Corpus et Sanguis Domini nostri, etc.", "Corpus Domini nostri Jesu Christi custodiat te in vitam aeternam. Amen", "Quod ore sumpsimus",
  "Humiliate capita vestra Deo", "Humiliate capita, etc.", "Placeat tibi sancta Trinitas", "Benedictio Dei omnipotentis, Patris, et Filii, et Spiritus Sancti descendat super vos, et maneat semper. Amen",
  "Benedictio Dei omnipotentis", "Patris, et Filii, etc.", "Et Verbum caro factum est", "et habitavit in nobis", "In principio erat Verbum",
  "Benedicite omnia opera", "Benedicite", "Benedictus Deus", "Pater, et Filius, et Spiritus Sanctus", "Asperges me", "Ostende nobis, etc.", "Exaudi nos, etc.",
  "Salve sancta parens", "Te decet", "Requiem aeternam", "miserere nobis", "dona nobis pacem", "dona eis requiem", "sempiternam", "Domine exaudi orationem meam"]
INC2_RE = re.compile('(?<![\\w>])(' + '|'.join(re.escape(x) for x in sorted(set(INC2), key=len, reverse=True)) + ')(?![\\w<])')


def pair(la, en, pid=None, rx=None):
    return ('<div class="rb-pair"' + (' id="%s"' % pid if pid else '') + '><p class="rb-la" lang="la">%s</p><p class="rb-en" lang="en">%s</p></div>' % (mark(la, rx), mark(en, rx)))

import glob, importlib
# the other rubrics of the Missal (Ritus servandus etc.): one module per part, tools/rubrics/ritus_*.py, each defining a tuple
# (id, Latin title, English title, [(number, Latin heading, English heading, [(Latin, English), ...]), ...]); ORDER = Missal order
ORDER_BEFORE = ['ritus_defectibus', 'ritus_praeparatio', 'ritus_modus', 'ritus_varia', 'ritus_ministri', 'ritus_communio']
ORDER_AFTER = []
def load(names):
    out = []
    for n in names:
        if os.path.exists(os.path.join(H, n + '.py')):
            m = importlib.import_module(n); out += [v for k, v in vars(m).items() if k.isupper() and isinstance(v, tuple)]
    return out
def part_html(P, toc, body):
    pid, la, en, chs = P
    sub = []
    for num, hla, hen, paras in chs:
        cid = pid + '-' + (num or 'p').lower()
        if hla: sub.append('<li><a href="#%s"><span class="rb-n">%s</span> %s <span class="rb-toc-en">%s</span></a></li>' % (cid, num, E(hla), E(hen)))
        body.append('<section class="rb-sec" id="%s">%s%s</section>' % (cid, ('<h3 class="rb-h3"><span class="rb-n">%s</span> %s<span class="rb-h-en">%s</span></h3>' % (num, E(hla), E(hen))) if hla else '', ''.join(pair(a, b, cid + '-' + str(i + 1), INC2_RE) for i, (a, b) in enumerate(paras))))
        for i, (a, b) in enumerate(paras): RUBTEXT[cid + '-' + str(i + 1)] = [hen or en, mark(b, INC2_RE)]
    toc.append('<li class="rb-part"><a href="#%s">%s <span class="rb-toc-en">%s</span></a>%s</li>' % (pid, E(la), E(en), ('<ol>' + ''.join(sub) + '</ol>') if sub else ''))
body = []
toc = []
RUBTEXT = {}  # paragraph id -> [English heading, English text], for the directions on the Mass page (data/rubtext.js)
for P in load(ORDER_BEFORE):
    body.append('<h2 class="rb-ph" id="%s">%s<span class="rb-h-en">%s</span></h2>' % (P[0], E(P[1]), E(P[2])))
    part_html(P, toc, body)
gen_toc = []
body.append('<h2 class="rb-ph" id="generales">Rubricae generales Missarum<span class="rb-h-en">General rubrics of the Mass</span></h2>')
body.append('<section class="rb-sec" id="prooemium">' + pair(*PROLOGUE) + '</section>')
for n, la, en, paras in TITLES:
    gen_toc.append('<li><a href="#%s"><span class="rb-n">%s</span> %s <span class="rb-toc-en">%s</span></a></li>' % (slug(n), n, E(la), E(en)))
    body.append('<section class="rb-sec" id="%s"><h2><span class="rb-n">%s</span> %s<span class="rb-h-en">%s</span></h2>%s</section>'
                % (slug(n), n, E(la), E(en), ''.join(pair(a, b, slug(n) + '-' + str(i + 1)) for i, (a, b) in enumerate(paras))))
    for i, (a, b) in enumerate(paras): RUBTEXT[slug(n) + '-' + str(i + 1)] = [en, mark(b)]
la, en, paras = COLOURS
gen_toc.append('<li><a href="#colores">%s <span class="rb-toc-en">%s</span></a></li>' % (E(la), E(en)))
toc.append('<li class="rb-part"><a href="#generales">Rubricae generales Missarum <span class="rb-toc-en">General rubrics of the Mass</span></a><ol>' + ''.join(gen_toc) + '</ol></li>')
body.append('<section class="rb-sec" id="colores"><h2>%s<span class="rb-h-en">%s</span></h2>%s</section>'
            % (E(la), E(en), ''.join(pair(a, b) for a, b in paras)))
for P in load(ORDER_AFTER):
    body.append('<h2 class="rb-ph" id="%s">%s<span class="rb-h-en">%s</span></h2>' % (P[0], E(P[1]), E(P[2])))
    part_html(P, toc, body)
# the Caeremoniale O.P. 1869 (tools/caer/text/*.txt, tools/rubrics/caer.py); the book spells ae/oe as ligatures
import caer
_inc3 = set(INC2) | {x.replace('ae', 'æ').replace('oe', 'œ') for x in INC2} | {'Kyrie, eleison', 'Kyrie eleison', 'Gloria in excelsis', 'Asperges me', 'Ite, Missa est', 'Ite Missa est'}
INC3_RE = re.compile('(?<![\\w>])(' + '|'.join(re.escape(x) for x in sorted(_inc3, key=len, reverse=True)) + ')(?![\\w<])(?!\\s+[Vv]esperis)')  # not 'In primis Vesperis' (first Vespers), only the Canon's In primis
_ct, _cb = caer.html_parts(mark, INC3_RE, RUBTEXT)
toc += _ct; body += _cb
body.append(caer.SOURCES)

# The page's own language switch (js/pagelang.js: Latin, Latin and English, English; Joseph, 5 Dec 2026). Each heading and each
# entry of the contents has its Latin in a span (rb-h-la, rb-toc-la) beside the English one (rb-h-en, rb-toc-en), so either can
# be hidden; and the Cæremoniale's citation (Caer. O.P. 1869, n., p.) stands after the two paragraphs, not inside the English
# one, so that it stays when only the Latin is shown (on a computer, with both, it sits under the English as before).
_HN = re.compile(r'(<h[23][^>]*>)(<span class="rb-n">[^<]*</span> ?)?((?:(?!<span class="rb-h-en">|</h[23]>).)+?)(<span class="rb-h-en">)', re.S)
_TN = re.compile(r'(<a href="#[^"]*">)(<span class="rb-n">[^<]*</span> )?([^<]+?) (<span class="rb-toc-en">)')
_CITE = re.compile(r'(<span class="caer-cite">.*?</span>)</p></div>')
def by_lang(x):
    x = _HN.sub(lambda m: m.group(1) + (m.group(2) or '') + '<span class="rb-h-la">' + m.group(3) + '</span>' + m.group(4), x)
    x = _TN.sub(lambda m: m.group(1) + (m.group(2) or '') + '<span class="rb-toc-la">' + m.group(3) + '</span> ' + m.group(4), x)
    return _CITE.sub(r'</p>\1</div>', x)
body = [by_lang(x) for x in body]
toc = [by_lang(x) for x in toc]

# The page is very long (about a million pixels on a phone), so style.css gives each section content-visibility: auto, and the
# browser lays out and paints only the sections near the screen. A section not yet drawn needs a height close to its real one,
# or the scrollbar would jump about; so each section gets an estimate here, for a phone (--cp, one column) and for a computer
# (--cd, Latin and English side by side). The numbers (characters a line, line height, heading) were fitted to the heights of
# all the sections as Chromium draws them (median error 2-3%); once a section has been drawn the browser keeps its real height.
_PAIR_RE = re.compile(r'<div class="rb-pair[^"]*"[^>]*><p[^>]*>(.*?)</p><p[^>]*>(.*?)</p>(<span class="caer-cite">.*?</span>)?</div>')
def _tlen(h): return len(html.unescape(re.sub(r'<[^>]+>', '', h)))
def _up(n, k): return -(-n // k)
# For each language of the page's switch (--c?b both, --c?l Latin, --c?e English; the CSS below picks the pair for the language
# shown): with one language, a computer has one column, 760 px wide.
def est(sec):
    hd = 54 if re.search(r'<h[23][ >]', sec) else 0
    pb = db = pl = dl = pe = de = hd
    for la, en, ct in _PAIR_RE.findall(sec):
        a, b, c = _tlen(la), _tlen(en), _tlen(ct)
        pb += (_up(a, 42) + _up(b + c, 46)) * 25 + 18      # a phone: one column, 42 characters a line (the English, in italic, 46)
        db += max(_up(a, 62), _up(b + c, 65)) * 27 + 14    # a computer: two columns, 62 characters a line (65)
        pl += (_up(a, 42) + (1 if c else 0)) * 25 + 14
        dl += (_up(a, PL_D) + (1 if c else 0)) * 27 + 14
        pe += (_up(b, PE_P) + (1 if c else 0)) * 25 + 14
        de += (_up(b, PE_D) + (1 if c else 0)) * 27 + 14
    return tuple(int(round(v, -1)) for v in (pb, db, pl, dl, pe, de))
PL_D, PE_P, PE_D = 92, 40, 88
def with_size(item):
    if not item.startswith('<section class="rb-sec"'): return item
    return item.replace('<section class="rb-sec"', '<section class="rb-sec" style="--cpb:%dpx;--cdb:%dpx;--cpl:%dpx;--cdl:%dpx;--cpe:%dpx;--cde:%dpx"' % est(item), 1)
body = [with_size(x) for x in body]

# Two pages, each a book of its own (Joseph, 5 Dec 2026: "give the ceremonials and rubrics its own pages", "make the chapters
# look nicer"): rubrics.html (the Missal's rubrics, 1939) and caeremoniale.html (the Cæremoniale O.P., 1869).
# Each opens on its contents: the title and the language switch, a word on the book, and its chapters as a list (the
# Cæremoniale's under its Pars and Caput, as the book has them). A chapter is read alone (one heading h2 to the next, as
# before: Safari will not keep a page a million pixels tall drawn smoothly), under a bar with the way back to the contents
# and the switch; it opens on its own heading (the place in the book, the title, and what is in it), and ends with the
# chapters before and after it. js/rubrics.js shows one or the other; without it (and in print) everything is shown.
# The paragraphs' ids are unchanged: rubrics.html#caer-... (the Mass page, the search, links kept elsewhere) is sent on to
# caeremoniale.html from the head of rubrics.html.
_H2T = re.compile(r'<h2[^>]*>(?:<span class="rb-n">([^<]*)</span> ?)?<span class="rb-h-la">(.*?)</span><span class="rb-h-en">(.*?)</span></h2>', re.S)
def _id(x): return re.search(r' id="([^"]+)"', x).group(1)
ROMAN = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X']
kc = next(i for i, x in enumerate(body) if ' id="caer"' in x)
rub_items = body[:kc]
caer_items = [x for x in body[kc + 2:] if not x.startswith('<section class="rb-sources"')]
caer_intro = re.sub(r'\s*The English is an AI translation\.', '', re.search(r'<p class="rb-src">(.*?)</p>', body[kc + 1], re.S).group(1))
_srcli = re.findall(r'<li>.*?</li>', caer.SOURCES, re.S)

def split(items):
    chs = []
    for x in items:
        starts = x.startswith('<h2') or re.match(r'<section[^>]*><h2', x)
        # a part's opening that has no text of its own (its title, a note) goes with the chapter that follows it
        if (starts and not (chs and not any(y.startswith('<section class="rb-sec"') for y in chs[-1]))) or not chs: chs.append([x])
        else: chs[-1].append(x)
    return chs

def k2(la, en, cls='rb-k'):   # a label in Latin and in English, only one of them shown (the English with the page in English)
    return '<span class="%s-la">%s</span><span class="%s-en">%s</span>' % (cls, la, cls, en)

def chapter(book, ch):
    """-> dict: the chapter's first id, its number, title (Latin, English), group, the heading h2 taken out, the rest"""
    first = ch[0]
    if first.startswith('<h2'):
        fid, h2, rest = _id(first), first, ch[1:]
    else:   # <section id=..><h2>..</h2>...
        m = re.match(r'(<section[^>]*>)(<h2[^>]*>.*?</h2>)(.*)$', first, re.S)
        fid, h2, rest = _id(first), m.group(2), [m.group(1) + m.group(3)] + ch[1:]
    m = _H2T.search(h2)
    n, la, en = (m.group(1) or ''), m.group(2).strip(), m.group(3).strip()
    c = dict(id=fid, n=n, la=la, en=en, rest=rest, kla='', ken='')
    if book == 'caer':
        p = re.match(r'caer-p(\d)-c(\d)-a', fid)
        if p.group(1) in '05':   # the letter at the head of the book, the Appendix and the Addenda at its end: no Part, no Article
            c.update(group='p%s-c%s' % p.groups()); g = CAPUT[c['group']]
            if p.group(1) == '5': c.update(kla=g[2], ken=g[3])
            c['secs'] = []
            return c
        ma = re.match(r'^.*?Articulus ([IVX]+)\.\s*(.*)$', la, re.S); me = re.match(r'^.*?Article ([IVX]+(?: \(printed [IVX]+\))?)\.\s*(.*)$', en, re.S)
        c.update(n=ma.group(1), la=ma.group(2), en=me.group(2), group='p%s-c%s' % p.groups(),
                 kla='Pars %s · Caput %s · Articulus %s' % (ROMAN[int(p.group(1))], ROMAN[int(p.group(2))], ma.group(1)),
                 ken='Part %s, Chapter %s, Article %s' % (ROMAN[int(p.group(1))], ROMAN[int(p.group(2))], me.group(1)))
    else:
        gen = fid.startswith('tit-') or fid == 'colores'
        c['group'] = 'gen' if (gen or fid == 'generales') else ''
        if gen: c.update(kla='Rubricae generales Missarum' + (' · ' + n if n else ''), ken='General rubrics of the Mass' + (' · ' + n if n else ''))
    # what is in it: its sections (h3), to go straight to one
    c['secs'] = re.findall(r'<section class="rb-sec"[^>]*? id="([^"]+)"[^>]*><h3 class="rb-h3">(.*?)</h3>', ''.join(rest), re.S)
    return c

def title_html(c, tag='span'):
    return ('<span class="rb-n">%s</span>' % c['n'] if c['n'] else '') + '<%s class="rb-tt"><span class="rb-h-la">%s</span><span class="rb-h-en">%s</span></%s>' % (tag, c['la'], c['en'], tag)

CHEV = '<svg class="rb-chev" width="9" height="15" viewBox="0 0 9 15" aria-hidden="true"><path d="M1.5 1.5 7.5 7.5 1.5 13.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def row(c):
    return '<li><a class="rb-row" href="#%s">%s%s</a></li>' % (c['id'], title_html(c), CHEV)

CAPUT = {   # the Cæremoniale's parts and chapters, as its own table of contents gives them (tools/caer/toc.md)
    'p0-c0': ('', '', 'Litteræ approbationis', 'The letter of approbation'),
    'p1-c1': ('Pars I · Caput I', 'Part I, Chapter I', 'De ordine Officii recitandi', 'Of the order of reciting the Office'),
    'p1-c2': ('Pars I · Caput II', 'Part I, Chapter II', 'De ordine Missæ celebrandæ', 'Of the order of the Mass to be celebrated'),
    'p2-c1': ('Pars II · Caput I', 'Part II, Chapter I', 'De rebus requisitis ad cultum divinum', 'Of the things required for divine worship'),
    'p2-c2': ('Pars II · Caput II', 'Part II, Chapter II', 'De Cæremoniis quæ communiter ab omnibus aut pluribus fiunt, tam in Officio quam in Missa', 'Of the ceremonies done by all or by many, in the Office and at Mass'),
    'p3-c1': ('Pars III · Caput I', 'Part III, Chapter I', 'De Cantore et ministris', 'Of the cantor and the ministers'),
    'p3-c2': ('Pars III · Caput II', 'Part III, Chapter II', 'De Sacerdote', 'Of the priest'),
    'p4-c1': ('Pars IV · Caput I', 'Part IV, Chapter I', 'De Rubricis propriis tam de tempore quam de Sanctis per anni circulum', 'Of the proper rubrics of the season and of the saints through the year'),
    'p4-c2': ('Pars IV · Caput II', 'Part IV, Chapter II', 'De Rubricis propriis aliquarum functionum passim occurrentium', 'Of the proper rubrics of some functions that occur from time to time'),
    'p5-c0': ('', '', 'Appendix', 'Appendix'),
}
def contents(book, cs):
    out, i = [], 0
    if book == 'rub':
        out.append('<ol class="rb-list">' + ''.join(row(c) for c in cs if not c['group']) + '</ol>')
        g = next(c for c in cs if c['id'] == 'generales')
        out.append('<div class="rb-g"><a class="rb-g-t" href="#generales"><span class="rb-h-la">%s</span><span class="rb-h-en">%s</span>%s</a></div>' % (g['la'], g['en'], CHEV))
        out.append('<ol class="rb-list">' + ''.join(row(c) for c in cs if c['group'] == 'gen' and c['id'] != 'generales') + '</ol>')
    else:
        for key in CAPUT:
            k = CAPUT[key]; rows = [c for c in cs if c['group'] == key]
            if not rows: continue
            if key == 'p0-c0': out.append('<ol class="rb-list">' + ''.join(row(c) for c in rows) + '</ol>'); continue   # one row at the head
            if not k[0]: out.append('<div class="rb-g"><h2 class="rb-g-t"><span class="rb-h-la">%s</span><span class="rb-h-en">%s</span></h2></div>' % (k[2], k[3])); out.append('<ol class="rb-list">' + ''.join(row(c) for c in rows) + '</ol>'); continue
            out.append('<div class="rb-g"><p class="rb-g-k">%s</p><h2 class="rb-g-t"><span class="rb-h-la">%s</span><span class="rb-h-en">%s</span></h2></div>' % (k2(k[0], k[1]), k[2], k[3]))
            out.append('<ol class="rb-list">' + ''.join(row(c) for c in rows) + '</ol>')
    return '<nav class="rb-contents" aria-label="Contents">' + '\n'.join(out) + '</nav>'

BOOK = {
    'rub': dict(file='rubrics.html', other='caeremoniale.html', la='Rubricae Missalis', en='Rubrics of the Missal', short='Rubrics of the Missal',
                tla='Dominican Rite — Rubricae Missalis', ten='Dominican Rite — Rubrics of the Missal', key='Language of the Rubrics', h1id='top'),
    'caer': dict(file='caeremoniale.html', other='rubrics.html', la='Cæremoniale O.P. (1869)', en='The Ceremonial of the Order of Preachers, 1869', short='Cæremoniale 1869',
                 tla='Dominican Rite — Cæremoniale O.P. 1869', ten='Dominican Rite — The Ceremonial of the Order, 1869', key='Language of the Cæremoniale', h1id='caer'),
}
INTRO = {
    'rub': '''<p class="rb-src">All the rubrics of the <i>Missale juxta ritum Sacri Ordinis Praedicatorum</i> (Rome, 1939), in the order of the Missal:
      the defects in celebrating Mass, the preparation, the rite of Low Mass, the ceremonial of the ministers at the solemn and conventual
      Mass, Holy Communion, the general rubrics and the colours, with an English translation. The <a href="caeremoniale.html"><i>Cæremoniale</i> of the Order (1869)</a> has a page of its own.</p>
    <p class="ai-note"><b>The English is an AI translation</b> (made with Claude) and has not yet been checked by a human translator. The Latin is the text of the Missal; where the two differ, follow the Latin. The Latin follows the Missal as printed, including the changes made to it up to
      1939; the later supplements and the reforms of 1955 and after are not included.</p>''',
    'caer': '<p class="rb-src">' + caer_intro + '''</p>
    <p class="ai-note"><b>The English is an AI translation</b> (made with Claude) and has not yet been checked by a human translator. The Latin is the text of the <i>Cæremoniale</i> as printed in 1869; where the two differ, follow the Latin.</p>''',
}
SOURCES = {'rub': _srcli[0], 'caer': _srcli[1]}
LEAD = {
    'rub': 'The rubrics of the Dominican Missal of 1939, in Latin with an English translation made with AI.',
    'caer': 'The ceremonial of the Order of Preachers, printed in 1869, in Latin with an English translation made with AI.',
}

def pn(cls, c, arrow, href=None, la=None, en=None):
    t = '<span class="rb-pn-k">%s</span><span class="rb-h-la">%s</span><span class="rb-h-en">%s</span>' % (
        arrow, la or ((c['n'] + ' ') if c['n'] else '') + c['la'], en or ((c['n'] + ' ') if c['n'] else '') + c['en'])
    return '<a class="%s" href="%s">%s</a>' % (cls, href or '#' + c['id'], t)

CH = {}
def caer_index(ids):
    """[the first and last number of each chapter, the other ids that do not name their chapter], for js/rubrics.js chapterOf()"""
    N, O = {}, {}
    for k, L in ids.items():
        n = [int(m[1]) for x in L for m in [re.match(r'caer-(\d+)', x)] if m]
        if n: N[k] = [min(n), max(n)]
        for x in L:
            if not re.match(r'caer-(\d|p\d-c\d-a\d)', x): O[x[5:]] = k
    def of(x):   # as in js/rubrics.js
        if x[5:] in O: return O[x[5:]]
        m = re.match(r'caer-(p\d-c\d-a\d+)', x)
        if m and m[1] in ids: return m[1]
        m = re.match(r'caer-(\d+)', x)
        return next((k for k, r in N.items() if r[0] <= int(m[1]) <= r[1]), None) if m else O.get(x[5:])
    for go in (0, 1):   # a number divided between two articles (128, 128b) is named with its own
        for k, L in ids.items():
            for x in L:
                if of(x) != k: assert not go, (x, k, of(x)); O[x[5:]] = k
    return [N, O]

def build(book):
    B = BOOK[book]; cs = [chapter(book, ch) for ch in split(rub_items if book == 'rub' else caer_items)]
    other = BOOK['caer' if book == 'rub' else 'rub']
    N, out = len(cs), []
    for i, c in enumerate(cs):
        kick = ('<span class="rb-kick-t">%s</span>' % k2(c['kla'], c['ken'])) if c['kla'] else ''
        secs = ''
        if len(c['secs']) >= 2:
            secs = ('<details class="rb-in hide-print"><summary><span>In this chapter</span><span class="rb-in-n">%d sections</span></summary><ol>%s</ol></details>'
                    % (len(c['secs']), ''.join('<li><a href="#%s">%s</a></li>' % (sid, h) for sid, h in c['secs'])))
        head = ('<header class="rb-chh"><p class="rb-kick">%s<span class="rb-cnt">%s%d of %d</span></p><h2 class="rb-cht"%s>%s</h2>%s</header>'
                % (kick, '' if kick else 'Chapter ', i + 1, N, (' id="%s"' % c['id']) if not c['rest'] or not c['rest'][0].startswith('<section') or _id(c['rest'][0]) != c['id'] else '',
                   title_html(c), secs))
        prev = pn('prev', cs[i - 1], '‹ Previous') if i else (pn('prev', None, '‹ ' + other['short'], other['file'], other['la'], other['en']) if book == 'caer' else '<span class="rb-pn-none"></span>')
        nxt = pn('next', cs[i + 1], 'Next ›') if i + 1 < N else (pn('next', None, other['short'] + ' ›', other['file'], other['la'], other['en']) if book == 'rub' else '<span class="rb-pn-none"></span>')
        nav = '<nav class="rb-pn hide-print" aria-label="Chapters">%s%s<a class="rb-pn-c" href="#contents">All chapters</a></nav>' % (prev, nxt)
        rest = '\n    '.join(c['rest'])
        # the Cæremoniale is too long for one page (3 MB): the page has the contents and each chapter's heading, and js/rubrics.js
        # fetches the chapter that is opened (data/caer-ch/p1-c1-a1.json); caer_index() says which chapter holds which number
        lazy = '' if book == 'rub' else ' data-src="%s"' % c['id'][5:]
        if lazy: CH[c['id'][5:]] = rest; rest = ''
        out.append('<article class="rb-ch" data-first="%s"%s>%s\n    %s%s</article>' % (c['id'], lazy, head, rest, nav))
    home = '''<section class="rb-home" id="contents">
    <h1 id="%s"><span class="rb-h-la">%s</span><span class="rb-t-en">%s</span></h1>
    <p class="rb-lead">%s</p>
    %s
    <section class="rb-sources" id="sources"><h2>About this book</h2>%s<ul>%s</ul></section>
  </section>''' % (B['h1id'], B['la'], B['en'], LEAD[book], contents(book, cs), INTRO[book], SOURCES[book])
    main = home + '\n  <div class="rb-bar hide-print"><a class="rb-back" href="#contents"><svg width="9" height="15" viewBox="0 0 9 15" aria-hidden="true"><path d="M7.5 1.5 1.5 7.5 7.5 13.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>All chapters</a></div>\n  ' + '\n  '.join(out)
    # a link to a paragraph of the other book goes to its page
    ids = {k: re.findall(r' id="([^"]+)"', v) for k, v in CH.items()} if book == 'caer' else {}
    mine = set(re.findall(r' id="([^"]+)"', main)).union(*ids.values())
    link = lambda t: re.sub(r'href="#([^"]+)"', lambda m: m.group(0) if m.group(1) in mine else 'href="%s#%s"' % (other['file'], m.group(1)), t)
    main = link(main)
    for k in ids: CH[k] = link(CH[k])
    if ids: main = main.rstrip() + '\n  <script type="application/json" id="rbIndex">' + json.dumps(caer_index(ids), separators=(',', ':')) + '</script>\n'
    return B, main, N

RUBR = r'''if(/^#caer/.test(location.hash))location.replace('caeremoniale.html'+location.hash);'''
def page(book):
    B, main, N = build(book)
    redirect = RUBR if book == 'rub' else ''
    return TEMPLATE.replace('@TITLE@', B['ten']).replace('@REDIRECT@', redirect).replace('@CSS@', caer.CSS + CSS).replace('@MAIN@', main) \
        .replace('@TLA@', B['tla']).replace('@TEN@', B['ten']).replace('@KEY@', B['key']).replace('@BOOK@', book), N

CSS = r'''
    /* ---- the book's contents (its first view) */
    .rb .rb-home h1 { margin: 0; }
    .rb .rb-contents { max-width: 760px; margin: 26px 0 10px; }
    .rb .rb-list { list-style: none; margin: 0 0 8px; padding: 0; border-top: 1px solid var(--line); }
    .rb .rb-list li { margin: 0; }
    .rb .rb-row { display: grid; grid-template-columns: 2.6em minmax(0, 1fr) 14px; align-items: center; column-gap: 8px; padding: 12px 6px 12px 0;
      border-bottom: 1px solid color-mix(in srgb, var(--line) 70%, transparent); text-decoration: none; color: var(--ink); border-radius: 6px; }
    .rb .rb-row:hover { background: color-mix(in srgb, var(--ink) 4%, transparent); }
    .rb .rb-row .rb-n { grid-column: 1; min-width: 0; font-size: 15px; letter-spacing: .04em; }
    .rb .rb-row .rb-tt { grid-column: 2; font-size: 18px; line-height: 1.3; }
    .rb .rb-row > .rb-tt:first-child { grid-column: 1 / 3; }
    .rb .rb-row .rb-tt .rb-h-en { font-size: 15.5px; margin-top: 2px; }
    .rb .rb-chev { grid-column: 3; color: var(--muted); opacity: .7; }
    .rb .rb-row:hover .rb-chev { color: var(--rubric); opacity: 1; }
    .rb .rb-row.here { background: color-mix(in srgb, var(--rubric) 7%, transparent); }
    .rb .rb-row.here .rb-tt { color: var(--rubric); }
    .rb .rb-g { margin: 30px 0 10px; }
    .rb .rb-g-k { margin: 0 0 2px; font-family: var(--caps); letter-spacing: .08em; font-size: 13.5px; color: var(--muted); }
    .rb h2.rb-g-t, .rb a.rb-g-t { display: block; margin: 0; font-family: inherit; font-weight: 500; letter-spacing: 0; font-size: 21px; line-height: 1.3; color: var(--rubric); text-decoration: none; }
    .rb a.rb-g-t { display: grid; grid-template-columns: minmax(0, 1fr) 14px; align-items: center; column-gap: 8px; padding: 4px 6px 4px 0; }
    .rb .rb-g-t .rb-h-en { font-size: 16px; margin-top: 1px; }
    .rb .rb-sources { max-width: 760px; margin: 40px 0 0; border-top: 1px solid var(--line); padding-top: 16px; color: var(--muted); font-size: 15.5px; }
    .rb .rb-sources h2 { font-size: 15px; margin: 0 0 8px; color: var(--muted); }
    .rb .rb-sources ul { padding-left: 1.1em; margin: 0; }
    /* a label in Latin or in English (k2): the Latin, but in English with the page in English */
    .rb .rb-k-en { display: none; } html.rbl-en .rb .rb-k-la { display: none; } html.rbl-en .rb .rb-k-en { display: inline; }

    /* ---- the bar over a chapter: back to the contents, and the language */
    .rb .rb-bar { display: none; }
    html.rbr.rbv-read .rb .rb-bar { display: flex; align-items: center; justify-content: space-between; gap: 12px 20px; flex-wrap: wrap; margin: 0 0 22px; }
    .rb .rb-back { display: inline-flex; align-items: center; gap: 8px; font-family: var(--caps); letter-spacing: .07em; font-size: 15px; color: var(--rubric);
      text-decoration: none; padding: 6px 0; white-space: nowrap; }
    .rb .rb-back:hover { text-decoration: underline; text-underline-offset: 3px; }

    /* ---- a chapter's own heading: where it stands in the book, its title, and what is in it */
    .rb .rb-chh { margin: 0 0 26px; padding: 0 0 18px; border-bottom: 1px solid var(--line); }
    .rb .rb-kick { display: flex; justify-content: space-between; align-items: baseline; gap: 14px; margin: 0 0 8px;
      font-family: var(--caps); letter-spacing: .07em; font-size: 14px; color: var(--muted); }
    .rb .rb-cnt { white-space: nowrap; }
    .rb h2.rb-cht { margin: 0; font-family: inherit; font-weight: 500; letter-spacing: 0; font-size: 31px; line-height: 1.18; color: var(--ink); }
    .rb h2.rb-cht .rb-n { display: block; min-width: 0; font-size: 17px; letter-spacing: .08em; margin: 0 0 2px; }
    .rb h2.rb-cht .rb-tt, .rb .rb-row .rb-tt { display: block; }
    .rb h2.rb-cht .rb-h-en { font-size: 19px; margin-top: 6px; line-height: 1.3; }
    html.rbl-en .rb h2.rb-cht .rb-h-en { font-size: inherit; margin: 0; }
    .rb .rb-in { margin: 16px 0 0; border: 1px solid var(--line); border-radius: 10px; background: var(--card, transparent); }
    .rb .rb-in > summary { list-style: none; display: flex; align-items: center; justify-content: space-between; gap: 10px; padding: 11px 14px; cursor: pointer;
      font-family: var(--caps); letter-spacing: .07em; font-size: 14.5px; color: var(--rubric); }
    .rb .rb-in > summary::-webkit-details-marker { display: none; }
    .rb .rb-in-n { color: var(--muted); display: inline-flex; align-items: center; gap: 8px; }
    .rb .rb-in-n::after { content: "›"; font-size: 19px; line-height: 1; transition: transform .15s; }
    .rb .rb-in[open] .rb-in-n::after { transform: rotate(90deg); }
    .rb .rb-in ol { list-style: none; margin: 0; padding: 4px 14px 10px; border-top: 1px solid var(--line); }
    .rb .rb-in li { margin: 0; }
    .rb .rb-in a { display: block; padding: 7px 0; text-decoration: none; color: var(--ink); line-height: 1.3; border-bottom: 1px solid color-mix(in srgb, var(--line) 55%, transparent); }
    .rb .rb-in li:last-child a { border-bottom: 0; }
    .rb .rb-in a:hover { color: var(--rubric); }
    .rb .rb-in .rb-n { min-width: 2.4em; font-size: 14px; }
    .rb .rb-in .rb-h-en { font-size: 15px; padding-left: 0; }
    .rb .rb-ch > .rb-sec:first-of-type > h3:first-child, .rb .rb-chh + .rb-sec > h3:first-child { margin-top: 0; }

    @media (max-width: 760px) {
      .rb h2.rb-cht { font-size: 26px; } .rb h2.rb-cht .rb-h-en { font-size: 17px; }
      .rb .rb-row { padding: 11px 2px 11px 0; grid-template-columns: 2.3em minmax(0, 1fr) 12px; }
      .rb .rb-row .rb-tt { font-size: 17px; } .rb .rb-row .rb-tt .rb-h-en { font-size: 15px; }
      .rb .rb-g-t, .rb a.rb-g-t { font-size: 19px; }
      html.rbr.rbv-read .rb .rb-bar { margin-bottom: 18px; }
      html.rbr.rbv-read .rb .rb-bar .pl-lang { order: 2; }
    }
    @media print { .rb .rb-bar, .rb .rb-in { display: none !important; } }

    /* ---- the lead under the title, and the book's particulars at the foot of the contents */
    .rb .rb-lead { margin: 4px 0 0; color: var(--muted); font-size: 17px; line-height: 1.45; }
    @media (max-width: 600px) { .rb .rb-pair p { text-align: left; hyphens: manual; } }   /* on phones, as the readings (style.css): justified text leaves gaps */
    .rb .rb-sources .rb-src { font-style: normal; font-size: 15.5px; margin: 0 0 12px; }
    .rb .rb-sources .ai-note { margin: 0 0 14px; }
    .rb .rb-sources h2 { font-family: var(--caps); letter-spacing: .07em; }

    /* ---- in English the titles are as large as the Latin ones they replace */
    html.rbl-en .rb .rb-row .rb-tt .rb-h-en, html.rbl-en .rb .rb-g-t .rb-h-en, html.rbl-en .rb .rb-in .rb-h-en { font-size: inherit; margin-top: 0; }
    /* the chapter's number is in the line over its title */
    .rb h2.rb-cht > .rb-n { display: none; }

    /* ---- one measure: the contents, and in one language the chapter's heading and foot, as wide as its text (style.css: p 680px) */
    .rb .rb-home > * { max-width: 680px; }
    html.rbl-la .rb .rb-bar, html.rbl-en .rb .rb-bar, html.rbl-la .rb .rb-chh, html.rbl-en .rb .rb-chh,
    html.rbl-la .rb .rb-pn, html.rbl-en .rb .rb-pn { max-width: 680px; }'''

TEMPLATE = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>@TITLE@</title>
<script>@REDIRECT@try{if(matchMedia('(prefers-color-scheme: dark)').matches)document.documentElement.setAttribute('data-theme','dark')}catch(e){}</script>
<script>try{var h=document.documentElement;if(sessionStorage.getItem('pt')&&localStorage.getItem('anim')!=='off')h.classList.add('pt-in');if(localStorage.getItem('anim')==='off')h.classList.add('no-anim');var z=localStorage.getItem('textSize');if(z)h.classList.add('ts-'+z)}catch(e){}</script>
<script>/* the page's language (js/pagelang.js has the same rule): the reader's pick here, while Settings > Language is as it was then; otherwise Settings > Language. And which view: the contents, or a chapter (js/rubrics.js) */try{var S={tap:'la',both:'both',en:'en'},s=localStorage.getItem('enMode')||'tap';if(!S[s])s='tap';var m=/^(la|both|en)@(tap|both|en)$/.exec(localStorage.getItem('rbLang')||'');document.documentElement.classList.add('rbl','rbl-'+(m&&m[2]===s?m[1]:S[s]))}catch(e){document.documentElement.classList.add('rbl','rbl-both')}document.documentElement.classList.add('rbr',/^#(?!contents$|sources$|caer$|top$)./.test(location.hash)?'rbv-read':'rbv-home')</script>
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
  <style>
    .rb main { max-width: 1040px; }
    .rb .rb-src { color: var(--muted); font-style: italic; max-width: 760px; }
    .rb .rb-n { display: inline-block; min-width: 2.2em; color: var(--rubric); font-family: var(--caps); }
    .rb :where(main) h2 { font-family: var(--caps); font-weight: 500; letter-spacing: .06em; font-size: 21px; color: var(--rubric); margin: 40px 0 12px; }
    .rb .rb-h-en { display: block; font-family: inherit; letter-spacing: 0; color: var(--muted); font-style: italic; font-size: 17px; }
    .rb h3.rb-h3 { font-family: var(--caps); font-weight: 500; letter-spacing: .05em; font-size: 19px; color: var(--rubric); margin: 30px 0 10px; }
    .rb .rb-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; margin: 0 0 14px; }
    .rb .rb-pair p { margin: 0; line-height: 1.5; text-align: justify; hyphens: auto; }
    .rb .rb-en { color: var(--muted); font-style: italic; }
    .rb .rb-inc { font-weight: 600; color: var(--ink); }
    .rb .rb-en .rb-inc { font-style: normal; }
    @media (max-width: 760px) { .rb .rb-pair { grid-template-columns: 1fr; gap: 4px; } .rb .rb-en { font-size: .92em; } }
    @media print { .rb .rb-pair { break-inside: avoid; } }
    /* the language switch (js/pagelang.js; shell.css .pl-lang): beside the title, and over each chapter */
    .rb .rb-hrow { display: flex; align-items: center; justify-content: space-between; gap: 12px 20px; flex-wrap: wrap; margin: 0 0 12px; }
    html.rbl-en .rb .rb-h-la, html:not(.rbl-en) .rb h1 .rb-t-en { display: none; }
    html.rbl-la .rb .rb-en, html.rbl-la .rb .rb-h-en { display: none; }
    html.rbl-en .rb .rb-la { display: none; }
    html.rbl-la .rb .rb-pair, html.rbl-en .rb .rb-pair { grid-template-columns: minmax(0, 760px); }
    html.rbl-en .rb .rb-en { color: var(--ink); font-style: normal; font-size: 1em; }
    html.rbl-en .rb .rb-h-en { display: inline; font: inherit; letter-spacing: inherit; color: inherit; }
    html.rbl-en .rb .rb-tt .rb-h-en, html.rbl-en .rb .rb-pn .rb-h-en { display: block; }
    .rb .rb-pair { row-gap: 2px; }
    @media (min-width: 761px) { html:not(.rbl-la):not(.rbl-en) .rb .rb-pair > .caer-cite { grid-column: 2; } }
    /* the room kept for a section not yet drawn (style.css: --cp, --cd), for the language shown */
    .rb .rb-sec { --cp: var(--cpb); --cd: var(--cdb); }
    html.rbl-la .rb .rb-sec { --cp: var(--cpl); --cd: var(--cdl); }
    html.rbl-en .rb .rb-sec { --cp: var(--cpe); --cd: var(--cde); }
    @media print { .rb .pl-lang { display: none; } }
    /* the contents, or one chapter (js/rubrics.js puts rbv-home or rbv-read on <html>; without it everything is shown) */
    html.rbr .rb .rb-ch { display: none; } html.rbr.rbv-read .rb .rb-ch.on { display: block; }
    html.rbr.rbv-read .rb .rb-home { display: none; }
    html.rbr .rb .rb-sec { content-visibility: visible; }
    .rb .rb-ch [id], .rb .rb-home [id] { scroll-margin-top: 70px; }
    /* at its foot: the chapters before and after it, as two cards, and the contents */
    .rb .rb-pn { display: none; }
    html.rbr .rb .rb-pn { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 48px 0 6px; padding-top: 22px; border-top: 1px solid var(--line); }
    .rb .rb-pn a.prev, .rb .rb-pn a.next { display: block; text-decoration: none; color: var(--ink); line-height: 1.3; padding: 14px 16px 15px;
      border: 1px solid var(--line); border-radius: 12px; background: var(--card, var(--paper)); box-shadow: var(--shadow, none); }
    .rb .rb-pn a.prev:hover, .rb .rb-pn a.next:hover { border-color: var(--rubric); }
    .rb .rb-pn .next { text-align: right; }
    .rb .rb-pn .rb-pn-k { display: block; font-family: var(--caps); letter-spacing: .08em; font-size: 13px; color: var(--rubric); margin-bottom: 5px; }
    .rb .rb-pn .rb-h-la { display: block; font-size: 17px; }
    .rb .rb-pn .rb-h-en { display: block; color: var(--muted); font-style: italic; font-size: 15px; margin-top: 2px; }
    html.rbl-en .rb .rb-pn .rb-h-en { color: var(--ink); font-style: normal; font-size: 17px; margin: 0; }
    .rb .rb-pn .rb-pn-c { grid-column: 1 / -1; justify-self: center; font-family: var(--caps); letter-spacing: .08em; font-size: 14px; color: var(--rubric);
      text-decoration: none; padding: 8px 14px; }
    @media (max-width: 560px) {
      html.rbr .rb .rb-pn { grid-template-columns: 1fr; }
      .rb .rb-pn .next { order: -1; text-align: left; }
      .rb .rb-pn .rb-pn-none { display: none; }
    }
    /* printed: the chapter that is open; from the contents, the Missal's whole book */
    @media print { html.rbr.rbv-home .rb .rb-ch:not([data-src]), html.rbr.rbv-home .rb .rb-home { display: block !important; } }
    .rb .rb-wait { color: var(--muted); font-size: 17px; min-height: 60vh; }
@CSS@
  </style>
</head>
<body class="rb shell pg-lib" data-book="@BOOK@" data-title-la="@TLA@" data-title-en="@TEN@" data-lang-label="@KEY@">
<header class="top hide-print">
  <div class="top-in">
    <a class="brand" href="./" aria-label="Dominican Rite, today's Mass"><svg width="26" height="26" viewBox="0 0 40 40" aria-hidden="true"><rect x="17" y="3" width="6" height="34" fill="currentColor"/><rect x="3" y="17" width="34" height="6" fill="currentColor"/><circle cx="20" cy="4" r="3.6" fill="currentColor"/><circle cx="20" cy="36" r="3.6" fill="currentColor"/><circle cx="4" cy="20" r="3.6" fill="currentColor"/><circle cx="36" cy="20" r="3.6" fill="currentColor"/></svg>
      <span class="t1">Dominican Rite</span></a>
    <nav class="nav" aria-label="Main"><a href="./">Mass</a><a href="office.html">Office</a><a href="holyweek.html">Holy Week</a><a href="rubrics.html" aria-current="page">Rubrics</a><a href="about.html">About</a></nav>
    <div class="top-tools"></div>
  </div>
</header>
<div class="content"><div class="inner">
  <main id="text" class="prose">
  @MAIN@
  </main>
</div></div>
<script src="js/ui.js"></script>
<script src="js/ask.js"></script>
  <script src="js/shell.js"></script>
<script src="js/pages.js"></script>
<script src="js/settings.js"></script>
<script src="js/pagelang.js"></script>
<script src="js/rubrics.js"></script>
</body>
</html>
'''
_NOTE = re.compile(r'\s*\[(?:No closing quotation mark is printed\.|The book does not close this quotation\.|[Tt]he book (?:opens|prints)[^\[\]]*|N\. 1338 of the book[^\[\]]*)\]')
def nobr(x):
    """no square brackets on the page (Joseph, 25 Dec 2026: "just keep the text not the brackets"); a remark on how the book prints a mark is not given at all"""
    if isinstance(x, dict): return {k: nobr(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return [nobr(v) for v in x]
    if not isinstance(x, str): return x
    return re.sub(r'(<(script|style)[\s\S]*?</\2>)|\[(?=[^\W\d_])([^\[\]<>{}"]{1,140})\](?![^<]*>)', lambda m: m[1] or m[3], _NOTE.sub('', x))
def main():
  for book in ('rub', 'caer'):
    p, N = page(book)
    # The frame (head, header, scripts) stays as it stands on the page today, where the site's other work has changed it since
    # (own fonts, start screens, page transitions, art): only what stands between <main> and </main> is written anew.
    f = os.path.join(ROOT, BOOK[book]['file'])
    if os.path.exists(f):
        o = open(f, encoding='utf8').read(); m0, m1 = '<main id="text" class="prose">', '</main>'
        assert o.count(m0) == o.count(m1) == p.count(m0) == p.count(m1) == 1, f
        p = o[:o.index(m0)] + p[p.index(m0):p.index(m1)] + o[o.index(m1):]
    open(f, 'w', encoding='utf8').write(nobr(p))
    print(BOOK[book]['file'], len(p), N, 'chapters')

  # the Missal's paragraphs in data/rubtext.js (the Mass page, the booklets); the Cæremoniale's by hundreds in data/caer/N.json
  # (n. 642 in 6.json), for the Office page, which opens one paragraph at a time (js/office.js openCaer)
  js = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
  open(os.path.join(ROOT, 'data', 'rubtext.js'), 'w', encoding='utf8').write(
    '/* The rubrics of the Missale O.P. (1939) in English, by paragraph (ids as in rubrics.html), as HTML with the prayers in bold; built by tools/rubrics/build_rubrics.py.\n'
    '   The Mass page loads this when a direction is opened. */\nwindow.RUBTEXT = ' + js(nobr({k: v for k, v in RUBTEXT.items() if not k.startswith('caer')})) + ';\n')
  d = os.path.join(ROOT, 'data', 'caer-ch'); os.makedirs(d, exist_ok=True)
  for k, v in CH.items(): open(os.path.join(d, k + '.json'), 'w', encoding='utf8').write(json.dumps(nobr(v), ensure_ascii=False))
  assert sorted(os.listdir(d)) == sorted(k + '.json' for k in CH), 'a chapter that is no more: ' + d
  H = {}
  for k, v in RUBTEXT.items():
    m = re.match(r'caer-(\d+)', k)
    if m: H.setdefault(int(m[1]) // 100, {})[k] = v
    else: assert not k.startswith('caer'), k
  os.makedirs(os.path.join(ROOT, 'data', 'caer'), exist_ok=True)
  for h, d in H.items(): open(os.path.join(ROOT, 'data', 'caer', '%d.json' % h), 'w', encoding='utf8').write(js(nobr(d)))

# tools/office/rubrics/brevrub_page.py imports this file for the page's frame (TEMPLATE, CSS) without writing these pages
if __name__ == '__main__':
    main()
