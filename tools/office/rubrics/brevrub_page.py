#!/usr/bin/env python3
"""breviary-rubrics.html: the Rubricæ generales of the two Dominican Breviaries, laid out like the Rubrics of the Missal
(rubrics.html) and the Cæremoniale (caeremoniale.html): the contents, then one section at a time under a bar with
"All chapters" and the Latin / Latin+English / English switch (js/rubrics.js, js/pagelang.js).

  1909: Breviarium juxta ritum S. Ordinis Prædicatorum (Cormier, 1909), vol. 1, pp. xxxviiij-lxv (pdf 42-71)
  1924: Breviarium juxta ritum S. Ordinis Prædicatorum (Theissling, Rome 1924), pp. [17]-[54] (pdf 37-74): the 1954 Office

Sources, in this order:
  tools/office/rubrics/text/<ed>-<§>.txt  a section read on the page images, with its English (format below). It replaces the
                                          machine reading of that section in data/brevrub.json, marked "checked": "image".
  data/brevrub.json                       everything else: the machine reading (tools/office/rubrics/brevrub.py), shown as
                                          "machine reading, not yet checked against the book".

Text file format (one file per section, e.g. text/1909-X.txt; a line "@machine" marks a file whose Latin is still the
machine reading, with English drafted on it: nothing in it is marked checked until that line is taken out):
  # ...                                  comment
  ## X | <Latin title as printed> | <English title>
  [2 | xlj | 45]                          a paragraph: the book's number (- when it has none) | printed page | pdf page;
                                          the next line is the Latin, the line after it the English
  ! <note>                                (optional, after the English) a misprint corrected or kept, with the page that shows it
  {xlij} inside the Latin                 where a new page of the book begins
Ids (stable): section #1909-X, paragraph #1909-X-2; a paragraph printed without a number #1909-X-0 (before the first
number) or #1909-X-2b, -2c (after n. 2).

python3 tools/office/rubrics/brevrub_page.py   ->  breviary-rubrics.html, data/brevrub.json (the checked sections merged in)
The page's frame (head, header, scripts, styles) is taken from rubrics.html, so it stays the same as the site's other pages.
"""
import glob, html, json, os, re, sys

H = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(H, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'rubrics'))
import build_rubrics as BR          # only its helpers; it writes nothing when imported
E = html.escape
TEXT = os.path.join(H, 'text')
JSON = os.path.join(REPO, 'data', 'brevrub.json')
OUT = os.path.join(REPO, 'breviary-rubrics.html')

ED = {
    '1909': dict(short='1909 Office', book='Breviarium O.P. 1909, vol. 1', pdf0=None,
                 la='Rubricæ generales Breviarii (1909)', en='General rubrics of the Breviary (1909)',
                 word='The general rubrics of the <i>Breviarium juxta ritum S. Ordinis Prædicatorum</i> published by order of the Master of the Order, Fr Hyacinthe-Marie Cormier (Rome, 1909), vol. 1, pp. xxxviiij–lxv: the rubrics of this site’s 1909 Office.'),
    '1924': dict(short='1954 Office', book='Breviarium O.P. 1924', pdf0=None,
                 la='Rubricæ generales Breviarii (1924)', en='General rubrics of the Breviary (1924)',
                 word='The general rubrics of the <i>Breviarium juxta ritum S. Ordinis Prædicatorum</i> published by order of the Master of the Order, Fr Ludwig Theissling (Rome, 1924), pp. [17]–[54]: the rubrics of this site’s 1954 Office.'),
}

# ---- prayers and chants named in the rubrics: bold in both columns, whatever the accents and in capitals too
INC = ['Te Deum laudamus', 'Te Deum', 'Gloria Patri', 'Sicut erat', 'Pater noster', 'Ave Maria', 'Credo in Deum', 'Credo',
       'Benedicamus Domino', 'Deo gratias', 'Deus in adjutorium meum intende', 'Deus in adjutorium', 'Domine labia mea aperies',
       'Domine labia mea', 'Venite exsultemus', 'Venite', 'Invitatorium', 'Magnificat', 'Benedictus Dominus Deus Israel',
       'Benedictus', 'Nunc dimittis', 'Pretiosa', 'Dominus vobiscum', 'Et cum spiritu tuo', 'Oremus', 'Fidelium animæ',
       'Alleluia', 'Allelúja', 'Laus tibi Domine, Rex æternæ gloriæ', 'Laus tibi Domine', 'Flectamus genua', 'Kyrie eleison',
       'Christe eleison', 'Miserere mei Deus', 'Miserere', 'Confiteor', 'Misereatur', 'Jube domne benedicere', 'Tu autem Domine',
       'Benedicite', 'Laudate Dominum de cœlis', 'Dominus regnavit', 'Jubilate Deo', 'Deus Deus meus', 'Quicumque vult',
       'Quicumque', 'Salve Regina', 'Regina cœli', 'Ave Regina cœlorum', 'Alma Redemptoris', 'Converte nos', 'Jam lucis orto sidere',
       'Domine exaudi orationem meam', 'Per Dominum nostrum', 'Requiescant in pace', 'Requiem æternam', 'Dirigatur Domine',
       'Ad te levavi', 'Vigiliæ mortuorum', 'Placebo', 'Dirige', 'Te lucis ante terminum', 'Veni Creator Spiritus', 'Sacris solemniis',
       'Absolve quæsumus', 'Fac nos', 'Suffragium', 'Preces', 'Symbolum']
_FOLD = {'a': 'aáàâ', 'e': 'eéèê', 'i': 'iíìî', 'o': 'oóòô', 'u': 'uúùû', 'y': 'yý',
         'A': 'AÁÀ', 'E': 'EÉÈ', 'I': 'IÍÌ', 'O': 'OÓÒ', 'U': 'UÚÙ'}
def _pat(w):
    out = []
    for ch in w:
        if ch in _FOLD: out.append('[' + _FOLD[ch] + ']')
        elif ch == 'æ': out.append('(?:æ|ǽ|ae|œ)')
        elif ch == 'Æ': out.append('(?:Æ|Ǽ|AE|Œ)')
        elif ch == 'œ': out.append('(?:œ|oe|æ)')   # the books spell cœlis and cælis
        elif ch == 'Œ': out.append('(?:Œ|OE|Æ)')
        elif ch == 'j': out.append('[ji]')
        elif ch == 'J': out.append('[JI]')
        elif ch == ' ': out.append(r',?\s+')
        elif ch == ',': out.append(',?')
        else: out.append(re.escape(ch))
    return ''.join(out)
_all = sorted(set(INC) | {x.upper() for x in INC}, key=len, reverse=True)
INC_RE = re.compile(r'(?<![\w>])(' + '|'.join(_pat(x) for x in _all) + r')(?![\w<])')
def mark(t):   # incipits in bold; *Alleluia*: a word the book sets in italics (1924)
    return re.sub(r'\*([^*]+)\*', r'<i>\1</i>', INC_RE.sub(r'<b class="rb-inc">\1</b>', E(t)))

# ---- the sources
def load_text(path):
    """-> (id, la, en, [para]) from a text file; para = dict(n, la, en, page, pdf, note)"""
    sid = la = en = None; paras = []; machine = False
    lines = open(path, encoding='utf-8').read().split('\n')
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.strip() == '@machine':   # the Latin is still the machine reading, not yet read on the page images: English drafted on it
            machine = True
        elif l.startswith('## '):
            sid, la, en = [x.strip() for x in l[3:].split('|')]
        elif l.startswith('['):
            n, page, pdf = [x.strip() for x in l.strip('[] ').split('|')]
            pla, pen = lines[i + 1].strip(), lines[i + 2].strip()
            assert pla and pen, (path, n)
            p = dict(n='' if n == '-' else n, la=pla, en=pen, page=page)
            if pdf.isdigit(): p['pdf'] = int(pdf)
            if not machine: p['checked'] = 'image'
            paras.append(p); i += 2
        elif l.startswith('! '):
            paras[-1]['note'] = l[2:].strip()
        i += 1
    return sid, la, en, paras, machine

def merged():
    d = json.load(open(JSON, encoding='utf-8'))
    for f in sorted(glob.glob(os.path.join(TEXT, '*.txt'))):
        ed, sec = re.match(r'(\d{4})-([IVXL]+|MOD)\.txt$', os.path.basename(f)).groups()
        sid, la, en, paras, machine = load_text(f)
        assert sid == sec, f
        secs = d[ed]['sections']
        new = {'id': sec, 'title': la, 'title_en': en, 'paras': paras}
        if not machine: new['checked'] = 'image'
        k = next((i for i, s in enumerate(secs) if s['id'] == sec), None)
        if k is None:   # a section the machine reading ran into another one (1909 § XXV into § XXIV), or the closing Modus: put it in the book's order
            k = next((i for i, s in enumerate(secs) if RANK(s['id']) > RANK(sec)), len(secs))
            secs.insert(k, new)
        else:
            secs[k] = new
    d['_note'] = ('Sections marked "checked": "image" were read on the page images and carry a full English translation '
                  '(tools/office/rubrics/text/*.txt); the rest is the machine reading of the Breviaries (laptop, dots.mocr), not yet '
                  'checked against the books, with AI English where there is any. Built by tools/office/rubrics/brevrub_page.py.')
    return d

ROM = dict(I=1, V=5, X=10, L=50)
def RANK(sid):
    if sid == 'MOD': return 999
    n = 0
    for a, b in zip(sid, sid[1:] + ' '):
        n += -ROM[a] if b != ' ' and ROM[b] > ROM[a] else ROM[a]
    return n

def SEC(s):   # the section's label as printed: "§ X"; the closing Modus terminandi Orationes has none
    return '' if s['id'] == 'MOD' else '§ ' + s['id']

def ids(ed, sec):
    """the paragraphs' ids: #1909-X-2; one with no number #1909-X-0 (before the first) or #1909-X-2b, -2c (after n. 2)"""
    out, last, extra = [], '0', 0
    for p in sec['paras']:
        if p.get('n'):
            last, extra = p['n'], 0; out.append('%s-%s-%s' % (ed, sec['id'], last))
        else:   # the book prints no "1." on a section's first paragraph (it opens with a large initial), but cites it as n. 1: so #1909-X-1; then 1b, 1c ...; after n. 2: 2b, 2c ...
            extra += 1
            if last == '0' and not any(q.get('n') == '1' for q in sec['paras']):
                last, extra = '1', 0      # the first unnumbered paragraph is n. 1 itself
            elif last == '0':             # an opening line before a printed n. 1 (1924 § XXV): #1924-XXV-0
                out.append('%s-%s-0' % (ed, sec['id'])); extra = 0; continue
            suf = chr(ord('a') + extra) if extra else ''      # 1, 1b, 1c; 2b, 2c
            out.append('%s-%s-%s%s' % (ed, sec['id'], last, suf))
    # the machine reading repeats a number here and there (a section run into the next): those get -r2, -r3 until checked
    seen = {}
    for i, x in enumerate(out):
        seen[x] = seen.get(x, 0) + 1
        if seen[x] > 1: out[i] = '%s-r%d' % (x, seen[x])
    return out

def pages(sec):
    pg = [p['page'] for p in sec['paras'] if p.get('page')]
    pg += [x for p in sec['paras'] for x in re.findall(r'\{([^}]+)\}', p['la'])]
    if not pg: return ''
    a, b = pg[0], pg[-1]
    return ('p. ' + a) if a == b else ('pp. %s–%s' % (a, b))

# ---- the page
def xref(h, ed):
    # the rubrics' own cross-references ("infra § XXIV. num. 16.", "§ III. n. 5") open that paragraph; the § keeps its number on the same line
    def f(m):
        sec, n = m.group(1), m.group(2)
        return '<a class="br-x" href="#%s-%s%s">%s</a>' % (ed, sec, ('-' + n) if n else '', m.group(0).replace(' ', '\u00a0', 1))
    return re.sub(r'§ ?([IVXL]+)\b(?:\.?,? ?(?:num|n)\. ?(\d+))?', f, h)

def la_html(t):
    t = t.replace(' :', '\u00a0:')   # the book sets a space before a colon: keep the colon on its word's line
    t = re.sub(r'(\w+)-\{([^}]+)\}(\w+[.,;:)]*)', r'\1\3 {\2}', t)
    # a page break: [p. lxj]; the 1924 Breviary numbers these pages in brackets, [18]: p. [18]
    pg = lambda m: ' <span class="caer-pg">%s</span> ' % (('p.\u202f' + m.group(1)) if m.group(1).startswith('[') else '[p.\u202f%s]' % m.group(1))   # a narrow no-break space: a justified line doesn't stretch it
    return re.sub(r'\s*\{([^}]+)\}\s*', pg, mark(t)).strip()

def lst(h):
    # a printed list (1924 § XXVIII): "lead ¦ ^Heading^ ¦ item ¦ item"; the heading in small capitals, each item on its own line
    if '¦' not in h: return h
    out = []
    for i, x in enumerate(h.split('¦')):
        x = x.strip()
        if x.startswith('^') and x.endswith('^'): out.append('<span class="br-lh">%s</span>' % x[1:-1])
        elif i == 0: out.append(x)
        elif x: out.append('<span class="br-li">%s</span>' % x)
    return ''.join(out)

def table_html(t):
    # the machine reading's table (1924 § XLII): its cells only, no attributes
    t = re.sub(r'<(/?)(table|tbody|thead|tr|td|th)\b[^>]*>', r'<\1\2>', t)
    return '<div class="br-table">' + re.sub(r'<(?!/?(?:table|tbody|thead|tr|td|th)>)[^>]*>', '', t) + '</div>'

def pair(ed, sec, p, pid):
    num = p.get('n')
    # "2b": an unnumbered paragraph after n. 2, given its own id; the book prints no number on it, so none is shown
    if num and not num.isdigit(): num = ''
    cn = num or (re.sub(r'^.*-(\d+)$', r'\1', pid) if re.search(r'-\d+$', pid) else '')
    if cn == '0': cn = ''          # an opening line before n. 1 (#1924-XXV-0) is cited by its section alone
    cite = ('Rubr. gen. %s, %s%s, p. %s' % (ed, SEC(sec), (' n. ' + cn) if cn else '', p.get('page') or '?') if sec['id'] != 'MOD'
            else 'Breviarium %s, Modus terminandi Orationes, p. %s' % (ed, p.get('page') or '?'))
    if p.get('table'):
        return ('<div class="rb-pair br-wide" id="%s"><div class="rb-la" lang="la">%s</div><p class="rb-en" lang="en"><span class="br-prep">The table as machine-read; English in preparation.</span>'
                '<span class="caer-cite"><a href="#%s">%s</a></span></p></div>' % (pid, table_html(p['la']), pid, E(cite)))
    la = ('<span class="rb-pn-n">%s.</span> ' % E(num) if num else '') + la_html(p['la'])
    if p.get('en'):
        en = ('<span class="rb-pn-n">%s.</span> ' % E(num) if num else '') + mark(re.sub(r'\{[^}]+\}', '', p['en']))
        if p.get('en_src') == 'ai' and not p.get('checked'): en += ' <span class="br-ai">(AI)</span>'
    else:
        en = '<span class="br-prep">English in preparation.</span>'
    if '¦' in la and la.count('¦') == en.count('¦'):
        # a printed list (1924 § XXVIII): each line beside its English in a row of its own, so the two columns stay level
        note = ('<span class="br-note">%s</span>' % E(p['note'])) if p.get('note') else ''
        L, R = la.split('¦'), en.split('¦'); rows = []
        for i, (a, b) in enumerate(zip(L, R)):
            a, b = a.strip(), b.strip()
            cls = 'br-lh' if a.startswith('^') else ('' if i == 0 else 'br-li')
            a, b = xref(a.strip('^'), ed), xref(b.strip('^'), ed)
            if cls: a, b = '<span class="%s">%s</span>' % (cls, a), '<span class="%s">%s</span>' % (cls, b)
            if i == len(L) - 1: b += note + '<span class="caer-cite"><a href="#%s">%s</a></span>' % (pid, E(cite))
            rows.append('<div class="rb-pair br-lrow"><p class="rb-la" lang="la">%s</p><p class="rb-en" lang="en">%s</p></div>' % (a, b))
        return '<div class="br-list" id="%s">%s</div>' % (pid, ''.join(rows))
    la, en = xref(lst(la), ed), xref(lst(en), ed)
    if sec['id'] == 'MOD':   # here the book sets the conclusions in plain type, and parts of them would match the bold incipits: none bold
        la, en = [re.sub(r'<b class="rb-inc">(.*?)</b>', r'\1', x) for x in (la, en)]
    note = ('<span class="br-note">%s</span>' % E(p['note'])) if p.get('note') else ''
    return ('<div class="rb-pair" id="%s"><p class="rb-la" lang="la">%s</p><p class="rb-en" lang="en">%s%s<span class="caer-cite"><a href="#%s">%s</a></span></p></div>'
            % (pid, la, en, note, pid, E(cite)))

def chapter(ed, secs, i, other_first):
    sec = secs[i]; N = len(secs); cid = '%s-%s' % (ed, sec['id'])
    chk = sec.get('checked') == 'image'
    tla = sec.get('title') or ''; ten = sec.get('title_en') or ''
    title = ('<span class="rb-n">%s</span><span class="rb-tt"><span class="rb-h-la">%s</span><span class="rb-h-en">%s</span></span>'
             % (SEC(sec), E(tla), E(ten) if ten else '<span class="br-prep">English in preparation</span>'))
    src = '%s, %s' % (ED[ed]['book'], pages(sec))
    state = ('' if chk else ' · <span class="br-mr">machine reading, not yet checked against the book</span>')
    head = ('<header class="rb-chh"><p class="rb-kick"><span class="rb-kick-t">%s</span><span class="rb-cnt">%d of %d</span></p>'
            '<h2 class="rb-cht" id="%s">%s</h2><p class="br-srcl">%s%s</p></header>'
            % (BR.k2('Rubricæ generales %s · %s' % (ed, SEC(sec) or 'Modus terminandi'), 'General rubrics, %s · %s' % (ED[ed]['short'], SEC(sec) or 'Ending the Prayers')), i + 1, N, cid, title, E(src), state))
    pids = ids(ed, sec)
    body = '<section class="rb-sec">' + ''.join(pair(ed, sec, p, pid) for p, pid in zip(sec['paras'], pids)) + '</section>'
    body = BR.with_size(body)
    def pn(cls, s, arrow):
        return ('<a class="%s" href="#%s-%s"><span class="rb-pn-k">%s</span><span class="rb-h-la">%s %s</span><span class="rb-h-en%s">%s %s</span></a>'
                % (cls, ed, s['id'], arrow, SEC(s), E(s.get('title') or ''), '' if s.get('title_en') else ' rb-h-same', SEC(s), E(s.get('title_en') or s.get('title') or '')))
    prev = pn('prev', secs[i - 1], '‹ Previous') if i else '<span class="rb-pn-none"></span>'
    nxt = pn('next', secs[i + 1], 'Next ›') if i + 1 < N else '<span class="rb-pn-none"></span>'
    nav = '<nav class="rb-pn hide-print" aria-label="Sections">%s%s<a class="rb-pn-c" href="#contents">All chapters</a></nav>' % (prev, nxt)
    return '<article class="rb-ch" data-first="%s" data-ed="%s">%s\n    %s%s</article>' % (cid, ed, head, body, nav), pids

def row(ed, s):
    t = E(s.get('title_en') or '')
    return ('<li><a class="rb-row" href="#%s-%s"><span class="rb-n">%s</span><span class="rb-tt"><span class="rb-h-la">%s</span><span class="rb-h-en">%s</span></span>%s</a></li>'
            % (ed, s['id'], SEC(s)[2:], E(s.get('title') or ''), t or '<span class="br-prep">English in preparation</span>', BR.CHEV))

CSS = '''
    /* the Breviary's rubrics (tools/office/rubrics/brevrub_page.py): the choice of Breviary, the sections' numbers */
    .rb .br-ed { display: flex; gap: 0; margin: 22px 0 6px; border: 1px solid var(--line); border-radius: 12px; overflow: hidden; max-width: 520px; }
    .rb .br-ed button { flex: 1 1 0; font: inherit; font-size: 17px; line-height: 1.2; padding: 11px 10px; border: 0; background: transparent; color: var(--ink); cursor: pointer; }
    .rb .br-ed button + button { border-left: 1px solid var(--line); }
    .rb .br-ed button small { display: block; font-size: 13px; color: var(--muted); margin-top: 2px; }
    .rb .br-ed button[aria-pressed="true"] { background: var(--rubric); color: #fff; }
    .rb .br-ed button[aria-pressed="true"] small { color: rgba(255,255,255,.85); }
    @media (max-width: 600px) { .rb .rb-pair p { text-align: left; hyphens: manual; } }   /* as the readings (style.css): justified text leaves gaps on phones */
    html:not(.rbl-en) .rb .rb-pn .rb-h-same { display: none; }
    html[data-bred="1909"] .rb .br-edl[data-ed="1924"], html[data-bred="1924"] .rb .br-edl[data-ed="1909"] { display: none; }
    .rb .br-edl .rb-src { margin: 14px 0 4px; }
    .rb .br-edl .rb-row { grid-template-columns: 3.4em minmax(0, 1fr) 14px; }
    .rb .br-edl .rb-row .rb-n { min-width: 0; font-size: 15px; letter-spacing: .02em; }
    .rb .rb-cht .rb-n { min-width: 0; margin-right: .45em; }
    .rb .br-srcl { margin: 6px 0 0; color: var(--muted); font-size: 15px; }
    .rb .br-mr { color: var(--rubric); }
    .rb .br-prep { color: var(--muted); font-style: italic; }
    .rb .br-ai { font-size: .8em; color: var(--muted); font-style: normal; }
    .rb .br-note { display: block; margin-top: 4px; font-size: .82em; font-style: normal; color: var(--rubric); }
    .rb a.br-x { color: inherit; text-decoration: underline; text-decoration-style: dotted; text-underline-offset: 2px; }
    .rb .br-lh { display: block; margin: .2em 0 .35em; font-variant: small-caps; letter-spacing: .03em; font-style: normal; }
    .rb .rb-en .br-lh { color: var(--muted); }
    .rb .br-li { display: block; padding-left: 1.1em; text-indent: -1.1em; text-align: left; }
    .rb .br-list { margin: 0 0 14px; }
    .rb .br-list .rb-pair { margin: 0 0 3px; }
    .rb .br-list .rb-pair p { text-align: left; }
    .rb .br-list .br-lh { margin: .7em 0 .25em; }
    @media (max-width: 760px) { .rb .br-list .rb-pair { gap: 0; margin-bottom: 7px; } .rb .br-list .br-lh { margin: .6em 0 0; } }
    .rb .rb-pn-n { font-family: var(--caps); color: var(--rubric); font-style: normal; }
    .rb .br-wide { grid-template-columns: 1fr; }
    .rb .br-table { overflow-x: auto; -webkit-overflow-scrolling: touch; }
    .rb .br-table table { border-collapse: collapse; font-size: 14px; }
    .rb .br-table td { border: 1px solid var(--line); padding: 2px 5px; text-align: center; }
    .rb .br-table td:first-child { text-align: left; white-space: nowrap; }'''

HEADJS = r"""<script>/* which Breviary's rubrics: the link's own, the reader's last pick, or the Office's rite (Settings) */try{var m=/^#(1909|1924)-/.exec(location.hash),e=m?m[1]:localStorage.getItem('brevRubEd')||(localStorage.getItem('officeRite')==='1909'?'1909':'1924');document.documentElement.setAttribute('data-bred',e==='1909'?'1909':'1924')}catch(x){document.documentElement.setAttribute('data-bred','1924')}</script>
"""
PREJS = r"""<script>/* a link to a paragraph not yet set apart in this reading (e.g. from the Office's notes) opens its section instead; runs before js/rubrics.js reads the address */
(function(){function fix(){var h=location.hash.slice(1);try{h=decodeURIComponent(h)}catch(x){}if(!/^(1909|1924)-/.test(h))return;var t=h;while(t.lastIndexOf('-')>4&&!document.getElementById(t))t=t.replace(/-[^-]*$/,'');if(t!==h&&document.getElementById(t))history.replaceState(history.state,'','#'+t)}fix();window.addEventListener('hashchange',fix);})();
</script>
"""

ENDJS = '''<script>/* the choice of Breviary at the top of the contents (tools/office/rubrics/brevrub_page.py) */
(function(){var H=document.documentElement,bs=document.querySelectorAll('.br-ed button');
function set(e,keep){H.setAttribute('data-bred',e);for(var i=0;i<bs.length;i++)bs[i].setAttribute('aria-pressed',bs[i].getAttribute('data-ed')===e?'true':'false');if(keep)try{localStorage.setItem('brevRubEd',e)}catch(x){}}
for(var i=0;i<bs.length;i++)bs[i].addEventListener('click',function(){set(this.getAttribute('data-ed'),true)});
function fromHash(){var m=/^#(1909|1924)-/.exec(location.hash);if(m)set(m[1],false)}
window.addEventListener('hashchange',fromHash);set(H.getAttribute('data-bred')||'1924',false);})();
</script>
'''

def page(d):
    frame = open(os.path.join(REPO, 'rubrics.html'), encoding='utf-8').read()
    m = re.search(r'^(.*?<style>)(.*?)(\s*</style>\s*</head>\s*)<body[^>]*>(.*?<main class="prose">)(.*)(\s*</main>.*?)(<script src="js/rubrics.js"></script>)(.*)$', frame, re.S)
    head, css, endhead, top, _, foot, rjs, tail = m.groups()
    head = head.replace('<title>Dominican Rite — Rubrics of the Missal</title>', '<title>Dominican Rite — Rubrics of the Breviary</title>')
    head = head.replace('<script>/* the page\'s language', HEADJS + '<script>/* the page\'s language', 1)
    assert HEADJS in head
    body = ('<body class="rb shell pg-lib" data-book="brev" data-title-la="Dominican Rite — Rubricæ Breviarii" '
            'data-title-en="Dominican Rite — Rubrics of the Breviary" data-lang-label="Language of the Rubrics">')
    lists, chapters, n_par = [], [], 0
    for ed in ('1909', '1924'):
        secs = d[ed]['sections']
        chk = sum(1 for s in secs if s.get('checked') == 'image')
        nsec = sum(1 for s in secs if s['id'] != 'MOD')
        state = (('All %d sections read on the page images%s.' % (nsec, ', with the closing Modus terminandi Orationes' if nsec < len(secs) else ''))
                 if chk == len(secs) else (
            '%d of %d sections read on the page images so far; the rest is a machine reading, not yet checked against the book.' % (chk, len(secs))))
        lists.append('<div class="br-edl" data-ed="%s"><p class="rb-src">%s %s</p><ol class="rb-list">%s</ol></div>'
                     % (ed, ED[ed]['word'], state, ''.join(row(ed, s) for s in secs)))
        for i in range(len(secs)):
            a, pids = chapter(ed, secs, i, None); chapters.append(a); n_par += len(pids)
    seg = ('<div class="br-ed" role="group" aria-label="Which Breviary">'
           '<button type="button" data-ed="1909" aria-pressed="false">1909 Office<small>Breviary of 1909</small></button>'
           '<button type="button" data-ed="1924" aria-pressed="false">1954 Office<small>Breviary of 1924</small></button></div>')
    home = ('''<section class="rb-home" id="contents">
    <h1 id="top"><span class="rb-h-la">Rubricæ Breviarii</span><span class="rb-t-en">Rubrics of the Breviary</span></h1>
    <p class="rb-lead">The general rubrics of the two Dominican Breviaries this site follows, in Latin with an English translation made with AI.</p>
    %s
    <nav class="rb-contents" aria-label="Contents">%s</nav>
    <section class="rb-sources" id="sources"><h2>About these rubrics</h2>
    <p class="ai-note"><b>The English is an AI translation</b> (made with Claude) and has not yet been checked by a human translator. Where the two differ, follow the Latin. The Latin follows the page as printed; a misprint corrected is noted under its paragraph, with the page that shows the right form.</p>
    <ul><li><i>Breviarium juxta ritum S. Ordinis Prædicatorum</i> (Rome, 1909; Cormier), vol. 1, pp. xxxviiij–lxv: <i>Rubricæ generales</i>, cited as Rubr. gen. 1909, § X n. 2.</li>
    <li><i>Breviarium juxta ritum S. Ordinis Prædicatorum</i> (Rome, 1924; Theissling), pp. [17]–[54]: <i>Rubricæ generales</i>, cited as Rubr. gen. 1924, § X n. 2.</li>
    <li>The <a href="rubrics.html">Rubrics of the Missal</a> and the <a href="caeremoniale.html"><i>Cæremoniale</i> of 1869</a> have pages of their own.</li></ul></section>
  </section>''' % (seg, '\n'.join(lists)))
    bar = ('\n  <div class="rb-bar hide-print"><a class="rb-back" href="#contents"><svg width="9" height="15" viewBox="0 0 9 15" aria-hidden="true">'
           '<path d="M7.5 1.5 1.5 7.5 7.5 13.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>All chapters</a></div>\n  ')
    main = home + bar + '\n  '.join(chapters)
    return head + css + CSS + endhead + body + top + '\n  ' + main + foot + PREJS + rjs + '\n' + ENDJS + tail.lstrip('\n'), n_par

def main():
    d = merged()
    json.dump(d, open(JSON, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    p, n = page(d)
    allids = re.findall(r' id="([^"]+)"', p)
    assert len(allids) == len(set(allids)), [x for x in allids if allids.count(x) > 1][:5]
    open(OUT, 'w', encoding='utf-8').write(p)
    for ed in ('1909', '1924'):
        s = d[ed]['sections']
        print(ed, len(s), 'sections,', sum(len(x['paras']) for x in s), 'paragraphs,', sum(1 for x in s if x.get('checked') == 'image'), 'checked')
    print(os.path.basename(OUT), len(p), 'bytes,', n, 'paragraphs')

if __name__ == '__main__':
    main()
