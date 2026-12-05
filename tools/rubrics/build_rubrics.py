"""Build rubrics.html (Rubricae generales Missarum, Missale O.P. 1939, Latin and English) from rubrics_data.py.
Usage: python3 tools/rubrics/build_rubrics.py"""
import html, os, re, sys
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
INC3_RE = re.compile('(?<![\\w>])(' + '|'.join(re.escape(x) for x in sorted(_inc3, key=len, reverse=True)) + ')(?![\\w<])')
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

# One chapter at a time (Joseph, 5 Dec 2026: "On an iPhone scrolling freezes, lands in the wrong spot and goes to blank pages").
# The whole page is about a million pixels tall on a phone, more than Safari will lay out and keep drawn smoothly. So the text is
# cut into its chapters (each part's opening, each article of the Cæremoniale, each general rubric: one heading h2 to the next),
# and only one is shown (js/rubrics.js): a link to any paragraph opens its chapter; at the foot of each are the chapters before
# and after it, and the contents. Without the script (and in print) every chapter is shown, as before.
_H2T = re.compile(r'<h2[^>]*>(?:<span class="rb-n">([^<]*)</span> ?)?<span class="rb-h-la">(.*?)</span><span class="rb-h-en">(.*?)</span></h2>', re.S)
def _first_id(x): return re.search(r' id="([^"]+)"', x).group(1)
chapters = []
for x in body:
    starts = x.startswith('<h2') or x.startswith('<section class="rb-sources"') or re.match(r'<section[^>]*><h2', x)
    # a part's opening that has no text of its own (its title, a note) goes with the chapter that follows it
    if (starts and not (chapters and not any(y.startswith('<section class="rb-sec"') for y in chapters[-1]))) or not chapters: chapters.append([x])
    else: chapters[-1].append(x)
def _title(ch):
    m = _H2T.search(ch[0])
    if not m: return ('Fontes', 'Sources')
    n = (m.group(1) + ' ') if m.group(1) else ''
    return (n + m.group(2), n + m.group(3))
def _pn(cls, ch, arrow):
    la, en = _title(ch)
    t = '<span class="rb-pn-k">%s</span><span class="rb-h-la">%s</span><span class="rb-h-en">%s</span>' % (arrow, la, en)
    return '<a class="%s" href="#%s">%s</a>' % (cls, _first_id(ch[0]), t)
_body = []
parts = ['caer' if (' id="caer' in ch[0] or 'id="sources"' in ch[0]) else 'rub' for ch in chapters]
for i, ch in enumerate(chapters):
    part = parts[i]
    # where the chapter stands in its book, over its title: the way back to the contents, the book, the chapter's number
    n_in = parts[:i + 1].count(part); n_of = parts.count(part) - (1 if part == 'caer' else 0)   # Sources: after the last
    book = 'Cæremoniale 1869' if part == 'caer' else 'Rubrics of the Missal'
    where = ('%s · %d of %d' % (book, n_in, n_of)) if 'id="sources"' not in ch[0] else book
    place = '<p class="rb-place hide-print"><a href="#contents">‹ Contents</a><span>%s</span></p>' % where
    nav = '<nav class="rb-pn hide-print" aria-label="Chapters">%s%s<a class="rb-pn-c" href="#contents">Contents</a></nav>' % (
        _pn('prev', chapters[i - 1], '‹ Previous') if i else '<span class="rb-pn-none"></span>',
        _pn('next', chapters[i + 1], 'Next ›') if i + 1 < len(chapters) else '<span class="rb-pn-none"></span>')
    _body.append('<div class="rb-ch%s" data-part="%s">%s%s%s</div>' % (' on' if i == 0 else '', part, place, '\n    '.join(ch), nav))
body = _body

# The body carries from the start the classes that js/shell.js (shell: the side menu on a computer, the tab bar on a phone) and
# js/pages.js (pg-lib: a page of the Library) give it: those scripts run only once the whole page has been read, and the page
# drawn before them moved when they came.
page = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>Dominican Rite — Rubrics of the Mass</title>
<script>try{if(matchMedia('(prefers-color-scheme: dark)').matches)document.documentElement.setAttribute('data-theme','dark')}catch(e){}</script>
<script>try{var h=document.documentElement;if(sessionStorage.getItem('pt')&&localStorage.getItem('anim')!=='off')h.classList.add('pt-in');if(localStorage.getItem('anim')==='off')h.classList.add('no-anim');var z=localStorage.getItem('textSize');if(z)h.classList.add('ts-'+z)}catch(e){}</script>
<script>/* the page's language (js/pagelang.js has the same rule): the reader's pick on this page, while Settings > Language is as it was then; otherwise Settings > Language */try{var S={tap:'la',both:'both',en:'en'},s=localStorage.getItem('enMode')||'tap';if(!S[s])s='tap';var m=/^(la|both|en)@(tap|both|en)$/.exec(localStorage.getItem('rbLang')||'');document.documentElement.classList.add('rbl','rbr','rbl-'+(m&&m[2]===s?m[1]:S[s]))}catch(e){document.documentElement.classList.add('rbl','rbr','rbl-both')}</script>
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
    .rb .rb-toc { columns: 2 320px; padding-left: 0; list-style: none; margin: 18px 0 30px; }
    .rb .rb-toc li { break-inside: avoid; margin: 0 0 6px; }
    .rb .rb-toc a { text-decoration: none; color: inherit; }
    .rb .rb-toc a:hover { color: var(--rubric); }
    .rb .rb-toc-en { display: block; color: var(--muted); font-style: italic; font-size: .9em; padding-left: 2.2em; }
    .rb .rb-n { display: inline-block; min-width: 2.2em; color: var(--rubric); font-family: var(--caps); }
    .rb h2 { font-family: var(--caps); font-weight: 500; letter-spacing: .06em; font-size: 21px; color: var(--rubric); margin: 40px 0 12px; }
    .rb .rb-h-en { display: block; font-family: inherit; letter-spacing: 0; color: var(--muted); font-style: italic; font-size: 17px; }
    .rb .rb-sec, .rb .rb-ph { scroll-margin-top: 70px; }
    .rb h2.rb-ph { font-size: 26px; margin: 56px 0 8px; border-top: 1px solid var(--line); padding-top: 22px; }
    .rb h3.rb-h3 { font-family: var(--caps); font-weight: 500; letter-spacing: .05em; font-size: 19px; color: var(--rubric); margin: 30px 0 10px; }
    .rb .rb-toc .rb-part { margin: 0 0 14px; } .rb .rb-toc .rb-part > a { font-family: var(--caps); color: var(--rubric); }
    .rb .rb-toc ol { list-style: none; padding-left: 1em; margin: 4px 0 0; }
    .rb .rb-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; margin: 0 0 14px; }
    .rb .rb-pair p { margin: 0; line-height: 1.5; text-align: justify; hyphens: auto; }
    .rb .rb-en { color: var(--muted); font-style: italic; }
    .rb .rb-inc { font-weight: 600; color: var(--ink); }
    .rb .rb-en .rb-inc { font-style: normal; }
    @media (max-width: 760px) { .rb .rb-pair { grid-template-columns: 1fr; gap: 4px; } .rb .rb-en { font-size: .92em; } }
    @media print { .rb .rb-toc { display: none; } .rb .rb-pair { break-inside: avoid; } }
    /* the language switch beside the title (js/pagelang.js; shell.css .pl-lang) */
    .rb .rb-hrow { display: flex; align-items: center; justify-content: space-between; gap: 12px 20px; flex-wrap: wrap; margin: 0 0 12px; }
    .rb .rb-hrow h1 { margin: 0; }
    html.rbl-en .rb .rb-h-la, html:not(.rbl-en) .rb h1 .rb-t-en { display: none; }
    html.rbl-la .rb .rb-en, html.rbl-la .rb .rb-h-en, html.rbl-la .rb .rb-toc-en { display: none; }
    html.rbl-en .rb .rb-la, html.rbl-en .rb .rb-toc-la { display: none; }
    html.rbl-la .rb .rb-pair, html.rbl-en .rb .rb-pair { grid-template-columns: minmax(0, 760px); }
    html.rbl-en .rb .rb-en { color: var(--ink); font-style: normal; font-size: 1em; }
    html.rbl-en .rb .rb-h-en { display: inline; font: inherit; letter-spacing: inherit; color: inherit; }
    html.rbl-en .rb .rb-toc-en { display: inline; padding: 0; color: inherit; font-style: normal; font-size: inherit; }
    .rb .rb-pair { row-gap: 2px; }
    @media (min-width: 761px) { html:not(.rbl-la):not(.rbl-en) .rb .rb-pair > .caer-cite { grid-column: 2; } }
    /* the room kept for a section not yet drawn (style.css: --cp, --cd), for the language shown */
    .rb .rb-sec { --cp: var(--cpb); --cd: var(--cdb); }
    html.rbl-la .rb .rb-sec { --cp: var(--cpl); --cd: var(--cdl); }
    html.rbl-en .rb .rb-sec { --cp: var(--cpe); --cd: var(--cde); }
    @media print { .rb .pl-lang { display: none; } }
    /* one chapter at a time (js/rubrics.js puts the class rbr on <html>; without it, every chapter is shown) */
    html.rbr .rb .rb-ch { display: none; } html.rbr .rb .rb-ch.on { display: block; }
    html.rbr .rb .rb-sec { content-visibility: visible; }
    .rb .rb-ch [id], .rb #contents { scroll-margin-top: 70px; } .rb .rb-ch { scroll-margin-top: 62px; }
    .rb .rb-pn, .rb .rb-place { display: none; }
    /* over each chapter: the way back to the contents, and the book and the chapter's number (as the chant library's crumbs) */
    html.rbr .rb .rb-place { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; margin: 0 0 -4px; padding-top: 6px;
      font-family: var(--caps); letter-spacing: .06em; font-size: 14px; color: var(--muted); }
    html.rbr .rb .rb-place a { color: var(--rubric); text-decoration: none; white-space: nowrap; }
    html.rbr .rb .rb-ch > h2.rb-ph:nth-child(2), html.rbr .rb .rb-ch > h2:nth-child(2), html.rbr .rb .rb-ch > .rb-sec:nth-child(2) > h2:first-child { margin-top: 14px; border-top: 0; padding-top: 0; }
    /* at its foot: the chapters before and after it, as two cards, and the contents */
    html.rbr .rb .rb-pn { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 44px 0 6px; padding-top: 20px; border-top: 1px solid var(--line); }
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
    /* the contents: the chapter being read */
    .rb .rb-toc a.here { position: relative; color: var(--rubric); }
    .rb .rb-toc a.here::before { content: ""; position: absolute; left: -10px; top: .15em; height: 1.1em; width: 3px; border-radius: 2px; background: var(--rubric); }
    @media print { html.rbr .rb .rb-ch { display: block; } }
%s
  </style>
</head>
<body class="rb shell pg-lib">
<header class="top hide-print">
  <div class="top-in">
    <a class="brand" href="./" aria-label="Dominican Rite, today's Mass"><svg width="26" height="26" viewBox="0 0 40 40" aria-hidden="true"><rect x="17" y="3" width="6" height="34" fill="currentColor"/><rect x="3" y="17" width="34" height="6" fill="currentColor"/><circle cx="20" cy="4" r="3.6" fill="currentColor"/><circle cx="20" cy="36" r="3.6" fill="currentColor"/><circle cx="4" cy="20" r="3.6" fill="currentColor"/><circle cx="36" cy="20" r="3.6" fill="currentColor"/></svg>
      <span class="t1">Dominican Rite</span></a>
    <nav class="nav" aria-label="Main"><a href="./">Mass</a><a href="office.html">Office</a><a href="holyweek.html">Holy Week</a><a href="rubrics.html" aria-current="page">Rubrics</a><a href="about.html">About</a></nav>
    <div class="top-tools"></div>
  </div>
</header>
<div class="content"><div class="inner">
  <main class="prose">
    <h1><span class="rb-h-la">Rubricae Missalis</span><span class="rb-t-en">Rubrics of the Missal</span></h1>
    <p class="rb-src">All the rubrics of the <i>Missale juxta ritum Sacri Ordinis Praedicatorum</i> (Rome, 1939), in the order of the Missal:
      the defects in celebrating Mass, the preparation, the rite of Low Mass, the ceremonial of the ministers at the solemn and conventual
      Mass, Holy Communion, the general rubrics and the colours,
      with an English translation; and the parts of the <i>Cæremoniale</i> of the Order (1869) that concern the Mass.</p>
    <p class="ai-note"><b>The English is an AI translation</b> (made with Claude) and has not yet been checked by a human translator. The Latin is the text of the Missal; where the two differ, follow the Latin. The Latin follows the Missal as printed, including the changes made to it up to
      1939; the later supplements and the reforms of 1955 and after are not included.</p>
    <details class="lib-toc hide-print" id="contents"><summary>Contents</summary><ol class="rb-toc">%s</ol></details>
    <script>/* on a computer the contents are open from the first paint (js/pages.js opens them too, but only once the whole page has been read, and then everything under them jumped down) */try{if(matchMedia('(min-width: 1000px)').matches)document.currentScript.previousElementSibling.open=true}catch(e){}</script>
    %s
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
''' % (caer.CSS, ''.join(toc), '\n    '.join(body))
open(os.path.join(ROOT, 'rubrics.html'), 'w', encoding='utf8').write(page)
import json
open(os.path.join(ROOT, 'data', 'rubtext.js'), 'w', encoding='utf8').write(
    '/* The rubrics of the Missale O.P. (1939) in English, by paragraph (ids as in rubrics.html), as HTML with the prayers in bold; built by tools/rubrics/build_rubrics.py.\n'
    '   The Mass page loads this when a direction is opened. */\nwindow.RUBTEXT = ' + json.dumps(RUBTEXT, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('rubrics.html', len(page))
