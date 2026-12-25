#!/usr/bin/env python3
"""The 1954 Office of the Proper of the Saints and of the Commons, and of the Season after the Epiphany and from Septuagesima,
built ENTIRELY from the Breviarium S.O.P. 1924 (Theissling), Hour by Hour, for assemble24.py (main() dispatches here).

Which Office a date has, its rank, its Memoriae, Te Deum and Preces: js/orank.js. How the Office is said: the Rubricae
generales of 1924 (§ XII.3-9, pp. [22]-[23]; §§ XV-XX, pp. [25]-[27]) and the rubrics printed in the Proper of the Time, the
Psalter, the Proper of the Saints and the Commons, each quoted with its page where it decides something. Every piece of text
is read from a 1924 page and carries that page; text not yet read by eye is marked "machine reading, not yet checked against
the book"; what the book does not give (or the scan lacks) is "in præparatione" with the reason.

Sources: the raw page readings (one JSON list of blocks per pdf page): pdf 1-1035 in /home/claude/b24pages/breviarium_1924
(stream24), the rest (Proper of the Saints, Commons) in /home/claude/b1924/breviarium_1924, the same reader's output for the
whole book; the laptop's labels (src24) are a witness only. Book page numbers of the Saints and Commons are those printed in
the running heads (BOOK below, checked against every running head of pdf 1085-1141 and 1940-2029).
"""
import collections, json, os, re, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import src24, stream24 as S, psec24
import assemble24 as A
from psalter24 import heading as ps_heading

# the whole book's raw readings: B24ALL, else B24PAGES (stream24's folder) when it holds the pages beyond pdf 1035 (as the laptop's
# ~/Desktop/overnight/results/breviarium_1924 does), else the copy in this workspace
RAW2 = os.environ.get('B24ALL') or (S.PAGES if os.path.exists(os.path.join(S.PAGES, 'p1975.json')) else '/home/claude/b1924/breviarium_1924')
MACH = ' — machine reading, not yet checked against the book'
# pdf 1088-1089 are second scans of pp. 1012-1013 (pdf 1086-1087): left out
DUP = {1088, 1089}

def book(pg):
    """the printed page of a pdf page: the Psalter and Proper of the Time by stream24; the Saints and Commons by their running
    heads (pdf 1085-1087 = pp. 1011-1013; pdf 1090-1141 = pp. 1014-1065; pdf 1940-2025 = pp. 40*-125*; pdf 2026 = p. 128*,
    pdf 2027-2036 = pp. 129*-138*)"""
    if pg == 77: return 1                 # the Psalter's first page (stream24.book has no number for it)
    if pg <= 1035: return S.book(pg)
    if 1036 <= pg <= 1087: return str(pg - 74)          # pdf 1036-1086: the running heads, all that were read (17 Dec 2026)
    if 1901 <= pg <= 1939: return '%d*' % (pg - 1900)       # pdf 1901 = p. 1* (In Festis B. Mariæ V.), pdf 1938 = p. 38* (read on the page)
    if 1090 <= pg <= 1141: return str(pg - 76)
    if 1940 <= pg <= 2025: return '%d*' % (pg - 1900)
    if pg in (2030, 2031): return '%d*' % (pg - 1900)          # second scans of pp. 130*-131* (pdf 2028-2029)
    if 2026 <= pg <= 2060: return '%d*' % (pg - 1898)
    if 1142 <= pg <= 1900 and book_rh(pg): return str(book_rh(pg))
    return None

_BK = {}
def book_rh(pg):
    """the page number printed in the running head of pdf 1142-1900 (the reader's Page-header), when it lies 60-90 below the pdf
    number (h2d, 16 Dec 2026)"""
    if pg not in _BK:
        ns = []
        if pg not in DUP and os.path.exists(os.path.join(RAW2, 'p%04d.json' % pg)):
            for b in _load(pg):
                h = re.sub(r'\D', '', b.get('text', '')) if b.get('category') == 'Page-header' else ''
                if h and 60 <= pg - int(h) <= 90: ns.append(int(h))
        _BK[pg] = ns[0] if len(set(ns)) == 1 else None
    return _BK[pg]

def page_between(pg):
    """the printed number of a page whose running head was not read, from the pages beside it: only when the head before and the head after agree (the same distance to the pdf number)"""
    lo = next((q for q in range(pg - 1, pg - 5, -1) if q in DUP or book_rh(q)), None); hi = next((q for q in range(pg + 1, pg + 5) if q in DUP or book_rh(q)), None)
    if pg in DUP or lo is None or hi is None or lo in DUP or hi in DUP: return None
    return str(pg - (lo - book_rh(lo))) if lo - book_rh(lo) == hi - book_rh(hi) else None

def _load(pg):
    s = open(os.path.join(RAW2, 'p%04d.json' % pg), encoding='utf-8').readline()
    try: return json.loads(s, strict=False)
    except ValueError: return json.loads(re.sub(r'\\(?!["\\/bfnrtu])', r'\\\\', s), strict=False)

# pages where the reader gave a whole column as one block (p. 1378, 1598: hymn, V., Ad Magnificat, Oratio, Ad Memoriam): cut at the printed lines
RAWFIX = [(r'^I (Oránte sancta Lucía, appáruit ei beáta Agatha, et consolabátur ancíllam)$', r'1. \1 Christi. Psalmus Dóminus regnávit, cum ceteris, pagina 11.'), (r'^Christi\. Psalmus Dóminus regnávit, cum ceteris, pagina (II|11)\.$', '(p. 11)'),          # p. 996 | 997 (pdf 1070 | 1071)
          (r'^V\. (?=Manus meæ stillavérunt myrrham, \* Allelúia)', 'R. '), (r'^(?:#+ *)?Invitatorium et Hymn?us de Communi plurimorum Martyrum, pag', 'Reliqua: Invitatorium et Hymnus de Communi plurimorum Martyrum, pag'), (r'\. -- (?=[A-ZÆŒ])', '. — '), (r"\bX'\. (?=[A-ZÆŒ])", 'V. '), (r'^Capitulum\. Hymnus et V\. de Comm', 'Reliqua: Capitulum, Hymnus et V. de Comm'), (r'^IN 11 NOCTURNO', 'IN II NOCTURNO'), (r'^Homilia in Evang\. ', 'Homilia in Evangelium '), (r'de Comm(uni|\.) Conf\. Pont\. pag', 'de Communi unius Confessoris Pontificis, pag'), (r'de Comm(uni|\.) Doct\. pag', 'de Communi unius Doctoris, pag'),          # the abbreviations of pp. 973-996 (S. Petri Chrysologi, S. Damasi, S. Luciæ)
          (r'de Comm(uni|\.) Virg\. et Mart\.? p(ag)?\.', 'de Communi unius Virginis et Martyris, pag.'), (r'^RR\. de Comm\. Virg\. et Mart\.$', 'Reliqua: RR. de Communi unius Virginis et Martyris.'),
          (r'^Invitatorium et Hymnus de Comm\. pag\. 100\*', 'Reliqua: Invitatorium et Hymnus de Communi unius Virginis et Martyris, pag. 100*'), (r'RR\. et XXV\.', 'RR. et VV.'), (r'Communi uni 1s', 'Communi unius'), (r'^(@N@|N\.?) atálem sancti', 'Natálem sancti'), (r'^Ante Laudes\. Dómine diléxi (.*?) Et locum', r'Ante Laudes V. Dómine diléxi \1 R. Et locum'), (r'Memoria SS (?=[A-Z])', 'Memoria SS. '), (r'^- (?=Ant\. )', ''), (r'^Ant (?=[A-ZÁÉÍÓÚÆŒ])', 'Ant. '), (r'\bmatter\b', 'mater'), (r'\bHymus\b', 'Hymnus'), (r'^R\. Spécie tua Et pulchritúdine', 'R. Spécie tua * Et pulchritúdine'), (r'Spécie tua\. V Inténde', 'Spécie tua. V. Inténde')]          # the reader's slips in cues and signs (pdf 1468, 1487, 1432, 2025: read on the pages)
def _rawfix(t):
    for a, b in RAWFIX: t = re.sub(a, b, t)
    return t
SPLITCOL = {1454, 1674}
def SPLITX(pg):          # pdf 2131: the centred title lines begin left of the right column; the column begins at "Tuóque amóre" (seen on the image)
    return min(b['bbox'][0] for b in _load(pg) if b.get('text', '').strip().startswith('Tuóque')) - 10 if pg == 2131 else None
def _split_col(b):
    L = b.get('text', '').split('\n'); out = []
    if len(L) < 20: return [b]
    for l in L:
        l = re.sub(r'^\s*(℣|V|Ꝟ)\. ', 'V. ', l)
        if not out or re.match(r'^\s*(Ad Magn[ií]f\w*\.? Ant|Oratio\s*$|Ad Mem|V\. |Ant\. )', l) or out[-1][-1].strip() in ('Oratio', 'Amen.') or out[-1][0].startswith('Ad Mem'): out.append([l])
        else: out[-1].append(l)
    return [dict(b, text='\n'.join(x), category='Section-header' if x[0].strip() == 'Oratio' else b['category']) for x in out]

def _rawblocks(pg):
    """the reader's blocks of a page in reading order, with two pieces it gave in one block taken apart: "De Actibus Apostolórum | Lectio j Cap. 17"
    (pdf 1762), "Duplex | Oratio" (pdf 1613)"""
    out = []
    for y in S.geometric(_load(pg), SPLITX(pg)):
        for b in (_split_col(y) if pg in SPLITCOL else [y]):
            L = b.get('text', '').split('\n'); i = next((k for k, l in enumerate(L) if k and len(L) <= 3 and re.match(r'^\s*(#+ *)?(Lectio [ijvx]+\b|Oratio\s*$)', l)), None)
            if i is None or b.get('category') in ('Page-header', 'Picture', 'Page-footer', 'Table'): out.append(b)
            else: out += [dict(b, text='\n'.join(L[:i])), dict(b, text='\n'.join(L[i:]))]
    return out

_RAW = {}
def page(pg):
    """the blocks of one pdf page as stream24 gives them ({'pg', 'cat', 't', 'x', 'eye'}), for any page of the book"""
    if pg <= 1035: return S.page(pg)
    if pg in _RAW: return _RAW[pg]
    out = []
    if pg not in DUP and os.path.exists(os.path.join(RAW2, 'p%04d.json' % pg)):
        for b in _rawblocks(pg):
            if b.get('category') in ('Page-header', 'Picture', 'Page-footer', 'Table') or not b.get('text', '').strip(): continue
            used = []
            t = re.sub(r'^#+\s*', '', _rawfix(src24.apply_eye(S.dropcap(src24.clean(b['text'])), pg, pg, used)))
            t = re.sub(r'^I\. (?=In illo témpore: )', '', t)      # the large initial read twice (6 Aug., p. 1488, pdf 1564, seen on the page image 22 Dec 2026)
            out.append({'pg': pg, 'cat': b['category'], 't': t, 'x': b['bbox'][0], 'eye': used})
    if pg == 1424 and out[1]['t'] == 'Die 24 Junii': out[1], out[2] = out[2], out[1]      # the lesson of 23 June ends at the head of the right column, above the centred title ("solá-|tia præferéntes")
    _RAW[pg] = out
    return out

def blocks(a, b):
    out = []
    for pg in range(a, b + 1): out.extend(page(pg))
    return [x for b_ in out for x in _feria_de(b_)]

def _feria_de(b):
    """the machine reading sets a feria's heading and its lessons' book on one line ("FERIA SECUNDA De Osée Prophéta", pdf 950;
    "FERIA TERTIA De Isaía Prophéta", pdf 311): two lines, as printed"""
    m = re.match(r'^((?:FERIA (?:SECUNDA|TERTIA|QUARTA|QUINTA|SEXTA)|SABBATO)) (De [A-ZÆŒ]\S+ Proph\S+)$', b['t'])
    return [dict(b, t=m.group(1)), dict(b, t=m.group(2), cat='Text')] if m else [b]

def cite(pages, machine=True):
    pages = sorted(set(p for p in pages if p))
    if not pages: return ''
    if any(str(p) in S.T09 for p in pages): return S.cite(pages, machine)
    rs = []
    for p in pages:
        if rs and (p == rs[-1][1] + 1 or (p in DUP or p - 1 in DUP) and p == rs[-1][1] + 3): rs[-1][1] = p
        else: rs.append([p, p])
    def one(r):
        a, b = r
        ba, bb = book(a), book(b)
        pdf = 'pdf %d' % a if a == b else 'pdf %d-%d' % (a, b)
        if ba is None: return pdf
        if bb is None: bb = page_between(b)          # the running head of the second page not read
        if bb is None: return 'p. %s and the next (%s)' % (ba, pdf)
        return ('p. %s' % ba if a == b else 'pp. %s-%s' % (ba, bb)) + ' (' + pdf + ')'
    return 'Brev. S.O.P. 1924, ' + '; '.join(one(r) for r in rs) + (MACH if machine else '')

# ------------------------------------------------------------------ reading a unit of the book into its parts and pieces
PARTS = [(r'^AD I VESPERAS', 'v1'), (r'^AD VESPERAS$', 'v2'), (r'^AD MATUTINUM', 'mat'), (r'^IN I NOCTURNO', 'n1'), (r'^IN II NOCTURNO', 'n2'),
         (r'^IN III NOCTURNO', 'n3'), (r'^AD LAUDES', 'laud'), (r'^AD PRIMAM', 'prim'), (r'^AD TERTIAM', 'tert'),
         (r'^AD SEXTAM', 'sext'), (r'^AD NONAM', 'non'), (r'^AD II VESPERAS', 'v2'), (r'^IN FESTO TRIUM LECTIONUM', 'tri'),
         (r'^¶? ?Aliud Evangelium', 'alt')]

def seg(a, b, start, end=None, after=None):
    """the blocks of pdf a..b from the first matching start (regex) to the block before the first matching end"""
    bl = blocks(a, b)
    i = next((k for k, x in enumerate(bl) if re.search(start, x['t']) and (after is None or k > after)), None)
    if i is None: raise SystemExit('not found: /%s/ in pdf %d-%d' % (start, a, b))
    j = next((k for k in range(i + 1, len(bl)) if end and re.search(end, bl[k]['t'])), len(bl))
    return bl[i:j]

def presplit(bl):
    """pieces the reader ran together: "Super Psalmos Ant. Lauréntius ingréssus est, Capi- | tulum Beátus vir, Hymnus ... et V. ..., ut in j
    Vesperis" (p. 1505, pdf 1581); "... per ætérna sæcula. Amen. V. Annuntiavérunt ..." (p. 1369, pdf 1445)"""
    out = []; k = 0
    while k < len(bl):
        b = bl[k]; t = re.sub(r'^([RV]) (?=[ij]+\. )', r'\1. ', b['t'])          # "R iij. Stirps Jesse" (pdf 1905)
        t = re.sub(r'^Capitulum Prov\. S$', 'Capitulum Prov. 8', t)          # p. 1091 (pdf 1169), read on the page image
        t = re.sub(r'^V\.? ([A-ZÁÉ][^.]{5,90}\.) R\.? (?=[A-ZÁÉ])', r'V. \1 R. ', t)
        if t.startswith('R. ') and ' V. ' not in t: t = re.sub(r'(?<=[.?!]) V (?=[A-ZÁÉ][a-zæœáéíóú]+ )', ' V. ', t, count=1)          # "Exsúltent. V Et delecténtur" (Commune plurimorum Martyrum)
        t = re.sub(r'^[NY]\. (?=[A-ZÁÉ][^.]{5,90}\. R\. [A-ZÁÉ])', 'V. ', t)          # "N. Post partum Virgo ... R. Dei Génitrix" (pdf 1906): the sign of the versicle
        if re.match(r'^Super Psalmos Ant\.? ', t) and re.search(r', (C|Ca|Capi|Capitu)-$', t) and k + 1 < len(bl): t = t[:-1] + bl[k + 1]['t']; k += 1
        m = re.match(r'^Super Psalmos Ant\., Capit\., Hymnus et V\. ut in j Vesp\. — (Psalmus .*)$', t, re.S)          # Septem Dolorum, p. 1610 (pdf 1686)
        if m: out += [dict(b, t='Super Psalmos Ant. ut in j Vesperis. ' + m.group(1)), dict(b, t='Capitulum, Hymnus et V. ut in j Vesperis.')]; k += 1; continue
        if re.match(r'^Ad Memoriam Inventionis S\. Stephani', t):          # printed whole on 3 August for the Memoria, read by MEMX (p. 1468-1469, pdf 1544-1545)
            k += 1
            while k < len(bl) and not re.match(r'^(IN I|Die )', bl[k]['t']): k += 1
            continue
        m = re.match(r'^(V\. .{5,120}? R\. .{5,120}?\.) (Ad (?:Magnificat|Benedictus) Ant\. .*?)(?: (Oratio) ([A-ZÁÉ].*))?$', re.sub(r'\s+', ' ', t))          # three pieces in one block (p. 1599, pdf 1675)
        if m: out += [dict(b, t=x) for x in m.groups() if x]; k += 1; continue
        if re.sub(r'\s+', ' ', t).strip() == 'María Mater grátiæ, etc.':          # S. Hyacinthi, Lauds (p. 1525, pdf 1601): the strophe whole in his Matins hymn (p. 1521)
            w = next((x for x in bl if re.match(r'^María Mater grátiæ, Mater', x['t'])), None)
            if w: t = w['t']
        m = re.match(r'^(IN I+ NOCTURNO)\s+(\S.*)$', t, re.S)          # "IN II NOCTURNO (Ex Romano Breviario) Lectio iv" (pdf 1534)
        if m: out += [dict(b, t=m.group(1), cat='Section-header'), dict(b, t=m.group(2))]; k += 1; continue
        if re.sub(r'\s+', ' ', t).strip() == 'Memoria' and k + 1 < len(bl) and re.match(r'^S\. Joannis in Laudibus', bl[k + 1]['t']):          # S. Irenæi (p. 1362, pdf 1438): the Memoria printed after the lessons, read by MEMX
            k += 2
            while k < len(bl) and re.match(r'^(Ant\.|V\.|Oratio|Deus, qui præséntem)', bl[k]['t']): k += 1
            continue
        t = re.sub(r', Capit\., Hymnus et V\. ut in j Vesp\. ?—?$', ', Capitulum, Hymnus et V. ut in j Vesperis.', t)
        m = re.match(r'^(Super Psalmos (?:de [A-Z][^,]*, pag\. \d+, )?Ant)\.? (.*?), (Capitulum\b.*\but in j Vesperis.*)$', t, re.S)
        if m: out += [dict(b, t='Super Psalmos Ant. %s.' % m.group(2).rstrip('.'), antcue=True), dict(b, t=m.group(3))] + ([dict(b, t=m.group(1))] if ' de ' in m.group(1) else [])
        elif re.search(r'\bAmen\. V\. [A-Z]', t) and not re.match(r'^(R\.|Ant|Lectio|Ad )', t): x, y = re.split(r'(?<=Amen\.) (?=V\. [A-Z])', t, maxsplit=1); out += [dict(b, t=x), dict(b, t=y)]
        else: out.append(dict(b, t=t) if t != b['t'] else b)
        k += 1
    return out

def parts(bl):
    """{'head': [...], 'v1': [...], 'mat': [...], 'n1': ...}: the blocks of a unit under its printed part headings"""
    out = {'head': []}; cur = 'head'
    ps_ = presplit(bl)
    for j_, b in enumerate(ps_):
        t = b['t'].strip()
        hit = next((k for rx, k in PARTS if re.match(rx, t)), None)
        m_ = re.match(r'^IN (I VESPERIS|II VESPERIS|LAUDIBUS)$', t)          # "IN I VESPERIS | Oratio" (S. Matthæi, p. 1620, pdf 1696), "IN LAUDIBUS | Oratio" (p. 1623); with only "Ad Memoriam Ant." the Hour's Memoria (entry_mem)
        if m_ and j_ + 1 < len(ps_):
            k_ = {'I VESPERIS': 'v1', 'II VESPERIS': 'v2', 'LAUDIBUS': 'laud'}[m_.group(1)]; nx_ = ps_[j_ + 1]['t']
            if re.match(r'^Ad Memoriam', nx_): hit = None if k_ == 'v1' else 'm2'
            else: hit = k_
            if hit is None: continue
        if hit and (b['cat'] == 'Section-header' or len(t) < 40 or hit in ('alt', 'n2', 'n3', 'n1')):
            n = 1
            while (hit if n == 1 else '%s#%d' % (hit, n)) in out: n += 1
            cur = hit if n == 1 else '%s#%d' % (hit, n); out[cur] = []
            rest = re.sub(r'^(IN (I|II|III) NOCTURNO|¶? ?Aliud Evangelium)\s*', '', t)
            if rest and rest != t: out[cur].append(dict(b, t=rest))
            continue
        out[cur].append(b)
    return out

def P(lines, pages, **kw):
    """a piece: its lines and pdf pages"""
    return dict({'l': lines if isinstance(lines, list) else [lines], 'pg': sorted(set(pages))}, **kw)

def join_blocks(bl):
    """the text of blocks that run on (a word broken over two blocks joined)"""
    t = ''
    for b in bl:
        x = re.sub(r'\s+', ' ', b['t']).strip()
        if t and re.search(r'\w-$', t) and x[:1].islower(): t = t[:-1] + x
        elif t: t += ' ' + x
        else: t = x
    return t

STOP = r'^(\((Ex|Serm|Hom) |Ad Memoriam|Memoria\s*$|Benedictio [A-Z]|Kyrie eléison|Utrumque Completorium|Cap\. [A-Z]|TEMPORE PASCHALI|R\.|V\.|℣|Hymnus|Capitulum|Ad (Benedictus|Magnificat)|Oratio|Lectio|Invitatorium|Ant\.|Psalm|Ante Laudes|¶|Super Psalmos|In Festis|Homil|Sermo|Léctio|De |Ex |Incipit|IN [IV]+ NOCT|AD [A-Z]|\d\. )'
def run_on(bl, i, stop=STOP):
    """block i and the blocks that continue its text (not starting a new piece)"""
    out = [bl[i]]; k = i + 1
    while k < len(bl) and not re.match(stop, bl[k]['t']) and bl[k]['cat'] != 'Section-header':
        out.append(bl[k]); k += 1
    return out

def find(bl, rx, after=-1):
    return next((k for k, b in enumerate(bl) if k > after and re.search(rx, b['t'])), None)

def piece_cap(bl):
    """Capitulum: [ref, text] (a cue "Capitulum Diléctus Deo, ut in Laudibus" -> ('cue', text))"""
    i = find(bl, r'^(Capitulum\b|Cap\. )')
    if i is None: return None
    if bl[i]['t'].startswith('Cap. '): bl = bl[:i] + [dict(bl[i], t='Capitulum' + bl[i]['t'][4:])] + bl[i + 1:]     # "Cap. Prov. 28 et 27" (p. 1160)
    t = bl[i]['t']
    if t.strip() == 'Capitulum' and i + 1 < len(bl) and re.match(r'^(?:[1-4I] )?[A-Z][a-zæ]*\.?\s*[\dIVXL]+(?:[,.]\s*\d+)?$', bl[i + 1]['t'].strip()):
        bl = bl[:i] + [dict(bl[i], t='Capitulum ' + bl[i + 1]['t'].strip())] + bl[i + 2:]; t = bl[i]['t']     # "Capitulum" | "Jac. I"
    m = re.match(r'^Capitulum\s+((?:[1-4I] )?[A-Z][a-zæ]*\.?\s*[\dIVXL]+(?:[,.]\s*\d+)?(?: et \d+)?)\s*(.*)$', t)
    if m and not re.search(r'\but (in|supra)\b', t):
        ref, rest = re.sub(r' I$', ' 1', re.sub(r'^I ', '1 ', m.group(1).strip())), m.group(2).strip()
        tb = run_on(bl, i + 1) if not rest else []
        body = rest or join_blocks(tb)
        body = re.sub(r'\s*R\. Deo grátias\..*$', '', body)
        return P(['<r>%s</r>' % ref, body], [bl[i]['pg']] + [b['pg'] for b in tb])
    return P([t], [bl[i]['pg']], cue=True)

def piece_hymn(bl):
    i = find(bl, r'^Hymnus\b')
    if i is None: return None
    if bl[i]['t'].strip() != 'Hymnus': return P([bl[i]['t']], [bl[i]['pg']], cue=True)
    out = []
    for b in bl[i + 1:]:
        if re.match(r'^(¶ ?)?(Infra Oct(avam|\.) (SS\. Rosarii, (ante ultimam|post) Stropham|Assumptionis)|Præcedens Stropha dicatur)', b['t']):
            if out and 'post Stropham' in b['t']: out[-1] = dict(out[-1], t=re.sub(r'\s*Amen\.\s*$', '', out[-1]['t']))
            out.append(dict(b, t='<n>%s</n>' % b['t'])); continue      # S. Francisci (p. 1677): the rubric and its strophe as printed
        if re.match(r'^(V\.|℣|X\.|Ad (Benedictus|Magnificat)|¶ (?!Duæ ultimæ Strophæ,? (?:sive )?Tempore)|Oratio)', b['t']) or b['cat'] == 'Section-header': break
        out.append(b)
    lines = []
    for b in out:
        x = re.sub(r'\s+', ' ', b['t']).strip()
        if x.startswith(('Hic genuflectitur', 'Ad duos priores versus sequentis Strophæ genuflectitur')): x = '<n>%s</n>' % x
        if lines and re.search(r'\w-$', lines[-1]) and x[:1].islower(): lines[-1] = lines[-1][:-1] + x
        else: lines.append(x)
    return P(lines, [bl[i]['pg']] + [b['pg'] for b in out])

def piece_after(bl, rx, strip=None, stop=STOP):
    i = find(bl, rx)
    if i is None: return None
    rb = run_on(bl, i, stop)
    t = join_blocks(rb)
    if strip: t = re.sub(strip, '', t).strip()
    return P([t], [b['pg'] for b in rb])

def piece_oratio(bl):
    i = find(bl, r'^Oratio\b')
    if i is None: return None
    if bl[i]['t'].strip() in ('Oratio', 'Orémus Oratio'):
        rb = run_on(bl, i + 1)
    else:
        rb = run_on(bl, i); rb = [dict(rb[0], t=re.sub(r'^Oratio\s*', '', rb[0]['t']))] + rb[1:]
    rb = rb[:next((n for n, b in enumerate(rb) if n and re.match(r'^(¶ ?)?(Ad Horas\b|Si Festum hoc transferatur)', b['t'])), len(rb))]          # a rubric printed after the prayer (S. Andrew, pp. 963, 967): not its text
    return P([join_blocks(rb)], [bl[i]['pg']] + [b['pg'] for b in rb])

def lessons(bl):
    """{n: piece} of Lectio n in a part: the titles printed before it (De Epístola..., Léctio sancti Evangélii..., Homilía...,
    (source)) on lines of their own, then the text"""
    if any(re.match(r'^(De|Ex|Incipit) .{4,60} Lectio [ijvx]+\b.{0,20}$', b['t']) for b in bl):          # "De libro secúndo Regum Lectio j Cap. II" on one line (pdf 848)
        z = []
        for b in bl:
            m = re.match(r'^((?:De|Ex|Incipit) .{4,60}) (Lectio [ijvx]+\b.{0,20})$', b['t'])
            z += [dict(b, t=m.group(1)), dict(b, t=m.group(2))] if m else [b]
        bl = z
    idx = [k for k, b in enumerate(bl) if re.match(r'^(\(.*\)\s*)?Lectio [ijvx]+\b', b['t'])]
    out = {}
    for n, i in enumerate(idx):
        m = re.match(r'^(\(.*\)\s*)?Lectio ([ijvx]+)\b\.?\s*(.*)$', bl[i]['t'])
        num = m.group(2); cap = m.group(3).strip()
        prev = idx[n - 1] if n else -1
        pre = []
        k = i - 1
        while k > prev and re.match(r'^(De |Ex |Incipit|Sermo|Homil|Léctio sanc?ti|\(|Lectio sancti|¶ (Titulus|Verba Léctio))', bl[k]['t']) and (len(bl[k]['t']) < 170 or bl[k]['t'].startswith('¶')):          # "De júvene illo resuscitáto ..." (pdf 982) is a lesson's text, no title
            if not bl[k]['t'].startswith('¶'): pre.insert(0, bl[k])        # a rubric between the title and the lesson (p. 390): not read
            k -= 1
        hl = ['<r>%s</r>' % re.sub(r'\s+', ' ', b['t']) for b in pre]
        if m.group(1): hl.append('<r>%s</r>' % m.group(1).strip())
        if cap: hl.append('<r>%s</r>' % cap)
        end = idx[n + 1] if n + 1 < len(idx) else len(bl)
        body = []; mid = []
        for b in bl[i + 1:end]:
            if re.match(r'^(R\.\s*[ijvx]+\.|R\. [ijvx]+\b|Ante Laudes|Ad (Benedictus|Magnificat)|¶|Te Deum|Memoria\s*$|Vesperæ de sequenti)', b['t']): break
            gospel = bool(body) and (body[0]['t'].startswith('In illo témpore') or len(body) <= 3 and body[-1]['t'].rstrip().endswith('Et réliqua.'))     # p. 392-393 (pdf 470-471): the Homily read in the Gospel's lesson
            if re.match(r'^(De |Ex |Incipit|Sermo|Homil|Léctio sancti)', b['t']) and k != i and n + 1 < len(idx) and (len(b['t']) < 90 or b['cat'] == 'Section-header') and not gospel: break
            body.append(b)
        lines = []
        for b in body:
            t = re.sub(r'\s+', ' ', b['t'])
            if re.match(r'^(Homil|\(|Léctio sancti|Sermo|Ex )', t) and len(t) < 170: lines.append('<r>%s</r>' % t); continue          # a lesson that begins "Ex audíta quoque vita ..." (pdf 1624) is text
            if lines and not lines[-1].startswith('<r>'):
                lines[-1] = lines[-1][:-1] + t if re.search(r'\w-$', lines[-1]) and t[:1].islower() else lines[-1] + ' ' + t
            else: lines.append(t)
        out[num] = P(hl + lines, [bl[i]['pg']] + [b['pg'] for b in pre + body], n=num)
    return out

def resps(bl):
    """{n: piece} of R. n. with the blocks that continue it"""
    out = {}
    for i, b in enumerate(bl):
        m = re.match(r'^R\.\s*([ijvx]+)\.\s', b['t'])
        if not m: continue
        grp = [b]; k = i + 1
        while k < len(bl) and bl[k]['cat'] == 'Text' and (not re.match(A.STRUCT, bl[k]['t']) or re.match(r'^V\. (?![ijv]+\.)', bl[k]['t'])):
            grp.append(bl[k]); k += 1
        out.setdefault(m.group(1), gloria_sup(P([join_blocks(grp)], [x['pg'] for x in grp])))
    return out

def nlessons(bl, first):
    """the three lessons of a nocturn in their printed order, numbered first..first+2 (the reader sometimes reads the numeral
    wrongly: "Lectio I" for v, p. 55*); raises if the nocturn does not print exactly three"""
    idx = [k for k, b in enumerate(bl) if re.match(r'^(\(.*\)\s*)?(Lectio|I ectio)\s+[ijvxIVXl1]+\b', b['t'])]
    if len(idx) != 3: idx = [k for k, b in enumerate(bl) if re.match(r'^(\(.*\)\s*|(?:De|Ex|Incipit) .{4,60} )?Lectio [ijvx]+\b', b['t'])]
    if len(idx) != 3: raise SystemExit('nocturn at pdf %s: %d lessons' % (bl[0]['pg'] if bl else '?', len(idx)))
    fake = [dict(b, t=re.sub(r'^((\(.*\)\s*)?)(?:Lectio|I ectio)\s+[ijvxIVXl1]+\b', r'\1Lectio ' + ROMN[first + n], b['t'])) if k == idx[n] else b
            for n in range(3) for k, b in [(idx[n], bl[idx[n]])]]
    bl2 = list(bl)
    for n, k in enumerate(idx): bl2[k] = fake[n]
    L = lessons(bl2)
    return [L[ROMN[first + n]] for n in range(3)]
def gloria_sup(p):
    """S. Peter and S. Paul, Matins, the sixth responsory "Surge Petre": p. 1367 (pdf 1443) prints it without the Glória Patri that the last responsory of every Nocturn has (pp. 390-394, pdf 468-472);
    the same responsory with it, "— Quia cecidérunt caténæ. — Glória. — Quia cecidérunt caténæ.", p. 1463 (pdf 1539, 1 Aug.); both seen on the page images 22 Dec 2026: an omission of the printer,
    supplied with this note (RULES § 2; gate54)"""
    t = p['l'][0]
    if not re.match(r'^R\.\s*(vj\.\s*)?Surge Petre', t) or 'Glória' in t: return p
    return noted(dict(p, l=[t + ' — Glória. — Quia cecidérunt caténæ.'] + p['l'][1:]), '"— Glória. — Quia cecidérunt caténæ." is not printed here: supplied from the same responsory on p. 1463 (pdf 1539), where it stands')
def nresps(bl, first):
    """{n: piece} of the responsories of a nocturn by their printed order (the reader sometimes misreads the numeral: "R. iij"
    for R. ij, p. 45*); by their numerals when a nocturn does not print three"""
    idx = [i for i, b in enumerate(bl) if re.match(r'^R\.\s*[ijvxIVX]+[.:]?\s', b['t'])]
    out = {}
    for n, i in enumerate(idx):
        grp = [bl[i]]; k = i + 1
        while k < len(bl) and bl[k]['cat'] == 'Text' and (not re.match(A.STRUCT, bl[k]['t']) or re.match(r'^V\. (?![ijv]+\.)', bl[k]['t'])):
            grp.append(bl[k]); k += 1
        num = first + n if len(idx) == 3 else ROMI.get(re.match(r'^R\.\s*([ijvxIVX]+)', bl[i]['t']).group(1).lower())
        if num: out.setdefault(num, gloria_sup(P([join_blocks(grp)], [x['pg'] for x in grp])))
    return out
ROMN = {1: 'j', 2: 'ij', 3: 'iij', 4: 'iv', 5: 'v', 6: 'vj', 7: 'vij', 8: 'viij', 9: 'ix'}

_U = {}
def U(a, b):
    """the parts of the unit printed on pdf a..b"""
    if (a, b) not in _U: _U[(a, b)] = parts(blocks(a, b))
    return _U[(a, b)]

# ------------------------------------------------------------------ text of a piece for the day
def subst(t, names):
    """'N.' of the Commons -> the Saint's name in the case the sentence asks (names: {'nom','gen','dat','acc','voc'}); an "N."
    closing a sentence ("Ora pro nobis beáte N. R. Ut digni", "sancto suo N.") keeps its full stop"""
    if not names: return t
    t = re.sub(r'\bN\.?(?=\s+(R\.|V\.|—|\*)|\s*$)', '@N@.', t)
    t = re.sub(r'\bN\.(?=[\s,:;])|\bN(?=[,:;])', '@N@', t)
    rules = [(r'(beáti|beátæ|sancti|sanctæ|Mártyris|Confessóris|Patris nostri) @N@', 'gen'),
             (r'(Sancte|beáte|sancte|Sancta|beáta|sancta|Dómini|Christi) @N@', 'voc'),
             (r'(suo) @N@', 'dat'), (r'(amícus) @N@', 'nom')]
    for rx, case in rules: t = re.sub(rx, lambda m: m.group(1) + ' ' + names[case], t)
    if '@N@' in t: raise SystemExit('N. not placed: ' + t[:120])
    return t

def vlines(t):
    return A.vr(re.sub(r'^(X|℣)\.?\s', 'V. ', t.strip()))

def v_full(V):
    """the versicle with its response, when the book prints the R. on a line of its own ("V. In conspéctu Angelórum ... | R. Adorábo", pdf 1734)"""
    t = V['l'][0]
    if re.search(r'(^| )R\. |℟', t) or len(V['l']) > 1 or not re.match(r'^(V|X|℣)\.? ', t): return t
    k = re.sub(r'\s*(T\. ?P\.|P\. T)\.? Allelúia\.?', '', t).strip()
    for p in V['pg']:
        bl = blocks(p, p + 1) if p > 1035 else S.blocks(p, p + 1)
        for a, b in zip(bl, bl[1:]):
            if re.sub(r'\s*(T\. ?P\.|P\. T)\.? Allelúia\.?', '', a['t']).strip() == k and b['t'].startswith('R. '):
                return t + ' ' + (b['t'] if t != k or 'T. P.' not in a['t'] else re.sub(r'\s*(T\. ?P\.|P\. T)\.? Allelúia\.?', '', b['t']).strip())
    return t
def ant_of(t):
    return re.sub(r'^.*?\bAnt\b\.?\s*', '', t, count=1).strip()

# pieces read on the page image (17 Dec 2026, crops at 150 dpi): (pdf page, the piece's first words, [(reader, page)])
EYE = [(1085, 'Deus, qui pópulo tuo ætérnæ salútis beátum Hilárium', [('tribuisti:', 'tribuísti:')]),
       (1984, 'Diléctus Deo et homínibus, cujus memória in benedictióne est', []),
       (1132, 'Deus, qui beátam Maríam, tuæ grátiæ ubertáte', [('cum ipsa consequi', 'cum ipsa cónsequi')]),
       (2024, 'Manum suam apéruit', [('apéruit ínopí,', 'apéruit ínopi,')]),
       (1099, 'Dómine Jesu Christe, qui beátum Andréam', []),
       (1984, 'Euge serve bone, et fidélis, quia in pauca fuísti fidélis, supra multa te constítuam, dicit', []),
       # 17 Dec 2026, third session: one piece of the Proper and one of the Common or Psalter for each new kind of day
       (1985, 'Amávit eum Dóminus', [('glóriæ induit eum', 'glóriæ índuit eum')]),
       (473, 'Núptiæ factæ sunt in Cana Galilææ: et erat ibi Jesus cum María', []),
       (515, 'Hi novíssimi una hora fecérunt', []),
       (1999, 'Veniénte Sponso, prudens Virgo', [])]

# the reader's slips that are no words, corrected (17 Dec 2026): a word broken over two lines read with its letter twice ("Jus-
# stum", p. 85*, pdf 1985), two words read as one ("laudábitánimam", p. 1038, pdf 1114), a stray mark ("vin-\\ctos", pdf 1114)
SLIP24 = [('Jusstum', 'Justum'), ('Jusstus', 'Justus'), ('Siccut cedrus', 'Sicut cedrus'), ('ostédit illi', 'osténdit illi'),
          ('laudábitánimam', 'laudábit ánimam'), ('vin-\\ctos', 'vinctos'), ('Eempti enim', 'Empti enim'), ('Inténde, propere procéde', 'Inténde, próspere procéde')]
def add(day, H, la, pg, eye=False, note=None, en=None, missing=False):
    fx = [(a, b) for a, b in SLIP24 if a in la]
    for a, b in fx: la = la.replace(a, b)
    if fx: note = (note + '; ' if note else '') + 'the reader\'s slip%s corrected: %s' % ('s' if len(fx) > 1 else '', '; '.join('%s → %s' % f for f in fx))
    for epg, start, fixes in EYE:
        for a, b in fixes:
            if start in la and epg in pg: la = la.replace(a, b)
        if start in la and epg in pg:
            note = (note + '; ' if note else '') + '"%s ..." read on the page image (p. %s, 17 Dec 2026)%s' % (start[:40], book(epg), (': ' + '; '.join('%s → %s' % f for f in fixes)) if fixes else ': as read')
    c = cite(pg, machine=not eye)
    if note: c = (c + '; ' if c else '') + note
    day.add(H, la, cite=c, eye=eye, en=en, missing=missing)
    if not missing: en_guard(day, H)

def en_guard(day, H):
    """the site's English (assemble24.english) of the row just added, except where the index gives back the Latin itself as the
    "English" (rows of the former data whose English column holds the Latin): such a line stays "English in preparation" """
    r = day.h[H][-1]
    la, en = day.b[r[0]], day.b[r[1]]
    ll, el = la.split('\n'), en.split('\n')
    if len(ll) != len(el): return
    out = []; ch = False
    for x, y in zip(ll, el):
        bx = re.sub(r'^<r>[^<]*</r> ?', '', x); by = re.sub(r'^<r>[^<]*</r> ?', '', y)
        if bx and not x.startswith(('§', '<h>', '<n>')) and len(plainl(bx)) > 12 and plainl(bx) == plainl(by):
            y = y[:len(y) - len(by)] + A.EN_PREP; ch = True
        out.append(y)
    if not ch: return
    nen = '\n'.join(out)
    del day.b[r[1]]
    r[1] = A.hid(day.date + H + 'en' + nen); day.b[r[1]] = nen

LATACC = re.compile(r'[áéíóúýǽÁÉÍÓÚÝǼæœÆŒ]')
ONLY_AA = re.compile(r'^(?:(?:allelu[ij]a|amen)\W*)+$')
BAREREF = re.compile(r'^\(?(?:(?:[1-4]|I{1,3}) )?[A-Z][a-zæ]*\.? ?[\dIVXLS]+(?:[,.] ?[\d\-]+)?(?: et [\d\-]+)?\)?\.?$')
def en_final(day):
    """Joseph's rule (RULES § 2): never Latin in the English column. Over every row of the finished day (the shared rows too): an
    English line that carries a Latin accent or ligature (á é í ó ú ǽ æ œ: the book's Latin; the English sources print none), or
    that is the same as its Latin line, is "English in preparation" (its <r>...</r> label kept). Left as they are: the <h>
    headings (the site's labels), lines of only Allelúia / Amen, and bare references ("Cap. 5", "Eccli. 45": Joseph's open
    question, NOW § 5). (h2d, 16 Dec 2026)"""
    ren = {}
    for H, rows in day.h.items():
        for r in rows:
            if not isinstance(r, list) or len(r) < 2 or r[1] not in day.b: continue
            la, en = day.b.get(r[0], ''), day.b[r[1]]
            ll, el = la.split('\n'), en.split('\n')
            out = []; ch = False
            for k, y in enumerate(el):
                m = re.match(r'^(<r>[^<]*</r> ?)?(.*)$', y)
                pre, body = m.group(1) or '', m.group(2)
                txt = re.sub(r'<[^>]+>', '', y).strip()
                if (not txt or y.startswith(('§', '<h>', '<n>')) or ONLY_AA.match(src24.plain(re.sub(r'<[^>]+>', '', body)).strip())
                        or BAREREF.match(txt) or A.EN_PREP in y):
                    out.append(y); continue
                same = len(ll) == len(el) and ll[k] == y
                if LATACC.search(txt) or same:
                    if body.strip(): y = pre + A.EN_PREP
                    else: y = '<r>%s</r>' % A.EN_PREP
                    ch = True
                out.append(y)
            if not ch: continue
            nen = '\n'.join(out); ni = A.hid(day.date + H + 'en' + nen)
            ren.setdefault(r[1], []).append(ni); day.b[ni] = nen; r[1] = ni
    used = {i for rows in day.h.values() for r in rows if isinstance(r, list) for i in r[:2]}
    for old in ren:
        if old not in used: del day.b[old]

def prep(day, H, head, why, pg=(), note=None):
    c = cite(pg, machine=False).replace(MACH, '') if pg else ''
    if note: c = (c + '; ' if c else '') + note
    day.missing(H, head, why, c)

SEC = psec24.sections()
PS = A.PS
SEPT = ('sept', 'quad', 'pass')

def opening(day, H, e, matins=False):
    if e['season'] not in SEPT:
        A.opening(day, H)                    # SHARED (advent helper, v488): p. 1 (pdf 77), p. 389 (pdf 467)
        li = day.h[H][-1][0]                 # stream24.book() has no number for pdf 77, which is p. 1
        day.k[li] = day.k[li].replace('Brev. S.O.P. 1924, pdf 77;', 'Brev. S.O.P. 1924, p. 1 (pdf 77);')
        return
    return opening_sept(day, H, e, matins)

def opening_sept(day, H, e, matins=False):
    """Matins: "Dicto Pater noster, et Credo, V. Dómine lábia, et V. Deus in adjutórium, Glória Patri. Sicut erat. Allelúia"
    (p. 389, pdf 467), V. Dómine lábia and V. Deus in adjutórium as printed p. 1 (pdf 77); the other Hours as p. 73 (pdf
    151); from Septuagesima "omisso Allelúia dicitur: Laus tibi Dómine, Rex ætérnæ glóriæ" (p. 56, pdf 134)"""
    dia = A.first(S.blocks(77, 77), r'^V\. Deus in adjutórium')
    if matins:
        rub = A.first(S.blocks(467, 467), r'^Dicto Pater noster, et Credo')
        dl = A.first(S.blocks(77, 77), r'^V\. Dómine lábia')
        la = '<h>Incipit</h>\n<n>%s</n>\n' % rub['t'] + '\n'.join(A.vr(dl['t'])) + '\n'
        pg = [rub['pg'], dl['pg'], dia['pg']]
    else:
        rub = A.first(SEC[('f2', 'prim')], r'^Dicto secreto Pater noster')
        la = '<h>Incipit</h>\n<n>%s</n>\n' % rub['t']; pg = [rub['pg'], dia['pg']]
    la += '\n'.join(A.vr(re.sub(r' Glória Patri.*$', '', dia['t'])))
    gl = re.search(r'(Glória Patri.*?Amen\.)', dia['t']).group(1)
    la += '\n' + gl
    if e['season'] in SEPT:
        lt = A.first(S.blocks(134, 134), r'^¶ A Septuagesima vero usque')
        la += '\n<n>%s</n>\nLaus tibi Dómine, Rex ætérnæ glóriæ.' % lt['t'].lstrip('¶ ').split(':')[0]
        pg.append(lt['pg'])
    else:
        la += '\nAllelúia.'
    add(day, H, la, pg)

def invitatory(day, inv, names):
    """the Invitatory with Psalm 94 (pp. 56-57, pdf 134-135: the repetitions as printed there)"""
    it = subst(re.sub(r'^Invitatorium\s+', '', inv['l'][0]).strip(), names)
    it = re.sub(r'\s*Quo dicto.*$', '', it)
    it = re.sub(r':\s*\*', ': *', it)
    full, part = it.replace('* ', '').replace('*', ''), it.split('*')[-1].strip()
    ps94 = PS['94:1']
    L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + it]
    for kind, l in ps94['lines']:
        if kind == 'v': L.append(l)
        elif 'integrum' in l: L.append('<r>Ant.</r> ' + full)
        elif 'altera' in l: L.append('<r>Ant.</r> ' + part[0].upper() + part[1:])
    add(day, 'Matutinum', '\n'.join(L), inv['pg'] + ps94['pages'], note=inv.get('note'))

def hymn_add(day, H, hy, note=None):
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hy['l']), hy['pg'], eye=hy.get('eye', False), note=hy.get('note') or note)

def feria_noct(f, place=1):      # place 2 (Wednesday after Septuagesima, p. 438): the second "IN III NOCTURNO" (p. 117, pdf 195) with its V. "per Annum"
    """the Psalter's Matins of the feria (pp. 4-?): three nocturns of [(psalm key, antiphon, page)] and the versicle "In Festis
    novem Lectionum" (I, II) / "In feriali Officio per Annum et in Festis" (III); Feria IV: the III Nocturn of the I place
    (§ XII.6, p. [22]: "ultimæ tres Antiphonæ cum Psalmis ad Matutinum Feriæ IV ... semper sumuntur de I Loco")"""
    M = SEC[(f, 'mat')]
    idx = [k for k, b in enumerate(M) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])]
    out = []
    for n in range(3):
        a = idx[n]; b = idx[n + 1] if n + 1 < len(idx) else len(M)
        if n == 2 and place == 2: a, b = idx[3], len(M)
        nb = M[a:b]
        pss = A.section_psalms(nb, 'pa')
        vrx = r'^In Festis novem Lectio\s?num' if n < 2 else r'^In feriali Officio per An+um' + ('' if place == 2 else ' et in Festis')
        vi = A.first(nb, vrx)
        vb = nb[nb.index(vi) + 1]
        vt = vb['t']
        if not re.search(r'\sR\. ', vt): vt += ' ' + nb[nb.index(vi) + 2]['t']
        out.append((pss, P([vt], [vb['pg'], vi['pg']])))
    return out

def psalm_add(day, H, k, ant, apg, first_in_hour=False, note=None, en_pre=''):
    la, en, pg, r = A.psalm_rows(k, ant, apg)
    if first_in_hour: la, en = '<h>Psalmi</h>\n' + la, '<h>Psalms</h>\n' + en
    add(day, H, la, pg, note=note, en=en)

def group_psalms(day, H, keys, ant, apg, note=None, pre_note=None, begun=None):
    """psalms said under one antiphon (the minor Hours): the antiphon before the first and after the last (begun: the antiphon
    as the book prints it before the psalms, when it prints only its beginning there)"""
    for n, k in enumerate(keys):
        la, en, pg, r = A.psalm_rows(k)
        if n == 0:
            a0 = begun or ant
            la = '<h>Psalmi</h>\n' + ('<n>%s</n>\n' % pre_note if pre_note else '') + '<r>Ant.</r> %s\n' % a0 + la
            en = '<h>Psalms</h>\n' + ('<n>%s</n>\n' % A.EN_PREP if pre_note else '') + A.english('<r>Ant.</r> ' + a0)[0] + '\n' + en
        if n == len(keys) - 1: la += '\n<r>Ant.</r> ' + ant; en += '\n' + A.english('<r>Ant.</r> ' + ant)[0]
        add(day, H, la, pg + (list(apg) if isinstance(apg, (list, tuple)) else [apg] if apg else []), note=note, en=en)

# ------------------------------------------------------------------ the Matins
def bened9():
    """the nine benedictions of an Office of nine lessons, as printed in the Matins of the I Sunday after the Octave of the
    Epiphany (pp. 389-393, pdf 467-471): "Hæc Benedictio et octo sequentes erunt dicendæ ante Lectiones Matutinarum eo ordine
    quo positæ sunt, quandocumque novem dicuntur Lectiones" (p. 390, pdf 468); before the seventh "Si non sequitur Homilia ...
    Ille nos benedícat ... Si autem sequatur Homilia ... Evangélica léctio" (p. 392, pdf 470)"""
    bl = S.blocks(467, 471)
    out = []
    for b in bl:
        m = re.search(r'Benedictio (.*?) R\. Amen\.', b['t'])
        if not m or b['t'].startswith('¶ Si'): continue
        out.append((m.group(1).replace('Benedictionóne', 'Benedictióne'), b['pg']))     # the reader's slip, p. 389 (pdf 467)
    nh = next(b for b in bl if b['t'].startswith('¶ Si non sequitur Homilia'))
    ho = next(b for b in bl if b['t'].startswith('¶ Si autem sequatur Homilia'))
    seven = {False: (re.search(r'Benedictio (.*?) R\. Amen', nh['t']).group(1), nh['pg']),
             True: (re.search(r'Benedictio (.*?) R\. Amen', ho['t']).group(1), ho['pg'])}
    if len(out) != 8: raise SystemExit('benedictions: %d found' % len(out))
    return out[:6], seven, out[6:]

def bened3():
    """three lessons: the benedictions of the III Nocturn (ruling 16 Dec 2026, Q9 settled), as printed pp. 392-393 (pdf 470-471)"""
    b6, seven, b89 = bened9()
    return seven, b89

def te_deum():
    bl = S.blocks(85, 86)
    i = next(k for k, b in enumerate(bl) if b['t'].startswith('Te Deum laudámus'))
    j = next(k for k, b in enumerate(bl) if b['t'].startswith('Hic nunquam dicitur'))
    L = ['<h>Te Deum</h>']
    for b in bl[i:j + 1]:
        L.append('<n>%s</n>' % b['t'] if b['t'].startswith('Hic ') else b['t'])
    return '\n'.join(L), [b['pg'] for b in bl[i:j + 1]]

PATER = None
def pater_ne_nos():
    b = A.first(S.blocks(467, 467), r'^Post V\. dicto Pater noster secreto')
    t = b['t']
    m = re.match(r'^(.*?alte:)\s*(Et ne nos.*?)\s*R\.\s*(Sed líbera.*)$', t)
    return '<n>%s</n>\n<r>℣.</r> %s\n<r>℟.</r> %s' % (m.group(1), m.group(2), m.group(3)), b['pg']

def lesson_text(les, names=None):
    """a lesson as printed, with the clausula Tu autem (p. 390, pdf 468: "Per hanc clausulam Tu autem, terminantur semper
    Lectiones ...") and R. Deo grátias"""
    lines = [subst(l, names) for l in les['l']]
    last = lines[-1]
    note = None
    if re.search(r'Hæc dicit Dóminus Deus: Convertímini ad me,? et salvi (?:éritis|erítis)\.(\s*R\. Deo grátias\.?)?$', last):          # ("erítis": so p. 218, pdf 296, alone)
        lines[-1] = re.sub(r'\s*R\. Deo grátias\.?$', '', last); lines.append('<r>℟.</r> Deo grátias.')
        note = 'no "Tu autem": "nisi ubi loco Tu autem, erit signatum ut dicatur: Hæc dicit Dóminus Deus, etc." (p. 390, pdf 468)'
    elif re.search(r'Tu autem Dómine miserére nostri\.?\s*R\. Deo grátias\.?$', last):
        lines[-1] = re.sub(r'\s*R\. Deo grátias\.?$', '', last); lines.append('<r>℟.</r> Deo grátias.')
    elif re.search(r'\sTu autem(?: Dómine)?\.$', last):
        # the ruling (lead, v480): a printed "Tu autem." is the book's abbreviation, written out as on p. 21 (pdf 99)
        lines[-1] = re.sub(r'\s*Tu autem(?: Dómine)?\.$', '', last) + ' ' + A.TU; lines.append('<r>℟.</r> Deo grátias.')
        note = '"Tu autem." written out as printed p. 21 (pdf 99), by the ruling on the lessons\' ending'
    else:
        lines[-1] = last + ' ' + A.TU; lines.append('<r>℟.</r> Deo grátias.'); note = A.TU_NOTE
    return lines, note

def matins(day, O, e):
    if O.get('three'): return matins3(day, O, e)
    H = 'Matutinum'
    names = O.get('names')
    opening(day, H, e, matins=True)
    if O.get('inv_rows'): add(day, H, O['inv_rows'][0], O['inv_rows'][1], note=O['inv_rows'][2])
    else: invitatory(day, O['inv'], names)
    hymn_add(day, H, O['hymn_mat'])
    b6, seven, b89 = bened9()
    for n in range(3):
        pss, V = O['noct'][n]
        for i, it in enumerate(pss):
            k, a, apg = it[:3]
            if isinstance(k, dict) and 'keys' in k:      # a psalm a Common prints in full, said from the Psalter's text
                la, en, pg = psrow(k['keys'], a, a)
                if i == 0 and n == 0: la, en = '<h>Psalmi</h>\n' + la, '<h>Psalms</h>\n' + en
                add(day, H, ('<h>Nocturnus %s</h>\n' % ['I', 'II', 'III'][n] if i == 0 else '') + la, pg + list(apg) + k.get('pg', []),
                    note='; '.join(x for x in (k.get('note'), it[3] if len(it) > 3 else None) if x) or None,
                    en=('<h>Nocturn %s</h>\n' % ['I', 'II', 'III'][n] if i == 0 else '') + en)
            elif isinstance(k, dict):       # a psalm named by the Proper / Common, said from the Psalter's printing
                la, en, pg, r = A.psalm_rows(k['key'], a, apg)
                if i == 0 and n == 0: la, en = '<h>Psalmi</h>\n' + la, '<h>Psalms</h>\n' + en
                add(day, H, ('<h>Nocturnus %s</h>\n' % ['I', 'II', 'III'][n] if i == 0 else '') + la, pg + k.get('pg', []), note=k.get('note'),
                    en=('<h>Nocturn %s</h>\n' % ['I', 'II', 'III'][n] if i == 0 else '') + en)
            else:
                la, en, pg, r = A.psalm_rows(k, a, apg)
                add(day, H, ('<h>Nocturnus %s</h>\n' % ['I', 'II', 'III'][n] if i == 0 else '') + la, pg + (pss.note if hasattr(pss, 'note') else []),
                    note=O.get('noct_note'), en=('<h>Nocturn %s</h>\n' % ['I', 'II', 'III'][n] if i == 0 else '') + en)
        add(day, H, '\n'.join(vlines(subst(v_full(V), names))), V['pg'], note=V.get('note') or O.get('noct_note'))
        A.pater_ante_lectionem(day, H)       # SHARED (advent helper, v488): p. 389 (pdf 467), ends "Jube domne benedícere."
        for j in range(3):
            num = 3 * n + j + 1
            les = O['lessons'][num]
            if num == 7:
                hom = any(re.match(r'^(<r>(Homil|Léctio sancti Evang)|In illo témpore)', l) for l in les['l'])
                bt, bp = seven[hom]
            else:
                bt, bp = (b6[num - 1] if num <= 6 else b89[num - 8])
            if O.get('ben9'): bt, bp = O['ben9'][num - 1]
            # p. 390 (pdf 468): "Jube domne benedícere omnibus semper præmittitur Benedictionibus" (before j, iv, vij it ends the row above)
            add(day, H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if j else '') + '%s\n<r>℟.</r> Amen.' % bt, [bp] + ([468] if j else []),
                note='; '.join(x for x in ('the reader\'s slip corrected: Benedictionóne → Benedictióne' if num == 1 else None,
                                           '"Jube domne benedícere" by p. 390 (pdf 468): "omnibus semper præmittitur Benedictionibus"' if j else None) if x) or None)
            lines, tnote = lesson_text(les, names)
            nt = '; '.join(x for x in (les.get('note'), tnote) if x)
            add(day, H, '<h>Lectio %s</h>\n' % ROMN[num] + '\n'.join(lines), les['pg'], eye=les.get('eye', False), note=nt or None)
            r = O['resp'][num]
            add(day, H, '<h>Responsorium %s</h>\n' % ROMN[num] + '\n'.join(A.resp_lines(subst(r['l'][0], names))), r['pg'], note=r.get('note'))
    if e['teDeum']:
        la, pg = te_deum()
        add(day, H, la, pg, note='Te Deum after the ninth responsory: "Canticum ... quod dicendum erit post nonum R." (p. 9, pdf 85); said by %s' % O.get('tedeum_rule', 'the engine'))
    elif O.get('ix_repeat'):
        r = O['resp'][9]
        first = A.resp_lines(subst(r['l'][0], names))[0]
        add(day, H, '<n>%s</n>\n' % O['ix_repeat'][0] + first, r['pg'] + O['ix_repeat'][1], note=O['ix_repeat'][2])
    elif e['cls'] in ('SD', 'S') and e['lessons'] == 9:
        # § XVI.1 (pp. [25]-[26]), for the Semiduplex by § XVII: "Te Deum semper dicatur, nisi a Septuagesima usque ad Dominicam in
        # Ramis Palmarum; et tunc loco ejus nonum Responsorium repetatur usque ad Versum exclusive"
        r = O['resp'][9]
        first = A.resp_lines(subst(r['l'][0], names))[0]
        add(day, H, '<n>Te Deum semper dicatur, nisi a Septuagesima usque ad Dominicam in Ramis Palmarum; et tunc loco ejus nonum Responsorium repetatur usque ad Versum exclusive.</n>\n' + first, r['pg'],
            note='§ XVI.1 (pp. [25]-[26]), for the Semiduplex by § XVII (p. [26]): "Te Deum semper dicatur, nisi a Septuagesima usque ad Dominicam in Ramis Palmarum; et tunc loco ejus nonum Responsorium repetatur usque ad Versum exclusive"')

# ------------------------------------------------------------------ Lauds, the Hours, Vespers
def zach(): return next(k for k, r in PS.items() if r['head'].startswith('Canticum Zachari'))
def magn(): return next(k for k, r in PS.items() if r['head'].startswith('Canticum B. Mari') and r['pages'][0] == 168)

def oratio_add(day, H, O, dv=True):
    o = O['oratio']; t = o['l'][0]
    if dv: t = re.sub(r'^Orémus\.? (?=[A-ZÁÉÍÓÚÆ])', '', t)          # the page's own "Orémus     Oratio" read as one line with the prayer (Tuesday and Wednesday of Holy Week, pp. 534, 536, pdf 612, 614, page images 22 Dec 2026): said once
    la = '<h>Oratio</h>\n' + ('<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' if dv else '') + subst(t, O.get('names'))
    add(day, H, la, o['pg'] + ([149] if dv else []), note=o.get('note'), eye=o.get('eye', False))

def cap_add(day, H, cap, names=None):
    add(day, H, '<h>Capitulum</h>\n' + '\n'.join(subst(l, names) for l in cap['l']), cap['pg'], note=cap.get('note'), eye=cap.get('eye', False))

def v_add(day, H, V, names=None):
    add(day, H, '\n'.join(vlines(subst(v_full(V), names))), V['pg'], note=V.get('note'))

def cant_add(day, H, which, ant, names=None):
    k = zach() if which == 'B' else magn()
    a = subst(ant_of(ant['l'][0]), names)
    la, en, pg, r = A.psalm_rows(k, a, None)
    head = '<h>Canticum: %s</h>\n' % ('Benedictus' if which == 'B' else 'Magnificat')
    add(day, H, head + la, pg + ant['pg'], note=ant.get('note'), en=head.replace('Canticum', 'Canticle') + en)

def lauds(day, O, e, f):
    H = 'Laudes'
    al = O['ante_laudes']
    add(day, H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vlines(subst(re.sub(r'^Ante Laudes\.?\s*', '', al['l'][0]), O.get('names')))), al['pg'], note=al.get('note'))
    opening(day, H, e)
    lp = O.get('laud_items') or O['laud_psalms']          # [(key, antiphon, page(s)[, note])]
    if O.get('laud_one'): one_ant_psalms(day, H, [it[0] for it in lp], O['laud_one'][0], O['laud_one'][1], note=O.get('laud_note')); lp = []
    for n, it in enumerate(lp):
        k, a, apg = it[:3]
        la, en, pg, r = A.psalm_rows(k, a, apg if not isinstance(apg, list) else None)
        if isinstance(apg, list): pg = pg + apg
        nt_ = '; '.join(x for x in ((O.get('laud_note') if n == 0 or not O.get('laud_items') else None), it[3] if len(it) > 3 else None) if x)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en), note=nt_ or None)
    cap_add(day, H, O['laud_cap'], O.get('names'))
    hymn_add(day, H, O['laud_hymn'])
    v_add(day, H, O['laud_V'], O.get('names'))
    cant_add(day, H, 'B', O['bened'], O.get('names'))
    oratio_add(day, H, O)
    for m in O.get('mem_laud', []): memoria_add(day, H, m)
    A.conclusion(day, H)

def sec_hour(f, hk):
    """the Psalter's section of a minor Hour; Monday's None, whose heading "AD NONAM Hymnus" (p. 81, pdf 159) the reader took for
    text, is split off Sext there (h2d, 16 Dec 2026)"""
    if f == 'f2' and hk in ('sext', 'non') and (f, 'non') not in SEC:
        Q = SEC[(f, 'sext')]
        i = next(k for k, b in enumerate(Q) if re.match(r'^AD NONAM\b', b['t']))
        return Q[:i] if hk == 'sext' else Q[i:]
    return SEC[(f, hk)]

def feria_hour(f, hk):
    """the psalms of a minor Hour of the feria and the antiphon 'Per Annum' printed with them"""
    Q = sec_hour(f, hk)
    pss = A.section_psalms(Q, 'pa')
    return [k for k, _, _ in pss], pss[-1][1], pss[-1][2]

def confiteor_prime(day, H):
    """the Confíteor at Prime when there are no Preces (p. 396, pdf 474: "Confíteor in Prima semper dicatur, nisi in Triduo ante Pascha")"""
    D = SEC[('dom', 'prim')]
    cb = A.blocks_between(D, r'^Deinde, nisi Preces dicendæ fuerint', r'^¶ Quando autem Frater solus')
    L = []
    for b in cb:
        t = b['t']
        if re.match(r'^(Deinde|Chorus|Respondeat|Postea|Quo finito)', t): L.append('<n>%s</n>' % t)
        else: L += [t] if 'R. Amen' not in t else [re.sub(r'\s*R\. Amen\.$', '', t), '<r>℟.</r> Amen.']
    L = [re.sub(r'^Respondeat Prælat\.: Amen\.$', '<r>℟.</r> Amen.', re.sub(r'^<n>(Respondeat Prælat\.: Amen\.)</n>$', r'\1', l)) for l in L]
    add(day, H, '<h>Confiteor</h>\n' + '\n'.join(L), [b['pg'] for b in cb], note='"Deinde, nisi Preces dicendæ fuerint, subditur a Prælato" (p. 32, pdf 108); the Confíteor said by the brother alone (p. 33, pdf 109) not shown')

def prime(day, O, e, f):
    H = 'Prima'
    opening(day, H, e)
    D = SEC[('dom', 'prim')]
    P_ = SEC[(f, 'prim')]
    hy = A.blocks_between(P_, r'^(AD PRIMAM )?Hymnus$', r'^Psalm|^P\w*lmus')
    ae = next((k for k, b in enumerate(hy) if k and re.search(r'Amen\.?$', b['t'])), None)
    if ae is not None: hy = hy[:ae + 1]        # the hymn to its Amen: not the rubrics printed after it (p. 22, pdf 100)
    hl, hp = A.lines_of(hy[1:])
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    keys, ant, apg = O['prime_psalms']
    group_psalms(day, H, keys, ant, apg, note=O.get('prime_note'), pre_note=O.get('prime_pre'), begun=O.get('prime_begun'))
    cap = A.first(D, r'^Capitulum I Tim'); capt = D[D.index(cap) + 1]
    rub = A.first(D, r'^¶ Capitulum Regi sæculórum dicatur ad Primam')
    add(day, H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), re.sub(r'\s*R\. Deo grátias\.$', '', capt['t'])) + '\n<r>℟.</r> Deo grátias.',
        [cap['pg'], capt['pg'], rub['pg']], note='"Capitulum Regi sæculórum dicatur ad Primam omnibus Dominicis et Festis etiam trium Lectionum" (p. 32, pdf 108)')
    rr = A.first(D, r'^R\. Jesu Christe Fili Dei vivi')
    if O.get('prime_allel'):
        add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(prime_allel(rr))), [rr['pg'], 421],
            note='with the double Allelúia: § XIX.2 (p. [27]) "Responsoria Horarum ... dicuntur cum duplici Alleluia, præterquam a Septuagesima usque ad Pascha", § XX.1; Prime\'s R. in the form printed with the double Allelúia on p. 343 (pdf 421, read on the page image): "R. Jesu Christe, Fili Dei vivi, miserére nobis, * Allelúia, allelúia. Jesu Christe. V. Qui natus es de Vírgine María. Allelúia. Glória. Jesu Christe.", with the V. Qui sedes of p. 30 (pdf 108): "V. Qui sedes cum R. Jesu Christe semper dicatur, nisi alius V. sit notatus"')
    else: add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(rr['t'])), [rr['pg']])
    vx = A.first(D, r'^V\. Exsúrge')
    add(day, H, '\n'.join(A.vr(vx['t'])), [vx['pg']])
    if e['preces']['prima']:
        pr = A.blocks_between(D, r'^MODUS DICENDI PRECES AD PRIMAM', r'^¶ Si dictum fuerit')
        pl_, pp = A.lines_of(pr[1:])
        add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Dicto|Deinde)', l) else l for l in pl_), pp)
    else:
        confiteor_prime(day, H)
    ob = A.blocks_between(D, r'^Orémus Oratio', r'^Dóminus vobíscum')
    ol, op = A.lines_of(ob[1:])
    rub2 = A.first(D, r'^¶ Si dictum fuerit Capitulum Regi')
    add(day, H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ' '.join(ol), op + [rub2['pg']],
        note='"Si dictum fuerit Capitulum Regi sæculórum, dicatur Oratio In hac hora, ut supra" (p. 33, pdf 109)')
    A.conclusion(day, H, terminandi=False)
    pretiosa(day, O, e)

def prime_allel(rr):
    """R. Jesu Christe with the double Allelúia as p. 343 (pdf 421) prints it, with the V. of p. 30 (Qui sedes ad déxteram Patris)"""
    m = re.search(r'V\. (Qui sedes ad déxteram Patris)\.', rr['t'])
    if not m: raise SystemExit('Prime: V. Qui sedes not read: %r' % rr['t'])
    return 'R. Jesu Christe, Fili Dei vivi, miserére nobis, * Allelúia, allelúia. Jesu Christe. V. %s. Allelúia. Glória. Jesu Christe.' % m.group(1)

def compline24(day, e, fc):
    """the shared compline(); with the Sunday's psalms it is given the Sunday's section only to the end of Psalm 133, so that the
    Nunc dimíttis (printed further on) is not counted among the psalms and the antiphon over them is "Extra Tempus Paschale: Ant.
    Miserére mihi, Dómine" (p. 50, pdf 128), not the Nunc dimíttis's "Salva nos" (shared fix asked of assemble24.compline)"""
    if octave_of(day.date) == 'Nativitas':          # p. 271 (pdf 349)
        import proper24 as PZ; return PZ.nat_compline(day)
    if fc != 'dom': return A.compline(day, SEC, e, fc)
    C = SEC[('dom', 'comp')]
    k = next(i for i, b in enumerate(C) if b['t'].startswith('Capitulum Jer'))
    sec2 = dict(SEC); sec2[('domc', 'comp')] = C[:k]
    return A.compline(day, sec2, e, 'domc')

def pretiosa(day, O, e):
    H = 'Prima'
    PR = SEC[('dom', 'pret')]
    pb = A.blocks_between(PR, r'^Finitis quæ de Martyrologio', r'^Postea dicto Jube')
    pl_, pp = A.lines_of(pb)
    add(day, H, '<h>Ad Pretiosa</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Finitis|Hic |Deinde|Oratio absque)', l) else l for l in pl_), pp)
    jb = A.first(PR, r'^Postea dicto Jube Domne')
    ev = O.get('pretiosa')            # 'regula' on ferias; else the Gospel of the feast or Sunday
    if ev == 'regula395':             # a feast of three lessons (h2d): below the Simplex, so the Rule is read
        rub = A.first(S.blocks(473, 473), r'^¶ De Evangelio occurrente')
        cv = re.search(r'Ceteris vero diebus legendum est de Regula\.', rub['t'])
        reg = A.first(PR, r'^¶ Si vero de Regula')
        if cv is None or reg is None: raise SystemExit('%s Pretiosa: the rule of p. 395 not read' % day.date)
        add(day, H, '<n>%s</n>\n<n>%s</n>' % (cv.group(0), reg['t']), [rub['pg'], reg['pg']],
            note='p. 395 (pdf 473): "¶ De Evangelio occurrente legendum est omnibus diebus Dominicis, et festis Simplicibus et supra ... Ceteris vero diebus legendum est de Regula"; the feast of three lessons ranks below the Simplex, § XIII.1 (p. [24]): "alia dicuntur trium Lectionum, alia Simplicia, alia Semiduplicia ..."')
        A.pretiosa_regula(day, H)
    elif ev == 'regula':
        reg = A.first(PR, r'^¶ Si vero de Regula')
        add(day, H, '<n>%s</n>\n<n>%s</n>' % (O['pretiosa_rub'][0], reg['t']), [O['pretiosa_rub'][1], reg['pg']])
        prep(day, H, 'Lectio de Regula', 'the reading of the Rule is not printed in the Breviary')
    else:
        rub = A.first(S.blocks(473, 473), r'^¶ De Evangelio occurrente')
        m = re.match(r'^(.*?)(Divínum auxílium máneat semper nobíscum\.) R\. Amen\.$', jb['t'])
        add(day, H, '<n>%s</n>\nJube domne benedícere.\n%s\n<r>℟.</r> Amen.' % (m.group(1).strip(), m.group(2)), [jb['pg'], rub['pg']],
            note='"De Evangelio occurrente legendum est omnibus diebus Dominicis, et festis Simplicibus et supra" (p. 395, pdf 473)')
        if isinstance(ev, dict):
            lines, tn = lesson_text(ev)
            add(day, H, '<h>Evangelium</h>\n' + '\n'.join(lines), ev['pg'], note=ev.get('note'))
        else:
            # the Gospel of the feast is not printed in the Proper of the Saints: p. 21 (pdf 99) "Fratres qui extra Chorum aut
            # Capitulum sunt, si Evangelium proprium in promptu non habuerint, dicant: Secúndum Joánnem. Cap 1 In princípio ..."
            # (the lead, 17 Dec 2026)
            PR2 = S.blocks(99, 99)
            fr = A.first(PR2, r'^¶ Fratres qui extra Chorum'); sj = A.first(PR2, r'^Secúndum Joánnem'); ip = A.first(PR2, r'^In princípio erat Verbum')
            t = re.sub(r'\s*R\. Deo grátias\.$', '', ip['t'])
            add(day, H, '<h>Evangelium</h>\n<n>%s</n>\n<r>%s</r>\n%s\n<r>℟.</r> Deo grátias.' % (fr['t'].lstrip('¶ '), sj['t'], t), [fr['pg'], sj['pg'], ip['pg'], rub['pg']],
                note='"semper legatur de Evangelio festi" (p. 395, pdf 473); the Gospel of the feast is not printed in the Breviary, so the text the book gives for this case, p. 21 (pdf 99)')
    eb = A.blocks_between(PR, r'^Finita Lectione dicatur', r'^Psalmus 116')
    el, ep = A.lines_of(eb)
    add(day, H, '\n'.join(('<n>%s</n>' % l) if l.startswith('Finita') else l for l in el), ep)
    for k, a, apg in A.section_psalms(PR, 'pa'):
        la, en, pg, r = A.psalm_rows(k)
        add(day, H, la, pg, en=en)
    fb = A.blocks_between(PR, r'^V\. Osténde nobis', r'^Fidélium ánimæ', incl_end=True)
    fl = []
    for b in fb:
        t = b['t']
        if t.startswith('Si non sequatur'): fl.append('<n>%s</n>' % t)
        elif t.startswith('Orémus'): fl.append('Orémus.')
        elif re.match(r'^(V\.|Dóminus vobíscum)', t): fl += A.vr(t if t.startswith('V.') else 'V. ' + t)
        elif t.startswith('Fidélium'): fl += A.vr('V. ' + t)
        else: fl.append(t)
    add(day, H, '\n'.join(fl), [b['pg'] for b in fb])
    anniversary(day)

def anniversary_on(date):
    """the four Anniversaries of the Order (Kalendarium: 4 Febr., 12 Jul., 5 Sept., 10 Nov.): "Tale Anniversarium quodlibet eo die, quo positum est in Kalendario, debet celebrari: nisi in
    illo die occurrerit Dominica, aut Festum de præcepto, vel Totum Duplex I aut II classis, vel Feria, Vigilia et Octava privilegiata; quo in casu Anniversarium transfertur in sequentem diem
    similiter non impeditam" (Officium Defunctorum, p. 146*, pdf 2044)"""
    for md in ('02-04', '07-12', '09-05', '11-10'):
        d = datetime.date.fromisoformat(date[:5] + md)
        while (lambda x: x['cls'] in ('TD1', 'TD2', 'FERP', 'SUN', 'SUN1', 'SUN2', 'DEF') or x['kind'] == 'octave' and re.match(r'(Dec25|Epi|Pasc0|Asc|Pent0|CorpusChristi|SCJ)', str(x['octaveOf'])))(eng(d.isoformat())): d += datetime.timedelta(1)
        if d.isoformat() == date: return True
    return False
def anniversary(day):
    """the Pretiosa on the day of an Anniversary: "¶ Si recitatum fuerit Anniversarium, dicto Ps. De profúndis, V. A porta inferi, Dominus vobiscum, Oremus, ut supra, sequitur Oratio: Deus
    indulgentiárum Dómine ... Requiéscant in pace. R. Amen." (p. 22, pdf 100, read on the page image 22 Dec 2026); "ut supra": "Psalmus 129. De profúndis (ut in Psalterio ad Vesperas Feriæ
    quartæ), cum Versu Réquiem ætérnam, et in fine V. A porta ínferi. R. Erue Dómine ánimas eórum. Dóminus vobíscum. R. Et cum spíritu tuo. Orémus" (pp. 21-22, pdf 99-100)"""
    if not anniversary_on(day.date): return
    H = 'Prima'; bl = S.blocks(99, 100); r = A.first(bl, r'^¶ Si recitatum fuerit Anniversarium'); o = A.first(bl, r'^Deus indulgentiárum Dómine')
    if r is None or o is None: raise SystemExit('%s: the Pretiosa of the Anniversary (p. 22) not read' % day.date)
    rq = next(b for b in blocks(2045, 2045) if b['t'].startswith('Réquiem ætérnam dona eis')); rt = re.sub(r'\s*¶.*$', '', re.sub(r'\s+', ' ', rq['t']))
    k = next(k for k, x in PS.items() if x.get('head') == 'Psalmus 129'); la, en, pg, _ = A.psalm_rows(k)
    L, E = la.split('\n'), en.split('\n'); i = next(n for n, l in enumerate(L) if l.startswith('Glória Patri'))
    add(day, H, '<h>In Anniversario Defunctorum</h>\n<n>%s</n>\n' % re.sub(r'\s+', ' ', r['t']).lstrip('¶ ').replace(', ut supra,', ',') + '\n'.join(L[:i] + [rt]), [r['pg'], rq['pg']] + list(pg), note='"%s" (p. 22, pdf 100): the pieces named "ut supra" printed out' % re.sub(r'\s+', ' ', r['t']).lstrip('¶ '),
        en='<h>On the Anniversary of the Dead</h>\n<n>If the Anniversary has been recited: after the psalm De profundis, ℣. From the gates of hell, The Lord be with you, Let us pray, there follows the Prayer:</n>\n'
           + '\n'.join(E[:i] + ['Eternal rest give to them, O Lord; * and let perpetual light shine upon them.']))
    add(day, H, '<r>℣.</r> A porta ínferi.\n<r>℟.</r> Erue Dómine ánimas eórum.\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n%s\n<r>℟.</r> Amen.\nRequiéscant in pace.\n<r>℟.</r> Amen.' % re.sub(r'\s*R\. Amen\.$', '', re.sub(r'\s+', ' ', o['t'])),
        [99, o['pg']])

def litany_on(date):
    """'marci' | 'rog' | None: "in triduo Rogationum et die 25 Aprilis Litaniæ Sanctorum dicantur etiam extra Chorum, et non anticipentur die præcedenti. Quod si die 25 Aprilis occurrat Pascha,
    Litaniæ transferantur in Feriam III sequentem" (§ XXXIX n. 2, p. [47], pdf 67)"""
    import season24 as SZ
    d = datetime.date.fromisoformat(date); es = SZ.easter(d.year); n = (d - es).days
    if 36 <= n <= 38: return 'rog'
    return 'marci' if (es.isoformat()[5:] == '04-25' and n == 2) or (date[5:] == '04-25' and n) else None
def litany(day):
    """the Litany of the Saints, set after the Pretiosa, where the book has its rubric on S. Mark's day: "Hodie qui non intersunt Choro privatim dicant Litanias SS. cum Psalmo, VV. et Orationibus,
    pag. 169*, etiam si hoc Festum transferatur in aliam diem" (p. 1242, pdf 1320); "¶ Triduo sequenti qui non intersunt Choro, privatim dicant Litanias cum Ps. VV. et Orationibus pag. 169*, quæ
    anticipari nequeunt de sero" (p. 651, pdf 729); the text pp. 169*-173* (pdf 2067-2071): litany24.json; all read on the page images 22 Dec 2026 (rub54 no. 16, part54a B14, part54c B2)"""
    w = litany_on(day.date)
    if not w: return
    H = 'Prima'; J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'litany24.json'), encoding='utf-8'))
    pg, rx = (1320, r'^Hodie qui non intersunt Choro privatim dicant Litanias') if w == 'marci' else (729, r'^¶ Triduo sequenti qui non intersunt Choro')
    r = re.sub(r'\s+', ' ', A.first(blocks(pg, pg), rx)['t']).lstrip('¶ ')
    if w == 'marci':          # the three rubrics of the page (Joseph, 22 Dec 2026: nothing is left out)
        o = [re.sub(r'\s+', ' ', A.first(blocks(1320, 1320), y)['t']) for y in (r'^Litaniæ in Choro dicendæ sunt', r'^Si Litaniæ occurrant in die Paschæ')]
        la = '<n>%s</n>\n<n>%s</n>\n<n>%s</n>\n<n>%s</n>' % (re.sub(r', pag\. 169\*, etiam ', ', etiam ', r), o[0], J['rubric'][0], o[1])
        en = '\n'.join('<n>%s</n>' % x for x in ('To-day those who are not present in Choir say privately the Litany of the Saints with the Psalm, the ℣℣. and the Prayers, even if this Feast is transferred to another day.',
              'In Choir the Litany is to be said before the conventual Mass, whether of the Rogations or of the Feast, according to the Rubrics. Privately it cannot be anticipated in the evening.', J['rubric'][1], 'If the Litany falls on Easter day, it is transferred to the Tuesday following.'))
    else: la, en = '<n>%s</n>' % J['rubric'][0], '<n>%s</n>' % J['rubric'][1]          # the rubric of p. 169*, for the Rogations too; "Triduo sequenti ..." stands where the book prints it, at the end of the Sunday (paschal24)
    n_ = '"%s" (%s); § XXXIX n. 2 (p. [47], pdf 67)' % (r, cite([pg], False))
    two = lambda k: ('\n'.join(x[0] for x in J[k]), '\n'.join(x[1] for x in J[k]))
    a, b = two('litany'); add(day, H, '<h>Litaniæ Sanctorum</h>\n%s\n%s' % (la, a), [2067, 2068, 2069, 2070], eye=True, note=n_, en='<h>Litany of the Saints</h>\n%s\n%s' % (en, b))
    k = next(k for k, x in PS.items() if x.get('head') == 'Psalmus 69'); a, b, pp, _ = A.psalm_rows(k); add(day, H, a, [2070] + list(pp), en=b)
    a, b = two('versicles'); add(day, H, a, [2070], eye=True, en=b)
    a, b = two('prayers'); add(day, H, '<h>Oratio</h>\n' + a, [2070, 2071], eye=True, en='<h>Prayer</h>\n' + b)

HOURS = (('Tertia', 'tert'), ('Sexta', 'sext'), ('Nona', 'non'))
def minor(day, O, e, f):
    HYM = {'tert': ('dom', 'tert'), 'sext': ('dom', 'sext'), 'non': ('dom', 'non')}
    for H, hk in HOURS:
        opening(day, H, e)
        hb = A.blocks_between(SEC[HYM[hk]], r'^(AD \w+ )?Hymnus$', r'(^|\s)Amen\.?$', incl_end=True)
        hl, hp = A.lines_of(hb[1:])
        hl[0] = re.sub(r'^R ector\b', 'Rector', hl[0])
        if hl[-1] == 'Amen': hl[-1] = 'Amen.'
        add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
        keys, ant, apg = O['hour_psalms'][hk]
        group_psalms(day, H, keys, ant, apg, note=O.get('hour_note'))
        h = O['hours'][hk]
        cap_add(day, H, h['cap'], O.get('names'))
        rl = A.resp_lines(subst(h['rbr']['l'][0], O.get('names')))
        if h.get('rub'): rl = rl[:1] + ['<n>%s</n>' % h['rub']] + rl[1:]
        add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(rl), h['rbr']['pg'], note=h['rbr'].get('note'))
        v_add(day, H, h['V'], O.get('names'))
        oratio_add(day, H, O)
        A.conclusion(day, H)

def vespers(day, e, f, psal, VO, mems):
    """psal: [(key, antiphon, page)] of the psalms (with their note); VO: the Office from the chapter on (cap, resp, hymn, V,
    magn, oratio, names)"""
    H = 'Vespera'
    opening(day, H, e)
    keys, note = psal
    for n, (k, a, apg) in enumerate(keys):
        if a is None: continue
        la, en, pg, r = A.psalm_rows(k, a, apg)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en), note=note)
    cap_add(day, H, noted(VO['cap'], VO.get('divide')) if VO.get('divide') else VO['cap'], VO.get('names'))
    if VO.get('resp'):
        add(day, H, '<h>Responsorium</h>\n' + '\n'.join(A.resp_lines(subst(VO['resp']['l'][0], VO.get('names')))), VO['resp']['pg'], note=VO['resp'].get('note'))
    hymn_add(day, H, VO['hymn'])
    v_add(day, H, VO['V'], VO.get('names'))
    cant_add(day, H, 'M', VO['magn'], VO.get('names'))
    oratio_add(day, H, VO)
    for m in mems: memoria_add(day, H, m)
    A.conclusion(day, H)

def memoria_add(day, H, m):
    memoria_row(day, H, m)
    if m.get('plur') and not m.get('missing'):          # several of one Common, or beside an Office of the same Common: § XXXII.7 (settle_mems)
        if not hasattr(day, 'plur'): day.plur = {}
        day.plur.setdefault(H, []).append({'m': m, 'i': len(day.h[H]) - 1, 'now': (m['ant']['l'], m['V']['l'], m.get('note'))}); settle_mems(day, H)

def memoria_row(day, H, m):
    """m: {'title', 'ant': piece, 'V': piece, 'oratio': piece, 'names', 'note'} or {'title', 'missing': why}"""
    if m.get('missing'):
        prep(day, H, 'Memoria ' + m['title'], m['missing'], m.get('pg', ()), m.get('note')); return
    nm = m.get('names')
    a = subst(ant_of(m['ant']['l'][0]), nm)
    v = vlines(subst(v_full(m['V']), nm))
    if nm is None and re.search(r'\bN\.', a + ' '.join(v) + m['oratio']['l'][0]):
        prep(day, H, 'Memoria ' + m['title'], 'not yet built from the 1924 pages: the Common prints N. and no name is printed with the prayer', m.get('pg', ()), None); return
    la = '<h>Memoria %s</h>\n<r>Ant.</r> %s\n%s\nOrémus.\n%s' % (m['title'], a, '\n'.join(v), subst(m['oratio']['l'][0], nm))
    notes = [x for x in (m.get('note'), m['ant'].get('note'), m['V'].get('note'), m['oratio'].get('note')) if x]
    add(day, H, la, m['ant']['pg'] + m['V']['pg'] + m['oratio']['pg'], note='; '.join(notes) or None, eye=m.get('eye', False))

# ------------------------------------------------------------------ the Commons
def noted(p, note):
    if p is None: return None
    q = dict(p); q['note'] = (q['note'] + '; ' if q.get('note') else '') + note if note else q.get('note'); return q

def laud_ants(part):
    """the five antiphons "AD LAUDES ET PER HORAS ANTIPHONÆ" (1. ... 5.), each with the blocks that continue it"""
    out = []
    for i, b in enumerate(part):
        if re.match(r'^[1-5I]\.\s', b['t']):
            rb = run_on(part, i, stop=STOP)
            t = re.sub(r'^[1-5I]\.\s*', '', join_blocks(rb))
            t = re.sub(r'\s*Psalm(us .*|i ut in .*)$', '', t)
            out.append(P([t], [x['pg'] for x in rb]))
    return out

def common(u, label):
    """the standard pieces of a Common (u = parts), each noted with the Common's name"""
    C = {'label': label}
    def g(k, v):
        if v is not None: C[k] = noted(v, None)
    v1 = u.get('v1', [])
    g('v1_ant', piece_after(v1, r'[Ss]uper Psalmos Ant', strip=r'^.*?[Ss]uper Psalmos Ant\.?\s*'))
    g('v1_cap', piece_cap(v1)); g('v1_hymn', piece_hymn(v1)); g('v1_V', piece_after(v1, r'^(V|X)\. ')); g('v1_magn', piece_after(v1, r'^Ad Magn[ií]ficat'))
    if v1:
        r = piece_after(v1, r'^R\. ', stop=r'^(Hymnus|V\.|Ad |Oratio|¶)')
        if r: C['v1_resp'] = r
    for part in ('v1', 'head', 'mat'):
        if part in u and 'oratio' not in C:
            o = piece_oratio(u[part])
            if o: C['oratio'] = o
    if 'mat' in u:
        g('inv', piece_after(u['mat'], r'^Invitatorium'))
        hy = piece_hymn(u['mat'])
        if hy and not hy.get('cue'): C['mat_hymn'] = hy
    C['L'] = {}; C['R'] = {}
    for n, part in enumerate(('n1', 'n2', 'n3')):
        if part not in u: continue
        try:
            for x in nlessons(u[part], 3 * n + 1): C["L"][3 * n + ROMN_I[x["n"]] + 1] = x
        except SystemExit: pass
        for k, v in nresps(u[part], 3 * n + 1).items(): C['R'][k] = v
        al = piece_after(u[part], r'^Ante Laudes')
        if al: C['ante_laudes'] = al
    if 'laud' in u:
        la = laud_ants(u['laud'])
        if len(la) == 5: C['laud_ants'] = la
        g('laud_cap', piece_cap(u['laud'])); g('laud_hymn', piece_hymn(u['laud'])); g('laud_V', piece_after(u['laud'], r'^(V|X)\. '))
        g('bened', piece_after(u['laud'], r'^Ad Benedictus'))
    for hk in ('tert', 'sext', 'non'):
        if hk in u:
            C[hk] = {'cap': piece_cap(u[hk]), 'rbr': piece_after(u[hk], r'^R\. '), 'V': piece_after(u[hk], r'^(V|X)\. ')}
    if 'v2' in u:
        g('v2_magn', piece_after(u['v2'], r'^Ad Magn[ií]ficat'))
        a = [b for b in u['v2'] if re.match(r'^(Super Psalmos )?Ant\.', b['t'])]
        if a: C['v2_ant'] = P([ant_of(a[0]['t'])], [a[0]['pg']])
        c = piece_cap(u['v2'])
        if c and not c.get('cue'): C['v2_cap'] = c
    return C
ROMI = {'j': 1, 'i': 1, 'ij': 2, 'ii': 2, 'iij': 3, 'iii': 3, 'iv': 4, 'v': 5, 'vj': 6, 'vi': 6, 'vij': 7, 'vii': 7, 'viij': 8, 'viii': 8, 'ix': 9}
ROMN_I = {'j': 0, 'ij': 1, 'iij': 2, 'iv': 0, 'v': 1, 'vj': 2, 'vij': 0, 'viij': 1, 'ix': 2}

_C = {}
def CP():
    """Commune unius Confessoris Pontificis, pp. 75*-87* (pdf 1975-1987)"""
    if 'CP' in _C: return _C['CP']
    u = parts(seg(1975, 1987, r'^COMMUNE UNIUS CONFESSORIS PONTIFICIS', r'^IN FESTO TRIUM LECTIONUM'))
    C = common(u, 'Commune unius Confessoris Pontificis')
    v1 = u['v1']
    i = find(v1, r'^¶ Si in aliquo die celebretur Officium alicujus Confessoris')
    var = []
    for b in v1[i + 1:]:
        if re.match(r'^Ob sacrum cujus', b['t']): break
        var.append(b)
    full = C['v1_hymn']['l']
    k = next(n for n, l in enumerate(full) if l.startswith('Ob sacrum cujus'))
    C['v1_hymn_nn'] = P([b['t'].rstrip(',') if n == 0 else b['t'] for n, b in enumerate(var)] + full[k:], [v1[i]['pg']] + [b['pg'] for b in var] + C['v1_hymn']['pg'],
                        note='"Si in aliquo die celebretur Officium alicujus Confessoris, et non sit natalis ipsius, præfatus Hymnus ita inchoetur: Iste Conféssor Dómini sacrátus / Sóbrius, castus fuit et quiétus, / Vita dum præsens vegetávit ejus / Córporis artus. / Ob sacrum cujus, etc., ut supra" (p. 75*, pdf 1975; read on the page image)')
    C['tert']['cap'] = C['laud_cap']
    C['v2_cap'] = C['v1_cap']; C['v2_hymn'] = C['v1_hymn']; C['v2_V'] = C['v1_V']
    _C['CP'] = C
    return C

def DOC():
    """Commune unius Doctoris, pp. 88*-90* (pdf 1988-1991): "Omnia fiant ut in Communi unius Confessoris Pontificis, pag. 75* et
    sequentibus, præter hic notata" (p. 88*)"""
    u = parts(seg(1988, 1991, r'^UNIUS DOCTORIS', r'^COMMUNE UNIUS CONFESSORIS NON'))
    return common(u, 'Commune unius Doctoris')

def CNP():
    """Commune unius Confessoris non Pontificis, pp. 91*-96*: "Omnia fiant ut in Communi unius Confessoris Pontificis pag. 75*
    et sequentibus, præter hic posita" (p. 91*)"""
    u = parts(seg(1991, 1997, r'^COMMUNE UNIUS CONFESSORIS NON PONTIFICIS', r'^¶? ?Aliud Evangelium'))
    return common(u, 'Commune unius Confessoris non Pontificis')

def MP():
    """Commune unius Martyris Pontificis, pp. 42*-52* (pdf 1942-1952)"""
    if 'MP' in _C: return _C['MP']
    u = parts(seg(1942, 1953, r'^COMMUNE UNIUS MARTYRIS PONTIFICIS', r'^IN FESTO$|^IN FESTO TRIUM'))
    C = common(u, 'Commune unius Martyris Pontificis')
    C['tert']['cap'] = C['laud_cap']
    _C['MP'] = C
    return C

def MNP():
    """Commune unius Martyris non Pontificis, pp. 53*-57* (pdf 1953-1957)"""
    u = parts(seg(1953, 1957, r'^UNIUS MARTYRIS$', r'^¶? ?Aliud Evangelium'))
    return common(u, 'Commune unius Martyris non Pontificis')

# ------------------------------------------------------------------ the Proper of the Time (lessons of the I Nocturn on feasts)
def week1_feria(name):
    """a feria of the week after the I Sunday after the Octave of the Epiphany (pp. 398-406, pdf 476-484)"""
    nxt = {'FERIA SECUNDA': 'FERIA TERTIA', 'FERIA TERTIA': 'FERIA QUARTA', 'FERIA QUARTA': 'FERIA QUINTA', 'FERIA QUINTA': 'FERIA SEXTA',
           'FERIA SEXTA': 'SABBATO', 'SABBATO': 'DOMINICA SECUNDA'}[name]
    return seg(476, 485, r'^%s$' % name, r'^%s' % nxt)

FER_NAME = {'f2': 'FERIA SECUNDA', 'f3': 'FERIA TERTIA', 'f4': 'FERIA QUARTA', 'f5': 'FERIA QUINTA', 'f6': 'FERIA SEXTA', 'sab': 'SABBATO'}
RUB460 = ('"Quando in Festis infra hanc hebdomadam in I Nocturno dicendæ sunt Lectiones de Feria, Responsoria sumuntur ex hebdomada '
          'sequenti secundum ordinem Feriarum" (p. 382, pdf 460)')

def wd(date):
    return A.FERIA[datetime.date.fromisoformat(date).weekday()]

def common_names(**kw): return kw

def mem_conf_order(hour, n):
    """the antiphon and versicle of the n-th (0-based) of several Memoriae of Confessors (pp. 76*, 84*, 87*): which entry of
    the printed list"""
    raise NotImplementedError

# ------------------------------------------------------------------ assembling a day
def vespers_any(day, e, f, VESP):
    """the Vespers of the kind vesp_of() gives"""
    date = day.date
    if VESP[0] == 'circ':
        import proper24 as PZ
        PZ.vespers1_circ(day)          # the I Vespers of the Circumcision and its Compline
    elif VESP[0] == 'fer':          # neither Office has these Vespers (§ XV.1, § XXI.2, pp. [25], [27]): the feria's
        import tempora24 as TZ
        TZ.vespers_feria(day, e, f, TZ.feria_col(date), date)
    elif VESP[0] == 'big': vespers_big(day, e, VESP[1], VESP[2])
    elif VESP[0] == 'sun': vespers_sunday(day, e, VESP[1], VESP[2])
    else: vespers(day, e, f, *VESP)

def build(date, e, O, VESP):
    """O: the Office of the day (Matins to None); VESP: (psalms, Office from the chapter, memoriae)"""
    f = wd(date)
    day = A.Day(date, e)
    if (e.get('inSolemnOctave') or octave_of(date) == 'Nativitas') and e['cls'] in ('D', 'SD', 'S') and e['season'] not in SEPT and not O.get('prime_allel'):
        # (Claude, 17 Dec 2026) § XXVI.2 (p. [30], pdf 50): "Responsoria Horarum dicuntur quotidie (extra Septuagesimam) cum
        # Alleluia; quod etiam servetur in Festis Duplicibus, et in Octavis aut Festis Simplicibus, infra Octavas Solemnes occurrentibus"
        nt = '§ XXVI.2 (p. [30], pdf 50): "Responsoria Horarum dicuntur quotidie (extra Septuagesimam) cum Alleluia; quod etiam servetur in Festis Duplicibus ... infra Octavas Solemnes occurrentibus"'
        O = dict(O, prime_allel=True, hours={hk: (dict(h, rbr=ber_piece(h['rbr'], nt)) if 'Allelúia' not in h['rbr']['l'][0] else h) for hk, h in O['hours'].items()})
    matins(day, O, e)
    lauds(day, O, e, f)
    prime(day, O, e, f)
    minor(day, O, e, f)
    vespers_any(day, e, f, VESP)
    fc = 'dom' if e['completorium']['psalms'] == 'dom' else f
    if 'Completorium' not in day.h: compline24(day, e, fc)
    for q in O.get('questions', []) + VESP[1].get('questions', []): day.question(*q[:4], **(q[4] if len(q) > 4 else {}))
    return day

def feria_psalms_hours(f):
    return {'tert': feria_hour(f, 'tert'), 'sext': feria_hour(f, 'sext'), 'non': feria_hour(f, 'non')}

def duplex_base(date, f, C, note_rub):
    """an Office of nine lessons by § XII.6 (p. [22]-[23]): "Antiphonæ vero, Psalmi et Versus trium Nocturnorum ... de Feria
    occurrenti ... Ad Laudes et ad Vesperas Antiphonæ cum Psalmis de Feria ... Ad Horas minores et Completorium Antiphonæ cum
    Psalmis semper de Feria currenti"; § XII.6: "omnes Antiphonæ cum Psalmis ad Laudes ... semper sumuntur de I Loco" """
    O = {}
    O['noct'] = feria_noct(f)
    O['noct_note'] = 'psalms, antiphons and versicles of the feria by § XII.6 (p. [23])'
    O['laud_psalms'] = A.section_psalms(SEC[(f, 'laud1')], 'pa')
    O['laud_note'] = 'Lauds of the feria, I place, by § XII.6 (pp. [22]-[23])'
    O['prime_psalms'] = feria_hour(f, 'prim')
    O['hour_psalms'] = feria_psalms_hours(f)
    O['prime_note'] = O['hour_note'] = 'psalms and antiphon of the feria by § XII.6 (p. [23]): "Ad Horas minores ... Antiphonæ cum Psalmis semper de Feria currenti"'
    return O

def vesp_feria_psalms(f):
    pss = [x for x in A.section_psalms(SEC[(f, 'vesp')], 'pa') if not x[0].startswith('C:')]
    return pss, 'psalms and antiphons of the feria by § XII.6 (p. [23]): "Ad Laudes et ad Vesperas Antiphonæ cum Psalmis de Feria"'

def proper_head(bl):
    """the opening of a feast in the Proper of the Saints: its prayer ("Duplex Oratio" | text), the Memoriae printed with it
    ("In j Vesperis et Laudibus Memoria S. N." | Oratio | text) and its rubrics"""
    out = {'mems': [], 'rub': []}
    i = 0
    while i < len(bl):
        t = bl[i]['t']
        if re.search(r'(^|\s)\(?Oratio\)?$', t) and 'oratio' not in out and not out['mems']:
            rb = run_on(bl, i + 1, STOP[:-1] + r'|In |Item |Ante Dom|Utrumque|Omnia )'); out['oratio'] = P([join_blocks(rb)], [bl[i]['pg']] + [b['pg'] for b in rb]); i += 1 + len(rb); continue
        m = re.search(r'Memoria (S\..*?|SS\..*?|B\..*?)\.?$', t)
        if m and re.search(r'Vesperis|Laudibus', t):
            j = find(bl, r'^Oratio$', i)
            rb = run_on(bl, j + 1, STOP[:-1] + r'|In |Item |Ante Dom|Utrumque|Omnia )')
            out['mems'].append({'title': m.group(1), 'rub': P([t], [bl[i]['pg']]), 'oratio': P([join_blocks(rb)], [bl[j]['pg']] + [b['pg'] for b in rb])})
            i = j + 1 + len(rb); continue
        if t.startswith(('¶', 'Ante Dom', 'Utrumque', 'Omnia', 'Ad Laudes', 'Ad Horas')) or 'Lectiones' in t: out['rub'].append(bl[i])
        i += 1
    return out

def plures(part, start_rx, C):
    """the list "Si contingat fieri plures Memorias ... Pro j Memoria dicatur Ant. ...; Versiculi autem hoc ordine dicantur:
    I V. ...": [(antiphon piece, versicle piece)] for the first, second and third Memoria"""
    i = find(part, start_rx)
    ants = []; vs = []
    every = [C.get('v1_magn'), C.get('v2_magn'), C.get('bened')] + C.get('laud_ants', [])
    for bi, b in enumerate(part[i + 1:i + 12], i + 1):
        m = re.match(r'^Pro (j|ij|iij) Memoria d[ií]catur\s+Ant\.\s*(.*?)[,;:.]?\s*(ut ad|quæ est|$)', b['t'])
        if m:
            inc = plainl(m.group(2))
            full = next((x for x in every if x and plainl(ant_of(x['l'][0])).startswith(inc)), None) or next((x for x in every if x and plainl(ant_of(x['l'][0])).startswith(inc[:15])), None)          # "Hæc est Virgo sápiens, quam Dóminus", not "et una" (p. 109*)
            if full is None and len(m.group(2)) > 40: full = P([m.group(2).rstrip(';:,.') + '.'], [b['pg']])
            ants.append(noted(full, 'by "%s" (%s)' % (b['t'].rstrip(':;,'), cite([b['pg']], False))))
        m = re.match(r'^(I{1,3}) [VX]\. (.*)$', b['t'])
        if m:          # the response on the next block ("III V. Lætámini ... justi." | "R. Et gloriámini", p. 68*), a word broken over two ("R. Gló-" | "riam", p. 52*)
            vt = m.group(2); nx = part[bi + 1]['t'] if bi + 1 < len(part) else ''
            if re.search(r'\w-$', vt) and nx[:1].islower(): vt = vt[:-1] + nx
            elif ' R. ' not in vt and re.match(r'^R\. ', nx): vt += ' ' + nx
            m = [None, m.group(1), vt]
            vs.append(P(['V. ' + m[2]], [b['pg']], note='"Versiculi autem hoc ordine dicantur: %s ..." (%s)' % (m[1], cite([b['pg']], False))))
    if len(ants) != 3 or len(vs) != 3: raise SystemExit('plures Memorias list at pdf %s: %d antiphons, %d versicles' % (part[i]['pg'], len(ants), len(vs)))
    return list(zip(ants, vs))

def plainl(s): return A.plainl(s)

def mem(title, ant, V, oratio, names=None, note=None):
    return {'title': title, 'ant': ant, 'V': V, 'oratio': oratio, 'names': names, 'note': note}

QMEM = ('The Memoriae of several Confessors (or Martyrs) at one Hour: the antiphons and versicles of the list "Si contingat fieri '
        'plures Memorias de aliis Confessoribus in j Vesperis / in Laudibus / in ij Vesperis ... Pro j Memoria ... Pro ij Memoria ... '
        'Versiculi autem hoc ordine dicantur" (pp. 76*, 84*, 87*; Martyrs pp. 42*-43*, 50*-51*, 53*) are given to the Memoriae of '
        'Confessors at the Hour in their order (the Memoria de præcedenti counted first), so that no antiphon is said twice. '
        'Is this how the rubric is meant when the Office itself is not of a Confessor?')

# ------------------------------------------------------------------ the feasts
NAMES = {
    'S0114': dict(nom='Hilárius', gen='Hilárii', dat='Hilário', acc='Hilárium', voc='Hilári'),
    'S0115': dict(nom='Francíscus', gen='Francísci', dat='Francísco', acc='Francíscum', voc='Francísce'),
    'Maurus': dict(nom='Maurus', gen='Mauri', dat='Mauro', acc='Maurum', voc='Maure'),
    'Paulus': dict(nom='Paulus', gen='Pauli', dat='Paulo', acc='Paulum', voc='Paule'),
}
RUL_N = 'Lead, 17 Dec 2026: decline the printed name by ordinary Latin grammar, with accents as the book accents that name elsewhere; list every form'
RUL_MEM = 'WITHDRAWN 22 Dec 2026 (it contradicts § XXXII.7; see settle_mems). Lead, 17 Dec 2026: read the Common\'s own list in order, counting only the Memoriae of that Common at that Hour; the Office of the day does not count; a preceding feast\'s Memoria counts only if it is of the same Common'
QNAME = ('"N." of the Commons is given as the Saint\'s name in the case the sentence asks (the nominative, genitive and '
         'accusative as printed in the Proper; the dative and vocative formed from them): %s. Confirm.')

def S0114(date, e):
    """S. Hilarii, Duplex (p. 1011, pdf 1085): Commune unius Doctoris (pp. 88*-90*), which is "ut in Communi unius Confessoris
    Pontificis ... præter hic notata" (p. 88*)"""
    f = wd(date)
    C, D = CP(), DOC()
    u = parts(seg(1085, 1087, r'^Die 14 Januarii', r'^Die 15 Januarii'))
    h = proper_head(u['head'])
    nm = NAMES['S0114']
    O = duplex_base(date, f, C, None)
    O['names'] = nm
    cn = 'Commune unius Doctoris p. 88*: "Omnia fiant ut in Communi unius Confessoris Pontificis, pag. 75* et sequentibus, præter hic notata"; Commune unius Confessoris Pontificis'
    O['oratio'] = h['oratio']
    O['inv'] = noted(C['inv'], cn)
    O['hymn_mat'] = noted(C['v1_hymn_nn'], 'not the day of his death: "Migrávit in cælum Idibus Januárii" (lesson vj, p. 1012, pdf 1086)')
    # I Nocturn: "Ante Dom. I post Oct. Epiphaniæ in j Nocturno Lectiones Et ego, fratres, pag. 382" (p. 1011)
    rub = h['rub'][0]
    L1 = nlessons(seg(460, 461, r'^DIE XIV JANUARII', r'^DIE XV JANUARII'), 1)
    R1 = nresps(week1_feria(FER_NAME[f]), 1)
    O['lessons'] = {}; O['resp'] = {}
    for n in range(3):
        O['lessons'][n + 1] = noted(L1[n], 'by "%s" (p. 1011, pdf 1085)' % rub['t'])
        O['resp'][n + 1] = noted(R1[n + 1], 'the responsory of Feria V of the following week by ' + RUB460)
    L2 = nlessons(u['n2'], 4)
    for n in range(3):
        O['lessons'][n + 4] = L2[n]
        O['resp'][n + 4] = noted(C['R'][n + 4], cn + ' (the Commune unius Doctoris prints no responsories in the II Nocturn)')
        O['lessons'][n + 7] = noted(D['L'][n + 7], '"Homilia in Evangelium Vos estis sal terræ, de Communi unius Doctoris, p. 90*" (p. 1012, pdf 1086)')
        O['resp'][n + 7] = noted(D['R'][n + 7], 'Commune unius Doctoris')
    O['ante_laudes'] = noted(C['ante_laudes'], cn)
    for k in ('laud_cap', 'laud_hymn', 'laud_V', 'bened'): O[k] = noted(C[k], cn)
    O['hours'] = {hk: {x: noted(C[hk][x], cn) for x in ('cap', 'rbr', 'V')} for hk in ('tert', 'sext', 'non')}
    O['pretiosa'] = None
    M = MP()
    fx = h['mems'][0]
    O['mem_laud'] = [mem(fx['title'], noted(M['bened'], 'Commune unius Martyris (non Pontificis, p. 53*: "Omnia ut in Communi unius Martyris Pontificis"), Ad Benedictus'),
                         noted(M['laud_V'], 'Commune unius Martyris Pontificis, Lauds'), noted(fx['oratio'], '"%s" (p. 1011)' % fx['rub']['l'][0]))]
    O['questions'] = [(  'Matutinum', 'N.', QNAME % 'Hilário, Hilári (Hilárius, Hilárium, p. 1011-1012)', 'Brev. S.O.P. 1924, pp. 76*, 83*, 1011')]
    # Vespers: of the following feast a capitulo
    nx = S0115_office('2027-01-15', None, only_v1=True)
    VO = dict(nx['v1'])
    VO['divide'] = ('A capitulo de sequenti, et commemoratio præcedentis.', [], 'the engine (js/orank.js, %s): Vespers divided at the chapter, § XII.9 (p. [23]): "Festa Duplicia, in paritate nobilitatis ... in concomitantia dividunt Vesperas a Capitulo"' % e['vesperae'].get('cite', ''))
    cl = plures(C_part('CP', 'v1'), r'^¶ Si contingat fieri plures Memorias de aliis Confessoribus in j Vesperis', C)
    mems = [mem('S. Hilarii Episcopi Confessoris et Ecclesiæ Doctoris', cl[0][0], cl[0][1], h['oratio'], nm, 'de præcedenti'),
            mem(nx['mems'][0]['title'], cl[1][0], cl[1][1], nx['mems'][0]['oratio'], NAMES['Maurus']),
            mem(nx['mems'][1]['title'], cl[2][0], cl[2][1], nx['mems'][1]['oratio'], NAMES['Paulus'])]
    VO['questions'] = [('Vespera', 'Memoriae', QMEM, 'Brev. S.O.P. 1924, pp. 76*, 84*, 87*')]
    return O, (vesp_feria_psalms(f), VO, mems)

def C_part(which, part):
    return {'CP': lambda: parts(seg(1975, 1987, r'^COMMUNE UNIUS CONFESSORIS PONTIFICIS', r'^IN FESTO TRIUM LECTIONUM')),
            'MP': lambda: parts(seg(1942, 1953, r'^COMMUNE UNIUS MARTYRIS PONTIFICIS', r'^IN FESTO$|^IN FESTO TRIUM'))}[which]()[part]

def S0115_office(date, e, only_v1=False):
    """B. Francisci de Capillas Mart. O. P., Duplex (pp. 1012-1014, pdf 1086-1087, 1090): Commune unius Martyris non
    Pontificis (p. 53*: "Omnia ut in Communi unius Martyris Pontificis, praeter hic posita")"""
    M, MN = MP(), MNP()
    u = parts(seg(1086, 1090, r'^B\. FRANCISCI DE CAPILLAS', r'^Die 16 Januarii'))
    h = proper_head(u['head'])
    nm = NAMES['S0115']
    cn = 'Commune unius Martyris non Pontificis p. 53*: "Omnia ut in Communi unius Martyris Pontificis, praeter hic posita"; Commune unius Martyris Pontificis'
    v1 = {'cap': noted(M['v1_cap'], cn), 'resp': noted(M['v1_resp'], cn + ' (§ XVIII.1, p. [26]: the Duplex "incipiet a Capitulo. Post quod habet Responsorium cum Versu et Gloria Patri")'),
          'hymn': noted(M['v1_hymn'], cn), 'V': noted(M['v1_V'], cn), 'magn': noted(M['v1_magn'], cn), 'oratio': h['oratio'], 'names': nm}
    return {'v1': v1, 'mems': h['mems'], 'head': h, 'u': u}

# ------------------------------------------------------------------ running (the same output as assemble24.main)
TITLE = {'5aw': 'Feria IV Cinerum'}
def title(e, date):
    if not e['title'] and e['cls'] == 'FER' and e['key'] in ('7a', '6a', '5a'):
        return '%s infra Hebdomadam %s' % ({'f2': 'Feria II', 'f3': 'Feria III', 'f4': 'Feria IV', 'f5': 'Feria V', 'f6': 'Feria VI', 'sab': 'Sabbatum'}[wd(date)],
                                           {'7a': 'Septuagesimæ', '6a': 'Sexagesimæ', '5a': 'Quinquagesimæ'}[e['key']])
    t = e['title'] or TITLE.get(e['key'], e['key'])
    return 'Dominica %s Adventus' % ('I', 'II', 'III', 'IV')[int(t[3]) - 1] if re.match(r'^Adv[1-4]$', t) else t

def write(day, to_data):
    natalis_day(day)
    t = title(day.e, day.date) + ' ~ ' + day.e['rank']
    out = {'t': [t], 'tv': [t], 'h': day.h, 'b': day.b, 'k': day.k, 'src': 'b24a'}
    p = os.path.join(HERE, 'dry', day.date[:4], day.date[5:] + '.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if to_data:
        dp = os.path.join(A.DATA, day.date[:4], day.date[5:] + '.json')
        op = os.path.join(HERE, 'orig', day.date[:4], day.date[5:] + '.json')
        if os.path.exists(dp) and not os.path.exists(op):
            os.makedirs(os.path.dirname(op), exist_ok=True); A.shutil.copy(dp, op)
        A.shutil.copy(p, dp)
    return p

def main(argv):
    dates = [a for a in argv if re.match(r'^\d{4}-\d\d-\d\d$', a)]
    to_data = '--data' in argv
    E = {}
    XC = os.path.join(HERE, 'xcheck.json'); QF = os.path.join(HERE, 'questions.json')
    xc = json.load(open(XC, encoding='utf-8')) if os.path.exists(XC) else []
    qs = json.load(open(QF, encoding='utf-8')) if os.path.exists(QF) else []
    for date in dates:
        y = int(date[:4])
        if y not in E: E[y] = A.engine(y)
        e = E[y][date]
        day = DAY(date, e)
        iste_hours(day, date, e)
        p = write(day, to_data)
        x = A.xcheck(day)
        xc = [r for r in xc if r.get('date') != date] + x
        qs = [r for r in qs if r.get('date') != date] + day.q
        print('%s %s: eye %d, machine %d, missing %d; xcheck %d; questions %d -> %s' % (date, title(e, date), day.n['eye'], day.n['machine'], day.n['missing'], len(x), len(day.q), os.path.relpath(p, A.REPO)))
    json.dump(xc, open(XC, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(qs, open(QF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

def handles(e):
    """for assemble24.main(): the days this module builds"""
    return e['date'] >= '2027-01-14' and e['date'] <= '2027-01-31'


# ======================================================================== the feasts of nine lessons by § XII.6, generically
def VMC():
    """Commune unius Virginis Martyris, pp. 99*-111* (pdf 1999-2011)"""
    if 'VM' not in _C:
        u = parts(seg(1999, 2012, r'^COMMUNE UNIUS VIRGINIS MARTYRIS', r'^COMMUNE UNIUS VIRGINIS NON|^UNIUS VIRGINIS NON'))
        _C['VM'] = common(u, 'Commune unius Virginis Martyris'); _C['VMu'] = u
    return _C['VM']

def NVMC():
    """Commune unius nec Virginis nec Martyris, pp. 119*-124* (pdf 2019-2024)"""
    if 'NVM' not in _C:
        u = parts(seg(2019, 2025, r'NEC VIRGINIS NEC MARTYRIS', r'^COMMUNE SANCTORUM'))
        _C['NVM'] = common(u, 'Commune unius nec Virginis nec Martyris'); _C['NVMu'] = u
    return _C['NVM']

def PMC():
    """Commune plurimorum Martyrum, pp. 58*-74* (pdf 1958-1974)"""
    if 'PM' not in _C:
        u = parts(seg(1958, 1974, r'^COMMUNE PLURIMORUM MARTYRUM', None))
        _C['PM'] = common(u, 'Commune plurimorum Martyrum'); _C['PMu'] = u
    return _C['PM']

FAM = {'CP': CP, 'MP': MP, 'VM': VMC, 'NVM': NVMC, 'PM': PMC}
FAMNOTE = {'CP': 'Commune unius Confessoris Pontificis (pp. 75*-87*), to which the Commons of a Doctor (p. 88*), a Confessor non Pontiff (p. 91*) and an Abbot (p. 97*) refer: "Omnia fiant ut in Communi unius Confessoris Pontificis ... præter hic posita"',
           'MP': 'Commune unius Martyris Pontificis (pp. 42*-52*), to which the Common of a Martyr non Pontiff refers (p. 53*: "Omnia ut in Communi unius Martyris Pontificis, praeter hic posita")',
           'VM': 'Commune unius Virginis Martyris (pp. 99*-111*)', 'NVM': 'Commune unius nec Virginis nec Martyris (pp. 119*-124*)',
           'PM': 'Commune plurimorum Martyrum (pp. 58*-74*)'}
PLURES = {('CP', 'v1'): ('CP', 'v1', r'^¶ Si contingat fieri plures Memorias de aliis Confessoribus in j Vesperis'),
          ('CP', 'laud'): ('CP', 'laud', r'^¶ Si contingat fieri plures Memorias de aliis Confessoribus in Laudibus'),
          ('CP', 'v2'): ('CP', 'v2', r'^¶ Si contingat fieri plures Memorias de aliis Confessoribus in ij Vesperis'),
          ('MP', 'v1'): ('MP', 'v1', r'^¶ Si contingat fieri plures Memorias de aliis singulis Martyribus in j Vesperis'),
          ('MP', 'laud'): ('MP', 'laud', r'^¶ Si contingat fieri plures Memorias de aliis singulis Martyribus in Laudibus'),
          ('MP', 'v2'): ('MP', 'v2', r'^¶ Si contingat fieri plures Memorias de aliis singulis Martyribus in ij Vesperis'),
          # the lists of several Martyrs (pp. 59*, 68*, 70*, pdf 1959, 1968, 1970) and of the Virgins (pp. 100*, 109*, 111*, pdf 2000, 2009, 2011), read on the page images 22 Dec 2026
          ('PM', 'v1'): ('PM', 'v1', r'^¶ Si contingat fieri plures Memorias de aliis pluribus Martyribus in j Vesperis'),
          ('PM', 'laud'): ('PM', 'laud', r'^¶ Si contingat fieri plures Memorias de aliis pluribus Martyribus in Laudibus'),
          ('PM', 'v2'): ('PM', 'v2', r'^¶ Si contingat fieri plures Memorias de aliis pluribus Martyribus in ij Vesperis'),
          ('VM', 'v1'): ('VM', 'v1', r'^¶ Si contingat in j Vesperis fieri plures Memorias de aliis Virginibus'),
          ('VM', 'laud'): ('VM', 'laud', r'^¶ Si contingat in Laudibus fieri plures Memorias de aliis Virginibus'),
          ('VM', 'v2'): ('VM', 'v2', r'^¶ Si contingat in ij Vesperis fieri plures Memorias de aliis Virginibus')}

def fam_piece(fam, hour):
    """(antiphon, versicle) of a Memoria from its Common: I Vespers (Magnificat), Lauds (Benedictus), II Vespers"""
    C = FAM[fam]()
    n = FAMNOTE[fam]
    if hour == 'v1': return noted(C['v1_magn'], n), noted(C['v1_V'], n)
    if hour == 'laud': return noted(C['bened'], n), noted(C['laud_V'], n)
    return noted(C['v2_magn'], n), noted(C.get('v2_V') or C['v1_V'], n + ('' if C.get('v2_V') else ' (II Vespers: "Capitulum, Hymnus et V. ut in j Vesperis")'))

def assign_mems(items, hourkind):
    """items: [{'title','fam','hour': 'v1'|'v2'|'laud','oratio','names', 'own': (ant, V) printed for it}]: the antiphon and versicle of each: its own,
    or those of its Common for its own Vespers or Lauds ("Sanctorum Memoria fiat per Antiphonas proprias, aut ex Communi Sanctorum desumptas, quæ notantur
    in Vesperis, vel Laudibus", § XXXII.7, p. [42], pdf 62); the second of one Common at an Hour, and those beside an Office of the same Common, by its
    list "Si contingat fieri plures Memorias de aliis ..." (settle_mems)"""
    out = []
    for it in items:
        if it.get('missing'): out.append(it); continue
        if it.get('done'): out.append(it['done']); continue
        if it.get('own'): a, v = it['own']; out.append(mem(it['title'], a, v, it['oratio'], it.get('names'), it.get('note'))); continue
        a, v = fam_piece(it['fam'], it['hour'])
        out.append(dict(mem(it['title'], a, v, it['oratio'], it.get('names'), it.get('note')), plur=(it['fam'], it['hour'])))
    return out

# § XXXII n. 7 (p. [42], pdf 62): "Si contigerit eodem die plures seorsim Memorias fieri, vel Martyrum vel Confessorum, vel Virginum, etc., et Officium illius diei
# ex Communi desumatur, tunc in primis Vesperis, prima Memoria fiat per Antiphonam notatam ad Magnificat pro secundis Vesperis. Secunda Memoria, per primam
# Antiphonam Laudum. Tertia, per quartam ... In secundis Vesperis, prima Memoria fiat per Antiphonam positam ad Magnificat pro primis Vesperis. Secunda, per
# Antiphonam quæ dicitur super Psalmos in primis Vesperis ... In Laudibus: Memoria prima fiat per secundam Antiphonam Laudum; secunda, per tertiam; tertia, per
# quintam"; the Commons print the lists: "Si contingat fieri plures Memorias de aliis Confessoribus in j Vesperis ..." (pp. 76*, 84*, 87*; Martyrs pp. 42*, 50*, 53*,
# 59*, 68*, 70*; Virgins pp. 100*, 109*, 111*). So: beside an Office that says the antiphon of the same Common, the Memoriae take the list of that Hour from its
# first entry; beside another Office the first Memoria keeps the antiphon of its own Vespers or Lauds (the preceding feast, whose II Vespers these would be, before
# the others), and "the others" take the list. Ordo S.O.P. 1944: 6 Oct. (S. Bruno): "VF. (de festo), m. seq., Oct. et S. Marci P. C. (ant. Iste sanctus.)"; 14 Jan. (Vespers
# of B. Francis, Martyr): "m. praec., S. Mauri Abb. et S. Pauli C. (antiph. Iste sanctus.)"; 20 Oct.: "SS. Ursulæ ac Soc. (ant. Gaudent., V. Lætamini.)".
# (22 Dec 2026; the lead's ruling of 17 Dec 2026, "the Office of the day does not count", is withdrawn: it contradicts the rubric)
PLUR_L = {}
def plures_of(fam, kind):
    if (fam, kind) not in PLUR_L:
        f_, part, rx = PLURES[(fam, kind)]; PLUR_L[(fam, kind)] = plures(C_part(f_, part), rx, FAM[f_]())
    return PLUR_L[(fam, kind)]
def ant_rx(p):
    """an antiphon of a Common as a pattern: its words, any name for "N." """
    return re.compile('^' + re.sub(r'\\? n(?=\\? |$)', r'(?: \\w+){1,3}', re.escape(A.plainl(ant_of(p['l'][0]).replace('N.', ' n ')).strip()).replace('\\ ', ' ')) + '$')
def office_ant(day, H):
    """the antiphon of the Magnificat or Benedictus of the Hour, as built"""
    for la, _ in day.h.get(H, []):
        m = re.match(r'^<h>Canticum: (?:Magnificat|Benedictus)</h>\n(?:<n>.*</n>\n)*<r>Ant\.</r> (.*)', day.b[la])
        if m: return A.plainl(m.group(1)).strip()
    return ''
def settle_mems(day, H):
    """the antiphons and versicles of the Memoriae of one Common written so far at this Hour"""
    P_ = day.plur[H]; oa = office_ant(day, H)
    for fam in sorted({x['m']['plur'][0] for x in P_}):
        X = [x for x in P_ if x['m']['plur'][0] == fam]
        if (fam, 'laud') not in PLURES: continue
        nat = {k: fam_piece(fam, k) for k in (('laud',) if H == 'Laudes' else ('v1', 'v2'))}
        ok = next((k for k in nat if oa and ant_rx(nat[k][0]).match(oa)), None)          # the Office itself says the antiphon of this Common, of its I or its II Vespers
        kind = ok or ('laud' if H == 'Laudes' else 'v2' if any(x['m']['plur'][1] == 'v2' for x in X) else 'v1')
        if not ok and len(X) == 1: continue
        L_ = plures_of(fam, kind); keyL = [A.plainl(ant_of(a['l'][0]))[:16] for a, _ in L_]
        used = set(); first = next((x for x in X if x['m']['plur'][1] == 'v2'), X[0]); res = {}
        if ok:
            if len(X) > 3: raise SystemExit('%s %s: %d Memoriae of one Common' % (day.date, H, len(X)))
            for n, x in enumerate(X): res[id(x)] = (n, L_[n])
        else:
            res[id(first)] = (None, nat[first['m']['plur'][1]]); used.add(A.plainl(ant_of(nat[first['m']['plur'][1]][0]['l'][0]))[:16])
            for x in X:
                if x is first: continue
                n = next((n for n in range(3) if keyL[n] not in used), None)
                if n is None: raise SystemExit('%s %s: no antiphon left of the Common' % (day.date, H))
                used.add(keyL[n]); res[id(x)] = (n, L_[n])
        for x in X:
            n, (a, v) = res[id(x)]
            nt = None if n is None else '§ XXXII.7 (p. [42], pdf 62)%s: the %s Memoria of the list' % ('; the Office itself is of this Common' if ok else '', ('first', 'second', 'third')[n])
            m2 = dict(x['m'], ant=a, V=v, note='; '.join(z for z in (x['m'].get('note'), nt) if z) or None)
            if (m2['ant']['l'], m2['V']['l'], m2['note']) == x['now']: continue
            x['now'] = (m2['ant']['l'], m2['V']['l'], m2['note'])
            old = day.h[H].pop(x['i']); memoria_row(day, H, m2); day.h[H].insert(x['i'], day.h[H].pop())
            for z in old:
                if not any(z in r_ for rs in day.h.values() for r_ in rs): day.b.pop(z, None); day.k.pop(z, None)
            day.n['machine'] -= 1

def C_part(which, part):
    if which == 'CP': u = parts(seg(1975, 1987, r'^COMMUNE UNIUS CONFESSORIS PONTIFICIS', r'^IN FESTO TRIUM LECTIONUM'))
    elif which == 'MP': u = parts(seg(1942, 1953, r'^COMMUNE UNIUS MARTYRIS PONTIFICIS', r'^IN FESTO$|^IN FESTO TRIUM'))
    else: FAM[which](); u = _C[which + 'u']
    return u[part]

# the feasts: proper unit, Common family, names, Iste Confessor (natalis?), III Nocturn
F = {
  'S0114': dict(u=(1085, 1087, r'^Die 14 Januarii', r'^Die 15 Januarii'), fam='CP', III=('DOC', 'n3'), natalis=False,
                natnote='"Migrávit in cælum Idibus Januárii" (lesson vj, p. 1012, pdf 1086): the 13th, not the 14th',
                title='S. Hilarii Episcopi Confessoris et Ecclesiæ Doctoris', names=dict(nom='Hilárius', gen='Hilárii', dat='Hilário', acc='Hilárium', voc='Hilári')),
  'S0115': dict(u=(1086, 1090, r'^B\. FRANCISCI DE CAPILLAS', r'^Die 16 Januarii'), fam='MP', III=('MNP', 'n3'),
                title='B. Francisci de Capillas Martyris', names=dict(nom='Francíscus', gen='Francísci', dat='Francísco', acc='Francíscum', voc='Francísce')),
  'S0116b': dict(u=(1090, 1092, r'^Die 16 Januarii', r'^Die 17 Januarii'), fam='CP', III=('CNP', 'n3'), natalis=None,
                 title='B. Gundisalvi Confessoris', names=dict(nom='Gundisálvus', gen='Gundisálvi', dat='Gundisálvo', acc='Gundisálvum', voc='Gundisálve')),
  'S0117': dict(u=(1092, 1094, r'^Die 17 Januarii', r'^Die 18 Januarii'), fam='CP', title='S. Antonii Abbatis',
                names=dict(nom='Antónius', gen='Antónii', dat='António', acc='Antónium', voc='Antóni')),
  'S0119b': dict(u=(1099, 1101, r'^Die 19 Januarii', r'^Die 20 Januarii'), fam='CP', title='B. Andreæ a Piscaria Confessoris',
                 names=dict(nom='Andréas', gen='Andréæ', dat='Andréæ', acc='Andréam', voc='Andréa')),
  'S0120': dict(u=(1101, 1102, r'^Die 20 Januarii', r'^Die 21 Januarii'), fam='PM', III=('PM', 'alt'),
                title='SS. Fabiani et Sebastiani Martyrum', names=None),
  'S0127': dict(u=(1131, 1132, r'^Die 27 Januarii', r'^Die 28 Januarii'), fam='CP', III=('DOC', 'n3'), natalis=False,
                natnote='"ánimam Deo réddidit, décimo octávo Kaléndas Octóbris" (lesson vj, p. 1056, pdf 1132): 14 September',
                title='S. Joannis Chrysostomi Episcopi Confessoris et Ecclesiæ Doctoris', names=dict(nom='Joánnes', gen='Joánnis', dat='Joánni', acc='Joánnem', voc='Joánnes')),
  'S0128': dict(u=(1137, 1138, r'^Die 31 Januarii', r'^Die I Februarii'), fam='CP', III=('CNP', 'alt#2'), natalis=False,
                natnote='"spíritum Deo réddidit média nocte Vigíliæ Nativitátis Dómini" (lesson vj, p. 1062, pdf 1138)',
                title='S. Petri Nolasco Confessoris', names=dict(nom='Petrus', gen='Petri', dat='Petro', acc='Petrum', voc='Petre')),
  'S0129': dict(u=(1134, 1136, r'^Die 29 Januarii', r'^Die 30 Januarii'), fam='CP', III=('DOC', 'n3'), natalis=False,
                natnote='"post Sacrum in die sancti Joannis Evangelístæ Lugdúni celebrátum, gravi morbo corréptus, sequénti die migrávit" (lesson vj, p. 1059, pdf 1135): 28 December',
                title='S. Francisci Salesii Episcopi Confessoris et Ecclesiæ Doctoris', names=dict(nom='Francíscus', gen='Francísci', dat='Francísco', acc='Francíscum', voc='Francísce')),
  'S0130b': dict(u=(1132, 1134, r'^Die 28 Januarii', r'^Die 29 Januarii'), fam='NVM', III=('NVM', 'n3'),
                 title='B. Mariæ Mancini Viduæ', names=dict(nom='María', gen='Maríæ', dat='Maríæ', acc='Maríam', voc='María')),
  'S0130': dict(u=(1136, 1137, r'^Die 30 Januarii', r'^Die 31 Januarii'), fam='VM', title='S. Martinæ Virginis et Martyris',
                names=dict(nom='Martína', gen='Martínæ', dat='Martínæ', acc='Martínam', voc='Martína')),
  'S0201': dict(u=(1138, 1139, r'^Die I Februarii', r'^Die 2 Febr'), fam='MP', title='S. Ignatii Episcopi et Martyris',
                names=dict(nom='Ignátius', gen='Ignátii', dat='Ignátio', acc='Ignátium', voc='Ignáti')),
}

def common3(which):
    f = {'DOC': DOC, 'MNP': MNP, 'CNP': CNP, 'PM': PMC, 'NVM': NVMC, 'CP': CP, 'MP': MP, 'VM': VMC}.get(which)
    return f() if f else {'label': {'ABB': 'Commune unius Abbatis (pp. 97*-98*)', 'VNM': 'Commune unius Virginis non Martyris (pp. 112*-115*)'}[which]}

def common3_unit(which, part):
    """lessons and responsories of a part of a Common, by their printed order"""
    rng = {'DOC': (1988, 1991, r'^UNIUS DOCTORIS', r'^COMMUNE UNIUS CONFESSORIS NON'), 'MNP': (1953, 1958, r'^UNIUS MARTYRIS$', r'^COMMUNE PLURIMORUM MARTYRUM'),
           'CNP': (1991, 1997, r'^COMMUNE UNIUS CONFESSORIS NON PONTIFICIS', r'^COMMUNE$|^UNIUS ABBATIS'), 'PM': (1958, 1974, r'^COMMUNE PLURIMORUM MARTYRUM', None),
           'NVM': (2019, 2025, r'NEC VIRGINIS NEC MARTYRIS', r'^COMMUNE SANCTORUM')}.get(which) or C3RNG[which]
    u = parts(seg(*rng))
    bl = u[part]
    L = nlessons(bl, 7); R = nresps(bl, 7)
    return L, ut_supra(R, u), cite([bl[0]['pg']], False)

def ut_supra(R, u):
    """a responsory an alternative Gospel gives by its cue ("R. vij. In circúitu ut supra.", p. 73*, pdf 1973): the responsory of
    that number printed in full in the Common's III Nocturn, whose first words must be the cue's (h2d, 16 Dec 2026)"""
    R0 = None
    for n in sorted(R):
        p = R[n]
        m = re.match(r'^R\.\s*[ijvxIVX]+[.:]?\s*(.+?),?\s+ut supra\.?$', p['l'][0].strip())
        if not m: continue
        if R0 is None: R0 = nresps(u['n3'], 7)
        src = R0.get(n)
        body = re.sub(r'^R\.\s*[ijvxIVX]+[.:]?\s*', '', src['l'][0]) if src else ''
        if not src or not plainl(body).startswith(plainl(m.group(1))):
            raise SystemExit('R. %s "%s ut supra" (pdf %s): no such responsory in the III Nocturn' % (ROMN[n], m.group(1), p['pg']))
        R[n] = dict(src, pg=sorted(set(src['pg'] + p['pg'])),
                    note=(src.get('note') + '; ' if src.get('note') else '') + '"%s" (%s): the responsory printed in full at %s' % (
                        re.sub(r'\s+', ' ', p['l'][0].strip()), cite(p['pg'], False).replace('Brev. S.O.P. 1924, ', ''), cite(src['pg'], False).replace('Brev. S.O.P. 1924, ', '')))
    return R

_P = {}
def proper(key):
    if key not in _P:
        a, b, s, e_ = F[key]['u']
        u = parts(seg(a, b, s, e_))
        _P[key] = (u, proper_head(u['head']))
    return _P[key]

def homily_ref(u):
    bl = u.get('n3', []); i = next((k for k, x in enumerate(bl) if x['t'].startswith('Homilia in Evangelium')), None)
    if i is None: return None
    b = bl[i]
    if b['t'].rstrip().endswith('-') and i + 1 < len(bl): b = dict(b, t=join_blocks(bl[i:i + 2]))          # cut by the line in two: "... decem virgínibus, de Com-" | "muni unius Virginis non Martyris, pag. 114*." (S. Cecilia, p. 1803, pdf 1879; part54c A2, 22 Dec 2026)
    return b

# ------------------------------------------------------------------ the Office of a feast of nine lessons (§ XII.6)
FEAST_DATE = {'S0119b': '01-19', 'S0114': '01-14', 'S0115': '01-15', 'S0116b': '01-16', 'S0117': '01-17', 'S0120': '01-20', 'S0127': '01-27',
              'S0128': '01-28', 'S0129': '01-29', 'S0130b': '01-30', 'S0201': '02-01'}

NAT24 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'natalis24.json'), encoding='utf-8'))['days']
def iste_hours(day, date, e=None):
    """p. 75* (pdf 1975): 'Si in aliquo die celebretur Officium alicujus Confessoris, et non sit natalis ipsius, præfatus Hymnus ita
    inchoetur' - the whole Office, so Vespers as Matins: where Matins have the changed beginning (natalis24.json), Vespers take the same"""
    r_ = NAT24.get(date[5:])
    nn = next((x for x in day.h.get('Matutinum', []) if day.b.get(x[0], '').startswith('<h>Hymnus</h>\nIste Conféssor Dómini sacrátus\nSóbrius')), None)
    nx = (datetime.date.fromisoformat(date) + datetime.timedelta(days=1)).isoformat()[5:]
    if e and e.get('vesperae', {}).get('of') == 'next' and NAT24.get(nx) and not NAT24[nx]['natalis']:     # I Vespers of the next day's Confessor
        for x in day.h.get('Vespera', []):
            t_ = day.b.get(x[0], '')
            if t_.startswith('<h>Hymnus</h>\nIste Conféssor Dómini sacrátus, Festa plebs'):
                la = t_.replace('Iste Conféssor Dómini sacrátus, Festa plebs cujus célebrat per orbem,\nHódie lætus méruit secréta Scándere cæli.\nQui pius, prudens, húmilis, pudícus,\n', 'Iste Conféssor Dómini sacrátus\n', 1)
                shared = sum(1 for h_ in day.h for y in day.h[h_] if y[0] == x[0]) > 1
                if la != t_ and not shared:
                    day.b[x[0]] = la
                    day.k[x[0]] = (day.k.get(x[0], '') + '; ' if day.k.get(x[0]) else '') + 'p. 75*: "et non sit natalis ipsius" (I Vespers of the next day; ' + NAT24[nx]['note'] + ')'
        return
    if not r_ or r_['natalis'] or not nn: return
    for h in day.h:
        for x in day.h[h]:
            if day.b.get(x[0], '').startswith('<h>Hymnus</h>\nIste Conféssor Dómini sacrátus, Festa plebs') and x is not nn:
                x[0] = nn[0]
                if len(x) > 1 and len(nn) > 1: x[1] = nn[1]

ISTE1 = re.compile(r'Iste Conféssor Dómini sacrátus,(?: |\n)Festa plebs cujus célebrat per orbem,(?: |\n)Hódie lætus méruit secréta(?: |\n)Scándere cæli\.\nQui pius, prudens, húmilis, pudícus,\n(?=Sóbrius, castus fuit et quiétus,)')
def natalis_day(day):
    """p. 75* (pdf 1975, page image): "Si in aliquo die celebretur Officium alicujus Confessoris, et non sit natalis ipsius, præfatus Hymnus ita inchoetur: Iste Conféssor Dómini
    sacrátus / Sóbrius, castus fuit et quiétus ...": every builder's Matins and Vespers, by natalis24.json (16 Aug. S. Joachim, 3 Dec. S. Francis Xavier, 11 May B. Albert; 22 Dec 2026)"""
    if anniversary_on(day.date):          # (called by every builder as it writes its day)
        import souls24
        souls24.anniversary_office(day)
    import season24 as SZ
    n = (datetime.date.fromisoformat(day.date) - SZ.easter(int(day.date[:4]))).days          # rubrics printed at the end of a day for the days that follow (Joseph, 22 Dec 2026: nothing is left out)
    if n == 35 and not any('Triduo sequenti' in day.b[r[0]] for r in day.h['Vespera']):          # the fifth Sunday after Easter, p. 651 (pdf 729, page image)
        add(day, 'Vespera', '<n>Triduo sequenti qui non intersunt Choro, privatim dicant Litanias cum Ps. ℣℣. et Orationibus, quæ anticipari nequeunt de sero.</n>\n<n>Feriæ Rogationum sunt majores non privilegiatæ.</n>', [729], eye=True)
    if n == -6 and not any('Hodie et cras' in day.b[r[0]] for r in day.h['Completorium']):          # Monday of Holy Week, p. 532 (pdf 610, page image)
        k = next(i for i, r in enumerate(day.h['Completorium']) if day.b[r[0]].startswith('<h>Preces</h>'))
        add(day, 'Completorium', '<n>Hodie et cras in Completorio de Feria, finita ad Nunc dimittis Ant. O Rex glorióse, dicantur Preces.</n>', [610], eye=True); day.h['Completorium'].insert(k, day.h['Completorium'].pop())
    e = day.e if 'vesperae' in day.e else eng(day.date) or day.e
    nx = eng((datetime.date.fromisoformat(day.date) + datetime.timedelta(days=1)).isoformat()) if day.date[5:] != '12-31' else None
    md = lambda x: (x['key'][1:3] + '-' + x['key'][3:5] if x.get('transferredFrom') and re.match(r'^S\d{4}', x.get('key') or '') else x['date'][5:]) if x and x.get('kind') in ('feast', 'tfeast', 'vigil') else None          # (B. Albert of Bergamo, 11 May, has the engine's key 0419b)
    of = {'Matutinum': md(e), 'Vespera': md(e) if (e.get('vesperae') or {}).get('of') == 'cur' else md(nx)}
    import season24 as SZ
    for h, k in of.items():
        r_ = NAT24.get(k or '')
        if not r_ or r_['natalis']: continue
        for r in list(day.h.get(h, [])):
            t = day.b.get(r[0], '')
            if t.startswith('<h>Hymnus</h>') and ISTE1.search(t):
                SZ.swap(day, h, r, ISTE1.sub('Iste Conféssor Dómini sacrátus\n', t, count=1), (day.k.get(r[0]) or '') + '; not the day of his death (p. 75*, pdf 1975: "et non sit natalis ipsius, præfatus Hymnus ita inchoetur"): ' + r_['note'])

def iste(key, C, where):
    """the hymn Iste Conféssor: on a day that is not the Saint's natalis its first stanza is changed (p. 75*)"""
    f = F[key]
    md_ = FEAST_DATE.get(key) or (key[1:3] + '-' + key[3:5] if re.match(r'^S\d{4}', key) else None)
    if f.get('natalis') is None and md_:     # settled from the Martyrology of the Order, 1925 (natalis24.json)
        r_ = NAT24.get(md_)
        if r_: f = dict(f, natalis=r_['natalis'], natnote=r_['note'])
    if f.get('natalis') is False:
        return noted(C['v1_hymn_nn'], 'not the day of his death: ' + f['natnote'])
    if f.get('natalis') is True:
        return noted(C['v1_hymn'], 'the day of his death' + (': ' + f['natnote'] if f.get('natnote') else ''))
    return dict(noted(C['v1_hymn'], 'Iste Conféssor as printed: whether this is the day of his death (p. 75*: "et non sit natalis ipsius") is not stated in his lessons'), q=True)

def hymn_of(key, where):
    fam = F[key]['fam']; C = FAM[fam]()
    if fam == 'CP': return iste(key, C, where)
    return noted(C['v1_hymn'], FAMNOTE[fam])

def tempora_I(date, f):
    L, R = tempora_I0(date, f)
    if after_easter(date) in SCJF and (eng(date) or {}).get('octaveOf') is None and (eng(date) or {}).get('inSolemnOctave'):
        nn = scj_nth(date); OF = oct_feast('SCJ', date[:4])[2]
        R = [noted(OF['resp'][3 * nn + j + 1], 'within the octave of the Sacred Heart: "Lect. I Noct. de Script. curr. cum RR. SS. Cordis" in the order of the ferias (Ordo S.O.P. 1944, 20 and 22 June); § XII.5 (p. [22], pdf 42)') for j in range(3)]
    return L, R
def tempora_I0(date, f):
    """(three lessons, three responsories, note) of the Scripture of the occurring feria (§ XII.5, p. [22]: "In omnibus novem
    Lectionum Officiis in I Nocturno dicuntur semper Lectiones de Scriptura occurrenti juxta Rubricas, adhibitis Responsoriis
    quæ singulis Feriis assignantur")"""
    d = date[5:]
    if after_easter(date) in TRINF:          # "Lectiones infra positas, ad quas, sive de Octava, sive de Sancto fiat, dicantur R. de Festo SS. Trinitatis secundum ordinem Feriarum" (p. 715, pdf 793)
        sg = seg(*TRINF[after_easter(date)]); i_ = next((k for k, b in enumerate(sg) if re.search(r'Quando de Octava agitur', b['t'])), len(sg))
        OF = oct_feast('Pent1', date[:4])[2]; n0 = {'f2': 1, 'f3': 4, 'f4': 7}[f]
        return nlessons(sg[:i_], 1), [noted(OF['resp'][n0 + j], '"sive de Octava, sive de Sancto fiat, dicantur R. de Festo SS. Trinitatis secundum ordinem Feriarum" (p. 715, pdf 793)') for j in range(3)]
    if (eng(date) or {}).get('season') == 'adv':
        import adventus24 as AZ; return AZ.scripture(date)
    if d == '01-14': L = seg(460, 461, r'^DIE XIV JANUARII', r'^DIE XV JANUARII'); R = week1_feria(FER_NAME[f]); rn = RUB460
    elif d == '01-15': L = seg(461, 462, r'^DIE XV JANUARII', r'^¶ Aliis diebus'); R = week1_feria(FER_NAME[f]); rn = RUB460
    elif '01-18' <= d <= '01-23': L = R = week1_feria(FER_NAME[f]); rn = 'the responsories printed with the feria (p. %s)' % book(R[0]['pg'])
    elif '01-25' <= d <= '01-30':
        L = seg(515, 519, r'^%s$' % FER_NAME[f], r'^(FERIA|SABBATO|AD VESPERAS)', after=None)
        R = septuag_resps()
        rn = None
    elif loc_of(date).get('lessons') and loc_of(date).get('RR'):
        # after the Octave of Trinity: where the feria's Scripture and its responsories stand, by F1b's locator (tempora24.py, the
        # rules quoted there from the page images): "RR. præcedentis Hebdomadæ dicuntur ad Lectiones S. Scripturæ currentis usque
        # ad Adventum, sive de Feria, sive de Sancto agatur" (p. 755, pdf 835)
        loc = loc_of(date)
        lp = int(re.search(r'pdf (\d+)', loc['lessons']).group(1)); rp = int(re.search(r'pdf (\d+)', loc['RR']).group(1))
        L = seg(lp, lp + 2, r'^%s$' % FER_NAME[f], r'^(FERIA|SABBATO|AD VESPERAS|DOMINICA|DOM\.|ORATIONES)')
        R = seg(rp, rp + 2, r'^%s$' % FER_NAME[f], r'^(FERIA|SABBATO|AD VESPERAS|DOMINICA|DOM\.)')
        fr = T24().R['fer_rr']
        rn = 'the Scripture of %s, %s; %s, by "%s" (%s)' % (loc['week'], loc['lessons'], loc['RR'].replace('; R fer_rr', ''), fr[1], fr[0])
    elif wk_of(date) in WEEKF:
        wk = wk_of(date); a, b = WEEKF[wk]['fer']
        L = seg(a, b, r'^%s$' % FER_NAME[f], r'^(FERIA|SABBATO|AD VESPERAS)')
        R = sun_resps(wk)
    else: raise SystemExit('no Scripture for ' + date)
    les = nlessons(L, 1)
    if wk_of(date) in WEEKF and not '01-25' <= d <= '01-30':
        num = {'f2': (1, 2, 3), 'f5': (1, 2, 3), 'f3': (4, 5, 6), 'f6': (4, 5, 6), 'f4': (7, 8, 9), 'sab': (7, 8, 9)}[f]
        rub = A.first(S.blocks(515, 515), r'^¶ R\. matutinalia')
        rs = [noted(R[n], 'R. %s of %s by "%s" (p. 437, pdf 515) and § IX.1 (pp. [20]-[21])' % (ROMN[n], WEEKF[wk]['name'], rub['t'])) for n in num]
    elif '01-25' <= d <= '01-30':
        num = {'f2': (1, 2, 3), 'f5': (1, 2, 3), 'f3': (4, 5, 6), 'f6': (4, 5, 6), 'f4': (7, 8, 9), 'sab': (7, 8, 9)}[f]
        rub = A.first(S.blocks(515, 515), r'^¶ R\. matutinalia')
        rs = [noted(R[n], 'R. %s of Septuagesima Sunday by "%s" (p. 437, pdf 515) and § IX.1 (pp. [20]-[21])' % (ROMN[n], rub['t'])) for n in num]
    else:
        RR = nresps(R, 1)
        rs = [noted(RR[n + 1], rn) for n in range(3)]
    return les, rs

WEEKF = {'6a': dict(fer=(524, 527), sun=(519, 524, r'^DOMINICA IN SEXAGESIMA', r'^AD LAUDES'), name='Sexagesima Sunday'),
         '5a': dict(fer=(532, 533), sun=(527, 532, r'^DOM(INICA|\.) IN QUINQUAGESIMA', r'^AD LAUDES'), name='Quinquagesima Sunday')}
_T24 = []
def T24():
    """F1b's locator of the Office per annum (tempora24.py), when it is present (it needs F1b's stream24: pdf 841, 906)"""
    if not _T24:
        try: import tempora24; _T24.append(tempora24)
        except ImportError: _T24.append(None)
    return _T24[0]
_LOC = {}
def loc_of(date):
    if date not in _LOC:
        t = T24()
        try: _LOC[date] = t.locate(date) if t and not in_jan({'date': date}) else {}
        except Exception: _LOC[date] = {}
    return _LOC[date]

def wk_of(date):
    """the engine's key of the Sunday that begins date's week"""
    d = datetime.date.fromisoformat(date)
    s = eng((d - datetime.timedelta(days=(d.weekday() + 1) % 7)).isoformat())
    return s['key'] if s else None

def sun_resps(wk):
    """the nine responsories of a Sunday's Matins (Sexagesima, Quinquagesima), by "R. matutinalia præcedentis Dominicæ ... dicantur
    etiam per Hebdomadam" (p. 437, pdf 515)"""
    bl = seg(*WEEKF[wk]['sun'])
    idx = [k for k, b in enumerate(bl) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])]
    out = {}
    for n in range(3):
        nb = bl[idx[n]:idx[n + 1] if n + 1 < len(idx) else len(bl)]
        out.update(nresps(nb, 3 * n + 1))
    if sorted(out) != list(range(1, 10)): raise SystemExit('%s responsories: %s' % (wk, sorted(out)))
    return out

def septuag_resps():
    """the nine responsories of the Matins of Septuagesima Sunday"""
    bl = seg(508, 513, r'^DOM(INICA|\.) IN SEPTUAGESIMA', r'^AD LAUDES')
    idx = [k for k, b in enumerate(bl) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])]
    out = {}
    for n in range(3):
        nb = bl[idx[n]:idx[n + 1] if n + 1 < len(idx) else len(bl)]
        out.update(nresps(nb, 3 * n + 1))
    if sorted(out) != list(range(1, 10)): raise SystemExit('Septuagesima responsories: %s' % sorted(out))
    return out

def n1_cue(u):
    """the I Nocturn of a feast in Lent: "Post Cineres Lectiones Beátus vir, de Communi unius Confessoris non Pontificis, pag. 92*" (the
    ferias of Lent have no Scripture of their own): (lessons, responsories, note) of the part of that Common whose Lectio j begins
    with the cue; the responsories of that Common where it prints them there"""
    t = re.sub(r'\s+', ' ', ' '.join(b['t'] for b in u.get('n1', [])))
    m = re.match(r'^(?:Post Cineres,? )?(?:dicantur )?Lectiones (.+?),? (?:de|ut in) (Communi [^,.]+[,.]?\s*(?:pag?\.\s*\d+\s*\*)?)', t)
    if not m: return None
    which = (com_refs(m.group(2)) or [(None, '')])[0][0]
    if which not in C3RNG: nh('the I Nocturn reads "%s" of the %s, which is not set up' % m.groups())
    up = parts(seg(*C3RNG[which])); hits = []
    for pk, pb in up.items():
        i = next((k for k, x in enumerate(pb) if re.match(r'^Lectio j\b', x['t'])), None)
        if i is not None and any(plainl(x['t']).startswith(plainl(m.group(1))) for x in pb[i:i + 3]): hits.append((pk, pb[max(0, i - 1):]))
    if len(hits) != 1: nh('the I Nocturn "%s" (%s) is found in %d parts of the Common' % (m.group(1), m.group(2), len(hits)))
    pb = hits[0][1]
    return nlessons(pb, 1), nresps(pb, 1), '"%s" (%s)' % (m.group(0), cite([u['n1'][0]['pg']], False))

EMBC = ('§ XII.5 (p. [22], pdf 42): "exceptis ... Officiis quæ occurrant in Feriis Lectiones de Scriptura nullimode habentibus. In quibus omnibus tam Lectiones quam Responsoria, quæ propria non sint, sumuntur de Communi"; '
        'Ordo S.O.P. 1944, 23 Sept. (Ember Saturday, B. Mark): "Lect. I Noct. Beatus vir de Comm. Conf. non Pont. cum suis RR.; Hom. fer. cum RR. Sabb." (rub54 no. 8, 22 Dec 2026)')
def feast_office(date, e, key):
    f = wd(date); femb = None
    fz = F[key]; fam = fz['fam']; C = FAM[fam](); fn = FAMNOTE[fam]
    u, h = proper(key)
    O = duplex_base(date, f, C, None)
    nm = fz['names']; O['names'] = nm
    O['oratio'] = h['oratio']
    O['inv'] = noted(C['inv'], fn)
    O['hymn_mat'] = hymn_of(key, 'mat')
    O['lessons'] = {}; O['resp'] = {}
    if 'n1' in u and len([b for b in u['n1'] if re.match(r'^Lectio', b['t'])]) == 3:
        L1 = nlessons(u['n1'], 1)
        for n in range(3):
            O['lessons'][n + 1] = noted(L1[n], 'the feast\'s own lessons')
            O['resp'][n + 1] = nresps(u['n1'], 1).get(n + 1) or noted(C['R'][n + 1], fn + '; § XII.5 (p. [22]): "si Festum proprias Lectiones habuerit, Responsoria erunt de Proprio vel de Communi"')
    elif e['season'] in ('quad', 'pass') and n1_cue(u):
        L1, R1, nt = n1_cue(u)
        for n in range(3): O['lessons'][n + 1] = noted(L1[n], nt); O['resp'][n + 1] = noted(R1.get(n + 1) or C['R'][n + 1], nt if R1.get(n + 1) else fn)
    else:
        L1, R1 = tempora_I(date, f)
        rub = next((b['t'] for b in h['rub'] if 'Nocturno' in b['t']), None)
        if re.match(r'^<r>Léctio sancti Evang', L1[0]['l'][0]) and fz['III'] != 'own' and not dom_homily(date):          # an Ember day of September: the feria has a Homily and no Scripture
            femb = (L1, R1); cx = common3(fz['III'][0]); L1 = [noted(cx['L'][n], EMBC) for n in (1, 2, 3)]; R1 = [noted(cx['R'][n], EMBC) for n in (1, 2, 3)]
        for n in range(3):
            O['lessons'][n + 1] = noted(L1[n], ('by "%s" (%s)' % (rub, cite([u['head'][0]['pg']], False))) if rub else 'Scripture of the occurring feria by § XII.5 (p. [22])')
            O['resp'][n + 1] = R1[n]
    if 'n2' not in u and 'cite' in S.T62.get(key.split('@')[0], {}):          # BB. Joseph and Melchior: no lessons in our books
        L2 = [noted(C['L'][n], COMLES % fn) for n in (4, 5, 6)]; R2p = {}
    else:
        L2 = nlessons(u['n2'], 4)
        R2p = nresps(u['n2'], 4)
    for n in range(3):
        O['lessons'][n + 4] = L2[n]
        O['resp'][n + 4] = R2p.get(n + 4) or noted(C['R'][n + 4], fn)
    hr = homily_ref(u)
    if fz['III'] == 'own' and not fz.get('lent'):           # the feast prints its own III Nocturn (h2d): its lessons, its responsories where printed
        L3 = nlessons(u['n3'], 7); R3 = nresps(u['n3'], 7)
        for n in range(3):
            O['lessons'][n + 7] = noted(L3[n], 'the feast\'s own III Nocturn')
            O['resp'][n + 7] = R3.get(n + 7) or noted(C['R'][n + 7], fn)
    elif fz.get('lent'):
        L3, R3 = lent_homily(fz['lent']); hr = None
    elif dom_homily(date): L3, R3 = dom_homily(date); hr = None
    elif femb: L3 = [noted(x, LENT_VIII) for x in femb[0]]; R3 = {7 + n: noted(femb[1][n], 'the responsories of the feria: ' + LENT_VIII[:60] + '...') for n in range(3)}; hr = None
    else:
        L3, R3, c3 = common3_unit(*fz['III'])
    dh = fz.get('lent') or not (fz['III'] == 'own') and (dom_homily(date) or femb)
    for n in range(3 if fz['III'] != 'own' or fz.get('lent') else 0):
        O['lessons'][n + 7] = noted(L3[n], '"%s" (%s)' % (hr['t'], cite([hr['pg']], False)) if hr else None)
        O['resp'][n + 7] = noted(R3.get(n + 7) or C['R'][n + 7], (common3(fz['III'][0])['label'] if not dh else None) if R3.get(n + 7) else fn)
    O['ante_laudes'] = head_v(u) or noted(C['ante_laudes'], fn)
    for k in ('laud_cap', 'laud_hymn', 'laud_V', 'bened'): O[k] = noted(C[k], fn)
    O['hours'] = {hk: {x: noted(C[hk][x] if C[hk][x] and not C[hk][x].get('cue') else (C['laud_cap'] if x == 'cap' else None), fn) for x in ('cap', 'rbr', 'V')} for hk in ('tert', 'sext', 'non')}
    O['pretiosa'] = None
    O['questions'] = []
    if O['hymn_mat'].get('q'):
        O['questions'].append(('Matutinum', 'Hymnus', 'Iste Conféssor: is %s the day of the death of %s? The hymn begins otherwise "si ... non sit natalis ipsius" (p. 75*, pdf 1975); his lessons do not give the day. Shown as printed.' % (date, fz['title']), 'Brev. S.O.P. 1924, p. 75* (pdf 1975)'))
    O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud')
    return O

# ------------------------------------------------------------------ Memoriae of the engine
MEMS = {   # engine title -> (feast whose page prints its prayer, Common family, names, date of the Saint)
    'S. Felicis Presb. et Mart.': ('S0114', 'MP', dict(nom='Felix', gen='Felícis', dat='Felíci', acc='Felícem', voc='Felix'), '01-14'),
    'S. Mauri Abbatis': ('S0115', 'CP', dict(nom='Maurus', gen='Mauri', dat='Mauro', acc='Maurum', voc='Maure'), '01-15'),
    'S. Pauli primi Eremitæ Conf.': ('S0115', 'CP', dict(nom='Paulus', gen='Pauli', dat='Paulo', acc='Paulum', voc='Paule'), '01-15'),
    'S. Marcelli I Papæ et Mart.': ('S0116b', 'MP', dict(nom='Marcéllus', gen='Marcélli', dat='Marcéllo', acc='Marcéllum', voc='Marcélle'), '01-16'),
    'S. Juliani Ep. et Conf.': ('S0127', 'CP', dict(nom='Juliánus', gen='Juliáni', dat='Juliáno', acc='Juliánum', voc='Juliáne'), '01-27'),
}
def e_sat(date):
    """Saturday in Lent: the Vespers are already the Sunday's, the feria has none to commemorate ("Ordo hujus Feriæ servetur usque ad Vesperas
    proximi Sabbati exclusive", p. 459, pdf 537)"""
    return (eng(date) or {}).get('season') == 'quad'
def mem_list(ms, date, hour):
    """the engine's Memoriae at Lauds or Vespers -> Memoria pieces"""
    items = []
    if date[5:] in ('01-02', '01-03') and hour == 'laud' and any(str(m.get('title')).startswith(('Octava S', 'Infra Octavam')) for m in ms):          # printed with the Lauds of the day: pp. 334-335 and 339 (pdf 412-413, 417)
        import proper24 as PZ
        a_, b_, rx = ((412, 413, r'^Memoria de Octava die S\. Stephani Protomartyris') if date[5:] == '01-02' else (417, 418, r'^Memoria de Octava die S\. Joannis Evangelistæ'))
        bl = S.blocks(a_, b_); i_ = next(k for k, b in enumerate(bl) if re.match(rx, b['t'])); bl = [dict(b, t=re.sub(r'^Ant (?=[A-Z])', 'Ant. ', b['t'])) for b in bl[i_:]]
        L_ = PZ.memoriae_list(bl, 0, len(bl)); W = {'Octava S. Steph': 'de Octava die S. Steph', 'Infra Octavam: S. J': 'de S. Joanne', 'Infra Octavam: SS.': 'de SS. Innocentibus', 'De B. Maria V': 'de B. Maria V', 'Octava S. Joann': 'de Octava die S. Joann'}
        out = []
        for m in ms:
            w = next((v for k, v in W.items() if str(m.get('title')).startswith(k)), None)
            if not w: out += mem_list([m], date, hour); continue
            t, an_, v_, o_, pg = next(x for x in L_ if x[0].startswith(w))
            out.append(mem(t, P([an_], pg[:1]), P([v_], pg[1:2]), P([o_], pg[2:]), note='printed with the Lauds of the day'))
        return out
    if date[5:] == '12-31' and hour == 'laud':          # p. 310 (pdf 388): "Memoriæ fiant Octavarum ut in Officio Dominicæ ad Laudes, pag. 300"
        import proper24 as PZ
        bl = S.blocks(378, 379); L_ = PZ.memoriae_list(bl, 0, len(bl))
        if len(L_) != len(ms): raise SystemExit('%s: Lauds: %d Memoriae printed, %d in the engine' % (date, len(L_), len(ms)))
        lr = A.first(S.blocks(388, 388), r'^Memoriæ fiant Octavarum ut in Officio Dominicæ')
        return [mem(t, P([a_], pg[:1]), P([v_], pg[1:2]), P([o_], pg[2:]), note='"%s" (p. 310, pdf 388)' % lr['t']) for t, a_, v_, o_, pg in L_]
    for m in ms:
        if m['kind'] in ('bvm',) or m['kind'] == 'sequentis' and str(m.get('title')).startswith('Officium B. Mari'):
            if hour == 'laud' and '01-14' <= date[5:] <= '02-02': items.append({'done': bvm_parvum_nat()}); continue
            if hour == 'laud' and '02-03' <= date[5:] and (eng(date) or {}).get('season') not in ('adv',): items.append({'done': bvm_parvum_annum((eng(date) or {}).get('season') == 'pasch')}); continue
            if hour == 'vesp' and wd(date) == 'f6' and '02-03' <= date[5:] <= '04-30' and (eng(date) or {}).get('season') in ('sept', 'quad', 'pass'):
                import season24 as SZ; items.append({'done': SZ.bvm_friday_lent()}); continue
            if hour == 'vesp' and (eng(date) or {}).get('season') == 'pent':          # "AB OCTAVA TRINITATIS AD ADVENTUM: Ad Magnificat vel ad Memoriam in Vesperis Ant. Alma Redemptóris Mater, et Oratio Concéde nos fámulos, ut supra in Officio post festum Purificationis" (pp. 130*-131*, pdf 2030-2031)
                import season24 as SZ; z = SZ.bvm_friday_lent()
                h_ = A.first(blocks(2028, 2030), r'^AB OCTAVA TRINITATIS AD ADVENTUM')
                items.append({'done': dict(z, note='"%s Ad Magnificat vel ad Memoriam in Vesperis Ant. Alma Redemptóris Mater, et Oratio Concéde nos fámulos, ut supra in Officio post festum Purificationis" (%s); the V. of those Vespers' % (h_['t'], cite([h_['pg']], False)))}); continue
            raise SystemExit('%s: Memoria of Our Lady on Saturday at %s not built for this season' % (date, hour))
        if m['kind'] == 'bvmSun':
            if (eng(date) or {}).get('season') in ('quad', 'pass'):
                import season24 as SZ; items.append({'done': SZ.bvm_sun_laud() if hour == 'laud' else SZ.bvm_sun_vesp()}); continue
            items.append({'done': bvm_sun() if hour == 'laud' else bvm_sun_v()}); continue
        if m.get('key') == 'S0915' and 'Compassio' in (m.get('title') or '') and hour == 'laud':
            items.append({'done': compassio_mem()}); continue
        k = m.get('key')
        if k in ('S0131',):
            # feast added after 1924 (canonised 1934): Joseph's ruling (17 Dec 2026), the text from the 1962 Breviary; rubrics, rank
            # and Hours by 1924. The 1962 page gives him "Confessoris ... III classis", Lectio iii, R. iii and the Oratio only, so the
            # antiphon and versicle of the Memoria are those of the Common of a Confessor (1924), like any Confessor's
            o = P(['Deus, qui sanctum Ioánnem Confessórem tuum adolescéntium patrem et magístrum excitásti, ac per eum, auxiliatríce Vírgine María, novas in Ecclésia tua famílias floréscere voluísti: concéde, quæsumus, ut eódem caritátis igne succénsi, ánimas quærere, tibíque soli servíre valeámus. Per.'], [],
                  note='Oratio: ' + CITE62 % (897, 492) + ', read on the page image (17 Dec 2026)')
            items.append({'title': 'S. Joannis Bosco Confessoris', 'fam': 'CP', 'hour': 'laud' if hour == 'laud' else ('v2' if date[5:] == '01-31' else 'v1'), 'oratio': o,
                          'names': dict(nom='Joánnes', gen='Joánnis', dat='Joánni', acc='Joánnem', voc='Joánnes'),
                          'note': 'antiphon and versicle of the Common of a Confessor (1924): the 1962 page prints none of its own (p. 897)'})
            continue
        if (m['kind'] == 'sunday' or m.get('title') == 'Dominica') and (eng(date) or {}).get('season') == 'quad':
            import season24 as SZ
            x = SZ.lent_sunday_mem(date, hour, m); items.append(x if x else {'title': 'Dominica', 'missing': 'not yet built from the 1924 pages'}); continue
        if m['kind'] == 'feria' and hour == 'vesp' and wd(date) == 'f7' or m['kind'] == 'feria' and hour == 'vesp' and wd(date) == 'sab' and e_sat(date): continue
        lm = re.match(r'^Dominica ([IV]+) post Octavam Epiphaniæ$', str(m.get('title')))
        if lm: items.append(lost_sunday_mem(date, hour, lm.group(1))); continue
        if (m['kind'] == 'sunday' or m['kind'] in ('praecedentis', 'sequentis') and m.get('title') == 'Dominica') and re.match(r'^(Pent\d|Epi\dr$)', str(m.get('key', ''))):
            x = sunday_mem(date, hour, m['key'])
            items.append(x if x else {'title': 'Dominica', 'missing': 'not yet built from the 1924 pages'}); continue
        if m['kind'] == 'feria' and (eng(date) or {}).get('season') == 'adv':
            import adventus24 as AZ; items.append({'done': AZ.mem_feria(date, hour)}); continue
        if m['kind'] == 'feria' and m.get('key') and lent_key_date(m['key'], date):
            # at Vespers the feria is the day's own, also when the Vespers are of the following feast: "Si Vesperæ de Feria non fuerint,
            # fiet de ea Memoria per Ant. Thesaurizáte, V. Dirigátur, et Orationem Inclinántes se" (p. 459, pdf 537)
            fd = date if hour != 'laud' else lent_key_date(m['key'], date)
            x = lent_feria_mem(fd, hour) if fd else None
            items.append(x if x else {'title': 'Feriæ', 'missing': 'not yet built from the 1924 pages'}); continue
        if m['title'] == 'S. Agnetis secundo':
            items.append({'done': agnes2(hour)}); continue
        if k and k in F_OWN:          # only the feasts written out in F: the ones _auto() adds during a run must not change a Memoria built after them
            fz = F[k]; u, h = proper(k)
            sd = FEAST_DATE[k]
            hr = 'laud' if hour == 'laud' else ('v2' if sd == date[5:] else 'v1')
            note = {'sequentis': 'de sequenti', 'praecedentis': 'de præcedenti'}.get(m['kind'])
            items.append({'title': fz['title'], 'fam': fz['fam'], 'hour': hr, 'oratio': h['oratio'], 'names': fz['names'], 'note': note})
            continue
        if m['title'] == 'S. Martinæ Virg. et Mart.':
            u, h = proper('S0130'); fz = F['S0130']
            items.append({'title': fz['title'], 'fam': 'VM', 'hour': 'laud' if hour == 'laud' else ('v2' if date[5:] == '01-30' else 'v1'),
                          'oratio': noted(h['oratio'], 'her own feast, Simplex (p. 1060, pdf 1136)'), 'names': fz['names']})
            continue
        if m['title'] in MEMS:
            src, fam, nm, sd = MEMS[m['title']]
            u, h = proper(src)
            pm = next(x for x in h['mems'] if plainl(x['title'])[:10] in plainl(m['title']) or plainl(m['title'])[:10] in plainl(x['title']))
            hr = 'laud' if hour == 'laud' else ('v2' if sd == date[5:] else 'v1')
            items.append({'title': pm['title'], 'fam': fam, 'hour': hr, 'oratio': noted(pm['oratio'], '"%s" (%s)' % (pm['rub']['l'][0], cite(pm['rub']['pg'], False))), 'names': nm})
            continue
        x = mem_extra(m, date, hour)
        if x is not None: items.append(x); continue
        x = mem_printed_whole(m, date, hour)
        if x is not None: items.append(x); continue
        x = oct_mem(m, date, hour)
        if x is not None: items.append(x); continue
        x = auto_mem(m, date, hour)
        if x is not None: items.append(x); continue
        x = auto_mem_printed(m, date, hour)
        if x is not None: items.append(x); continue
        x = auto_mem_own(m, date, hour)
        if x is not None: items.append(x); continue
        x = auto_mem_bvm(m, date, hour)
        if x is not None: items.append(x); continue
        if k and k in F and FEAST_DATE.get(k) == date[5:]:          # the day's own feast, as _auto() has just built it (the Stigmata of S. Francis, 17 Sept.)
            fz = F[k]; u, h = proper(k)
            items.append({'title': fz['title'], 'fam': fz['fam'], 'hour': 'laud' if hour == 'laud' else 'v2', 'oratio': h['oratio'], 'names': fz['names'], 'note': {'sequentis': 'de sequenti', 'praecedentis': 'de præcedenti'}.get(m['kind'])})
            continue
        items.append({'title': m['title'], 'missing': 'not yet built from the 1924 pages'})
    return assign_mems(items, hour)

def compassio_mem():
    """(Claude, 17 Dec 2026) the Memoria of the Compassion of Our Lady (Friday after Passion Sunday) at the Lauds of a greater feast: its
    Lauds stand on pp. 936-937, missing from the 1924 scan, so the antiphon is the 1909 Breviary's (Joseph's ruling, 16 Dec 2026). The
    same antiphon was read on the page image of the 1962 Breviary ("Memoria Compassionis B. Mariæ Virg.", pars prior p. 336); the V. of
    Lauds in 1909 (p. 673) is that of the I Vespers, printed in 1924 p. 926 (pdf 1002), as is the prayer (pdf 1002-1003)"""
    bl = blocks(1002, 1003)
    v = A.first(bl, r'^V\. Sancta Dei Génitrix, Virgo dulcis atque pia'); oi = find(bl, r'^Oratio$'); rb = run_on(bl, oi + 1)
    if 'Intervéniat pro nobis' not in rb[0]['t']: raise SystemExit('Compassio B. M. V.: the prayer')
    a = P(['Ecce pósitus est hic in signum cui contradicétur: et tuam ipsíus ánimam pertransíbit gládius, ut reveléntur ex multis córdibus cogitatiónes.'], [],
          note='1924 page missing from the scan (pp. 936-937): text of the Breviarium O.P. 1909, vol. I, p. 673 (Ad Benedictus Ant.), the same antiphon read on the page image of the 1962 Breviary, pars prior p. 336')
    return dict(eye=True, **mem('Compassionis B. Mariæ Virginis', a, P([v['t']], [v['pg']], note='the V. of its Lauds in the Breviary of 1909 (vol. I, p. 673), printed in 1924 at its I Vespers'),
               P([join_blocks(rb)], [bl[oi]['pg']] + [x['pg'] for x in rb])))

def bvm_sun():
    """the Memoria of Our Lady on Sundays (p. 22, pdf 98)"""
    bl = S.blocks(98, 98)
    a = A.first(bl, r'^Ant\. Sub tuum'); v = A.first(bl, r'^V\. Post partum'); i = bl.index(A.first(bl, r'^Oratio$', ))
    o = A.first(bl, r'^Prótege Dómine')
    vt = re.sub(r'\s*(T\. P\.|P\. T)\.? Allelúia\.?', '', v['t'])
    at_ = re.sub(r'\s*(T\.? ?P\.|P\. ?T\.?) Allelúia\.?$', '', a['t'])          # printed "T P. Allelúia." (p. 20, pdf 98, read on the page image 22 Dec 2026): Paschaltide only
    return mem('de S. Maria', P([at_], [a['pg']], note='"T. P. Allelúia" omitted outside Paschaltide' if at_ != a['t'] else None), P([vt], [v['pg']], note='"T. P. Allelúia" omitted outside Paschaltide'), P([o['t']], [o['pg']]),
               note='"In omnibus Dominicis per totum annum, quando de simplici Dominica agitur, fit Memoria de beata Maria in Laudibus" (p. 22, pdf 98)')

def bvm_parvum_nat():
    """the Saturday Memoria of Our Lady at Lauds, from the Nativity to the Purification. Joseph's ruling (16 Dec 2026): the
    Saturday Office's own Lauds (pp. 132*-133*) is missing from the scan, use the Officium parvum B. M. V. The shared
    assemble24.memoria() gives its Advent pieces; for this season the Officium parvum prints (p. 146*, pdf 2044) "A j Vesperis
    Nativit. Dom. usque ad ij Vesp. Purificat. inclusive ... Ad Benedictus Ant. Génuit puérpera ... Oratio Deus, qui
    salútis"; the V. of its Lauds (p. 143*, pdf 2041) "V. Elégit eam Deus. R. Et habitáre eam facit.", written out as at Sext
    (p. 145*, pdf 2043), as the shared function does"""
    bl = blocks(2041, 2044)
    a = A.first(bl, r'^Ad Benedictus Ant\. Génuit puérpera'); o = A.first(bl, r'^Deus, qui salútis ætérnæ'); hd = A.first(bl, r'^Ad Vesperis Nativit')
    v3 = A.first(bl, r'^V\. Elégit eam Deus\. R\. Et habitáre eam facit\.'); v5 = A.first(bl, r'^V\. Elégit eam Deus, et præelégit eam\.')
    return dict(eye=True, **mem('de S. Maria', P([ant_of(a['t'])], [a['pg']]), P([v5['t']], [v3['pg'], v5['pg']]), P([o['t']], [o['pg'], hd['pg']]),
               note='read on the page image (p. 146*, 17 Dec 2026): the antiphon, the prayer and the heading "A j Vesperis Nativit. Dom. usque ad ij Vesp. Purificat. inclusive"; Joseph\'s ruling (16 Dec 2026): the Officium parvum B. M. V. in place of the Saturday Office\'s Lauds, pp. 132*-133*, missing from the scan (the V. as read by the advent helper, shared memoria())'))

def bvm_parvum_annum(pasch=False):
    """(Claude, 17 Dec 2026) the Saturday Memoria of Our Lady at Lauds after the Purification, by the same ruling as
    bvm_parvum_nat (Joseph, 16 Dec 2026: the Officium parvum B. M. V. in place of the Saturday Office's Lauds, pp. 132*-133*,
    missing from the scan). Its Lauds, p. 143* (pdf 2041, read on the page image 17 Dec): "Ad Benedictus Ant. O gloriósa Dei
    Génitrix ... Oratio Concéde nos fámulos, ut supra, pag. 140*" (the prayer in full p. 140*, pdf 2038); in Paschaltide
    p. 146* (pdf 2044): "Ad Benedictus iisdem duobus Temp. Ant. Beáta Dei génitrix ... Oratio Concéde nos fámulos, ut supra";
    the V. of its Lauds "V. Elégit eam Deus. R. Et habitáre eam facit.", written out as at Sext (p. 145*), as bvm_parvum_nat"""
    bl = blocks(2038, 2044)
    a = A.first(bl, r'^Ad Benedictus iisdem duobus Temp\. Ant\. Beáta Dei génitrix' if pasch else r'^Ad Benedictus Ant\. O gloriósa Dei Génitrix')
    o = A.first(bl, r'^Concéde nos fámulos tuos, quæsumus Dómine Deus')
    v3 = A.first(bl, r'^V\. Elégit eam Deus\. R\. Et habitáre eam facit\.'); v5 = A.first(bl, r'^V\. Elégit eam Deus, et præelégit eam\.')
    if None in (a, o, v3, v5): raise SystemExit('Officium parvum B. M. V.: a piece of its Lauds not found (pdf 2038-2044)')
    at = ant_of(a['t'].replace('iisdem duobus Temp. ', ''))
    if not pasch:          # (17 Dec 2026) the Saturday Office's own antiphon stands in the 1909 Breviary ("A FESTO PURIFICATIONIS AD RAMOS PALMARUM: Ad Benedictus vel ad Memoriam in Laudibus Aña. Ave
        # stella matutína"; "AB OCTAVA TRINITATIS AD ADVENTUM: ... Aña. Ave stella matutína"), and the Ordo S.O.P. 1944 has it on every such Saturday: "m. B.M.V. (ant. Ave stella., V. Elegit., Or. Concede.)"
        z = json.load(open(os.path.join(HERE, '..', '..', 'b09', 'fix', 'commune1909_eyepass.json'), encoding='utf-8'))['commons']['Officium B. Mariæ Virginis in Sabbato']['laud']
        at = re.search(r'A FESTO PURIFICATIONIS AD RAMOS PALMARUM:\nAd Benedictus vel ad Memoriam in Laudibus Aña\. (Ave stella matutína[^\n]*)', z).group(1)
        return dict(eye=True, **mem('de S. Maria', P([at], []), P([v5['t']], [v3['pg'], v5['pg']]), P([o['t']], [o['pg'], 2041]),
                   note='the antiphon: ' + SAB09 % ('153*', '1459') + '; Ordo S.O.P. 1944 (19 Feb., 15 July, 2 and 23 Sept., 21 Oct. ...): "m. B.M.V. (ant. Ave stella., V. Elegit., Or. Concede.)"; the V. and the prayer as printed in the Officium parvum (pp. 143*-145*, 140*)'))
    return dict(eye=True, **mem('de S. Maria', P([at], [a['pg']]), P([v5['t']], [v3['pg'], v5['pg']]), P([o['t']], [o['pg'], 2041]),
               note=('p. 146* (pdf 2044), Paschaltide' if pasch else 'p. 143* (pdf 2041), read on the page image 17 Dec 2026') +
                    ': the Officium parvum B. M. V. in place of the Saturday Office\'s Lauds, pp. 132*-133*, missing from the scan (Joseph\'s ruling, 16 Dec 2026)'))

def agnes2(hour):
    """S. Agnes secundo: printed with B. Maria Mancini, 28 Jan. (pp. 1057-1058, pdf 1133-1134)"""
    u, h = proper('S0130b')
    bl = blocks(1133, 1134)
    if hour == 'laud':
        a = A.first(bl, r'^Ad Memoriam S\. Agnetis in L')
    else:
        a = A.first(bl, r'^Ad Memoriam ejus in j Vesperis')
    v = bl[bl.index(a) + 1]
    o = bl[bl.index(A.first(bl[bl.index(a):], r'^Oratio$')) + 1] if hour != 'laud' else None
    if o is None:
        oi = A.first(bl, r'^Deus, qui nos ánnua beátæ Agnétis')
        o = oi
    return mem('S. Agnetis Virginis et Martyris secundo', P([ant_of(a['t'])], [a['pg']]), P([v['t']], [v['pg']]), P([o['t']], [o['pg']]),
               note='"In j Vesperis et Laudibus fiat Memoria de S. Agnete Virgine et Martyre secundo" (p. 1057, pdf 1133)')


# ------------------------------------------------------------------ Vespers of the day
def vo_feast(key, which):
    """the Vespers of a feast from the chapter on: I Vespers (§ XVIII.1, p. [26]: the Duplex "incipiet a Capitulo. Post quod
    habet Responsorium cum Versu et Gloria Patri"; § XVII: the Semiduplex likewise) or II Vespers"""
    fz = F[key]; fam = fz['fam']; C = FAM[fam](); fn = FAMNOTE[fam]
    u, h = proper(key)
    if which == 'v1':
        VO = {'cap': C['v1_cap'], 'resp': C['v1_resp'], 'V': C['v1_V'], 'magn': C['v1_magn']}
        if fz.get('simplex'):        # § XVII (p. [26], pdf 46): the Semiduplex as the Simplex "præterquam quod in primis Vesperis post Capitulum dicendum est Responsorium"
            del VO['resp']
            VO['cap'] = noted(VO['cap'], 'a Simplex: no responsory after the chapter, § XVII (p. [26], pdf 46): the Semiduplex is said as the Simplex "præterquam quod in primis Vesperis post Capitulum dicendum est Responsorium cum Versu et Gloria Patri"')
    else:
        VO = {'cap': C.get('v2_cap') or C['v1_cap'], 'V': C.get('v2_V') or C['v1_V'], 'magn': C['v2_magn']}
    VO = {k: noted(v, fn + ('' if which == 'v1' or k == 'magn' else ' (II Vespers: "Capitulum, Hymnus et V. ut in j Vesperis")')) for k, v in VO.items()}
    if head_v(u): VO['V'] = head_v(u)
    VO['hymn'] = hymn_of(key, which)
    VO['oratio'] = h['oratio']; VO['names'] = fz['names']
    return VO

def vo_sunday1():
    """I Vespers of the I Sunday after the Octave of the Epiphany, from the chapter (pp. 385-386, pdf 463-464): Capitulum 2 Cor.
    1, R. Deus, qui sedes ("hac die tantum"), Hymnus O lux beáta Trínitas (p. 202), V. Vespertína, Ad Magnificat Pecáta mea,
    the Sunday's prayer"""
    bl = S.blocks(463, 464)
    cap = A.first(bl, r'^Capitulum 2 Cor'); ct = bl[bl.index(cap) + 1]
    rb = A.first(bl, r'^Deinde dicatur R\. Deus, qui sedes')
    m = re.match(r'^Deinde dicatur R\. (.*?\* .*?\.) Postea V\. (.*?) Deinde repetatur ultima pars Responsorii: (.*?) Postea dicatur V\. (Glória Patri.*?) Ultimo repetatur: (.*?) (Et hoc modo.*)$', rb['t'])
    resp = P(['R. %s V. %s — %s — %s — %s' % (m.group(1), m.group(2), m.group(3), m.group(4), m.group(5))], [rb['pg']],
             note='the responsory as the rubric spells it out (p. 385, pdf 463): "Deinde dicatur R. ... Postea V. ... Deinde repetatur ultima pars Responsorii ... Postea dicatur V. Glória Patri ... Ultimo repetatur ..."; "R. autem Deus, qui sedes hac die tantum dicatur"')
    hy = hymn_o_lux()
    V = A.first(bl, r'^V\. Vespertína'); mg = A.first(bl, r'^Ad Magnificat Ant\. Pec')
    ob = A.first(bl, r'^Omnípotens sempitérne Deus, qui cæléstia')
    return {'cap': P(['<r>%s</r>' % re.sub(r'^Capitulum\s*', '', cap['t']), re.sub(r'\s*R\. Deo grátias\.$', '', ct['t'])], [cap['pg'], ct['pg']]),
            'resp': resp, 'hymn': hy, 'V': P([V['t']], [V['pg']]), 'magn': P([mg['t']], [mg['pg']]),
            'oratio': P([re.sub(r'\s*Per Dóminum nostrum.*$', ' Per Dóminum.', ob['t']) if False else ob['t']], [ob['pg']])}

def hymn_o_lux():
    """O lux beáta Trínitas, p. 202 (Saturday Vespers in the Psalter)"""
    V = SEC[('sab', 'vesp')]
    i = find(V, r'^O lux beáta')
    j = find(V, r'Amen\.?$', i - 1)
    hl, hp = A.lines_of(V[i:j + 1])
    return P(hl, hp, note='"Hymnus O lux beáta Trínitas, pag. 202" (p. 385, pdf 463)')

def vo_sexag1():
    """I Vespers of Sexagesima, from the chapter: "Capitulum præcedens, Hymnus, et V. dicantur omnibus Sabbatis ad Vesperas usque
    ad Quadragesimam exclusive" (p. 385, pdf 463); R., Ad Magnificat and Oratio printed on Saturday, p. 441 (pdf 519)"""
    S1 = vo_sunday1()
    rub = A.first(S.blocks(463, 463), r'^¶ Capitulum præcedens, Hymnus')
    bl = seg(519, 519, r'^AD VESPERAS', r'^DOMINICA IN SEXAGESIMA')
    r = A.first(bl, r'^R\. Benedícens'); mg = A.first(bl, r'^Ad Magnificat'); oi = A.first(bl, r'^Oratio$'); o = bl[bl.index(oi) + 1]
    n = '"%s" (p. 385, pdf 463)' % rub['t'].lstrip('¶ ').split('. R. autem')[0]
    return {'cap': noted(S1['cap'], n), 'resp': P([r['t']], [r['pg']]), 'hymn': noted(S1['hymn'], n), 'V': noted(S1['V'], n),
            'magn': P([mg['t']], [mg['pg']]), 'oratio': P([o['t']], [o['pg']])}

def vo_quinq1():
    """I Vespers of Quinquagesima, as vo_sexag1: R., Ad Magnificat and Oratio printed on the Saturday, p. 449 (pdf 527)"""
    S1 = vo_sexag1(); bl = seg(527, 527, r'^AD VESPERAS', r'^DOM(INICA|\.) IN QUINQUAGESIMA')
    r = A.first(bl, r'^R\. '); mg = A.first(bl, r'^Ad Magnificat'); oi = A.first(bl, r'^Oratio$'); o = bl[bl.index(oi) + 1]
    return dict(S1, resp=P([r['t']], [r['pg']]), magn=P([mg['t']], [mg['pg']]), oratio=P([o['t']], [o['pg']]))

def vo_agnes1():
    """I Vespers of S. Agnes from the chapter (pp. 1026-1027, pdf 1102-1103)"""
    u = parts(seg(1102, 1103, r'^Die 21 Januarii', r'^AD MATUTINUM'))
    v1 = u['v1']
    VO = {'cap': piece_cap(v1), 'resp': piece_after(v1, r'^R\. '), 'V': piece_after(v1, r'^V\. '), 'magn': piece_after(v1, r'^Ad Magn'),
          'oratio': piece_oratio(v1)}
    hc = A.first(v1, r'^Hymnus Vírginis Proles')
    VO['hymn'] = noted(VMC()['v1_hymn'], '"%s" (p. 1026, pdf 1102)' % hc['t'])
    VO['resp'] = noted(VO['resp'], 'printed with its repetition marked "—" before the second part')
    return VO

NEXT_VO = {'2027-01-14': lambda: vo_feast('S0115', 'v1'), '2027-01-16': vo_sunday1, '2027-01-20': vo_agnes1,
           '2027-01-27': lambda: vo_feast('S0128', 'v1'), '2027-01-28': lambda: vo_feast('S0129', 'v1'), '2027-01-30': vo_sexag1}

def vespers_spec(date, e):
    ve = e['vesperae']; f = wd(date)
    psal = vesp_feria_psalms(f)
    if ve['of'] == 'cur' and is_octoff(e): VO = vo_oct(e, 'v2')
    elif ve['of'] == 'cur':
        VO = vo_feast(e['key'], 'v2')
    else:
        if date in NEXT_VO: VO = NEXT_VO[date]()
        else:
            nx = eng(next_date(date))
            nk = (AUTO.get((nx['key'], nx['date'])) or (None, None, None))[-1] if nx else None
            if nk and nk in F: nx = dict(nx, key=nk)
            if is_octoff(nx): pass
            elif nx and nx['key'] in F and F[nx['key']].get('three'): raise SystemExit('%s: I Vespers of a feast of three lessons (§ XV.1, § III): not set up' % date)
            if is_octoff(nx): VO = vo_oct(nx, 'v1')
            elif nx and re.match(r'^Quad[1-6]$', str(nx['key'])) and nx.get('kind') == 'temporal':
                import season24 as SZ
                VO = SZ.lent_sunday_v1(date)
            elif nx and nx['key'] == '5a' and nx['cls'].startswith('SUN'): VO = vo_quinq1()
            elif nx and re.match(r'^Adv[1-4]$', str(nx['key'])) and nx.get('kind') == 'temporal':
                import adventus24 as AZ; VO = AZ.vo(nx['key'], 'v1', date)
            elif nx and re.match(r'Pent|Epi\dr$', str(nx['key'])) and nx.get('kind') == 'temporal' and not (nx['key'] in F and F[nx['key']].get('auto')):
                import tempora24 as TZ      # (Claude, 17 Dec 2026) I Vespers of a Sunday after the Octave of Trinity (f1c: p. 205, pdf 283; p. 789, pdf 869)
                try: psal, VO = TZ.sunday_v1(date)
                except TZ.NotHandled as x: raise SystemExit('%s: I Vespers of the following Sunday: %s' % (date, x))
            else:
                if nk and nk in BIG and ve['how'] == 'capitulo' and e['cls'] not in ('TD1', 'TD2'): VO = {x: y for x, y in vo_big(nk, 'v1').items() if x not in ('ant', 'psalms')}
                elif not (nx and nx['key'] in F and F[nx['key']].get('auto')): raise SystemExit('%s: Vespers of the following day (%s) not built yet' % (date, (nx or {}).get('title') or (nx or {}).get('key')))
                else: VO = vo_feast(nx['key'], 'v1')
        if ve['how'] == 'capitulo':
            VO['divide'] = 'Vespers of the following Office from the chapter (the psalms are those of the feria either way); the engine (js/orank.js), %s; § XII.9 (p. [23]): "Festa Duplicia, in paritate nobilitatis ... in concomitantia dividunt Vesperas a Capitulo"' % ve.get('cite', '')
    mems = mem_list(ve['memoriae'], date, 'vesp')
    return psal, VO, mems

POST1924 = {'S0118': 'S. Margaritæ ab Hungaria Virginis', 'S0131': 'S. Joannis Bosco Confessoris'}
POSTWHY = 'feast added after 1924, source to be read'
CITE62 = 'Brev. O.P. 1962, pars prior, p. %d (pdf %d) — feast added after 1924, text from the 1962 Breviary (Joseph\'s ruling)'
def post1924(date, e):
    """a feast the Breviary of 1924 does not have in its 1954 form: the Hours are opened and closed as the book orders, the
    feast's own parts are in præparatione; the Memoriae of the day are built"""
    day = A.Day(date, e)
    t = POST1924[e['key']]
    why = POSTWHY + (' (S. Margaret of Hungary, canonised 1943, Totum Duplex II classis in 1954; the 1924 book has B. Margaret, Semiduplex, on 26 January, pp. 1053-1054: not the 1954 Office)' if e['key'] == 'S0118' else '')
    for H in ('Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera'):
        opening(day, H, e, matins=(H == 'Matutinum'))
        prep(day, H, t, why)
        if H == 'Matutinum' and e['teDeum']:
            la, pg = te_deum(); add(day, H, la, pg, note='said by the engine (rank %s)' % e['rank'])
        if H == 'Laudes':
            for m in mem_list(e['laudes']['memoriae'], date, 'laud'): memoria_add(day, H, m)
        if H == 'Vespera':
            for m in mem_list(e['vesperae']['memoriae'], date, 'vesp'): memoria_add(day, H, m)
        A.conclusion(day, H, terminandi=(H != 'Prima'))
        if H == 'Prima': pretiosa(day, {'pretiosa': None}, e)
    compline24(day, e, 'dom' if e['completorium']['psalms'] == 'dom' else wd(date))
    return day

SIMPLE = {'S0114', 'S0115', 'S0116b', 'S0120', 'S0127', 'S0128', 'S0129', 'S0130b'}
def DAY(date, e):
    day = DAY0(date, e)
    en_final(day)
    return day

def DAY0(date, e):
    k = e['key']
    if e['cls'] == 'DEF':          # 2 November
        import souls24; return souls24.day(date, e)
    if date[5:] == '11-01' and datetime.date.fromisoformat(date).weekday() != 5:          # "Et statim (nisi Sabbatum fuerit) inchoëntur Vesperæ Defunctorum" (p. 1744, pdf 1820)
        import souls24; day = DAY1(date, e); souls24.vespers_dead(day); return day
    return DAY1(date, e)
def DAY1(date, e):
    k = e['key']
    A._used.clear()          # psalm_at() prefers a printing not yet used: the same choice whatever was built before
    # a feast that _auto() sets up from its label always goes through auto_day(), also when the day before, built first in the same run, has already put it into the tables for
    # its I Vespers: S. Pius X (3 Sept.) lost his own lesson, the opening of his hymn and the Gospel of the Pretiosa after 2 Sept. (gate54, 22 Dec 2026)
    if k not in F_OWN and k not in BIG_OWN and auto_ok(e): return auto_day(date, e)
    if k in SIMPLE and date[5:] == FEAST_DATE[k]:
        O = feast_office(date, e, k)
        if F[k]['names']: O['questions'].append(('Matutinum', 'N.', QNAME % ', '.join('%s %s' % (c, F[k]['names'][c]) for c in ('nom', 'gen', 'dat', 'acc', 'voc')), 'Brev. S.O.P. 1924, Proper p. %s' % book(F[k]['u'][0]), {'status': 'settled', 'ruling': RUL_N}))
        V = vespers_spec(date, e)
        day = build(date, e, O, V)
        if any(m['kind'] == 'bvm' for m in e['laudes']['memoriae']):
            day.question('Laudes', 'Memoria de S. Maria', 'Lauds of Saturday: the Memoria of Our Lady (Officium B. M. V. in Sabbato impeded): its own Lauds, pp. 132*-133*, are missing from the scan.', 'Brev. S.O.P. 1924, pp. 131*, 134*, 143*-146* (pdf 2029, 2032, 2041-2044)',
                         status='settled', ruling='Joseph 16 Dec 2026: use the Officium parvum B. M. V.; from the Nativity to the Purification its Ad Benedictus Ant. "Génuit puérpera" and Oratio "Deus, qui salútis" (p. 146*, pdf 2044), V. "Elégit eam Deus" (pp. 143*, 145*)')
        for H, ms in (('Laudes', O['mem_laud']), ('Vespera', V[2])):
            if any('ruling of 17 Dec 2026' in (m.get('note') or '') for m in ms):
                day.question(H, 'Memoriae', QMEM, 'Brev. S.O.P. 1924, pp. 76*, 84*, 87*, 42*-53*', status='settled', ruling=RUL_MEM)
        if e['season'] in SEPT: compline_sept(day, date)
        return day
    if is_octoff(e) and e['octaveOf'] == 'CorpusChristi' and e['cls'] == 'OCTD':          # "Omnia ut in Festo, servato modo Octavæ diei Solemnissimæ", with its own lessons (pp. 743-747, pdf 821-825)
        fe, kk, OF = oct_feast('CorpusChristi', date[:4]); BIG['CCoct'] = dict(BIG[kk], bl=merge_unit('CorpusChristi', 'CCoct'), md=date[5:]); e2 = dict(e, key='CCoct')
        O = big_office(date, e2, 'CCoct'); day = build(date, e2, O, vesp_of(date, e))
        return finish(day, date, e2, O)
    if e['kind'] == 'temporal' and after_easter(date) == 63:          # the Sunday within the octave of Corpus Christi (pp. 735-740, pdf 813-818)
        fe, kk, OF = oct_feast('CorpusChristi', date[:4]); cc_sunday(kk, date); e2 = dict(e, key='CCdom')
        O = big_office(date, e2, 'CCdom'); day = build(date, e2, O, vesp_of(date, e2)); TITLE['CCdom'] = 'Dominica infra Octavam Corporis Christi'
        return finish(day, date, e2, O)
    if is_octoff(e) and e['octaveOf'] == 'SCJ' or e['kind'] == 'temporal' and after_easter(date) == 70: return scj_day(date, e)
    if e['cls'] == 'BVM': return saturday_day(date, e)
    if k in ('Adv1', 'Adv2', 'Adv3', 'Adv4') and e['kind'] == 'temporal' and e['cls'].startswith('SUN'):
        import adventus24 as AZ; return AZ.sunday(date, e)
    if is_octoff(e):
        O = octave_office(date, e); day = build(date, e, O, vesp_of(date, e))
        return finish(day, date, e, O)
    if k in BIG and date[5:] == BIG[k]['md']:
        O = big_office(date, e, k)
        day = build(date, e, O, vesp_of(date, e))
        return finish(day, date, e, O)
    if e['kind'] == 'temporal' and e['season'] in SEPT and e['cls'] == 'FER' and e['lessons'] == 3 and date[5:] <= '02-28':
        return feria_sept(date, e)
    if k == '5aw' and e['kind'] == 'temporal': return feria_sept(date, e, ash=seg(*ASHSEG['f4']))
    if k in SUNU:
        O = sunday_office(date, e, k)
        day = build(date, e, O, vesp_of(date, e))
        return finish(day, date, e, O)
    if k in M62KEYS:
        O = m62_office(date, e)
        day = build(date, e, O, vesp_of(date, e))
        return finish(day, date, e, O)
    if k in POST1924: return post1924(date, e)
    if auto_ok(e):
        return auto_day(date, e)
    r = auto(k, e) if e['kind'] in ('feast', 'tfeast') and not in_jan(e) else None
    if r and r[0] == 'NH': raise SystemExit('%s: not handled: %s' % (date, r[1]))
    raise SystemExit('%s: no builder yet for %s (%s)' % (date, e['title'] or e['key'], e['rank']))

DUPLCL = ('D', 'TD', 'TD2', 'TD1', 'OCTD')
def compline_quad(day, date, e):
    """Compline from the Saturday after Ash Wednesday to the Wednesday of Holy Week: the Psalter's parts "A SABBATO POST CINERES AD
    SABBATUM ANTE DOMINICAM IN PASSIONE" and "A SABBATO ANTE DOMINICAM IN PASSIONE AD CENAM DOMINI EXCLUSIVE" (pp. 52-53, pdf
    130-131, read on the page image 17 Dec 2026; p. 463, pdf 541), on ferias, Sundays and feasts alike:
      - R. In pace on Saturdays, Sundays, Duplex and Totum Duplex feasts "ad utrumque Completorium", else R. In manus; from the Saturday
        before Passion Sunday R. In manus, without the Glória Patri except on the feasts of the Saints;
      - the hymn Christe, qui lux es "quotidie usque ad diem Cenæ exclusive, etiam in festis Sanctorum";
      - at the Nunc dimittis Ant. Evígila, from the Saturday before the III Sunday Ant. Média vita with its V., from the Saturday before
        Passion Sunday Ant. O Rex glorióse, "exceptis Festis beatæ Virginis"."""
    import season24 as SZ
    H = 'Completorium'; d = datetime.date.fromisoformat(date); n = (SZ.easter(d.year) - d).days
    if not 4 <= n <= 43: return
    nxt = eng(next_date(date)); o = nxt if e['vesperae']['of'] == 'next' else e
    if is_bvm(full_title(o.get('title') or '')) and o['kind'] in ('feast', 'tfeast', 'temporal') and o['cls'] in DUPLCL and not re.search(r'JOSEPH|Joseph', o.get('title') or ''):
        raise SystemExit('%s: Compline of a feast of Our Lady in Lent (pp. 52-53: "exceptis Festis beatæ Virginis") not set up' % date)
    L = SZ.psec(('dom', 'comp'), r'^A SABBATO POST CINERES', r'^A SABBATO ANTE DOMINICAM IN PASSIONE'); LP = SZ.psec(('dom', 'comp'), r'^A SABBATO ANTE DOMINICAM IN PASSIONE AD CENAM', r'^A SABBATO POST PASCHA')
    pas = n <= 15; saint = o['kind'] in ('feast', 'tfeast'); pace = not pas and (d.weekday() in (5, 6) or o['cls'] in DUPLCL)
    hi = find(L, r'^Hymnus$'); he = next(k for k in range(hi + 1, len(L)) if re.search(r'^Amen\.?$', L[k]['t']))
    hl, hp = A.lines_of(L[hi + 1:he + 1]); hl[-1] = 'Amen.'
    hr = A.first(S.blocks(541, 541), r'^¶ Hymnus Christe, qui lux es')
    if pas: ab, rub, vb = A.first(LP, r'^Ant\. O Rex glorióse'), A.first(LP, r'^¶\s*Sequens Antiphona dicatur ad Nunc dimittis quotidie, exceptis'), None
    elif n <= 29: ab, rub, vb = A.first(L, r'^Ant\. Média vita'), A.first(L, r'^¶\s*Sequens vero Antiphona cum suo V'), True
    else: ab, rub, vb = A.first(L, r'^Ant\. Evígila'), A.first(L, r'^¶\s*Sequens Antiphona dicatur ad Nunc dimittis quotidie usque ad Sabbatum ante Dominicam iij'), None
    nk = next(k for k, r in PS.items() if r['head'].startswith('Canticum Simeonis')); done = set()
    for r in list(day.h[H]):
        la = day.b[r[0]]
        if la.startswith('<h>Responsorium breve</h>') and 'In manus tuas' in la:
            if pace:
                rr = A.first(L, r'^R\. In pace in idípsum'); rq = A.first(L, r'^¶ Sequens R\. In pace dicatur tantum')
                m = re.match(r'^R\. (In pace in idípsum,? \* Dórmiam et requiéscam\.) (Non repetatur, sed immediate dicatur V\.) (Si dédero somnum óculis meis, et pálpebris meis dormitatiónem\. Dórmiam\. Glória\. )R\. (In pace\.)$', re.sub(r'\s+', ' ', rr['t'].strip()))
                if not m: raise SystemExit('Compline, R. In pace not read as expected: %r' % rr['t'])
                SZ.swap(day, H, r, '<h>Responsorium breve</h>\n<r>℟.</r> %s\n<n>%s</n>\n<r>℣.</r> %s%s' % m.groups(), cite([rr['pg'], rq['pg']]) + '; "%s" (p. 52, pdf 130)' % rq['t'].lstrip('¶ '))
            elif pas and not saint:
                om = A.first(LP, r'^Omisso R\. In pace'); rp = A.first(LP, r'^R\. In manus tuas')
                m = re.match(r'^R\. (In manus tuas Dómine \* Comméndo spíritum meum\. In manus\.) V\. (Redemísti me Dómine, Deus veritátis\. Comméndo\.) (Et omisso Glória Patri\.?,? reincipitur R\. In manus\.)', rp['t'])
                if not m: raise SystemExit('Compline, Passiontide R. In manus not read as expected: %r' % rp['t'])
                SZ.swap(day, H, r, '<h>Responsorium breve</h>\n<n>%s</n>\n<r>℟.</r> %s\n<r>℣.</r> %s\n<n>%s</n>\n<r>℟.</r> In manus.' % ((om['t'],) + m.groups()), cite([om['pg'], rp['pg']]) + '; p. 53 (pdf 131, read on the page image)')
            else: day.k[r[0]] += '; ' + ('"(In Festis tamen Sanctorum dicitur R. In manus cum Glória Patri)" (p. 53, pdf 131)' if pas else '"Ceteris autem diebus, dicatur R. In manus" (p. 52, pdf 130)')
            done.add('R')
        elif la.startswith('<h>Hymnus</h>') and 'Te lucis' in la:
            SZ.swap(day, H, r, '<h>Hymnus</h>\n' + '\n'.join(hl), cite(hp + [L[hi]['pg']]) + '; "%s" (p. 463, pdf 541)' % hr['t'].lstrip('¶ ')); done.add('hymn')
        elif la.startswith('<h>Canticum: Nunc dimittis</h>'):
            at = re.sub(r'^Ant\.\s*', '', re.sub(r'\s+', ' ', ab['t'])); vt = None
            if vb:
                m = re.match(r'^(Média vita .*? tradas nos\.) V\.? (Ne projícias .*? Dómine\.) (Sancte Deus\.\.\.) Cetera non mutantur\.$', at)
                if not m: raise SystemExit('Compline, Ant. Média vita not read as expected: %r' % at)
                at, vt = m.group(1), '<r>℣.</r> %s\n%s' % (m.group(2), m.group(3))
            ll, en, pg, _ = A.psalm_rows(nk, at, ab['pg'])
            if vt: ll += '\n' + vt; en += '\n' + A.english(vt)[0]
            SZ.swap(day, H, r, '<h>Canticum: Nunc dimittis</h>\n' + ll, cite(pg + [rub['pg']]) + '; "%s" (p. 53, pdf 131)' % rub['t'].lstrip('¶ '), en='<h>Canticle: Nunc dimittis</h>\n' + en); done.add('nunc')
    if done != {'R', 'hymn', 'nunc'}: raise SystemExit('%s Compline: Lent parts placed: %s' % (date, sorted(done)))

INFRASEPT = re.compile(r',? ?allelúia\. ?\((?:Infra|A) Septuagesimam? non dicitur [Aa]llelúia\.?(?:, sed ([^()]+?))?\)\.?')
def sept_out(day):
    """after Septuagesima: "... regnum ætérnum, allelúia. (Infra Septuagesimam non dicitur allelúia.)" (the Commune Apostolorum)"""
    import season24 as SZ
    for H, rows in day.h.items():
        for r in rows:
            la = day.b.get(r[0], '')
            if INFRASEPT.search(la):
                SZ.swap(day, H, r, INFRASEPT.sub(lambda m: (', ' + m.group(1).rstrip('.') if m.group(1) else '') + '.', la), day.k.get(r[0], '') + '; "(Infra Septuagesimam non dicitur allelúia.)": the Allelúia left out')

def bvm_rbr(hk):
    """"Infra Septuagesimam non dicitur Allelúia in Responsoriis Horarum" (p. 11*, pdf 1911): the three responsories as printed without it on
    the Annunciation (pp. 1188-1189, pdf 1266-1267)"""
    rx = {'tert': r'^R\. Sancta Dei Génitrix, \* Virgo', 'sext': r'^R\. Post partum Virgo \* Invioláta', 'non': r'^R\. Speciósa facta es, \* Et suávis'}[hk]
    b = A.first(blocks(1266, 1267), rx)
    if b is None: raise SystemExit('the responsory of %s without Allelúia not found (pdf 1266-1267)' % hk)
    return P([b['t'].replace('Inter céde', 'Intercéde').replace('semper Maria.', 'semper María.')], [b['pg']], note='"Infra Septuagesimam non dicitur Allelúia in Responsoriis Horarum" (p. 11*, pdf 1911): as printed without it on 25 March')

def ben9_bvm(u, date):
    """the nine benedictions printed in the Nocturns of the Feasts of Our Lady (pp. 4*-10*), or in the feast's own"""
    def of(u_): return [(re.sub(r'^Benedictio\s*|\s*R\. Amen\.?$', '', re.sub(r'\s+', ' ', b['t'])), b['pg']) for k in ('n1', 'n2', 'n3') for b in u_.get(k, []) if re.match(r'^Benedictio\s+\S', b['t'])]
    own, com = of(u), of(CM('BVM')['u'])
    if len(com) != 9: raise SystemExit('In Festis B. M. V.: %d benedictions' % len(com))
    if own and len(own) not in (9,) and {a for a, _ in own} - {a for a, _ in com}: raise SystemExit('%s: %d benedictions of its own' % (date, len(own)))
    return own if len(own) == 9 else com

BVMD = re.compile(r'(?:(?<=\n)|(?<=\. ))(?:Deo Patri sit glória|Præsta,? Pater,? piíssime|Præsta,? Pater omnípotens|Glória tibi,? Dómine|Patri,? perénnis glória|Sit laus Patri|Laus et perénnis glória|Sit,? Christe,? [Rr]ex piíssime|Laus,? honor)[^§]*$', re.S)
def bvm_hymn(la, pgs=False):
    """a hymn with the two last strophes of the Feasts of Our Lady in place of its doxology: "Dicantur etiam ad Laudes et ad omnes Horas,
    Vesperis tantum exceptis" (p. 2*, pdf 1902); at Compline "In fine Hymni dicantur duæ Strophæ María Mater et Glória tibi"""
    if 'Qui natus es de Vírgine' in la: return None
    h = CM('BVM')['C']['mat_hymn']['l']; i = next(k for k, l in enumerate(h) if l.startswith('María, mater grátiæ') or l.startswith('María Mater grátiæ') or l.startswith('María, Mater grátiæ'))
    st = [l for l in h[i:] if l.strip()]
    if not st[-1].endswith('Amen.'): st.append('Amen.')
    m = None
    for m in BVMD.finditer(la): pass
    if not m: raise SystemExit('a hymn without the doxology to be replaced: %r' % la[-100:])
    return la[:m.start()].rstrip() + '\n' + '\n'.join(st)

def bvm_compl(day, key, oct_seg=None):
    """Compline of a feast of Our Lady: the antiphons over the Sunday's psalms and at the Nunc dimittis, and the end of the hymn (p. 1*-2*,
    pdf 1901-1902, "AD UTRUMQUE COMPLETOR."), or the feast's own"""
    import season24 as SZ
    H = 'Completorium'; u = big_fp(key)[0] if oct_seg is None else {}
    def seg_(u_):
        for k in ('v1', 'v2'):
            bl = u_.get(k, []); i = find(bl, r'^(AD |IN )?UTRUMQUE COMPLETOR|^Ad utrumque Complet|^AD COMPLETORIUM$')          # the Assumption: "AD COMPLETORIUM ... Ant. Sub tuum præsídium" (p. 1509, pdf 1587)
            if i is not None: return bl[i:]
        return None
    CST = STOP[:-1] + r'|In fine Hymn|In Hymno|Prædictæ|Sic dicatur|Hymnus)'
    own = seg_(u) if oct_seg is None else oct_seg; com = seg_(CM('BVM')['u'])
    def get(rx):
        for q in (own, com):
            if q is None: continue
            p = piece_after(q, rx, stop=CST)
            if p: return p
        raise SystemExit('Compline of Our Lady: %s not found' % rx)
    a = get(r'^Super Psalmos (Dominicæ )?Ant\.'); n = get(r'^Ad Nunc dimittis Ant\.')
    at, nt_ = (tp_strip(x) for x in (a, n)); at = ant_of(at['l'][0]); nt2 = ant_of(nt_['l'][0]); seen = set()
    for r in list(day.h[H]):
        la = day.b[r[0]]
        if la.startswith('<h>Hymnus</h>'):
            x = bvm_hymn(la)
            if x: SZ.swap(day, H, r, x, day.k[r[0]] + '; "In fine Hymni dicantur duæ Strophæ María Mater et Glória tibi" (p. 2*, pdf 1902)')
            seen.add('h')
        elif la.startswith('<h>Canticum: Nunc dimittis'):
            x = re.sub(r'<r>Ant\.</r> [^\n]*', lambda m: '<r>Ant.</r> ' + nt2, la); SZ.swap(day, H, r, x, day.k[r[0]] + '; Ant. ' + cite(n['pg'], False)); seen.add('n')
        elif '<r>Ant.</r>' in la and ('<h>Psalmi</h>' in la or '<r>Psalmus' in la):
            x = re.sub(r'<r>Ant\.</r> [^\n]*', lambda m: '<r>Ant.</r> ' + at, la); SZ.swap(day, H, r, x, day.k[r[0]] + '; Ant. ' + cite(a['pg'], False)); seen.add('a')
    if seen != {'h', 'n', 'a'}: raise SystemExit('Compline of Our Lady: only %s replaced' % seen)

def bvm_post(day, key):
    """what the Feasts of Our Lady change in Lauds and the Hours (pp. 2*, 11*): the last strophes of the hymns, the V. at Prime"""
    import season24 as SZ
    for H in ('Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona'):
        for r in list(day.h[H]):
            la = day.b[r[0]]
            if la.startswith('<h>Hymnus</h>'):
                if H == 'Laudes' and not BVMD.search(la): continue          # a hymn of another metre
                x = bvm_hymn(la)
                if x: SZ.swap(day, H, r, x, day.k[r[0]] + '; the two last strophes María Mater and Glória tibi: "Dicantur etiam ad Laudes et ad omnes Horas, Vesperis tantum exceptis" (p. 2*, pdf 1902)')
            elif H == 'Prima' and la.startswith('<h>Responsorium breve</h>'):
                x = re.sub(r'Qui sedes ad d[eé]xteram Patris\.?', 'Qui natus es de Vírgine María.', la)
                if x == la: raise SystemExit('Prime of Our Lady: the V. not found')
                SZ.swap(day, H, r, x, day.k[r[0]] + '; "R. Jesu Christe. V. Qui natus es de Vírgine María" (p. 11*, pdf 1911)')

# ------------------------------------------------------------------ the octaves that mark the Offices within them (Claude, 17 Dec 2026)
# The Assumption (p. 1516, pdf 1592; p. 1511, 1517), the Rosary (p. 1646, 1652, pdf 1722, 1728), the Immaculate Conception (p. 983, 990, pdf
# 1057, 1064): "duæ ultimæ Strophæ María Mater grátiæ, et Glória tibi Dómine ... in fine omnium Hymnorum ejusdem metri per totam Octavam,
# etiam in Festis Sanctorum, nisi in Officio Dominicæ"; "Sic dicatur Completorium per totam Octavam, etiam in Festis Sanctorum"; Prime's
# "V. Qui natus es de Vírgine María ... per totam Octavam". Corpus Christi (pdf 797, 807): the one strophe Glória tibi Dómine,
# the Nunc dimittis antiphon and the same V.
def octave_of(date):
    import season24 as SZ
    d = datetime.date.fromisoformat(date); D_ = datetime.timedelta
    r = datetime.date(d.year, 10, 1); r += D_(days=(6 - r.weekday()) % 7)
    for k, a, n in (('S0815', datetime.date(d.year, 8, 15), 7), ('S1007', r, 7), ('S1208', datetime.date(d.year, 12, 8), 7), ('CorpusChristi', SZ.easter(d.year) + D_(days=60), 7), ('Nativitas', datetime.date(d.year if d.month == 12 else d.year - 1, 12, 25), 11)):
        if a <= d <= a + D_(days=n): return k
    return None
OCTMARK = {'S0815': ((1587, 1587), 1592), 'S1007': ((1722, 1722), 1722), 'S1208': ((1057, 1057), 1057), 'CorpusChristi': ((797, 797), 797), 'Nativitas': (None, 331)}          # p. 253 (pdf 331): "Ista Stropha ... dicatur ad omnes Hymnos ejusdem metri, etiam in festis Sanctorum, usque ad Epiphaniam exclusive"
def metre8(txt):
    """True when the verses of a hymn (each begins with a capital letter) have eight syllables, elisions counted"""
    n = []
    for v in re.split(r'\n|(?<=[\w,.:;!?]) (?=[A-ZÁÉÍÓÚÆŒ])', txt):
        w = src24.plain(v).lower().replace('j', 'i')
        w = re.sub(r'[^a-z ]', ' ', w).strip()
        if len(w) < 12: continue
        w = re.sub(r'qu', 'q', w); w = re.sub(r'gu(?=[aeiou])', 'g', w); w = re.sub(r'ae|oe|au', 'a', w); w = re.sub(r'(^| )i(?=[aeou])', r'\1j', w); w = re.sub(r'(?<=[aeou])i(?=[aeou])', 'j', w)
        w = re.sub(r'[aeiouy]m? h?(?=[aeiou])', '', w)
        n.append(len(re.findall(r'[aeiouy]', w)))
    if 'Collísor hostis cállidi' in txt or 'turba paupércula' in txt: return False          # verses of 8, 8 and 7 (S. Francisci, p. 1678)
    return bool(n) and sum(1 for x in n if x == 8) >= 0.4 * len(n) and sum(1 for x in n if x == 7) < 0.3 * len(n)
def octave_marks(day, date, e):
    import season24 as SZ
    if 68 <= after_easter(date) <= 75 and (e.get('inSolemnOctave') or e.get('octaveOf') == 'SCJ') and not BIG.get(e['key'], {}).get('bvm'):
        for r in list(day.h['Prima']):
            la = day.b[r[0]]
            if la.startswith('<h>Responsorium breve</h>') and 'Qui sedes ad d' in la:
                SZ.swap(day, 'Prima', r, re.sub(r'Qui sedes ad d[eé]xteram Patris', 'Qui Corde fundis grátiam', la), day.k[r[0]] + '; "In Prima V. propr. per totam oct." (Ordo S.O.P. 1944, 16 June)')
    nx = eng(next_date(date)) if e['vesperae']['of'] == 'next' else e
    sunday = lambda x: str(x.get('cls') or '').startswith('SUN')
    # the Sunday within the octave of Corpus Christi too: "Prædicta Stropha ... dicatur per totam Octavam Corporis Christi ad omnes Hymnos ejusdem metri",
    # "Eodem modo dicatur Completorium per totam Octavam" (p. 717, pdf 797; Ordo 1944, 11 June: "Compl. oct.")
    of_ = lambda x: octave_of(x['date']) if not sunday(x) or octave_of(x['date']) == 'CorpusChristi' else None
    k1 = of_(e); k2 = of_(nx) if nx else None
    def close(H, k):
        for r in list(day.h[H]):
            la = day.b[r[0]]
            if la.startswith('<h>Hymnus'):
                if 'post Stropham De ténebris misériæ, etc. adduntur' in la and 'Qui natus es de Vírgine,\n' not in la:          # S. Francisci, Matins (p. 1672, pdf 1748)
                    SZ.swap(day, H, r, la.rstrip() + '\n' + bvm_hymn('x\nDeo Patri sit glória').split('\n', 1)[1], day.k[r[0]] + '; the two strophes by that rubric, as printed in his I Vespers (p. 1671, pdf 1747)'); continue
                x = re.sub(r'(ante ultimam Stropham dicatur) María Mater grátiæ, ut in j Vesperis\.</n>', r'\1:</n>\nMaría Mater grátiæ, Mater misericórdiæ, Tu nos ab hoste prótege, Et hora mortis súscipe.', la)
                if x != la: SZ.swap(day, H, r, x, day.k[r[0]] + '; the strophe as printed in the I Vespers (p. 1686, pdf 1764)'); continue          # S. Ludovici Bertrandi, Matins (p. 1687, pdf 1765)
                body = re.sub(r'<[hrn]>.*?</[hrn]>', '', la, flags=re.S)
                if 'Qui natus es de Vírgine' in la or 'Verbum supérnum pródiens' in body or 'Quæ sacra per Mystéria' in la: continue          # the Rosary's own hymns end with Sit Trinitáti (p. 1646)
                ls = [l for l in body.strip().split('\n') if l.strip() and l.strip() != 'Amen.']
                if not metre8('\n'.join(ls)): continue
                if 'Sis Jesu nostrum gáudium' in la or 'Te nostra Jesu vox sonet' in la or 'Tibi laus, honor nóminis' in la: continue          # the hymns of the Holy Name end as they are printed for it (pp. 322-329, pdf 400-407)
                if re.search(r'<n>(¶ ?)?(Infra Oct|Præcedens Stropha)', la) and 'etc. adduntur' not in la: continue          # the feast prints its own way for the octave
                m = None
                for m in BVMD.finditer(la): pass
                if not m and re.search(r'Jungas precántes sérvulos,? In sempitérna sæcula\.\s*Amen\.\s*$', la):          # the Martyrs' hymn ends with a prayer, not with a doxology: the strophes after it
                    st = bvm_hymn('x\nDeo Patri sit glória').split('\n', 1)[1]
                    if k in ('CorpusChristi', 'Nativitas'): st = 'Glória tibi Dómine, Qui natus es de Vírgine,\nCum Patre et Sancto Spíritu, In sempitérna sæcula.\nAmen.'
                    SZ.swap(day, H, r, re.sub(r'\s*Amen\.\s*$', '', la) + '\n' + st, day.k[r[0]] + '; the strophes of the octave "in fine omnium Hymnorum ejusdem metri ... etiam in Festis Sanctorum": ' + cite([OCTMARK[k][1]], False))
                    day.question(H, 'Hymnus', 'Within the octave the book puts its strophes "in fine omnium Hymnorum ejusdem metri". The Martyrs\' hymn Ætérna Christi múnera has no doxology; its last strophe is the prayer "Te nunc Redémptor". The octave\'s strophes are given after it, nothing left out. Is that right?', cite([OCTMARK[k][1]], False))
                    continue
                if not m and 'post Stropham De ténebris misériæ, etc. adduntur' in la:          # S. Francisci, Matins (p. 1672, pdf 1748)
                    SZ.swap(day, H, r, la.rstrip() + '\n' + bvm_hymn('x\nDeo Patri sit glória').split('\n', 1)[1], day.k[r[0]] + '; the two strophes by that rubric, as printed in his I Vespers (p. 1671, pdf 1747)'); continue
                if not m:
                    if 'Adjúnge cæli cœtibus' in la: continue          # S. Hyacinthi (p. 1521, pdf 1597): his own last strophe, "Præcedens Stropha dicatur tantum infra Octavam Assumptionis"
                    raise SystemExit('%s %s: within the octave a hymn whose last strophe is not known: %r' % (date, H, la[-90:]))
                x = la[:m.start()].rstrip() + '\nGlória tibi Dómine, Qui natus es de Vírgine,\nCum Patre et Sancto Spíritu, In sempitérna sæcula.\nAmen.' if k in ('CorpusChristi', 'Nativitas') else bvm_hymn(la)
                SZ.swap(day, H, r, x, day.k[r[0]] + '; the end of the hymns of this metre within the octave, "etiam in Festis Sanctorum": ' + cite([OCTMARK[k][1]], False))
            elif H == 'Prima' and la.startswith('<h>Responsorium breve</h>') and 'Qui sedes ad d' in la:
                SZ.swap(day, H, r, re.sub(r'Qui sedes ad d[eé]xteram Patris\.?', 'Qui natus es de Vírgine María.', la), day.k[r[0]] + '; "V. Qui natus es de Vírgine María ... per totam Octavam, etiam in Festis Sanctorum"')
    if k1:
        for H in ('Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona'): close(H, k1)
    if k2:
        close('Vespera', k2)
        if k2 == 'Nativitas': return          # its Compline: proper24.nat_compline
        sg = seg(*OCTMARK[k2][0], r'^AD COMPLETORIUM')
        if k2 == 'CorpusChristi':
            n = piece_after(sg, r'^Ad Nunc dimittis Ant\.')
            for r in list(day.h['Completorium']):
                la = day.b[r[0]]
                if la.startswith('<h>Canticum: Nunc dimittis') and 'Panis quem ego' not in la: SZ.swap(day, 'Completorium', r, re.sub(r'<r>Ant\.</r> [^\n]*', lambda m: '<r>Ant.</r> ' + ant_of(n['l'][0]), la), day.k[r[0]] + '; Ant. ' + cite(n['pg'], False))
            close('Completorium', k2)
        elif 'lílium: ora pro nobis' not in ' '.join(day.b[r[0]] for r in day.h['Completorium']) or k2 == 'S0815' and 'Sub tuum præsídium' not in ' '.join(day.b[r[0]] for r in day.h['Completorium']): bvm_compl(day, None, sg)

DOXL = re.compile(r'^(?:¶ )?(?:(?:Hæc ultima Stropha|Prædicta ultima Stropha)\b.*dicatur etiam in fine Hymnorum ad Horas|Sic terminantur omnes Hymni usque ad Completorium sequentis diei inclusive)')
STRP = r'^(Glória tibi,? Dómine|Jesu,? tibi sit glória)'          # the last strophes the feasts of the Lord name
def own_post(day, u):
    """what a feast of the Lord changes in the Hours by its own rubrics: the last strophe of the hymns ("Hæc ultima Stropha Glória tibi Dómine,
    dicatur etiam in fine Hymnorum ad Horas") and the V. at Prime ("et ad eam in Responsorio V. Qui apparuísti hódie")"""
    import season24 as SZ
    bl = [b for k in u for b in u[k]]
    vb_ = A.first(bl, r'^R\. Iesu Christe\. V\. Qui Corde fundis grátiam')          # the Sacred Heart (1962, p. 65)
    if vb_:
        for q in list(day.h['Prima']):
            la = day.b[q[0]]
            if la.startswith('<h>Responsorium breve') and 'Qui sedes ad d' in la: SZ.swap(day, 'Prima', q, re.sub(r'Qui sedes ad d[eé]xteram Patris', 'Qui Corde fundis grátiam', la), day.k[q[0]] + '; "%s" %s' % (vb_['t'], cite([vb_['pg']], False)))
    r = A.first(bl, DOXL.pattern)
    if r is not None:
        i = bl.index(r); j = next((k for k in range(i - 1, -1, -1) if re.match(STRP, bl[k]['t'])), None)
        st = next((b for b in bl if re.match(STRP, b['t'])), None) if j is None else bl[j]
        if st is None: raise SystemExit('the strophe named by %r not found' % r['t'][:60])
        sx = re.sub(r'\s*Amen\.?$', '', re.sub(r'\s+', ' ', st['t'])) + '\nAmen.'
        for H in ('Prima', 'Tertia', 'Sexta', 'Nona'):
            for q in list(day.h[H]):
                la = day.b[q[0]]
                if la.startswith('<h>Hymnus</h>'):
                    m = None
                    for m in BVMD.finditer(la): pass
                    if not m: raise SystemExit('%s: the doxology of the hymn not found' % H)
                    SZ.swap(day, H, q, la[:m.start()].rstrip() + '\n' + sx, day.k[q[0]] + '; "%s" (%s)' % (r['t'].lstrip('¶ '), cite([r['pg']], False)))
    m = None
    for b in bl:
        m = re.search(r'ad eam in Responsorio V(?:\.|ersus[.:·]?) (Qui [^.]+)\.', re.sub(r'\s+', ' ', b['t']))
        if m: break
    if m and 'natus es de Vírgine' not in m.group(1):
        for q in list(day.h['Prima']):
            la = day.b[q[0]]
            if la.startswith('<h>Responsorium breve</h>'):
                x = re.sub(r'Qui sedes ad d[eé]xteram Patris\.?', m.group(1) + '.', la)
                if x == la: raise SystemExit('Prime: the V. to be replaced not found')
                SZ.swap(day, 'Prima', q, x, day.k[q[0]] + '; "%s" (%s)' % (m.group(0).rstrip('.'), cite([b['pg']], False)))

def own_compl(day, u):
    """the last strophe of the hymn at Compline named by the feast (Transfiguration: "Utrumque Completorium de Dominica, et in eo ultima Stropha Hymni:")"""
    import season24 as SZ
    nb_ = next((b for k in u for b in u[k] if b['t'].startswith('Ad Nunc dimittis Ant. Allelúia. Hauriétis')), None)
    if nb_:          # the Sacred Heart (1962, p. 52 and 69): its own antiphon at the Nunc dimíttis
        for q in list(day.h['Completorium']):
            la = day.b[q[0]]
            if la.startswith('<h>Canticum: Nunc dimittis') and 'Hauriétis' not in la: SZ.swap(day, 'Completorium', q, re.sub(r'<r>Ant\.</r> [^\n]*', lambda m: '<r>Ant.</r> ' + ant_of(nb_['t']), la), day.k[q[0]] + '; the antiphon: ' + cite([nb_['pg']], False))
    bl = [b for k in u for b in u[k]]; r = A.first(bl, r'^Utrumque Completorium de Dominica, et in eo ultima Stropha Hymni')
    if r is None:
        r = A.first(bl, r'^Sic terminantur omnes Hymni usque ad Completorium sequentis diei inclusive')          # Christ the King (suppl. p. 1, pdf 2131)
        if r is None: return
        x_ = next(b for b in bl if re.match(STRP, b['t']))
    else: x_ = bl[bl.index(r) + 1]
    sx = re.sub(r'\s*Amen\.?$', '', re.sub(r'\s+', ' ', x_['t'])) + '\nAmen.'
    for q in list(day.h['Completorium']):
        la = day.b[q[0]]
        if la.startswith('<h>Hymnus</h>'):
            m = None
            for m in BVMD.finditer(la): pass
            SZ.swap(day, 'Completorium', q, la[:m.start()].rstrip() + '\n' + sx, day.k[q[0]] + '; "%s" (%s)' % (r['t'].rstrip(':'), cite([r['pg']], False)))

def compl_of_vespers(day, date, e):
    """what the feast whose Vespers are said changes in Compline (Our Lady's feasts, pp. 1*-2*; the Transfiguration)"""
    nx_ = eng(next_date(date)) if e['vesperae']['of'] == 'next' else e
    k_ = nx_ and (AUTO.get((nx_['key'], nx_['date'])) or (None, None, nx_['key']))[-1]
    if k_ in BIG and BIG[k_].get('bvm'): bvm_compl(day, k_)
    elif k_ in BIG: own_compl(day, big_fp(k_)[0])

def dolores(day, date, e):
    """the Seven Sorrows (15 Sept.; rub54 no. 12, part54c A1; all three places read on the page images 22 Dec 2026). "AD UTRUMQUE COMPLETORIUM ... In fine Hymni dicantur hæ duæ Strophæ Pii
    Maríæ sérvuli ... Sit summa Christo glória" (p. 1599, pdf 1675); Prime: "et ad eam in Responsorio V. Qui passus es coram Vírgine María. - In fine Hymnorum duæ ultimæ Strophæ ut in
    Laudibus" (p. 1610, pdf 1686), of the hymn Summæ Deus cleméntiæ (p. 1609, pdf 1685)"""
    import season24 as SZ
    def two(pg):
        bl = blocks(pg, pg); t = ' '.join(b['t'] for b in bl); m = re.search(r'Pii Maríæ sérvuli,.*?Matrísque det Compássio\.', re.sub(r'\s+', ' ', t))
        if not m: raise SystemExit('the two strophes of the Seven Sorrows not read (pdf %d)' % pg)
        q = restanza([m.group(0)], ['Pii Maríæ', 'Sit summa Christo']); return q
    def put(H, pg, why):
        for r in list(day.h[H]):
            la = day.b[r[0]]
            if not la.startswith('<h>Hymnus</h>'): continue
            i = la.find('María, mater grátiæ')
            if i < 0: raise SystemExit('%s: the strophe María mater grátiæ not found' % H)
            st = [l for l in two(pg) if l.strip()]
            SZ.swap(day, H, r, la[:i] + '\n'.join(st) + '\nAmen.', re.sub(r'; "(In fine Hymni dicantur duæ Strophæ|the two last strophes).*$', '', day.k[r[0]]) + '; ' + why)
    nx = eng(next_date(date)) or {}
    if e['key'] == 'S0915' or e['vesperae']['of'] == 'next' and nx.get('key') == 'S0915': put('Completorium', 1675, '"In fine Hymni dicantur hæ duæ Strophæ" (p. 1599, pdf 1675)')
    if e['key'] == 'S0915':
        for H in ('Prima', 'Tertia', 'Sexta', 'Nona'): put(H, 1685, '"In fine Hymnorum duæ ultimæ Strophæ ut in Laudibus" (p. 1610, pdf 1686; the hymn of Lauds, p. 1609, pdf 1685)')
        for r in list(day.h['Prima']):
            la = day.b[r[0]]
            if la.startswith('<h>Responsorium breve</h>'):
                x = la.replace('Qui natus es de Vírgine María', 'Qui passus es coram Vírgine María')
                if x == la: raise SystemExit('Prime of the Seven Sorrows: the V. not found')
                SZ.swap(day, 'Prima', r, x, day.k[r[0]] + '; "et ad eam in Responsorio V. Qui passus es coram Vírgine María" (p. 1610, pdf 1686)')

def finish(day, date, e, O):
    if e['key'] in BIG and BIG[e['key']].get('bvm'): bvm_post(day, e['key'])
    elif e['key'] in BIG: own_post(day, big_fp(e['key'])[0])
    compl_of_vespers(day, date, e)
    if date[5:] in ('09-14', '09-15'): dolores(day, date, eng(date))
    octave_marks(day, date, e)
    if e['season'] == 'adv':          # p. 214 (pdf 292)
        import season24 as SZ
        for r in list(day.h['Prima']):
            la = day.b[r[0]]
            if la.startswith('<h>Responsorium breve</h>') and 'Qui sedes ad d' in la:
                SZ.swap(day, 'Prima', r, re.sub(r'Qui sedes ad d[eé]xteram Patris\.?', 'Qui ventúrus es in mundum.', la), day.k[r[0]] + '; "Versus Qui ventúrus es in mundum, dicatur ad Primam per totum Adventum, etiam in festis Sanctorum, nisi aliter notetur" (p. 214, pdf 292)')
    if e.get('athanasian') and e['kind'] != 'temporal' and not any('Quicúmque vult' in day.b.get(r[0], '') for r in day.h['Prima']):
        import tempora24 as TZ
        TZ.athanasian(day)          # "Post Psalmos Deus in nómine tuo, etc. pag. 27 dicatur Symbolum Quicúmque vult salvus esse, pag. 28" (p. 714, pdf 792)
    if date[5:] == '06-24':          # p. 1354 (pdf 1430, seen on the page image 22 Dec 2026): "Ultima verba hujus Antiphonæ, scilicet Benedíctus Dóminus Deus Israël, hodie omittuntur in Cantico Zachariæ"
        import season24 as SZ
        for r in list(day.h['Laudes']):
            la = day.b[r[0]]
            if la.startswith('<h>Canticum: Benedictus') and '<n>Ultima verba' not in la:
                SZ.swap(day, 'Laudes', r, re.sub(r'(\n<r>Canticum Zachariæ[^\n]*)', lambda m: '\n<n>Ultima verba hujus Antiphonæ, scilicet Benedíctus Dóminus Deus Israël, hodie omittuntur in Cantico Zachariæ, quod, præmissa dicta Antiphona, sic debet incipere: Quia visitávit et fecit redemptiónem plebis suæ.</n>' + m.group(1), la, count=1).replace('§' + PS[zach()]['la'], '§' + PS['C:canticum_zachariae_24_junii']['la']), day.k[r[0]] + '; "hodie omittuntur in Cantico Zachariæ, quod ... sic debet incipere: Quia visitávit et fecit redemptiónem plebis suæ" (p. 1354, pdf 1430)')
    if octave_of(date) != 'S1007':          # SS. Angelorum Custodum, p. 1665 (pdf 1743): the strophe is said only when the day falls within the octave of the Rosary
        import season24 as SZ
        for r in list(day.h.get('Laudes', [])):
            la = day.b[r[0]]
            x = re.sub(r'\n<n>¶ Infra Octavam SS\. Rosarii, ante ultimam Stropham Deo Patri, dicatur sequens:</n>\nMaría Mater grátiæ,[^\n]*', '', la)
            if x != la: SZ.swap(day, 'Laudes', r, x, day.k[r[0]] + '; "Infra Octavam SS. Rosarii, ante ultimam Stropham Deo Patri, dicatur sequens": the Rosary falls later this year')
    for r in list(day.h.get('Vespera', [])):
        if 'et in et triumphávit' in day.b[r[0]]:          # 14 Sept.
            import season24 as SZ
            SZ.swap(day, 'Vespera', r, day.b[r[0]].replace('et in et triumphávit', 'et in te triumphávit'), day.k[r[0]] + ' (the book\'s misprint corrected: p. 1597 (pdf 1673) prints "et in et triumphávit"; the Antiphonarium S.O.P. 1933, pp. 933-934, has "et in te triumphávit"; both page images, 22 Dec 2026)')
    if date[5:] == '08-06':
        import season24 as SZ
        for h in list(day.h):
            for r in list(day.h[h]):
                if 'Assúmpit Jesus Petrum' in day.b[r[0]]: SZ.swap(day, h, r, day.b[r[0]].replace('Assúmpit Jesus Petrum', 'Assúmpsit Jesus Petrum'), day.k[r[0]] + ' (the book\'s misprint corrected: p. 1490 (pdf 1566) prints "Assúmpit"; p. 1478 (pdf 1554), the same antiphon at I Vespers, "Assúmpsit"; page images, 22 Dec 2026)', en=day.b[r[1]])
    for h in list(day.h):
        for r in list(day.h[h]):
            if 'pro tuo cœtum páuperum' in day.b[r[0]]:          # 24 May, 25 Sept.
                import season24 as SZ
                SZ.swap(day, h, r, day.b[r[0]].replace('pro tuo cœtum páuperum', 'pro tuo cœtu páuperum'), day.k[r[0]] + ' (the book\'s misprint corrected: p. 1475 (pdf 1551) prints "pro tuo cœtum páuperum"; pp. 1304-1305 (pdf 1382-1383) and p. 32 (pdf 110) have "pro tuo cœtu páuperum"; page images, 22 Dec 2026)', en=day.b[r[1]])
    for r in day.h.get('Nona', []):
        if '<r>℟.</r> Manus meæ stillavérunt myrrham, * Allelúia' in day.b[r[0]]: day.k[r[0]] += ' (the book\'s misprint corrected: p. 1678 (pdf 1754) prints "V. Manus meæ ... * Allelúia, allelúia" for "R."; the same page prints the short responsory of Sext with "R.")'
    if date[5:] == '12-31':          # S. Silvester, p. 308 (pdf 386): "RR. ut in Officio Dominicæ secundum ordinem Feriarum, pag. 296 et seq."
        import proper24 as PZ, season24 as SZ
        RS = A.responsories(S.blocks(374, 377)); w = datetime.date.fromisoformat(date).weekday()
        for hn, n in zip(('j', 'ij', 'iij'), (('j', 'ij', 'iij'), ('iv', 'v', 'vj'), ('vij', 'viij', 'ix'))[w % 3] if w < 6 else ('j', 'ij', 'iij')):
            row = next(x for x in day.h['Matutinum'] if day.b[x[0]].startswith('<h>Responsorium %s</h>' % hn)); rt, rp = RS[n]
            SZ.swap(day, 'Matutinum', row, '<h>Responsorium %s</h>\n' % hn + '\n'.join(PZ.resp_lines(rt)), S.cite(rp) + '; R. %s of the Sunday within the Octave: "RR. ut in Officio Dominicæ secundum ordinem Feriarum, pag. 296 et seq." (p. 308, pdf 386); Rubr. gen. § IX n. 1 (pp. [20]-[21]): Monday and Thursday the first three, Tuesday and Friday the middle three, Wednesday and Saturday the last three' % n)
    nx = eng(next_date(date))
    if nx and nx['key'] == '7a' and nx['cls'].startswith('SUN') and e['vesperae']['of'] == 'cur':
        # settled by the rubrics of concurrence (22 Dec 2026): "Dominicæ majores Vesperas habent integras in concurrentia cum quovis Festo, quod non sit Totum Duplex I aut II classis" (§ XXXI n. 3,
        # p. [39], pdf 59); after a Totum Duplex of the II class (S. Raymund, 23 Jan. 2027) the Vespers are his II Vespers and the Sunday has a Memoria: the I Vespers of Septuagesima, whose close
        # "Benedicámus Dómino, allelúia, allelúia" p. 431 (pdf 509, seen on the page image) prints, are not said; the Ordo of 1944 (5 Feb.) has it where the Vespers are of the Sunday: "VF. Dom. (cum R.) seq. ...
        # Bened. Domino cum dupl. Alleluja". The ruling of 18 Dec 2026 (the double Allelúia "whatever Office they are of") is withdrawn
        day.question('Vespera', 'Benedicamus Domino', 'The Saturday before Septuagesima: the Proper of the Time prints at the end of the Saturday\'s Vespers (p. 431, pdf 509) "Benedicámus Dómino, allelúia, allelúia. R. Deo grátias, allelúia, allelúia. ¶ Nec deinceps dicatur Allelúia usque ad Sabbatum sanctum". This year the Vespers are of the feast (the engine: of the day, with the Memoria of the Sunday); built with the usual Benedicámus Dómino, and Compline from then on with "Laus tibi Dómine". Should the double Allelúia be added to Benedicámus Dómino at these Vespers?', 'Brev. S.O.P. 1924, pp. 430-431 (pdf 508-509)')
    if e['season'] in SEPT or (nx and nx['key'] == '7a' and nx['cls'].startswith('SUN')): compline_sept(day, date)
    compline_quad(day, date, e)
    if e['season'] in SEPT: sept_out(day)
    else:          # the rubric for the time after Septuagesima, not part of the antiphon
        import season24 as SZ
        for H, rows in day.h.items():
            for r in rows:
                if INFRASEPT.search(day.b.get(r[0], '')): SZ.swap(day, H, r, INFRASEPT.sub(lambda m: re.sub(r' ?\(Infra.*$', '', m.group(0)), day.b[r[0]]), day.k.get(r[0], '') + '; "(Infra Septuagesimam non dicitur allelúia ...)" printed after it')
    for H, ms in (('Laudes', O.get('mem_laud', [])), ('Vespera', getattr(day, '_vmems', []))):
        if any('ruling of 17 Dec 2026' in (m.get('note') or '') for m in ms):
            day.question(H, 'Memoriae', QMEM, 'Brev. S.O.P. 1924, pp. 76*, 84*, 87*, 42*-53*', status='settled', ruling=RUL_MEM)
    return day


def builds(e):
    """for assemble24.main(): True for the days this module builds now"""
    k = e['key']
    return (k in SIMPLE and e['date'][5:] == FEAST_DATE[k]) or (k in POST1924 and '2027-01-14' <= e['date'] <= '2027-01-31') or \
        (k in BIG and e['date'][5:] == BIG[k]['md']) or k in SUNU or e['date'] == '2027-01-26' or auto_ok(e)

# ======================================================================== 17-31 Jan 2027: the greater feasts (§ XII.3-4, §§ XIX-XX),
# the Sundays and the feria, and S. Margaret of Hungary from the Breviary of 1962
import difflib
FIRSTPS = {}
for _k, _r in PS.items():
    if '#' in _k or _r['head'].startswith('Canticum') or not _r.get('verses'): continue
    FIRSTPS.setdefault(_r['psalm'], []).append(_k)

def ps_keys(n):
    """the divisions of Psalm n as the Psalter first prints them (a psalm the Psalter divides is said whole under one Glória
    where a Common prints it whole)"""
    return tuple(sorted(FIRSTPS.get(n, []), key=lambda k: PS[k]['from']))

def _sim(a, b):
    return difflib.SequenceMatcher(None, plainl(a).replace(' ', '')[:40], plainl(b).replace(' ', '')[:40]).ratio()

def ant_piece(bl, i):
    """the antiphon beginning at block i (it may run on into the next block), without a trailing "Psalmus ..." reference"""
    rb = run_on(bl, i, stop=r'^(R\.|V\.|℣|Hymnus|Capitulum|Ad (Benedictus|Magnificat)|Oratio|Lectio|Ant\.|Psalm|P\w*lmus|¶|IN [IV]+ NOCT|AD [A-Z]|De |Incipit|\d\. )')
    t = re.sub(r'^.*?\bAnt\b\.?\s*', '', join_blocks(rb), count=1)
    t = re.sub(r'\s*Psalm(us|i)\b.*$', '', t).strip()
    return P([t], [b['pg'] for b in rb])

def common_psalms(part):
    """[(keys, antiphon piece or None)] of the psalms a Common prints in full ("Psalmus N", the text, the antiphon printed after
    it): the psalm by the number of its heading, checked against its first verse; a heading read without its number ("Psalmus
    III" for 111, "Psalmus I") by the first verse alone, which must point to one psalm only"""
    out = []
    idx = [i for i, b in enumerate(part) if re.match(r'^(Psalmus|P\w*lmus)\b', b['t']) and len(b['t']) < 20]
    for j, i in enumerate(idx):
        nx = idx[j + 1] if j + 1 < len(idx) else len(part)
        body = part[i + 1:nx]
        txt = next((b for b in body if not re.match(r'^(Ant|V\.|R\.|¶|Glória|In Festis)', b['t'])), None)
        if txt is None: raise SystemExit('psalm at pdf %d: no text' % part[i]['pg'])
        m = re.match(r'^\S+\s+(\d+)\b', part[i]['t'])
        n = int(m.group(1)) if m else None
        own = next((k_ for k_, (h_, c_, p_) in OWNDIV.items() if part[i]['t'].strip() == h_ and part[i]['pg'] == p_[0]), None)
        if own:          # a division of the feast's own: its first verse must be the one printed
            r_ = PS[OWNDIV[own][1][0][0]]; v_ = r_['verses'][r_['nums'].index(OWNDIV[own][1][0][1])]
            if _sim(v_, txt['t']) < 0.7: raise SystemExit('%s: the first verse is not the printed one' % own)
            k = next((k for k, b in enumerate(body) if re.match(r'^Ant\.', b['t'])), None)
            out.append(((own,), ant_piece(body, k) if k is not None else None, part[i]['pg'])); continue
        if not (n and FIRSTPS.get(n) and _sim(PS[ps_keys(n)[0]]['verses'][0], txt['t']) >= 0.7):
            sc = sorted(((_sim(PS[ps_keys(p)[0]]['verses'][0], txt['t']), p) for p in FIRSTPS), reverse=True)
            if sc[0][0] < 0.85 or sc[0][0] - sc[1][0] < 0.1:
                raise SystemExit('psalm at pdf %d (%r): not identified (%s)' % (part[i]['pg'], part[i]['t'], sc[:2]))
            n = sc[0][1]
        k = next((k for k, b in enumerate(body) if re.match(r'^(In Festis.*?super Psalmos )?Ant\.', b['t'])), None)
        out.append((ps_keys(n), ant_piece(body, k) if k is not None else None, part[i]['pg']))
    return out

# the Commons: their parts, their pieces (common()), the psalms printed in them
FAMU = {'CP': (1975, 1987, r'^COMMUNE UNIUS CONFESSORIS PONTIFICIS', r'^IN FESTO TRIUM LECTIONUM'),
        'MP': (1942, 1953, r'^COMMUNE UNIUS MARTYRIS PONTIFICIS', r'^IN FESTO$|^IN FESTO TRIUM'),
        'VM': (1999, 2012, r'^COMMUNE UNIUS VIRGINIS MARTYRIS', r'^COMMUNE UNIUS VIRGINIS NON|^UNIUS VIRGINIS NON'),
        'AP': (1928, 1942, r'^COMMUNE APOSTOLORUM', r'^COMMUNE UNIUS MARTYRIS'),
        'EV': (1928, 1942, r'^COMMUNE APOSTOLORUM', r'^COMMUNE UNIUS MARTYRIS'),
        'CNP': (1991, 1997, r'^COMMUNE UNIUS CONFESSORIS NON PONTIFICIS', r'^COMMUNE$|^UNIUS ABBATIS'),
        'VNM': (2012, 2015, r'^COMMUNE UNIUS VIRGINIS NON MARTYRIS', r'^COMMUNE UNIUS SANCTÆ MARTYRIS')}
FAMLABEL = {'CP': 'Commune unius Confessoris Pontificis', 'MP': 'Commune unius Martyris Pontificis', 'VM': 'Commune unius Virginis Martyris',
            'AP': 'Commune Apostolorum et Evangelistarum', 'EV': 'Commune Apostolorum et Evangelistarum, "Pro Evangelistis"', 'CNP': 'Commune unius Confessoris non Pontificis', 'VNM': 'Commune unius Virginis non Martyris'}
_CM = {}
def ap_variant(bl, evang):
    """the Commune Apostolorum (pp. 28*-41*) prints some pieces twice, "Pro Apostolis:" and "Pro Evangelistis:" (the chapters, the Invitatory, the
    antiphons at Magnificat and Benedictus): the one that the feast takes ("Omnia de Communi unius Evangelistæ", p. 1618, pdf 1696; p. 1706, pdf 1782)"""
    out = []; k = 0; n = 0
    while k < len(bl):
        if re.match(r'^Pro Apostolis:?$', bl[k]['t']):
            j = next(i for i in range(k + 1, len(bl)) if re.match(r'^Pro Evangelistis:?$', bl[i]['t'])); e = j + (3 if bl[j + 1]['t'].startswith('Capitulum') else 2)
            out += bl[j + 1:e] if evang else bl[k + 1:j]; k = e; n += 1
        elif re.match(r'^Pro Evangelistis:?$', bl[k]['t']):          # the chapters, the Apostles' printed without a heading
            e = k + (3 if bl[k + 1]['t'].startswith('Capitulum') else 2); n += 1
            if evang:
                i = next(i for i in range(len(out) - 1, -1, -1) if re.match(r'^Capitulum', out[i]['t'])); del out[i:]; out += bl[k + 1:e]
            k = e
        else: out.append(bl[k]); k += 1
    if n != 8: raise SystemExit('Commune Apostolorum: %d pieces "Pro Evangelistis"' % n)
    return out
def CM(fam):
    """{'u': parts, 'C': pieces, 'mat': [(psalms, V piece)] x 3, 'v2': [keys] , 'label', 'pages'}"""
    if fam in _CM: return _CM[fam]
    if fam == 'OWN':          # no Common: every piece must be the feast's own
        C = collections.defaultdict(lambda: None); C['L'] = {}; C['R'] = {}
        for hk in ('tert', 'sext', 'non'): C[hk] = {'cap': None, 'rbr': None, 'V': None}
        _CM[fam] = {'u': {}, 'C': C, 'mat': [([], None)] * 3, 'v2': [], 'label': FAMLABEL[fam], 'pp': 'its entry', 'plab': [FAMLABEL[fam]] * 3, 'v2lab': FAMLABEL[fam]}
        return _CM[fam]
    a, b, s, e_ = FAMU[fam]
    u = parts(ap_variant(seg(a, b, s, e_), fam == 'EV') if fam in ('AP', 'EV') else seg(a, b, s, e_))
    C = {'CP': CP, 'MP': MP, 'VM': VMC, 'NVM': NVMC, 'PM': PMC}.get(fam, lambda: common(u, FAMLABEL[fam]))()
    base = {'CNP': 'CP', 'VNM': 'VM', 'MNP': 'MP', 'DOC': 'CP'}.get(fam)
    if base:      # "Omnia fiant ut in Communi unius Confessoris Pontificis ... præter hic posita" (p. 91*); likewise the Virgins (p. 112*)
        B = CM(base); C0 = C; C = dict(B['C'])
        for k_, v_ in C0.items():
            if k_ in ('L', 'R'): C[k_] = {**B['C'][k_], **v_}
            elif k_ in ('tert', 'sext', 'non'): C[k_] = {x: (v_.get(x) or B['C'][k_][x]) for x in ('cap', 'rbr', 'V')}
            elif v_ is not None and k_ != 'label': C[k_] = v_
        if fam == 'VNM':      # "IN UTRISQUE VESPERIS ET AD MATUTINUM Hymnus Vírginis Proles ... Vírginis festum cánimus beátæ" (p. 112*, pdf 2012), without the two strophes of a
            # Martyr; printed before the first Nocturn, under no heading of an Hour. Paschaltide too: "sicut in alio Tempore cum Allelúia" (p. 128*, pdf 2026)
            hy = piece_hymn(u['head'])
            if not hy or not any('cánimus beátæ' in l for l in hy['l']): raise SystemExit('the hymn of a Virgin not a Martyr (p. 112*) not read')
            C['v1_hymn'] = C['v2_hymn'] = C['mat_hymn'] = dict(hy, note='"In utrisque Vesperis et ad Matutinum" (p. 112*, pdf 2012)')
    mat = []; plab = []
    for n, nk in enumerate(('n1', 'n2', 'n3')):
        ps = common_psalms(u.get(nk, []))
        V = v_with_r(u.get(nk, []), piece_after(u.get(nk, []), r'^V\. '))
        plab.append(FAMLABEL[fam])
        if base and not ps: ps, V = B['mat'][n][0], (V or B['mat'][n][1]); plab[-1] = FAMLABEL[base]
        if fam == 'NVM' and not ps:          # "Psalmi de Communi unius Virginis et Martyris, pag. 100* et sequentibus", under the Common's own antiphons (p. 120*, pdf 2020)
            own = [piece_after(u[nk][i:], r'^Ant\. ') for i, x in enumerate(u[nk]) if re.match(r'^Ant\. ', x['t'])]
            vp = CM('VM')['mat'][n][0]
            if len(own) != 3 or len(vp) != 3: raise SystemExit('Commune nec Virginis nec Martyris, Nocturn %d: %d antiphons' % (n + 1, len(own)))
            ps = [(k, a, pg) for (k, _, pg), a in zip(vp, own)]; plab[-1] = FAMLABEL['VM']
        mat.append((ps, V))
    v2 = common_psalms(u.get('v2', [])); v2lab = FAMLABEL[fam]
    if fam == 'BVM': v2 = CM('VM')['v2']; v2lab = '"Psalmus Dixit Dóminus cum ceteris de Communi unius Virginis" (p. 12*, pdf 1912)'
    if base and not v2: v2 = B['v2']; v2lab = FAMLABEL[base]
    if fam == 'NVM' and not v2: v2 = CM('VM')['v2']; v2lab = '"Psalmus Dixit Dóminus, cum ceteris, ut in Communi unius Virginis, pag. 110*" (p. 125*, pdf 2025)'
    _CM[fam] = {'u': u, 'C': C, 'mat': mat, 'v2': v2, 'label': FAMLABEL[fam], 'pp': '%s-%s' % (book(a), book(b)), 'plab': plab, 'v2lab': v2lab}
    return _CM[fam]
def v_with_r(bl, V):
    """a Nocturn's versicle whose response the reader set in a block of its own ("V. Constítues eos príncipes super omnem terram."
    | "R. Mémores erunt nóminis tui, Dómine.", Commune Apostolorum, II Nocturn): the response joined to it (h2d, 16 Dec 2026)"""
    if V is None or re.search(r'\sR\.\s', V['l'][0]): return V
    i = find(bl, r'^V\. ')
    if i is not None and i + 1 < len(bl) and re.match(r'^R\.\s', bl[i + 1]['t']) and not re.match(r'^R\.\s*[ijvxIVX]+[.:]?\s', bl[i + 1]['t']):
        return dict(V, l=[V['l'][0] + ' ' + re.sub(r'\s+', ' ', bl[i + 1]['t']).strip()], pg=sorted(set(V['pg'] + [bl[i + 1]['pg']])))
    return V
FAM['AP'] = lambda: CM('AP')['C']
FAM['EV'] = lambda: CM('EV')['C']
FAMNOTE['EV'] = 'Commune Apostolorum et Evangelistarum, "Pro Evangelistis" (pp. 28*-41*)'
FAMNOTE['AP'] = 'Commune Apostolorum et Evangelistarum (pp. 28*-41*)'

def cue_ok(cue, piece, what):
    """a cue printed in the Proper ("Hymnus Jesu coróna vírginum ... de Communi") and the piece it names: the same incipit"""
    if re.match(r'^(Capitulum|Hymnus|V\.?),? (et V\. )?ut in (Laud|j\.? Vesp|supra)', cue): return piece
    if re.sub(r'( et V\.)? de Communi.*$', '', cue).strip(' .,') in ('Capitulum', 'Hymnus', 'V'): return piece          # "Capitulum, Hymnus et V. de Communi plurimorum Martyrum" (p. 1358): the Common's, no first words named
    inc = plainl(re.sub(r',? et (Hymnus|V\.|R\.) .*$', '', re.sub(r'^(Capitulum|Hymnus|R\.|V\.|Ant\.)\s*', '', cue)))
    body = plainl(re.sub(r'^(<r>[^<]*</r>\s*|(V|X|R|Ant)\.\s*|Ad (Benedictus|Magnificat) Ant\.\s*)', '', '\n'.join(l for l in piece['l'] if not l.startswith(('<r>', '<n>')))))
    w = inc.split()[:2]
    if re.match(r'^V\. ?pag\.', cue): return piece          # "et V. pag. 99*" (S. Luciæ, p. 997, pdf 1071): named by its page only
    if not w or not (body.startswith(' '.join(w)) or len(inc.replace(' ', '')) > 9 and body.replace(' ', '').startswith(inc.replace(' ', '')[:14])): raise SystemExit('%s: the cue %r does not name %r' % (what, cue[:60], body[:60]))
    return piece

def first_ant(part):
    """the first antiphon of a part whose numeral "1." the reader lost (Agnes, p. 1031): the text block before "2." """
    i2 = find(part, r'^2\.\s')
    if i2 and i2 >= 1 and not re.match(r'^(1|I)\.', part[i2 - 1]['t']) and part[i2 - 1]['cat'] == 'Text':
        return P([re.sub(r'\s*Psalmus .*$', '', part[i2 - 1]['t'])], [part[i2 - 1]['pg']], note='the reader lost the numeral "1." of the first antiphon')
    return None

def lauds_ants5(part):
    la = laud_ants(part)
    if len(la) == 4:
        f1 = first_ant(part)
        if f1: la = [f1] + la
    return la if len(la) == 5 else None

def hours_common(bl):
    """the Common an entry names for the little Hours: "¶ Ad Tertiam, Sextam et Nonam Capitula, RR. et VV. de Communi Plurimorum Martyrum pag. 68*" (the Seven Founders, p. 1099, pdf
    1175); "AD TERTIAM SEXTAM ET NONAM Capitula, RR. et VV. de Comm. Apostolorum p. 38*" (octave day of SS. Peter and Paul, p. 1407, pdf 1483); both read on the page images 22 Dec 2026:
    (the Common, the rubric with its page), or None"""
    for b in bl:
        t = re.sub(r'\s+', ' ', b['t'])
        if re.match(r'^¶? ?(?:Ad Tertiam,? Sextam,? et Nonam )?Capitula,? R\.? ?R?\.? et V\.? ?V?\.? de Comm', t):
            k = [k_ for k_, _ in com_refs(t) if k_]
            if k: return k[0], '"%s" (%s)' % (re.sub(r'R\. R\.', 'RR.', re.sub(r'V\. V\.', 'VV.', t)).lstrip('¶ ').split(' Oratio')[0].rstrip('.'), cite([b['pg']], False))
    return None
def hour_parts(u):
    """the minor Hours as the Proper prints them: {hk: {'cap', 'rbr', 'V'}} (pieces or cues), from "AD TERTIAM", "AD SEXTAM", "AD
    NONAM" or one "AD TERTIAM SEXTAM ET NONAM" """
    out = {}
    for hk in ('tert', 'sext', 'non'):
        bl = u.get(hk)
        if not bl: continue
        cap = piece_cap(bl); rbr = piece_after(bl, r'^R\. ')
        if cap and not cap.get('cue') and rbr is None:
            m = re.match(r'^(.*?)\s+(R\. [^.]+\.)$', cap['l'][-1])
            if m:     # the cue of the R. read into the chapter's last block (p. 1053, pdf 1129)
                cap = dict(cap, l=cap['l'][:-1] + [m.group(1)]); rbr = P([m.group(2)], cap['pg'][-1:])
        out[hk] = {'cap': cap, 'rbr': rbr, 'V': piece_after(bl, r'^V\. ')}
    return out

def full_ora(p):
    """a prayer printed in full (not a cue "Da nobis, quæsumus, ut supra in Laudibus")"""
    return p if p is not None and len(p['l'][0]) > 70 and not re.search(r'\but (in|supra|infra)\b[^.]*(Laud|Vesp|supra|infra)|\bpag\.', p['l'][0]) else None

def ant_full(p, cands):
    """an antiphon printed by its first words only ("Lauréntius ingréssus est") written out from the feast's own pieces"""
    if p is None: return None
    a = plainl(p['l'][0]).rstrip(' .')
    for c in cands:
        if c is None or c.get('cue'): continue
        x = plainl(c['l'][0])
        if len(x) > len(a) + 5 and x.startswith(a): return noted(c, 'printed by its first words: "%s" (%s)' % (p['l'][0].rstrip('.'), cite(p['pg'], False)))
    return p

def hymn_close(h, own):
    """the last strophes printed by their first words, written out from the hymn of I Vespers: "Te Sponse Jesu Vírginum, ut in j
    Vesperis" (p. 1102), "Duæ ultimæ Strophæ ... ut in Hymno primarum Vesperarum" (p. 1264), "Tempore Resurrectionis: Quæsumus, Auctor
    ómnium." (p. 1266)"""
    if h is None or h.get('cue') or own is None or own.get('cue'): return h
    l = h['l']; last = l[-1].strip(); k = None
    m = re.match(r'^(.{6,60}?),? ut in (?:j|primis|Hymno) ?Vesp', last)
    if re.match(r'^¶? ?Duæ ultimæ Strophæ', last): k = next((i for i, x in enumerate(own['l']) if re.match(r'^(Quæsumus,? Auctor|Tu esto nostrum)', x)), None)
    elif m or re.fullmatch(r'(Quæsumus, Auctor ómnium|Tu esto nostrum gáudium)\.', last):
        w = plainl(m.group(1) if m else last).rstrip(' .'); k = next((i for i, x in enumerate(own['l']) if plainl(x).startswith(w)), None)
    elif re.search(r'Glória tibi Dómine\.\.\.$', last):
        k = next((i for i, x in enumerate(own['l']) if x.startswith('Glória tibi Dómine')), None); l = l[:-1] + [re.sub(r' ?Glória tibi Dómine\.\.\.$', '', last), '']
    else: return h
    if k is None: raise SystemExit('the strophe named by %r is not in the hymn of I Vespers' % last)
    return noted(dict(h, l=l[:-1] + own['l'][k:], pg=sorted(set(h['pg']) | set(own['pg']))), 'the last strophes by their cue "%s" (%s) from the hymn of I Vespers (%s)' % (last.rstrip('.'), cite(h['pg'][-1:], False), cite(own['pg'][-1:], False)))

def v_vesp(bl):
    """the versicle of Vespers: the last "V. ... R. ..." before the Magnificat antiphon (a responsory cut by the column gives a "V." block
    of its own: S. Hyacinthi, pdf 1596)"""
    if not bl: return None
    i = find(bl, r'^Ad (Memoriam vel (ad )?)?Magn[ií]f'); z = bl[:i] if i is not None else bl
    for k in range(len(z) - 1, -1, -1):
        if re.match(r'^V\. .* R\. ', re.sub(r'\s+', ' ', z[k]['t'])): return piece_after(z[k:], r'^V\. ')
    return piece_after(bl, r'^V\. ')

PASCH_UNIT = False          # set by paschal24.py
def resp_whole(v1):
    """the responsory of the I Vespers with its verse, also where the verse begins a block of its own ("V. Curávit ægrótos, vitam" | "mórtuis restítuit ... — Quæ vivens. — Glória.",
    pp. 1193-1194, pdf 1271-1272; "V. Fuit homo missus a Deo", p. 1348, pdf 1424; "V. Gestans in mánibus", p. 1520, pdf 1596; seen on the page images 22 Dec 2026)"""
    r = piece_after(v1, r'^R\. ', stop=r'^(Hymnus|V\.|Ad |Oratio|¶)')
    if r is None or PASCH_UNIT or re.search(r'\sV\.? ', r['l'][0]): return r
    i = find(v1, r'^R\. '); k = i + len(run_on(v1, i, r'^(Hymnus|V\.|Ad |Oratio|¶)'))
    if k >= len(v1) or not re.match(r'^V\. ', v1[k]['t']): return r
    rb = run_on(v1, k, r'^(Hymnus|V\.|R\.|Ad |Oratio|¶)'); t = join_blocks(rb)
    if '— Glória' not in t: return r          # the versicle after the hymn, not the responsory's verse
    return P([(r['l'][0] + ' ' + t).replace(' T. P. Allelúia. V. ', ' V. ').replace('— T. P. Allelúia. Extra T. P. ', '— ')], r['pg'] + [b['pg'] for b in rb])

def fp_unit(u, h):
    """the pieces a feast of the Proper prints, by Hour (None where it prints nothing)"""
    def nomem(bl):          # the Hour without the Memoriae printed after it ("Ad Memoriam S. Mariæ ad Nives Ant. ... | V. | Oratio", pdf 1552: not the feast's own prayer)
        i = next((k for k, b in enumerate(bl) if re.match(r'^(Ad Mem(oriam|\.) (?!vel)|Memoria\b|(In|Ad) Laudibus (post Memoriam de Adventu fiat )?Memoria|Memoria de )', b['t'])), None)
        return bl if i is None else bl[:i]
    if PASCH_UNIT: nomem = lambda bl: bl          # Paschaltide (paschal24.py): one antiphon and three lessons, its Memoriae read there
    v1 = nomem(u.get('v1', [])); v2 = nomem(u.get('v2', [])); mat = u.get('mat', []); lp = nomem(u.get('laud', []))
    def sp(bl):
        i = find(bl, r'Super Psalmos Ant')
        if i is None: i = find(bl, r'^Ant\. .*\bPsalm(i|us) (de Dominica|Dixit|Laudáte)')          # "Ant. Hi, qui amícti sunt ... Psalmi de Dominica, pag. 39" (p. 1391)
        return ant_piece(bl, i) if i is not None else None
    F_ = {'v1': {'ant': sp(v1), 'cap': piece_cap(v1), 'resp': resp_whole(v1),
                 'hymn': piece_hymn(v1), 'V': v_vesp(v1), 'magn': piece_after(v1, r'^Ad (Memoriam vel (ad )?)?Magn[ií]f'), 'oratio': piece_oratio(v1)},
          'inv': piece_after(mat, r'^Invitatorium'), 'hymn_mat': piece_hymn(mat), 'noct': []}
    for nk in ('n1', 'n2', 'n3'):
        bl = nomem(u.get(nk, []))
        ants = [ant_piece(bl, k) for k, b in enumerate(bl) if re.match(r'^Ant\.', b['t'])]
        L = None
        nl_ = len([b for b in bl if re.match(r'^(\(.*\)\s*)?(Lectio|I ectio) [ijvxIVXl1]+\b', b['t'])])
        # a piece the entry prints must not be lost in silence for the Common's (S. Dominic's Lauds, SS. Peter and Paul's II Nocturn: found 17 Dec 2026)
        if len(ants) not in (0, 3) and not PASCH_UNIT: raise SystemExit('pdf %d: %d antiphons read in a Nocturn of the entry (three, or none)' % (bl[0]['pg'], len(ants)))
        if nl_ not in (0, 3) and not PASCH_UNIT: raise SystemExit('pdf %d: %d lessons read in a Nocturn of the entry (three, or none)' % (bl[0]['pg'], nl_))
        if nl_ == 3: L = nlessons(bl, {'n1': 1, 'n2': 4, 'n3': 7}[nk])
        l1_ = next((k for k, b in enumerate(bl) if re.match(r'^(\(.*\)\s*)?(Lectio|I ectio) ', b['t'])), len(bl))
        F_['noct'].append({'ants': ants if len(ants) == 3 else None, 'V': piece_after(bl, r'^V\. ') if ants else piece_after(bl[:l1_], r'^V\. .* R\. '), 'L': L,
                           'R': nresps(bl, {'n1': 1, 'n2': 4, 'n3': 7}[nk]) if bl else {}})
    if lp and not PASCH_UNIT and not lauds_ants5(lp) and any(re.match(r'^(1|I|2|3|4|5)\. [A-ZÁÉÍÓÚÆŒ]', b['t']) for b in lp): raise SystemExit('pdf %d: the five antiphons of Lauds not read' % lp[0]['pg'])
    al = None
    for nk in ('n3', 'laud'):
        al = al or piece_after(u.get(nk, []), r'^Ante Laudes')
    F_.update({'ante_laudes': al, 'laud_ants': lauds_ants5(lp) if lp else None, 'laud_cap': piece_cap(lp) if lp else None,
               'laud_hymn': piece_hymn(lp) if lp else None, 'laud_V': piece_after(lp, r'^V\. ') if lp else None,
               'bened': piece_after(lp, r'^Ad Benedictus') if lp else None, 'oratio': h.get('oratio') or F_['v1']['oratio'] or (piece_oratio(lp) if lp else None),
               'hours': hour_parts(u),
               'v2': {'ant': sp(v2) or next((ant_piece(v2, k) for k, b in enumerate(v2) if re.match(r'^Ant\. ', b['t'])), None), 'cap': piece_cap(v2), 'hymn': piece_hymn(v2), 'V': v_vesp(v2), 'magn': piece_after(v2, r'^Ad (Memoriam vel (ad )?)?Magn[ií]f')}})
    if F_['v2']['ant'] is not None and re.search(r'\w, ut in j Vesperis', F_['v2']['ant']['l'][0]): F_['v2']['ant'] = P([re.sub(r', ut in j Vesperis.*$', '', F_['v2']['ant']['l'][0])], F_['v2']['ant']['pg'])
    if F_['v2']['ant'] is not None and F_['v2']['ant']['l'][0].startswith('ut in j Vesperis'): F_['v2']['ant'] = noted(F_['v1']['ant'], '"Ant. ut in j Vesperis" (%s)' % cite(F_['v2']['ant']['pg'], False))
    F_['v2']['ant'] = ant_full(F_['v2']['ant'], (F_['laud_ants'] or [])[:1] + [F_['v1']['ant']])
    cu = F_['v2']['cap']
    if cu is not None and cu.get('cue') and re.search(r'\bV\. ', cu['l'][0]): F_['v2']['V'] = None       # the V. named with the chapter; the next "V." printed is a Memoria's (p. 1505)
    if F_['v2']['hymn'] is not None and F_['v2']['hymn'].get('cue') and F_['v1']['hymn'] is not None and not F_['v1']['hymn'].get('cue') and re.search(r'in (j|primis) Vesp', F_['v2']['hymn']['l'][0]):
        F_['v2']['hymn'] = noted(cue_ok(re.sub(r',? ut in .*$', '', F_['v2']['hymn']['l'][0]), F_['v1']['hymn'], 'Hymnus'), '"%s" (%s)' % (F_['v2']['hymn']['l'][0].rstrip('.'), cite(F_['v2']['hymn']['pg'], False)))
    for d_, k_ in ((F_, 'hymn_mat'), (F_, 'laud_hymn'), (F_['v2'], 'hymn')): d_[k_] = hymn_close(d_[k_], F_['v1']['hymn'])
    o1 = full_ora(F_['v1']['oratio']) or h.get('oratio'); ol = full_ora(piece_oratio(lp) if lp else None); o2 = full_ora(piece_oratio(v2) if v2 else None)
    c2 = piece_oratio(v2) if v2 else None
    if o2 is None and c2 is not None and re.search(r'in (j|primis) Vesp', c2['l'][0]): o2 = o1
    F_['ora'] = {'v1': o1 or F_['oratio'], 'laud': ol or F_['oratio'], 'v2': o2 or ol or F_['oratio']}       # each Hour's own prayer: SS. Peter and Paul, S. Laurence print one for I Vespers and another for Lauds
    return F_

def nt(p, note):
    return noted(p, note) if p is not None else None

def resolve(p, own, C_piece, slot, fn):
    """a piece of the Proper; a cue naming the Proper's own I Vespers ("ut in j Vesperis") or the Common ("de Communi"); else the
    Common's"""
    if p is not None and not p.get('cue'): return p
    if p is not None and p.get('cue'):
        t = p['l'][0]
        if re.search(r'de (Communi|eodem Communi)', t) or own is None or own.get('cue'):     # own a cue too (p. 1073: "Hymnus Vírginis Proles, pag. 99*"): the Common's
            return noted(cue_ok(t if not t.startswith('Capitulum') else re.sub(r',.*$', '', t), C_piece, slot), '"%s" (%s); %s' % (t.rstrip('.'), cite(p['pg'], False), fn))
        try: cue_ok(re.sub(r',.*$', '', t), own, slot)
        except SystemExit:          # not the feast's own piece: the Common's ("Hymnus Quem terra, ut in Festis B. Mariæ V.")
            return noted(cue_ok(re.sub(r',.*$', '', t), C_piece, slot), '"%s" (%s); %s' % (t.rstrip('.'), cite(p['pg'], False), fn))
        return noted(cue_ok(re.sub(r',.*$', '', t), own, slot), '"%s" (%s)' % (t.rstrip('.'), cite(p['pg'], False)))
    return noted(C_piece, fn) if C_piece is not None else None

def ber_piece(p, note):
    """the short responsory of an Hour with the double Allelúia, set out as p. 267 (pdf 345) prints such responsories ("R. Verbum
    caro factum est, * Allelúia, allelúia. Verbum. V. Et habitávit in nobis. Allelúia. Glória. Verbum."), as the advent helper
    sets it (advent24.ber)"""
    t = re.sub(r'\s+', ' ', p['l'][0].strip())
    m = re.match(r'^R\.\s*(?:br\.\s*)?(.+?)\s*\*\s*(.+?)\.\s+(.+?)\.\s+V\.\s*(.+?)\.\s+.+?\.\s+Glória(?: Patri)?\.\s+(.+?)\.?$', t)
    if not m: raise SystemExit('responsory not understood: %r' % t)
    a, b, cue, v, cue2 = m.groups()
    if re.match(r'^Allelúia, allelúia$', b): return p          # already printed with the double Allelúia (pdf 407, 1754)
    whole = a + ' ' + (b if re.match(r'^(Dóminus|Deus|Christus|Jesus|Dómine)\b', b) else b[0].lower() + b[1:])
    return dict(p, l=['R. %s, * Allelúia, allelúia. %s. V. %s. Allelúia. Glória. %s.' % (whole.rstrip(','), cue, v, cue)], note=(p.get('note') + '; ' if p.get('note') else '') + note)

ALLEL_RUB = ('with the double Allelúia: p. 38* (pdf 1938, read on the page image): "¶ RR. de Communi Sanctorum ad Horas cum duplici '
             'Allelúia dicantur in festis Totis Duplicibus et infra Octavas Solemnes extra Septuagesimam et extra Dominicas"; § XIX.2 '
             '(p. [27]): "Responsoria Horarum, etiam extra tempus Paschale, dicuntur cum duplici Alleluia, præterquam a Septuagesima usque ad '
             'Pascha"; § XX.1; set out as p. 267 (pdf 345) prints such responsories')

# the greater feasts: unit, Common, § XII.3 (excepted: the Psalter's Sunday at Lauds, the Hours and Compline, the Common's psalms at
# Matins and Vespers) or § XII.4 (own antiphons with their psalms; the other Hours of the feria), Totum Duplex
BIG = {
  'S0118_2': dict(mtitle='Cathedræ S. Petri qua Romæ primum sedit', md='01-18', u=(1094, 1099, r'^Die 18 Januarii', r'^Die 19 Januarii'), fam='CP', exc=True, td=True,
                  title='Cathedra S. Petri qua Romæ primum sedit', names=None,
                  why='§ XII.3 (p. [22]): "omnia Festa novem Lectionum ... Apostolorum"; "Omnia de Communi unius Confessoris Pontificis, p. 75*, præter hic posita" (p. 1018, pdf 1094); "† Ad Horas Psalmi de Dominica, ad Primam tamen ut in Festis pag. 27" (p. 1022, pdf 1098)'),
  'S0121': dict(mtitle='S. Agnetis Virginis et Martyris', md='01-21', u=(1102, 1108, r'^Die 21 Januarii', r'^Die 22 Januarii'), fam='VM', exc=False, td=False,
                title='S. Agnetis Virginis et Martyris', names=dict(nom='Agnes', gen='Agnétis', dat='Agnéti', acc='Agnétem', voc='Agnes'),
                why='§ XII.4 (p. [22]): "Quod si aliquod ex Festis prædictis proprias ... Antiphonas in Matutino, Laudibus aut Vesperis, eas cum suis Psalmis, et ad Matutinum etiam Versibus, retineat; in ceteris Horis Psalmi et Antiphonæ dicuntur de Feria occurrenti"; "Ad Horas Antiphonæ et Psalmi de Feria currenti" (p. 1031, pdf 1107)'),
  'S0122': dict(mtitle='S. Vincentii Martyris', md='01-22', u=(1108, 1114, r'^Die 22 Januarii', r'^Die 23 Januarii'), fam='MP', exc=False, td=True,
                title='S. Vincentii Martyris', names=dict(nom='Vincéntius', gen='Vincéntii', dat='Vincéntio', acc='Vincéntium', voc='Vincénti'),
                why='§ XII.4 (p. [22]): "In quolibet alio Festo Toto Duplici ... Quod si aliquod ex Festis prædictis proprias ... Antiphonas ... eas cum suis Psalmis ... retineat; in ceteris Horis Psalmi et Antiphonæ dicuntur de Feria occurrenti"; "Ad Horas Antiphonæ et Psalmi de Feria currenti" (p. 1037, pdf 1113)'),
  'S0123': dict(mtitle='S. Raymundi Confessoris', md='01-23', u=(1114, 1121, r'^Die 23 Januarii', r'^Die 24 Januarii'), fam='CNP', exc=True, td=True,
                title='S. Raymundi de Pennafort Confessoris', names=dict(nom='Raymúndus', gen='Raymúndi', dat='Raymúndo', acc='Raymúndum', voc='Raymúnde'),
                why='§ XII.3 (p. [22]): "omnia Festa I aut II classis aliorum Sanctorum"; "¶ Ad Horas Psalmi de Dominica, ad Primam tamen ut in Festis pag. 27" (p. 1044, pdf 1120)'),
  'S0125': dict(mtitle='Conversionis S. Pauli Apostoli', md='01-25', u=(1122, 1129, r'^Die 25 Januarii', r'^Die 26 Januarii'), fam='AP', exc=True, td=True,
                title='In Conversione S. Pauli Apostoli', names=None,
                why='§ XII.3 (p. [22]): "omnia Festa novem Lectionum ... Apostolorum"; "¶ Ad Horas Psalmi de Dominica, ad Primam tamen ut in Festis pag. 27. — RR. et VV. Horarum de Communi Apostolorum, pag. 38*" (p. 1052, pdf 1128)'),
}
_BP = {}
TPRX = re.compile(r"\s*T\.? ?P\.? Allelúia\.?(?=$|\s)")
def tp_strip(x):
    """outside Paschaltide the Allelúia printed "T. P. Allelúia." (Tempore Paschali) after the pieces of a feast that can fall in either
    season (S. Joseph, pp. 1154-1161) is not said; paschal24 builds the feasts of Paschaltide itself"""
    if isinstance(x, dict) and 'l' in x:
        l = [TPRX.sub('', t) if isinstance(t, str) else t for t in x['l']]
        return noted(dict(x, l=l), '"T. P. Allelúia" omitted outside Paschaltide') if l != x['l'] else x
    if isinstance(x, dict): return {k: tp_strip(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)): return type(x)(tp_strip(v) for v in x)
    return x

ORA_AT = {'S0805': (1553, r'^Supplicatiónem servórum', 'the prayer as printed for the Memoria "S. Mariæ ad Nives" in the II Vespers of S. Dominic (pdf 1552-1553)')}
def big_fp(key):
    if key not in _BP:
        a, b, s, e_ = BIG[key]['u']
        bl = BIG[key]['bl'] if BIG[key].get('bl') is not None else seg(a, b, s, e_)
        i = next((k for k, x in enumerate(bl) if 'AD I VESPERAS' in x['t'] and not x['t'].startswith('AD I VESPERAS')), None)
        if i is not None and not any(x['t'].startswith('AD I VESPERAS') for x in bl):     # the heading read inside the feast's title (p. 1046)
            t0, t1 = bl[i]['t'].split('AD I VESPERAS', 1)
            bl = bl[:i] + [dict(bl[i], t=t0.strip()), dict(bl[i], t='AD I VESPERAS', cat='Section-header'), dict(bl[i], t=t1.strip())] + bl[i + 1:]
        u = parts(bl)
        h = proper_head(u['head'])
        if key.split('@')[0] in ORA_AT and 'oratio' not in h:          # the prayer is printed with the day before
            pg_, rx_, why_ = ORA_AT[key.split('@')[0]]; b_, i_ = _oct_line(pg_, rx_); ro_ = run_on(b_, i_); h['oratio'] = P([join_blocks(ro_)], [x['pg'] for x in ro_], note=why_)
        i = next((k for k, x in enumerate(u['head']) if re.match(r'^Super Psalmos Ant\. ', x['t'])), None)
        if 'v1' not in u and i is not None and not PASCH_UNIT: u = dict(u, head=u['head'][:i], v1=u['head'][i:])          # the I Vespers printed at the head of the entry without a title: S. James, "Super Psalmos Ant. O beáte Jacóbe ... Ad Magnificat Ant. O lux et decus" (p. 1448, pdf 1524; part54c A14, 22 Dec 2026)
        _BP[key] = (u, h, tp_strip(fp_unit(u, h)))
    return _BP[key]

def sunday_laud_keys():
    M = SEC[('dom', 'mat')]
    i = next(k for k, b in enumerate(M) if b['t'].startswith('DOMINICA AD LAUDES I'))
    return [k for k, _, _ in A.section_psalms(M[i:], 'pa')], A.first(M[i:], r'^In Dominicis totius anni')

def sunday_hour_keys(hk):
    return [k for k, _, _ in A.section_psalms(SEC[('dom', hk)], 'pa')]

FEST = ('p. 26 (pdf 104): "in Totis Duplicibus I et II classis, in Festis ... Apostolorum ...: si de eis fiat Officium, ad Primam, '
        'Tertiam, Sextam, et Nonam dicuntur Psalmi de Dominica, sub Antiphonis Officio diei congruentibus ...; sed ad Primam loco '
        'Psalmi 117 Confitémini, in ipsa etiam die Dominica, semper dicitur Psalmus 53"; the antiphons of Lauds j, ij, iij, v at Prime, '
        'Terce, Sext, None (as the advent helper, 21 Dec.)')
FESTAL_PRIME = ['53:3', '118:1#2', '118:17#2']

def head_v(u):
    """the versicle a feast's head gives for both Vespers and before Lauds ("In utrisque Vesperis et ante Laudes V. Ora pro nobis beáta Joánna
    ...", p. 1494, pdf 1570; "Prædictus V. dicatur etiam ante Laudes et in ij Vesperis", p. 1329, pdf 1405), or None"""
    h = u.get('head', [])
    b = A.first(h, r'^In utrisque Vesperis et ante Laudes,? V\. ')
    if b is not None: return P([re.sub(r'^In utrisque Vesperis et ante Laudes,? ', '', re.sub(r'\s+', ' ', b['t']))], [b['pg']], note='"In utrisque Vesperis et ante Laudes" (%s)' % cite([b['pg']], False))
    z = h + u.get('v1', []); i = find(z, r'^Prædictus V\. dicatur etiam ante Laudes et in ij Vesperis')
    if i: return P([re.sub(r'\s+', ' ', z[i - 1]['t'])], [z[i - 1]['pg']], note='"%s" (%s)' % (z[i]['t'].rstrip('.'), cite([z[i]['pg']], False)))
    return None

def entry_mem(bl, which, words=None):
    """(antiphon, versicle or None) that an entry prints for its feast's Memoria at I or II Vespers: "IN II VESPERIS ... Ad Memoriam S. Cæciliæ
    Ant. Triduánas ..." (p. 1804, pdf 1880), "Ad Memoriam Ant. ... | V. ..." (p. 1800, pdf 1876); None when it prints none"""
    sec = None
    for i, b in enumerate(bl):
        t = re.sub(r'\s+', ' ', b['t']).strip()
        m = re.search(r'(?:^|\s)(?:IN|AD) (I|II) VESPER(?:IS|AS)$', t)
        if m: sec = {'I': 'v1', 'II': 'v2'}[m.group(1)]; continue
        if re.match(r'^(AD |IN )[A-Z]', t): sec = None; continue
        m = re.match(r'^Ad Memoriam(?: (?:S|SS|B)\. ([^.]*?)(?: M\.)?)? Ant\. |^Ad Memoriam vel (?:ad )?Magnificat Ant\. ', t)
        if not m or sec != which: continue
        if m.group(1) and words is not None and not (_words(m.group(1)) & words): continue
        rb = run_on(bl, i); a = P([re.sub(r'^Ad Memoriam.*?Ant\. ', 'Ant. ', join_blocks(rb))], [x['pg'] for x in rb])
        v = bl[i + len(rb)] if i + len(rb) < len(bl) and re.match(r'^V\. .* R\. ', re.sub(r'\s+', ' ', bl[i + len(rb)]['t'])) else None
        return noted(a, 'printed for this Memoria in the entry (%s)' % cite([b['pg']], False)), (P([re.sub(r'\s+', ' ', v['t'])], [v['pg']]) if v else None)
    return None

def v_lost(bl):
    for i, b in enumerate(bl):
        if re.match(r'^(De |Ex |Incipit|Sermo|Léctio|Lectio|Benedictio|Homil)', b['t']): break
        m = re.match(r'^(?:[A-Z]\.? )?([A-ZÁÉ][^.]{8,110}\.) R\. ([A-ZÁÉ][^.]{5,110}\.)$', re.sub(r'\s+', ' ', b['t']))
        if m: return P(['V. %s R. %s' % m.groups()], [b['pg']])
    return None

def own_v2_psalms(u):
    """the psalms of II Vespers a feast names: "cum ceteris de Communi unius Virginis", "Psalmi de Dominica, pag. 39, sed loco ultimi dicitur
    Ps. 147" (p. 1391), "ut in Festo S. Gabrielis" (p. 1179: "Psalmi de Dominica, pag. 39, quintus tamen Psalmus 137")"""
    pv = common_psalms(u.get('v2', []))
    if len(pv) == 5: return [k for k, _, _ in pv], 'printed whole with its II Vespers (%s)' % cite([pv[0][2], pv[-1][2]], False)          # Dedicationis (p. 23*), Corporis Christi (p. 730)
    t = re.sub(r'\s+', ' ', ' '.join(b['t'] for b in u.get('v2', [])))
    sun = [(k,) for k, _, _ in A.section_psalms(SEC[('dom', 'vesp')], 'pa') if not k.startswith('C:')]
    m = re.search(r'Psalmi de Dominica, pag\. 39, sed loco ultimi dicitur Ps(?:almus|\.) (\d+)', t)
    if m: return sun[:4] + [ps_keys(int(m.group(1)))], '"%s"' % m.group(0)
    if re.search(r'ut in Festo S\. Gabrielis', t): return sun[:4] + [ps_keys(137)], '"Psalmi ut in Festo S. Gabrielis ad ij Vesperas, p. 1179 (sc. Psalmi de Dominica, pag. 39, quintus tamen Psalmus 137)" (p. 1668, pdf 1744)'
    if re.search(r'Super Psalmos de Epiphania(?: Domini)?, pag\. 35\d|cum ceteris ut in Epiphania Domini, pag\. 35\d', t): return [ps_keys(n) for n in (109, 110, 111, 112, 116)], '"Super Psalmos de Epiphania Domini, pag. 359"'
    for rx, f_ in ((r'Communi plurimorum Mart', 'PM'), (r'Communi unius Virg', 'VM'), (r'Communi unius Conf', 'CP'), (r'Communi unius Mart', 'MP'), (r'Communi Apost', 'AP')):
        m = re.search(rx + r'\w*\.?', t)
        if m: return [k for k, _, _ in CM(f_)['v2']], '"de %s"' % m.group(0)
    return None, None

P961 = ('"In Festis, et diebus Octavis Simplicibus et supra a Rubricis Gen. § XII num. 5 non exceptis, Lectiones I Nocturni ... nisi propriæ notentur, sumendæ sunt de Scriptura currenti cum suis RR. de Tempore" '
        '(p. 961, pdf 1035, read on the page image 22 Dec 2026)')
def n1_scripture(date, f, e, u, fp, spec):
    """(three lessons, three responsories or None) of the I Nocturn of a greater feast that prints none of its own; None: those of its Common. By the rule of p. 961 and § XII.5 the feasts not
    excepted there (below the II class: "a Rubricis Gen. ... non exceptis") read the Scripture of the day: S. Francis Xavier (3 Dec.), BB. Diana, Cecilia and Amata (9 June; "Omnia de Communi ...
    præter hic posita" is also said of the feasts of three lessons, whose Scripture is that of the day none the less: p. 1580, 11 Sept., and Ordo S.O.P. 1944 the same day); and where the page says
    "Lectiones de Scriptura currenti cum suis RR." (SS. John and Paul p. 1356, pdf 1432; S. Clement p. 1805, pdf 1881; S. Lucy p. 995, pdf 1069); part54c A4, A7-A9. S. Albert the Great:
    "Lectiones Sapiéntiam ómnium antiquórum, ut in festo S. Bonaventuræ, pag. 1424" (p. 1788, pdf 1864)"""
    if fp['noct'][0]['L'] or fp['noct'][0]['R'] or e['season'] in ('quad', 'pass', 'pasch') or in_jan(e): return None
    c = next((b for b in u.get('n1', []) if re.match(r'^Lectiones ', b['t'])), None); t = re.sub(r'\s+', ' ', c['t']) if c else ''
    n_ = '"%s" (%s)' % (t.rstrip('.'), cite([c['pg']], False)) if c else None
    if re.match(r'^Lectiones Sapiéntiam ómnium antiquórum, ut in festo S\. Bonaventuræ', t):
        L = nlessons(parts(unit_blocks('07-14'))['n1'], 1); return [noted(L[j], n_) for j in range(3)], None
    if not re.match(r'^Lectiones de Scriptura currenti', t) and (spec['exc'] or e['cls'] not in ('D', 'SD', 'TD')): return None
    L, R = tempora_I(date, f); return [noted(L[j], n_ or P961) for j in range(3)], R

def big_office(date, e, key):
    """the Office of a greater feast (Matins to None) for build()"""
    f = wd(date); spec = BIG[key]
    u, h, fp = big_fp(key)
    cm = CM(spec['fam']); C = cm['C']; fn = cm['label'] + ' (pp. %s)' % cm['pp']
    O = {'names': spec['names'], 'questions': []}
    O['oratio'] = fp['ora']['laud']
    O['inv'] = resolve(fp['inv'], None, C['inv'], 'Invitatorium', fn)
    O['hymn_mat'] = resolve(fp['hymn_mat'], fp['v1']['hymn'], C.get('mat_hymn') or C['v1_hymn'], 'Hymnus', fn)
    if O['hymn_mat'] is None or O['hymn_mat'].get('cue'): raise SystemExit('%s: the hymn of Matins not found' % date)
    O['noct'] = []; O['lessons'] = {}; O['resp'] = {}
    N1 = n1_scripture(date, f, e, u, fp, spec)
    for n in range(3):
        cps, cV = cm['mat'][n]
        fx = fp['noct'][n]
        III = None
        hb = homily_ref(u) if n == 2 and not fx['L'] and spec['fam'] != 'OWN' else None
        if hb is not None:          # "Homilia in Evangelium Designávit Dóminus, de Communi unius Confessoris non Pontificis, pag. 97*" (S. Lucæ, p. 1709, pdf 1785)
            w_, p_ = iii_of([hb], spec['fam'])
            if w_: L3_, R3_, c3_ = common3_unit(w_, p_); III = (L3_, R3_, c3_, hb, w_)
        plb = cm['plab'][n]
        ops = common_psalms(u.get('n%d' % (n + 1), []))
        if len(ops) == 3: cps = ops; plb = 'feast\'s entry'          # the psalms printed with the feast
        rb_ = next((b for b in u.get('n1', []) if re.search(r'cum ceteris,? ut in Festis B\. ?M\. ?V\.', b['t'])), None) if len(cps) != 3 else None
        if rb_: cps = CM('BVM')['mat'][n][0]; plb = 'psalms of the Feasts of Our Lady: "%s" (%s)' % (rb_['t'][rb_['t'].index('Psalmus'):], cite([rb_['pg']], False))          # the Holy Name (p. 323, pdf 401)
        if len(cps) != 3: raise SystemExit('%s: %d psalms in the Common\'s Nocturn %d' % (date, len(cps), n + 1))
        pss = []
        for j, (keys, cant, cpg) in enumerate(cps):
            a = fx['ants'][j] if fx['ants'] else noted(cant, fn)
            if a is None: raise SystemExit('%s: no antiphon for psalm %s' % (date, keys))
            pss.append(({'keys': keys, 'pg': [cpg], 'note': 'the psalm as the %s prints it (p. %s), said from the Psalter\'s text' % (plb, book(cpg))}, a['l'][0], a['pg'], a.get('note')))
        V = v_with_r(u.get('n%d' % (n + 1), []), fx['V']) or noted(cV, fn)
        if V is not None and not re.search(r'\sR\.\s', V['l'][0]):          # printed by its first words ("V. Amávit eum Dóminus.", S. Nicolai, p. 976, pdf 1050): the Common's versicle that begins so
            w_ = plainl(re.sub(r'^V\.\s*', '', V['l'][0])).rstrip(' .'); cs_ = [x for _, x in cm['mat'] if x is not None] + [C[k_] for k_ in ('laud_V', 'v1_V', 'v2_V') if C.get(k_)] + [C[h_]['V'] for h_ in ('tert', 'sext', 'non') if C[h_].get('V')]
            hit_ = next((x for x in cs_ if plainl(re.sub(r'^V\.\s*', '', x['l'][0])).startswith(w_) and re.search(r'\sR\.\s', x['l'][0])), None)
            if hit_: V = noted(hit_, 'printed by its first words: "%s" (%s)' % (V['l'][0], cite(V['pg'], False)))
        if V is None and u.get('n%d' % (n + 1)):          # the sign of the versicle lost: the line before the lessons with its R. ("Hoc signum Crucis erit in cælo. R. Cum Dóminus ...")
            V = v_lost(u['n%d' % (n + 1)])
        if V is None and spec.get('fps'): V = P(['V.'], [])          # the feria's, put in by duplex_base below
        if V is None: raise SystemExit('%s: no versicle in Nocturn %d' % (date, n + 1))
        O['noct'].append((pss, V))
        for j in range(3):
            num = 3 * n + j + 1
            if fx['L']: O['lessons'][num] = fx['L'][j]
            elif n == 0 and N1: O['lessons'][num] = N1[0][j]
            elif III: O['lessons'][num] = noted(III[0][j], '"%s" (%s); %s' % (III[3]['t'].rstrip('.'), cite([III[3]['pg']], False), III[2]))
            else:
                L = C['L'].get(num)
                if L is None: raise SystemExit('%s: lesson %d not found' % (date, num))
                O['lessons'][num] = noted(L, fn)
            r = fx['R'].get(num) or (N1[1][j] if n == 0 and N1 and N1[1] else None)
            O['resp'][num] = r if r else noted(III[1][num], III[2]) if III and III[4] == spec['fam'] and num in III[1] else noted(C['R'][num], fn)
    if spec.get('lent'):
        L3, R3 = lent_homily(spec['lent'])
        for n in range(3): O['lessons'][n + 7], O['resp'][n + 7] = L3[n], R3[n + 7]
    O['ante_laudes'] = fp['ante_laudes'] or head_v(u) or noted(C['ante_laudes'], fn)
    lk, lrub = sunday_laud_keys()
    la = fp['laud_ants'] or [noted(x, fn) for x in C['laud_ants']]
    if len(la) != 5 or len(lk) != 5: raise SystemExit('%s Lauds: %d antiphons, %d psalms' % (date, len(la), len(lk)))
    O['laud_items'] = [(k, a['l'][0], a['pg'], a.get('note')) for k, a in zip(lk, la)]
    O['laud_note'] = 'the Psalter\'s Sunday Lauds, I place, p. 13 (pdf 91): "Psalmi cum Cantico de Dominica superius appositi dicuntur etiam, sub Antiphonis Officio diei congruentibus ... in Totis Duplicibus I vel II classis ... Apostolorum ... itemque in quolibet Festo novem Lectionum proprias Antiphonæ ad Laudes habente"'
    lc = fp['laud_cap']
    O['laud_cap'] = resolve(lc, fp['v1'].get('cap') if lc is not None and lc.get('cue') and re.search(r'(I|j) Vesp|supra', lc['l'][0]) else None, C['laud_cap'], 'Capitulum', fn)
    hy = fp['laud_hymn']
    if hy is None and lc is not None and lc.get('cue') and 'Hymnus' in lc['l'][0]:
        hy = P([re.search(r'Hymnus [^,]*', lc['l'][0]).group(0) + ', de Communi'], lc['pg'], cue=True)
    O['laud_hymn'] = resolve(hy, None, C['laud_hymn'], 'Hymnus', fn)
    lv = fp['laud_V']
    if lv is None and lc is not None and lc.get('cue') and re.search(r'\bV\. ', lc['l'][0]):
        lv = P([re.search(r'V\. [^,]*', lc['l'][0]).group(0) + ', de Communi'], lc['pg'], cue=True)
    if lv is not None and lv.get('cue'):
        O['laud_V'] = noted(cue_ok(re.sub(r',.*$', '', lv['l'][0]), C['laud_V'], 'V.'), '"%s" (%s); %s' % (lc['l'][0].rstrip('.'), cite(lc['pg'], False), fn))
    else: O['laud_V'] = lv or noted(C['laud_V'], fn)
    O['bened'] = fp['bened'] or noted(C['bened'], fn)
    # the Hours
    hours = {}
    hr = A.first(u.get('tert', []), r'^Capitula, R')
    hc = next((b for k in u for b in u[k] if re.search(r'R ?R?\.? et V ?V?\.? Horarum (ut in|de) Comm', b['t'])), None) if spec['fam'] == 'OWN' else None
    if hc:          # "R R. et V V. Horarum de Communi plurimorum Martyrum, pag. 68*" (All Saints, p. 1743)
        k_ = com_refs(hc['t']); k_ = k_[0][0] if k_ else None
        if k_ is None: raise SystemExit('%s: the Common of %r' % (date, hc['t'][-80:]))
        C = dict(C, **{hk: {x: (noted(CM(k_)['C'][hk][x], '"%s" (%s)' % (hc['t'][-90:].lstrip('— '), cite([hc['pg']], False))) if x != 'cap' else None) for x in ('cap', 'rbr', 'V')} for hk in ('tert', 'sext', 'non')})
    if hr: fn = '"%s" (%s); %s' % (hr['t'].rstrip('.'), cite([hr['pg']], False), fn)
    hx = hours_common([b for v_ in u.values() for b in v_]) if spec['fam'] != 'OWN' else None
    if hx and FFAM.get(hx[0], hx[0]) != spec['fam'] and FFAM.get(hx[0]) in FAM:          # the Hours of another Common than the feast's
        Cx = FAM[FFAM[hx[0]]](); C = dict(C, laud_cap=Cx['laud_cap'], **{hk: Cx[hk] for hk in ('tert', 'sext', 'non')}); fn = hx[1] + '; ' + Cx['label']
    for hk in ('tert', 'sext', 'non'):
        hp = fp['hours'].get(hk)
        Ch = C[hk]
        if spec.get('bvm') and e['season'] in SEPT: Ch = dict(Ch, rbr=bvm_rbr(hk))
        x = {}
        cap = hp.get('cap') if hp else None
        if cap is not None and cap.get('cue') and re.search(r'ut (in Laudibus|infra in ij Vesp|in ij Vesp)', cap['l'][0]):
            x['cap'] = noted(cue_ok(re.sub(r',.*$', '', cap['l'][0]), O['laud_cap'], 'Capitulum'), '"%s" (%s)' % (cap['l'][0].rstrip('.'), cite(cap['pg'], False)))
        elif cap is not None and cap.get('cue') and re.search(r'de Communi', cap['l'][0]):
            x['cap'] = noted(Ch['cap'] if Ch['cap'] and not Ch['cap'].get('cue') else C['laud_cap'], '"%s" (%s); %s' % (cap['l'][0].rstrip('.'), cite(cap['pg'], False), fn))
        elif cap is not None: x['cap'] = cap
        else: x['cap'] = noted(Ch['cap'] if Ch['cap'] and not Ch['cap'].get('cue') else C['laud_cap'], fn)
        rb = hp.get('rbr') if hp else None
        if rb is not None and not re.search(r'\sV\.\s', rb['l'][0]) and '*' in rb['l'][0]:          # the V. of the short responsory read as a block of its own (None of the Immaculate Conception, p. 991, pdf 1065)
            hb_ = u.get(hk, []); i_ = next((k for k, b in enumerate(hb_) if re.sub(r'\s+', ' ', b['t']).startswith(rb['l'][0][:40])), None)
            if i_ is not None and i_ + 1 < len(hb_) and re.match(r'^V\. .*Glória', hb_[i_ + 1]['t']): rb = P([rb['l'][0] + ' ' + re.sub(r'\s+', ' ', hb_[i_ + 1]['t'])], rb['pg'] + [hb_[i_ + 1]['pg']]); hp['V'] = next((P([re.sub(r'\s+', ' ', b['t'])], [b['pg']]) for b in hb_[i_ + 2:] if b['t'].startswith('V. ')), hp.get('V'))
        if rb is not None and not re.search(r'\sV\.\s', rb['l'][0]):
            x['rbr'] = noted(cue_ok(rb['l'][0], Ch['rbr'], 'R. br.'), '"%s" (%s); %s' % (rb['l'][0], cite(rb['pg'], False), fn))
        else: x['rbr'] = rb or noted(Ch['rbr'], fn)
        vv = hp.get('V') if hp else None
        x['V'] = vv or noted(Ch['V'], fn)
        if spec['td'] and e['season'] not in SEPT: x['rbr'] = ber_piece(x['rbr'], ALLEL_RUB)
        hours[hk] = x
    O['hours'] = hours
    O['prime_allel'] = spec['td'] and e['season'] not in SEPT
    O['pretiosa'] = None
    if spec['exc']:
        a1 = O['laud_items']
        O['prime_psalms'] = (FESTAL_PRIME, a1[0][1], a1[0][2])
        O['prime_note'] = FEST
        sk = {hk: sunday_hour_keys(hk) for hk in ('tert', 'sext', 'non')}
        O['hour_psalms'] = {'tert': (sk['tert'], a1[1][1], a1[1][2]), 'sext': (sk['sext'], a1[2][1], a1[2][2]), 'non': (sk['non'], a1[4][1], a1[4][2])}
        O['hour_note'] = FEST
    else:
        O['prime_psalms'] = feria_hour(f, 'prim')
        O['hour_psalms'] = feria_psalms_hours(f)
        O['prime_note'] = O['hour_note'] = spec['why']
    if spec.get('bvm'): O['ben9'] = ben9_bvm(u, date)
    if spec.get('fps'):          # § XII.6: antiphons, psalms and versicles of the three Nocturns, and the antiphons with the psalms of Lauds and the Hours, of the feria
        if any(fx['ants'] for fx in fp['noct']): raise SystemExit('%s: antiphons of its own' % date)
        own_l, own_n = O['laud_items'], O['laud_note']; O.pop('laud_items'); O.update(duplex_base(date, f, C, None))
        if fp['laud_ants']: O['laud_items'] = own_l; O['laud_note'] = own_n          # § XII.4: "Quod si aliquod ... proprias ... habeat Antiphonas in Matutino, Laudibus aut Vesperis, eas cum suis Psalmis ... retineat"
    O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud')
    if spec['names']:
        O['questions'].append(('Matutinum', 'N.', QNAME % ', '.join('%s %s' % (c, spec['names'][c]) for c in ('nom', 'gen', 'dat', 'acc', 'voc')), 'Brev. S.O.P. 1924, Proper p. %s' % book(spec['u'][0]), {'status': 'settled', 'ruling': RUL_N}))
    return O

def vo_big(key, which):
    """Vespers from the chapter of a greater feast: I Vespers (§ XIX.1, p. [26]-[27]: the five psalms Laudáte púeri ... under one
    antiphon, "Post Capitulum dicatur Responsorium") or II Vespers (the Common's psalms, § XII.3)"""
    spec = BIG[key]; u, h, fp = big_fp(key)
    cm = CM(spec['fam']); C = cm['C']; fn = cm['label'] + ' (pp. %s)' % cm['pp']
    v1 = fp['v1']
    if which == 'v1':
        VO = {'ant': v1['ant'] or C.get('v1_ant'), 'cap': resolve(v1['cap'], None, C['v1_cap'], 'Capitulum', fn), 'resp': v1['resp'] or noted(C['v1_resp'], fn),
              'hymn': resolve(v1['hymn'], None, C['v1_hymn'], 'Hymnus', fn), 'V': v1['V'] or noted(C['v1_V'], fn), 'magn': v1['magn'] or noted(C['v1_magn'], fn)}
    else:
        v2 = fp['v2']
        cap = v2['cap']
        own_cap = resolve(v1['cap'], None, C['v1_cap'], 'Capitulum', fn)
        own_hy = resolve(v1['hymn'], None, C['v1_hymn'], 'Hymnus', fn)
        om = next((b_ for b_ in u.get('v2', []) if re.match(r'^Omnia ut in j Vesperis, præter sequentia', b_['t'])), None)          # Christ the King (suppl. p. 15, pdf 2145)
        if om is not None and cap is None:
            n_ = '"%s" (%s)' % (om['t'].rstrip(':. '), cite([om['pg']], False))
            VO = {'cap': noted(own_cap, n_), 'hymn': noted(v2['hymn'] or own_hy, n_), 'V': v2['V'] or noted(v1['V'], n_)}
        elif cap is not None and cap.get('cue'):
            t = cap['l'][0]; n_ = '"%s" (%s)' % (t.rstrip('.'), cite(cap['pg'], False))
            if re.match(r'^Capitulum, Hymnus et V\. ut in j Vesp', t): t = 'Capitulum, Hymnus, V., ut in j Vesperis'
            VO = {'cap': noted(cue_ok(re.sub(r',.*$', '', t), own_cap, 'Capitulum'), n_)}
            hm = re.search(r'Hymnus ?([^,]*)', t)
            VO['hymn'] = noted(cue_ok(('Hymnus ' + hm.group(1)).strip(), own_hy, 'Hymnus'), n_) if hm else (v2['hymn'] or own_hy)
            vm = re.search(r'\bV\. ?([^,]*)', t)
            VO['V'] = v2['V'] or (noted(cue_ok('V. ' + vm.group(1), v1['V'] or C['v1_V'], 'V.'), n_) if vm else noted(C.get('v2_V') or C['v1_V'], fn))
        else:
            VO = {'cap': cap or noted(C.get('v2_cap') or C['v1_cap'], fn), 'hymn': v2['hymn'] or noted(C.get('v2_hymn') or C['v1_hymn'], fn),
                  'V': v2['V'] or noted(C.get('v2_V') or C['v1_V'], fn)}
        if VO['hymn'] is not None and VO['hymn'].get('cue'):          # "Hymnus Ave maris stella, et V. Respónsum accépit, ut in j Vesperis" (p. 1066)
            t = VO['hymn']['l'][0]; n_ = '"%s" (%s)' % (t.rstrip('.'), cite(VO['hymn']['pg'], False)); vm = re.search(r'\bV\. ([^,]*)', t)
            VO['hymn'] = noted(cue_ok('Hymnus ' + re.sub(r'^Hymnus\s*|,.*$', '', t), own_hy, 'Hymnus'), n_)
            if vm: VO['V'] = noted(cue_ok('V. ' + vm.group(1), v1['V'] or C['v1_V'], 'V.'), n_)
        for k_ in ('cap', 'hymn', 'V'):
            if VO[k_] is None or VO[k_].get('cue'): raise SystemExit('%s: II Vespers: %s unresolved: %r' % (key, k_, VO[k_] and VO[k_]['l'][0][:60]))
        VO['ant'] = v2['ant'] or C.get('v2_ant')
        pl_ = next((b_ for b_ in u.get('v2', []) if re.match(r'^Super Psalmos (?:de Epiphania, pag\. 359, |dicatur )prima Antiphona Laudum', b_['t'])), None)          # and S. Thomas of Aquino: "Super Psalmos dicatur prima Antiphona Laudum respectiva, ut supra" (p. 1142, pdf 1220; part54c A12, 22 Dec 2026)
        if pl_ is not None: VO['ant'] = noted(fp['laud_ants'][0], '"%s" (%s)' % (pl_['t'].rstrip('.'), cite([pl_['pg']], False)))
        VO['magn'] = v2['magn'] or noted(C['v2_magn'], fn)
    if head_v(u): VO['V'] = head_v(u)
    if VO['ant'] is None: raise SystemExit('%s %s: no antiphon over the psalms' % (key, which))
    VO['oratio'] = fp['ora'][which]; VO['names'] = spec['names']
    if which == 'v1':
        keys = [k for k, _, _ in A.section_psalms(SEC[('dom', 'vesp1td')], 'pa') if not k.startswith('C:')]
        if len(keys) != 5: raise SystemExit('I Vespers of a Totum Duplex: %d psalms' % len(keys))
        VO['psalms'] = ([(k,) for k in keys], VO['ant'], '§ XIX.1 (p. [26]-[27]): "ad primas Vesperas dicuntur hi Psalmi: Laudate pueri; Laudate Dominum omnes; Lauda anima mea; Laudate Dominum quoniam; Lauda Jerusalem ... Una sola Antiphona dicitur super Psalmos"; In Totis Duplicibus ad I Vesperas, Psalter pp. 45-47 (pdf 123-125)')
    else:
        ok_, on_ = own_v2_psalms(u)
        if ok_ and len(ok_) == 5: VO['psalms'] = (ok_, VO['ant'], 'the psalms the feast names: %s' % on_); return VO
        if len(cm['v2']) != 5: raise SystemExit('%s II Vespers: %d psalms in the Common' % (key, len(cm['v2'])))
        VO['psalms'] = ([k for k, _, _ in cm['v2']], VO['ant'], 'the psalms of the %s, AD II VESPERAS (p. %s), said from the Psalter\'s text: § XII.3 (p. [22]) "ad Matutinum vero et Vesperas dicantur ut in Communi"; one antiphon over the psalms, as the Proper and the Common print it' % (cm['v2lab'], book(cm['v2'][0][2])))
    return VO

# a psalm a feast divides otherwise than the Psalter: {key: (heading as printed, [(Psalter part, first verse, last verse)], page)}.
# Christ the King, III Nocturn: "Psalmus 88" to "Et ponam in sæculum sæculi semen ejus", "Psalmus 88, ij" from "Si autem derelíquerint"
# (suppl. pp. 10-12, pdf 2140-2142, seen on the images); the text from the Psalter (pp. 173-175)
OWNDIV = {'88/rex1': ('Psalmus 88', [('88:2', 2, 19), ('88:20', 20, 30)], [2140, 2141]),
          '88/rex2': ('Psalmus 88, ij', [('88:20', 31, 37), ('88:39', 38, 99)], [2141, 2142])}
def _own_div(key, a1, a2):
    head, cut, pp = OWNDIV[key]
    L, E, pg = [], [], list(pp)
    for k, v1, v2 in cut:
        r = PS[k]; n0 = None
        for n, v, e in zip(r['nums'], r['verses'], r['en']):
            n0 = n or n0
            if v1 <= n0 <= v2:
                lab = ('<n>%d:%d</n> ' % (r['psalm'], n)) if n else ''
                L.append(lab + v); E.append(lab + e)
        pg += r['pages']
    G, gp = A.gloria()
    pre = ['<r>Ant.</r> ' + a1] if a1 else []; post = ['<r>Ant.</r> ' + a2] if a2 else []
    eb = A.english('\n'.join(pre + G + post))[0].split('\n')
    h = '<r>%s</r>' % head
    return '\n'.join(pre + [h] + L + G + post), '\n'.join(eb[:len(pre)] + [h.replace('Psalmus', 'Psalm')] + E + eb[len(pre):]), pg + gp

def psrow(keys, a1=None, a2=None):
    """one psalm said under one Glória (a psalm the Psalter divides, said whole), the antiphon before (a1) and/or after (a2)"""
    keys = list(keys)
    if keys[0] in OWNDIV: return _own_div(keys[0], a1, a2)
    rs = [PS[k] for k in keys]
    head = A.psalm_head(keys[0], whole=len(rs) > 1)
    G, gp = A.gloria()
    pre = ['<r>Ant.</r> ' + a1] if a1 else []; post = ['<r>Ant.</r> ' + a2] if a2 else []
    la = pre + [head] + ['§' + x['la'] for x in rs] + G + post
    eb = A.english('\n'.join(pre + G + post))[0].split('\n')
    en = eb[:len(pre)] + [head.replace('Psalmus', 'Psalm')] + ['§' + x['en_id'] for x in rs] + eb[len(pre):]
    return '\n'.join(la), '\n'.join(en), [p for x in rs for p in x['pages']] + gp

def one_ant_psalms(day, H, keys, ant, apg, note=None, pre=None):
    """psalms under one antiphon: the antiphon before the first and after the last (pre: an antiphon begun before the psalms, as
    the book prints it, said whole after them)"""
    for n, ks in enumerate(keys):
        ks = ks if isinstance(ks, (tuple, list)) else (ks,)
        la, en, pg = psrow(ks, (pre or ant) if n == 0 else None, ant if n == len(keys) - 1 else None)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg + (list(apg) if n in (0, len(keys) - 1) and apg else []), note=note if n == 0 else None,
            en=('<h>Psalms</h>\n' if n == 0 else '') + en)

def vespers_big(day, e, VO, mems):
    H = 'Vespera'
    opening(day, H, e)
    keys, ant, note = VO['psalms']
    one_ant_psalms(day, H, keys, ant['l'][0], ant['pg'], note=note)
    cap_add(day, H, noted(VO['cap'], VO.get('divide')) if VO.get('divide') else VO['cap'], VO.get('names'))
    if VO.get('resp'):
        add(day, H, '<h>Responsorium</h>\n' + '\n'.join(A.resp_lines(subst(VO['resp']['l'][0], VO.get('names')))), VO['resp']['pg'],
            note='; '.join(x for x in (VO['resp'].get('note'), '§ XIX.1 (p. [27]): "Post Capitulum dicatur Responsorium"') if x))
    if VO.get('prosa'): add(day, H, '<h>Prosa</h>\n<n>%s</n>\n' % VO['prosa']['note'] + '\n'.join(VO['prosa']['l']), VO['prosa']['pg'])
    hymn_add(day, H, VO['hymn'])
    v_add(day, H, VO['V'], VO.get('names'))
    cant_add(day, H, 'M', VO['magn'], VO.get('names'))
    oratio_add(day, H, VO)
    for m in mems: memoria_add(day, H, m)
    A.conclusion(day, H)

# ------------------------------------------------------------------ Memoriae of 17-31 Jan not in MEMS/F
_ENG = {}
NNBIG = {'S0903': 'not the day of his death: "die vicésima mensis augústi ... ad cæléstem pátriam evolávit" (his lesson)'}          # Iste Conféssor begins otherwise "si ... non sit natalis ipsius" (p. 75*, pdf 1975)
def prosa_inviolata():
    """the Prosa of the I Vespers of the Purification, after the Glória Patri of the responsory (p. 1064, pdf 1140, read on the page image 22 Dec 2026): the rubric and the nine verses"""
    bl = blocks(1140, 1140); r = next(b for b in bl if 'Omissa resumptione, statim dicatur' in b['t'])
    rub = re.search(r'Omissa resumptione, statim dicatur ab utroque choro alternatim Prosa sequens:', r['t']).group(0)
    i = find(bl, r'^Invioláta, intácta'); j = find(bl, r'^O benígna'); L = []
    for b in bl[i:j + 1]: L += re.split(r'(?<=María,) (?=Quæ es effécta)', re.sub(r'\s+', ' ', b['t']).strip())
    if len(L) != 9: raise SystemExit('Purification: the Prosa has %d verses, nine are printed' % len(L))
    return P(L, [1140], note=rub)
_vo_big0 = vo_big
def vo_big(key, which):
    VO = _vo_big0(key, which); k = key.split('@')[0]
    if k == 'S0202' and which == 'v1': VO = dict(VO, prosa=prosa_inviolata())
    if k in NNBIG and VO.get('hymn') and VO['hymn']['l'][0].startswith('Iste Conf'): VO = dict(VO, hymn=noted(CM('CP')['C']['v1_hymn_nn'], NNBIG[k]))
    return VO
def eng(date):
    y = int(date[:4])
    if y not in _ENG: _ENG[y] = A.engine(y)
    return _ENG[y].get(date)

def next_date(date):
    return (datetime.date.fromisoformat(date) + datetime.timedelta(days=1)).isoformat()

def unit_mems(a, b, s, e_):
    """the Memoriae a feast's page prints ("In j Vesperis et Laudibus Memoria S. N." | Oratio | text), anywhere in its unit"""
    return proper_head(seg(a, b, s, e_))['mems']

# saints commemorated only (Memoria): (unit printing the prayer, Common, names, the Saint's date)
MEMO = {
    'S. Priscæ Virg. et Mart.': ((1094, 1099, r'^Die 18 Januarii', r'^Die 19 Januarii'), 'VM', dict(nom='Prisca', gen='Priscæ', dat='Priscæ', acc='Priscam', voc='Prisca'), '01-18'),
    'S. Emerentianæ Virg. et Mart.': ((1114, 1121, r'^Die 23 Januarii', r'^Die 24 Januarii'), 'VM', dict(nom='Emerentiána', gen='Emerentiánæ', dat='Emerentiánæ', acc='Emerentiánam', voc='Emerentiána'), '01-23'),
    'S. Timothei Ep. et Mart.': ((1121, 1122, r'^Die 24 Januarii', r'^Die 25 Januarii'), 'MP', dict(nom='Timótheus', gen='Timóthei', dat='Timótheo', acc='Timótheum', voc='Timóthee'), '01-24'),
    'S. Polycarpi Ep. et Mart.': ((1129, 1131, r'^Die 26 Januarii', r'^Die 27 Januarii'), 'MP', dict(nom='Polycárpus', gen='Polycárpi', dat='Polycárpo', acc='Polycárpum', voc='Polycárpe'), '01-26'),
}
MEMT = {'S. Priscæ Virg. et Mart.': 'S. Priscæ Virginis et Martyris', 'S. Emerentianæ Virg. et Mart.': 'S. Emerentianæ Virginis et Martyris',
        'S. Timothei Ep. et Mart.': 'S. Timothei Episcopi et Martyris', 'S. Polycarpi Ep. et Mart.': 'S. Polycarpi Episcopi et Martyris'}
FIXT = [('beáti Polcárpi Mártyris', 'beáti Polycárpi Mártyris')]

def mem_extra(m, date, hour):
    md = date[5:]; t = m['title']; k = m.get('key')
    if k in BIG_OWN or k in BIG and BIG[k]['md'] == md and hour != 'laud' and m['kind'] == 'praecedentis':          # as F_OWN: not the feasts _auto() adds during a run, but the day's own (always added with its day)
        spec = BIG[k]; u, h, fp = big_fp(k)
        if hour == 'laud': a, V, w = fp['bened'], fp['laud_V'], 'Lauds'
        elif spec['md'] == md: a, V, w = fp['v2']['magn'], fp['v2']['V'] or fp['v1']['V'], 'II Vespers'
        else: a, V, w = fp['v1']['magn'], fp['v1']['V'], 'I Vespers'
        if a is None or V is None: return None
        note = {'sequentis': 'de sequenti', 'praecedentis': 'de præcedenti'}.get(m['kind'])
        return {'done': mem(spec['mtitle'], a, V, fp['ora'][{'Lauds': 'laud', 'I Vespers': 'v1', 'II Vespers': 'v2'}[w]], spec['names'], '; '.join(x for x in (note, 'the antiphon and V. of its %s, as its page prints them' % w) if x))}
    if t in MEMO:
        un, fam, nm, sd = MEMO[t]
        pm = next((x for x in unit_mems(*un) if plainl(x['title'])[:8] == plainl(t)[:8]), None)
        if pm is None: raise SystemExit('%s: the prayer of %s not found' % (date, t))
        o = pm['oratio']; fx = [f for f in FIXT if f[0] in o['l'][0]]
        if fx: o = dict(o, l=[o['l'][0].replace(fx[0][0], fx[0][1])], note='the reader\'s slip corrected: %s → %s' % fx[0])
        hr = 'laud' if hour == 'laud' else ('v1' if (m.get('ofNext') or sd != md) else 'v2')
        return {'title': MEMT.get(t, pm['title']), 'fam': fam, 'hour': hr, 'oratio': noted(o, '"%s" (%s)' % (pm['rub']['l'][0], cite(pm['rub']['pg'], False))), 'names': nm}
    if m['kind'] == 'sequentis' and t == 'Dominica' and k == '7a':
        # the I Vespers of Septuagesima (Saturday, pp. 430-431, pdf 508-509)
        bl = seg(508, 509, r'^AD VESPERAS', r'^Dóminus vobíscum')
        mg = A.first(bl, r'^Ad Magnificat'); V = A.first(bl, r'^V\. Vespertína'); oi = bl.index(A.first(bl, r'^Oratio$')); o = bl[oi + 1]
        return {'done': mem('Dominicæ in Septuagesima', P([mg['t']], [mg['pg']]), P([V['t']], [V['pg']]), P([o['t']], [o['pg']]),
                            note='de sequenti: the Magnificat antiphon, V. and prayer of its I Vespers, pp. 430-431 (pdf 508-509)')}
    if m['kind'] == 'bvmSun' and hour != 'laud':
        return {'done': bvm_sun_v()}
    return None

def bvm_sun_v():
    """the Memoria of Our Lady at the II Vespers of Sundays (Psalter p. 45; "Ad Memoriam de B Maria V. Ant. Regáli, V. Ora pro
    nobis, Oratio Prótege, pag. 45", p. 437, pdf 515)"""
    V = SEC[('dom', 'vesp')]
    a = A.first(V, r'^Ant\. Regáli'); v = A.first(V, r'^V\. Ora pro nobis'); o = A.first(S.blocks(98, 98), r'^Prótege Dómine')
    vt = re.sub(r'\s*(T\. P\.|P\. T)\.? Allelúia\.?', '', v['t'])
    at_ = re.sub(r'\s*(T\. P\.|P\. T)\.? Allelúia\.?', '', a['t'])
    return mem('de S. Maria', P([at_], [a['pg']]), P([vt], [v['pg']]), P([o['t']], [o['pg']], note='the prayer Prótege as printed at the Lauds Memoria, p. 20 (pdf 98)'),
               note='"In omnibus Dominicis per totum annum, quando de Dominica agitur, fiat Memoria de B. Maria V. in ij Vesperis ut in Psalterio pag. 45 notatum est" (p. 398, pdf 476)')

# ------------------------------------------------------------------ the Vespers of a day (all kinds)
NEXT_VO.update({'2027-01-26': lambda: vo_feast('S0127', 'v1')})
OCTV1 = ('the Vespers from the chapter of the octave day, without the responsory: "In primis Vesperis Octavæ diei, quæ a Capitulo sine Responsorio incipiunt" (§ XXV.2, p. [29], pdf 49; § XXVI.1; § XII.8, p. [23]: "exceptis '
         'diebus Octavis solemnibus"; Ordo 1944, 24 May and 22 June: "a cap. (sine R.) seq."); the psalms before it are of the Office of the day')
def vesp_of(date, e):
    if date[5:] == '12-31': return 'circ', {}, []          # p. 310 (pdf 388): "Vesperæ dicuntur de sequenti sine Memoria" : proper24.vespers1_circ
    """('big', VO, mems) | ('sun', VO, mems) | (psalms, VO, mems): the Vespers the engine gives the day"""
    if e['vesperae']['of'] == 'none' and e['cls'] == '3L': return ('fer', {}, [])
    ve = e['vesperae']
    mems = mem_list(ve['memoriae'], date, 'vesp')
    z = e if ve['of'] == 'cur' else eng(next_date(date))
    if is_octoff(z) and z['octaveOf'] == 'CorpusChristi':          # "Psalmus Dixit Dóminus, cum ceteris, super Psalmos Ant. Sapiéntia ... ut in ij Vesperis Festi" (p. 733, pdf 811; the octave day's I Vespers too, p. 743, pdf 821)
        fe, kk, OF = oct_feast('CorpusChristi', date[:4]); VO = dict(vo_big(kk, 'v2')); VO.pop('resp', None)
        if z['cls'] == 'INOCT': q = oct_mem({'key': 'CorpusChristi', 'kind': 'octave'}, z['date'], 'vesp')['done']; VO.update(magn=q['ant'], V=q['V'], oratio=q['oratio'])
        else: VO['magn'] = noted(vo_big(kk, 'v1')['magn'], 'the octave day (p. 744, pdf 822): the antiphon of the I Vespers of the Feast')
        return ('big', VO, mems)
    if is_octoff(z) and z['octaveOf'] == 'SCJ':          # "omnia ut in festo"; the octave day: "in I Vesperis non dicitur R."; Ordo 1944, 19 June: "Vesp. (Ps. et ant. de SS. Corde)"
        fe, kk, OF = oct_feast('SCJ', date[:4]); VO = dict(vo_big(kk, 'v1' if z['cls'] == 'OCTD' and ve['of'] == 'next' else 'v2')); VO.pop('resp', None); VO['magn'] = noted(VO['magn'], SCJOCT if z['cls'] == 'INOCT' else '"In die Octava SSmi Cordis omnia fiant ut in festo, nisi quod in I Vesperis non dicitur R." (%s)' % SCJAM)
        if z['cls'] == 'OCTD' and ve['of'] == 'next' and ve['how'] == 'capitulo' and not is_octoff(e) and e['cls'] in ('D', 'SD', 'S', '3L', 'FER'):          # 10 June 2027
            VO.pop('ant', None); VO.pop('psalms', None); VO['cap'] = noted(VO['cap'], OCTV1); return (vesp_feria_psalms(wd(date)), VO, mems)
        return ('big', VO, mems)
    if is_octoff(z): return vespers_spec(date, e)
    if ve['of'] == 'cur':
        if e['key'] in BIG: return ('big', vo_big(e['key'], 'v2'), mems)
        if e['key'] in SUNU: return ('sun', vo_sun(e['key']), mems)
        if e['key'] in M62KEYS: return ('big', vo_m62('v2'), mems)
    else:
        nx = eng(next_date(date))
        if nx and not in_jan(nx) and nx['kind'] in ('feast', 'tfeast'): auto(nx['key'], nx)
        if nx and (AUTO.get((nx['key'], nx['date'])) or ('',))[0] == 'BIG': nx = dict(nx, key=AUTO[(nx['key'], nx['date'])][2])
        if ve['how'] == 'integral' and nx and nx['key'] in BIG: return ('big', vo_big(nx['key'], 'v1'), mems)
        if ve['how'] == 'integral' and nx and nx['key'] in M62KEYS: return ('big', vo_m62('v1'), mems)
    return vespers_spec(date, e)

_vesp_of0 = vesp_of
VPSF = ('§ XII.6 (p. [23], pdf 43): "Ad Laudes et ad Vesperas Antiphonæ cum Psalmis de Feria"; § XII.4 (p. [22]) gives the psalms of the Common only to a feast that has an antiphon of its own at Vespers, and its page prints none '
        '(rub54 no. 3; Ordo 1944, 30 Sept.: "Ps. fer.")')
SCJCAP = ('"Vesp. (Ps. et ant. de SS. Corde) a cap. seq." (Ordo S.O.P. 1944, 19 June, a day within this Octave before a Semiduplex; 21 June, before a Duplex); § XII.3 (p. [22]): the "integræ Octavæ Domini, quæ in universali Ecclesia recoluntur" '
          'keep their own psalms at Vespers (rub54 no. 29)')
def vesp_of(date, e):
    """the psalms of the II Vespers of a feast below the II class (22 Dec 2026):
    - without an antiphon of its own over them (S. Jerome, 30 Sept.; S. Francis Xavier, 3 Dec.): those of the feria (VPSF);
    - with one, "eas cum suis Psalmis ... retineat" (§ XII.4, p. [22]), also when the following Office begins at the chapter (§ XII.9: "in concomitantia dividunt Vesperas a Capitulo"): S. Cecilia
      "Super Psalmos Ant. Cantántibus órganis ... Psalmus Dixit Dóminus, cum ceteris de Communi unius Virginis, pag. 110*" (p. 1804, pdf 1880), S. Clement (p. 1807, pdf 1883), S. Nicholas (p. 980, pdf 1054);
      rub54 no. 4, part54c A3, A5, A6"""
    V = _vesp_of0(date, e); ve = e['vesperae']
    if is_octoff(e) and e['octaveOf'] == 'SCJ' and e['cls'] == 'INOCT' and ve['of'] == 'next' and ve['how'] == 'capitulo' and not isinstance(V[0], str):          # 8 June 2027, before BB. Diana and companions (Semiduplex)
        O_ = vo_big(oct_feast('SCJ', date[:4])[1], 'v2')
        return ('big', dict(V[1], **{x: noted(O_[x], SCJCAP) if isinstance(O_[x], dict) else O_[x] for x in ('ant', 'psalms') if x in O_}), V[2])
    if e['cls'] not in ('D', 'SD', 'TD') or e['kind'] not in ('feast', 'tfeast') or in_jan(e): return V
    r = AUTO.get((e['key'], date)); k = r[2] if r and r[0] == 'BIG' else e['key']
    if k not in BIG or BIG[k]['exc']: return V
    own = big_fp(k)[2]['v2'].get('ant')
    if ve['of'] == 'cur' and own is None and V[0] == 'big':
        VO = {x: y for x, y in V[1].items() if x not in ('ant', 'psalms')}; ps, nt = vesp_feria_psalms(wd(date)); return ((ps, nt + '; ' + VPSF), VO, V[2])
    if ve['of'] == 'next' and ve['how'] == 'capitulo' and own is not None and not isinstance(V[0], str):
        return ('big', dict(V[1], psalms=vo_big(k, 'v2')['psalms']), V[2])
    return V

# ------------------------------------------------------------------ the Sundays (Proper of the Time; the Psalter's Sunday)
SUNU = {'Epi2': dict(u=(467, 476, r'^AD MATUTINUM', r'^FERIA SECUNDA'), title='Dominica I post Octavam Epiphaniæ'),
        '7a': dict(u=(509, 515, r'^DOM(INICA|\.) IN SEPTUAGESIMA', r'^PER HEBDOMADAM'), title='Dominica in Septuagesima'),
        '6a': dict(u=(519, 525, r'^DOMINICA IN SEXAGESIMA', r'^PER HEBDOMADAM'), title='Dominica in Sexagesima'),
        '5a': dict(u=(527, 532, r'^DOM(INICA|\.) IN QUINQUAGESIMA', r'^FERIA SECUNDA'), title='Dominica in Quinquagesima')}
M62KEYS = set()
TITLE.update({k: v['title'] for k, v in SUNU.items()})
F['S0124b'] = dict(u=(1121, 1122, r'^Die 24 Januarii', r'^Die 25 Januarii'), fam='CP', title='B. Marcolini Confessoris',
                   names=dict(nom='Marcolínus', gen='Marcolíni', dat='Marcolíno', acc='Marcolínum', voc='Marcolíne'))
FEAST_DATE['S0124b'] = '01-24'
def sun_unit(key):
    a, b, s, e_ = SUNU[key]['u']
    bl = seg(a, b, s, e_)
    if not bl[0]['t'].startswith('AD MATUTINUM') and 'AD MATUTINUM' in bl[0]['t'] and not any(x['t'].startswith('AD MATUTINUM') for x in bl):
        bl = [dict(bl[0], t=bl[0]['t'].split('AD MATUTINUM')[0].strip()), dict(bl[0], t='AD MATUTINUM')] + bl[1:]
    iv = next((k for k, x in enumerate(bl) if re.match(r'^AD VESPERAS$', x['t'])), None)
    u = parts(bl[:iv] if iv is not None else bl)
    u['vesp'] = bl[iv:] if iv is not None else []
    return u, bl

def inv_rows(bl, ant, part):
    """Psalm 94 with the Invitatory as the book sets it out (the verses, the Invitatory whole or its second part after each, the
    rubrics)"""
    L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + ant]
    for b in bl:
        t = b['t'].strip()
        if re.match(r'^(Quo dicto|¶|Psalmus 94)', t): continue
        m = re.match(r'^(Deinde repetitur|Dicto salutári nostro, resumitur Invitatorium:|Poste?a? repetatur totum Invitatorium)\s*(.*)$', t)
        if m: L += ['<n>%s</n>' % m.group(1).replace('Poste repetatur', 'Postea repetatur'), '<r>Ant.</r> ' + m.group(2)]; continue
        if re.match(r'^V\.?\s', t): L.append(re.sub(r'^V\.?\s*', '', t)); continue
        if plainl(t) in (plainl(ant.replace('*', '')), plainl(part)): L.append('<r>Ant.</r> ' + t); continue
        L.append(t)
    return '\n'.join(L)

def sunday_noct():
    """the Sunday's Matins in the Psalter (pp. 4-9, pdf 80-85): three Nocturns of three psalms with the antiphons "Per Annum" and
    the versicle printed after the third"""
    M = SEC[('dom', 'mat')]
    idx = [k for k, b in enumerate(M) if re.match(r'^IN (I|II|III) NOCTURNO', b['t'])]
    li = next(k for k, b in enumerate(M) if b['t'].startswith('Canticum SS. Ambrosii'))
    out = []
    A._used.clear()
    for n in range(3):
        nb = M[idx[n]:(idx[n + 1] if n < 2 else li)]
        pss = A.section_psalms(nb, 'pa')
        ants = pa_ants(nb)
        if len(pss) != 3 or len(ants) != 3: raise SystemExit('Sunday Matins, Nocturn %d: %d psalms, %d antiphons' % (n + 1, len(pss), len(ants)))
        pss = [(k, a['l'][0], a['pg'][0], a.get('note')) for (k, _, _), a in zip(pss, ants)]
        ab = ants[2]['blk']
        vb = nb[nb.index(ab) + 1]
        if not vb['t'].startswith('V.'): raise SystemExit('Sunday Matins: no V. after the antiphon at pdf %d' % ab['pg'])
        out.append((pss, P([vb['t']], [vb['pg']])))
    return out

# the reader's slips in the Psalter's Sunday, read on the page images (17 Dec 2026)
PSLIP = [('Justus Dóminus, etjustítiam diléxit', 'Justus Dóminus, et justítiam diléxit', 85), ('decórem ñduit', 'decórem índuit', 87),
         ('Noctes surgéntes', 'Nocte surgéntes', 78)]
def pslip(t, pgs):
    fx = [(a, b_, pg) for a, b_, pg in PSLIP if a in t]
    for a, b_, pg in fx: t = t.replace(a, b_)
    return t, ('the reader\'s slip corrected on the page image (p. %s, 17 Dec 2026): ' % ', '.join(str(book(pg)) for _, _, pg in fx) + '; '.join('%s → %s' % (a, b_) for a, b_, _ in fx)) if fx else None

def pa_ants(bl):
    """the antiphon of each psalm of a section of the Psalter "Per Annum" (the one so labelled, else the one not of Advent, Lent,
    Passiontide or Paschaltide), with the block that continues it ("di-" | "céntes", pdf 88-91)"""
    heads = [i for i, b in enumerate(bl) if ps_heading(b['t'], b['cat'])]
    out = []
    for n, i in enumerate(heads):
        nx = heads[n + 1] if n + 1 < len(heads) else len(bl)
        cands = [k for k in range(i + 1, nx) if re.search(r'\bAnt\b', bl[k]['t'][:40])]
        pick = next((k for k in cands if re.match(r'^Per Annum', bl[k]['t'])), None)
        if pick is None: pick = next((k for k in cands if not re.search(r'Advent|Advunt|Quadrag|Passion|Paschal', bl[k]['t'][:40])), None)
        if pick is None: continue
        t = bl[pick]['t']; pg = [bl[pick]['pg']]
        k = pick + 1
        while re.search(r'\w-$', t) and k < len(bl) and bl[k]['t'][:1].islower(): t = t[:-1] + bl[k]['t']; pg.append(bl[k]['pg']); k += 1
        t, note = pslip(A.ant_text(t), pg)
        out.append(dict(P([t], pg, note=note), blk=bl[pick]))
    return out

def psalter_seg(sec, start, end):
    bl = A.blocks_between(SEC[sec], start, end)
    if not bl: raise SystemExit('Psalter %s: /%s/ not found' % (sec, start))
    return bl

def cap_of(bl):
    """Capitulum ref | text (one or more blocks up to R./Hymnus/V.)"""
    i = find(bl, r'^Capitulum\b')
    ref = re.sub(r'^Capitulum\s*', '', bl[i]['t'])
    rb = run_on(bl, i + 1)
    return P(['<r>%s</r>' % ref, re.sub(r'\s*R\. Deo grátias\..*$', '', join_blocks(rb))], [bl[i]['pg']] + [b['pg'] for b in rb])

def restanza(lines, starts):
    """a hymn the reader gives in runs of verses, set out by its stanzas (the layout only): one line each, beginning with the
    stanzas' first words"""
    t = ' '.join(lines)
    t = re.sub(r'\s+(DOMINICA|DOMINICIS)\b.*$', '', t)
    for w in starts[1:]:
        if w not in t: raise SystemExit('hymn: the stanza %r not found' % w)
        t = t.replace(' ' + w, '\n' + w, 1)
    if not t.startswith(starts[0]): raise SystemExit('hymn: begins %r' % t[:30])
    return t.split('\n')

HYST = {'Ecce jam noctis': ['Ecce jam noctis', 'Ut Deus noster', 'Præstet hoc nobis']}
def hymn_of_bl(bl):
    i = find(bl, r'^Hymnus$')
    out = []
    for b in bl[i + 1:]:
        if re.match(r'^(V\.|Ad |¶|Capitulum|[A-Z ,.]{12,}:?$)', b['t']): break
        out.append(b)
    hl, hp = A.lines_of(out)
    st = next((v for k_, v in HYST.items() if hl and hl[0].startswith(k_)), None)
    if st: hl = restanza(hl, st)
    return P(hl, [bl[i]['pg']] + hp)

def sunday_office(date, e, key):
    f = 'dom'
    u, ubl = sun_unit(key)
    sept = e['season'] in SEPT
    O = {'names': None, 'questions': []}
    # Matins
    mat = u['mat']
    if key == 'Epi2':
        bl = A.blocks_between(S.blocks(77, 78), r'^DOMINICIS AB OCTAVA EPIPHAN', r'^¶ Quandocumque ad Matutinum')
        it = re.sub(r'^.*?Invitatorium\s*', '', bl[0]['t'] + ' ' + bl[1]['t'] if bl[0]['t'].endswith('Invitatorium') else bl[0]['t']).strip()
        it = re.sub(r':\s*\*', ': *', it)
        O['inv_rows'] = (inv_rows(bl[2:], it, it.split('*')[-1].strip()), [b['pg'] for b in bl] + [467],
                         '"Invitatorium Veníte, exsultémus Dómino: * Jubilémus Deo salutári nostro. Quo dicto, sequitur V. j. Præoccupémus fáciem ejus, ut in Psalterio pag. 1" (p. 389, pdf 467); set out as on pp. 1-2 (pdf 77-78)')
    else:
        su, _ = sun_unit('7a')
        ib = A.first(su['mat'], r'^Invitatorium Præocc')
        bl = A.blocks_between(su['mat'], r'^Invitatorium Præocc', r'^Hymnus')
        it = re.sub(r'^Invitatorium\s*', '', ib['t'])
        cue = A.first(mat, r'^Invitatorium') if key != '7a' else None
        O['inv_rows'] = (inv_rows(bl[1:], it, it.split('*')[-1].strip()), [b['pg'] for b in bl] + ([cue['pg']] if cue else []),
                         ('"%s" (%s); ' % (cue['t'], cite([cue['pg']], False)) if cue else '') + 'the Invitatory and Psalm 94 as set out for Septuagesima, p. 431 (pdf 509-510)')
        if re.search(r'(^|\n)Venite exsultémus', O['inv_rows'][0]):
            # the book's misprint corrected (Lead, 16 Dec 2026, by RULES § 2): p. 431 (pdf 509, read on the page image at 300 dpi)
            # prints "Venite" without its accent after the drop capital V; p. 2 (pdf 78, read on the page image) prints "Veníte"
            ir, ip, inote = O['inv_rows']
            O['inv_rows'] = (re.sub(r'(^|\n)Venite exsultémus', r'\1Veníte exsultémus', ir), ip, inote + " (the book's misprint corrected: "
                             '"Venite exsultémus" -> "Veníte exsultémus": p. 431 (pdf 509) prints "Venite" without its accent, after the drop '
                             'capital V; the right form on p. 2 (pdf 78): "Veníte exsultémus Dómino: Jubilémus Deo salutári nostro")')
    hb = A.blocks_between(SEC[('dom', 'mat')], r'^DOMINICIS AB OCTAVA EPIPHANIÆ AD QUADRAGES', r'^DOMINICIS IN PASSIONE')
    hi = find(hb, r'^Noctes surg')
    he = next(k for k in range(hi, len(hb)) if re.search(r'Amen\.$', hb[k]['t']))
    hl, hp = A.lines_of(hb[hi:he + 1])
    hl, hn = pslip('\n'.join(hl), hp)
    hl = restanza(hl.split('\n'), ['Nocte surgéntes', 'Ut pio Regi', 'Præstet hoc nobis'])
    hc = A.first(ubl, r'Hymn\w* Nocte surg')
    O['hymn_mat'] = P(hl, hp + [hc['pg']], note='; '.join(x for x in ('"%s" (%s)' % (hc['t'], cite([hc['pg']], False)), hn) if x))
    noct = sunday_noct()
    pr = A.first(mat, r'^Psalmi, Ant\. et (VV|XXV)\. Nocturnorum') or A.first(ubl, r'^Psalmi in Matutinis dicendi')
    O['noct'] = noct; O['noct_note'] = 'the Sunday\'s psalms, antiphons and versicles "Per Annum", Psalter pp. 4-9 (pdf 80-85): "%s" (%s)' % (pr['t'][:120].rstrip('.') + ('...' if len(pr['t']) > 120 else ''), cite([pr['pg']], False))
    O['lessons'] = {}; O['resp'] = {}
    for n, nk in enumerate(('n1', 'n2', 'n3')):
        L = nlessons(u[nk], 3 * n + 1); R = nresps(u[nk], 3 * n + 1)
        for j in range(3):
            num = 3 * n + j + 1
            O['lessons'][num] = L[j]
            r = R.get(num)
            if r is None: raise SystemExit('%s: R. %d not found' % (date, num))
            if '*' not in r['l'][0]:          # a cue ("R. Benedícens ergo.", p. 444): the responsory printed at the Saturday's Vespers
                inc = plainl(re.sub(r'^R\.\s*[ijvx]+\.\s*', '', r['l'][0]))
                full = next((b for b in S.blocks(SUNU[key]['u'][0], SUNU[key]['u'][0]) if b['t'].startswith('R. ') and plainl(b['t'][3:]).startswith(inc)), None)
                if full is None: raise SystemExit('%s: the responsory %r not found' % (date, r['l'][0]))
                r = P([re.sub(r'^R\.\s*', 'R. %s. ' % ROMN[num], full['t'])], [full['pg']], note='"%s" (%s): the responsory printed at the Vespers of the Saturday, %s' % (r['l'][0], cite(r['pg'], False), cite([full['pg']], False)))
            O['resp'][num] = r
    if not e['teDeum']:
        nd = A.first(S.blocks(513, 513), r'^¶ Non dicatur Te Deum')
        O['ix_repeat'] = (nd['t'].lstrip('¶ '), [nd['pg']], '"%s" (p. 435, pdf 513)' % nd['t'].lstrip('¶ '))
    # Lauds
    al = piece_after(ubl, r'^Ante Laudes')
    if not re.search(r'\sR\. ', al['l'][0]):
        pb = A.first(S.blocks(86, 86), r'^Ante Laudes V\. Excélsus')
        al = P([pb['t']], [pb['pg']] + al['pg'], note='the versicle as printed in the Psalter, p. 8 (pdf 86): "DOMINICIS AB OCT. EPIPHAN. AD QUADRAGESIMAM"; the Proper (p. 394, pdf 472) prints it broken over the page')
    O['ante_laudes'] = al
    if not sept:
        M = SEC[('dom', 'mat')]; i = next(k for k, b in enumerate(M) if b['t'].startswith('DOMINICA AD LAUDES I'))
        A._used.clear()
        lp = A.section_psalms(M[i:], 'pa')
        la_ = pa_ants(M[i:])
        if len(la_) != 5: raise SystemExit('%s Lauds: %d antiphons' % (date, len(la_)))
        O['laud_items'] = [(k, a['l'][0], a['pg'], a.get('note')) for (k, _, _), a in zip(lp, la_)]
        O['laud_note'] = 'Lauds I of the Sunday with the antiphons "Per Annum", Psalter pp. 10-13 (pdf 86-91): "In Dominicis totius anni, præterquam a Septuagesima usque ad Dominicam Palmarum inclusive"'
    else:
        A._used.clear()
        keys = [k for k, _, _ in A.section_psalms(SEC[('dom', 'laud2')], 'pa')]
        ants = laud_ants(u['laud'])
        if len(ants) != 5 or len(keys) != 5: raise SystemExit('%s Lauds: %d antiphons, %d psalms' % (date, len(ants), len(keys)))
        rub = A.first(SEC[('dom', 'laud2')], r'^In Dominicis a Septuagesima')
        O['laud_items'] = [(k, a['l'][0], a['pg'], None) for k, a in zip(keys, ants)]
        O['laud_note'] = 'Lauds II of the Psalter, pp. 13-16 (pdf 91-94): "%s"; the antiphons of the Proper' % rub['t']
    L2 = SEC[('dom', 'laud2')]
    seg_l = A.blocks_between(L2, r'^DOMINICIS AB OCTAVA EPIPHANIÆ AD SEPTUAG', r'^DOMINICA I QUADRAGESIMÆ')
    O['laud_cap'] = cap_of(seg_l)
    O['laud_hymn'] = hymn_of_bl(seg_l)
    vrx = r'^V\. Dómine refúgium' if sept else r'^V\. Dóminus regnávit'
    vb = A.first(seg_l, vrx)
    O['laud_V'] = P([vb['t']], [vb['pg']])
    lc = A.first(u['laud'], r'^Capitulum')
    if lc: O['laud_cap'] = noted(O['laud_cap'], '"%s" (%s)' % (lc['t'], cite([lc['pg']], False)))
    O['bened'] = piece_after(u['laud'], r'^Ad Benedictus')
    O['oratio'] = piece_oratio(u['laud'])
    O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud')
    # Prime
    A._used.clear()
    pk = [k for k, _, _ in A.section_psalms(SEC[('dom', 'prim')], 'pa')]
    if not sept:
        b0 = A.first(SEC[('dom', 'prim')], r'^Per Annum et Tempore Paschali: Ant\. Allelúia\.')
        b1 = A.first(S.blocks(108, 108), r'^Per annum: Ant\. Allelúia, confitémini')
        O['prime_psalms'] = (pk[:3], A.ant_text(b1['t']), [b0['pg'], b1['pg']])
        O['prime_note'] = ('the antiphon whole before and after the psalms by the ruling of 16 Dec 2026 ("antiphons in full before and after"); the book '
                           'prints only its beginning before them, "Per Annum et Tempore Paschali: Ant. Allelúia." (p. 22, pdf 100), and the whole after '
                           'them, "Per annum: Ant. Allelúia, confitémini Dómino quóniam in sæculum misericórdia ejus, allelúia, allelúia." (p. 30, pdf 108): '
                           'see the question on this Hour')
        O['questions'].append(('Prima', 'Antiphona', 'Sunday Prime "per annum": the book prints the antiphon only begun before the psalms, "Per Annum et Tempore Paschali: Ant. Allelúia." (p. 22, pdf 100), and whole after them, "Per annum: Ant. Allelúia, confitémini Dómino quóniam in sæculum misericórdia ejus, allelúia, allelúia." (p. 30, pdf 108). The ruling of 16 Dec 2026 (antiphons in full before and after, "the 1924 book prints no intonation point") is applied: the antiphon is shown whole before and after. The only general rule in the 1924 book is § XIX.1 (p. [27]): "Item Antiphona integra dicitur ante et post Cantica Magnificat et Benedictus" (on Totum Duplex feasts), which implies that on other days the antiphon is only begun before; cf. Holy Saturday, p. 590 (pdf 668): "dicatur ante Psalmum tota sequens Antiphona", and p. 591 (pdf 669): "Ant. Véspere ... quæ tota dicitur ante et post canticum Magníficat". Show "Ant. Allelúia." before the psalms as printed?', 'Brev. S.O.P. 1924, pp. 22, 30 (pdf 100, 108); § XIX.1 (p. [27]); pp. 590-591 (pdf 668-669)'))
    else:
        pa = piece_after(u['prim'], r'^Ant\.')
        rb = A.first(SEC[('dom', 'prim')], r'^¶ A Septuagesima usque ad Dominicam Palmarum')
        O['prime_psalms'] = (pk[3:7], re.sub(r'\s*Psalmus .*$', '', ant_of(pa['l'][0])), pa['pg'])
        O['prime_note'] = '"%s" (p. 25, pdf 103)' % rb['t'].lstrip('¶ ')
    if pk[:3] != ['117:1#1', '118:1', '118:17'] or pk[3:7] != ['92:1#1', '99:2#1', '118:1#1', '118:17#1']: raise SystemExit('Sunday Prime: psalms %s' % pk)
    ev = A.first(u['laud'], r'^Evangelium$')
    if ev:
        i = u['laud'].index(ev); sj = u['laud'][i + 1]; tx = u['laud'][i + 2]
        O['pretiosa'] = P(['<r>%s</r>' % sj['t'], tx['t']], [ev['pg'], sj['pg'], tx['pg']])
    else: O['pretiosa'] = None
    # Terce, Sext, None
    O['hours'] = {}; O['hour_psalms'] = {}
    for hk in ('tert', 'sext', 'non'):
        A._used.clear()
        hp = A.section_psalms(SEC[('dom', hk)], 'pa')
        if not sept:
            Q = SEC[('dom', hk)]
            sg = A.blocks_between(Q, r'^(DOMINICIS )?AB OCTAVA EPIPHANIÆ AD SEPTUAG', r'^Capitulum (Rom|Coloss)')
            cap = cap_of(sg)
            ri = find(sg, r'^R\. ')
            merged = sg[ri + 1]['t'].startswith('V. ') and ' V. ' not in sg[ri]['t']
            rt = sg[ri]['t'] + (' ' + sg[ri + 1]['t'] if merged else '')
            rp = [sg[ri]['pg']] + ([sg[ri + 1]['pg']] if merged else [])
            vb = [b for k_, b in enumerate(sg) if b['t'].startswith('V. ') and k_ > ri + (1 if merged else 0)][0]
            O['hours'][hk] = {'cap': cap, 'rbr': P([rt], rp), 'V': P([vb['t']], [vb['pg']])}
            O['hour_psalms'][hk] = ([k for k, _, _ in hp], hp[-1][1], [hp[-1][2]])
        else:
            hb = u[hk]
            a = piece_after(hb, r'^Ant\.?\s')
            cap = cap_of(hb)
            rb = A.first(hb, r'^R\. ')
            nr = A.first(hb, r'^Non repetatur R\.')
            vv = [b for b in hb if b['t'].startswith('V. ')]
            rt = rb['t']; rp = [rb['pg']]
            if ' V. ' not in rt and vv: rt += ' ' + vv[0]['t']; rp.append(vv[0]['pg']); vv = vv[1:]
            h = {'cap': cap, 'rbr': P([rt], rp), 'V': P([vv[-1]['t']], [vv[-1]['pg']])}
            if nr: h['rub'] = nr['t']; h['rbr']['pg'].append(nr['pg'])
            elif hk == 'tert':
                n0 = A.first(S.blocks(514, 514), r'^Non repetatur R\.')
                h['rbr'] = noted(h['rbr'], '"%s" (p. 436, pdf 514)' % n0['t'][:90] + '...')
            O['hours'][hk] = h
            O['hour_psalms'][hk] = ([k for k, _, _ in hp], re.sub(r'^Ant\.?\s*', '', a['l'][0]), a['pg'])
    return O

def vo_sun(key):
    """the Sunday's Vespers from the chapter: Psalter p. 42 (Capitulum Dóminus dírigat, Hymnus Lucis Creátor, V. Dirigátur), the
    Magnificat antiphon and prayer of the Proper"""
    u, ubl = sun_unit(key)
    V = SEC[('dom', 'vesp')]
    sg = A.blocks_between(V, r'^AB OCTAVA EPIPHANIÆ AD QUADRAGESIMAM', r'^A DOMINICA I QUADRAGESIMÆ')
    vb = A.first(sg, r'^V\. Dirigátur')
    VO = {'cap': cap_of(sg), 'hymn': hymn_of_bl(sg), 'V': P([vb['t']], [vb['pg']]), 'magn': piece_after(u['vesp'], r'^Ad Magnificat'),
          'oratio': piece_oratio(u['laud']), 'names': None}
    rb = A.first(u['vesp'], r'^(Psalmi et Antiphonæ ut in Psalterio|Antiphonæ super Psalmos et Psalmi ut in Dominicis)')
    VO['ps_note'] = '"%s" (%s)' % (rb['t'].rstrip('.'), cite([rb['pg']], False))
    return VO

def vespers_sunday(day, e, VO, mems):
    H = 'Vespera'
    opening(day, H, e)
    A._used.clear()
    pss = [x for x in A.section_psalms(SEC[('dom', 'vesp')], 'pa') if not x[0].startswith('C:')]
    for n, (k, a, apg) in enumerate(pss):
        la, en, pg, r = A.psalm_rows(k, a, apg)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en), note=VO['ps_note'] if n == 0 else None)
    cap_add(day, H, VO['cap']); hymn_add(day, H, VO['hymn']); v_add(day, H, VO['V'])
    cant_add(day, H, 'M', VO['magn']); oratio_add(day, H, VO)
    for m in mems: memoria_add(day, H, m)
    A.conclusion(day, H)

def compline_sept(day, date):
    """from Septuagesima "omisso Allelúia" at the opening of Compline (p. 49, pdf 127): the shared compline() gives the Allelúia
    in every season; here the book's own Septuagesima line replaces it (from the Saturday before Septuagesima: "Nec deinceps
    dicatur Allelúia usque ad Sabbatum sanctum", p. 431, pdf 509)"""
    rows = day.h['Completorium']
    for r in rows:
        la = day.b[r[0]]
        if la.endswith('Amen. Allelúia.') and 'Convérte nos' in la:
            sb = A.first(SEC[('dom', 'comp')], r'A Septuagesima vero ad Cenam Domini')
            t = re.sub(r'^\W*1?\s*', '', sb['t'])
            m = re.match(r'^(A Septuagesima vero ad Cenam Domini, omisso Allelúia, dicitur)\s*(Laus tibi Dómine, Rex ætérnæ glóriæ\.)$', t)
            if not m: raise SystemExit('Compline: the Septuagesima line not read: %r' % t)
            nla = la[:-len('Allelúia.')].rstrip() + '\n<n>%s</n>\n%s' % m.groups()
            del day.b[r[0]]; k = day.k.pop(r[0], '')
            li = A.hid(day.date + 'Completorium' + nla); day.b[li] = nla
            day.k[li] = k + '; "%s %s" (p. 49, pdf 127, read on the page image)' % m.groups() + ('' if day.e['season'] in SEPT else '; "Nec deinceps dicatur Allelúia usque ad Sabbatum sanctum" (p. 431, pdf 509), after the Vespers of the Saturday before Septuagesima')
            en = day.b[r[1]]; del day.b[r[1]]
            nen = A.english(nla)[0]
            ei = A.hid(day.date + 'Completorium' + 'en' + nen); day.b[ei] = nen
            r[0], r[1] = li, ei
            return
    raise SystemExit('%s: the opening of Compline not found' % date)

# ------------------------------------------------------------------ a feria of three lessons after Septuagesima (26 Jan 2027)
def fer_seg(key, start, end):
    bl = A.blocks_between(SEC[key], start, end)
    if not bl: raise SystemExit('Psalter %s: /%s/ not found' % (key, start))
    return bl

def feria_sept(date, e, ash=None):
    """the Office of a feria after Septuagesima (§ XII.7, p. [23]; the Psalter's feria; Lauds of the second place, p. 438, pdf 516:
    "In hac et sequentibus Feriis usque ad Sabbatum post Dominicam in Passione inclusive, Psalmi ad Laudes ... dicuntur de 2 loco")"""
    f = wd(date); day = A.Day(date, e)
    if ash:          # Ash Wednesday (pp. 455-459, pdf 533-537): its own lessons, chapters, versicles and prayers; psalms and antiphons of the feria "per annum"
        import season24 as SZ
        T = ash; col, col_v = SZ.orationes(T); cut = lambda a_, b_: T[find(T, a_):find(T, b_, find(T, a_))]
        TL = cut(r'^AD LAUDES$', r'^AD PRIMAM$'); anote = 'the prayer printed with the feria (p. 457, pdf 535)'
    else: su, sbl = sun_unit('7a'); col = piece_oratio(su['laud']); anote = 'the prayer of the Sunday (p. 436, pdf 514)'
    rub2 = A.first(S.blocks(516, 516), r'^In hac et sequentibus Feriis')
    # Matins
    H = 'Matutinum'
    opening(day, H, e, matins=True)
    M = SEC[(f, 'mat')]
    inv = A.first(M, r'^Invitatorium'); ir = A.first(M, r'^¶ Prædictum Invitatorium')
    invitatory(day, P([inv['t']], [inv['pg']], note='"%s" (%s)' % (ir['t'].lstrip('¶ '), cite([ir['pg']], False))), None)
    hb = A.blocks_between(SEC[('f2', 'mat')], r'^AB OCTAVA EPIPHANIÆ AD QUADRAGESIMAM', r'^A DOMINICA I QUADRAGESIMÆ')
    hy = hb[2] if hb[1]['t'] == 'Hymnus' else None
    if hy is None or not hy['t'].startswith('Nocte surgéntes'): raise SystemExit('%s: the hymn of Matins not found' % date)
    hl = restanza([re.sub(r'\s*A DOMINICA I QUADRAGESIMÆ.*$', '', hy['t'])], ['Nocte surgéntes', 'Ut pio Regi', 'Præstet hoc nobis'])
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), [hb[0]['pg'], hy['pg']], note='"Expleto Psalmo, dicitur Hymnus pro Tempore" (p. 56, pdf 134): "%s" (%s)' % (hb[0]['t'].rstrip(':'), cite([hb[0]['pg']], False)))
    A._used.clear()
    noct = feria_noct(f, 2 if f == 'f4' else 1)        # "Feria IV etiam tres ultimi ad Matutinum, dicuntur de 2 loco, ac inde etiam sumuntur Antiphonæ, et V." (p. 438, pdf 516)
    rule = A.first(SEC[('f2', 'mat')], r'^In Officio autem trium Lectionum')
    n = 0
    for nn, (pss, V) in enumerate(noct):
        for k, a, apg in pss:
            la, en, pg, r = A.psalm_rows(k, a, apg)
            add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=('<h>Psalms</h>\n' if n == 0 else '') + en,
                note=('§ XII.7 (p. [23]): "Psalmi ad Matutinum ... sine interruptione dicuntur cum suis novem Antiphonis, extra Tempus Paschale, usque ad tertium Versum inclusive, omissis Versibus primo et secundo"' if n == 0 else None))
            n += 1
        if nn == 2: v_add(day, H, noted(V, '"%s" (%s)' % (rule['t'][:120] + '...', cite([rule['pg']], False))))
    if n != 9: raise SystemExit('%s: %d psalms at Matins' % (date, n))
    A.pater_ante_lectionem(day, H)
    if ash: L = SZ.feria_lessons(T); R_ = nresps(T, 1); R = [R_[n_] for n_ in (1, 2, 3)]
    else: L, R = tempora_I(date, f)
    b6, seven, b89 = bened9()
    nn = {'f2': 0, 'f5': 0, 'f3': 1, 'f6': 1, 'f4': 2, 'sab': 2}[f]
    hom = any(re.match(r'^(<r>(Homil|Léctio sancti Evang)|In illo témpore)', l) for l in L[0]['l'])
    br = A.first(S.blocks(468, 468), r'^¶ Hæc Benedictio et octo sequentes')
    for j in range(3):
        if hom or nn == 2: bt, bp = (seven[hom] if j == 0 else b89[j - 1])
        else: bt, bp = b6[3 * nn + j]
        add(day, H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if j else '') + '%s\n<r>℟.</r> Amen.' % bt, [bp, br['pg']] + ([468] if j else []),
            note='p. 390 (pdf 468): "Quando autem dicuntur tantum tres Lectiones tunc etiam dicendæ sunt tantum tres Benedictiones juxta ordinem Nocturnorum. Tres namque primæ dicentur Feria ij et Feria v, tres secundæ Feria iij ..."' + ('; "Jube domne benedícere omnibus semper præmittitur Benedictionibus" (p. 390)' if j else ''))
        lines, tnote = lesson_text(L[j])
        add(day, H, '<h>Lectio %s</h>\n' % ROMN[j + 1] + '\n'.join(lines), L[j]['pg'], note='; '.join(x for x in (L[j].get('note'), tnote) if x) or None)
        add(day, H, '<h>Responsorium %s</h>\n' % ROMN[j + 1] + '\n'.join(A.resp_lines(R[j]['l'][0])), R[j]['pg'], note=R[j].get('note'))
    # Lauds
    H = 'Laudes'
    va = fer_seg((f, 'vante'), r'^AB OCTAVA EPIPHANIÆ AD QUADRAGESIMAM', r'^IN QUADRAGESIMA')
    vb = A.first(va, r'^Ante Laudes')
    if ash: vb = A.first(T, r'^Ante Laudes'); va = [vb]
    add(day, H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vlines(re.sub(r'^Ante Laudes\.?\s*', '', vb['t']))), [va[0]['pg'], vb['pg']])
    opening(day, H, e)
    A._used.clear()
    lp = A.section_psalms(SEC[(f, 'laud2')], 'pa')
    ants = pa_ants(SEC[(f, 'laud2')])
    if len(lp) != 5 or len(ants) != 5: raise SystemExit('%s Lauds: %d psalms %d antiphons' % (date, len(lp), len(ants)))
    for n, ((k, _, _), a) in enumerate(zip(lp, ants)):
        la, en, pg, r = A.psalm_rows(k, a['l'][0], None)
        add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg + a['pg'] + ([rub2['pg']] if n == 0 else []), en=('<h>Psalms</h>\n' if n == 0 else '') + en,
            note='; '.join(x for x in (('Lauds of the second place: "%s" (p. 438, pdf 516)' % rub2['t'][:150].rstrip()) if n == 0 else None, a.get('note')) if x) or None)
    L2 = fer_seg(('f2', 'laud2'), r'^AB OCTAVA EPIPHANIÆ AD SEPTUAG', r'^A DOMINICA I QUADRAG')
    sp = A.first(L2, r'^Omnia ut post Octavam Epiphaniæ')
    ahn = 'printed with the feria (p. 457, pdf 535)'
    lr = A.first(SEC[(f, 'laud2')], r'^Capitulum, Hymnus, Versiculus et Antiphona ad Benedictus')
    nt_ = '"%s" (%s); "A SEPTUAG. AD CINERES: %s" (%s)' % (lr['t'], cite([lr['pg']], False), sp['t'], cite([sp['pg']], False))
    if ash: nt_ = ahn
    cap_add(day, H, noted(cap_of(TL) if ash else cap_of(L2), nt_))
    hy = A.first(L2, r'^Ecce jam noctis')
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(restanza([hy['t']], HYST['Ecce jam noctis'])), [hy['pg']], note=nt_)
    v_add(day, H, P([A.first(L2, r'^V\. In matutínis')['t']], [L2[0]['pg']], note=nt_))
    bn = A.first(S.blocks(515, 515), r'^Ad Benedictus Ant\. Hi novíssimi'); ph = A.first(S.blocks(515, 515), r'^PER HEBDOMADAM')
    if ash: cant_add(day, H, 'B', piece_after(TL, r'^Ad Benedictus'))
    else: cant_add(day, H, 'B', P([bn['t']], [bn['pg']], note='"PER HEBDOMADAM QUANDO DE TEMPORE AGITUR" (p. 437, pdf 515)'))
    pr = A.blocks_between(SEC[('f2', 'laud2')], r'^MODUS DICENDI PRECES IN LAUDIBUS', r'^AB OCTAVA PASCH')
    pl_, pp = A.lines_of(pr[1:])
    day.preces_major(e)
    if e['preces']['laudes'] or not ash: add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if not l.startswith('Kyrie') else l for l in pl_), pp, note='Preces by the engine (§ XLII, pp. [47]-[48])')
    oratio_add(day, H, {'oratio': noted(col, anote)})
    if ash: add(day, H, '<n>Ab hac die et deinceps usque ad Cenam Domini exclusive, Orationes in singulis Feriis ad Laudes positæ dicantur ad Tertiam, Sextam et Nonam, cum de Tempore agitur; ad Vesperas autem dicantur propriæ per singulas Ferias notatæ.</n>', [535], eye=True)
    for m in mem_list(e['laudes']['memoriae'], date, 'laud'): memoria_add(day, H, m)
    A.conclusion(day, H)
    # Prime
    H = 'Prima'
    opening(day, H, e)
    Pq = SEC[(f, 'prim')]
    hy = A.blocks_between(Pq, r'^(AD PRIMAM )?Hymnus$', r'^Psalm|^P\w*lmus')
    hl, hp = A.lines_of(hy[1:])
    add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    A._used.clear()
    pss = [k for k, _, _ in A.section_psalms(Pq, 'pa')]
    an = A.first(Pq, r'^Per Annum\W*\s*Ant')
    a = A.ant_text(an['t'])
    note4 = A.first(Pq, r'Quando ad Laudes dictus fuerit Psalmus 50')
    m = re.search(r'subjungitur Psalmus (\d+)', note4['t'])
    fourth = ps_keys(int(m.group(1)))
    if len(pss) != 3 or len(fourth) != 1: raise SystemExit('%s Prime: psalms %s + %s' % (date, pss, fourth))
    for n, k in enumerate(pss + list(fourth)):
        la, en, pg, r = A.psalm_rows(k)
        if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % a + la, '<h>Psalms</h>\n' + A.english('<r>Ant.</r> ' + a)[0] + '\n' + en
        if n == 3: la = '<n>%s</n>\n' % note4['t'].lstrip('¶ ') + la; en = '<n>%s</n>\n' % A.EN_PREP + en; pg = pg + [note4['pg']]
        if n == 3: la += '\n<r>Ant.</r> ' + a; en += '\n' + A.english('<r>Ant.</r> ' + a)[0]
        add(day, H, la, pg + [an['pg']], en=en)
    D = SEC[('dom', 'prim')]
    cap = A.first(D, r'^Capitulum Zach'); capt = D[D.index(cap) + 1]
    cap_add(day, H, P(['<r>%s</r>' % re.sub(r'^Capitulum\s*', '', cap['t']), re.sub(r'\s*R\. Deo grátias\.$', '', capt['t'])], [cap['pg'], capt['pg']]))
    rr = A.first(D, r'^R\. Jesu Christe Fili Dei vivi')
    add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(rr['t'])), [rr['pg']])
    vx = A.first(D, r'^V\. Exsúrge')
    add(day, H, '\n'.join(A.vr(vx['t'])), [vx['pg']])
    pr = A.blocks_between(D, r'^MODUS DICENDI PRECES AD PRIMAM', r'^¶ Si dictum fuerit')
    pl_, pp = A.lines_of(pr[1:])
    if ash and not e['preces']['prima']: confiteor_prime(day, H)
    else: add(day, H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Dicto|Deinde)', l) else l for l in pl_), pp)
    if e['preces']['prima'] or not ash: day.question(H, 'Preces', 'Prime: the Preces (p. 31, pdf 109) say "Deinde Confíteor et Misereátur, ut supra": the site shows that line as printed, not the Confiteor written out again.', 'Brev. S.O.P. 1924, p. 31 (pdf 109)', status='settled', ruling='Ruling 16 Dec 2026: the Prime preces "Deinde Confíteor et Misereátur, ut supra" shown as printed')
    ob = A.blocks_between(D, r'^¶ Si vero dictum fuerit Capitulum Pacem', r'^Dóminus vobíscum')
    ol, op = A.lines_of(ob[2:])
    add(day, H, '<h>Oratio</h>\nOrémus.\n' + ' '.join(ol), op + [ob[0]['pg']])
    A.conclusion(day, H, terminandi=False)
    if ash: gi = next(n_ for n_, l in enumerate(L[0]['l']) if l.startswith('<r>Homil')); pretiosa(day, {'pretiosa': P(L[0]['l'][:gi], L[0]['pg'][:1], note='"Evangelium Cum jejunátis, ut in Nocturno" (p. 457, pdf 535)')}, e)
    else: A.pretiosa(day, H, A.lectio_regula)                     # SHARED: Pretiosa with the Rule of the feria (p. 400, pdf 478-479)
    # Terce, Sext, None
    HS = {'tert': (('f2', 'tert'), 0), 'sext': (('f2', 'sext'), 0), 'non': (('f2', 'sext'), 1)}
    for H, hk in HOURS:
        opening(day, H, e)
        hb = A.blocks_between(SEC[('dom', hk)], r'^(AD \w+ )?Hymnus$', r'(^|\s)Amen\.?$', incl_end=True)
        hl, hp = A.lines_of(hb[1:])
        hl[0] = re.sub(r'^R ector\b', 'Rector', hl[0])
        if hl[-1] == 'Amen': hl[-1] = 'Amen.'
        add(day, H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
        A._used.clear()
        hp_ = A.section_psalms(SEC[(f, hk)], 'pa')
        an = A.first(SEC[(f, hk)], r'^Per Annum\W*\s*Ant')
        group_psalms(day, H, [k for k, _, _ in hp_], A.ant_text(an['t']), an['pg'])
        key, nth = HS[hk]
        Q = SEC[key] + (SEC.get(('f2', 'non'), []) if key == ('f2', 'sext') else [])          # proper24, when imported, splits None off in SEC itself
        idx = [k for k, b in enumerate(Q) if re.match(r'^AB OCTAVA EPIPHANIÆ AD CINERES', b['t'])]
        seg_ = Q[idx[nth]:]
        seg_ = seg_[:next(k for k in range(1, len(seg_)) if re.match(r'^A FERIA II POST|^A DOMINICA|^AB |^IN ', seg_[k]['t']))]
        if ash:
            hd_ = {'tert': r'^AD TERTIAM$', 'sext': r'^AD SEXTAM$', 'non': r'^AD NONAM$'}; en_ = {'tert': r'^AD SEXTAM$', 'sext': r'^AD NONAM$', 'non': r'^¶ Ab hac die usque'}
            seg_ = cut(hd_[hk], en_[hk])
        if ash and hk == 'tert': cap_add(day, H, noted(cap_of(TL), '"Capitulum Convertímini, ut in Laudibus" (p. 458, pdf 536)'))
        else: cap_add(day, H, cap_of(seg_))
        ri = find(seg_, r'^R\. ')
        rt = re.sub(r'\sV\s', ' V. ', seg_[ri]['t'])
        if rt.startswith('R. Benedícam Dóminum In omni témpore'): rt = rt.replace('Dóminum In', 'Dóminum * In', 1)      # p. 458 (pdf 536): the asterisk read as nothing
        rp = [seg_[ri]['pg']]      # "V Semper" (p. 80, pdf 158): the sign printed without its stop
        if ' V. ' not in rt and seg_[ri + 1]['t'].startswith('V. '): rt += ' ' + seg_[ri + 1]['t']; rp.append(seg_[ri + 1]['pg']); ri += 1
        add(day, H, '<h>Responsorium breve</h>\n' + '\n'.join(A.resp_lines(rt)), rp)
        vb = next(b for b in seg_[ri + 1:] if b['t'].startswith('V. '))
        add(day, H, '\n'.join(A.vr(vb['t'])), [vb['pg']])
        kb = A.first(seg_, r'^Kyrie')
        if e['preces']['nona' if hk == 'non' else 'horae']:
            pk = re.sub(r'\s*Dóminus vobíscum\. Orémus\. Oratio Dominicæ\.?$', '', kb['t']); pn_ = None
            if ash and re.match(r'^Kyrie eléison, et reliqua ut in Laudibus\.$', pk): pn_ = '"%s" (%s): as at Lauds, p. 457 (pdf 535)' % (pk, cite([kb['pg']], False)); pk = 'Kyrie eléison. Christe eléison. Kyrie eléison. Pater noster. Et ne nos.'
            add(day, H, '<h>Preces</h>\n' + pk, [kb['pg']], note=pn_)
            if ash and hk == 'non': add(day, H, '<n>Ab hac die usque ad Feriam iv ante Cenam Domini inclusive, quando fit Officium de Feria, non omittantur Preces (sc. Kyrie eléison. Christe eléison. Kyrie eléison. Pater noster.) ad Nonam, etiam in Sabbato et in Vigilia festi novem Lectionum.</n>', [536], eye=True)
        oratio_add(day, H, {'oratio': noted(col, '"Orationes in singulis Feriis ad Laudes positæ dicantur ad Tertiam, Sextam et Nonam" (p. 457, pdf 535)' if ash else 'the prayer of the Sunday, "Oratio Dominicæ" (%s)' % cite([kb['pg']], False))})
        A.conclusion(day, H)
        if ash and hk == 'non':
            x = run_on(T, find(T, r'^Hodie, finita Nona, Fratres in choro'), stop=r'^(Hac die et deinceps|AD VESPERAS)')
            add(day, H, '<n>%s</n>' % join_blocks(x), [b['pg'] for b in x], note='the seven penitential psalms after None, said in choir (p. 458, pdf 536); the psalms p. 164*')
    if ash and e['vesperae']['of'] == 'next':          # "Si Vesperæ de Feria non fuerint, fiet de ea Memoria per Ant. Thesaurizáte" (p. 459, pdf 537)
        VESP = vesp_of(date, e)
        if VESP[0] == 'big': vespers_big(day, e, VESP[1], VESP[2])
        else: vespers(day, e, f, *VESP)
        k = next((n for n, r in enumerate(day.h['Vespera']) if day.b[r[0]].startswith('<h>Memoria Feriæ')), None)
        if k is None: raise SystemExit('%s Vespers: no Memoria of Ash Wednesday' % date)
        add(day, 'Vespera', '<n>Si Vesperæ de Feria non fuerint, fiet de ea Memoria per Ant. Thesaurizáte, ℣. Dirigátur, et Orationem Inclinántes se, ut supra.</n>', [537], eye=True); day.h['Vespera'].insert(k, day.h['Vespera'].pop())
        compline24(day, e, 'dom' if e['completorium']['psalms'] == 'dom' else f)
        return finish(day, date, e, {'questions': []})
    if ash:
        TV = T[find(T, r'^AD VESPERAS$'):]; vn = 'p. 459 (pdf 537): "Psalmi Feriales cum suis Antiphonis ut in Psalterio, Capitulum Convertímini, ut supra; Hymnus Lucis Creátor, pag 87"'
        sg = fer_seg(('f2', 'vesp'), r'^AB OCTAVA EPIPHANIÆ AD SEPTUAGESIMAM ET AB OCTAVA TRINITATIS AD ADVENTUM', r'^A SEPTUAG')
        hy_ = hymn_of_bl(sg)
        VO = {'cap': noted(cap_of(TL), vn), 'hymn': noted(hy_, vn), 'V': piece_after(TV, r'^V\. Dirigátur'), 'magn': piece_after(TV, r'^Ad Magnificat'),
              'oratio': noted(col_v, '"ad Vesperas autem dicantur propriæ per singulas Ferias notatæ" (p. 457, pdf 535)'), 'names': None}
        if e['preces']['vesperae']: raise SystemExit('%s: Ash Wednesday without the Memoria of a Duplex: the Preces at Vespers not set up' % date)
        vespers(day, e, f, vesp_feria_psalms(f), VO, mem_list(e['vesperae']['memoriae'], date, 'vesp'))
        compline24(day, e, f)
        return finish(day, date, e, {'questions': []})
    VESP = vesp_of(date, e)
    vespers(day, e, f, *VESP)
    A.compline(day, SEC, e, f)
    compline_sept(day, date)
    return day

# ------------------------------------------------------------------ S. Margaret of Hungary (19 Jan), from the Breviary of 1962
# Joseph's ruling (17 Dec 2026): a feast added after 1924 takes its texts from the 1962 Dominican Breviary (pars prior, pp. 868-873,
# pdf 478-480, "Die 18 ianuarii S. Margaritæ ab Hungaria Virginis O. P. III classis"), every piece read on the page images (17 Dec
# 2026) and given in the 1962 spelling; the rubrics, psalms and Hours by 1924; what 1962 does not print (a 1960 shortening: one
# Nocturn of three lessons, no I Vespers) by the 1924 Common the page names ("Psalmi de Communi unius Virginis"): Commune unius
# Virginis non Martyris (pp. 112*-115*), "Omnia fiant ut in Communi unius Virginis et Martyris, pag. 99* et sequentibus, præter hic
# posita" (p. 112*)
def c62(pp, pdf):
    return 'Brev. O.P. 1962, pars prior, %s (pdf %s) — feast added after 1924, text from the 1962 Breviary (Joseph\'s ruling); read on the page image (17 Dec 2026)' % (pp, pdf)
def P62(lines, pp, pdf):
    return P(lines if isinstance(lines, list) else [lines], [], note=c62(pp, pdf), eye=True)
M62HYMN_MAT = ['Hac margaríta Pánnonis Ornáta tellus géstiat, Patrísque Guzman ádsonet Lætánter ordo pláusibus.',
               'Periclitánte pátria, Sacris Deo recéssibus Piaculáris hóstia Dicánda, voto expóscitur.',
               'Recépta claustris, ócculit Ortum decúsque régium, Et corpus insons hórridis Flagris faméque mácerat.',
               'Amóre Christi férvida, Inhǽret ipsi iúgiter, Eiúsque membris ímpigra Servíre tendit lánguidis.',
               'Laus et perénnis glória Deo Patri cum Fílio, Sancto simul Paráclito, In sempitérna sǽcula. Amen.']
M62HYMN_LAUD = ['Votis revíncta, mýstice Christi cruci confígitur, Præítque cunctis frátribus Exémplar et soróribus.',
                'Iesum secúta páuperem, Fastum perhórret sǽculi, Abiécta quæque quǽritat Cibo, cubíli, tégmine.',
                'Sponso iugáta vírginum, Ter régium connúbium Detréctat, acris lílium Sepíre spinis cándidum.',
                'Regnáre nata, prætulit Cunctis subésse ignóbilis; Christo, iubénte prǽside, Festína gaudet óbsequi.',
                'Laus et perénnis glória Deo Patri cum Fílio, Sancto simul Paráclito, In sempitérna sǽcula. Amen.']
M62HYMN_VESP = ['Deo canámus débitum Præcónium, qui vírginem Ditávit hanc humíllimam Donis supérnis áffatim.',
                'Quam sæpe, Manna cǽlicum Dum corde hiánte súscipit Iesúmque amóre déperit, Abrépta lánguet sénsibus!',
                'Leváre curas sédula, Mæstas sodáles érigit Scrutáta cordis ábdita, Morbísque diris éximit.',
                'Mors ipsa nimbo glóriæ Suffúndit ora vírginis, Virtútis, afflat, índice, Suavíssimâ fragrántiâ.',
                'O Margaríta, pátriæ Adésse perge cǽlitus, Tuísque da cliéntulis Portum salútis tángere.',
                'Laus et perénnis glória Deo Patri cum Fílio, Sancto simul Paráclito, In sempitérna sǽcula. Amen.']
M62ANT = ['Ab infántia sua Margaríta Deo laudem parávit, oratiónibus et pæniténtiis inténta.',
          'Desiderabília super aurum et obrýzum multum fuérunt Margarítæ præcépta Dómini, quia in eius dilectióne manébat.',
          'Hæc est virgo sápiens, quæ iugi oratióne fáciem Dei sui quærébat.',
          'Tota decóra fília regis, ideóque Rex regum eam concupívit.',
          'Torrénte deliciárum suárum lætificávit Altíssimus ánimam diléctæ sponsæ suæ.',
          'Gáudio et dulcédine cor Margarítæ affluébat, quando Panem angelórum suscipiébat.',
          'Cum esset dives, facta est egéna, ut Christum Iesum lucrifáceret.',
          'Ter Margaríta núptias regáles recusávit, Sponsus autem vírginum insolúbili connúbio eam sibi iunxit.',
          'Quæ ipsa regnáre atque imperáre pótuit, propter Deum aliórum voluntáti sese súbdidit.']
M62LAUD = ['Vestiméntis salútis Christus hódie sponsam suam índuit, quæ hic in terra non véstibus, sed móribus placére stúduit.',
           'Margaríta nunc cum Christo in glória appáret, cuius vita erat cum ipso abscóndita in Deo.',
           'Cum iis qui sequúntur Agnum quocúmque íerit, sine fine Margaríta nunc canit novum cánticum.',
           'Spíritus et ánimæ iustórum, benedícite Dómino, qui húmilem corde sibi desponsávit in ætérnum.',
           'Lauda in choro vírginum Dóminum Deum tuum, qui suam adimplévit misericórdiam in te, o beáta Margaríta.']
M62 = {
  'inv': P62('Invitatorium Regem Vírginum Dóminum, * Veníte, adorémus.', 'p. 868', 478),
  'hymn_mat': P62(M62HYMN_MAT, 'p. 868', 478),
  'ants': [P62(a, 'p. 868', 478) for a in M62ANT],
  'L': [P62(['<r>De Epístola prima beáti Pauli Apóstoli ad Corínthios</r>', '<r>Cap. 7</r>', 'De virgínibus præcéptum Dómini non hábeo: consílium autem do, tamquam misericórdiam consecútus a Dómino, ut sim fidélis. Exístimo ergo hoc bonum esse propter instántem necessitátem, quóniam bonum est hómini sic esse. Alligátus es uxóri? noli quǽrere solutiónem. Solútus es ab uxóre? noli quǽrere uxórem. Si autem accéperis uxórem, non peccásti. Et si núpserit virgo, non peccávit: tribulatiónem tamen carnis habébunt huiúsmodi.'], 'pp. 868-869', '478'),
        P62('Ego autem vobis parco. Hoc ítaque dico, fratres: Tempus breve est: réliquum est, ut et qui habent uxóres, tamquam non habéntes sint: et qui flent, tamquam non flentes: et qui gaudent, tamquam non gaudéntes: et qui emunt, tamquam non possidéntes: et qui utúntur hoc mundo, tamquam non utántur: prǽterit enim figúra huius mundi. Volo autem vos sine sollicitúdine esse. Qui sine uxóre est, sollícitus est quæ Dómini sunt, quómodo pláceat Deo. Qui autem cum uxóre est, sollícitus est quæ sunt mundi, quómodo pláceat uxóri, et divísus est. Et múlier innúpta, et virgo cógitat quæ Dómini sunt, ut sit sancta córpore et spíritu. Quæ autem nupta est, cógitat quæ sunt mundi, quómodo pláceat viro.', 'p. 869', '478'),
        P62('Margaríta, Belæ quarti Hungáriæ regis fília, quarto círciter ætátis anno a paréntibus pro pátria liberánda, uti fertur, in monastério moniálium órdinis Prædicatórum Deo obláta, duodecénnis in mánibus venerábilis magístri Humbérti de Románis vota solémnia nuncupávit. Cum soli Regi regum Christo placére vellet, regálibus núptiis invícta constántia recusátis, ab archiepíscopo Strigoniénsi sacrum velámen accípere festinávit. A prima ætáte mirábilis fuit pæniténtiæ. Vílibus semper amícta véstibus, ínfimis munéribus inhiábat. Ægrótis soróribus, quarum morbis ínfici céteræ aliquándo timébant, flagrantíssima inserviébat caritáte et abiectiónis desidério. Régiæ dignitátis prorsus oblíta, præpósitæ ad nutum obédiens et in paupertátis cultu sevéra erat. Oratióni assídue dédita, divínæ dilectiónis favóribus sæpe cumulári proméruit. Anno Dómini millésimo ducentésimo septuagésimo, ætátis vicésimo octávo, in festo sanctæ Priscæ, diadémati Christi inserénda in cælum migrávit. Eam Pius duodécimus sanctárum Vírginum catálogo adscrípsit.', 'pp. 869-870', '478-479')],
  'R': [P62('R. i. Unum peto a Dómino, hoc requíro: ut hábitem in domo Dómini cunctis diébus vitæ meæ, * Ut fruar suavitáte Dómini et aspíciam templum eius. V. Deus dócuit me a iuventúte mea et abscóndit me in tentório suo. — Ut fruar.', 'p. 869', '478'),
        P62('R. ii. Exístimo ómnia detriméntum esse propter eminéntem sciéntiam Iesu Christi Dómini mei, * Propter quem ómnia detriméntum feci, ut eum lucrifáciam. V. Regna mundi et omnem ornátum sǽculi contémpsi propter amórem Dómini mei Iesu Christi. — Propter quem.', 'p. 869', '478'),
        P62('R. iii. Beáta Margaríta indúta est víscera misericórdiæ, benignitátem et humilitátem, * Omnibus ómnia facta est, Nec videbátur fília regis. V. Caritáte et humilitáte nulli sorórum secúnda apparébat. — Omnibus ómnia. — Glória. — Nec videbátur.', 'p. 870', '479')],
  'ante_laudes': P62('Ante Laudes V. Ora pro nobis, beáta Margaríta. R. Ut digni efficiámur promissiónibus Christi.', 'p. 870', '479'),
  'laud_ants': [P62(a, 'p. 870', '479') for a in M62LAUD],
  'laud_cap': P62(['<r>Apoc. 19</r>', 'Venérunt núptiæ Agni, et uxor eius præparávit se. Et datum est illi ut coopériat se býssino splendénti et cándido; býssinum enim iustificatiónes sunt sanctórum.'], 'p. 870', '479'),
  'laud_hymn': P62(M62HYMN_LAUD, 'pp. 870-871', '479'),
  'laud_V': P62('V. Adducéntur regi vírgines post eam. R. Próximæ eius afferéntur tibi.', 'p. 871', '479'),
  'bened': P62('Ad Benedictus Ant. O Christi sponsa sanctíssima, quam diadéma vírginum ornávit, divína sanitátum grátia honestávit, intuéndi córdium secréta cæléste donum decorávit et divíni amóris incéndium consummávit.', 'p. 871', '479'),
  'oratio': P62('Deus, virginitátis amátor et custos, cuius múnere fámula tua Margaríta virginitátis decórem mérito bonórum óperum sociávit; concéde, quǽsumus, ut mentis integritátem spíritu salutáris pæniténtiæ restauráre possímus. Per.', 'p. 871', '479'),
  'gospel': P62(['<r>Secúndum Matthǽum</r>', '<r>Cap. 13</r>', 'In illo témpore: Dixit Iesus discípulis suis parábolam hanc: Símile est regnum cælórum thesáuro abscóndito in agro; quem qui invénit homo, abscóndit, et præ gáudio illíus vadit, et vendit univérsa quæ habet, et emit agrum illum. Tu autem.'], 'p. 871', '479'),
  'hours': {'tert': {'cap': None, 'rbr': P62('R. Diffúsa est grátia * In lábiis tuis. Diffúsa est. V. Proptérea benedíxit te Deus in ætérnum. In lábiis tuis. Glória. Diffúsa est.', 'p. 871', '479'),
                     'V': P62('V. Spécie tua et pulchritúdine tua. R. Inténde, próspere procéde, et regna.', 'p. 872', '480')},
            'sext': {'cap': P62(['<r>Osee 2</r>', 'Sponsábo te mihi in sempitérnum, et sponsábo te mihi in fide: et scies quia ego Dóminus.'], 'p. 872', '480'),
                     'rbr': P62('R. Spécie tua * Et pulchritúdine tua. Spécie tua. V. Inténde, próspere procéde, et regna. Et pulchritúdine tua. Glória. Spécie tua.', 'p. 872', '480'),
                     'V': P62('V. Adiuvábit eam Deus vultu suo. R. Deus in médio eius, non commovébitur.', 'p. 872', '480')},
            'non': {'cap': P62(['<r>Prov. 31</r>', 'Fallax grátia et vana est pulchritúdo: múlier timens Dóminum ipsa laudábitur.'], 'p. 872', '480'),
                    'rbr': P62('R. Adiuvábit eam Deus * Vultu suo. Adiuvábit. V. Deus in médio eius, non commovébitur. Vultu suo. Glória. Adiuvábit.', 'p. 872', '480'),
                    'V': P62('V. Adducéntur regi vírgines post eam. R. Próximæ eius afferéntur tibi.', 'p. 872', '480')}},
  'v2': {'ant': P62('Vestiméntis salútis Christus hódie sponsam suam índuit, quæ hic in terra non véstibus, sed móribus placére stúduit.', 'p. 872', '480'),
         'cap': P62(['<r>Apoc. 19</r>', 'Venérunt núptiæ Agni, et uxor eius præparávit se. Et datum est illi ut coopériat se býssino splendénti et cándido: býssinum enim iustificatiónes sunt sanctórum.'], 'p. 872', '480'),
         'hymn': P62(M62HYMN_VESP, 'pp. 872-873', '480'),
         'V': P62('V. Ora pro nobis, beáta Margaríta. R. Ut digni efficiámur promissiónibus Christi.', 'p. 873', '480'),
         'magn': P62('Ad Magnificat Ant. O beáta Margaríta, quæ hic in terra ómnibus afflíctis caritátis solátium impendísti, nobis e cælo succúrre míseris et vitam óbtine cum súperis.', 'p. 873', '480')},
}
M62NAMES = dict(nom='Margaríta', gen='Margarítæ', dat='Margarítæ', acc='Margarítam', voc='Margaríta')
M62KEYS.add('S0118')
M62Q = ('S. Margaret of Hungary (Totum Duplex II classis in 1954), from the Breviary of 1962 (pars prior, pp. 868-873, pdf 478-480), which '
        'gives her a III classis Office of one Nocturn (Joseph\'s ruling: her texts from 1962; rubrics, psalms and Hours of 1924; the rest '
        'by the 1924 Common the 1962 page names, "Psalmi de Communi unius Virginis": Commune unius Virginis non Martyris, pp. 112*-115*, '
        '"Omnia fiant ut in Communi unius Virginis et Martyris ... præter hic posita"). Done: Matins: 1962 Invitatory and hymn; the nine 1962 '
        'antiphons (1-3, 4-6, 7-9) over the nine psalms of the Common (pp. 100*-107*: 8, 18, 23; 44, 45, 86; 95, 96, 97); the versicles of the '
        'Common for the three Nocturns (1962 prints only one, "Adiuvábit eam Deus", which is the Common\'s III Nocturn versicle); I Nocturn: '
        'the 1962 lessons i-iii (1 Cor 7, the 1962 lesson ii being the Common\'s lessons ij and iij joined; iii her life) with the 1962 R. i-iii; '
        'II and III Nocturns: the Common\'s lessons iv-ix (Sermo S. Augustini; Homily of S. Gregory on Matt 25) and R. iv-ix. Lauds, Hours and '
        'II Vespers: the 1962 antiphons, chapters, hymns, versicles, R. br. (with the double Allelúia by § XX.1) and Benedictus/Magnificat '
        'antiphons; the 1962 Gospel (Matt 13) at Pretiosa; the II Vespers psalms of the Common (p. 111*: 109, 112, 121, 126, 147). I Vespers (18 Jan '
        'evening; 1962 has none): the five psalms of § XIX.1 and the Common\'s antiphon, chapter, R., hymn (the Virgin non-Martyr\'s "Vírginis '
        'Proles", p. 112*), V. and Magnificat antiphon, with the 1962 prayer. Confirm, or say where else the 1962 lesson iii (her life) and R. iii should stand.')

def vnm_hymn():
    """the hymn of the Common of a Virgin non Martyr, "IN UTRISQUE VESPERIS ET AD MATUTINUM" (p. 112*, pdf 2012)"""
    u = CM('VNM')['u']
    hy = piece_hymn(u['head'])
    if hy is None or hy.get('cue') or not hy['l'][0].startswith('Vírginis Proles'): raise SystemExit('the hymn of the Common of a Virgin non Martyr not found')
    return noted(hy, '"IN UTRISQUE VESPERIS ET AD MATUTINUM" (p. 112*, pdf 2012)')

def m62_office(date, e):
    cm = CM('VNM'); C = cm['C']; fn = 'Commune unius Virginis non Martyris (p. 112*: "Omnia fiant ut in Communi unius Virginis et Martyris, pag. 99* et sequentibus, præter hic posita"); Commune unius Virginis Martyris'
    O = {'names': M62NAMES, 'questions': [('Matutinum', 'S. Margarita (1962)', M62Q, 'Brev. O.P. 1962, pars prior, pp. 868-873 (pdf 478-480); Brev. S.O.P. 1924, pp. 99*-115*')]}
    O['oratio'] = M62['oratio']; O['inv'] = M62['inv']; O['hymn_mat'] = M62['hymn_mat']
    O['noct'] = []; O['lessons'] = {}; O['resp'] = {}
    for n in range(3):
        cps, cV = cm['mat'][n]
        pss = []
        for j, (keys, cant, cpg) in enumerate(cps):
            a = M62['ants'][3 * n + j]
            pss.append(({'keys': keys, 'pg': [cpg], 'note': 'the psalm as the %s prints it (p. %s), said from the Psalter\'s text; the antiphon: %s' % (FAMLABEL['VM'], book(cpg), a['note'])}, a['l'][0], [], None))
        O['noct'].append((pss, noted(cV, fn)))
        for j in range(3):
            num = 3 * n + j + 1
            if n == 0: O['lessons'][num] = M62['L'][j]; O['resp'][num] = M62['R'][j]
            else: O['lessons'][num] = noted(C['L'][num], fn); O['resp'][num] = noted(C['R'][num], fn)
    O['ante_laudes'] = M62['ante_laudes']
    lk, lrub = sunday_laud_keys()
    O['laud_items'] = [(k, a['l'][0], [], a['note']) for k, a in zip(lk, M62['laud_ants'])]
    O['laud_note'] = 'the Psalter\'s Sunday Lauds, I place, p. 13 (pdf 91): "in Totis Duplicibus I vel II classis"'
    for k in ('laud_cap', 'laud_hymn', 'laud_V', 'bened'): O[k] = M62[k]
    hours = {}
    for hk in ('tert', 'sext', 'non'):
        h = dict(M62['hours'][hk])
        if h['cap'] is None: h['cap'] = noted(M62['laud_cap'], '"Capitulum ut in Laudibus" (1962, p. 871)')
        if e['season'] not in SEPT: h['rbr'] = ber_piece(h['rbr'], '§ XX.1 (p. [27]): "Responsoria Horarum semper dicuntur cum duplici Alleluia, præterquam a Septuagesima usque ad Pascha"; set out as p. 267 (pdf 345) prints such responsories')
        hours[hk] = h
    O['hours'] = hours
    O['prime_allel'] = e['season'] not in SEPT
    O['pretiosa'] = dict(M62['gospel'])
    a1 = O['laud_items']
    O['prime_psalms'] = (FESTAL_PRIME, a1[0][1], []); O['prime_note'] = FEST + '; the antiphon: ' + c62('p. 870', '479')
    sk = {hk: sunday_hour_keys(hk) for hk in ('tert', 'sext', 'non')}
    O['hour_psalms'] = {'tert': (sk['tert'], a1[1][1], []), 'sext': (sk['sext'], a1[2][1], []), 'non': (sk['non'], a1[4][1], [])}
    O['hour_note'] = FEST + '; "Ad Horas antiphona et psalmi de feria" (1962, p. 871) is the 1960 rubric, not followed'
    O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud')
    O['questions'].append(('Matutinum', 'N.', QNAME % ', '.join('%s %s' % (c, M62NAMES[c]) for c in ('nom', 'gen', 'dat', 'acc', 'voc')), 'Brev. O.P. 1962, p. 868', {'status': 'settled', 'ruling': RUL_N}))
    return O

def vo_m62(which):
    cm = CM('VNM'); C = cm['C']; fn = 'Commune unius Virginis non Martyris (p. 112*: "Omnia fiant ut in Communi unius Virginis et Martyris ... præter hic posita"); Commune unius Virginis Martyris'
    if which == 'v1':
        VO = {'ant': noted(C['v1_ant'], fn), 'cap': noted(C['v1_cap'], fn), 'resp': noted(C['v1_resp'], fn), 'hymn': vnm_hymn(), 'V': noted(C['v1_V'], fn), 'magn': noted(C['v1_magn'], fn)}
        keys = [k for k, _, _ in A.section_psalms(SEC[('dom', 'vesp1td')], 'pa') if not k.startswith('C:')]
        VO['psalms'] = ([(k,) for k in keys], VO['ant'], '§ XIX.1 (p. [26]-[27]): "ad primas Vesperas dicuntur hi Psalmi: Laudate pueri; Laudate Dominum omnes; Lauda anima mea; Laudate Dominum quoniam; Lauda Jerusalem ... Una sola Antiphona dicitur super Psalmos"; the 1962 Breviary gives the feast no I Vespers: the antiphon, chapter, R., hymn, V. and Magnificat antiphon of the 1924 Common')
    else:
        v2 = M62['v2']
        VO = {'ant': v2['ant'], 'cap': v2['cap'], 'hymn': v2['hymn'], 'V': v2['V'], 'magn': v2['magn']}
        VO['psalms'] = ([k for k, _, _ in cm['v2']], v2['ant'], '"Psalmi de Communi unius Virginis" (1962, p. 872): the psalms of the %s, AD II VESPERAS (p. %s), said from the Psalter\'s text' % (FAMLABEL['VM'], book(cm['v2'][0][2])))
    VO['oratio'] = M62['oratio']; VO['names'] = M62NAMES
    return VO



# ======================================================================== the whole year: feasts set up from the labelled Proper of
# the Saints (h2d, 16 Dec 2026). A feast that the January tables (F, BIG) do not hold is set up from its label (labels_breviarium_1924:
# the pdf pages of its entry) and its printed text: the unit, the Common its rubrics name, the Common whose Homily its III Nocturn
# reads, the Saint's name in the five cases from the forms the book prints, and whether it has antiphons of its own. Anything that
# cannot be read so stops the day with the reason and the page ("not handled"); nothing is guessed.
LBLDIR = os.path.join(os.environ.get('LABELS') or '/home/claude/labels', 'labels_breviarium_1924')
_LIX = {}
# feasts whose entry is found by its pages (the movable feasts; the Dedication, printed with the Commons): first and last pdf page, first and last heading, title, rank
ENTRYOK = {'S0620b': '06-20', 'S1116b': '11-15', 'S0917': '09-17', 'S1031': '10-31'}          # B. Hosanna of Mantua ("B. OSANNÆ", p. 1344), B. Lucy of Narni ("B. LUCIÆ NARNIENSIS", 15 Nov., p. 1787), the Stigmata of S. Francis: headings whose words differ from the engine's title, each the one entry of that Saint
PAGEUNIT = {
    'S0102b': (410, 413, r'^B\. STEPHANÆ DE QUINZANIS|^Die 2 Januarii B\. STEPHANÆ', r'^Die 3 Januarii', 'B. STEPHANÆ DE QUINZANIS VIRGINIS', 'Semiduplex'),          # in the Proper of the Time, p. 332
    'S0103b': (413, 418, r'^Die 3 Januarii', r'^Die 4 Januarii', 'B. ZEDISLAVÆ BERKIANÆ MATRONÆ', 'Semiduplex'),
    'Nat2': (400, 409, r'^SS\. NOMINIS JESU$', r'^Die 2 Januarii', 'IN FESTO SS. NOMINIS JESU', 'Totum Duplex II classis'),          # p. 322
    'S1231': (386, 388, r'^S\. SILVESTRI', r'^IN CIRCUMCISIONE DOMINI', 'S. SILVESTRI PAPÆ ET CONFESSORIS', 'Duplex'),          # in the Proper of the Time, after the Nativity
    'S1007': (1721, 1729, r'^Dominica I Octobris IN FESTO SS\. ROSARII', r'^PER OCTAVAM SS\. ROSARII', 'IN FESTO SS. ROSARII B. M. V.', 'Totum Duplex I classis cum Octava solemni'),
    'Dedicatio': (1913, 1925, r'^IN ANNIVERSARIO DEDICATIONIS ECCLESIÆ', r'^PER OCTAVAM', 'IN ANNIVERSARIO DEDICATIONIS ECCLESIÆ', 'Totum Duplex I classis'),
    'Pent1': (782, 793, r'^IN FESTO SS\. TRINITATIS', r'^PER OCT\. SS\. TRINITATIS', 'IN FESTO SS. TRINITATIS', 'Totum duplex I classis cum Octava solemni'),
    'Tr0204': (1000, 1001, r'^IN TRANSLATIONE S\. CATHARINÆ', r'^Feria sexta post Dom\. in Passione', 'IN TRANSLATIONE S. CATHARINÆ SENENSIS VIRGINIS ORDINIS PRÆDICATORUM', 'Totum Duplex'),          # "Omnia ut in Festo Sacrorum Stigmatum ejus extra Tempus Paschale die 1 Aprilis notatum est, præter Lectiones sequentes" (pdf 1000, among the movable feasts)
    'Tr0524': (1382, 1383, r'^IN II NOCTURNO', r'^Die 25 Maii', 'IN TRANSLATIONE S. P. N. DOMINICI', 'Totum Duplex'),          # "POST TRINITATEM omnia ut in Festo præcipuo, die 4 Augusti, præter sequentia" (p. 1304, pdf 1382)
    'ChristusRex': (2131, 2145, r'^IN FESTO$', r'^Die 13 Novembris', 'IN FESTO D. N. JESU CHRISTI REGIS', 'Totum Duplex I classis'),          # in the supplement bound at the end (pdf 2131)
    'Patr3': (2145, 2146, r'^S\. THOMÆ AQUINATIS IN SCHOLAS', r'^Imprimatur', 'PATROCINII S. THOMÆ AQUINATIS', ''),          # the III Nocturn of 13 November, in the supplement
    'CCdom': (813, 818, r'^DOMINICA', r'^FERIA SECUNDA', 'DOMINICA INFRA OCTAVAM CORPORIS CHRISTI', ''),
    'CCoct': (821, 825, r'^IN OCTAVA CORPORIS CHRISTI', r'^POST OCT', 'IN OCTAVA CORPORIS CHRISTI', ''),
    'CorpusChristi': (796, 810, r'^IN FESTO SS\. CORPORIS CHRISTI', r'^PER OCTAVAM CORPORIS CHRISTI', 'IN FESTO SS. CORPORIS CHRISTI', 'Totum Duplex I classis cum Octava solemnissima privilegiata'),
}
PAGEUNIT.update({k: (0, 0, None, None, x['title'], x['rank']) for k, x in S.T62.items()})          # the 1962 texts (fix/t1962.json)
def lix():
    if not _LIX and os.path.isdir(LBLDIR):
        for fn in sorted(os.listdir(LBLDIR)):
            if re.match(r'^\d\d-\d\d.*\.json$', fn):
                _LIX[fn[:-5]] = json.load(open(os.path.join(LBLDIR, fn), encoding='utf-8'))
        for k, (a, b, s_, e_, t_, r_) in PAGEUNIT.items(): _LIX[k] = {'pages': [a, b], 'blocks': [['title', 0, t_], ['rank', 0, r_]]}
    return _LIX

class NotHandled(Exception): pass
QNAME_AUTO = ('"N." of the Commons is given as the Saint\'s name in the case the sentence asks. Printed in the entry: %s; the other '
              'cases formed from these by ordinary Latin grammar, with the accent the book prints (Lead\'s ruling of 17 Dec 2026): %s. Confirm.')
def nh(why): raise NotHandled(why)

ABBR = [(r'\bEpisc\.', 'Episcopi'), (r'\bEp\.', 'Episcopi'), (r'\bConf\.', 'Confessoris'), (r'\bMart\.', 'Martyris'), (r'\bVirg\.', 'Virginis'),
        (r'\bEccl\.', 'Ecclesiæ'), (r'\bDoct\.', 'Doctoris'), (r'\bAbb\.', 'Abbatis'), (r'\bVid\.', 'Viduæ'), (r'\bAp\.', 'Apostoli'), (r'\bApost\.', 'Apostoli'),
        (r'\bEvang\.', 'Evangelistæ'), (r'\bMM\.', 'Martyrum'), (r'\s*\bO\. ?P\.$', '')]
def full_title(t):
    for a, b in ABBR: t = re.sub(a, b, t)
    return t.strip()

def _words(s): return set(w[:6] for w in re.sub(r'[^a-z ]', ' ', src24.plain(s).replace('matth', 'math')).split() if len(w) > 3) - {      # the book prints "MATHIÆ" and "MATTHIÆ"
    'virg', 'mart', 'conf', 'eccl', 'doct', 'episc', 'abbati', 'virgin', 'martyr', 'confes', 'episco', 'eccles', 'doctor'}
QUAL = {'papae', 'pontif', 'martyr', 'confes', 'virgin', 'episco', 'abbati', 'doctor', 'eccles', 'viduae', 'regis', 'impera', 'presby', 'diacon'}
def label_of(key, title):
    """the label of the feast the engine calls key/title: among the labels of the key's date (key S0205 -> 02-05*), the one whose
    heading shares most words with the title; none when no word is shared or two labels tie"""
    if key in PAGEUNIT: return key
    if key in ENTRYOK: return ENTRYOK[key]
    md = key[1:3] + '-' + key[3:5]
    sc = []
    for n, d in lix().items():
        if not n.startswith(md): continue
        head = ' '.join(b[2] for b in d['blocks'][:4] if b[0] in ('title', 'heading', 'rank'))
        sc.append((len(_words(full_title(title)) & _words(head)), n))
    sc.sort(reverse=True)
    if not sc or sc[0][0] == 0 or (len(sc) > 1 and sc[1][0] == sc[0][0]):
        # the feast printed under another day than the engine's key (B. Jordanus Saxo, key S0214, printed "Die 15 Februarii"): the one
        # entry of the whole Proper whose heading has every word of the title
        w = _words(full_title(title)) - QUAL
        hit = [n for n, d in lix().items() if re.match(r'^\d\d-\d\d', n) and w and w <= _words(' '.join(b[2] for b in d['blocks'][:4] if b[0] in ('title', 'heading', 'rank')))]
        return hit[0] if len(hit) == 1 else None
    return sc[0][1]

def same_saint(title, head, key, lab):
    """the entry is this feast's own: every word of the title is in the heading; or the entry stands on the key's own day and has the
    Saint's name, where the engine's title only adds his place or Order ("B. Alvari Cordubensis", "B. Christophori a Mediolano")"""
    if lab in PAGEUNIT or ENTRYOK.get(key) == lab: return True
    t = full_title(title or '')
    if _words(t) - QUAL <= _words(head): return True
    if lab[:5] != key[1:3] + '-' + key[3:5]: return False
    m = re.match(r'^(?:S|B|SS|BB)\.\s+(\w+)(?:\s+(Fundatorum))?', t)
    if not m: return False
    return bool(_words(m.group(1)) and _words(m.group(1)) <= _words(head))

COMPP = [('MP', 42, 52), ('MNP', 53, 57), ('CP', 75, 87), ('DOC', 88, 90), ('CNP', 91, 96), ('ABB', 97, 98), ('VM', 99, 111), ('VNM', 112, 115)]
COMRX = [('DOC', r'unius doctoris'), ('CNP', r'confessoris non pon'), ('CP', r'confessoris pontificis'), ('ABB', r'unius abbatis'),
         ('MNP', r'unius martyris non pon'), ('MP', r'unius martyris pontificis'), ('VNM', r'unius virginis non martyris'),
         ('VM', r'unius virginis (et )?martyris'), ('NVM', r'nec virginis'), ('PM', r'plurimorum mart'),
         ('PASCH', r'tempor\w* pas'), ('AP', r'communi (apostol|evangelist|unius evangelist)'), ('BVM', r'festis b\. ?m')]
COMPP.append(('AP', 28, 41))
def com_refs(t):
    """the Commons an entry's rubrics name, each with its family key (None: not recognised); "de Communi unius Virginis, pag.
    108*" and the like, which do not say which Common of Virgins (Confessors, Martyrs), by the page they give (COMPP)"""
    t = re.sub(r'\s+', ' ', t.replace('-\n', '').replace('- ', ''))
    out = []
    t = re.sub(r'\bde Comm\. ', 'de Communi ', t); t = t.replace('uni 1s Virg', 'unius Virg').replace('plurimornm', 'plurimorum').replace('Communi Virginis', 'Communi unius Virginis').replace('Communi Confessoris', 'Communi unius Confessoris').replace('Communi Conf.', 'Communi unius Confessoris').replace('pag. 33* pro Festis trium', 'pag. 53* pro Festis trium')
    # S. Petri Chrysologi, S. Damasi, S. Luciæ (pp. 973, 994, 995: "Communi Conf. Pont., pag. 78*", "Communi Doct., pag. 90*", "Communi Virg. et Mart. pag. 99*")
    t = re.sub(r'\bConfessoris Pont\.,?(?= )', 'Confessoris Pontificis,', t); t = re.sub(r'\bCommuni Doct\.,?(?= )', 'Communi unius Doctoris,', t); t = re.sub(r'\bCommuni (unius )?Virg\. et Mart\.?(?= pag)', 'Communi unius Virginis et Martyris,', t)
    t = re.sub(r'(Communi unius [A-Z][a-z]+) (pag?\.)', r'\1, \2', t)           # "de Communi unius Confessoris pag. 91*" (pdf 1213-1220): no comma printed or read
    for m in re.finditer(r'Communi ([^,.;]{3,60})[,.;]?\s*(?:pag?\.\s*(\d+)\s*\*)?', t):
        s_ = 'Communi ' + m.group(1); p_ = src24.plain(s_)
        k = next((k for k, rx in COMRX if re.search(rx, p_)), None)
        if k is None and m.group(2) and re.search(r'(virg|conf|mart)\w*\s*$', p_):
            n = int(m.group(2)); w = re.search(r'(virg|conf|mart)\w*\s*$', p_).group(1)
            k = next((f for f, a, b in COMPP if a <= n <= b and {'virg': ('VM', 'VNM'), 'conf': ('CP', 'DOC', 'CNP', 'ABB'), 'mart': ('MP', 'MNP')}[w].count(f)), None)
        out.append((k, s_ + (', pag. %s*' % m.group(2) if m.group(2) else '')))
    return out

def is_bvm(t):
    """a feast of Our Lady, or one whose title or rubrics name her ("Purificatio B. Mariæ V.", "S. Annæ Matris B. Mariæ V.", "Omnia
    ut in Festis B. M. V. pag. 1*"): the Commons of the Saints do not serve it (h2d)"""
    p = re.sub(r'(ser\w*\.?|sponsi|matris|patris) b\. ?(m|mariae)\.? ?v\w*\.?', '', src24.plain(t))          # the Servites ("ORD. SERVORUM B. M. V.") are no feast of hers
    if re.search(r'BARTHOL|MANCIN|MAGDAL|Barthol|Mancin|Magdal', t): return False
    return bool(re.search(r'(?<![a-z])(b\.|beatae|beatissimae) ?(m\.|mariae)|in festis b\. ?m|virginis mariae|deiparae', p))      # for the title only

def head3(lab):
    """the title of an entry: its first three blocks, without its prayer ("apostólica virtúte", S. Vincent de Paul, is no Apostle)"""
    bl = lix()[lab]['blocks'][:3]
    n = next((i for i, b in enumerate(bl) if 'oratio' in b[0]), len(bl))
    return ' '.join(b[2] for b in (bl[:n] or bl))

def fam_of_title(t):
    """the Common a Saint's quality names (the title's own words, as whole words: "MARTINI" is no "Martyris"); None when the title
    does not say"""
    p = re.sub(r'(sponsi|matris|patris) (b\.|beatae) (m\.|mariae) ?v\w*\.?', '', src24.plain(t))          # S. Joseph "SPONSI B. MARIÆ VIRGINIS" is a Confessor
    Q = lambda rx: re.search(r'(?<![a-z])(' + rx + r')(?![a-z])', p)
    if re.search(r'reliquiae? in ecclesiis|reliquiarum quae in ecclesiis', p): return 'PM'          # "Quæ hic posita non sunt fiant ut in Communi plurimorum Martyrum" (p. 1729, pdf 1805)
    mart = Q(r'mart\.|martyr\w*|mm\.'); virg = Q(r'virg\.|virgin\w*'); conf = Q(r'conf\.|confess\w*'); ep = Q(r'ep\.|episc\.|episcop\w*|papae|pontif\w*')
    if Q(r'evang\w*'): return 'EV'
    if Q(r'apost\w*|ap\.'): return 'AP'
    if Q(r'doct\.|doctor\w*'): return 'DOC'
    if Q(r'ss\.|bb\.') and mart: return 'PM'
    if virg and mart: return 'VM'
    if virg: return 'VNM'
    if mart: return 'MP' if ep else 'MNP'
    if Q(r'abb\.|abbat\w*'): return 'ABB'
    if conf: return 'CP' if ep else 'CNP'
    if Q(r'matron\w*|vid\w*'): return 'NVM'
    return None

def _ys(pg):
    """(top, left, right) of each block that page() keeps, in page()'s order, and whether it is set across both columns (the raw
    readings beyond pdf 1035)"""
    if pg <= 1035 or pg in DUP or not os.path.exists(os.path.join(RAW2, 'p%04d.json' % pg)): return [None] * len(page(pg))
    raw = [b for b in _rawblocks(pg) if not (b.get('category') in ('Page-header', 'Picture', 'Page-footer', 'Table') or not b.get('text', '').strip())]
    if len(raw) != len(page(pg)): raise SystemExit('pdf %d: block count' % pg)
    xs = [b['bbox'][0] for b in raw if b.get('category') == 'Text']
    lo, hi = (min(xs), max(xs)) if xs else (0, 0)
    return [(b['bbox'][1], lo + 60 < b['bbox'][0] < hi and b['bbox'][2] > hi + 30) for b in raw]

ALTRX = r'^In (Translatione et Commemoratione|Patrocinio)\b'
def _alts(bl, alt):
    """the entries of S. Dominic (p. 1470, 1475, pdf 1546, 1551) and S. Thomas (p. 1138, 1143, pdf 1214, 1219) print, after a piece, another for "In Translatione
    et Commemoratione" / "In Patrocinio": the Feast keeps the first (alt False), the other feasts take the second"""
    out = []; k = 0
    while k < len(bl):
        if not re.match(ALTRX, bl[k]['t']): out.append(bl[k]); k += 1; continue
        j = k + 1; e_ = j + len(run_on(bl, j, STOP))
        if alt:
            while out and not re.match(r'^(Ad Magn|Super Psalmos|(1|I)\. )', out[-1]['t']): out.pop()
            if out: out.pop()
            out += bl[j:e_]
        k = e_
    return out

def _cues_apart(bl):
    """the cues of three pieces printed in one sentence taken apart: "Super Psalmos Ant. Tota pulchra es, Capitulum Dóminus possédit me, et Hymnus Ave maris stella, ut in V. Vesperis Festi, pag. 982" (p. 991, pdf 1065; "V." a
    misprint for "j", whose page is named)"""
    out = []
    for b in bl:
        mo = re.match(r'^((?:Totum Duplex|Duplex|Semiduplex|Simplex) Oratio)\s+(Deus, qui nos beáti Jacóbi.*)$', b['t'], re.S)          # 5 June (pdf 1403): the rank, the heading and the prayer read as one line
        if mo: out += [dict(b, t=mo.group(1), cat='Section-header'), dict(b, t=mo.group(2))]; continue
        if b['t'].startswith('Reliqua: '): continue          # "Capitulum, Hymnus et V. de Comm. Virg. et Mart." (S. Luciæ, pp. 995-997): what the Common gives in any case
        m = re.match(r'^(Super Psalmos Ant\. [^,.]+), (Capitulum [^,.]+), et (Hymnus [^,.]+), ut in (V|j)\. Vesperis Festi, (pag\. \d+)\.?$', re.sub(r'\s+', ' ', b['t']))
        out += [dict(b, t='%s, ut in j Vesperis Festi, %s.' % (x, m.group(5))) for x in m.groups()[:3]] if m else [b]
    return out
def unit_blocks(lab, alt=False): return _alts(_cues_apart(_rnum_lower(_unit_blocks(lab))), alt)
def _rnum_lower(bl):
    """the machine reading's capital numerals of a responsory ("R. IV.", "R. Vj.", 21 Nov., pdf 1875) as the book prints them, "R. iv.":
    otherwise the lesson before it runs on into the responsory and its blessing"""
    return [dict(b, t=re.sub(r'^R\. ?([IVXivxj]+)\.(?=\s)', lambda m: 'R. ' + m.group(1).lower() + '.', b['t'])) if re.match(r'^R\. ?[IVX][IVXj]*\.\s', b['t']) else b for b in bl]

ALTFEAST = {'S0430@02-04': ('04-01', 'Tr0204'), 'S0524': ('08-04', 'Tr0524'), 'S1109': ('Dedicatio', '11-09'), 'S1118': ('Dedicatio', '11-18'), 'S0925': ('08-04', '09-25'), 'S0307@11-13': ('03-07', '11-13', 'Patr3')}          # the feast "ut in Festo præcipuo ... pro Commemoratione / pro Patrocinio" (p. 1627, pdf 1703; p. 1784, pdf 1860)
def merge_unit(main, own, *more):
    """the principal feast's entry with its second choices, and in it the lessons (with their responsories) that the other feast prints"""
    M = unit_blocks(main, True); O = unit_blocks(own) + [x for w in more for x in unit_blocks(w)]; NR = r'^IN (I|II|III) NOCTURNO'
    LR = r'^(\(|De |Ex |Incipit|Sermo|Homil|Léctio|Lectio|Benedictio)'
    for k, b in enumerate(O):
        m = re.match(NR, b['t'])
        if not m: continue
        e_ = next((j for j in range(k + 1, len(O)) if re.match(r'^(IN I|AD )', O[j]['t'])), len(O))
        i = next(j for j, x in enumerate(M) if x['t'].startswith('IN %s NOCTURNO' % m.group(1))); f_ = next(j for j in range(i + 1, len(M)) if re.match(r'^(IN I|AD )', M[j]['t']))
        l0 = next(j for j in range(i + 1, f_) if re.match(LR, M[j]['t']))
        if sum(1 for x in O[k + 1:e_] if x['t'].startswith('Ant. ')) == 3: l0 = i + 1          # antiphons of its own too (13 Nov., III Nocturn)
        M = M[:l0] + [x for x in O[k + 1:e_] if not re.match(r'^Antiphonæ, Psalmi et V\. ex ', x['t'])] + M[f_:]
    i = next(j for j, x in enumerate(M) if x['t'].startswith('AD I VESPERAS'))
    j = next((j for j, x in enumerate(O) if re.match(r'^(Omnia|IN I|AD )', x['t'])), len(O))
    return O[:j] + M[i:]

def _norm_rex(bl):
    """the Office of Christ the King (supplement of 1925-1926, pdf 2131-2145): it prints the responsories of Matins without a number and the versicle and its
    response on two lines; given the book's usual form"""
    out = []; n = 0; noct = False
    for b in bl:
        t = re.sub(r'^I (?=deo et nos)', 'I', re.sub(r'^I ectio', 'Lectio', b['t'].replace('Capitulum Fraters: Gr', 'Capitulum Fratres: Gr'))); t = re.sub(r'^([VR]) (?=[A-ZÁÉ])', r'\1. ', t)
        if re.match(r'^(IN I|AD )', t): noct = t.startswith('IN I')
        t = t.replace('omnes reges terræ, Allelúia, allelúia. Adorábunt. V.', 'omnes reges terræ, * Allelúia, allelúia. Adorábunt. V.')          # the star left out by the book (pdf 2144, seen)
        if noct and t.startswith('Fecit nos regnum et sacerdótes Deo et Patri suo: *'): t = 'R. ' + t          # the sign left out by the reader (pdf 2139)
        if noct and re.match(r'^Lectio ', t): n += 1
        if t.startswith('R. ') and out and out[-1]['t'].startswith(('V. ', 'Ante Laudes V. ')) and ' R. ' not in out[-1]['t'] and len(t) < 130: out[-1] = dict(out[-1], t=out[-1]['t'] + ' ' + t); continue
        if noct and n and t.startswith('R. ') and len(t) > 60 and not t.startswith('R. ' + ROMN[n] + '.'): t = 'R. %s. %s' % (ROMN[n], t[3:])
        out.append(dict(b, t=t))
    return out
def _unit_blocks(lab):
    """the raw blocks of a feast's entry: from its first heading ("Die 5 Februarii" or its title) on the label's pages to the next
    date heading. The reading order puts a heading set across both columns between the columns above it (pdf 1139: "Die 2
    Februarii" before the right column's end of S. Ignatius): on the first and last page the blocks are taken by their place
    below / above the heading"""
    if lab in S.T62: return [{'pg': float(S.T62[lab]['key']), 'cat': c, 't': t, 'x': 0, 'eye': None} for c, t in S.T62[lab]['blocks']]
    if lab == 'Patr3':          # pdf 2146: the heading "Lectio ix", at the head of the right column, read before the left column
        z = seg(*PAGEUNIT[lab][:4]); T_ = lambda rx: next(k for k, x in enumerate(z) if re.match(rx, x['t']))
        v, h, d, np, r9, r8 = T_(r'^Vos estis lux mundi'), T_(r'^Lectio ix$'), T_(r'^doctrínæ\. Tria autem'), T_(r'^Non potest cívitas abscóndi'), T_(r'^R\. ix\.'), T_(r'^R\. viij\.')
        if [h, d, np, r9, r8] != list(range(h, h + 5)) or v != h - 1: raise SystemExit('13 Nov., p. 2146: not read as expected')
        z = z[:v] + [dict(z[v], t=z[v]['t'] + ' ' + z[d]['t']), z[r8], z[h], z[np], z[r9]] + z[r8 + 1:]
        return [dict(z[0], t='IN III NOCTURNO', cat='Section-header')] + z[1:]
    if lab == 'Nat2':          # p. 324 (pdf 402): "Cap. 4" read before the heading "Lectio iij" it belongs to
        bl = seg(*PAGEUNIT[lab][:4]); i = next(k for k, x in enumerate(bl) if x['t'] == 'Cap. 4')
        if bl[i + 1]['t'] != 'Lectio iij': raise SystemExit('Holy Name: "Cap. 4" not read as expected')
        return bl[:i] + [dict(bl[i + 1], t='Lectio iij Cap. 4')] + bl[i + 2:]
    if lab == 'ChristusRex': return _norm_rex(seg(*PAGEUNIT[lab][:4]))
    if lab in PAGEUNIT: return seg(*PAGEUNIT[lab][:4])
    if lab == '06-09':          # BB. Dianæ, Cæciliæ et Amatæ: pp. 1328-1329 are missing from the scan; from the fourth lesson on, the 1909 text (fix/t1909.json)
        bl = page(1405); i = next(k for k, x in enumerate(bl) if re.match(r'^Die 9 Junii|^BB?\. DIAN', x['t'])); j = next(k for k, x in enumerate(bl) if k > i and x['t'] == 'Lectio iv')
        return bl[i:j] + [{'pg': 1405.5, 'cat': c, 't': t, 'x': 0, 'eye': None} for c, t in S.T09['1405.5']['blocks']]
    d = lix()[lab]; a, b = d['pages']
    first = d['blocks'][0][2].strip()
    m = re.match(r'^Die\s+(\S+)\s+(\w+)', first)
    if m: start = r'^Die\s+%s\s+%s' % (re.escape(m.group(1)), re.escape(m.group(2)[:5]))
    else: start = r'^' + r'\s+'.join(re.escape(w) for w in first.split()[:2])
    sib = [n for n in lix() if n != lab and n[:5] == lab[:5] and n > lab]
    end = r'^Die\s+[IVXL\d]+\s+[A-Z]'
    if sib:
        s2 = lix()[sib[0]]['blocks'][0][2].strip()
        if not s2.startswith('Die'): end += '|^' + r'\s+'.join(re.escape(w) for w in s2.split()[:2])
    bl = []; ys = []
    for pg in range(a, b + 1): bl += page(pg); ys += _ys(pg)
    i = next((k for k, x in enumerate(bl) if re.search(start, x['t'])), None)
    if i is None: nh('the entry\'s first heading /%s/ not found on pdf %d-%d' % (start, a, b))
    j = next((k for k in range(i + 1, len(bl)) if re.search(end, bl[k]['t'])), len(bl))
    Y = lambda k: ys[k][0] if ys[k] else None
    wide = lambda k: bool(ys[k] and ys[k][1])
    p0, y0 = bl[i]['pg'], (Y(i) if wide(i) else None)
    p1, y1 = (bl[j]['pg'], (Y(j) if wide(j) else None)) if j < len(bl) else (None, None)
    out = [bl[i]]
    for k in range(i + 1, len(bl)):
        x = bl[k]
        if x['pg'] == p0 and y0 is not None and Y(k) is not None and Y(k) < y0 - 3: continue
        if k < j or (x['pg'] == p1 and k != j and y1 is not None and Y(k) is not None and Y(k) < y1 - 3): out.append(x)
    o2 = []
    for x in out:            # "Totum Duplex AD I VESPERAS" read in one block with the title (pdf 1190) taken apart
        m = re.match(r'^(.*\S)\s+(AD I VESPERAS|IN I VESPERIS)$', x['t'], re.S)
        o2 += [dict(x, t=m.group(1)), dict(x, t=m.group(2))] if m else [x]
    return o2

def _plain_tok(t): return src24.plain(t)
INDECL = {'ioachim': ('Jóachim', 1594), 'ephraem': ('Ephræm', 1418), 'elisabeth': ('Elísabeth', 1870)}
NOM3 = {'leonis': ('Leo', 1159), 'brunonis': ('Bruno', 1758), 'simonis': ('Simon', 1826), 'clementis': ('Clemens', 1881), 'felicis': ('Felix', 1872), 'aimonis': ('Aimo', 1603), 'ioannis': ('Joánnes', 300)}
def names_of(bl, lab):
    """the Saint's name in the five cases (Lead's ruling of 17 Dec 2026, RUL_N), from the genitive of the title and the forms
    the entry prints: 2nd declension in -us / -ius, 1st in -a, 3rd in -es/-is only; every attested form must have the same
    accented stem; the nominative of the 3rd declension must be printed"""
    d = lix()[lab]
    tt = ' '.join(b[2] for b in d['blocks'][:3])
    m = re.search(r'\b(?:S|B)\.\s+(?:P\. ?N\. )?([A-ZÆŒ]{3,})', tt)
    if not m: nh('the title gives no single name in the genitive (%s)' % tt[:60].replace('\n', ' '))
    g = _plain_tok(m.group(1))
    if g in INDECL:          # a name the book never declines
        w = INDECL[g][0]; return dict.fromkeys(('nom', 'gen', 'dat', 'acc', 'voc'), w), ['%s (pdf %d)' % INDECL[g]]
    if g.endswith('ii'): st, P5 = g[:-2], ('ius', 'ii', 'io', 'ium', 'i')
    elif g.endswith('ae'): st, P5 = g[:-2], ('a', 'ae', 'ae', 'am', 'a')
    elif g.endswith('is'): st, P5 = g[:-2], ('es', 'is', 'i', 'em', 'es')
    elif g.endswith('i'): st, P5 = g[:-1], ('us', 'i', 'o', 'um', 'e')
    else: nh('the genitive "%s" of the title is of no declension set up here' % m.group(1))
    forms = {st + e: e for e in set(P5)}
    seen = {}
    for b in bl:
        for w in re.findall(r'[A-ZÆŒ][a-zæœáéíóúýǽ]+', b['t']):
            p = _plain_tok(w)
            if p in forms: seen.setdefault(p, set()).add(w)
    if not seen: nh('the name (%s) is printed in no case in the entry' % m.group(1))
    stems = set()
    for p, ws in seen.items():
        e = forms[p]; el = len(e.replace('ae', 'æ')) if 'æ' in ''.join(ws) else len(e)
        for w in ws: stems.add(w[:len(w) - el])
    if len(stems) > 1:          # a form read without its accent beside the same stem with it
        ac = {x for x in stems if re.search('[áéíóúý]', x)}
        if len(ac) == 1 and len({_plain_tok(x) for x in stems}) == 1: stems = ac
    if len(stems) > 1:          # one form with its accent misplaced by the printer ("beáti Mártini", p. 1774, pdf 1848) among many right ones
        cn = {x: sum(len([1 for b in bl for w in re.findall(r'[A-ZÆŒ][a-zæœáéíóúýǽ]+', b['t']) if w.startswith(x) and _plain_tok(w) in forms]) for _ in (0,)) for x in stems}
        top = max(cn, key=cn.get)
        if cn[top] >= 5 and sum(cn.values()) - cn[top] == 1: stems = {top}
    if len(stems) != 1: nh('the name is printed with different stems or accents: %s' % ', '.join(sorted(w for ws in seen.values() for w in ws)))
    S0 = stems.pop()
    if g in NOM3:          # the nominative printed elsewhere in the book
        n3, pn = NOM3[g]; return dict(nom=n3, gen=S0 + 'is', dat=S0 + 'i', acc=S0 + 'em', voc=n3), sorted(w for ws in seen.values() for w in ws) + ['%s (pdf %d)' % (n3, pn)]
    if P5[0] == 'es' and st + 'es' not in seen: nh('3rd declension: the nominative "%ses" is not printed in the entry (printed: %s)' % (S0, ', '.join(sorted(w for ws in seen.values() for w in ws))))
    E5 = [e.replace('ae', 'æ') for e in P5]
    return dict(zip(('nom', 'gen', 'dat', 'acc', 'voc'), [S0 + e for e in E5])), sorted(w for ws in seen.values() for w in ws)

def iii_of(bl, fam):
    """(Common, part) whose III Nocturn the entry's "Homilia in Evangelium X, de Communi Y" names: the part of Common Y whose Gospel
    (Lectio vij) begins with X"""
    t = ' '.join(b['t'] for b in bl)
    t = re.sub(r'\s+', ' ', t)
    t = re.sub(r'\bComm\.? unius Conf\. non Pont\.,? (?:pag|p)\.', 'Communi unius Confessoris non Pontificis, pag.', t)       # pdf 1213, 1649
    m = re.search(r'Homil[ií]a in Evang\w*\.?\s+(.+?)(?:,? (?:et|cum) vij (?:et|ac) viij R\.?)?[,.]?\s+(?:de|ut in)\s+(Communi [^,.]+[,.]?\s*(?:pag?\.\s*\d+\s*\*)?)', t)
    if not m: return None, None
    inc, cs = m.group(1).strip(), m.group(2)
    which = (com_refs(cs) or [(None, cs)])[0][0]
    if which is None and re.match(r'^Communi unius Virg', cs) and fam in ('VM', 'VNM'): which = next((w for w in ('VM', 'VNM') if any(plainl(inc) in plainl(' '.join(x['t'] for x in pb)) for k, pb in parts(seg(*C3RNG[w])).items() if k.startswith(('n3', 'alt')))), None)          # "de Communi unius Virg." (pp. 1787, 1814): the Virgins' Common, whose Homily the others take
    if which not in C3RNG: nh('the III Nocturn reads the Homily "%s" of the %s, which is not set up' % (inc, cs))
    u = parts(seg(*C3RNG[which]))
    hits = []
    for pk in [k for k in u if k.startswith('n3') or k.startswith('alt')]:
        pb = u[pk]
        i = next((k for k, x in enumerate(pb) if re.match(r'^(\(.*\)\s*)?(Lectio|I ectio)\s+[ijvxIVXl1]+\b', x['t'])), None)
        if i is None: continue
        g = ' '.join(x['t'] for x in pb[i:i + 3])
        if plainl(inc).replace('ae', 'e') in plainl(g).replace('ae', 'e'): hits.append(pk)
    if not hits and which == 'MP' and 'pag. 37*' in cs: return iii_of([dict(bl[0], t=t.replace('unius Martyris', 'Apostolorum'))], 'AP')          # "ut in Communi unius Martyris, pag. 37*" (pdf 1799): the page is the Commune Apostolorum's
    if len(hits) != 1: nh('the Homily "%s" (%s) is found in %d parts of the Common' % (inc, cs, len(hits)))
    return which, hits[0]

C3RNG = {'DOC': (1988, 1991, r'^UNIUS DOCTORIS', r'^COMMUNE UNIUS CONFESSORIS NON'), 'MNP': (1953, 1958, r'^UNIUS MARTYRIS$', r'^COMMUNE PLURIMORUM MARTYRUM'),
         'CNP': (1991, 1997, r'^COMMUNE UNIUS CONFESSORIS NON PONTIFICIS', r'^COMMUNE$|^UNIUS ABBATIS'), 'PM': (1958, 1974, r'^COMMUNE PLURIMORUM MARTYRUM', None),
         'NVM': (2019, 2025, r'NEC VIRGINIS NEC MARTYRIS', r'^COMMUNE SANCTORUM'),
         'CP': (1975, 1988, r'^COMMUNE UNIUS CONFESSORIS PONTIFICIS', r'^UNIUS DOCTORIS'),     # to the "Aliud Evangelium de Confessore Pontifice Novem Lectionum" printed after the Office of three lessons (p. 87*, pdf 1987)
         'MP': (1942, 1953, r'^COMMUNE UNIUS MARTYRIS PONTIFICIS', r'^IN FESTO$|^IN FESTO TRIUM')}
FFAM = {'CP': 'CP', 'CNP': 'CP', 'DOC': 'CP', 'ABB': 'CP', 'MP': 'MP', 'MNP': 'MP', 'VM': 'VM', 'VNM': 'VNM', 'NVM': 'NVM', 'PM': 'PM'}
C3RNG_X = {'VM': (1999, 2012, r'^COMMUNE UNIUS VIRGINIS MARTYRIS', r'^COMMUNE UNIUS VIRGINIS NON|^UNIUS VIRGINIS NON'),
           'VNM': (2012, 2015, r'^COMMUNE UNIUS VIRGINIS NON MARTYRIS', r'^COMMUNE UNIUS SANCTÆ MARTYRIS'),
           'ABB': (1997, 1999, r'^UNIUS ABBATIS', r'^COMMUNE UNIUS VIRGINIS MARTYRIS')}
C3RNG_X['EV'] = (1928, 1942, r'^COMMUNE APOSTOLORUM', r'^COMMUNE UNIUS MARTYRIS')
C3RNG_X['AP'] = (1928, 1942, r'^COMMUNE APOSTOLORUM', r'^COMMUNE UNIUS MARTYRIS')
C3RNG.update(C3RNG_X)
FAM['VNM'] = lambda: CM('VNM')['C']
FAMNOTE['VNM'] = ('Commune unius Virginis non Martyris (pp. 112*-115*): "Omnia fiant ut in Communi unius Virginis et Martyris, pag. 99* et '
                  'sequentibus, præter hic posita" (p. 112*, pdf 2012)')
BFAM = {'CP': 'CP', 'MP': 'MP', 'VM': 'VM', 'AP': 'AP', 'EV': 'EV', 'CNP': 'CNP', 'VNM': 'VNM', 'MNP': 'MNP', 'DOC': 'DOC', 'NVM': 'NVM', 'PM': 'PM'}
# the further Commons for feasts with parts of their own (h2d): "Omnia ut in Communi unius Martyris Pontificis, praeter hic posita"
# (p. 53*, pdf 1953); "Omnia fiant ut in Communi unius Confessoris Pontificis, pag. 75* et sequentibus, præter hic notata" (p. 88*,
# pdf 1988) (machine reading); the Commons nec Virginis nec Martyris (p. 119*) and plurimorum Martyrum (p. 58*) stand alone
FAMU.update({'MNP': (1953, 1958, r'^UNIUS MARTYRIS$', r'^COMMUNE PLURIMORUM MARTYRUM'), 'DOC': (1988, 1991, r'^UNIUS DOCTORIS', r'^COMMUNE UNIUS CONFESSORIS NON'),
             'NVM': (2019, 2025, r'NEC VIRGINIS NEC MARTYRIS', r'^COMMUNE SANCTORUM'), 'PM': (1958, 1975, r'^COMMUNE PLURIMORUM MARTYRUM', r'^COMMUNE UNIUS CONFESSORIS PONTIFICIS')})
FAMU['BVM'] = (1901, 1912, r'^IN FESTIS B\. MARIÆ VIRGINIS', r'^IN DEDICATIONE ECCLESIÆ'); FAMLABEL['BVM'] = 'In Festis B. Mariæ Virginis'; BFAM['BVM'] = 'BVM'; BFAM['OWN'] = 'OWN'; FAMLABEL['OWN'] = 'the feast\'s own Office'
FAM['BVM'] = lambda: CM('BVM')['C']; FAMNOTE['BVM'] = 'In Festis B. Mariæ Virginis (pp. 1*-12*)'
FAMLABEL.update({'MNP': 'Commune unius Martyris non Pontificis', 'DOC': 'Commune unius Doctoris', 'NVM': 'Commune unius nec Virginis nec Martyris', 'PM': 'Commune plurimorum Martyrum'})
AUTO = {}          # key -> ('F' | 'BIG', why) or ('NH', reason)
AUTO_Q = {}        # key -> questions for the day
def auto(key, e):
    """set up the feast `key` (the engine's e of its day) from its label into F (and FEAST_DATE, SIMPLE) or BIG; ('F'|'BIG', ...) or
    ('NH', reason)"""
    ck = (key, e['date'])            # the same feast can fall on two days (a transferred Patrocinium): each day its own
    if ck in AUTO: return AUTO[ck]
    try: AUTO[ck] = _auto(key, e)
    except NotHandled as x: AUTO[ck] = ('NH', str(x))
    return AUTO[ck]

def _auto(key, e):
    if e['cls'] not in ('D', 'SD', 'S', 'TD', 'TD1', 'TD2', '3L'): nh('rank %s: not set up (Offices of three lessons and Simplex not yet)' % e['rank'])
    if e['season'] == 'pasch': nh('Paschaltide: the Commons "Tempore Paschali" (pp. 125*-128*) are not set up')
    if e['season'] in ('quad', 'pass') and e['cls'] not in ('D', 'SD', 'S', 'TD', 'TD1', 'TD2'): nh('in Lent: rank %s (only Doubles and Semidoubles from the Common are set up for Lent)' % e['rank'])
    lab = label_of(key, e['title'] or '')
    if not lab: nh('no label of the Proper of the Saints found for %s (%s)' % (key, e['title']))
    head = ' '.join(b[2] for b in lix()[lab]['blocks'][:4] if b[0] in ('title', 'heading', 'rank'))
    al_ = ALTFEAST.get(key) or ALTFEAST.get(key + '@' + e['date'][5:])
    if not al_ and not same_saint(e['title'], head, key, lab): nh('the label %s ("%s") is not this feast\'s own entry (%s)' % (lab, head[:50].replace('\n', ' '), e['title']))
    bl = unit_blocks(lab)
    if al_: lab = al_[0]; bl = merge_unit(*al_)
    u = parts(bl); h = proper_head(u['head'])
    pg = lix()[al_[1] if al_ else lab]['pages']
    where = 'pdf %d-%d (label %s)' % (pg[0], pg[1], lab)
    tf = fam_of_title(head3(lab))
    refs = com_refs(' '.join(b['t'] for b in bl))
    kinds = set(k for k, s in refs)
    if key == 'S0917' and tf is None: tf = 'CNP'          # the Stigmata of S. Francis: "de Communi unius Confessoris" (p. 1611, pdf 1687), who was no bishop: the Common of a Confessor not a Pontiff
    saint = re.search(r'(?<![A-Za-z])(S|SS|B|BB)\.\s+[A-ZÆŒ]', ' '.join(b[2] for b in lix()[lab]['blocks'][:3]))
    if tf is None and saint and len(kinds - {None, 'PASCH', 'BVM'}) == 1: tf = list(kinds - {None, 'PASCH', 'BVM'})[0]     # a Saint whose title says no quality: the one Common the entry names
    bvm = lab != 'Nat2' and e['cls'] in ('TD1', 'TD2', 'TD', 'OCTD', 'D') and (is_bvm(head) or 'BVM' in kinds or re.search(r'in festis b\. ?m', src24.plain(' '.join(b['t'] for b in bl)))) and not re.search(r'S\. (ANN|JOSEPH|JOACH)', head)
    if bvm: tf = 'BVM'; refs = []; kinds = set()
    if tf is None:          # a feast of the Lord, of the Angels, of the Cross, of All Saints: its whole Office printed with it
        oa = [len([x for x in u.get(k, []) if re.match(r'^Ant\.', x['t'])]) for k in ('n1', 'n2', 'n3')]
        if oa == [3, 3, 3] and u.get('laud') and lauds_ants5(u['laud']): tf = 'OWN'; refs = []; kinds = set()
    if tf is None: nh('the title names no Saint\'s quality and no single Common (a feast of the Lord, of the Angels ...): not set up (%s)' % where)
    if None in kinds and tf:          # "de Communi unius Confessoris" with no page: the Common of that kind the title's quality names
        grp = {'conf': ('CP', 'CNP', 'DOC', 'ABB'), 'mart': ('MP', 'MNP'), 'virg': ('VM', 'VNM')}
        fixed = []
        for k_, s_ in refs:
            w = re.search(r'unius (conf|mart|virg)\w*\.?( (pro festis trium|secundum ordinem).*|, pag.*)?$', src24.plain(s_)) if k_ is None else None
            fixed.append((tf if w and tf in grp[w.group(1)] else k_, s_))
        fixed = [(k_, s_) for k_, s_ in fixed if not (k_ is None and re.search(r'communi (ut supra|secundum ordinem)', src24.plain(s_)))]          # "de Communi ut supra": the Common named before
        refs = fixed; kinds = set(k for k, s in refs)
    if None in kinds: nh('a Common the entry names is not recognised: %s (%s)' % ('; '.join(s for k, s in refs if k is None), where))
    GRP = {'CP': 'conf', 'CNP': 'conf', 'DOC': 'conf', 'ABB': 'conf', 'MP': 'mart', 'MNP': 'mart', 'PM': 'mart', 'VM': 'virg', 'VNM': 'virg', 'NVM': 'nvm', 'AP': 'ap', 'EV': 'ap'}
    named = set(GRP.get(k) for k in kinds if k in GRP)
    if tf in GRP and named and GRP[tf] not in named: nh('the title\'s quality (%s) and the Commons the entry names (%s) disagree (%s)' % (tf, ', '.join(sorted(k for k in kinds if k)), where))
    if lab != 'Nat2' and not bvm and ('BVM' in kinds or is_bvm(head) or re.search(r'in festis b\. ?m', src24.plain(' '.join(b['t'] for b in bl)))): nh('a feast of Our Lady or named for her: "In Festis B. Mariæ V." (p. 1*) is not set up (%s)' % where)
    own_ants = any(re.match(r'^Ant\.', x['t']) for k in ('n1', 'n2', 'n3') for x in u.get(k, [])[:next((i for i, y in enumerate(u.get(k, [])) if re.match(r'^((In|Ad) Laudibus (post Memoriam de Adventu fiat )?Memoria|Memoria\b|Ad Memoriam )', y['t'])), None)])          # not the antiphon of a Memoria printed after the lessons (SS. Ursulæ, p. 1712)
    title = full_title(e['title'])
    names = None
    nq = None
    try: names, seenw = names_of(bl, lab) if tf not in ('PM', 'AP', 'EV', 'BVM', 'OWN') else (None, [])     # the Commune Apostolorum prints no "N." (pp. 28*-41*)
    except NotHandled as x: names = None; NAMEWHY[(key, e['date'])] = str(x)     # stops the day only if an "N." is left (auto_day)
    if names:
        nq = ('Matutinum', 'N.', QNAME_AUTO % (', '.join(seenw), ', '.join('%s %s' % (c, names[c]) for c in ('nom', 'gen', 'dat', 'acc', 'voc'))),
              'Brev. S.O.P. 1924, Proper %s' % cite([pg[0]], False).replace('Brev. S.O.P. 1924, ', ''), {'status': 'settled', 'ruling': RUL_N})
    if S.T62.get(lab, {}).get('names'): names = S.T62[lab]['names']
    a, b = pg
    kk = key + '@' + e['date'] if key in F or key in BIG else key    # a January table's entry (S0201: for its Memoria), or the same feast on another day, is left as it is
    if e['cls'] == '3L': return auto3(key, e, lab, bl, u, h, tf, names, nq, title, pg, where)
    if e['cls'] in ('S',) and (own_ants or 'v1' in u): nh('a Simplex with antiphons or I Vespers of its own: not set up (%s)' % where)
    if e['cls'] in ('D', 'SD', 'S') and not own_ants and 'v1' not in u:
        if tf not in FFAM: nh('the title names no Common set up for an Office from the Common (%s; %s)' % (tf, where))
        if 'oratio' not in h: nh('no Oratio read at the head of the entry (%s)' % where)
        if lab not in S.T62 and not ('n2' in u and len([x for x in u['n2'] if re.match(r'^Lectio', x['t'])]) == 3): nh('the II Nocturn does not print three lessons (%s)' % where)
        which, part = iii_of(bl, tf)
        if which is None and 'n3' in u and len([x for x in u['n3'] if re.match(r'^(\(.*\)\s*)?(Lectio|I ectio)\s+[ijvxIVXl1]+\b', x['t'])]) == 3: which, part = 'own', None
        if which is None and lab in S.T62 and tf == 'PM': which, part = iii_of([{'pg': 1965, 't': 'Homilia in Evangelium Cum audiéritis prælia, de Communi plurimorum Martyrum, pag. 66*.'}], tf)          # the Common's own Homily (BB. Joseph and Melchior)
        if which is None: nh('no "Homilia in Evangelium ..." for the III Nocturn (%s)' % where)
        FEAST_DATE[kk] = e['date'][5:]
        F[kk] = dict(u=(a, b, None, None), bl=bl, fam=FFAM[tf], simplex=e['cls'] == 'S', III='own' if which == 'own' else (which, part), natalis=None, title=title, names=names, auto=lab)
        if key == 'S0917': F[kk].update(natalis=False, natnote='"Ad Vesperas et ad Matutinum sic incipit Hymnus: Iste Conféssor Dómini sacrátus, Sóbrius, castus..." (p. 1612, pdf 1688)')
        if e['season'] in ('quad', 'pass'):
            # § VIII.1 (p. [20], pdf 40): "semper dicenda erit Homilia Feriæ cum suis Responsoriis ferialibus, nisi præfata Festa
            # propriam Homiliam aut propria Responsoria habeant"
            rq = any(re.match(r'^In Quadragesima Homilia Feriæ', x['t']) for x in u.get('n3', []))
            if which != 'own' and nresps(u.get('n3', []), 7): nh('in Lent: a feast with its own responsories in the III Nocturn (§ VIII.1): not set up (%s)' % where)
            if which != 'own' or rq: F[kk]['lent'] = e['date']
        _P[kk] = (u, h)
        AUTO_Q[kk] = [nq] if nq else []
        return ('F', where, kk)
    lent = None
    if e['season'] in ('quad', 'pass') and not len([x for x in u.get('n3', []) if re.match(r'^(\(.*\)\s*)?(Lectio|I ectio)\s+[ijvxIVXl1]+\b', x['t'])]) == 3:
        # § VIII.1: the Homily of the feria gives way only to a feast's own Homily ("In Totis Duplicibus communibus et infra"; the Totum
        # Duplex of the I and II class keep theirs in any case: § VII.6, p. [19])
        lent = e['date']
    if tf not in BFAM and not (tf == 'DOC' and 'CP' in kinds): nh('the Common %s is not set up for a feast with its own parts (%s)' % (tf, where))
    hd = A.first(bl, r'^¶? ?Ad Horas Psalmi de Dominica, ad Primam tamen ut in Festis')      # the entry itself assigns the Sunday's psalms (S. Petri Cathedra, p. 1116; S. Joseph, p. 1160)
    exc = e['cls'] in ('TD1', 'TD2') or tf in ('AP', 'EV', 'BVM', 'OWN') or hd is not None
    # a Totum Duplex commune whose own page gives the Hours to the feria (rub54 no. 1, both pages seen on the image): "¶ Ad utrumque Completorium et ad Horas minores Psalmi cum suis Ant. de Feria
    # currenti" (the Translation of S. Dominic, p. 1301, pdf 1379), "Ad Completorium et ad Horas minores Psalmi cum suis Antiphonis de Feria currenti" (S. Dominic in Suriano, p. 1627, pdf 1703),
    # not the Sunday's of 4 August; and S. Martin, kept as a Totum Duplex commune (Ordo 1944, 11 Nov.: "Tot. Dupl. (commune) ... Ad Horas min. Ps. et ant. fer."; § XII n. 4)
    hf = {'S0524': (1379, r'^¶ ?Ad utrumque Completorium et ad Horas minores Psalmi cum suis Ant\. de Feria currenti'), 'S0925': (1703, r'^¶? ?Ad Completorium et ad Horas minores Psalmi cum suis Antiphonis de Feria currenti')}.get(key)
    hf = hf and A.first(blocks(hf[0], hf[0]), hf[1])
    if key in ('S0524', 'S0925') and hf is None: nh('the rubric of the Little Hours not read (%s)' % where)
    if e['cls'] == 'TD' and (hf is not None or key == 'S1111'): exc = False; hd = None
    fps = not exc and e['cls'] in ('D', 'SD', 'TD') and not own_ants      # I Vespers or hymns of its own, but no antiphons: the feria's psalms (§ XII.6)
    why = ('§ XII.3 (p. [22]): "omnia Festa novem Lectionum ... beatæ Mariæ Virginis"') if tf == 'BVM' and hd is None else ('"%s" (%s); § XII.3 (p. [22])' % (hd['t'].lstrip('¶ ').rstrip('.'), cite([hd['pg']], False)) if hd is not None and e['cls'] not in ('TD1', 'TD2') else
           '§ XII.3 (p. [22]): "omnia Festa I aut II classis aliorum Sanctorum"' if exc else
           '§ XII.4 (p. [22]): "Quod si aliquod ex Festis prædictis proprias ... Antiphonas in Matutino, Laudibus aut Vesperis, eas cum suis Psalmis, et ad Matutinum etiam Versibus, retineat; in ceteris Horis Psalmi et Antiphonæ dicuntur de Feria occurrenti"')
    if hf is not None and not exc: why = '"%s" (%s); ' % (hf['t'].lstrip('¶ ').split(';')[0].rstrip('.'), cite([hf['pg']], False)) + why
    BIG[kk] = dict(mtitle=title, md=e['date'][5:], u=(a, b, None, None), bl=bl, fam=BFAM.get(tf, 'CP'), exc=exc, td=e['cls'] in ('TD', 'TD1', 'TD2'),
                    title=title, names=names, why=why, auto=lab, lent=lent, fps=fps, bvm=tf == 'BVM')
    AUTO_Q[kk] = [nq] if nq else []
    return ('BIG', where, kk)

def in_jan(e):
    """the days the January tables and the other builders own: 17 Dec - 31 Jan (proper24, assemble24, and sancti24's tables)"""
    md = e['date'][5:]
    if md in ('01-02', '01-03', '12-31'): return False
    return e['date'] < '2027-12-17' and (md >= '12-17' or md <= '01-31')          # (17 Dec 2026) from 17 Dec. 2027 on the Saints are read by label, as the rest of the year

def auto_ok(e):
    k = e['key']
    if in_jan(e) or e['kind'] not in ('feast', 'tfeast') or k in SIMPLE and k in F_OWN or k in SUNU or k in M62KEYS or k in POST1924: return False
    return auto(k, e)[0] in ('F', 'BIG')

COMLES = 'the proper lessons are not in our books: those of the Common in their place (Joseph\'s ruling, 17 Dec 2026); %s'
def lessons62(key, O):
    """S. Pius X: the 1962 Breviary prints one lesson of his life; it stands first in the II Nocturn, the two others are the first two of the Common's Sermon"""
    x = S.T62.get(key.split('@')[0], {})
    if not x.get('life'): return O
    C = CM('CP')['C']; n_ = COMLES % 'Commune unius Confessoris Pontificis (pp. 75*-87*)'; O['lessons'] = dict(O['lessons'])
    O['lessons'][4] = P([x['life']], [float(x['key'])], note='"Lectio iii" of the 1962 Breviary, the only lesson of his life in our books')
    O['lessons'][5] = noted(C['L'][4], n_); O['lessons'][6] = noted(C['L'][5], n_)
    O['pretiosa'] = P(x['pretiosa'], [float(x['key'])])
    if O['hymn_mat']['l'][0].startswith('Iste Conf'): O['hymn_mat'] = noted(C['v1_hymn_nn'], NNBIG['S0903'])
    return O
def auto_day(date, e):
    kind, _, kk = AUTO[(e['key'], e['date'])]
    e = dict(e, key=kk)
    O = (three_office(date, e, kk) if F[kk].get('three') else feast_office(date, e, kk)) if kind == 'F' else big_office(date, e, kk)
    O['questions'] = [q for q in O.get('questions', []) if q[1] != 'N.'] + AUTO_Q.get(kk, [])
    O = lessons62(e['key'], O)
    day = build(date, e, O, vesp_of(date, e))
    left = [la for rows in day.h.values() for r in rows for la in [day.b.get(r[0], '')] if NRX.search(la)]
    if left: raise SystemExit('%s: not handled: "N." of the Common left unfilled (%s): %s' % (date, left[0][:60].replace('\n', ' '), NAMEWHY.get((date and e['key'].split('@')[0], date), 'no name')))
    return finish(day, date, e, O)

NRX = re.compile(r'(?<![A-Za-zÀ-ÿ])(?<!P\. )(?<!D\. )N\.(?=[\s,:;]|$)')
NAMEWHY = {}


def auto_mem(m, date, hour):
    """the Memoria of a feast the January tables do not hold, from its label: its own Oratio (the head of its entry), the Common
    its title names (CP, MP, VM, NVM, PM, by FFAM) for the antiphon and versicle, the name as names_of() reads it; None (left
    "in præparatione") when any of these cannot be read"""
    k = m.get('key'); FM = dict(FFAM, AP='AP', EV='EV')
    if not k or in_jan({'date': date}) or m.get('kind') not in ('feast', 'praecedentis', 'sequentis'): return None
    if (eng(date) or {}).get('season') == 'pasch': return None        # the Commons "Tempore Paschali" (pp. 125*-128*) are not set up
    try:
        lab = label_of(k, m['title'])
        if not lab: return None
        head = ' '.join(b[2] for b in lix()[lab]['blocks'][:4] if b[0] in ('title', 'heading', 'rank'))
        if not same_saint(m['title'], head, k, lab): return None
        bl = unit_blocks(lab); h = proper_head(parts(bl)['head'])
        tf = fam_of_title(head3(lab))
        if is_bvm(head) or re.search(r'in festis b\. ?m', src24.plain(' '.join(b['t'] for b in bl))): return None
        if tf is None or 'oratio' not in h:          # the prayer printed at its I Vespers: the feast's own antiphon and V. of that Hour first (S. Petri, p. 1114; SS. Septem Fundatorum, p. 1099)
            ow = auto_mem_own(m, date, hour)
            if ow: return ow
        if tf is None:          # the one Common the entry names (S. Anna, p. 1453: "de Communi unius nec Virginis nec Martyris"; B. Joanna, p. 1496)
            ks = set(k_ for k_, s_ in com_refs(' '.join(b['t'] for b in bl))) - {None, 'PASCH', 'BVM'}
            if len(ks) == 1: tf = ks.pop()
        if 'oratio' not in h: h = dict(h, oratio=piece_oratio(parts(bl).get('v1', [])))
        if not h.get('oratio') or FM.get(tf) not in FAM: return None
        try: names, seenw = (None, []) if tf == 'PM' else names_of(bl, lab)
        except NotHandled: names, seenw = None, []          # no name read: good where the Common's antiphon and V. print no "N." (memoria_add stops if one is left)
    except (NotHandled, SystemExit): return None
    # a feast itself impeded (kind 'feast') whose day is the morrow, on its eve: the pieces of its I Vespers, as the feast that follows ("Sanctorum Memoria fiat per Antiphonas
    # proprias, aut ex Communi Sanctorum desumptas, quæ notantur in Vesperis", § XXXII.7, p. [42]; Ordo S.O.P. 1944, 20 Oct., the eve of S. Ursula: "ant. Gaudent., V. Laetamini.")
    eve = bool(re.match(r'^S\d{4}', k)) and k[1:5] == (datetime.date.fromisoformat(date) + datetime.timedelta(1)).strftime('%m%d')
    hr = 'laud' if hour == 'laud' else ('v1' if m['kind'] == 'sequentis' or m['kind'] == 'feast' and eve else 'v2')
    note = {'sequentis': 'de sequenti', 'praecedentis': 'de præcedenti'}.get(m['kind'])
    if names: note = (note + '; ' if note else '') + 'N.: %s (forms printed in the entry: %s; ruling of 17 Dec 2026)' % (', '.join(names[c] for c in ('nom', 'gen', 'dat', 'acc', 'voc')), ', '.join(seenw))
    if names is None and any(re.search(r'\bN\.', z['l'][0]) for z in fam_piece(FM[tf], hr)): return None          # the Common's "N." with no name: the entry's own pieces, if any (auto_mem_own)
    res = {'title': full_title(m['title']), 'fam': FM[tf], 'hour': hr, 'oratio': h['oratio'], 'names': names, 'note': note}
    em = entry_mem(bl, hr, _words(full_title(m['title']))) if hour != 'laud' else None
    hv = head_v(parts(bl)) if hour != 'laud' else None
    if not em:          # the antiphon the entry prints at the Magnificat (or Benedictus) of that very Hour, with the Common's versicle where it prints none: "Sanctorum Memoria fiat per Antiphonas
        # proprias, aut ex Communi Sanctorum desumptas" (§ XXXII.7): S. Nicholas "O Pastor ætérne" (p. 975, pdf 1049), S. Lucy "In tua patiéntia" (p. 995, pdf 1069); part54c A15, 22 Dec 2026
        pb = parts(bl).get(hr) or []; ao = piece_after(pb, r'^Ad Benedictus' if hr == 'laud' else r'^Ad Magnificat')
        if ao and not re.search(r'\bN\.| ut (in|supra)\b|de Communi|pag\.', ao['l'][0]): em = (noted(ao, 'the feast\'s entry'), v_vesp(pb) if hr != 'laud' else None)
    if em or hv:
        a_, v_ = fam_piece(FM[tf], hr)
        res['own'] = (em[0] if em else a_, (em[1] if em else None) or hv or v_)
    return res


def auto_mem_bvm(m, date, hour):
    """the Memoria of a feast of Our Lady whose entry prints only its prayer ("Omnia quæ hic notata non sunt fiant ut in Festis B. Mariæ V.,
    pag. 1*"): the antiphon and V. of those Feasts"""
    k = m.get('key')
    if not k or m.get('kind') not in ('feast', 'praecedentis', 'sequentis'): return None
    try:
        lab = label_of(k, m['title'])
        if not lab: return None
        head = ' '.join(b[2] for b in lix()[lab]['blocks'][:4] if b[0] in ('title', 'heading', 'rank'))
        if not (is_bvm(head) or re.search(r'Nominis B\. Mari', m['title'])) or not same_saint(m['title'], head, k, lab): return None
        bl = unit_blocks(lab); u = parts(bl); h = proper_head(u['head'])
    except (NotHandled, SystemExit): return None
    own_ = {'laud': u.get('laud'), 'v1': u.get('v1'), 'v2': u.get('v2')}
    if not own_['laud'] and not any(re.match(r'^Omnia quæ hic (notata|posita) non sunt', b['t']) for b in bl): return None
    hr_ = 'laud' if hour == 'laud' else ('v1' if eng_key_date(k, date) != date and m['kind'] != 'praecedentis' else 'v2')
    o = h.get('oratio') or piece_oratio(own_['laud'] or []) or piece_oratio(own_['v1'] or [])
    if not o: return None
    a_, v_ = fam_piece('BVM', hr_); pt = own_[hr_] or []
    ao = piece_after(pt, r'^Ad Benedictus' if hr_ == 'laud' else r'^Ad (Memoriam vel (ad )?)?Magn[ií]f')
    vo = next((b for b in reversed(pt[:find(pt, r'^Ad (Benedictus|Magn|Memoriam)') or 0]) if re.match(r'^V\. .* R\. ', re.sub(r'\s+', ' ', b['t'])) and ' ut in ' not in b['t']), None)
    if ao or vo: return {'title': full_title(m['title']), 'own': (noted(ao, 'the feast\'s entry') if ao else a_, P([vo['t']], [vo['pg']]) if vo else v_), 'oratio': o, 'hour': hr_, 'names': None, 'note': {'sequentis': 'de sequenti', 'praecedentis': 'de præcedenti'}.get(m['kind'])}
    return {'title': full_title(m['title']), 'fam': 'BVM', 'hour': 'laud' if hour == 'laud' else ('v1' if eng_key_date(k, date) != date and m['kind'] != 'praecedentis' else 'v2'), 'oratio': o, 'names': None,
            'note': {'sequentis': 'de sequenti', 'praecedentis': 'de præcedenti'}.get(m['kind'])}

def eng_key_date(key, date):
    """the date, within two days of `date`, whose engine key is `key` (the feria a Memoria at Lauds or Vespers belongs to)"""
    import datetime as _dt
    d0 = _dt.date.fromisoformat(date)
    for dd in (0, 1, -1):
        d = (d0 + _dt.timedelta(days=dd)).isoformat()
        if (eng(d) or {}).get('key') == key: return d
    return None

def sunday_mem(date, hour, key):
    """(Claude, 17 Dec 2026) the Memoria of a Sunday after the Octave of Trinity at a feast: its Ant. ad Benedictus / ad Magnificat and
    Oratio as tempora24 locates them (f1c); the versicles of the Psalter for those Sundays: Lauds "V. Dóminus regnávit. R. Decórem
    índuit." under "DOMINICIS AB OCTAVA EPIPHANIÆ AD SEPTUAGES. ET AB OCTAVA TRINITATIS AD ADVENTUM" (p. 17, pdf 95); II Vespers
    "V. Dirigátur" under "AB OCTAVA EPIPHANIÆ AD QUADRAGESIMAM ET AB OCTAVA TRINITATIS AD ADVENTUM" (pdf 120-121); at the
    Saturday's Vespers (I Vespers of the Sunday) the pieces of tempora24.sunday_v1"""
    import tempora24 as TZ, datetime as _dt
    d0 = _dt.date.fromisoformat(date)       # the Sunday itself, or the Saturday before it (its I Vespers); the engine's key of an impeded Sunday is the feast's
    sd = date if d0.weekday() == 6 else ((d0 + _dt.timedelta(days=1)).isoformat() if d0.weekday() == 5 and hour == 'vesp' else None)
    if not sd: return None
    try:
        if hour == 'vesp' and sd != date:
            psal, VO = TZ.sunday_v1(date); ant, V, ora = VO['magn'], VO['V'], VO['oratio']
        else:
            su = TZ.sunday_units(_dt.date.fromisoformat(sd))
            if hour == 'laud':
                L = SEC[('dom', 'laud2')]; h = A.first(L, r'^DOMINICIS AB OCTAVA EPIPHANIÆ AD SEPTUAGES\. ET AB OCTAVA TRINITATIS AD ADVENTUM')
                vb = A.first(L[L.index(h):], r'^V\. Dóminus regnávit\. R\. Decórem índuit\.'); ant = su['bened']
            else:
                L = SEC[('dom', 'vesp')]; h = A.first(L, r'^AB OCTAVA EPIPHANIÆ AD QUADRAGESIMAM ET AB OCTAVA TRINITATIS AD ADVENTUM')
                vb = A.first(L[L.index(h):], r'^V\. Dirigátur Dómine'); ant = su['magn']
            if vb is None: return None
            V = P([vb['t']], [vb['pg']], note='"%s" (%s)' % (h['t'].rstrip(':'), cite([h['pg']], False))); ora = su['oratio']
    except (TZ.NotHandled, SystemExit, KeyError, ValueError): return None
    return {'title': 'Dominicæ', 'own': (ant, V), 'oratio': ora, 'hour': hour}

LOST384 = ('"tunc aliqua die hebdomadæ ante Septuagesimam, quæ juxta § VII num. 2 Rubricarum Generalium pro legenda Homilia Dominicali vacat, dicantur Oratio, Homilia et Antiphonæ ad '
           'Benedictus et Magnificat Dominicæ, quæ resumi non potest, vel saltem fiat Memoria ejusdem Dominicæ, de qua lecta est Homilia" (p. 384, pdf 462, read on the page image 22 Dec 2026)')
def lost_sunday(date):
    """the number (roman) of the Sunday after the Octave of the Epiphany whose Homily is read on this weekday before Septuagesima (js/orank.js lostEpi), or None"""
    for m in ((eng(date) or {}).get('laudes') or {}).get('memoriae', []):
        x = re.match(r'^Dominica ([IV]+) post Octavam Epiphaniæ$', str(m.get('title')))
        if x: return x.group(1)
def lost_sunday_mem(date, hour, rom):
    """its Memoria: "per Ant. ad Benedictus et Magnificat et Orationem illius Dominicæ proprias" (p. 385, pdf 463), with the versicles of the Psalter for that season"""
    import tempora24 as TZ
    bl = TZ.epi_blocks(TZ.ROM.index(rom)); tail = TZ.split_noct(bl)['n3']; ora = piece_oratio(tail)
    if hour == 'laud':
        ant = piece_after(tail, r'^Ad Benedictus'); L = SEC[('dom', 'laud2')]; h = A.first(L, r'^DOMINICIS AB OCTAVA EPIPHANIÆ AD SEPTUAGES\. ET AB OCTAVA TRINITATIS AD ADVENTUM')
        vb = A.first(L[L.index(h):], r'^V\. Dóminus regnávit\. R\. Decórem índuit\.')
    else:
        ant = piece_after(tail, r'^Ad Magnificat'); L = SEC[('dom', 'vesp')]; h = A.first(L, r'^AB OCTAVA EPIPHANIÆ AD QUADRAGESIMAM ET AB OCTAVA TRINITATIS AD ADVENTUM')
        vb = A.first(L[L.index(h):], r'^V\. Dirigátur Dómine')
    if not (ant and ora and vb): raise SystemExit('%s: the Memoria of Dominica %s post Oct. Epiph.' % (date, rom))
    return {'title': 'Dominicæ %s post Octavam Epiphaniæ' % rom, 'own': (ant, P([vb['t']], [vb['pg']], note='"%s" (%s)' % (h['t'].rstrip(':'), cite([h['pg']], False)))), 'oratio': ora, 'hour': hour, 'note': LOST384}
def dom_homily(date):
    """the III Nocturn of an Office of nine lessons on which a Sunday's Homily is read: its three lessons "cum suis propriis Responsoriis" (§ VII.3-4, p. [20], pdf 39), those
    of the III Nocturn of the Historia, the ninth its own ("Honor, virtus" is said only "quando de Dominica agitur", p. 393-394, pdf 471-472; Ordo S.O.P. 1944, 14 Nov.: "Hom. Dom.
    præc. (IV. P. O. E.) cum RR. III Noct. Dom. 1-æ Nov. (R. IX Laudábilis.)")"""
    import tempora24 as TZ
    rom = lost_sunday(date)
    if not rom: return TZ.displaced_homily(date) if eng(date).get('season') not in SEPT and eng(date).get('resumedSunday') else None          # a Sunday after the Octave of Trinity impeded in its own week
    n = LOST384 + '; § VII.3-4 (p. [20], pdf 39): "In Festis novem Lectionum erit tunc Lectio VII, VIII et IX de Homilia dominicali ... semper dicatur cum suis propriis Responsoriis"'
    L3 = nlessons(TZ.split_noct(TZ.epi_blocks(TZ.ROM.index(rom)))['n3'], 7); RS = nresps(sun_unit('Epi2')[0]['n3'], 7)
    return [noted(L3[k], n) for k in range(3)], {7 + k: noted(RS[7 + k], 'the Historia Dómine ne in ira of the Sundays after the Octave of the Epiphany (p. 384, pdf 462): ' + n) for k in range(3)}

LENT_VIII = ('§ VIII.1 (p. [20], pdf 40; image 17 Dec): "In Totis Duplicibus communibus et infra ... quæ incidunt in Ferias majores propriam '
             'Homiliam habentes, semper dicenda erit Homilia Feriæ cum suis Responsoriis ferialibus"; § VII.3: "In Festis novem Lectionum erit '
             'tunc Lectio VII, VIII et IX de Homilia"')
def lent_homily(date):
    """(Claude, 17 Dec 2026) the III Nocturn of a Double or Semidouble in Lent weeks I-IV: the occurring feria's three lessons
    (its Gospel and Homily) as Lectio vii-ix, with the ferial responsories: the Sunday's Historia divided by § IX (Mon/Thu the
    first three, Tue/Fri the middle three, Wed/Sat the last three), as season24 builds the feria itself"""
    import season24 as SZ
    d_ = datetime.date.fromisoformat(date)
    if 43 <= (SZ.easter(d_.year) - d_).days <= 46:        # Ash Wednesday to the Saturday: "Responsoria j Nocturni Dominicæ præced." (p. 459, pdf 537), "ij Nocturni" (p. 461, pdf 539), "ut in Feria iv præcedenti" (p. 462, pdf 540)
        f = wd(date); T = seg(*ASHSEG[f]); L = SZ.feria_lessons(T)
        if f in ('f4', 'sab'): R = nresps(seg(*ASHSEG['f4']), 1); cu = None if f == 'f4' else A.first(T, r'^Responsoria ut in Feria iv')
        else: R0 = sun_resps('5a'); k = {'f5': 0, 'f6': 3}[f]; R = {n: R0[n + k] for n in (1, 2, 3)}; cu = A.first(T, r'^Responsoria ij? Nocturni' if f == 'f6' else r'^Responsoria j Nocturni')
        n_ = ('"%s" (%s); ' % (cu['t'], cite([cu['pg']], False)) if cu else '') + LENT_VIII
        return [noted(L[n], LENT_VIII) for n in range(3)], {7 + n: noted(R[n + 1], n_) for n in range(3)}
    w, f = SZ.lent_unit(date)
    if not 1 <= w <= 5: raise SystemExit('%s: Lent week %d' % (date, w))
    L = SZ.feria_lessons(SZ.lent_feria(w, f))
    RS = SZ.sunday_resps(SZ.lent_sunday(w))
    base = {'f2': 1, 'f5': 1, 'f3': 4, 'f6': 4, 'f4': 7, 'sab': 7, 'f7': 7}[f]
    L3 = [noted(L[n], LENT_VIII) for n in range(3)]
    R3 = {7 + n: noted(RS[base + n], 'the ferial responsory (§ IX.1, p. [20]-[21]): ' + LENT_VIII[:60] + '...') for n in range(3)}
    if w == 5:          # Passion week
        for n, p in list(R3.items()):
            m = re.match(r'^(.* — )([^—]*?\.) R\. ([^—]*?\.)$', p['l'][0])
            if m: R3[n] = noted(dict(p, l=[m.group(1) + m.group(2) + ' — Glória. — ' + m.group(2) + (' R. ' + m.group(3) if eng(date)['cls'] in ('SD', 'S') else '')]), PASSGP)
    return L3, R3
# rub54 no. 22, the page seen on the image 22 Dec 2026: 17 and 20 March 2027 had the whole responsory again without the Glória Patri, as the Sunday and the ferias have it
PASSGP = ('"Quoties R. iij vel vj aut ix, ad Homiliam Feriæ in Festis Sanctorum recitanda sint, dicuntur cum Glória Patri, post quod resumitur altera tantum pars Responsorii; qua finita in Semiduplicibus et Simplicibus, repetitur integrum R. '
          'usque ad V." (p. 513, pdf 591)')

def lent_key_date(key, date):
    """the date of a Lent feria by the engine's key: Quad1m ... Quad6s (the Monday of the first week = Easter - 41), 5aw ... 5as (Ash
    Wednesday to the Saturday)"""
    import season24 as SZ
    es = SZ.easter(int(date[:4])); D_ = datetime.timedelta
    m = re.match(r'^Quad(\d)([mtwhfs])$', key or '')
    if m: return (es - D_(days=42) + D_(days=7 * (int(m.group(1)) - 1) + 1 + 'mtwhfs'.index(m.group(2)))).isoformat()
    m = re.match(r'^5a([whfs])$', key or '')
    if m: return (es - D_(days=46) + D_(days='whfs'.index(m.group(1)))).isoformat()
    return None
ASHSEG = {'f4': (533, 537, r'^FERIA IV CINERUM', r'^FERIA QUINTA'), 'f5': (537, 538, r'^FERIA QUINTA', r'^FERIA SEXTA'), 'f6': (538, 539, r'^FERIA SEXTA', r'^SABBATO'),
          'sab': (539, 540, r'^SABBATO', r'^AD VESPERAS')}
def lent_feria_mem(date, hour):
    """the Memoria of a Lent feria (from Ash Wednesday to the Saturday before Palm Sunday) at Lauds or Vespers of a feast: the feria's
    antiphon at the Benedictus or Magnificat, the versicle of its Hour and its own prayer (the Lauds prayer; at Vespers the prayer
    printed for Vespers, p. 457: "ad Vesperas autem dicantur propriæ"). Versicles: Ash week those of Ash Wednesday ("Ordo hujus Feriæ
    servetur usque ad Vesperas proximi Sabbati exclusive", p. 459, pdf 537; "Si Vesperæ de Feria non fuerint, fiet de ea Memoria per
    Ant. Thesaurizáte, V. Dirigátur, et Orationem Inclinántes se"); weeks I-IV p. 470; Passion week the Psalter's"""
    import season24 as SZ
    d = datetime.date.fromisoformat(date); es = SZ.easter(d.year); n = (es - d).days
    if 43 <= n <= 46:
        f = wd(date)
        if f == 'sab' and hour != 'laud': return None
        T = seg(*ASHSEG[f]); W = seg(*ASHSEG['f4']); ol = [k for k, b in enumerate(T) if re.match(r'^(Orémus )?Oratio$', re.sub(r'\s+', ' ', b['t'].strip()))]
        OR = [P([join_blocks(run_on(T, k + 1))], [T[k]['pg'], T[k + 1]['pg']]) for k in ol]
        if len(OR) != (1 if f == 'sab' else 2): raise SystemExit('%s: %d prayers printed with the feria' % (date, len(OR)))
        if hour == 'laud': vs = next(b for b in W if 'V. In matutínis' in b['t']); vt = vs['t'][vs['t'].index('V. In'):]; ant = piece_after(T, r'^Ad Benedictus'); orr = OR[0]
        else: vs = A.first(W, r'^V\. Dirigátur'); vt = vs['t']; ant = piece_after(T, r'^Ad Magnificat'); orr = OR[1]
        r_ = A.first(W, r'^¶ Ordo hujus Feriæ') if f != 'f4' else A.first(W, r'^¶ Si Vesperæ de Feria')
        V = P([vt], [vs['pg']], note='"%s" (%s)' % (r_['t'].lstrip('¶ '), cite([r_['pg']], False)))
        return {'title': 'Feriæ', 'own': (ant, V), 'oratio': noted(orr, 'the prayer printed with the feria'), 'hour': hour}
    w, f = SZ.lent_unit(date)
    if not 1 <= w <= 5: return None
    T = SZ.lent_feria(w, f); OR = SZ.orationes(T)
    if f == 'sab' and hour != 'laud': return None
    if len(OR) != 2 and not (f == 'sab' and OR): return None
    if hour == 'laud':
        if w == 5: vs = A.first(SZ.psec(('f2', 'laud2'), r'^A DOMINICA IN PASSIONE AD CENAM', r'^MODUS DICENDI'), r'^V\.?\s'); q = 'the versicle of Lauds "A DOMINICA IN PASSIONE AD CENAM DOMINI" (Psalter)'
        else: vs = A.first(SZ.psec(('f2', 'laud2'), r'^A DOMINICA I QUADRAG', r'^A DOMINICA IN PASSIONE'), r'^V\. Scuto'); q = 'the versicle of the Hour in Lent (p. 470, pdf 548)'
        ant = piece_after(T, r'^Ad Benedictus'); orr = noted(OR[0], 'the prayer printed with the feria')
    else:
        if w == 5: vs = A.first(SZ.psec(('f2', 'vesp'), r'^A FERIA II POST DOMINICAM IN PASSION', r'^(TEMPORE|AB |A |MODUS)'), r'^V\. Eripe me'); q = 'the versicle of Vespers "A FERIA II POST DOMINICAM IN PASSIONE" (Psalter)'
        else: vs = A.first(SZ.psec(('f2', 'vesp'), r'^A FERIA II POST DOMINICAM I QUADRAG', r'^A FERIA II POST DOMINICAM IN PASSION'), r'^V\. Angelis suis'); q = 'the versicle of the Hour in Lent (p. 470, pdf 548)'
        ant = piece_after(T, r'^Ad Magnificat'); orr = noted(OR[1], 'the Vespers prayer printed with the feria (p. 457, pdf 535)')
    if vs is None or ant is None: return None
    return {'title': 'Feriæ', 'own': (ant, P([re.sub(r'^V\s', 'V. ', vs['t'])], [vs['pg']], note=q)), 'oratio': orr, 'hour': hour}

def auto_mem_own(m, date, hour):
    """(Claude, 17 Dec 2026) the Memoria of a feast with its own Office (not from a Common): the Ant. ad Benedictus and the V. of its
    own Lauds, or the Ant. ad Magnificat and the V. of its own I or II Vespers, as its entry prints them, with its prayer (the
    head's Oratio, else the one printed at its I Vespers). Only when that Hour's antiphon and versicle are both printed in the
    entry; otherwise None (left "in præparatione")"""
    k = m.get('key')
    if not k or m.get('kind') not in ('feast', 'praecedentis', 'sequentis') or in_jan({'date': date}): return None
    if (eng(date) or {}).get('season') == 'pasch': return None
    lab = label_of(k, m.get('title') or '')
    if not lab: return None
    head = ' '.join(b[2] for b in lix()[lab]['blocks'][:4] if b[0] in ('title', 'heading', 'rank'))
    if not same_saint(m.get('title'), head, k, lab): return None
    try:
        u = parts(unit_blocks(lab)); h = proper_head(u['head'])
    except (NotHandled, SystemExit, KeyError, IndexError): return None
    if hour == 'laud': part, rx = 'laud', r'^Ad Benedictus'
    else:
        kd = eng_key_date(k, date)
        part = 'v2' if (kd == date or m['kind'] == 'praecedentis') else 'v1'; rx = r'^Ad Magnificat'
    bl = u.get(part) or []
    a = piece_after(bl, rx); v = piece_after(bl, r'^V\. ') if hour == 'laud' else v_vesp(bl)          # (not the verse of the responsory: S. Hyacinthi, p. 1520, pdf 1596, 16 Aug.; 22 Dec 2026)
    if part == 'v2' and not (a and v):        # "Ad Magnificat vel ad Memoriam in ij Vesperis Ant. ..." | "V. Lætámini in Dómino, ut in j Vesperis." (pdf 1175)
        ub = unit_blocks(lab); i = find(ub, r'^Ad Magnificat vel ad Memoriam in ij Vesperis')
        if i is not None:
            a = piece_after(ub, r'^Ad Magnificat vel ad Memoriam in ij Vesperis'); a = dict(a, l=[re.sub(r'^Ad Magnificat vel ad Memoriam in ij Vesperis', 'Ad Magnificat', a['l'][0])])
            v = piece_after(ub[i:], r'^V\. '); cu = re.match(r'^V\. (.*?),? ut in j Vesperis', v['l'][0]) if v else None
            if cu:
                v = piece_after(u.get('v1') or [], r'^V\.? ' + re.escape(cu.group(1).split()[0]))
                if v: v = dict(v, l=[re.sub(r'^V\.? ', 'V. ', v['l'][0])])
    if not (a and v): return None
    if re.search(r'\bN\.', a['l'][0] + v['l'][0]): return None
    ora = h.get('oratio') or (piece_oratio(u['v1']) if u.get('v1') else None)
    if not ora: return None
    where = {'laud': 'its own Lauds', 'v1': 'its own I Vespers', 'v2': 'its own II Vespers'}[part]
    if k == 'S0524':          # the Translation of S. Dominic after Paschaltide (23 May 2027, II Vespers of the Trinity): "POST TRINITATEM omnia ut in Festo præcipuo, die 4 Augusti ... Ad Magnificat Ant.
        # Magne Pater sancte Domínice ... et hic semper nos pie réspice." (p. 1304, pdf 1382, seen on the page image 22 Dec 2026): without Allelúia (seasons in which this function works are never Paschaltide)
        a, v = (dict(z, l=[re.sub(r',? allelúia(?=\.)', '', z['l'][0])] + z['l'][1:]) for z in (a, v)); where += '; "POST TRINITATEM omnia ut in Festo præcipuo, die 4 Augusti" (p. 1304, pdf 1382): without Allelúia'
    return {'title': full_title(m['title']), 'own': (noted(a, 'the feast\'s entry, ' + where), noted(v, 'the feast\'s entry, ' + where)), 'oratio': ora, 'hour': part}

def auto_mem_printed(m, date, hour):
    """(Claude, 17 Dec 2026) a Memoria the engine names without a feast key: a Saint only commemorated, whose prayer is printed
    with the feast of his day ("In j Vesperis et Laudibus Memoria S. N." | Oratio | text, read by proper_head). The antiphon and
    versicle are the Common's that its title names (as auto_mem); None (left "in præparatione") when the entry, the prayer or the
    Common cannot be read for certain"""
    if m.get('key') or m.get('kind') != 'memoria' or in_jan({'date': date}): return None
    if (eng(date) or {}).get('season') == 'pasch': return None
    import datetime as _dt
    d0 = _dt.date.fromisoformat(date); hits = []
    for dd in (0, 1, -1):
        md = (d0 + _dt.timedelta(days=dd)).isoformat()[5:]
        for n in sorted(lix()):
            if not n.startswith(md): continue
            try: h = proper_head(parts(unit_blocks(n))['head'])
            except (NotHandled, SystemExit, KeyError, IndexError): continue
            hm = h['mems']
            if not any(_words(full_title(x['title'])) - QUAL == _words(full_title(m['title'])) - QUAL for x in hm):          # printed after the Lauds ("In Laudibus Memoria SS. Processi et Martiniani Martyrum", p. 1402)
                try: hm = hm + [x for x in proper_head(unit_blocks(n))['mems'] if x['title'] not in {y['title'] for y in hm}]
                except (NotHandled, SystemExit, KeyError, IndexError): pass
            for x in hm:
                a_, b_ = plainl(x['title'])[:12], plainl(m['title'])[:12]
                w_ = (_words(full_title(x['title'])) - QUAL, _words(full_title(m['title'])) - QUAL)
                n1_, n2_ = (re.match(r'^(S|B)\. (\S+) (?=\S)', z['title']) for z in (x, m))
                if a_ and (a_ in plainl(m['title']) or b_ in plainl(x['title']) or (w_[0] and w_[0] == w_[1]) or (n1_ and n2_ and plainl(n1_.group(0)) == plainl(n2_.group(0)) and fam_of_title(full_title(x['title'])) == fam_of_title(full_title(m['title'])))): hits.append((md, n, x))          # "S. Germani Antissiodoren. Episcopi et Confessoris" (p. 1458)
            head = ' '.join(b[2] for b in lix()[n]['blocks'][:4] if b[0] in ('title', 'heading', 'rank'))
            if 'oratio' in h and any(b[0] == 'commemoration' and re.match(r'Memoria\b', b[2]) for b in lix()[n]['blocks'][:3]) and _words(full_title(m['title'])) - QUAL <= _words(head):
                hits.append((md, n, {'title': m['title'], 'oratio': h['oratio'], 'rub': P([re.sub(r'\s+', ' ', head)], [h['oratio']['pg'][0]])}))
        if hits: break
    if not hits and m['title'] in MEMP:
        pg_, rx_, rub_ = MEMP[m['title']]; b_, i_ = _oct_line(pg_, rx_); hits = [(date[5:], None, {'title': m['title'], 'oratio': P([b_[i_]['t']], [pg_]), 'rub': P([rub_], [pg_])})]
    if len(hits) != 1: return None
    md, n, x = hits[0]
    tf = fam_of_title(full_title(m['title']))
    plural = bool(re.match(r'(SS|BB)\.', m['title']))
    if FFAM.get(tf) not in FAM or (tf == 'PM') != plural: return None      # several Saints: only the Common of several Martyrs is set up
    hr = 'laud' if hour == 'laud' else ('v2' if md == date[5:] else 'v1')
    return {'title': full_title(m['title']), 'fam': FFAM[tf], 'hour': hr, 'names': None, 'nameless': True,
            'oratio': noted(x['oratio'], '"%s" (%s)' % (x['rub']['l'][0], cite(x['rub']['pg'], False)))}

# ------------------------------------------------------------------ the Memoriae of the Octaves (Claude, 17 Dec 2026)
# Each feast prints, after its II Vespers, "PER OCTAVAM ... Ad (Benedictus vel ad) Memoriam in Laudibus Ant. | V. | Oratio" and "Ad (Magnificat
# vel ad) Memoriam in Vesperis ...": (page, the antiphon's line) for Lauds and Vespers; the prayer is the one the line "Oratio N., ut in
# Laudibus Festi" names, read at its own page. The Octaves "Per Octavam ... reliqua ut in Festo" (Trinity p. 734: "per Ant. V. et
# Orationem ut in Festo pag. 712 et pag. 713"; Immaculate Conception p. 991) take the antiphon and V. of the feast's Lauds and II Vespers
OCTM = {
    'S0624': ('de Octava Nativitatis S. Joannis Baptistæ', (1431, r'^Ad Benedictus vel ad Memoriam'), (1431, r'^Ad Magnificat vel ad Memoriam'), (1435, r'^Deus, qui præséntem diem')),
    'S0629': ('de Octava SS. Petri et Pauli Apostolorum', (1446, r'^Ad Benedictus vel ad Memoriam'), (1446, r'^Ad Magnificat vel ad Memoriam'), (1446, r'^Deus, qui hodiérnam diem')),
    'S0804': ('de Octava S. P. N. Dominici', (1553, r'^Ad Memoriam in Laudibus'), (1553, r'^Ad Memoriam in Vesperis'), (1581, r'^Deus, qui Ecclésiam tuam')),
    'S0815': ('de Octava Assumptionis B. Mariæ V.', (1593, r'^Ad Memoriam in Laudibus'), (1593, r'^Ad Memoriam in Vesperis'), (1592, r'^Veneránda nobis')),
    'S1007': ('de Octava SS. Rosarii B. M. V.', (1729, r'^Ad Memoriam in Laudibus'), (1729, r'^Ad Memoriam in Vesperis'), (1721, r'^Deus,? cujus Unigénitus')),
    'S1101': ('de Octava Omnium Sanctorum', (1825, r'^Ad Memoriam in Laudibus'), (1826, r'^Ad Memoriam in Vesperis'), (1826, r'^Omnípotens sempitérne Deus, qui nos')),
    'S1208': ('de Octava Conceptionis Immaculatæ B. Mariæ V.', (1064, r'^Ad Benedictus'), (1065, r'^Ad Magnificat'), (1057, r'^Deus, qui Unigéniti tui')),
    'Dedicatio': ('de Octava Dedicationis propriæ Ecclesiæ', (1925, r'^Ad Benedictus'), (1924, r'^Ad Magnificat'), (1925, r'^Deus, qui nobis per s[ií]ngulos')),
    'Pent1': ('de Octava SS. Trinitatis', (792, r'^Ad Benedictus'), (793, r'^Ad Magnificat'), (792, r'^Omnípotens sempitérne Deus, qui dedísti')),
    'CorpusChristi': ('de Octava SS. Corporis Christi', (811, r'^Ad Benedictus vel'), (811, r'^Ad Magnificat'), (807, r'^Deus, qui nobis sub')),
}
MEMP = {'S. Saturnini Ep. et Mart.': (1036, r'^Deus, qui nos beáti Saturníni', 'In Laudibus Memoria S. Saturnini Mart.')}          # printed with the Vigil of S. Andrew, which has no label
def _oct_line(pg, rx, after=3):
    bl = blocks(pg, pg + 1); i = find(bl, rx)
    if i is None: raise SystemExit('Octave: no %r on pdf %d' % (rx, pg))
    return bl, i
# Memoriae printed whole with the feast of the day: (title, the date's month-day, Hour) -> (title of the Memoria, (pdf, its antiphon's line), (pdf, its prayer's line))
MEMX = {
    ('SS. Petri et Pauli Apostolorum', '06-30', 'laud'): ('S. Petri Apostoli', (1452, r'^Ant\. Petre amas me'), (1452, r'^Deus, qui beáto Petro Apóstolo')),          # p. 1374: "Fiat Memoria S. Petri ... Deinde fiat Memoria de S. Joanne Baptista"
    ('Nativitas S. Joannis Baptistæ', '06-30', 'laud'): ('S. Joannis Baptistæ', (1452, r'^Ant\. Tu puer Prophéta'), (1452, r'^Deus, qui præséntem')),
    ('S. Mariæ ad Nives', '08-04', 'vesp'): ('S. Mariæ ad Nives', (1552, r'^Ad Memoriam S\. Mariæ ad Nives'), (1553, r'^Supplicatiónem servórum')),
    ('S. Mariæ ad Nives', '08-05', 'vesp'): ('S. Mariæ ad Nives', (1555, r'^Ad Memoriam S\. Mariæ ad Nives'), (1555, r'^Supplicatiónem servórum')),
    ('Nativitas S. Joannis Baptistæ', '06-28', 'laud'): ('S. Joannis', (1438, r'^Ant\. Tu puer Prophéta'), (1438, r'^Deus, qui præséntem')),
    ('Inventio Corporis S. Stephani Protomartyris', '08-02', 'vesp'): ('Inventionis S. Stephani Protomartyris', (1544, r'^Ant\. Osténdit sanctus Gamáliel'), (1544, r'^Da nobis, quæsumus Dómine, imitári')),
    ('Inventio Corporis S. Stephani Protomartyris', '08-03', 'laud'): ('Inventionis S. Stephani Protomartyris', (1545, r'^Ant\. Ex odóris'), (1544, r'^Da nobis, quæsumus Dómine, imitári')),
    ('SS. Vedasti et Amandi Epp. et Confessorum', '02-05', 'vesp'): ('SS. Vedasti et Amandi Episcoporum et Conf.', (1154, r'^Ant\. Fulgébunt justi'), (1154, r'^Deus, qui nos sanctórum Confessórum')),
    ('SS. Vedasti et Amandi Epp. et Confessorum', '02-06', 'laud'): ('SS. Vedasti et Amandi Episcoporum et Conf.', (1154, r'^Ant\. Sint lumbi vestri'), (1154, r'^Deus, qui nos sanctórum Confessórum')),
    ('Decollatio S. Joannis Baptistæ', '08-28', 'vesp'): ('Decollationis S. Joannis Baptistæ', (1628, r'^Ad Memoriam Ant\.'), (1628, r'^Sancti Joánnis')),
    ('Decollatio S. Joannis Baptistæ', '08-29', 'laud'): ('Decollationis S. Joannis Baptistæ', (1632, r'^Ad Benedictus'), (1628, r'^Sancti Joánnis'), (1950, r'^V\. Coróna áurea')),
    ('Decollatio S. Joannis Baptistæ', '08-29', 'vesp'): ('Decollationis S. Joannis Baptistæ', (1632, r'^Ad Memoriam Ant\.'), (1628, r'^Sancti Joánnis'), (1628, r'^V\. Glória et honóre')),
    ('S. Sabinæ Mart.', '08-29', 'laud'): ('S. Sabinæ Martyris', (1632, r'^In Laudibus ad Memoriam S\. Sabinæ'), (1632, r'^Deus, qui inter cétera')),
    ('Exaltatio S. Crucis', '09-14', 'vesp'): ('Exaltationis S. Crucis', (1673, r'^Ad Memoriam Ant\.'), (1673, r'^Deus, qui nos hodiérna'), (1663, r'^V\. Hoc signum Crucis')),
    ('Commemoratio S. P. N. Dominici in Suriano', '09-24', 'vesp'): ('S. P. N. Dominici in Suriano', (1546, r'^Ad Magnificat Ant\. Magne Pater'), (1546, r'^Deus, qui Ecclésiam')),
    ('S. Tiburtii Mart.', '08-11', 'laud'): ('S. Tiburtii Martyris', (1583, r'^Ant\. Inclytus Martyr Tibúrtius'), (1583, r'^Beáti Tibúrtii')),
    ('SS. Ursulæ et Sociarum VV. et MM.', '10-20', 'vesp'): ('SS. Ursulæ et Sociarum VV. et MM.', (1786, r'^Ant\. Gaudent in cælis'), (1787, r'^Da nobis, quæsumus Dómine Deus noster')),
    ('SS. Ursulæ et Sociarum VV. et MM.', '10-21', 'laud'): ('SS. Ursulæ et Sociarum VV. et MM.', (1788, r'^Ant\. Isti sunt Sancti'), (1787, r'^Da nobis, quæsumus Dómine Deus noster')),
    ('Octava S. Joannis Baptistæ', '07-01', 'laud'): ('diei Octavæ S. Joannis Baptistæ', (1466, r'^Ant\. Apértum est os'), (1467, r'^Deus, qui præséntem')),
    ('Octava S. Laurentii', '08-17', 'laud'): ('de die Octava S. Laurentii', (1602, r'^Ant\.? In cratícula'), (1602, r'^Da nobis, quæsumus')),
    ('Octava S. Augustini', '09-04', 'laud'): ('diei Octavæ S. Augustini', (1627, r'^Ad Benedictus'), (1622, r'^Adésto supplicatiónibus')),
    ('Octava S. Andreæ Apost.', '12-06', 'vesp'): ('de Octava S. Andreæ', (1054, r'^In j Vesperis post Memoriam de Adventu'), (1054, r'^Prótegat nos Dómine')),
    ('Octava S. Andreæ Apost.', '12-07', 'laud'): ('de Octava S. Andreæ', (1056, r'^Ant\. Concéde nobis hóminem justum'), (1054, r'^Prótegat nos Dómine')),
    ('Octava S. P. N. Dominici', '08-10', 'vesp'): ('de Octava die S. P. N. Dominici', (1581, r'^Ad Memoriam de Octava die S\. P\. N\.'), (1581, r'^Deus, qui Ecclésiam')),
    ('Octava Omnium Sanctorum', '11-07', 'vesp'): ('de Octava die Omnium Sanctorum', (1807, r'^Ad Magnificat'), (1826, r'^Omnípotens sempitérne Deus, qui nos')),
    ('Octava Omnium Sanctorum', '11-08', 'vesp'): ('de Octava die Omnium Sanctorum', (1839, r'^Ad Memoriam de Octava die'), (1840, r'^Omnípotens sempitérne')),
}
# Memoriae of feasts added after 1924, read on the page images of the 1962 Breviary (17 Dec 2026): title -> {Hour: (antiphon, versicle)}, prayer, page
MEM62 = {
    'B. M. V. omnium Gratiarum Mediatricis': ('B. M. V. omnium Gratiarum Mediatricis', {
        'laud': ('Absque tuo império non movébit quisquam manum aut pedem in omni terra.', 'V. Eia ergo, advocáta nostra. R. Misericórdes óculos tuos ad nos convérte.'),
        'vesp': ('Salus nostra in manu tua est; réspice nos tantum, et læti serviémus Regi Dómino.', 'V. Ora pro nobis, Mediátrix nostra potentíssima. R. Ut digni efficiámur promissiónibus Christi.')},
        'Dómine Iesu Christe, noster apud Patrem mediátor, qui beatíssimam Vírginem matrem tuam, matrem quoque nostram et apud te mediatrícem constitúere dignátus es: concéde propítius ut, quisquis ad te benefícia petitúrus accésserit, cuncta se per eam impetrásse lætétur: Qui vivis et regnas cum eódem Deo Patre.',
        'Brev. O.P. 1962, pars prior, pp. 1044-1046 (pdf 566-567), read on the page image (17 Dec 2026)', 'feast added after 1924, text from the 1962 Breviary (Joseph\'s ruling); printed there on 8 May with the Allelúia of Paschaltide, left out after Trinity'),
    'BB. Josephi, Melchioris Episcoporum O. P. et Sociorum MM.': ('BB. Iosephi, Melchioris Episcoporum O. P. et Sociorum Martyrum', {
        'laud': ('Isti sunt Sancti, qui pro Dei amóre minas hóminum contempsérunt: sancti Mártyres in regno cælórum exsúltant cum Angelis. O quam pretiósa est mors Sanctórum, qui assídue assístunt ante Dóminum, et ab ínvicem non sunt separáti!', 'V. Mirábilis Deus. R. In Sanctis suis.'), 'vesp': None},
        'Mártyrum tuórum nos, Dómine, Ioséphi, Melchióris et sociórum conféssio beáta commúniat; et fragilitáti nostræ subsídium dignánter exóret. Per.',
        'Brev. O.P. 1962, pars altera, pp. 640-641 (pdf 355), read on the page image (17 Dec 2026)', 'feast added after 1924, text from the 1962 Breviary (Joseph\'s ruling)'),
}
def mem62(m, date, hour):
    z = MEM62.get(m.get('title'))
    if not z: return None
    title, av, ora, src, why = z; q = av['laud' if hour == 'laud' else 'vesp']
    note = why + '; ' + src
    if q is None: a, v = fam_piece('PM', 'v1' if eng_key_date(m.get('key'), date) != date else 'v2')          # the 1962 page prints only the Memoria of Lauds: the Common of several Martyrs (1924) at Vespers
    else: a, v = P(['Ant. ' + q[0]], []), P([q[1]], [])
    return {'done': mem(title, a, v, P([ora], [], note='Oratio: ' + src), note=note)}
def mem_printed_whole(m, date, hour):
    if m.get('title') in MEM62: return mem62(m, date, hour)
    """a Memoria its own page prints whole (MEMX): antiphon, versicle and prayer as they stand there"""
    z = MEMX.get((m.get('title'), date[5:], hour))
    if not z: return None
    title, (pg, rx), O_ = z[:3]
    bl, i = _oct_line(pg, rx); rb = run_on(bl, i)
    ant = P([re.sub(r'^.*?Ant\.? ', 'Ant. ', join_blocks(rb))], [b['pg'] for b in rb])
    v = next((b for b in bl[i + 1:i + 5] if re.match(r'^V\. ', b['t'])), None) or next((b for b in reversed(bl[max(0, i - 3):i]) if re.match(r'^V\. ', b['t'])), None)
    if len(z) > 3: b3, j3 = _oct_line(*z[3]); v = dict(b3[j3], t=re.sub(r'^.*?(?=V\. )', '', b3[j3]['t']) if not b3[j3]['t'].startswith('V. ') else b3[j3]['t'])
    if v is None: raise SystemExit('%s: no versicle for the Memoria %s' % (date, title))
    b2, j = _oct_line(*O_); ro = run_on(b2, j)
    ro = ro[:next((n for n, b in enumerate(ro) if n and re.match(r'^(Ad Mem|Compl|PER OCT|AD |IN |Die \d|In (Laud|j Vesp|utrisque)|¶? ?Ad Horas)', b['t'])), len(ro))]
    ot_ = re.sub(r'\s+Deinde fiat Memoria de .{0,40}:$', '', join_blocks(ro))          # the rubric after the prayer, read into its block (30 June, p. 1374)
    return {'done': mem(title, ant, P([v['t']], [v['pg']]), P([ot_], [b['pg'] for b in ro]), note='printed whole with the day\'s Office')}
def oct_mem(m, date, hour):
    k = m.get('key'); octday = m.get('kind') == 'octday'
    if k == 'SCJ':          # "Memoria Octavæ cum Ant. Facta sunt, et V. Hauriétis, ut in festo"; "cum Ant. Ad Jesum autem, et V. Tóllite jugum, ut in festo" (Antiphonarium, supplement of 1948, p. 12**)
        u = parts(unit_blocks('SCJ')); q = u['laud' if hour == 'laud' else 'v2']; i = find(q, r'^Ad (Benedictus|Magnificat) Ant')
        v = next(b for b in reversed(q[:i]) if re.match(r'^V\. ', b['t'])); a = re.sub(r'^Ad \w+ Ant\.', 'Ant.', q[i]['t'])
        return {'done': mem('diei Octavæ SS. Cordis Jesu' if octday else 'de Octava SS. Cordis Jesu', P([a], [q[i]['pg']]), P([v['t']], [v['pg']]), piece_oratio(u['laud']), note=SCJAM)}
    if k not in OCTM or m.get('kind') not in ('octave', 'octday', 'sequentis', 'praecedentis'): return None
    nx = eng(next_date(date)) or {}
    if m['kind'] == 'sequentis' and hour != 'laud' and nx.get('key') == k and nx.get('kind') in ('feast', 'tfeast'): return None          # the feast itself begins, not its octave: its own I Vespers (31 Oct. 2027, All Saints: "Beáti estis Sancti Dei omnes", p. 1731, pdf 1807; rub54 no. 20, 22 Dec 2026)
    title, L_, V_, O_ = OCTM[k]
    note = None
    if octday:
        if k == 'S0815':        # "IN I VESPERIS Capitulum, Hymnus, V. et Antiphona ad Magnificat ut in j Vesperis Festi" (p. 1532, pdf 1608)
            if eng_key_is_next(date, k): V_ = (1587, r'^Ad Magnificat'); note = 'the octave day: "V. et Antiphona ad Magnificat ut in j Vesperis Festi" (p. 1532, pdf 1608)'
            else: V_ = (1593, r'^Ad Magnificat'); note = 'the octave day: the antiphon and V. of the Feast'
            L_ = (1592, r'^Ad Benedictus')
        elif k == 'S1007':      # "Ad Memoriam in utrisque Vesperis et Laudibus Antiphonæ, VV. et Oratio ut in Festo" (p. 1654, pdf 1730)
            V_ = (1722, r'^Ad Magnificat') if eng_key_is_next(date, k) else (1729, r'^Ad Magnificat'); L_ = (1728, r'^Ad Benedictus')
            note = '"Ad Memoriam in utrisque Vesperis et Laudibus Antiphonæ, VV. et Oratio ut in Festo" (p. 1654, pdf 1730)'
        elif k == 'S1101': note = 'the octave day: "reliqua ut in Festo" (p. 1759, pdf 1835); the Feast has at the Benedictus and the Magnificat the same antiphons, VV. and prayer as the Memoria of its octave (pdf 1819, 1825-1826)'
        else: return None
        title = title.replace('de Octava', 'diei Octavæ')
    pg, rx = L_ if hour == 'laud' else V_
    bl, i = _oct_line(pg, rx)
    rb = run_on(bl, i)
    ant = P([re.sub(r'^Ad .*?Ant\. ', 'Ant. ', join_blocks(rb))], [b['pg'] for b in rb])
    if k == 'Dedicatio' and 'ut supra' in ant['l'][0]: raise SystemExit('Dedicatio')
    v = next((b for b in bl[i + 1:i + 4] if re.match(r'^V\. ', b['t'])), None)
    if v is None: v = next((b for b in reversed(bl[max(0, i - 3):i]) if re.match(r'^V\. ', b['t'])), None)
    if k == 'Dedicatio' and hour != 'laud': v = next(b for b in blocks(1925, 1925) if b['t'].startswith('V. Domum tuam'))
    if k == 'CorpusChristi':
        z = blocks(807, 807) if hour == 'laud' else blocks(810, 810); v = next((b for b in z if b['t'].startswith('V. ')), None)
    if k == 'S0815' and hour == 'laud' and not octday and date.endswith('08-21'):
        v = next(b for b in blocks(1593, 1593) if 'ad Memoriam de Assumptione in Laudibus dicatur' in b['t'])
        v = dict(v, t=re.sub(r'^.*dicatur V\. ', 'V. ', v['t']).rstrip(')')); note = '"In festo S. Joannæ Franciscæ Viduæ, die 21 Augusti, ad Memoriam de Assumptione in Laudibus dicatur V. Speciósa" (p. 1517, pdf 1593)'
    if k == 'S0804' and hour == 'laud' and not octday and re.search(r'\bConf\.|\bConfess|\bAbb', (eng(date) or {}).get('title') or ''):          # 7 and 9 Aug. 2027
        w = next(b for b in blocks(1553, 1553) if b['t'].startswith('(Si de aliquo Confessore fiat Officium'))
        v = dict(w, t=re.sub(r'^.*dicatur V\. ', 'V. ', w['t']).rstrip(').') + '.'); note = '"(Si de aliquo Confessore fiat Officium, ad Memoriam de Octava S. P. Dominici in Laudibus dicatur V. Justus ut palma florébit in domo Dómini. R. Sicut cedrus Líbani multiplicábitur)" (p. 1477, pdf 1553, seen on the page image 22 Dec 2026)'
    if k == 'Pent1' and hour != 'laud': v = next((b for b in reversed(blocks(783, 783)) if b['t'].startswith('V. ')), None); note = '"V. ut in j Vesperis" (p. 717, pdf 793)'
    if k == 'S0815' and octday and hour != 'laud': v = next(b for b in blocks(1587, 1587) if b['t'].startswith('V. Exaltáta'))
    if k == 'S1007' and hour == 'laud' and 'Birgittæ' in str((eng(date) or {}).get('title')):
        v = A.first(blocks(1762, 1762), r'^V\. Speciósa facta es'); note = '"Si Festum S. Birgittæ in aliqua die infra Octavam SS. Rosarii contigerit, ad Memoriam de Octava SS. Rosarii in Laudibus dicitur: V. Speciósa" (p. 1686, pdf 1762)'
    if v is None: raise SystemExit('Octave %s: no versicle at pdf %d' % (k, pg))
    vt = re.sub(r'\s*T\. P\. Allelúia\.?', '', v['t']); ant['l'][0] = re.sub(r'\s*T\. P\. Allelúia(, allelúia)?\.?', '', ant['l'][0])
    b2, j = _oct_line(*O_); ro = run_on(b2, j)
    ro = ro[:next((n for n, b in enumerate(ro) if n and re.match(r'^(Ad Mem|Compl|PER OCT|AD )', b['t'])), len(ro))]
    o = P([join_blocks(ro)], [b['pg'] for b in ro])
    return {'done': mem(title, ant, P([vt], [v['pg']]), o, note=note)}
def eng_key_is_next(date, key):
    """True when `date`'s Vespers are the I Vespers of the octave day (the octave day is tomorrow: the day itself has no Memoria of it at Lauds)"""
    return not any(x.get('kind') == 'octday' and x.get('key') == key for x in (eng(date) or {}).get('laudes', {}).get('memoriae', []))

# ------------------------------------------------------------------ feasts of three lessons (h2d, 17 Dec 2026)
# § XII.7, p. [23] (pdf 43, read on the image): "In Officio ... in Festis trium Lectionum ... Ad Matutinum Invitatorium et Hymnus
# dicuntur de eodem Officio vel de eisdem Festis ... Psalmi cum suis Antiphonis et tertio Versiculo de Feria occurrenti, I et II
# Lectio cum suis Responsoriis de Feria vel Homilia occurrenti, III Lectio cum suo Responsorio de Officio vel Festo ...: ad Laudes et
# Vesperas Antiphonæ cum Psalmis semper de Feria; Capitulum, Hymnus, Versiculus et Antiphona ad Benedictus vel ad Magnificat cum
# Oratione aut ex Proprio, aut de Communi. Ad reliquas autem Horas omnia dicuntur ut supra de Festis Totis Duplicibus, Duplicibus et
# Simplicibus ordinatur." § XV.1-2, p. [25] (pdf 45, read on the image): "... Officium autem Festi a Capitulo incipiet, et
# terminabitur in Nona sequentis diei. In Completorio et in Prima dicantur Preces. In Nocturno tertium Responsorium erit III vel VI
# vel IX ex Communi respectivo secundum Ordinem Feriarum ... Te Deum semper omittatur". The Commons' own "IN FESTO TRIUM LECTIONUM"
# (CP p. 87*, pdf 1987; MP p. 52*-53*, pdf 1952; PM p. 71*, pdf 1971): its Invitatorium, "Psalmi et Antiphonæ feriales ad omnes
# Horas", "In Nocturno novem Psalmi cum suis Antiphonis et V. tertii Nocturni de Feria currenti. Lectio I et II cum suis R. de Feria
# currenti, III Lectio de Festo cum R. iij vel vj vel ix de Communi juxta ordinem Feriarum."
TRI = {'CP': (1987, 1987, r'^Invitatorium Regem Confessórum'), 'MP': (1952, 1953, r'^Invitatorium Regem Mártyrum'), 'PM': (1971, 1971, r'^Invitatorium Regem Mártyrum')}
TRI['VM'] = TRI['VNM'] = (2012, 2012, r'^Invitatorium Regem V[ií]r?ginum')          # p. 112* (pdf 2012); the Virgins not Martyrs: "Omnia fiant ut in Communi unius Virginis et Martyris"
def tri_parts(fam):
    a, b, rx = TRI[fam]
    bl = blocks(a, b)
    i = find(bl, rx)
    if i is None: raise SystemExit('the three-lesson Invitatory of %s not found' % fam)
    rule = next((x for x in bl[i:i + 6] if x['t'].startswith('In Nocturno novem Psalmi')), None)
    ps = next((x for x in bl[i:i + 6] if x['t'].startswith('Psalmi et Antiph')), None)
    if rule is None or ps is None: raise SystemExit('the three-lesson rule of %s not found' % fam)
    return bl[i], rule, ps

def auto3(key, e, lab, bl, u, h, tf, names, nq, title, pg, where):
    # in Septuagesima too: Lauds of the first place "in Festis quolibet anni tempore celebrandis" (p. 65, p. 119; pdf 143, 197)
    if e['season'] not in ('pent', 'epi', 'sept'): nh('a feast of three lessons outside the time per annum (Lauds of the feria by season): not set up (%s)' % where)
    if e['vesperae']['of'] != 'next' and not (e['vesperae']['of'] == 'none' and e['season'] == 'pent'): nh('a feast of three lessons whose Vespers are not of the following day (engine: %s): not set up' % e['vesperae']['of'])
    fam = FFAM.get(tf)
    if fam not in TRI: nh('a feast of three lessons of the Common %s: its three-lesson section is not set up (%s)' % (tf, where))
    if 'oratio' not in h: nh('no Oratio read at the head of the entry (%s)' % where)
    i = next((k for k, x in enumerate(bl) if re.match(r'^(\(.*\)\s*)?(Lectio|I ectio)\s+iij\b', x['t'])), None)
    if i is None: nh('the feast\'s Lectio iij not found (%s)' % where)
    if S.T62.get(lab, {}).get('names'): names = S.T62[lab]['names']
    a, b = pg
    kk = key + '@' + e['date'] if key in F or key in BIG else key
    F[kk] = dict(u=(a, b, None, None), bl=bl, fam=fam, three=True, III=None, natalis=None, title=title, names=names, auto=lab)
    FEAST_DATE[kk] = e['date'][5:]; _P[kk] = (u, h); AUTO_Q[kk] = [nq] if nq else []
    return ('F', where, kk)

def three_office(date, e, key):
    f = wd(date); fz = F[key]; fam = fz['fam']; C = FAM[fam](); fn = FAMNOTE[fam]
    u, h = proper(key)
    O = duplex_base(date, f, C, None)
    inv, rule, psr = tri_parts(fam)
    rn = '"%s" (%s)' % (rule['t'], cite([rule['pg']], False))
    O['laud_note'] = 'Lauds of the feria, I place: § XII.7 (p. [23]): "ad Laudes et Vesperas Antiphonæ cum Psalmis semper de Feria"; "%s" (%s)' % (psr['t'], cite([psr['pg']], False))
    O['prime_note'] = O['hour_note'] = '"%s" (%s); § XII.7 (p. [23])' % (psr['t'], cite([psr['pg']], False))
    O['names'] = fz['names']; O['oratio'] = h['oratio']
    O['inv'] = P([inv['t']], [inv['pg']], note='the Invitatory of the Office of three lessons of the %s (%s)' % (FAMLABEL.get(fam, fam), cite([inv['pg']], False)))
    O['hymn_mat'] = hymn_of(key, 'mat')
    L1, R1 = tempora_I(date, f)
    bl = fz['bl']
    i = next(k for k, x in enumerate(bl) if re.match(r'^(\(.*\)\s*)?(Lectio|I ectio)\s+iij\b', x['t']))
    L3 = lessons(bl[max(0, i - 3):])['iij']
    n3 = {'f2': 3, 'f5': 3, 'f3': 6, 'f6': 6, 'f4': 9, 'sab': 9}[f]
    O['three'] = dict(L=[L1[0], L1[1], noted(L3, 'the feast\'s own lesson')],
                      R=[R1[0], R1[1], noted(C['R'][n3], '%s; R. %s by the order of the ferias, § XV.1 (p. [25]): "tertium Responsorium erit III vel VI vel IX ex Communi respectivo secundum Ordinem Feriarum"; %s' % (fn, ROMN[n3], rn))],
                      rule=rn + '; § XII.7 (p. [23]): "Psalmi cum suis Antiphonis et tertio Versiculo de Feria occurrenti"')
    O['ante_laudes'] = head_v(u) or noted(C['ante_laudes'], fn)
    for k in ('laud_cap', 'laud_hymn', 'laud_V', 'bened'): O[k] = noted(C[k], fn)
    O['hours'] = {hk: {x: noted(C[hk][x] if C[hk][x] and not C[hk][x].get('cue') else (C['laud_cap'] if x == 'cap' else None), fn) for x in ('cap', 'rbr', 'V')} for hk in ('tert', 'sext', 'non')}
    O['pretiosa'] = 'regula395'
    O['questions'] = []
    if O['hymn_mat'].get('q'):
        O['questions'].append(('Matutinum', 'Hymnus', 'Iste Conféssor: is %s the day of the death of %s? The hymn begins otherwise "si ... non sit natalis ipsius" (p. 75*, pdf 1975); his lesson does not give the day. Shown as printed.' % (date, fz['title']), 'Brev. S.O.P. 1924, p. 75* (pdf 1975)'))
    O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud')
    return O

def matins3(day, O, e):
    H = 'Matutinum'; names = O.get('names'); f = wd(day.date); T = O['three']
    opening(day, H, e, matins=True)
    invitatory(day, O['inv'], names)
    hymn_add(day, H, O['hymn_mat'])
    n = 0
    if O.get('ccnoct'):
        ks_, a_, pg_, nt_, V_ = O['ccnoct']
        one_ant_psalms(day, H, ks_, a_, pg_ if isinstance(pg_, list) else [pg_], note=nt_); v_add(day, H, V_, names); n = 9
    for nn, (pss, V) in enumerate(feria_noct(f) if not O.get('ccnoct') else []):
        for k, a, apg in pss:
            la, en, pg, r = A.psalm_rows(k, a, apg)
            add(day, H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=('<h>Psalms</h>\n' if n == 0 else '') + en, note=T['rule'] if n == 0 else None)
            n += 1
        if nn == 2: v_add(day, H, noted(V, T['rule']), names)
    if n != 9: raise SystemExit('%s: %d psalms at Matins' % (day.date, n))
    A.pater_ante_lectionem(day, H)
    b6, seven, b89 = bened9()
    nn = {'f2': 0, 'f5': 0, 'f3': 1, 'f6': 1, 'f4': 2, 'sab': 2}[f]
    L, R = T['L'], T['R']
    hom = any(re.match(r'^(<r>(Homil|Léctio sancti Evang)|In illo témpore)', l) for l in L[0]['l'])
    br = A.first(S.blocks(468, 468), r'^¶ Hæc Benedictio et octo sequentes')
    for j in range(3):
        if hom or nn == 2: bt, bp = (seven[hom] if j == 0 else b89[j - 1])
        else: bt, bp = b6[3 * nn + j]
        if O.get('ben9'): bt, bp = O['ben9'][3 * nn + j]
        add(day, H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if j else '') + '%s\n<r>℟.</r> Amen.' % bt, [bp, br['pg']] + ([468] if j else []),
            note='p. 390 (pdf 468): "Quando autem dicuntur tantum tres Lectiones tunc etiam dicendæ sunt tantum tres Benedictiones juxta ordinem Nocturnorum. Tres namque primæ dicentur Feria ij et Feria v, tres secundæ Feria iij ..."' + ('; "Jube domne benedícere omnibus semper præmittitur Benedictionibus" (p. 390)' if j else ''))
        lines, tnote = lesson_text(L[j], names)
        add(day, H, '<h>Lectio %s</h>\n' % ROMN[j + 1] + '\n'.join(lines), L[j]['pg'], note='; '.join(x for x in (L[j].get('note'), tnote) if x) or None)
        add(day, H, '<h>Responsorium %s</h>\n' % ROMN[j + 1] + '\n'.join(A.resp_lines(subst(R[j]['l'][0], names))), R[j]['pg'], note=R[j].get('note'))
    # no Te Deum: § XV.2 (p. [25]): "Te Deum semper omittatur"; within an octave it is said (§ XXV.1)
    if T.get('tedeum'): add(day, H, *te_deum()[:2], note=T['tedeum'])
    if T.get('repeat'):
        r = R[2]; add(day, H, '<n>loco Cantici repetitur ultimum Responsorium usque ad Versum exclusive</n>\n' + A.resp_lines(subst(r['l'][0], names))[0], r['pg'], note=T['repeat'])


# ======================================================================== the days within an octave and the octave days (Claude, 17 Dec 2026)
# § XXV.1-2 (p. [29], pdf 49): "In diebus infra Octavam dicatur Officium, sicut § XII num. 7 de Festo 3 Lectionum notatum est ... duæ priores erunt de Feria currenti
# vel de Homilia Feriæ currentis ... cum suis semper Responsoriis ferialibus. Tertia Lectio ... cum III vel VI aut IX Responsorio Festi juxta ordinem Feriarum. Canticum
# Te Deum quotidie dicitur ... Ad Primam et Completorium dicuntur Preces"; "In primis Vesperis Octavæ diei, quæ a Capitulo sine Responsorio incipiunt ... Antiphona ad
# Magnificat ... ex primis Vesperis Festi, nisi sit alia specialiter posita: et similiter fiat pro secundis Vesperis. In Laudibus ad Benedictus Antiphona Festi. Reliqua
# omnia sicut § XII num. 6 pro Festis novem Lectionum"; § XXVI.1-2 (p. [30]): the solemn octaves likewise, without Preces, "Responsoria Horarum ... cum Alleluia".
# The books' own rubric: "Antiphonæ et Psalmi ad omnes Horas et V. Nocturni de Feria currenti; reliqua ut in Festo præter Lectiones" (pp. 991, 1355, 1849).
OCTIII = {   # the III lesson of each day within the octave: pages, heading of the day (by the date), end
    'S0624': {'06-25': (1431, 1431, r'^PRIMA DIE', r'^SECUNDA DIE')},
    'S1208': {'12-09': (1066, 1066, r'^PRIMA DIE', r'^SECUNDA DIE'), '12-10': (1066, 1067, r'^SECUNDA DIE', r'^TERTIA DIE'), '12-12': (1067, 1067, r'^TERTIA DIE', r'^QUARTA DIE'), '12-14': (1067, 1068, r'^QUARTA DIE', r'^Die 11 Dec')},
    'Dedicatio': {'10-%d' % (22 + n): (1925, 1927, r'^%s DIE' % w, r'^(%s DIE|IN OCTAVA)' % x) for n, (w, x) in enumerate([('PRIMA', 'SECUNDA'), ('SECUNDA', 'TERTIA'), ('TERTIA', 'QUARTA'), ('QUARTA', 'QUINTA'), ('QUINTA', 'SEXTA'), ('SEXTA', 'SEPTIMA')], 1)},
}
OCTDAY = {   # the octave day's own entry
    'S0629': (1479, 1483, r'^IN OCTAVA', r'^Die 7 Julii'), 'S0804': (1581, 1583, r'^Die (II|11) Augusti IN OCTAVA', r'^Die 12 Augusti'),
    'S1101': (1835, 1840, r'^(Die 8 Novembris|IN OCTAVA OMNIUM)', r'^Die 9 Novembris'), 'S1208': (1071, 1075, r'^Die 15 Decembris', r'^Die 16 Dec'),
    'Dedicatio': (1927, 1928, r'^IN OCTAVA DEDICATIONIS', r'^(TEMPORE PASCH|¶ Idem servetur|Laudes, Horæ)'),
}
OCTFEAST = {'S0624': '06-24', 'S0629': '06-29', 'S0804': '08-04', 'S1101': '11-01', 'S1208': '12-08', 'Dedicatio': '10-22', 'S0815': '08-15'}
DEDRBR = {   # the short responsories without Allelúia: the 1924 Breviary prints only those with it; Ordo 1944, 27 Oct.: "RR. Horarum sine Alleluja"; their form from the 1962 Breviary
    'tert': ('R. Domum tuam Dómine, * Decet sanctitúdo. Domum. V. In longitúdinem diérum. Decet. Glória. Domum.', 15, 542), 'sext': ('R. Hæc est domus Dómini * Fírmiter ædificáta. Hæc est. V. Bene fundáta est supra firmam petram. Fírmiter. Glória. Hæc est.', 16, 543),
    'non': ('R. Beáti qui hábitant * In domo tua Dómine. Beáti. V. In sǽcula sæculórum laudábunt te. In domo. Glória. Beáti.', 16, 543)}
def is_octoff(e):
    if e and e['cls'] in ('INOCT', 'OCTD') and e.get('octaveOf') in MOVOCT: return after_easter(e['date']) in {'Pent1': TRINF, 'CorpusChristi': list(CCF) + [67], 'SCJ': SCJF + (75,)}[e['octaveOf']]
    return bool(e) and e['cls'] in ('INOCT', 'OCTD') and e.get('octaveOf') in OCTFEAST and (e['cls'] == 'OCTD' and e['octaveOf'] in OCTDAY or e['cls'] == 'INOCT' and e['date'][5:] in OCTIII.get(e['octaveOf'], {}))
MOVOCT = {'Pent1': 56, 'CorpusChristi': 60, 'SCJ': 68}          # days after Easter
# ---- the Octave of the Sacred Heart (Claude, 17 Dec 2026). The 1924 book does not have it. The rules: Antiphonarium S.O.P. 1933, supplement of 1948, p. 12**
# (pdf 1221, read on the page image), and the Ordo S.O.P. 1944, 16-23 June (tools/ordo44), both Dominican. The proper lessons of the octave stood in a supplement to
# the Breviary that we do not have: Joseph's ruling (17 Dec 2026): the Feast's lessons are repeated, with a note.
SCJAM = 'Antiphonarium S.O.P. 1933, supplement of 1948, p. 12** (pdf 1221), read on the page image (17 Dec 2026)'
SCJOCT = '"Per Octavam SSmi Cordis, si de Octava faciendum est Officium, omnia ut in festo, servato modo Octavæ" (%s)' % SCJAM
SCJORDO = 'Ordo S.O.P. 1944, 19-23 June: "super 9 Ps. festi unica ant. ...; V. et Benedict. ex I Noct.; Lect. I et II de Script. curr.; Lect. III propr. cum RR. I Noct. festi; Dic. Te Deum; Ad Laudes (Ps. festivi) super omnes Ps. sola 1-a ant.; In Pret. Ev. festi"'
SCJDOM = '"Dominica infra Oct. SSmi Cordis Jesu: Omnia dicuntur ut in festo, præter sequentia" (%s)' % SCJAM
SCJREP = 'the proper lessons of the octave stood in a supplement to the Breviary that we do not have: the lessons of the Feast repeated (Joseph\'s ruling, 17 Dec 2026)'
SCJF = (69, 71, 72, 73, 74)          # the ferias within the octave: Saturday, Monday to Thursday; the octave day is the 75th day
def scj_nth(date):
    return {'f2': 0, 'f5': 0, 'f3': 1, 'f6': 1, 'f4': 2, 'sab': 2}[wd(date)]
def scj_sunday(kk, date):
    import tempora24 as TZ
    u_ = TZ.sunday_units(datetime.date.fromisoformat(date))
    BIG['SCJdom'] = dict(BIG[kk], md=date[5:], title='Dominica infra Octavam SS. Cordis Jesu'); u, h, fp = big_fp('SCJdom'); o = u_['oratio']
    fp['bened'] = noted(u_['bened'], '"Ad Bened. Ant. Quis ex vobis homo" (%s)' % SCJAM); fp['oratio'] = o; fp['ora'] = {'v1': o, 'laud': o, 'v2': o}
    fp['laud_V'] = P(['V. Memóriam fecit mirabílium suórum miserátor Dóminus. R. Escam dedit timéntibus se.'], [], note=SCJAM + ': "In Laudibus post Hymnum dicatur"')
    fp['v2'] = dict(fp['v2'], magn=noted(u_['magn'], '"Ad Magn. Ant. Quæ múlier" (%s)' % SCJAM), oratio=o, V=P(['V. Ego dixi: Dómine, miserére mei. R. Sana ánimam meam quia peccávi tibi.'], [], note=SCJAM + ': "In II Vesperis post Hymnum dicatur"'))
    return u_
def scj_day(date, e):
    fe, kk, OF = oct_feast('SCJ', date[:4]); f = wd(date)
    if e['kind'] == 'temporal':          # the Sunday: Ordo 1944, 18 June: "Lect. I et III Noct. de Dom.; II Noct. propr.; RR. trium Noct. de festo"; "In Pret. Ev. Dom."; "In Prima Ps. Deus in nomine"
        u_ = scj_sunday(kk, date); e2 = dict(e, key='SCJdom'); O = big_office(date, e2, 'SCJdom'); od = 'Ordo S.O.P. 1944, 18 June: "Lect. I et III Noct. de Dom.; II Noct. propr.; RR. trium Noct. de festo SS. Cordis"'
        O['lessons'] = {n: (noted(u_['L'][n], SCJDOM + '; ' + od) if n not in (4, 5, 6) else noted(OF['lessons'][n], SCJDOM + '; ' + od + '; ' + SCJREP)) for n in range(1, 10)}
        O['pretiosa'] = None; O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud')
        TITLE['SCJdom'] = TITLE[e['key']] = 'Dominica infra Octavam SS. Cordis Jesu'
        day = finish(build(date, e2, O, vesp_of(date, e2)), date, e2, O)
        import tempora24 as TZ; TZ.pretiosa_note(day, u_)
        return day
    e2 = dict(e, key=kk)
    if e['cls'] == 'OCTD':          # Ordo 1944, 23 June: "Ps. festivi. Omnia ut in festo. Lect. I Noct. de Script. curr. cum RR. I Noct. de festo; II Noct. propr. ...; in III Noct. Homil. et RR. festi"
        O = big_office(date, e2, kk); od = '"In die Octava SSmi Cordis omnia fiant ut in festo, nisi quod in I Vesperis non dicitur R." (%s); Ordo S.O.P. 1944, 23 June: "Lect. I Noct. de Script. curr. cum RR. I Noct. de festo; II Noct. propr. cum RR. II Noct. de festo; in III Noct. Homil. et RR. festi"' % SCJAM
        L1, _r = tempora_I(date, f); O['lessons'] = dict(O['lessons'])
        for j in range(3): O['lessons'][j + 1] = noted(L1[j], od if j == 0 else None); O['lessons'][j + 4] = noted(O['lessons'][j + 4], od + '; ' + SCJREP)
        O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud')
    else: O = octave_office(date, e)
    return finish(build(date, e2, O, vesp_of(date, e)), date, e2, O)
def scj_office(date, e, O, OF):
    """a day within the octave of the Sacred Heart: one Nocturn of the Feast's nine psalms under one antiphon"""
    nn = scj_nth(date); rub = SCJOCT + '; ' + SCJORDO; L1, _r = tempora_I(date, wd(date)); fs = OF['noct']
    allp = [x for pss, _ in fs for x in pss]; a = fs[nn][0][0]          # 1944: Monday "Factum est cor meum", the first antiphon of the I Nocturn (as the 1909 Breviary prints that Office, vol. 2, scan 458); the V. and Blessings of the same Nocturn
    O['ccnoct'] = ([x[0]['keys'] if isinstance(x[0], dict) else x[0] for x in allp], a[1], a[2], rub, noted(fs[nn][1], rub))
    L3 = OF['lessons'][{69: 7, 71: 8, 72: 9, 73: 8, 74: 9}[after_easter(date)]]          # "Tertia Lectio erit de vita Sancti aut de aliquo Sermone Sanctorum" (§ XXV.2, p. [29], pdf 49): S. Bonaventure
    O['three'] = dict(L=[L1[0], L1[1], noted(L3, '"Tertia Lectio erit de vita Sancti aut de aliquo Sermone Sanctorum" (§ XXV.2, p. [29], pdf 49); ' + SCJREP)], R=[noted(OF['resp'][3 * nn + j + 1], rub) for j in range(3)], rule=rub, tedeum=rub)
    a1 = OF['laud_items'][0]; O['laud_items'] = OF['laud_items']; O['laud_one'] = (a1[1], a1[2]); O['laud_note'] = rub
    for x in ('prime_psalms', 'hour_psalms', 'hours', 'laud_cap', 'laud_hymn', 'laud_V', 'bened', 'ante_laudes', 'pretiosa'): O[x] = OF[x]
    O['prime_note'] = O['hour_note'] = rub; O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud'); O['prime_allel'] = True
    return O
def oct_fd(k, year):
    import season24 as SZ
    return (SZ.easter(int(year)) + datetime.timedelta(days=MOVOCT[k])).isoformat() if k in MOVOCT else '%s-%s' % (year, OCTFEAST[k])
# the three ferias after Trinity Sunday (pp. 715-717) and the days within the octave of Corpus Christi (pp. 733-743): day after Easter -> (first page, last page, heading, end)
TRINF = {57: (793, 794, r'^FERIA SECUNDA', r'^FERIA TERTIA'), 58: (794, 795, r'^FERIA TERTIA', r'^FERIA QUARTA'), 59: (795, 796, r'^FERIA QUARTA', r'^(FERIA QUINTA|IN FESTO)')}
CCF = {61: (811, 812, r'^FERIA SEXTA', r'^SABBATO'), 62: (812, 813, r'^SABBATO', r'^DOMINICA'), 64: (818, 819, r'^FERIA SECUNDA', r'^FERIA TERTIA'), 65: (819, 820, r'^FERIA TERTIA', r'^FERIA QUARTA'), 66: (820, 821, r'^FERIA QUARTA', r'^IN OCTAVA CORPORIS')}
def after_easter(date):
    import season24 as SZ
    d = datetime.date.fromisoformat(date); return (d - SZ.easter(d.year)).days
_OF = {}
def oct_feast(k, year):
    """the feast of an octave as big_office() builds it: (its engine day, key, its Office)"""
    if (k, year) not in _OF:
        fd = oct_fd(k, year); fe = eng(fd); r = auto(fe['key'], fe)
        if not r or r[0] != 'BIG': raise SystemExit('the feast of the octave (%s) is not built: %s' % (fd, r and r[1]))
        A._used.clear(); _OF[(k, year)] = (dict(fe, key=r[2]), r[2], big_office(fd, dict(fe, key=r[2]), r[2])); A._used.clear()
    return _OF[(k, year)]
_OD = {}
def oct_own(k):
    """the pieces the octave day's own entry prints (as fp_unit)"""
    if k not in _OD:
        bl = seg(*OCTDAY[k]); u = parts(bl); h = proper_head(u['head']); _OD[k] = (u, h, fp_unit(u, h))
    return _OD[k]
def _own(p): return p if p is not None and not p.get('cue') and not re.search(r'\but (in|supra)\b', p['l'][0]) else None
def vo_oct(e, which):
    """the Vespers of a day within the octave, or of the octave day, from the chapter"""
    k = e['octaveOf']; fe, kk, OF = oct_feast(k, e['date'][:4]); fn = 'of the Feast: "reliqua ut in Festo"'
    VO = {x: y for x, y in vo_big(kk, which if e['cls'] == 'OCTD' else 'v2').items() if x not in ('ant', 'psalms', 'resp')}
    for x in ('cap', 'hymn', 'V', 'magn'): VO[x] = noted(VO[x], fn)
    if e['cls'] == 'INOCT':
        m = oct_mem({'key': k, 'kind': 'octave'}, e['date'], 'vesp')['done']
        VO['magn'] = noted(m['ant'], 'printed for the days within the octave'); VO['V'] = m['V']; VO['oratio'] = m['oratio']
    else:
        u, h, fp = oct_own(k); q = fp[which]
        VO['oratio'] = OF['oratio']
        for x in ('cap', 'hymn', 'V', 'magn'):
            if _own(q.get(x)): VO[x] = q[x]
        o = full_ora(q.get('oratio')) if which == 'v1' else full_ora(piece_oratio(u.get('v2', [])) if u.get('v2') else None)
        o = o or (full_ora(piece_oratio(u['laud'])) if u.get('laud') else None) or h.get('oratio')
        if o: VO['oratio'] = o
    return VO
def ember_adv(date):
    import adventus24 as AZ
    return (eng(date) or {}).get('season') == 'adv' and bool(re.search('QUATUOR TEMP', AZ.feria_bl(date)[0]['t']))
def octave_office(date, e):
    f = wd(date); k = e['octaveOf']; fe, kk, OF = oct_feast(k, date[:4]); cm = CM(BIG[kk]['fam']); C = cm['C']
    O = duplex_base(date, f, C, None); rub = '§ XXV.1-2 (p. [29], pdf 49)' + ('; § XXVI.1 (p. [30], pdf 50)' if e['grade'] == 'solemnis' else '')
    O['names'] = OF.get('names'); O['questions'] = []
    for x in ('inv', 'hymn_mat', 'laud_cap', 'laud_hymn', 'laud_V', 'ante_laudes', 'bened', 'hours'): O[x] = OF[x]
    O['inv'] = noted(O['inv'], 'of the Feast, as all that the octave does not print: ' + rub)
    O['oratio'] = OF['oratio']; O['pretiosa'] = 'regula395' if e['cls'] == 'INOCT' else None
    if e['cls'] == 'INOCT' and e['grade'] != 'simplex':          # "De Evangelio occurrente legendum est" within the solemn octaves too (p. 395, pdf 473): the Feast's Gospel
        g = OF['lessons'][7]; gi = next((j for j, l in enumerate(g['l']) if l.startswith('<r>Homil')), None)
        O['pretiosa'] = OF.get('pretiosa') or (P(g['l'][:gi], g['pg'][:1]) if gi else None)
    solemn = e['grade'] != 'simplex'; O['prime_allel'] = solemn and e['season'] not in SEPT
    if not solemn:          # "¶ RR. ... cum duplici Allelúia dicantur in festis Totis Duplicibus et infra Octavas Solemnes" (p. 38*): not in a simple octave
        hh = {}
        for hk in ('tert', 'sext', 'non'):
            x = dict(OF['hours'][hk])
            if 'Allelúia' in x['rbr']['l'][0]:
                if k == 'Dedicatio': t, pb, pp = DEDRBR[hk]; x['rbr'] = P([t], [], note='without Allelúia, the octave being simple (p. 38*, pdf 1938; Ordo 1944, 27 Oct.: "RR. Horarum sine Alleluja"): the 1924 book prints it only with Allelúia; divided as Brev. O.P. 1962, pars altera, p. [%d] (pdf %d), "In festis II ac III classis", prints it (read on the image)' % (pb, pp))
                elif C[hk]['rbr'] and 'Allelúia' not in C[hk]['rbr']['l'][0]: x['rbr'] = noted(C[hk]['rbr'], 'without Allelúia, the octave being simple (p. 38*, pdf 1938)')
                else: raise SystemExit('%s: the responsory of %s without Allelúia not found' % (date, hk))
            hh[hk] = x
        O['hours'] = hh
    if BIG[kk].get('bvm') or k in ('S1208',): O['ben9'] = OF.get('ben9') or ben9_bvm({}, date)
    if e['cls'] == 'INOCT':
        m = oct_mem({'key': k, 'kind': 'octave'}, date, 'laud')['done']
        O['bened'] = noted(m['ant'], 'printed for the days within the octave'); O['laud_V'] = m['V']; O['oratio'] = m['oratio']
        L1, R1 = oct_scripture(date, f)
        if k == 'Pent1':
            sg = seg(*TRINF[after_easter(date)]); i_ = next(j for j, b in enumerate(sg) if re.search(r'Quando de Octava agitur', b['t'])); L3 = lessons(sg[i_ + 1:])['iij']
            iv_ = next((b for b in seg(793, 794, r'^PER OCT\. SS\. TRINITATIS', r'^FERIA SECUNDA') if b['t'].startswith('Invitatorium')), None)
            if iv_: O['inv'] = P([iv_['t']], [iv_['pg']])
        elif k in ('CorpusChristi', 'SCJ'): L3 = L1[2]
        else: L3 = lessons(seg(*OCTIII[k][date[5:]]))['iij']
        n3 = {'f2': 3, 'f5': 3, 'f3': 6, 'f6': 6, 'f4': 9, 'sab': 9}[f]
        O['three'] = dict(L=[L1[0], L1[1], noted(L3, 'the lesson printed for this day within the octave')], R=[R1[0], R1[1], noted(OF['resp'][n3], 'R. %s of the Feast by the order of the ferias: %s' % (ROMN[n3], rub))],
                          rule=rub + '; § XII.7 (p. [23]): "Psalmi cum suis Antiphonis et tertio Versiculo de Feria occurrenti"', tedeum=rub + ': "Canticum Te Deum quotidie dicitur"')
        if k == 'CorpusChristi': return cc_office(date, e, O, OF, L1, R1)
        if k == 'SCJ': return scj_office(date, e, O, OF)
        O['laud_note'] = O['prime_note'] = O['hour_note'] = 'psalms and antiphons of the feria: "Antiphonæ et Psalmi ad omnes Horas et V. Nocturni de Feria currenti" (the octave\'s rubric); ' + rub
    else:
        u, h, fp = oct_own(k)
        O['lessons'] = {}; O['resp'] = {n: noted(OF['resp'][n], 'of the Feast; ' + rub) for n in range(1, 10)}
        for n in range(3):
            fx = fp['noct'][n]
            if fx['L']:
                for j in range(3): O['lessons'][3 * n + j + 1] = fx['L'][j]
                for num, r in fx['R'].items(): O['resp'][num] = r
            elif n == 0 and k == 'S1208' and eng(date)['date'][5:] and ember_adv(date):          # "Lectiones de Scriptura currenti cum suis RR., sed in Feria IV Quatuor Temporum de Festo cum suis RR." (p. 997, pdf 1071)
                for j in range(1, 4): O['lessons'][j] = noted(OF['lessons'][j], '"Lectiones de Scriptura currenti cum suis RR., sed in Feria IV Quatuor Temporum de Festo cum suis RR." (p. 997, pdf 1071)')
            elif n == 0:
                L1, R1 = tempora_I(date, f)
                for j in range(3): O['lessons'][j + 1] = noted(L1[j], 'Scripture of the occurring feria (the entry of the octave day)'); O['resp'][j + 1] = R1[j]
            elif n == 2 and homily_ref(u):
                w_, p_ = iii_of([homily_ref(u)], BIG[kk]['fam']); L3_, R3_, c3_ = common3_unit(w_, p_)
                for j in range(3): O['lessons'][7 + j] = noted(L3_[j], '"%s"; %s' % (homily_ref(u)['t'].rstrip('.'), c3_))
            elif n == 2 and any(re.match(r'^Homilia (et R\. Festi|ut in die)', b['t']) for b in u.get('n3', [])):          # "Homilia et R. Festi" (p. 1507, pdf 1583); "Homilia ut in die" (p. 26*, pdf 1927)
                for j in range(7, 10): O['lessons'][j] = noted(OF['lessons'][j], 'the Homily of the Feast, as the entry of the octave day says')
            else: raise SystemExit('%s: the lessons of Nocturn %d of the octave day not found' % (date, n + 1))
        for x, y in (('laud_cap', 'laud_cap'), ('laud_hymn', 'laud_hymn'), ('laud_V', 'laud_V'), ('bened', 'bened'), ('ante_laudes', 'ante_laudes'), ('inv', 'inv'), ('hymn_mat', 'hymn_mat')):
            if _own(fp.get(y)): O[x] = fp[y]
        if h.get('oratio') or (u.get('laud') and piece_oratio(u['laud'])): O['oratio'] = (piece_oratio(u['laud']) if u.get('laud') else None) or h['oratio']
        O['laud_note'] = O['prime_note'] = O['hour_note'] = 'psalms and antiphons of the feria by § XII.6 (p. [23]) and ' + rub
        hx = hours_common([b for v_ in u.values() for b in v_])
        if hx:          # the chapters of the Common, not of the Feast (SS. Peter and Paul, 6 July: the Feast's are from Acts 12)
            Cx = CM(hx[0])['C']; O['hours'] = {hk: dict(O['hours'][hk], cap=noted(Cx[hk]['cap'] if Cx[hk]['cap'] and not Cx[hk]['cap'].get('cue') else Cx['laud_cap'], hx[1])) for hk in ('tert', 'sext', 'non')}
    O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud')
    return O
def cc_sunday(kk, date):
    """the Sunday's Office: the Feast's antiphons, psalms, versicles, chapters and hymns ("ex primo Nocturno Festi", "ut in Festo"), its own lessons, responsories, Ant. ad
    Benedictus and ad Magnificat, versicles and prayer as printed"""
    BIG['CCdom'] = dict(BIG[kk], bl=merge_unit('CorpusChristi', 'CCdom'), md=date[5:], title='Dominica infra Octavam Corporis Christi')
    u, h, fp = big_fp('CCdom'); w = parts(_unit_blocks('CCdom')); L = w['laud']; V = w['v2']
    fp['bened'] = piece_after(L, r'^Ad Benedictus'); fp['laud_V'] = piece_after(L, r'^V\. '); o = piece_oratio(L); fp['oratio'] = o; fp['ora'] = {'v1': o, 'laud': o, 'v2': o}
    fp['v2'] = dict(fp['v2'], magn=piece_after(V, r'^Ad Magnificat'), V=piece_after(V, r'^V\. '), oratio=o)
def cc_office(date, e, O, OF, L1, R1):
    """a day within the octave of Corpus Christi: "Psalmus Beátus vir, qui non ábiit, cum octo ceteris ut in Festo. Super novem Psalmos una tantum Antiphona Festi juxta
    ordinem et numerum dierum. Versiculus, tres Lectiones et tria Responsoria ut per Ferias suis locis notatum est ... Dicatur Canticum Te Deum" (p. 732, pdf 810); the antiphon:
    the first of the Feast on the Friday, the second on the Saturday ... (Ordo 1944, 9, 10, 13, 14 June: "sola ant. Fructum.", "A fructu.", "Memor.", "Paratur.")"""
    n = after_easter(date); sg = seg(*CCF[n]); rb = [b for b in blocks(810, 811) if re.match(r'^(Psalmus Beátus vir|Versiculus, tres|Super Psalmos sola|Omnia dicantur|Dicatur Cant)', b['t'])]
    q = {w: next('"%s" (%s)' % (b['t'], cite([b['pg']], False)) for b in rb if b['t'].startswith(w)) for w in ('Psalmus Beátus', 'Super Psalmos', 'Omnia', 'Dicatur')}
    nth = {61: 0, 62: 1, 64: 2, 65: 3, 66: 4}[n]; allp = [x for pss, _ in OF['noct'] for x in pss]
    v = next(b for b in sg if re.match(r'^V\. ', b['t']))
    O['ccnoct'] = ([x[0]['keys'] if isinstance(x[0], dict) else x[0] for x in allp], allp[nth][1], allp[nth][2], q['Psalmus Beátus'] + '; Ordo 1944, 9-14 June: the nth antiphon of the Feast for the nth day', P([v['t']], [v['pg']]))
    O['three'] = dict(L=L1, R=R1, rule=q['Psalmus Beátus'], tedeum=q['Dicatur'])
    a1 = OF['laud_items'][0]; O['laud_items'] = OF['laud_items']; O['laud_one'] = (a1[1], a1[2]); O['laud_note'] = q['Super Psalmos']
    for x in ('prime_psalms', 'hour_psalms', 'prime_note', 'hour_note', 'hours', 'laud_cap', 'laud_hymn'): O[x] = OF[x]
    O['prime_note'] = O['hour_note'] = q['Omnia']
    al = next(b for b in blocks(810, 810) if b['t'].startswith('Ante Laudes V. Comédi')); O['ante_laudes'] = P([al['t']], [al['pg']])
    lv = next(b for b in blocks(810, 810) if b['t'].startswith('V. Pósuit fines')); O['laud_V'] = P([lv['t']], [lv['pg']])
    g = blocks(811, 811); gi = next(j for j, b in enumerate(g) if b['t'].startswith('Secúndum Joánnem')); O['pretiosa'] = P(['<r>%s</r>' % g[gi]['t'], g[gi + 1]['t']], [811])
    O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud'); O['prime_allel'] = True
    return O
def oct_scripture(date, f):
    """the two first lessons with their responsories: the Scripture of the feria, or the Homily of a vigil falling on the day ("vel de Homilia Feriæ currentis", § XXV.1;
    Ordo 1944, 27 Oct.: "Lect. I et II Homil. Vigil. cum RR ... de fer.")"""
    n = after_easter(date)
    if n in CCF:
        sg = seg(*CCF[n]); R = nresps(sg, 1); L = nlessons(sg, 1)
        return L, [R[1], R[2], R[3]]
    L1, R1 = tempora_I(date, f)
    if date[5:] == '10-27':
        hb = A.first(blocks(1799, 1799), r'^Homilia in Evangelium Ego sum vitis vera')          # printed "pag. 37*"; the Gospel stands at p. 57* (pdf 1957), the Common of a Martyr not a Bishop
        w_, p_ = iii_of([dict(hb, t='Homilia in Evangelium Ego sum vitis vera, de Communi unius Martyris non Pontificis, pag. 57*.')], 'MP'); L3, R3, c3 = common3_unit(w_, p_)
        return [noted(x, 'the Homily of the Vigil of SS. Simon and Jude: "Homilia in Evangelium Ego sum vitis vera, ut in Communi unius Martyris, pag. 37*" [that Gospel stands at p. 57*, pdf 1957] (p. 1723, pdf 1799); Ordo 1944, 27 Oct.: "Lect. I et II Homil. Vigil."') for x in L3], R1
    return L1, R1



# ======================================================================== Our Lady on Saturday (Claude, 17 Dec 2026)
# "Officium B. Mariæ Virginis in Sabbato", pp. 129*-137* (pdf 2027-2036): § XXI.1-2 (pp. [27]-[28]), § XII.7 (p. [23]); Ordo S.O.P. 1944, 9 Sept.: "Ps. fer. - In Mat. Invit. et
# Hymn. de Offic. B.M.V.; 9 Ps. et 9 ant. sub unico Noct.; V. tertius. - Benedict. ex III Noct.: Oret voce, de B.M.V. - Lect. I et II de Script. curr. cum suis RR.; Lect. III de
# Officio mense Septembri cum R. propr. - Dic. Te Deum. - Ad Benedict. ant. Ave stella, Or. Concede. - In Pret. de Regula. - In Prima V. Qui natus, et Preces. - Ad Hor. conci. Hymn.
# de B.M.V.". Pages 132*-133* (the end of Matins, Lauds, Prime, the chapter of Terce) are missing from the scan: the 1909 Breviary's text, typed from its page images
# (tools/b09/fix/commune1909_eyepass.json)
MENSES = ['JANUARIO', 'FEBRUARIO', 'MARTIO', 'APRILI', 'MAIO', 'JUNIO', 'JULIO', 'AUGUSTO', 'SEPTEMBRI', 'OCTOBRI', 'NOVEMBRI', 'DECEMBRI']
SAB09 = 'pp. 132*-133* missing from the scan of the 1924 book: 1909 text, Breviarium O.P. 1909, vol. I, p. %s (scan %s), as typed from its page image'
def sab09():
    """the pieces of pp. 132*-133* from the 1909 Breviary"""
    o = json.load(open(os.path.join(HERE, '..', '..', 'b09', 'fix', 'commune1909_eyepass.json'), encoding='utf-8'))['commons']['Officium B. Mariæ Virginis in Sabbato']
    fx = lambda x: x.replace('℣', 'V').replace('℟', 'R')
    al = re.search(r'Ante Laudes ℣\. (.*)$', o['mat']).group(1); lv = re.search(r'(?m)^℣\. Elégit eam Deus.*$', o['laud']).group(0)
    if 'Capitulum Sicut cinnamómum., ut in Vesperis; Hymnus O gloriósa Dómina.' not in o['laud'] or 'cum ℣. Qui natus es de Vírgine María.; Preces' not in o['prime'] or 'Capitulum Sicut cinnamómum.' not in o['terce']:
        raise SystemExit('Our Lady on Saturday: the 1909 text is not as expected')
    return {'ante_laudes': P(['V. ' + fx(al)], [], note=SAB09 % ('152*', '1458')), 'laud_V': P([fx(lv)], [], note=SAB09 % ('152*', '1458'))}
def sab_lesson(mo):
    bl = blocks(2032, 2037); i = find(bl, r'^MENSE %s$' % MENSES[mo - 1]); j = next((k for k in range(i + 1, len(bl)) if re.match(r'^(MENSE |OFFICIUM|¶ Quando propter aliquod impedimentum)', bl[k]['t'])), len(bl))          # November's goes on to pdf 2037
    return noted(lessons(bl[i + 1:j])['iij'], '"Lectio vero III erit una ex inferius positis, juxta ordinem mensium" (p. 131*, pdf 2031)')
def saturday_office(date, e):
    f = wd(date); C = CM('BVM')['C']; O = duplex_base(date, f, C, None); M = seg(2031, 2032, r'^AD MATUTINUM', r'^Pro tertia Lectione'); V = seg(2027, 2028, r'^(IN SABB|OFFICIUM B\. MARIÆ)', r'^AB OCTAVA EPIPH')
    q9 = sab09(); rn = '"%s" (p. 131*, pdf 2031)' % next(b['t'] for b in M if b['t'].startswith('Novem Psalmi'))
    inv = next(b for b in M if b['t'].startswith('Invitatorium')); O['inv'] = P([inv['t']], [inv['pg']])
    i = find(M, r'^Hymnus$'); j = find(M, r'^IN NOCTURNO'); O['hymn_mat'] = hymn_of_bl(M[i:j])
    L1, R1 = tempora_I(date, f); r3 = next(k for k, b in enumerate(M) if re.match(r'^R\. iij\. Virgo parens', b['t']))
    R3 = re.sub(r'\s+', ' ', M[r3]['t'])
    if '— Dum paris' not in R3:
        if not R3.endswith('pro nobis Virgo'): raise SystemExit('Our Lady on Saturday: R. iij: %r' % R3[-40:])
        R3 += ' María. — Dum paris. Glória. Cantant cæli.'
    sept = e['season'] in SEPT
    O['three'] = dict(L=[L1[0], L1[1], sab_lesson(int(date[5:7]))], R=[R1[0], R1[1], P([R3], [2031], note=None if '— Dum' in M[r3]['t'] else 'its end stood on ' + SAB09 % ('152*', '1458'))], rule=rn,
                      tedeum=None if sept else '§ XXI.2 (p. [28]): "In Matutinis dicitur Canticum Te Deum extra Septuagesimam"')
    if sept: O['three']['repeat'] = '§ XXI.2 (p. [28]): "infra tamen eam loco Cantici præfati repetitur ultimum Responsorium usque ad Versum exclusive"'
    O['ben9'] = [None] * 6 + [(re.sub(r'^i*j\. | R\. Amen\.$', '', b['t']), b['pg']) for b in M if re.match(r'^i{0,2}j\. .* R\. Amen\.$', b['t'])]
    if len(O['ben9']) != 9: raise SystemExit('Our Lady on Saturday: %d benedictions' % (len(O['ben9']) - 6))
    cap = cap_of(V); nc = 'the chapter of Vespers: "Capitulum Sicut cinnamómum, ut in Vesperis" (' + SAB09 % ('152*', '1458') + ')'
    O['ante_laudes'] = q9['ante_laudes']; O['laud_V'] = q9['laud_V']; O['laud_cap'] = noted(cap, nc); O['laud_hymn'] = noted(C['laud_hymn'], '"Hymnus O gloriósa Dómina" (' + SAB09 % ('152*', '1458') + ')')
    O['laud_note'] = O['prime_note'] = O['hour_note'] = '§ XII.7 (p. [23]): "ad Laudes et Vesperas Antiphonæ cum Psalmis semper de Feria"'
    m = bvm_parvum_nat() if date[5:] <= '02-02' else bvm_parvum_annum(e['season'] == 'pasch'); O['bened'] = m['ant']; O['oratio'] = m['oratio']
    u = parts(M); hs = {}
    for hk, st, en_, c in (('tert', 0, r'^AD SEXTAM', noted(cap, '"Capitulum Sicut cinnamómum" (1909, p. 154*)')), ('sext', r'^AD SEXTAM', r'^AD NONAM', None), ('non', r'^AD NONAM', r'^Dicta Nona', None)):
        a_ = find(M, st) if st else next(k for k, b in enumerate(M) if b['pg'] == 2032); s_ = M[a_:find(M, en_)]
        hs[hk] = {'cap': c or cap_of(s_), 'rbr': P([re.sub(r'\s+', ' ', next(b['t'] for b in s_ if b['t'].startswith('R. ')))], [2032]), 'V': v_with_r(s_, piece_after(s_, r'^V\. '))}
    O['hours'] = hs; O['pretiosa'] = 'regula395'; O['names'] = None; O['questions'] = []
    O['mem_laud'] = mem_list(e['laudes']['memoriae'], date, 'laud')
    return O
def saturday_day(date, e):
    O = saturday_office(date, e); day = build(date, e, O, vesp_of(date, e)); bvm_post(day, None)
    return finish(day, date, e, O)


F_OWN = frozenset(F)
BIG_OWN = frozenset(BIG)
if __name__ == '__main__':
    main(sys.argv[1:])
