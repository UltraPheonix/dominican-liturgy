#!/usr/bin/env python3
"""The 1954 Office of a day built ENTIRELY from the Breviarium S.O.P. 1924 (Theissling), Hour by Hour (Joseph, 16 Dec 2026).

Which Office a date has: js/orank.js (checked against the Ordo O.P. 1944). How it is said: the 1924 Rubricae generales and the
rubrics printed in the Proper of Time and the Psalter, each cited with its page. Every piece of text comes from a 1924 page and
carries that page (day.k); a piece read by eye (tools/office/b24/fix/*.json without machine:true) beats the machine reading;
text not yet checked by eye is marked "machine reading, not yet checked against the book". Nothing is taken from Divinum
Officium; its 1962 Latin (the site's former data, kept in tools/office/b24/orig/) is only a witness: every disagreement in a
slot is listed in tools/office/b24/xcheck.json. Where a rubric is silent or ambiguous nothing is guessed: the slot says
"in præparatione" and the question goes to tools/office/b24/questions.json.

English (Joseph's rule): a line keeps the site's existing English only where that English belongs to Latin identical to the
1924 line (accents, æ/ae, j/i, punctuation and case normalised); otherwise "English in preparation".

Sources in the raw page stream (stream24, pdf pages): the Psalter pdf 77-287 (psec24 cuts it into its Hours), the Proper of
Time pdf 288 on; psalms from psalms24.json (psalter24.py) in the site's psalter shards 50-66.

python3 tools/office/b24/assemble24.py 2026-12-17 [...] [--data]     (default: write to tools/office/b24/dry/)
"""
import json, os, re, sys, glob, hashlib, subprocess, shutil, difflib, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
DATA = os.path.join(REPO, 'data', 'office')
import src24, stream24 as S, psec24, slips24
from psalter24 import heading as ps_heading

PS = json.load(open(os.path.join(HERE, 'psalms24.json'), encoding='utf-8'))
FIXP = json.load(open(os.path.join(HERE, 'fix', 'psalter.json'), encoding='utf-8'))
TERM = json.load(open(os.path.join(HERE, 'fix', 'terminandi.json'), encoding='utf-8'))['terminandi']
COMMON = json.load(open(os.path.join(DATA, 'common.json'), encoding='utf-8'))
EN_PREP = 'English in preparation'
MACRON = str.maketrans('āēīōūȳ', 'áéíóúý')
# the reader's slips, each read on the page image or plain from the same words elsewhere in the book (16 Dec 2026)
SLIPS = [(' iu útero', ' in útero'), ('Vírgo offícii', 'Virgo offícii'), ('póputum', 'pópulum'), ('quotémpore', 'quo témpore'),
         ('Isræl', 'Israël'), ('Abæthere', 'Ab æthere'), ('Clória.', 'Glória.'), ('benédícere', 'benedícere'),
         ('patiétiæ', 'patiéntiæ'), ('Allelúía', 'Allelúia'),
         ('invocat novem meum', 'invocat nomen meum'),
         # SHARED (advent helper, 16 Dec 2026), read on the page images: p. 5 (pdf 81) "addúcet"; p. 10* (pdf 1910) "honestátis"
         ('addúceet', 'addúcet'), ('honestágis', 'honestátis'),
         # p. 241 (pdf 319) "non de-|fíciet"; p. 243 (pdf 321) "de venenátis"; p. 251 (pdf 329) "desponsáta ma-|ter"
         ('non déticiet', 'non defíciet'), ('de venenís tis', 'de venenátis'), ('desponsáta ma ter', 'desponsáta mater')]
# SHARED (f1b, 16 Dec 2026): the BOOK's own misprints, corrected only with a note and the page that shows the right form (RULES § 2),
# each read on the page image: (as printed, corrected, the note). Day.add corrects them in every slot and says so in its citation.
MISPRINTS = [('requiescámus in in pace', 'requiescámus in pace',
              'p. 51 (pdf 129) prints "requiescámus in / in pace" (the "in" again at the head of the next line); the right form on '
              'p. 388 (pdf 466): "ut vigilémus cum Christo, et requiescámus in pace"'),
             ('ut u pra dicatur', 'ut supra dicatur',
              'p. 51 (pdf 129) prints "Data Benedictione ut  u-pra dicatur" (the s not printed); the right form two lines above on '
              'the same page: "Benedicámus Dómino, ut supra"'),
             ('Parisiénsem accadémiam proféctus', 'Parisiénsem académiam proféctus', 'p. 1290 (pdf 1368) prints "accadémiam"; the Breviary of 1909, vol. 1, scan 1247 and vol. 2, scan 547, print "académiam" (Joseph\'s ruling, 17 Dec 2026)'),
             ('Dominatiónes, Thronus, Chérubim', 'Dominatiónes, Thronos, Chérubim', 'p. 1637 (pdf 1713) prints "Thronus"; the Breviary of 1909, vol. 2, scan 899, and 1962, pars altera, pdf 429, print "Thronos" (Joseph\'s ruling, 17 Dec 2026)'),
             ('divíno spíritu affátus', 'divíno spíritu afflátus', 'p. 1616 (pdf 1692) prints "affátus"; the Breviary of 1909, vol. 2, scan 935, prints "afflátus" (Joseph\'s ruling, 17 Dec 2026)'),
             ('celebritáte cólitus, conveniéntibus', 'celebritáte cólitur, conveniéntibus', 'p. 1450 (pdf 1526) prints "cólitus"; the Breviary of 1909, vol. 2, scan 706, prints "cólitur" (Joseph\'s ruling, 17 Dec 2026)'),
             ('deínde Constantinópoli proféctus', 'deínde Constantinópolim proféctus', 'p. 1012 (pdf 1086) prints "Constantinópoli"; the Breviary of 1909, vol. 1, scan 899, prints "Constantinópolim" (Joseph\'s ruling, 17 Dec 2026)'),
             ('a Deo ordináta sunt. Itaque', 'a Deo ordinátæ sunt. Itaque', 'p. 363 (pdf 441) prints "ordináta"; the Breviary of 1909, vol. 1, scan 347, 1962, pars prior, pdf 123, and the Vulgate (Rom. 13, 1) have "ordinátæ" (Joseph\'s ruling, 17 Dec 2026)'),
             ('Ægrótus plúrimos', 'Ægrótos plúrimos', 'p. 1307 (pdf 1385) prints "Ægrótus"; the Breviary of 1909, vol. 1, scan 1272 and vol. 2, scan 580, print "Ægrótos" (Joseph\'s ruling, 17 Dec 2026)'),
             ('Ipsi enim diligéntes scitis', 'Ipsi enim diligénter scitis', 'p. 908 (pdf 986) prints "diligéntes"; the Breviary of 1909, vol. 2, scan 431, and the Vulgate (1 Thess. 5, 2) have "diligénter" (Joseph\'s ruling, 17 Dec 2026)'),
             ('illúmina sedéntes in ténebris. et umbra', 'illúmina sedéntes in ténebris, et umbra', 'p. 1003 (pdf 1077) prints a full stop, seen on the image; the Breviary of 1909, vol. 1, scan 273, has the comma (Joseph\'s ruling, 17 Dec 2026)'),
             ('* Ideonihil inquinátum', '* Ideo nihil inquinátum', 'pdf 1161 prints "Ideonihil"; the Breviary of 1909, vol. 1, scan 789, prints "Ideo nihil" (Joseph\'s ruling, 17 Dec 2026)'),
             # 17 Dec 2026, each wrong form and each page of the right form seen on the images
             ('repromissiónen accípiant', 'repromissiónem accípiant', 'pdf 1457 prints "repromissiónen"'),
             ('dictum est: Iu duóbus', 'dictum est: In duóbus', 'p. 1484 (pdf 1560) prints "Iu", the n turned'),
             ('hómine iníquo te dolóso', 'hómine iníquo et dolóso', 'p. 533 (pdf 611) prints "te"; the psalm itself (42, 1) has "ab hómine iníquo, et dolóso"'),
             ('pro nobis ad Dóminus Deum', 'pro nobis ad Dóminum Deum', 'p. 1512 (pdf 1588) prints "Dóminus"; the same response has "ad Dóminum Deum nostrum" on p. 50 (pdf 128)'),
             ('se sicut párvulu iste', 'se sicut párvulus iste', 'pdf 1716 prints "párvulu"; the next sentence has "Sicut iste párvulus"'),
             ('incólumen ducit', 'incólumem ducit', 'pdf 1510 prints "incólumen"'),
             ('pátimur et adjuvánte vincámus', 'pátimur te adjuvánte vincámus', 'p. 415 (pdf 493) prints "et" and a broken letter; the Breviaries of 1909 and 1962 have "te adjuvánte"'),
             ('Infírma nostris córporis', 'Infírma nostri córporis', 'p. 270 (pdf 348) prints "nostris"; the same hymn has "Infírma nostri córporis" on pdf 331, 389 and 766'),
             ('Qui autem dircérnit', 'Qui autem discérnit', 'p. 365 (pdf 443) prints "dircérnit"'),
             ('Non solve vinclis', 'Nos solve vinclis', 'p. 50* (pdf 1950) prints "Non"; "MUTANDA ET CORRIGENDA" (pdf 2129): "Pag. 50* in Hymno, Stropha tertia, legas: Nos solve pro Non solve"; the same hymn has "Nos solve vinclis" on pdf 354 and 1580'),
             ('sed habébit lume vitæ', 'sed habébit lumen vitæ', 'p. 50* (pdf 1950) has a gap where the n should stand (seen on the image; Joann. 8, 12)'),
             ('coram Dómine, qui fecit nos', 'coram Dómino, qui fecit nos', 'pdf 509 prints "Dómine"; the same psalm has "coram Dómino" on pdf 78 and 134'),
             ('et ornávit eum. V. Stolam glóriæ', 'et ornávit eum.\n<r>℟.</r> Stolam glóriæ', 'p. 87* (pdf 1987) prints "V." twice; the second is the response (R.), as on p. 93* and at Lauds'),
             ('munda me Dómine. V. Et ab aliénis', 'munda me Dómine.\n<r>℟.</r> Et ab aliénis', 'p. 454 (pdf 532) prints "V." twice; pdf 117, 161, 515, 523 and 536 print "R. Et ab aliénis parce servo tuo"'),
             ('Vrigo', 'Virgo', 'pdf 1678 prints "Vrigo"; the same blessing has "Virgo" on pdf 1588 and 1651'),
             ('plorátus et ulutátus', 'plorátus et ululátus', 'p. 293 (pdf 371) prints "ulutátus"'),
             # 17 Dec 2026, proofreading: each read on the page image
             ('et Aqno inceptúrus', 'et Agno inceptúrus', 'pdf 1523 prints "Aqno" (the q for a g)'),
             ('Obtuléruut sacrifícium', 'Obtulérunt sacrifícium', 'pdf 1840 prints "tuléruut" (a turned letter)'),
             ('Qæsívit lanam', 'Quæsívit lanam', 'pdf 2020 prints "Qæsívit" (the u left out; Prov. 31, 13)'),
             ('per Unigéntium tuum', 'per Unigénitum tuum', 'pdf 680 prints "Unigéntium" (two letters changed about)'),
             ('sánguinem innocéntem condemnábuut', 'sánguinem innocéntem condemnábunt', 'pdf 646 prints "condemnábuut" (a turned letter; Ps. 93, 21)'),
             ('nihil vitále demóstrant', 'nihil vitále demónstrant', 'pdf 505 prints "demóstrant" (the n left out)'),
             ('multis magnísqne', 'multis magnísque', 'pdf 1184 prints "magnísqne" (a turned letter)'),
             ('meæ pugnavéruut', 'meæ pugnavérunt', 'pdf 1650 prints "pugnavéruut" (a turned letter; Cant. 1, 5)'),
             ('cujus immolatióne pópolus', 'cujus immolatióne pópulus', 'pdf 604 prints "pópolus" (an o for the u)'),
             ('ita vives, qnemádmodum', 'ita vives, quemádmodum', 'pdf 1152 prints "qnemádmodum" (a turned letter)'),
             ('in fratrem reeépto', 'in fratrem recépto', 'pdf 1496 prints "reeépto" (an e for the c)'),
             ('relíquias, snmma cum', 'relíquias, summa cum', 'pdf 1383 prints "snmma" (a turned letter)'),
             ('Dómine Christum súminus', 'Dómine Christum súmimus', 'pdf 805 prints "súminus" (an n for the m)'),
             ('aut singílátim aut', 'aut singilátim aut', 'pdf 2136 prints "singílátim" (two accents)'),
             ('recéssit ad oriénte', 'recéssit ab oriénte', 'pdf 532 prints "ad oriénte" (Gen. 13, 11; the Breviary of 1909 has "ab oriénte")'),
             ('* Assátus grátias ego', '* Assátus grátias ago', 'pdf 1580 prints "ego" (the Breviary of 1909 has "grátias ago")'),
             ('Mundi lampas præfúlgid sancte', 'Mundi lampas præfúlgida sancte', 'pdf 1764 prints "præfúlgid" (the last letter not printed; the Breviary of 1909 has "præfúlgida")'),
             ('per carnem Natívitatis líberet', 'per carnem Natívitas líberet', 'pdf 345 prints "Natívitatis" (the Breviary of 1909 has "Natívitas")'),
             ('post illam quasí investigátor', 'post illam quasi investigátor', 'pdf 1988 prints "quasí" (the book has "quasi" everywhere else)'),
             ('Spíritús', 'Spíritus', 'pdf 1938 prints "Spíritús"; "Spíritus" on pdf 79'),
             ('gaúdium', 'gáudium', 'pdf 1907 prints "gaúdium"; "gáudium" on pdf 92'),
             ('régressus', 'regréssus', 'pdf 435 prints "régressus"; "regréssus" on pdf 1188'),
             ('béata', 'beáta', 'pdf 446 prints "béata"; "beáta" on pdf 79'),
             ('rarúm', 'rarum', 'pdf 1165 prints "rarúm"; "rarum" on pdf 580'),
             ('inímici', 'inimíci', 'pdf 613 prints "inímici"; "inimíci" on pdf 98'),
             ('fuérit', 'fúerit', 'pdf 715 prints "fuérit"; "fúerit" on pdf 84'),
             ('Ascéndó', 'Ascéndo', 'pdf 755 prints "Ascéndó"; "Ascéndo" on pdf 738'),
             ('prædicátione', 'prædicatióne', 'pdf 1390 prints "prædicátione"; "prædicatióne" on pdf 998'),
             ('prædicátionem', 'prædicatiónem', 'pdf 1988 prints "prædicátionem"; "prædicatiónem" on pdf 953'),
             ('émollíret', 'emollíret', 'pdf 1569 prints "émollíret"; two accents on one word'),
             ('nobílíssima', 'nobilíssima', 'pdf 1703 prints "nobílíssima"; "nobilíssima" on pdf 1403'),
             ('ætérnitátis', 'æternitátis', 'pdf 1742 prints "ætérnitátis"; "æternitátis" on pdf 306'),
             ('tradúxít', 'tradúxit', 'pdf 1799 prints "tradúxít"; "tradúxit" on pdf 230'),
             ('honórífice', 'honorífice', 'pdf 1822 prints "honórífice"; "honorífice" on pdf 1049'),
             ('Léctio santi Evangélii', 'Léctio sancti Evangélii', 'p. 496 (pdf 574) prints "santi"; every other page has "Léctio sancti Evangélii"'),
             ('hæréticí', 'hærétici', 'pdf 499 prints "hæréticí"; "hærétici" on pdf 499'),
             ('inítiári', 'initiári', 'pdf 1872 prints "inítiári"; two accents on one word'),
             ('crucifígerétur', 'crucifigerétur', 'pdf 1038 prints "crucifígerétur"; "crucifigerétur" on pdf 659'),
             ('humíliábit', 'humiliábit', 'pdf 304 prints "humíliábit"; "humiliábit" on pdf 205'),
             ('adólescéntia', 'adolescéntia', 'pdf 323 prints "adólescéntia"; "adolescéntia" on pdf 526'),
             ('inténdens in cætum', 'inténdens in cælum', 'pdf 351 prints "cæ-tum"; the same responsory has "inténdens in cælum" on pdf 355 (Act. 7, 55)')]
def mutanda(t, cited, pages=()):
    """the Breviary's own corrections, "MUTANDA ET CORRIGENDA" (pdf 2129, read whole on the page image 22 Dec 2026), that touch words of the text: "IV. In Communi Sanctorum: Pag. 9* et
    74* et 96* titulum Homiliæ sic legas Homilía sancti Bedæ Venerábilis Presbyteri" (pdf 1909, 1974, 1996; the other pages keep the title they print); "Pag. 50* in Hymno, Stropha
    tertia, legas: Nos solve pro Non solve" is in MISPRINTS; the corrections of the rubrics are in js/orank.js"""
    if 'Homilía venerábilis Bedæ' not in t or not re.search(r'\b(?:1909|1974|1996)\b', ' '.join(re.findall(r'pdf ([\d\-]+)', cited)) + ' ' + ' '.join(str(x) for x in pages or ())): return t, ''
    return (t.replace('Homilía venerábilis Bedæ', 'Homilía sancti Bedæ Venerábilis'),
            '; the title of the Homily by the Breviary\'s own corrections, "MUTANDA ET CORRIGENDA" (pdf 2129, read on the page image 22 Dec 2026): "Pag. 9* et 74* et 96* titulum Homiliæ sic legas Homilía sancti Bedæ Venerábilis Presbyteri"')
def misprints(t):
    """the text with the book's misprints corrected, and the notes"""
    notes = []
    for a, b, why in MISPRINTS:
        if a in t: t = t.replace(a, b); notes.append('"%s" -> "%s": %s' % (a, b, why))
    return t, notes
def misprint_note(notes):
    return (" (the book's misprint%s corrected: %s)" % ('s' if len(notes) > 1 else '', '; '.join(notes))) if notes else ''
PREP = 'in præparatione'

def hid(s, n=10):
    return hashlib.blake2b(s.encode('utf-8'), digest_size=8).hexdigest()[:n]

def plainl(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', src24.plain(s))).strip()

# ------------------------------------------------------------------ English: the site's existing English, by identical Latin
# SHARED (h1, 16 Dec 2026): the look-up is deterministic. Before, it took the first match in unsorted glob order over orig/ and
# data/, so that another machine or a fresh clone could give other English. Now:
#   1. the day's OWN former file first (orig/YYYY/MM-DD.json: the 1962 text that stood on that day; the day is set by Day());
#   2. then every file of orig/ in sorted order (orig/ only: the data/ files built from 1924 are outputs, never sources);
#   3. a source line whose "English" is its own Latin (the former site let the Latin stand alone where it had no English) is not
#      English and is never taken. A line with no English is not given the Latin: it gets EN_NONE.
# EN_NONE is the site's placeholder, not an empty line: js/office.js cell() drops the blank lines at the head of a block, so an
# empty English line first in a block (e.g. Prime's psalms, whose antiphon has no English) would put the Latin and English of the
# whole block out of line.
ORIG = os.path.join(HERE, 'orig')
EN_NONE = EN_PREP
SAME_IN_EN = re.compile(r'^(?:(?:a ?lleluia|amen) ?)+$')      # the only lines the same in both: Amen, Allelúia (<c>A</c>llelúia)
# former rows whose English is not the translation of their Latin line (never taken): the English of "... nos Rex Angelórum"
# set against "... nos Regína Angelórum" (the Saturday Office of Our Lady)
EN_WRONG = {'ad societatem civium supernorum perducat nos regina angelorum'}
def en_file(f, ix):
    """add the [Latin, English] rows of one former day file to ix (first entry wins), where the two blocks have the same number
    of lines"""
    try: d = json.load(open(f, encoding='utf-8'))
    except (ValueError, OSError): return ix
    if d.get('src') in ('b24', 'b24a'): return ix              # built from 1924: an output, not a source
    B = d.get('b', {})
    txt = lambda i: B.get(i) if i in B else COMMON.get(i)
    for h, rows in d.get('h', {}).items():
        for r in rows:
            if not isinstance(r, list) or len(r) != 2: continue
            a, b = txt(r[0]), txt(r[1])
            if not a or not b: continue
            al, bl = a.split('\n'), b.split('\n')
            if len(al) != len(bl): continue
            for x, y in zip(al, bl):
                if x.startswith('§') or not plainl(x): continue
                k = plainl(re.sub(r'^<r>[^<]*</r> ?', '', x))
                ey = re.sub(r'^<r>[^<]*</r> ?', '', y)
                if not plainl(ey): continue                                       # no English on this line
                if plainl(ey) == k and not SAME_IN_EN.match(k): continue          # the Latin standing alone: not English
                if k in EN_WRONG: continue
                if ('alleluia' in plainl(ey).replace(' ', '')) != ('alleluia' in k.replace(' ', '')): continue   # an Alleluia in one only
                ix.setdefault(k, ey)
    return ix
def en_index():
    """normalised Latin line -> English line, from every former day file in orig/, in sorted order"""
    ix = {}
    for f in sorted(glob.glob(os.path.join(ORIG, '*', '*.json'))): en_file(f, ix)
    return ix
_EN = None
_EN_OWN = {}
EN_DAY = None                                                 # the date whose former file is read first (set by Day())
# SHARED (en24, 17 Dec 2026): tools/office/b24/en24.json holds the English of the 1924 Latin lines that had none: the site's own
# English for the identical Latin, published translations (Douay-Rheims, the 1959 St Dominic Missal) and AI translations, each
# marked with its source and "published" or "AI". Read after the day's own former file, before the rest of orig/. Keys:
# "t|", "n|" (rubric), "h|" (heading) or "r|" (a label line alone) + the normalised Latin with <c> marks taken out.
EN24 = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'en24.json')
_E24 = None
def en24(kind, body):
    """the en24.json English for one Latin line (its <r> label taken off), or None"""
    global _E24
    if _E24 is None:
        _E24 = json.load(open(EN24, encoding='utf-8'))['lines'] if os.path.exists(EN24) else {}
        for k, v in list(_E24.items()):        # the English filed under a Latin line whose reading was corrected since: found under the corrected line too
            la = v.get('la', '')
            try: x = misprints(slips24.fix(slips24.rubrics(slips24.signs(la)[0])[0])[0])[0]
            except Exception: continue
            if x == la or '\n' in x: continue
            if k[0] in 'hr': y = re.sub(r'</?[hr]>', '', x)
            else: y = re.sub(r'^<r>[^<]*</r> ?', '', x)
            _E24.setdefault(k[:2] + plainl(re.sub(r'</?c>', '', y)), v)
    e = _E24.get(kind + '|' + plainl(re.sub(r'</?c>', '', body)))
    if e is None: return None
    src = re.sub(r'</?[nhrc]>', '', re.sub(r'^<r>[^<]*</r> ?', '', e.get('la', '')) if kind == 't' else e.get('la', ''))
    from finish24 import renumber
    en = renumber(e["en"], src, body)                     # the Latin line's own numbers (finish24.renumber: the key leaves digits out)
    if en is None: return None
    if kind == 't':
        m = re.match(r'^<c>(.)</c>', body)
        if m and en[:1].isalpha(): en = '<c>%s</c>%s' % (en[0], en[1:])
    return en
def english(la, read=None):
    """the English block for a Latin block, line by line; read: the same block as the reader had it, before its slips were corrected
    (slips24): the English may be filed under that reading"""
    if read is not None and read != la and read.count('\n') == la.count('\n'):
        a, b, c = english(la); x, y, z = english(read)
        if b == y and EN_PREP not in a: return a, b, c
        out = []; hits = 0
        for n, (p, q) in enumerate(zip(a.split('\n'), x.split('\n'))): out.append(q if EN_PREP in p and EN_PREP not in q else p)
        return '\n'.join(out), max(b, y), c
    global _EN
    if _EN is None: _EN = en_index()
    own = {}
    if EN_DAY:
        if EN_DAY not in _EN_OWN: _EN_OWN[EN_DAY] = en_file(os.path.join(ORIG, EN_DAY[:4], EN_DAY[5:] + '.json'), {})
        own = _EN_OWN[EN_DAY]
    out = []; hits = 0; need = 0
    for l in la.split('\n'):
        if l.startswith('§'): out.append(l); continue
        m = re.match(r'^(<r>[^<]*</r> ?)?(.*)$', l)
        pre, body = m.group(1) or '', m.group(2)
        if re.match(r'^<h>', body):
            e = en24('h', body)
            out.append('<h>%s</h>' % e if e is not None else body); continue    # otherwise en_guard() gives its English or EN_PREP
        if not plainl(body):
            e = en24('r', l) if pre else None
            out.append('<r>%s</r>' % e if e is not None else l); continue       # a label line (<r>...</r> only)
        need += 1
        k = plainl(body)
        e = own.get(k)
        if e is not None and 'English in preparation' in e: e = None          # a former file's own gap is not its English
        if re.match(r'^<n>', body):
            e = en24('n', body)
            out.append(pre + '<n>%s</n>' % (e if e is not None else EN_PREP)); continue
        if e is None: e = en24('t', body)
        if e is None: e = _EN.get(k)
        if e is not None: out.append(pre + e); hits += 1
        else: out.append(pre + EN_NONE)
    return '\n'.join(out), hits, need

# SHARED (f1b, 16 Dec 2026): never Latin in the English column (RULES § 2; checker EN-LATIN). Applied by Day.add to every English
# block, whether english() made it or the builder passed it. A heading or label line of the English block that is the Latin itself
# (the same line stands in the Latin block) is not English: it becomes
#   - a psalm heading: "Psalmus N" -> "Psalm N" (the rule already used for the psalm rows: proper24.prow, assemble24.psalm row);
#   - a heading: the site's existing English for that exact heading (orig/: e.g. "Hymnus" -> "Hymn", "Oratio" -> "Prayer"),
#     taken only where that English is itself a heading line; otherwise "English in preparation";
#   - any other label (book titles, "Léctio sancti Evangélii ...", "Canticum ...", "(Hom. 10 in Evang.)", "Cap. 2", "Isa. 60"):
#     "English in preparation". Scripture references ("Cap. 2", "Eccli. 45") count as Latin until Joseph rules otherwise
#     (EN_REFS_KEEP; NOW.md § 5): with EN_REFS_KEEP = True a pure reference (abbreviated book, numbers) would be kept as it stands.
# Marks the site's English uses as they are (℣. ℟. Ant. and the like, lines without letters) are kept. Any other English line
# identical to a line of the Latin block (other than Amen / Allelúia) is "English in preparation" too.
# DEFERRED (Joseph, 16 Dec 2026 23:15: "do not worry about the English at all"): en_guard is written and was tested on 12-17
# (EN-LATIN clean), but it is OFF, so that every built day stays as it is; turn it on with EN_GUARD = True when English resumes.
EN_GUARD = False
EN_REFS_KEEP = False
EN_MARKS = re.compile(r'^(?:℣\.?|℟\.?|V\.|R\.|Ant\.|\*|†|[\W\d_]*)$')
EN_REF = re.compile(r'^(?:(?:I{1,3}|[1-3]) )?[A-Z][a-z]{1,7}\.(?: ?(?:\d+|[IVXL]+)(?:[,.]? ?\d+(?:-\d+)?)?)?$')
def en_heading(t):
    """the site's existing English for a Latin heading (orig/), or None"""
    global _EN
    if _EN is None: _EN = en_index()
    k = plainl(t)
    if not k: return None
    e = _EN_OWN.get(EN_DAY, {}).get(k, _EN.get(k)) if EN_DAY else _EN.get(k)
    m = re.match(r'^<h>([^<]*)</h>$', e or '')
    if m and plainl(m.group(1)) and plainl(m.group(1)) != k: return m.group(1)
    return None
def en_guard(la, en):
    """the English block with no Latin left in it (see above)"""
    lat = set(x.strip() for x in la.split('\n'))
    out = []
    for l in en.split('\n'):
        s = l.strip()
        if not s or s.startswith('§') or s not in lat: out.append(l); continue
        mh = re.match(r'^<h>([^<]*)</h>$', s)
        mr = re.match(r'^<r>([^<]*)</r>$', s)
        if mh:
            if EN_MARKS.match(mh.group(1).strip()): out.append(l); continue
            e = en_heading(mh.group(1))
            out.append('<h>%s</h>' % (e or EN_PREP)); continue
        if mr:
            t = mr.group(1).strip()
            if EN_MARKS.match(t): out.append(l); continue
            mp = re.match(r'^Psalmus (\d.*)$', t)
            if mp: out.append('<r>Psalm %s</r>' % mp.group(1)); continue
            if EN_REFS_KEEP and EN_REF.match(t): out.append(l); continue
            out.append('<r>%s</r>' % EN_PREP); continue
        pre = re.match(r'^(<r>[^<]*</r> ?)?(.*)$', s)
        body = pre.group(2)
        if not plainl(body) or SAME_IN_EN.match(plainl(body)): out.append(l); continue
        p = pre.group(1) or ''
        out.append(p + ('<n>%s</n>' % EN_PREP if body.startswith('<n>') else EN_PREP))
    return '\n'.join(out)

# ------------------------------------------------------------------ text helpers
def blocks_between(bl, start, end=None, after=0, incl_end=False):
    i = next((k for k in range(after, len(bl)) if re.search(start, bl[k]['t'])), None)
    if i is None: return None
    if end is None: return bl[i:]
    j = next((k for k in range(i + 1, len(bl)) if re.search(end, bl[k]['t'])), len(bl))
    return bl[i:j + 1] if incl_end else bl[i:j]

def first(bl, pat, after=0):
    return next((b for b in bl[after:] if re.search(pat, b['t'])), None)

def vr(t):
    """'V. x R. y' -> versicle and response lines"""
    t = re.sub(r'^℣\.?\s*', 'V. ', t.strip())
    parts = re.split(r'\s(?=R\.? (?=[A-ZÁÉÍÓÚ]))', t)
    out = []
    for p in parts:
        p = p.strip()
        if re.match(r'^V\.? ', p): out.append('<r>℣.</r> ' + re.sub(r'^V\.? ', '', p))
        elif re.match(r'^R\.? ', p): out.append('<r>℟.</r> ' + re.sub(r'^R\.? ', '', p))
        else: out.append(p)
    return out

def ant_text(t):
    return re.sub(r'^.*?\bAnt\b\.?\s*', '', t, count=1).strip()

def gloria():
    b = blocks_between(S.blocks(80, 80), r'^Glória Patri, et Fílio, \*', r'^Sicut erat', incl_end=True)
    return [x['t'] for x in b], [x['pg'] for x in b]

# ------------------------------------------------------------------ the day being built
RULINGS24 = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rulings24.json'), encoding='utf-8'))['rulings']

class Day:
    def __init__(self, date, e):
        global EN_DAY
        self.date, self.e = date, e
        EN_DAY = date                     # SHARED (h1): english() reads this day's own former file first
        self.h = {}; self.b = {}; self.k = {}; self.q = []; self.x = []
        self.n = {'eye': 0, 'machine': 0, 'missing': 0}
    def add(self, hour, la, pages=(), eye=False, cite=None, en=None, missing=False):
        la = la.translate(MACRON)          # the reader's long marks: the book prints only acute accents
        capnote = False
        if la.startswith('<h>Capitulum</h>'):
            # p. 17 (pdf 95), after the chapter of Sunday Lauds: "R. Deo grátias. ¶ Sicque ad omnia Capitula respondetur
            # semper. Deo grátias." (read on the page image, 16 Dec 2026): every chapter is answered, printed or not
            la = re.sub(r'\s*R\. Deo grátias\.(\s*¶ Sicque ad omnia Capitula respondetur semper[:.,]? Deo grátias\.)?\s*$', '', la)
            if 'Deo grátias' not in la: la += '\n<r>℟.</r> Deo grátias.'; capnote = True
        fixed = []; read_ = la
        for a, b in SLIPS:
            if a in la: la = la.replace(a, b); fixed.append('%s → %s' % (a.strip(), b.strip()))
        la, sg = slips24.signs(la)
        la, cut = slips24.rubrics(la)                              # the rubrics printed after a piece are not its text
        la, fx = slips24.fix(la); fixed += sg + fx                      # whole words corrected against the page
        la, sg = slips24.signs(la); fixed += sg                         # once more: a sign beside a word that was only now set right
        la, mut = mutanda(la, cite or '', pages)
        la, mis = misprints(la)
        if missing:
            self.n['missing'] += 1
        else:
            self.n['eye' if eye else 'machine'] += 1
        head_ = la.startswith('<n>Deinde, nisi Preces dicendæ fuerint') and hour == 'Prima'          # the heading of the Confíteor, as on the other days
        if en is None: en = english(la, read_)[0]
        if head_:
            la = '<h>Confiteor</h>\n' + la
            if not en.startswith('<h>'): en = '<h>I Confess</h>\n' + en
        if EN_GUARD: en = en_guard(la, en)                         # SHARED (f1b): never Latin in the English column (deferred)
        li, ei = hid(self.date + hour + la), hid(self.date + hour + 'en' + en)
        self.b[li] = la; self.b[ei] = en
        c = cite or (S.cite(pages, machine=not eye) if pages else '')
        if capnote: c += '; "℟. Deo grátias" by the rubric p. 17 (pdf 95): "Sicque ad omnia Capitula respondetur semper"'
        fixed = sorted(dict.fromkeys(fixed))          # in one order whatever module corrected a word first (SLIPS grows with the modules a run has loaded: the Te Deum of 7 days, gate54, 22 Dec 2026)
        if fixed: c += ' (the reader\'s slip%s corrected: %s)' % ('s' if len(fixed) > 1 else '', '; '.join(fixed))
        c += misprint_note(mis) + mut
        if cut: c += '; printed there but not part of the text: ' + '; '.join('"%s"' % (x if len(x) < 160 else x[:150] + '...') for x in cut)
        if missing: c = (c + ' — ' if c else '') + PREP
        if c: self.k[li] = c
        self.h.setdefault(hour, []).append([li, ei])
    def question(self, hour, slot, text, page, **kw):
        for r_ in RULINGS24:      # questions settled by close reading (rulings24.json)
            if 'status' not in kw and r_['slot'] == slot and text.startswith(r_['starts']): kw = dict(kw, status='settled', ruling=r_['ruling'])
        self.q.append(dict({'date': self.date, 'hour': hour, 'slot': slot, 'question': text, 'page': page}, **kw))
    def preces_major(self, e):          # called by season24 and sancti24 where the Preces of these ferias are set
        if not re.match(r'^(5aw|Quad6[mtw])$', e.get('key') or ''): return
        self.question('Laudes', 'Preces of a major feria', 'Ash Wednesday and Monday to Wednesday of Holy Week with the Memoria of a Duplex or of another feast: are the Preces said?',
                      'Brev. S.O.P. 1924, § XLII n. 5, p. [48] (pdf 68); p. 457 (pdf 535); p. 458 (pdf 536); p. 531 (pdf 609); p. 536 (pdf 614); Ordo S.O.P. 1944, 23 Feb., 3-5 Apr.', status='settled',
                      ruling='Yes, decided by the coordinator, 22 Dec 2026. The general rule (§ XLII n. 5) "omnes Preces cessant in Feriis, in quibus fieri debet Memoria Totius Duplicis communis vel Duplicis" gives way to the '
                             'place of the day itself: the Kyrie eléison and Pater noster are printed at Lauds of Ash Wednesday (p. 457), and p. 458 orders "Ab hac die usque ad Feriam iv ante Cenam Domini inclusive, quando fit '
                             'Officium de Feria, non omittantur Preces ... ad Nonam"; Monday of Holy Week, whose order is kept to None of the Wednesday (p. 532), prints the Preces at Lauds and orders them at Prime ("Deinde dicantur Preces") and at the Little Hours (p. 531, pdf 609). The Ordo of the Order for 1944, each day with a Duplex commemorated or impeded: 23 Feb., 3 and 4 Apr. "Preces et Prostr. ad omnes Horas", '
                             '5 Apr. "Preces et Prostr. usque ad Nonam incl."; so on the Wednesday of Holy Week none at Vespers ("Non dicantur Preces.", p. 536) and Compline.')
    def missing(self, hour, head, why, page=''):
        self.add(hour, '<h>%s</h>\n<n>%s: %s</n>' % (head, PREP, why), missing=True, cite=page)

def lines_of(bl):
    """the blocks' texts, a word broken over two blocks joined ("Be- | nefactórum")"""
    out = []; pg = []
    for b in bl:
        if out and re.search(r'\w-$', out[-1]) and b['t'][:1].islower(): out[-1] = out[-1][:-1] + b['t']
        else: out.append(b['t'])
        pg.append(b['pg'])
    return out, pg

# ------------------------------------------------------------------ psalms
_used = set()
def psalm_at(b):
    """the psalms24 part whose printed heading is this block"""
    for k, r in PS.items():
        if r.get('pages') and k not in _used and r['head'] == b['t'] and r['pages'][0] in (b['pg'], b['pg'] + 1):
            return k
    for k, r in PS.items():
        if r.get('pages') and r['head'] == b['t'] and r['pages'][0] in (b['pg'], b['pg'] + 1): return k
    return None

# SHARED FIX (advent helper, 16 Dec 2026): the number of a psalm's division from the heading as parsed (psalter24.heading reads
# "vj x", "ix x |", "J" as 6, 9, 1); a heading read without a number keeps none ("Psalmus 101," p. 195, pdf 273, as printed); the
# heading of 9:12 is read "iij" by the reader and "ij" on the page image (p. 7, pdf 83)
ROMAN = ['', 'j', 'ij', 'iij', 'iv', 'v', 'vj', 'vij', 'viij', 'ix', 'x', 'xj', 'xij', 'xiij', 'xiv', 'xv', 'xvj', 'xvij', 'xviij', 'xix', 'xx', 'xxj', 'xxij']
DIV_EYE = {'9:12': 2}
def psalm_head(key, whole=False):
    r = PS[key]
    if r['head'].startswith('Canticum'):
        return '<r>%s</r>' % r['head'] + ('\n<r>%s</r>' % r['ref'] if r.get('ref') else '')
    froms = sorted({int(x['from']) for x in PS.values() if x.get('psalm') == r['psalm'] and not x['head'].startswith('Canticum')})
    if whole or len(froms) == 1: return '<r>Psalmus %d</r>' % r['psalm']
    hd = ps_heading(r['head'])
    d = DIV_EYE.get(key) or (hd[2] if hd and hd[2] else None)
    return '<r>Psalmus %d%s</r>' % (r['psalm'], (', ' + ROMAN[d]) if d else '')

def psalm_rows(key, ant=None, ant_pg=None):
    """an antiphon, the psalm (§ shard line), Glória Patri, the antiphon again"""
    r = PS[key]
    head = psalm_head(key)
    gl, gp = gloria()
    la = (['<r>Ant.</r> ' + ant] if ant else []) + [head, '§' + r['la']] + gl + (['<r>Ant.</r> ' + ant] if ant else [])
    pages = list(r['pages']) + gp + ([ant_pg] if ant_pg else [])
    en_body = english('\n'.join((['<r>Ant.</r> ' + ant] if ant else []) + gl + (['<r>Ant.</r> ' + ant] if ant else [])))[0].split('\n')
    a = 1 if ant else 0
    en = en_body[:a] + [head.replace('Psalmus', 'Psalm'), '§' + r['en_id']] + en_body[a:]
    return '\n'.join(la), '\n'.join(en), pages, r

def section_psalms(bl, season='adv'):
    """[(psalms24 key, antiphon text, antiphon page)] in the order printed; each psalm's antiphon is the one printed after it
    (or after the last of the psalms it serves), the season's own where there is one ("In Adventu"), never the Paschal one"""
    heads = [i for i, b in enumerate(bl) if ps_heading(b['t'], b['cat'])]
    out = []
    for n, i in enumerate(heads):
        k = psalm_at(bl[i])
        if not k: continue
        _used.add(k)
        nxt = heads[n + 1] if n + 1 < len(heads) else len(bl)
        cands = [b for b in bl[i + 1:nxt] if re.search(r'\bAnt\b', b['t'][:40])]
        out.append([k, cands])
    res = []
    for n, (k, cands) in enumerate(out):
        pick = None
        for b in cands:
            lab = b['t'][:40]
            if re.search(r'Paschal', lab) and not re.search(r'Extra', lab): continue
            if season == 'adv' and re.search(r'Advent', lab): pick = b; break
            if pick is None and not re.search(r'Advent|Quadrag|Passion', lab): pick = b
        res.append([k, pick])
    # a psalm with no antiphon after it shares the next one's (divisions said under one antiphon)
    for n in range(len(res) - 1, -1, -1):
        if res[n][1] is None and n + 1 < len(res): res[n][1] = res[n + 1][1]
    return [(k, ant_text(b['t']) if b else None, b['pg'] if b else None) for k, b in res]

# ------------------------------------------------------------------ the Advent feria (Proper of Time, p. 215: pdf 293)
FERIA = {0: 'f2', 1: 'f3', 2: 'f4', 3: 'f5', 4: 'f6', 5: 'sab', 6: 'dom'}
FERIA_LA = {'f2': 'FERIA SECUNDA', 'f3': 'FERIA TERTIA', 'f4': 'FERIA QUARTA', 'f5': 'FERIA QUINTA', 'f6': 'FERIA SEXTA', 'sab': 'SABBATO'}
RUB293 = 'Brev. S.O.P. 1924, pp. 214-215 (pdf 292-293), In Officio feriali per Adventum'

def advent_unit(date):
    """the Proper of Time's own pages of this feria (lessons, Benedictus and Magnificat antiphons)"""
    d = datetime.date.fromisoformat(date)
    adv4 = datetime.date(d.year, 12, 25) - datetime.timedelta(days=(datetime.date(d.year, 12, 25).weekday() + 1) % 7 or 7)
    week = 4 - (-(-(adv4 - d).days // 7)) if d < adv4 else 4
    f = FERIA[d.weekday()]
    return week, f

def tempora_feria(week, f):
    """the Proper of Time's blocks for this feria: from its heading to the next feria's"""
    rng = {1: (293, 297), 2: (301, 306), 3: (310, 316), 4: (323, 326)}[week]          # weeks I, II: 17 Dec 2026, for the Vigil of S. Andrew
    bl = S.blocks(*rng)
    names = {'f2': 'FERIA SECUNDA', 'f3': 'FERIA TERTIA', 'f4': 'FERIA QUARTA', 'f5': 'FERIA QUINTA', 'f6': 'FERIA SEXTA', 'sab': 'SABBATO'}
    i = next((k for k, b in enumerate(bl) if b['t'].upper().startswith(names[f]) and b['cat'] == 'Section-header'), None)
    if i is None: return []
    j = next((k for k in range(i + 1, len(bl)) if bl[k]['cat'] == 'Section-header' and re.match(r'^(FERIA|SABBATO|DOMINICA|IN VIGILIA)', bl[k]['t'].upper())), len(bl))
    return bl[i:j]

def vigil_andrew():
    """the Homily of the Vigil (pdf 1035-1036), its lessons without the rubric printed between them"""
    import sancti24
    bl = sancti24.blocks(1035, 1036); i = next(k for k, b in enumerate(bl) if b['t'] == 'IN NOCTURNO'); j = next(k for k, b in enumerate(bl) if b['t'].startswith('In Laudibus Memoria S. Saturnini'))
    return [b for b in bl[i:j] if not b['t'].startswith('RR. de Feria')]

def opening(day, hour, credo=False):
    """Pater noster and (at Matins and Prime) Credo said secretly, then V. Deus in adjutorium (p. 73, pdf 151; p. 1, pdf 77)"""
    rub = first(psec24.sections()[('f2', 'prim')], r'^Dicto secreto Pater noster')
    bl = S.blocks(77, 77)
    dia = first(bl, r'^V\. Deus in adjutórium')
    pages = [rub['pg'], dia['pg']]
    # SHARED FIX (advent helper, 16 Dec 2026): Matins begins with "V. Dómine lábia mea apéries" before "V. Deus in adjutórium"
    # (p. 1, pdf 77; p. 389, pdf 467: "Dicto Pater noster, et Credo, V. Dómine lábia, et V. Deus in adjutórium, Glória Patri.
    # Sicut erat. Allelúia. immediate dicatur."; p. 348, pdf 426: "statim post Dómine lábia mea apéries, et Deus in adjutórium")
    if hour == 'Matutinum':
        rub = first(S.blocks(467, 467), r'^Dicto Pater noster, et Credo, V\. Dómine lábia')
        dl = first(bl, r'^V\. Dómine lábia mea apéries')
        la = '<h>Incipit</h>\n<n>%s</n>\n' % rub['t'] + '\n'.join(vr(dl['t'])) + '\n' + '\n'.join(vr(re.sub(r' Glória Patri.*$', '', dia['t'])))
        pages = [rub['pg'], dl['pg'], dia['pg']]
    else:
        la = '<h>Incipit</h>\n<n>%s</n>\n' % rub['t'] + '\n'.join(vr(re.sub(r' Glória Patri.*$', '', dia['t'])))
    gl = re.search(r'(Glória Patri.*?Amen\.)\s*(.*)$', dia['t'])
    la += '\n' + gl.group(1) + ('\n' + gl.group(2) if gl.group(2) else '')
    day.add(hour, la, pages)

# SHARED (advent helper, 16 Dec 2026): before the first lesson of each Nocturn, p. 389 (pdf 467): "Post V. dicto Pater noster
# secreto, subjungatur alte: Et ne nos indúcas in tentatiónem. R. Sed líbera nos a malo. ¶ Et hoc semper observetur ante j
# Lectionem et iv et vij, nisi in triduo ante Pascha, et nisi in Officio Defunctorum. Quo dicto, sequitur: Jube domne benedícere."
# Call it before lesson j (three lessons) or before j, iv and vij (nine lessons).
def pater_ante_lectionem(day, hour):
    bl = S.blocks(467, 467)
    b = first(bl, r'^Post V\. dicto Pater noster secreto')
    m = re.match(r'^(Post V\. dicto Pater noster secreto, subjungatur alte:)\s*(Et ne nos indúcas in tentatiónem\.)\s*R\.\s*(Sed líbera nos a malo\.)$', b['t'])
    if not m: raise SystemExit('p. 389 (pdf 467): the rubric before the lessons not read as expected: %r' % b['t'])
    j = first(bl, r'^¶ Et hoc semper observetur ante j Lectionem')
    if 'Quo dicto, sequitur: Jube domne benedícere.' not in j['t']: raise SystemExit('p. 389 (pdf 467): "Jube domne benedícere" not read')
    day.add(hour, '<n>%s</n>\n<r>℣.</r> %s\n<r>℟.</r> %s\nJube domne benedícere.' % m.groups(), [b['pg']], eye=True,
            cite=S.cite([b['pg']], machine=False) + ' — read on the page image (16 Dec 2026): "Post V. dicto Pater noster secreto ... Et hoc semper observetur ante j Lectionem et iv et vij ... Quo dicto, sequitur: Jube domne benedícere."')

def conclusion(day, hour, terminandi=True):
    """Dóminus vobíscum, Benedicámus Dómino (p. 32, pdf 110), and the ending of the Hours under its condition (pp. 47-48)"""
    bl = S.blocks(110, 110)
    dv, bd = first(bl, r'^Dóminus vobíscum'), first(bl, r'^Benedicámus Dómino')
    day.add(hour, '<h>Conclusio</h>\n' + '\n'.join(vr('V. ' + dv['t']) + vr('V. ' + bd['t'])), [dv['pg'], bd['pg']])
    if terminandi:
        day.add(hour, '<h>Modus terminandi Horas</h>\n' + TERM['p47'], [125], cite=TERM['p47_cite'])
        day.add(hour, TERM['p48'], [126], eye=True, cite=TERM['p48_cite'])

def collect_of_week(week):
    """the Sunday's prayer, said on the ferias of its week ("Oratio Dominicæ", pp. 77, 87)"""
    rng = {1: (292, 292), 2: (301, 301), 3: (306, 310), 4: (319, 323)}[week]
    bl = S.blocks(*rng)
    i = next(k for k, b in enumerate(bl) if b['t'] == 'Oratio' or b['t'].startswith('Oratio '))
    b = bl[i + 1] if bl[i]['t'] == 'Oratio' else bl[i]
    return re.sub(r'^Oratio\s+', '', b['t']), b['pg']

def advent_minor(hour_key):
    """the Advent part of an Hour in the Psalter's Feria II (antiphon, chapter, short responsory, versicle, preces)"""
    sec = psec24.sections()
    src = {'prim': ('f2', 'prim', 0), 'tert': ('f2', 'tert', 0), 'sext': ('f2', 'sext', 0), 'non': ('f2', 'sext', 1)}[hour_key]
    if hour_key == 'non' and ('f2', 'non') in sec: src = ('f2', 'non', 0)          # proper24 has split Monday's None off Sext
    bl = sec[(src[0], src[1])]
    idx = [k for k, b in enumerate(bl) if re.match(r'^A DOMINICA I ADVENTUS', b['t'])]
    i = idx[src[2]]
    j = next((k for k in range(i + 1, len(bl)) if re.match(r'^(AB OCTAVA|A FERIA|A DOMINICA|A SEPTUAG)', bl[k]['t'])), len(bl))
    return bl[i:j]

# the benedictions of an Office of three lessons, by the rubric of p. 390 (pdf 468), read on the page image 16 Dec 2026 (the earlier
# ruling "in every Office of three lessons the benedictions of the III Nocturn" was wrong and is withdrawn). The texts: p. [56]
# (pdf 76), read by eye (fix/psalter.json), as proper24.BEN.
BENED = {'j': FIXP['benedictiones']['n3_sine_hom'][0], 'hom': FIXP['benedictiones']['n3'][0],
         1: FIXP['benedictiones']['n3'][1], 2: FIXP['benedictiones']['n3'][2]}
BEN3_RUB = ('p. 390 (pdf 468): "Quando autem dicuntur tantum tres Lectiones tunc etiam dicendæ sunt tantum tres Benedictiones juxta '
            'ordinem Nocturnorum. Tres namque primæ dicentur Feria ij et Feria v, tres secundæ Feria iij et Feria vj, ultimæ vero tres '
            'Feria iv et Sabbato, quando in eo de Beata Maria Virgine non fit Officium."')
BEN3_HOM = ('p. 390 (pdf 468): "Quotiescumque autem in aliqua Feria aut in Officio trium Lectionum legitur Homilia, vel pars ejus, toties '
            'dicendæ sunt Benedictiones tertii Nocturni, scilicet Evangélica léctio, cum duabus sequentibus"')
BEN3_CITE = 'Brev. S.O.P. 1924, p. [56] (pdf 76), Benedictiones ante Lectiones in Matutinis, %s, read by eye (fix/psalter.json); %s'
def benedictions_three(date, homily, season=''):
    """the three benedictions of an Office of three lessons (p. 390, pdf 468): [(text, cite)]. A Homily (or part of one) read in
    any of the lessons: the III Nocturn's, "Evangélica léctio" and the two following; otherwise by the day of the week: Feria ij
    and v the I Nocturn's, Feria iij and vj the II Nocturn's, Feria iv and Saturday the III Nocturn's ("Si non fuerit Homilia",
    p. [56]: "Ille nos benedícat"). Our Lady's Saturday Office has her own (p. [56]) and is not handled here."""
    B = FIXP['benedictiones']
    if homily:
        return [(t, BEN3_CITE % ('In III Nocturno, "Si fuerit Homilia"', BEN3_HOM)) for t in B['n3']]
    wd = datetime.date.fromisoformat(date).weekday()           # Monday 0
    if wd == 6:
        if season != 'pasch': raise SystemExit('%s: three lessons on a Sunday outside Paschaltide' % date)
        return [(t, BEN3_CITE % ('In I Nocturno', 'p. 390 (pdf 468): "Tempore vero Paschali, Dominica die, quando non legitur '
                                  'Evangelium et Homilia, tres primæ Benedictiones dentur."')) for t in B['n1']]
    n = {0: 1, 3: 1, 1: 2, 4: 2, 2: 3, 5: 3}[wd]
    ts = B['n1'] if n == 1 else B['n2'] if n == 2 else B['n3_sine_hom'] + B['n3'][1:]
    return [(t, BEN3_CITE % ('In %s Nocturno' % ['', 'I', 'II', 'III'][n] + (', "Si non fuerit Homilia"' if n == 3 and k == 0 else ''), BEN3_RUB))
            for k, t in enumerate(ts)]
HAEC = 'Hæc dicit Dóminus Deus: Convertímini ad me, et salvi éritis.'
HAEC_NOTE = '"Hæc dicit..." written out from p. 215 (pdf 293), as printed at lesson j (ruling)'
# p. 390 (pdf 468): "Per hanc clausulam Tu autem, terminantur semper Lectiones, nisi in triduo ante Pascha, in die Animarum,
# et in Officio Defunctorum, et nisi ubi loco Tu autem, erit signatum ut dicatur: Hæc dicit Dóminus Deus, etc."
# the clausula as printed in full at pp. 21, 48 (pdf 99, 126) and p. 395 (pdf 473): "Tu autem Dómine miserére nostri. R. Deo grátias."
TU = 'Tu autem Dómine miserére nostri.'
TU_NOTE = '"Tu autem..." added by the rubric p. 390 (pdf 468), text as printed p. 21 (pdf 99)'
STRUCT = r'^(Lectio\b|R\.|V\.\s*(j|ij|iij)\.|Ad (Benedictus|Magnificat)|Ante Laudes|Oratio|Léctio|De |Homil|Incipit|\(|¶|Finita|IN [IV]+ NOCTURNO|AD )'

def resp_lines(t):
    """'R. j. A * B. V. C. — D. — Glória. — D.' -> the responsory, its verse and the repetitions as printed (the book's cues
    are not written out)"""
    t = re.sub(r'^R\.\s*([ijvx]+\.\s*)?', '', re.sub(r'\s+', ' ', t.strip()))
    m = re.search(r'\sV\.\s', t) or re.search(r'\sV\s(?=[A-ZÁÉÍÓÚ])', t)    # SHARED (h1): the reader's "V" for "V." (pdf 374, 437)
    r, rest = (t[:m.start()], t[m.end():]) if m else (t, '')
    out = ['<r>℟.</r> ' + r.strip()]
    parts = [p.strip() for p in re.split(r'\s*—\s*', rest)] if rest else []
    if parts:
        out.append('<r>℣.</r> ' + parts[0])
        for p in parts[1:]:
            if p: out.append(('<r>℣.</r> ' if p.startswith('Glória') else '<r>℟.</r> ') + p)
    return out

def responsories(bl):
    """{numeral: (text, pages)} for every 'R. n.' block, with the blocks that continue it"""
    out = {}; i = 0
    while i < len(bl):
        m = re.match(r'^R\.\s*([ijvx]+)\.\s', bl[i]['t'])
        if not m: i += 1; continue
        grp = [bl[i]]; k = i + 1
        while k < len(bl) and bl[k]['cat'] == 'Text' and (not re.match(STRUCT, bl[k]['t']) or re.match(r'^V\. (?![ijv]+\.)', bl[k]['t'])):
            grp.append(bl[k]); k += 1
        tl, tp = lines_of(grp)
        out.setdefault(m.group(1), (' '.join(tl), tp)); i = k
    return out

def feria_lessons(T):
    """[(heading lines, text lines, pages)] of Lectio j, ij, iij of a feria of the Proper of Time: the titles printed before the
    first lesson ("De Isaía Prophéta", "Léctio sancti Evangélii...", "Cap."), the text (blocks of one column joined), the
    homily's title and source on lines of their own; an Isaian lesson ending "Hæc dicit..." gets the clausula as printed at
    lesson j, p. 215 (ruling 16 Dec 2026), and "R. Deo grátias" on its own line"""
    idx = [k for k, b in enumerate(T) if re.match(r'^Lectio (j|ij|iij)\b', b['t'])]
    res = []
    for n, i in enumerate(idx):
        hl = []; pg = [T[i]['pg']]
        if n == 0:
            k = i - 1; pre = []
            while k >= 0 and not re.match(r'^(Invitatorium|FERIA|SABBATO|AD MATUTINUM|QUATUOR)', T[k]['t']):
                pre.insert(0, T[k]); k -= 1
            hl += ['<r>%s</r>' % re.sub(r'\s+', ' ', b['t']) for b in pre]; pg += [b['pg'] for b in pre]
        cap = re.sub(r'^Lectio [ijv]+\s*', '', T[i]['t']).strip()
        if cap: hl.append('<r>%s</r>' % cap)
        end = idx[n + 1] if n + 1 < len(idx) else len(T)
        body = []
        for b in T[i + 1:end]:
            if re.match(r'^(R\.\s*[ijvx]+\.\s|Ad (Benedictus|Magnificat))', b['t']): break
            body.append(b)
        lines = []
        for b in body:
            t = re.sub(r'\s+', ' ', b['t']); pg.append(b['pg'])
            if re.match(r'^(Homil|\(|Cap\.\s*[IVXLC\d]+\.?$|Léctio sancti)', t): lines.append('<r>%s</r>' % t); continue
            if lines and not lines[-1].startswith('<r>'):
                lines[-1] = lines[-1][:-1] + t if re.search(r'\w-$', lines[-1]) and t[:1].islower() else lines[-1] + ' ' + t
            else: lines.append(t)
        last = lines[-1]
        if re.search(r'Hæc dicit\.\.\.?$', last):
            lines[-1] = re.sub(r'Hæc dicit\.\.\.?$', HAEC, last) + HAEC_NOTE; lines.append('<r>℟.</r> Deo grátias.')
        elif re.search(r'\sR\. Deo grátias\.$', last):
            lines[-1] = re.sub(r'\s*R\. Deo grátias\.$', '', last); lines.append('<r>℟.</r> Deo grátias.')
        else:   # printed with no ending: the clausula Tu autem, by the rubric p. 390
            lines[-1] = last + ' ' + TU + TU_NOTE; lines.append('<r>℟.</r> Deo grátias.')
        res.append((hl, lines, pg))
    return res

def build_feria_advent(date, e):
    """an Advent feria, 17-23 December, not an Ember day: Brev. 1924 pp. 214-215 (pdf 292-293)"""
    day = Day(date, e)
    week, f = advent_unit(date)
    sec = psec24.sections()
    T = tempora_feria(week, f)
    col, colpg = collect_of_week(week)
    # ---------------- Matins
    H = 'Matutinum'
    opening(day, H)
    inv = first(T, r'^Invitatorium') or first(S.blocks(293, 293), r'^Invitatorium Regem')
    it = re.sub(r'^Invitatorium\s+', '', inv['t'])
    full, part = it.replace('* ', ''), it.split('* ')[-1]
    ps94 = PS['94:1']
    L = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + it]
    for kind, l in ps94['lines']:
        if kind == 'v': L.append(l)
        elif 'integrum' in l: L.append('<r>Ant.</r> ' + full)
        elif 'altera' in l: L.append('<r>Ant.</r> ' + part)
    day.add(H, '\n'.join(L), [inv['pg'], 293] + ps94['pages'])
    hb = blocks_between(sec[('f2', 'mat')], r'^PER ADVENTUM', r'Amen\.$', incl_end=True)
    hl, hp = lines_of([b for b in hb[1:] if b['t'] != 'Hymnus'])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    pss = [x for x in section_psalms(sec[(f, 'mat')], 'adv') if not x[0].startswith('94:')]
    if f == 'f4':
        day.question(H, 'psalms', 'Feria IV: "sumptis quidem in Feria IV tribus ultimis Antiphonis et Psalmis de 2 loco" — the second place is not yet read', RUB293)
    for n, (k, a, apg) in enumerate(pss):
        la, en, pg, r = psalm_rows(k, a, apg)
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en))
    v = first(sec[(f, 'mat')], r'^In feriali Officio Adventus')
    vi = sec[(f, 'mat')].index(v)
    vv = sec[(f, 'mat')][vi + 1]
    day.add(H, '\n'.join(vr(vv['t'])), [vv['pg']])
    day.question(H, 'Benedictiones', 'Q9: which Benedictions are given before the three lessons of a ferial Office?', 'Brev. S.O.P. 1924, p. 390 (pdf 468); p. [56] (pdf 76)',
                 status='settled', ruling='From the book, p. 390 (pdf 468), read on the page image: "Quando autem dicuntur tantum tres Lectiones tunc etiam dicendæ sunt tantum tres Benedictiones juxta ordinem Nocturnorum. Tres namque primæ dicentur Feria ij et Feria v, tres secundæ Feria iij et Feria vj, ultimæ vero tres Feria iv et Sabbato, quando in eo de Beata Maria Virgine non fit Officium." and "Quotiescumque autem in aliqua Feria aut in Officio trium Lectionum legitur Homilia, vel pars ejus, toties dicendæ sunt Benedictiones tertii Nocturni, scilicet Evangélica léctio, cum duabus sequentibus". The earlier ruling (16 Dec 2026: "in every Office of three lessons the benedictions of the III Nocturn") was wrong and is withdrawn.')
    ember = e['key'] in ('Adv3w', 'Adv3f', 'Adv3s')
    vig = e['key'] == 'S1129v'          # the Vigil of S. Andrew, p. 961 (pdf 1035-1036): "Officium fit de Feria ut in Psalterio, præter Lectiones quæ dicuntur de Homilia Vigiliæ ut infra, cum RR. tamen Feriæ currentis"
    LES = feria_lessons(vigil_andrew() if vig else T)
    if len(LES) != 3: raise SystemExit('%s: %d lessons found' % (date, len(LES)))
    if ember:
        RS = responsories(T)                                   # the Ember day's own, printed with its lessons
        rnum = ['j', 'ij', 'iij']; rcite = None
    elif week < 3:
        import adventus24
        RS = {n: (x['l'][0], x['pg']) for n, x in zip(['j', 'ij', 'iij'], adventus24.scripture(date)[1])}; rnum = ['j', 'ij', 'iij']; rcite = None
    else:
        # § IX n. 1 (p. [20]-[21]): Mon/Thu the first three of the Sunday's, Tue/Fri the middle three, Wed/Sat the last three
        RS = responsories(S.blocks(*{3: (306, 310), 4: (319, 323)}[week]))
        rnum = {'f2': ['j', 'ij', 'iij'], 'f5': ['j', 'ij', 'iij'], 'f3': ['iv', 'v', 'vj'], 'f6': ['iv', 'v', 'vj'],
                'f4': ['vij', 'viij', 'ix'], 'sab': ['vij', 'viij', 'ix']}[f]
        rcite = 'Rubricæ generales § IX n. 1 (p. [20]-[21]): Mon/Thu the first three of the Sunday\'s, Tue/Fri the middle three, Wed/Sat the last three'
    homily = any(l.startswith('<r>Homil') for hl, bl_, pg in LES for l in hl + bl_)
    BEN3 = benedictions_three(date, homily, e['season'])
    for n, (hl, bl_, pg) in enumerate(LES):
        if n == 0: pater_ante_lectionem(day, H)          # SHARED FIX (advent helper): p. 389 (pdf 467)
        # p. 390 (pdf 468): "Jube domne benedícere omnibus semper præmittitur Benedictionibus." (before lesson j it ends the
        # Pater row above, as p. 389 prints it)
        day.add(H, '<h>Benedictio</h>\n' + ('Jube domne benedícere.\n' if n else '') + BEN3[n][0] + '\n<r>℟.</r> Amen.', [76, 468], eye=True,
                cite=BEN3[n][1] + ('; "Jube domne benedícere" by p. 390 (pdf 468): "omnibus semper præmittitur Benedictionibus"' if n else ''))
        la = '<h>Lectio %s</h>\n' % ['j', 'ij', 'iij'][n] + '\n'.join(hl + bl_)
        c = S.cite(pg)
        if HAEC_NOTE in la: c += '; ' + HAEC_NOTE
        if TU_NOTE in la: c += '; ' + TU_NOTE
        day.add(H, la.replace(HAEC_NOTE, '').replace(TU_NOTE, ''), pg, cite=c)
        rk = rnum[n]
        if rk not in RS: raise SystemExit('%s: responsory %s not found' % (date, rk))
        rt, rp = RS[rk]
        day.add(H, '<h>Responsorium %s</h>\n' % ['j', 'ij', 'iij'][n] + '\n'.join(resp_lines(rt)), rp,
                cite=S.cite(rp) + (('; R. %s of the Sunday, by ' % rk) + rcite if rcite else ''))
    if ember:
        day.question(H, 'Lectiones', 'The Ember day\'s three lessons (Gospel and Homily) are printed without an ending: is "Tu autem..." written after each?', 'Brev. S.O.P. 1924, pp. 21, 210, 390 (pdf 99, 288, 468)', status='settled', ruling='Ruling 16 Dec 2026: yes, by p. 390 (pdf 468): "Per hanc clausulam Tu autem, terminantur semper Lectiones, nisi in triduo ante Pascha, in die Animarum, et in Officio Defunctorum, et nisi ubi loco Tu autem, erit signatum ut dicatur: Hæc dicit Dóminus Deus, etc."; text as printed p. 21 (pdf 99)')
    day.question(H, 'Responsoria', 'The responsories are shown as printed: the repetitions are the book\'s cues ("— Póntifex.", "— Glória.", "— Et."), not written out. Write them out in full?', 'Brev. S.O.P. 1924 (e.g. pp. 236-238, pdf 314-316)', status='settled', ruling='Ruling 16 Dec 2026: shown as the book prints them (the cue after the dash is the part of the responsory from the asterisk, repeated); not written out')
    tdn = first(S.blocks(293, 293), r'^dum ordinem Nocturnorum')
    day.add(H, '<n>Non dicitur Te Deum, nec ultimum R. resumitur.</n>', [tdn['pg']])
    # ---------------- Lauds
    H = 'Laudes'
    va = blocks_between(sec[(f, 'vante')], r'(^|ANTE LAUDES )IN ADVENTU', r'^(AB |A DOMINICA|DOMINICIS)')
    vb = first(va, r'^Ant(e|\.) Laudes')
    day.add(H, '<h>Versus ante Laudes</h>\n' + '\n'.join(vr(re.sub(r'^X\.', 'V.', re.sub(r'^Ant(e|\.) Laudes\s*', '', vb['t'])))), [vb['pg']])
    opening(day, H)
    pl = [x for x in section_psalms(sec[(f, 'laud2')], 'adv') if 'zachariae' not in x[0]]
    # proper antiphons, 17-23 December (p. 239, pdf 317): on the six ferias before the Vigil, at Lauds only, over the usual psalms
    pa = blocks_between(S.blocks(317, 318), r'^' + FERIA_LA[f] + r'$', r'^(FERIA|SABBATO|IN DIE)')
    ants = []
    for b in pa:      # an antiphon printed over two blocks ("... Dómini: de-" | "scéndat super nos ...", pdf 318)
        if re.match(r'^\d\. ', b['t']): ants.append(dict(b))
        elif ants and b['cat'] == 'Text' and not re.match(r'^(Antiphonæ|¶)', b['t']):
            ants[-1]['t'] = ants[-1]['t'][:-1] + b['t'] if re.search(r'\w-$', ants[-1]['t']) else ants[-1]['t'] + ' ' + b['t']
    if int(date[8:]) < 17 or date[5:7] != '12': ants = [{'t': a0, 'pg': apg0} for k, a0, apg0 in pl]          # "usque ad diem 16 Decembris inclusive sub suis Antiphonis ut in Psalterio" (p. 215, pdf 293)
    if len(ants) != 5 or len(pl) != 5: raise SystemExit('%s Lauds: %d antiphons, %d psalms' % (date, len(ants), len(pl)))
    for n, ((k, a0, apg0), ab) in enumerate(zip(pl, ants)):
        la, en, pg, r = psalm_rows(k, re.sub(r'^\d\. ', '', ab['t']), ab['pg'])
        if k.startswith('50:') and len(r['verses']) < 5: raise SystemExit('Ps 50 printed by its incipit only at %s' % r['cite'])
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en))
    day.question(H, 'antiphons', 'Lauds: the proper antiphons are said "super Psalmos Feriales consuetos" (p. 239, pdf 317); the psalms are those of the second place (p. 215, pdf 293). Before the psalm the site shows each antiphon in full: the book marks no point where an antiphon is only begun.', 'Brev. S.O.P. 1924, pp. 215, 239 (pdf 293, 317)', status='settled', ruling='Ruling 16 Dec 2026: antiphons in full before and after (the 1924 book prints no intonation point)')
    adv = blocks_between(sec[('f2', 'laud2')], r'^IN ADVENTU', r'^AB OCTAVA')
    cap_i = next(k for k, b in enumerate(adv) if b['t'].startswith('Capitulum'))
    cap = adv[cap_i]; capt = adv[cap_i + 1]
    day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), capt['t']), [cap['pg'], capt['pg']])
    day.question(H, 'Capitulum', 'The chapters of Lauds, Terce, Sext, None and Vespers are printed without "R. Deo grátias" (it is printed only at Compline, p. 50): is it answered after every chapter? Not added.', 'Brev. S.O.P. 1924, pp. 50, 69, 77, 87 (pdf 128, 147, 155, 165)', status='settled', ruling='Ruling 16 Dec 2026, corrected the same day: "R. Deo grátias" after every chapter, by p. 17 (pdf 95): "R. Deo grátias. ¶ Sicque ad omnia Capitula respondetur semper. Deo grátias." (read on the page image)')
    hy = blocks_between(adv, r'^Hymnus$', r'^V\.')
    hl, hp = lines_of(hy[1:])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vb = first(adv, r'^V\.')
    day.add(H, '\n'.join(vr(re.sub(r'\s*Ad Benedictus.*$', '', vb['t']))), [vb['pg']])
    ab = first(T, r'^Ad Benedictus')
    zk = next(k for k, r in PS.items() if r['head'].startswith('Canticum Zachari'))
    la, en, pg, r = psalm_rows(zk, ant_text(ab['t']), ab['pg'])
    day.add(H, '<h>Canticum: Benedictus</h>\n' + la, pg, en='<h>Canticle: Benedictus</h>\n' + en)
    pr = blocks_between(sec[('f2', 'laud2')], r'^MODUS DICENDI PRECES IN LAUDIBUS', r'^AB OCTAVA PASCH')
    pl_, pp = lines_of(pr[1:])
    day.add(H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if not l.startswith('Kyrie') else l for l in pl_), pp)
    if ember:
        # the Ember day's own prayer "ad Laudes tantum. Ad alias autem Horas Oratio Dominicæ" (p. 235, pdf 313)
        ob = first(T, r'^Oratio$', after=T.index(ab)); ot = T[T.index(ob) + 1]
        hr = first(S.blocks(313, 313), r'^¶ Hæc Oratio dicitur ad Laudes tantum')
        day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ot['t'] + '\n<n>%s</n>' % hr['t'],
                [ob['pg'], ot['pg'], hr['pg'], 149])
    else:
        day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + col, [colpg, 149])
    for m in e['laudes']['memoriae']: memoria(day, H, m, 'laudes')
    conclusion(day, H)
    # ---------------- Prime, Pretiosa
    H = 'Prima'
    opening(day, H)
    P = sec[(f, 'prim')]
    hy = blocks_between(P, r'^(AD PRIMAM )?Hymnus$', r'^Psalm|^P\w*lmus')
    hl, hp = lines_of(hy[1:])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    adv = advent_minor('prim')
    an = first(adv, r'^Ant\.')
    a = ant_text(an['t'])
    pss = [k for k, _, _ in section_psalms(P, 'adv')]
    note = first(P, r'Quando ad Laudes d\W*\s*i?ctus fuerit Psalmus 50')
    if note: note = dict(note, t=note['t'].replace('Laudes d: ctus', 'Laudes dictus'))     # pdf 248 read "d: ctus"
    if note is None: raise SystemExit('%s Prime: the note on the fourth psalm not found' % date)
    m = re.search(r'subjungitur Psalmus (\d+)', note['t'])
    fourth = None
    if m:
        cand = [k for k, r in PS.items() if r['psalm'] == int(m.group(1)) and not r['head'].startswith('Canticum')]
        fourth = cand[0] if cand else None
    for n, k in enumerate(pss + ([fourth] if fourth else [])):
        la, en, pg, r = psalm_rows(k)
        if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % a + la, '<h>Psalms</h>\n' + english('<r>Ant.</r> ' + a)[0] + '\n' + en
        if fourth and k == fourth:
            la = '<n>%s</n>\n' % note['t'] + la; en = '<n>%s</n>\n' % EN_PREP + en; pg = pg + [note['pg']]
        if n == len(pss) - (0 if fourth else 1): la += '\n<r>Ant.</r> ' + a; en += '\n' + english('<r>Ant.</r> ' + a)[0]
        day.add(H, la, pg + [an['pg']], en=en)
    if not fourth: day.missing(H, 'Psalmus', 'the fourth psalm (note on p. %s) not found' % note['pg'])
    D = sec[('dom', 'prim')]
    cap = first(D, r'^Capitulum Zach')
    capt = D[D.index(cap) + 1]
    day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), capt['t']), [cap['pg'], capt['pg']])
    rr = first(S.blocks(292, 292), r'^R\. Jesu Christe')
    day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(vr(rr['t'])), [rr['pg']])
    vx = first(D, r'^V\. Exsúrge')
    day.add(H, '\n'.join(vr(vx['t'])), [vx['pg']])
    pr = blocks_between(D, r'^MODUS DICENDI PRECES AD PRIMAM', r'^¶ Si dictum fuerit')
    pl_, pp = lines_of(pr[1:])
    day.add(H, '<h>Preces</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Dicto|Deinde)', l) else l for l in pl_), pp)
    day.question(H, 'Preces', 'Prime: the Preces (p. 31, pdf 109) say "Deinde Confíteor et Misereátur, ut supra": the site shows that line as printed, not the Confiteor written out again.', 'Brev. S.O.P. 1924, p. 31 (pdf 109)', status='settled', ruling='Ruling 16 Dec 2026: the Prime preces "Deinde Confíteor et Misereátur, ut supra" shown as printed')
    # the Preces end "Dóminus vobíscum. R. Et cum spíritu tuo. Oremus." and the prayer follows, without a second Orémus, under the
    # rubric "¶ Si vero dictum fuerit Capitulum Pacem et veritátem, dicatur sequens. Oratio" (p. 31, pdf 109, read on the page image)
    if not e['preces']['prima']: raise SystemExit('%s Prime: an Advent feria without the Preces (the engine): not built' % date)
    if not re.search(r'Dóminus vobíscum\. R\. Et cum spíritu tuo\. Or[eé]mus\.$', pl_[-1]): raise SystemExit('%s Prime: the Preces end %r' % (date, pl_[-1]))
    ob = blocks_between(D, r'^¶ Si vero dictum fuerit Capitulum Pacem', r'^Dóminus vobíscum')
    if ob[1]['t'] != 'Oratio': raise SystemExit('%s Prime: %r' % (date, ob[1]['t']))
    ol, op = lines_of(ob[2:])
    day.add(H, '<h>Oratio</h>\n<n>%s</n>\n' % ob[0]['t'] + ' '.join(ol), [ob[0]['pg']] + op,
            cite=S.cite([ob[0]['pg']] + op) + '; the Preces end "Dóminus vobíscum. R. Et cum spíritu tuo. Oremus." (p. 31, pdf 109): no second Orémus')
    conclusion(day, H, terminandi=False)
    pretiosa(day, H, lectio_regula)                       # SHARED (advent helper): Pretiosa as a function
    # ---------------- Terce, Sext, None
    HYM = {'tert': ('f2', 'tert'), 'sext': ('f5', 'sext'), 'non': ('f5', 'non')}
    for H, hk in (('Tertia', 'tert'), ('Sexta', 'sext'), ('Nona', 'non')):
        opening(day, H)
        import sancti24 as Z24
        Q = Z24.sec_hour(f, hk)
        hb = blocks_between(Q, r'^(AD \w+ )?Hymnus$', r'(^|\s)Amen\.?$', incl_end=True)
        if hb:     # the hymn ends at its Amen, and never runs into the psalms (pdf 227: "Amen" read without its full stop)
            cut = next((k for k, b in enumerate(hb) if k and (ps_heading(b['t'], b['cat']) or re.match(r'^Psalmus \d', b['t']))), None)
            if cut is not None: hb = None
        if not hb or len(hb) < 3: hb = blocks_between(sec[HYM[hk]], r'^(AD \w+ )?Hymnus$', r'Amen\.$', incl_end=True)
        hl, hp = lines_of(hb[1:])
        hl[0] = re.sub(r'^R ector\b', 'Rector', hl[0])
        if hl[-1] == 'Amen': hl[-1] = 'Amen.'
        hl = [l + (' Amen.' if False else '') for l in hl]
        day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
        adv = advent_minor(hk)
        an = first(adv, r'^Ant\.')
        a = ant_text(an['t'])
        pss = [k for k, _, _ in section_psalms(Q, 'adv')]
        for n, k in enumerate(pss):
            la, en, pg, r = psalm_rows(k)
            if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % a + la, '<h>Psalms</h>\n' + english('<r>Ant.</r> ' + a)[0] + '\n' + en
            if n == len(pss) - 1: la += '\n<r>Ant.</r> ' + a; en += '\n' + english('<r>Ant.</r> ' + a)[0]
            day.add(H, la, pg + [an['pg']], en=en)
        cap = first(adv, r'^Capitulum'); capt = adv[adv.index(cap) + 1]
        ct = capt['t']
        nx = adv[adv.index(cap) + 2]
        if not re.match(r'^R\.', nx['t']): ct += ' ' + nx['t']
        day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), ct), [cap['pg'], capt['pg']])
        rb = first(adv, r'^R\. ')
        day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(vr(rb['t'])), [rb['pg']])
        vb = first(adv, r'^V\. ', after=adv.index(rb) + 1)
        day.add(H, '\n'.join(vr(vb['t'])), [vb['pg']])
        kb = first(adv, r'^Kyrie')
        if e['preces']['nona' if hk == 'non' else 'horae']:
            day.add(H, '<h>Preces</h>\n' + re.sub(r'\s*Oratio Dominicæ\.?$', '', kb['t']), [kb['pg']])
        day.add(H, '<h>Oratio</h>\n' + col, [colpg, kb['pg']] + ([313] if ember else []))
        conclusion(day, H)
    # ---------------- Vespers
    H = 'Vespera'
    if e['vesperae']['of'] == 'next' and f != 'sab':          # the I Vespers of a feast (S. Andrew)
        import sancti24 as Z24
        Z24.vespers_any(day, e, f, Z24.vesp_of(date, e)); Z24.compline24(day, e, 'dom' if e['completorium']['psalms'] == 'dom' else f)
        return day
    if e['vesperae']['of'] == 'next':
        vesp_sunday1(day, sec, e)
    else:
        vesp_feria(day, sec, e, f, col, colpg, T)
    compline(day, sec, e, f)
    return day

def vesp_feria(day, sec, e, f, col, colpg, T):
    """Vespers of an Advent feria from 17 December (p. 238, pdf 316): the Psalter's Vespers of the feria, the Advent chapter,
    hymn and versicle, the O antiphon of the day at the Magnificat, no Preces, the Sunday's prayer; the Memoriae of the engine"""
    H = 'Vespera'; date = day.date
    opening(day, H)
    for n, (k, a, apg) in enumerate([x for x in section_psalms(sec[(f, 'vesp')], 'pa') if not x[0].startswith('C:')]):
        la, en, pg, r = psalm_rows(k, a, apg)
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en))
    adv = blocks_between(sec[('f2', 'vesp')], r'^IN ADVENTU', r'^AB OCTAVA')
    cap = first(adv, r'^Capitulum'); capt = adv[adv.index(cap) + 1]
    day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (re.sub(r'^Capitulum\s*', '', cap['t']), capt['t']), [cap['pg'], capt['pg']])
    hy = blocks_between(adv, r'^Hymnus$', r'^V\.')
    hl, hp = lines_of(hy[1:])
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vb = first(adv, r'^V\.')
    day.add(H, '\n'.join(vr(vb['t'])), [vb['pg']])
    d = datetime.date.fromisoformat(date)
    oa = first(S.blocks(316, 317), r'^Die %d\b' % d.day)
    ot = ant_text(oa['t'])
    if oa['t'].endswith('veni, et educ vinctum'): pass
    mk = next(k for k, r in PS.items() if r['head'].startswith('Canticum B. Mari') and r['pages'][0] == 168)
    la, en, pg, r = psalm_rows(mk, ot, oa['pg'])
    vel = first(T, r'^Ad Magnificat Ant\..*Vel Ant\. O\.?$')
    if vel:   # the feria prints its own antiphon "Vel Ant. O." (Ember Friday, p. 237): from 17 Dec. the O antiphon (p. 238)
        pg = pg + [vel['pg']]
    day.add(H, '<h>Canticum: Magnificat</h>\n' + la, pg + [316], en='<h>Canticle: Magnificat</h>\n' + en)
    np = first(S.blocks(316, 316), r'^¶ Debent sequentes')
    day.add(H, '<n>Et tunc in Vesperis nec Preces dicantur nec prostrationes fiant, etiam si Officium de Feria fuerit.</n>', [np['pg']])
    day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + col, [colpg])
    for m in e['vesperae']['memoriae']: memoria(day, H, m, 'vesperae')
    conclusion(day, H)

def vesp_sunday1(day, sec, e):
    """I Vespers of the IV Sunday of Advent on Saturday: "Antiphonæ cum Psalmis ... semper in Sabbato dicuntur pro I Vesperis
    Dominicæ sequentis" (p. 200, pdf 278); "In Adventu: Capitulum Ecce dies véniunt, R. proprium, Hymnus Cónditor alme, V.
    Roráte" (pp. 201-202, pdf 279-280); R. Non auferétur, Ad Magnificat Antiphona O, Oratio Excita (p. 240, pdf 318)"""
    H = 'Vespera'; date = day.date; d = datetime.date.fromisoformat(date)
    V = sec[('sab', 'vesp')]
    opening(day, H)
    rub = first(V, r'^¶ Antiphonæ cum Psalmis')
    for n, (k, a, apg) in enumerate([x for x in section_psalms(V, 'pa') if not x[0].startswith('C:')]):
        la, en, pg, r = psalm_rows(k, a, apg)
        if n == 0: la = '<n>%s</n>\n' % rub['t'] + la; en = '<n>%s</n>\n' % EN_PREP + en; pg = pg + [rub['pg']]
        day.add(H, ('<h>Psalmi</h>\n' if n == 0 else '') + la, pg, en=(('<h>Psalms</h>\n' if n == 0 else '') + en))
    adv = blocks_between(V, r'^IN ADVENTU', r'^A SABBATO POST OCTAVAM')
    cap = first(adv, r'^Capitulum'); ref = adv[adv.index(cap) + 1]
    hy = first(adv, r'^Hymnus$')
    ct, cp = lines_of(adv[adv.index(ref) + 1:adv.index(first(adv, r'^R\. proprium'))])
    day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n%s' % (ref['t'], ' '.join(ct)), [cap['pg'], ref['pg']] + cp)
    P = S.blocks(318, 318)
    rb = first(P, r'^R\. Non auferétur')
    day.add(H, '<h>Responsorium</h>\n' + '\n'.join(resp_lines(rb['t'])), [rb['pg']])
    # the hymn as set out line by line on p. 202's twin at Feria II (the same hymn, pdf 280 prints it in runs)
    hb = blocks_between(blocks_between(sec[('f2', 'vesp')], r'^IN ADVENTU', r'^AB OCTAVA'), r'^Hymnus$', r'^V\.')
    hl, hp = lines_of(hb[1:])
    hs, _ = lines_of(blocks_between(adv, r'^Hymnus$', r'^V\.')[1:])
    if plainl(' '.join(hl)) != plainl(' '.join(hs)): raise SystemExit('%s: the Advent Vespers hymn differs between pdf 280 and Feria II' % date)
    day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), [hy['pg']] + hp)
    vb = first(adv, r'^V\. Roráte')
    day.add(H, '\n'.join(vr(vb['t'])), [vb['pg']])
    oa = first(S.blocks(316, 317), r'^Die %d\b' % d.day); mg = first(P, r'^Ad Magnificat Antiphona O')
    mk = next(k for k, r in PS.items() if r['head'].startswith('Canticum B. Mari') and r['pages'][0] == 168)
    la, en, pg, r = psalm_rows(mk, ant_text(oa['t']), oa['pg'])
    day.add(H, '<h>Canticum: Magnificat</h>\n' + la, pg + [316, mg['pg']], en='<h>Canticle: Magnificat</h>\n' + en)
    nb = first(V, r'^¶ Sabbato ad Vesperas non dicuntur Preces')
    day.add(H, '<n>%s</n>' % nb['t'], [nb['pg'], 316])
    ob = first(P, r'^Oratio$'); ot = P[P.index(ob) + 1]
    day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ot['t'], [ob['pg'], ot['pg']])
    for m in e['vesperae']['memoriae']: memoria(day, H, m, 'vesperae')
    conclusion(day, H)

# SHARED FIX (advent helper, 16 Dec 2026): the reading at Pretiosa on a feria. p. 215 (pdf 293): "Ad Pretiosa legitur de
# Regula"; p. 395 (pdf 473): "De Evangelio occurrente legendum est omnibus diebus Dominicis, et festis Simplicibus et supra ...
# Ceteris vero diebus legendum est de Regula"; p. 400 (pdf 478): "Et loco Lectionis de Evangelio dicantur pro Lectione sex
# sequentes textus ex Regula B. Augustini juxta ordinem Feriarum, præmisso semper: Séquitur in Régula beáti Augustíni Epíscopi:".
# The six texts read on the page images (pp. 400-401, pdf 478-479); Feria II prints the ending "— Tu autem.", written out.
REGULA = {
    'f2': ('Hæc ígitur sunt: quæ ut observétis præcípimus in Monastério constitúti. Primum, propter quod in unum estis congregáti, ut unánimes habitétis in domo: et sit vobis ánima una et cor unum in Deo.', [478]),
    'f3': ('Et non dicátis áliquid próprium: sed sint vobis omnia commúnia. Et distribuátur unicuíque vestrum a Præpósito vestro víctus et teguméntum; non æquáliter ómnibus, quia non æquáliter valétis omnes: sed pótius unicuíque, sicut cuique opus fúerit.', [478]),
    'f4': ('Oratiónibus instáte horis et tempóribus constitútis. In Oratório nemo áliquid agat, nisi ad quod factum est, unde et nomen accépit; ut si forte áliqui, étiam præter horas constitútas (si eis vacat) oráre volúerint, non eis sint impediménto, qui ibi áliquid agéndum putáverint. Psalmis et Hymnis cum orátis Deum: hoc versétur in corde, quod profértur in ore.', [478]),
    'f5': ('Lites, aut nullas habeátis, aut quam celérrime finiátis; ne ira crescat in odium, et trabem fáciat de festúca et ánimam fáciat homicídam. Sic enim légitis. Qui odit fratrem suum: homicída est.', [478]),
    'f6': ('Carnem vestram domáte jejúniis et abstinéntia escæ et potus: quantum valetúdo permíttit. Quando autem áliquis non potest jejunáre; non tamen extra horam prándii áliquid alimentórum sumat: nisi cum ægrótat.', [478, 479]),
    'sab': ('Donet Dóminus ut observétis hæc ómnia, tamquam spirituális pulchritúdinis amatóres; et bono Christi odóre de bona vestra conversatióne fragrántes: non sicut servi sub lege, sed sicut líberi sub grátia constitúti.', [479]),
}
def pretiosa_regula(day, hour):
    f = FERIA[datetime.date.fromisoformat(day.date).weekday()]
    if f not in REGULA: raise SystemExit('%s: no reading of the Rule on a Sunday (p. 395: "omnibus diebus Dominicis" the Gospel)' % day.date)
    t, pg = REGULA[f]
    day.add(hour, '<h>Lectio de Regula</h>\n<n>Et loco Lectionis de Evangelio dicantur pro Lectione sex sequentes textus ex Regula B. Augustini juxta ordinem Feriarum, præmisso semper:</n>\n'
            'Séquitur in Régula beáti Augustíni Epíscopi:\n' + t + ' ' + TU + '\n<r>℟.</r> Deo grátias.', [478] + pg, eye=True,
            cite=S.cite([478] + pg, machine=False) + ' — read on the page image (16 Dec 2026), the text of the %s; "Tu autem..." %s, text as printed p. 21 (pdf 99); p. 215 (pdf 293): "Ad Pretiosa legitur de Regula"; p. 395 (pdf 473): "Ceteris vero diebus legendum est de Regula"' % (
                {'f2': 'Feria II', 'f3': 'Feria III', 'f4': 'Feria IV', 'f5': 'Feria V', 'f6': 'Feria VI', 'sab': 'Sabbato'}[f],
                'printed "— Tu autem." (p. 400)' if f == 'f2' else 'added by the rubric p. 390 (pdf 468)'))

# SHARED (advent helper, 16 Dec 2026): Ad Pretiosa (Psalter pp. 20-21, pdf 98-99) as a function, the reading of the day given by
# lectio(day, H, PR): lectio_regula on the ferias (here), the Gospel on Sundays, feasts and the Vigil of Christmas (advent24)
def pretiosa(day, H, lectio):
    sec = psec24.sections()
    PR = sec[('dom', 'pret')]
    pb = blocks_between(PR, r'^Finitis quæ de Martyrologio', r'^Postea dicto Jube')
    pl_, pp = lines_of(pb)
    # the reader joins the heading "Oratio absque Orémus" to the prayer under it (p. 20, pdf 98): the heading a rubric, the prayer text
    pl_ = [x for l in pl_ for x in (['Oratio absque Orémus', l[len('Oratio absque Orémus '):]] if l.startswith('Oratio absque Orémus ') else [l])]
    day.add(H, '<h>Ad Pretiosa</h>\n' + '\n'.join(('<n>%s</n>' % l) if re.match(r'^(Finitis|Hic |Deinde|Oratio absque)', l) else l for l in pl_), pp)
    lectio(day, H, PR)
    eb = blocks_between(PR, r'^Finita Lectione dicatur', r'^Psalmus 116')
    el, ep = lines_of(eb)
    day.add(H, '\n'.join(('<n>%s</n>' % l) if l.startswith('Finita') else l for l in el), ep)
    for k, a, apg in section_psalms(PR, 'pa'):
        la, en, pg, r = psalm_rows(k)
        day.add(H, la, pg, en=en)
    fb = blocks_between(PR, r'^V\. Osténde nobis', r'^Fidélium ánimæ', incl_end=True)
    fl = []
    for b in fb:
        t = b['t']
        if t.startswith('Si non sequatur'): fl.append('<n>%s</n>' % t)
        elif t.startswith('Orémus'): fl.append('Orémus.')
        elif re.match(r'^(V\.|Dóminus vobíscum)', t): fl += vr(t if t.startswith('V.') else 'V. ' + t)
        elif t.startswith('Fidélium'): fl += vr('V. ' + t)
        else: fl.append(t)
    day.add(H, '\n'.join(fl), [b['pg'] for b in fb])

def lectio_regula(day, H, PR):
    reg = first(PR, r'^¶ Si vero de Regula')
    rgl = first(S.blocks(293, 293), r'^Ad Pretiosa legitur de Regula')
    day.add(H, '<n>%s</n>\n<n>%s</n>' % (rgl['t'], reg['t']), [rgl['pg'], reg['pg']])
    pretiosa_regula(day, H)                               # SHARED FIX (advent helper): p. 400 (pdf 478-479)

ORA = '<r>℣.</r> %s\n<r>℟.</r> %s\nOrémus.\n%s'
def memoria(day, H, m, hour):
    """a Memoria the engine prescribes (§ XXXII-XXXIII, pp. [40]-[43]): antiphon, versicle, prayer, from the 1924 pages; what
    the scans lack stays in præparatione"""
    mach = ' — machine reading, not yet checked against the book'
    if m['kind'] == 'bvm' and hour == 'vesperae':
        la = '<h>Memoria de S. Maria</h>\n<r>Ant.</r> O Virgo vírginum, quómodo fiet istud? Quia nec primam símilem visa es, nec habére sequéntem. Fíliæ Jerúsalem, quid me admirámini? Divínum est mystérium hoc quod cérnitis.\n' + \
            ORA % ('Ora pro nobis sancta Dei Génitrix.', 'Ut digni efficiámur promissiónibus Christi.',
                   'Deus, qui de beátæ Maríæ Vírginis útero Verbum tuum, Angelo nuntiánte, carnem suscípere voluísti, præsta supplícibus tuis: ut qui vere eam Genitrícem Dei crédimus, ejus apud te intercessiónibus adjuvémur. Per eúmdem.')
        day.add(H, la, cite='Brev. S.O.P. 1924, Officium B. Mariæ V. in Sabbato, pp. 129*-130* (pdf 2027-2028): "Per Adventum: Ad Magnificat vel ad Memoriam in Vesperis Ant.", V. of the I Vespers, Oratio' + mach + ' (read against the page image)')
    elif m['kind'] == 'bvm' and hour == 'laudes':
        # SHARED FIX (advent helper, 16 Dec 2026; Joseph's ruling): the Saturday Office's own Lauds (pp. 132*-133*) is missing
        # from the scan; the Advent Lauds of the Officium parvum B. M. V. instead, each piece read on the page image
        la = '<h>Memoria de S. Maria</h>\n<r>Ant.</r> Spíritus Sanctus in te descéndet, María: ne tímeas, habébis in útero Fílium Dei, allelúia.\n' + \
            ORA % ('Elégit eam Deus, et præelégit eam.', 'Et habitáre eam facit in tabernáculo suo.',
                   'Deus, qui de beátæ Maríæ Vírginis útero Verbum tuum, Angelo nuntiánte, carnem suscípere voluísti: præsta supplícibus tuis, ut qui vere eam genitrícem Dei crédimus, ejus apud te intercessiónibus adjuvémur. Per eúmdem.')
        day.add(H, la, eye=True, cite='Brev. S.O.P. 1924, Officium parvum B. Mariæ V.: Ant. p. 145* (pdf 2043), "Per Adventum ... Ad Benedictus Ant."; V. as at its Lauds, p. 143* (pdf 2041), "V. Elégit eam Deus. R. Et habitáre eam facit.", written out as printed in full on p. 145* (pdf 2043); Oratio by p. 146* (pdf 2044), "Oratio Deus, qui de beátæ Maríæ", as printed in full on p. 145* (pdf 2043) — read on the page images (16 Dec 2026). The Lauds of the Officium B. M. V. in Sabbato (pp. 132*-133*) are missing from the scan (pdf 2030-2031 repeat pp. 130*-131*); by Joseph\'s ruling (16 Dec 2026) the Officium parvum is used in their place')
        day.question(H, 'Memoria de S. Maria', 'Lauds of Saturday: the Memoria of Our Lady (the engine, Officium B. M. V. in Sabbato impeded by the Ember Saturday): its Advent antiphon "ad Memoriam in Laudibus" is on pp. 132*-133*, missing from the scan.', 'Brev. S.O.P. 1924, pp. 131*, 134* (pdf 2029, 2032); Officium parvum pp. 143*-146* (pdf 2041-2044)',
                     status='settled', ruling='Joseph 16 Dec 2026: use the Officium parvum B. M. V. in Advent: Ad Benedictus Ant. "Spíritus Sanctus in te descéndet" (p. 145*, pdf 2043), V. "Elégit eam Deus" of its Lauds (p. 143*, pdf 2041), Oratio "Deus, qui de beátæ Maríæ" (p. 146*, pdf 2044; text p. 145*)')
    elif m.get('key') == 'S1220' and hour == 'vesperae':
        la = '<h>Memoria S. Dominici Abbatis</h>\n<r>Ant.</r> Conféssor Dómini Domínice, astántem plebem corróbora sancta intercessióne: ut qui vitiórum póndere prémimur, beatitúdinis tuæ glória sublevémur, et te duce ætérna præmia consequámur.\n' + \
            ORA % ('Amávit eum Dóminus, et ornávit eum.', 'Stolam glóriæ índuit eum.',
                   'Deus qui Ecclésiam tuam beáti Domínici Confessóris tui præcláris vitæ méritis decorásti: et in liberándis captívis, gloriósis lætificásti miráculis: concéde nobis fámulis tuis ut et ipsíus instruámur exémplis, et ab omni vitiórum servitúte ejus patrocínio liberémur. Per.')
        day.add(H, la, cite='Brev. S.O.P. 1924, p. 1003 (pdf 1077): "S. Dominici Sylensis Abbatis, Duplex", Oratio; Commune unius Abbatis p. 97* ("Omnia ... ut in Communi unius Confessoris Pontificis"), Commune unius Confessoris Pontificis, I Vesperis, p. 75* (pdf 1975): V. and Ad Magnificat Ant. (N. = Domínice)' + mach)
        day.question(H, 'Memoria S. Dominici', 'The Memoria of St Dominic of Silos at I Vespers: the antiphon "Conféssor Dómini N." (p. 75*) with N. given as "Domínice" (the vocative of the name printed in the Proper, p. 1003). Confirm.', 'Brev. S.O.P. 1924, pp. 75*, 1003 (pdf 1975, 1077)')
    else:
        import sancti24 as Z24          # (17 Dec 2026) the Memoriae as the Saints' builder reads them
        for x in Z24.mem_list([m], day.date, 'laud' if hour == 'laudes' else 'vesp'): Z24.memoria_add(day, H, x)

def compline(day, sec, e, f, bvm=None, sept=False):
    """bvm (SHARED, advent helper 16 Dec 2026): on Our Lady's feasts "AD UTRUMQUE COMPLETOR." (In Festis B. Mariæ V., p. 1*,
    pdf 1901): {'ant': (antiphon over the Sunday psalms, cite), 'nunc': (antiphon at the Nunc dimittis, cite), 'strophes':
    ([the two last strophes "María Mater" and "Glória tibi"], cite)}.
    sept (SHARED, f1b 16 Dec 2026; default False = the former behaviour): True from Septuagesima to Holy Thursday and at the
    Compline of the Saturday before Septuagesima: the opening ends without Allelúia, p. 49 (pdf 127, read on the page image):
    "A Septuagesima vero ad Cenam Domini, omisso Allelúia, dicitur Laus tibi Dómine, Rex ætérnæ glóriæ"; for the Saturday,
    p. 431 (pdf 509): "Nec deinceps dicatur Allelúia usque ad Sabbatum sanctum". The row and its citation are the same as
    sancti24.compline_sept (H2), which a builder no longer needs once it passes sept=True."""
    H = 'Completorium'
    C = sec[('dom', 'comp')]
    ob = blocks_between(C, r'^Dicto Jube domne', r'^V\. Convérte nos')
    lines = []
    for b in ob:
        t = b['t']
        if re.match(r'^(Dicto |Chorus|Respondeat|Postea|Quo finito|¶|Deinde dicatur)', t): lines.append('<n>%s</n>' % t)   # SHARED FIX (advent helper): "Deinde dicatur:" a rubric
        elif re.match(r'^(℣|V)\.', t): lines += vr(t)
        else: lines.append(t)
    day.add(H, '<h>Incipit</h>\n' + '\n'.join(lines), [b['pg'] for b in ob])
    cb = blocks_between(C, r'^V\. Convérte nos', r'^1? ?A Septuagesima|^Psalmus 4')
    cl = []
    for b in cb: cl += vr(re.sub(r' Glória Patri.*$', '', b['t'])) + ([re.search(r'(Glória Patri.*)$', b['t']).group(1)] if 'Glória Patri' in b['t'] else [])
    if not sept: day.add(H, '\n'.join(cl), [b['pg'] for b in cb])
    else:
        la = '\n'.join(cl)
        if not la.endswith('Amen. Allelúia.'): raise SystemExit('%s Compline: the opening does not end "Amen. Allelúia."' % day.date)
        sb = first(C, r'A Septuagesima vero ad Cenam Domini')
        m = re.match(r'^(A Septuagesima vero ad Cenam Domini, omisso Allelúia, dicitur)\s*(Laus tibi Dómine, Rex ætérnæ glóriæ\.)$',
                     re.sub(r'^\W*1?\s*', '', sb['t']))
        if not m: raise SystemExit('Compline: the Septuagesima line not read: %r' % sb['t'])
        la = la[:-len('Allelúia.')].rstrip() + '\n<n>%s</n>\n%s' % m.groups()
        day.add(H, la, [b['pg'] for b in cb], cite=S.cite([b['pg'] for b in cb], machine=True)
                + '; "%s %s" (p. 49, pdf 127, read on the page image)' % m.groups()
                + ('' if e['season'] in ('sept', 'quad', 'pass') else '; "Nec deinceps dicatur Allelúia usque ad Sabbatum sanctum" (p. 431, pdf 509), after the Vespers of the Saturday before Septuagesima'))
    # the Sunday's section prints the Canticum Simeonis after the hymn with its own antiphon "Salva nos" (p. 51, pdf 129): it is
    # said once, after V. Custódi (p. 388, pdf 466: "Deinde dicatur Canticum Nunc dimíttis"), never among the psalms; the psalms'
    # antiphon is the one printed after Ps. 133, "Extra Tempus Paschale: Ant. Miserére mihi, Dómine, et exáudi oratiónem meam"
    # (p. 50, pdf 128)
    cps = [x for x in section_psalms(sec[(f, 'comp')], 'pa') if not x[0].startswith('C:')]
    if not cps or any(PS[k]['head'].startswith('Canticum') for k, _, _ in cps): raise SystemExit('%s Compline: the psalms %s' % (day.date, cps))
    ca = cps[-1][1] if not bvm else bvm['ant'][0]
    if not bvm and not ca: raise SystemExit('%s Compline: no antiphon over the psalms' % day.date)
    for n, (k, a, apg) in enumerate(cps):
        la, en, pg, r = psalm_rows(k)
        if n == 0: la, en = '<h>Psalmi</h>\n<r>Ant.</r> %s\n' % ca + la, '<h>Psalms</h>\n' + english('<r>Ant.</r> ' + ca)[0] + '\n' + en
        if n == len(cps) - 1: la += '\n<r>Ant.</r> ' + ca; en += '\n' + english('<r>Ant.</r> ' + ca)[0]
        if bvm and n in (0, len(cps) - 1): day.add(H, la, pg, en=en, cite=S.cite(pg) + '; Ant. ' + bvm['ant'][1])
        else: day.add(H, la, pg + ([] if bvm else [cps[-1][2]]), en=en)
    cap = first(C, r'^Capitulum Jer'); capt = C[C.index(cap) + 1]
    day.add(H, '<h>Capitulum</h>\n<r>%s</r>\n' % re.sub(r'^Capitulum\s*', '', cap['t']) + '\n'.join(vr('V. ' + capt['t']))[len('<r>℣.</r> '):], [cap['pg'], capt['pg']])
    rb = first(C, r'^R\. In manus tuas')
    day.add(H, '<h>Responsorium breve</h>\n' + '\n'.join(vr(rb['t'])), [rb['pg']])
    hy = blocks_between(C, r'^Te lucis ante', r'^V Custódi|^V\. Custódi')
    hl, hp = lines_of(hy)
    if bvm:
        t = '\n'.join(hl); t = t[:re.search(r'\s*(Præsta Pater|Deo Patri sit)', t).start()]     # the doxology gives way to the two strophes
        day.add(H, '<h>Hymnus</h>\n' + '\n'.join([l for l in t.split('\n') if l.strip()] + bvm['strophes'][0] + ['Amen.']), hp, cite=S.cite(hp) + '; the two last strophes ' + bvm['strophes'][1])
    else: day.add(H, '<h>Hymnus</h>\n' + '\n'.join(hl), hp)
    vb = first(C, r'^V\.? Custódi')
    day.add(H, '\n'.join(vr(re.sub(r'^V ', 'V. ', re.sub(r' R ', ' R. ', vb['t'])))), [vb['pg']])
    nk = next(k for k, r in PS.items() if r['head'].startswith('Canticum Simeonis'))
    sa = first(C, r'^Ant\. Salva nos')
    if bvm:
        la, en, pg, r = psalm_rows(nk, bvm['nunc'][0])
        day.add(H, '<h>Canticum: Nunc dimittis</h>\n' + la, pg, en='<h>Canticle: Nunc dimittis</h>\n' + en, cite=S.cite(pg) + '; Ant. ' + bvm['nunc'][1])
    else:
        st, mis = misprints(ant_text(sa['t']))                  # p. 51 "in in pace" (MISPRINTS), before the English is looked up
        la, en, pg, r = psalm_rows(nk, st, sa['pg'])
        day.add(H, '<h>Canticum: Nunc dimittis</h>\n' + la, pg, en='<h>Canticle: Nunc dimittis</h>\n' + en,
                cite=S.cite(pg, machine=True) + misprint_note(mis))
        if mis: day.question(H, 'Ad Nunc dimittis Ant. Salva nos', 'p. 51 (pdf 129) prints "requiescámus in in pace": correct it or keep it as printed?',
                             'Brev. S.O.P. 1924, p. 51 (pdf 129); p. 388 (pdf 466)', status='settled',
                             ruling='By RULES § 2 (Joseph): "An obvious misprint is corrected only with a note and the page that shows the right form". '
                                    'Read on the page images 16 Dec 2026: p. 51 (pdf 129) "ut vigilémus cum Christo, et requiescámus in / in pace" (the '
                                    '"in" again at the head of the next line); p. 388 (pdf 466) "Quo dicto subjungatur Ant. Salva nos Dómine vigilántes, '
                                    'custódi nos dormiéntes: ut vigilémus cum Christo, et requiescámus in pace." Corrected to "in pace", with the note '
                                    'in the citation of the slot.')
    if e['preces']['completorium']:
        pr = blocks_between(C, r'^MODUS DICENDI PRECES IN COMPLETORIO', r'^Data Benedictione')
        pl_, pp = lines_of(pr[1:])
        day.add(H, '<h>Preces</h>\n' + '\n'.join(pl_), pp)
    ob = blocks_between(C, r'^Orémus Oratio', r'^Benedicámus Dómino')
    ol, op = lines_of(ob[1:])
    day.add(H, '<h>Oratio</h>\n<r>℣.</r> Dóminus vobíscum.\n<r>℟.</r> Et cum spíritu tuo.\nOrémus.\n' + ' '.join(ol), op)
    bb = blocks_between(C, r'^Benedicámus Dómino', r'^MODUS DICENDI PRECES')
    bl_ = []
    for b in bb:
        if b['t'].startswith('Benedicámus'): bl_ += vr('V. ' + b['t'])
        elif b['t'].startswith('Deinde detur'):
            m = re.match(r'^(.*?:)\s*(Benedíctio.*)$', b['t']); bl_ += ['<n>%s</n>' % m.group(1), m.group(2)]
        else: bl_.append('<n>%s</n>' % b['t'])
    day.add(H, '<h>Benedictio</h>\n' + '\n'.join(bl_), [b['pg'] for b in bb])
    sr = first(C, r'^Data Benedictione')
    day.add(H, '<n>%s</n>' % sr['t'], [sr['pg']])
    sl = next(l for l in TERM['p47'].split('\n') if l.startswith('<r>Ant.</r> Salve Regína'))
    day.add(H, '<h>Salve Regina</h>\n' + sl, [125], cite=TERM['p47_cite'])
    fb = blocks_between(S.blocks(130, 130), r'^V\. Dignáre me', r'^Deinde dicto Fidélium', incl_end=True)
    fl = []
    for b in fb:
        t = b['t']
        if re.match(r'^(Poterit|Deinde)', t): fl.append('<n>%s</n>' % t)
        elif t.startswith('Orémus'): fl.append('Orémus.')
        elif t.startswith('V.'): fl += vr(t)
        elif t.startswith('Ant.'): fl.append('<r>Ant.</r> ' + ant_text(t))
        else: fl.append(t)
    day.add(H, '\n'.join(fl), [b['pg'] for b in fb])
    return day

# ------------------------------------------------------------------ output
def engine(year):
    r = subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), str(year)], capture_output=True, text=True, check=True, cwd=REPO)
    return {d['date']: d for d in json.loads(r.stdout)}

def title(e, date):
    if re.match(r'^Adv[1-4]$', e['title'] or ''): return 'Dominica %s Adventus' % ('I', 'II', 'III', 'IV')[int(e['title'][3]) - 1]          # the engine's key, not a title
    if e['title']: return e['title']
    d = datetime.date.fromisoformat(date)
    # SHARED (advent helper, 16 Dec 2026): the IV Sunday of Advent (p. 241, pdf 319) and the Vigil of Christmas (p. 248, pdf 326)
    if e['key'] == 'Adv4': return 'Dominica IV Adventus'
    if e['key'] == 'Dec24': return 'In Vigilia Nativitatis Domini'
    if e['key'] == 'Jan5a': return 'In Vigilia Epiphaniæ'          # SHARED (h1): p. 345 (pdf 423) "IN VIGILIA EPIPHANIÆ"
    week, f = advent_unit(date)
    if e['key'] in ('Adv3w', 'Adv3f', 'Adv3s'):
        return '%s Quatuor Temporum Adventus' % {'f4': 'Feria IV', 'f6': 'Feria VI', 'sab': 'Sabbatum'}[f]
    return '%s infra Hebdomadam %s Adventus' % ({'f2': 'Feria II', 'f3': 'Feria III', 'f4': 'Feria IV', 'f5': 'Feria V', 'f6': 'Feria VI', 'sab': 'Sabbatum'}[f], ['I', 'II', 'III', 'IV'][week - 1])

def write(day, to_data):
    import sancti24
    sancti24.natalis_day(day)
    t = title(day.e, day.date) + ' ~ ' + day.e['rank']
    out = {'t': [t], 'tv': [t], 'h': day.h, 'b': day.b, 'k': day.k, 'src': 'b24a'}
    if getattr(day, 'p', None): out['p'] = day.p          # SHARED (advent helper): the priest's rows of Hours kept as they were
    p = os.path.join(HERE, 'dry', day.date[:4], day.date[5:] + '.json')
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(out, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if to_data:
        dp = os.path.join(DATA, day.date[:4], day.date[5:] + '.json')
        op = os.path.join(HERE, 'orig', day.date[:4], day.date[5:] + '.json')
        if os.path.exists(dp) and not os.path.exists(op):
            os.makedirs(os.path.dirname(op), exist_ok=True); shutil.copy(dp, op)
        shutil.copy(p, dp)
    return p

def xcheck(day):
    """the 1924 text of each Hour against the site's former (Divinum Officium 1962) text of that Hour: every 1924 line with no
    identical line in the former Hour is listed (witness only)"""
    op = os.path.join(HERE, 'orig', day.date[:4], day.date[5:] + '.json')
    if not os.path.exists(op): op = os.path.join(DATA, day.date[:4], day.date[5:] + '.json')
    O = json.load(open(op, encoding='utf-8'))
    if O.get('src') == 'b24a': return []
    out = []
    for hour, rows in day.h.items():
        if hour in getattr(day, 'kept', ()): continue    # SHARED (advent helper): Hours kept as they were, not built here
        old = set()
        for r in O['h'].get(hour, []):
            t = O.get('b', {}).get(r[0]) or COMMON.get(r[0]) or ''
            for l in t.split('\n'): old.add(plainl(re.sub(r'^<r>[^<]*</r> ?', '', l)))
        for r in rows:
            la = day.b[r[0]]
            if day.k.get(r[0], '').endswith(PREP): continue
            for l in la.split('\n'):
                if l.startswith('§') or l.startswith('<h>') or l.startswith('<n>'): continue
                body = re.sub(r'^<r>[^<]*</r> ?', '', l)
                if not plainl(body) or plainl(body) in old: continue
                best = max(sorted(old), key=lambda o: difflib.SequenceMatcher(None, o, plainl(body)).ratio(), default='')   # SHARED FIX (advent helper): sorted, so that a tie gives the same line on every run
                if difflib.SequenceMatcher(None, best, plainl(body)).ratio() <= 0.5: continue     # no counterpart: not a text disagreement
                out.append({'date': day.date, 'hour': hour, 'slot': (re.match(r'^<r>([^<]*)</r>', l) or re.match('', '')).group(1) if l.startswith('<r>') else '',
                            '1924': body, 'current': best if difflib.SequenceMatcher(None, best, plainl(body)).ratio() > 0.5 else '(none)',
                            'page': day.k.get(r[0], '')})
    return out

def main():
    import advent24                                       # SHARED (advent helper): Advent IV, its feasts, the Vigil of Christmas
    globals()['advent24'] = advent24
    dates = [a for a in sys.argv[1:] if re.match(r'^\d{4}-\d\d-\d\d$', a)]
    to_data = '--data' in sys.argv
    E = {}
    XC = os.path.join(HERE, 'xcheck.json'); QF = os.path.join(HERE, 'questions.json')
    xc = json.load(open(XC, encoding='utf-8')) if os.path.exists(XC) else []
    qs = json.load(open(QF, encoding='utf-8')) if os.path.exists(QF) else []
    for date in dates:
        y = int(date[:4])
        if y not in E: E[y] = engine(y)
        e = E[y][date]
        d = datetime.date.fromisoformat(date)
        if e['kind'] == 'temporal' and e['season'] == 'adv' and (e['cls'] == 'FERM' or e['key'] == 'S1129v') or e['key'] == 'S1129v':
            day = build_feria_advent(date, e)
        elif d.month == 12 and 20 <= d.day <= 24 and advent24.handles(date, e):       # SHARED (advent helper): advent24.py
            day = advent24.build(date, e)
        else:
            print('%s: no builder yet for %s (%s)' % (date, e['title'] or e['key'], e['rank'])); continue
        p = write(day, to_data)
        x = xcheck(day)
        xc = [r for r in xc if r.get('date') != date] + x
        qs = [r for r in qs if r.get('date') != date] + day.q
        print('%s %s: eye %d, machine %d, missing %d; xcheck %d; questions %d -> %s' % (date, title(e, date), day.n['eye'], day.n['machine'], day.n['missing'], len(x), len(day.q), os.path.relpath(p, REPO)))
    advent24.save()                                       # SHARED (advent helper): the page cache of labelled pieces
    json.dump(xc, open(XC, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(qs, open(QF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    main()
