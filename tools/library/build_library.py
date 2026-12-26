"""The chant library (library.html): every chant on the site in one list, organized as GregoBase is (by usage, mode,
source), with the Masses and pages where each is sung.  usage: python3 tools/library/build_library.py
Sources: the Mass chants (data/masses.js chants + gabc/<id>.gabc headers), the Office chants (data/chant/office.json +
data/chant/op/<id>.gabc), and the chants set or transcribed for this site (gabc/op-*.gabc headers).
Writes data/library.js: window.LIBRARY = {chants: [[id, incipit, type, mode, source, gregobase, file, uses, en]], types, sources}."""
import json, re, os, glob, subprocess

def gabc_header(path):
    try: h = open(path, encoding='utf-8').read().split('%%')[0]
    except OSError: return {}
    out = {}
    for m in re.finditer(r'^([a-z-]+):\s*(.*?);?\s*$', h, re.M): out[m.group(1)] = m.group(2).strip()
    return out
def lyrics(path, n=7):
    try: b = open(path, encoding='utf-8').read().split('%%')[-1]
    except OSError: return ''
    b = re.sub(r"<sp>'(ae|æ)</sp>", 'ǽ', b); b = re.sub(r'<sp>(ae|æ)</sp>', 'æ', b); b = re.sub(r'<sp>(oe|œ)</sp>', 'œ', b)
    b = re.sub(r'<sp>([VR])/?</sp>', r'\1/', b)
    b = re.sub(r'\([^)]*\)', '', b); b = re.sub(r'<[^>]+>', '', b); b = re.sub(r'\[[^\]]*\]', '', b)
    b = re.sub(r'(?<=\w)-(?=\w)', '', b); b = re.sub(r'\bV/\.?', '℣.', b); b = re.sub(r'^\s*R/\.?\s*', '', b); b = re.sub(r'\bR/\.?', '℟.', b)
    b = re.sub(r'\{|\}', '', b); b = re.sub(r'\s+', ' ', b).strip()
    w = [x for x in b.split(' ') if re.search(r'[A-Za-zÀ-ÿ]', x)]
    return ' '.join(w[:n]).rstrip(',;:.*') + ('…' if len(w) > n else '')

s = open('data/masses.js', encoding='utf-8').read()
D = json.loads(s[s.index('{'):s.rindex('}') + 1])
PART = {'in': 'Introitus', 'gr': 'Graduale (Responsorium)', 'al': 'Alleluia', 'tr': 'Tractus', 'se': 'Sequentia', 'of': 'Offertorium', 'co': 'Communio',
        'ky': 'Kyriale', 'an': 'Antiphona', 'hy': 'Hymnus', 'or': 'Ordinarium', 'im': 'Antiphona'}
KY = [('kyrie', 'Kyrie'), ('gloria', 'Gloria'), ('credo', 'Credo'), ('sanctus', 'Sanctus'), ('agnus', 'Agnus Dei'), ('ite', 'Ite missa est'), ('benedicamus', 'Benedicamus Domino'), ('asperges', 'Antiphona'), ('vidi', 'Antiphona')]

def mtitle(k):
    m = D['masses'].get(k, {}); t = re.sub(r'<[^>]+>', '', m.get('title') or k)
    return re.sub(r'^\d+ [A-Za-z.]+ — ', '', t)
def etitle(k):   # the Mass's English name, for the library's English (Joseph, 5 Dec 2026: a Latin / English switch in the library)
    return re.sub(r'<[^>]+>', '', D['masses'].get(k, {}).get('en') or '').strip()
uses = {}
for mk, m in D['masses'].items():
    for p, cs in (m.get('parts') or {}).items():
        for c in cs:
            if c.get('id') is not None: uses.setdefault(str(c['id']), []).append(mk)
    for sp in ('season',):
        for se, ps in (m.get(sp) or {}).items():
            for p, cs in (ps or {}).items():
                for c in (cs if isinstance(cs, list) else []):
                    cid = c.get('id') if isinstance(c, dict) else c
                    if cid is not None: uses.setdefault(str(cid), []).append(mk)

out = []
def add(cid, inc, typ, mode, src, gb, f, use, en='', note=''):
    out.append([cid, inc, typ, mode or '', src, gb or '', f, use, en] + ([note] if note else []))

# ---- the Mass chants
for cid, c in D['chants'].items():
    f = 'gabc/r/%s.gabc' % cid[1:] if re.match(r'^r\d+$', cid) else 'gabc/%s.gabc' % cid
    h = gabc_header(f); typ = PART.get(c.get('p'), 'Varia')
    if c.get('p') == 'ky':
        nm = (c.get('i') or '').lower()
        typ = next((t for k, t in KY if k in nm), 'Kyriale')
    if h.get('office-part') and c.get('p') in ('an', 'hy', 'or', 'im'): typ = h['office-part']
    book = h.get('book', '')
    if re.match(r'^\d+$', cid): src = 'Graduale O.P. (1950)' if 'Graduale' in book or not book else book.split(',')[0]
    elif cid.startswith('r') or c.get('roman'): src = 'Roman Graduale (not yet the Dominican melody)'
    elif cid.startswith('op-g28'): src = 'Graduale O.P. (1928)'
    elif cid.startswith('op-g50'): src = 'Graduale O.P. (1950)'
    else: src = book.split(',')[0] or 'Dominican books'
    page = c.get('pg') or ''
    u = [[k, mtitle(k)] + ([etitle(k)] if etitle(k) and etitle(k) != mtitle(k) else []) for k in dict.fromkeys(uses.get(cid, []))][:8]
    tr = D.get('trans', {}).get(cid) or {}
    add(cid, re.sub(r'\s*\(.*?\)\s*', ' ', c.get('i') or '').strip(), typ, h.get('mode', ''), src + (', p. ' + page if page else ''),
        cid if re.match(r'^\d+$', cid) else '', f, u, (tr.get('t') or ''))

seen = set(x[0] for x in out)
# ---- the chants set or transcribed for this site
SKIP = {'Oratio', 'Lectio', 'Epistola', 'Evangelium', 'Psalmus', 'Preces', 'Absolutio', 'Lectio brevis', 'Responsum', 'Versiculus', 'undefined'}
PAGE = [(r'^op-(hw|ash|mand|abl|lit|exsultet|vexilla|pange|tantum)|^op13|^op39|^op-hw', 'holyweek.html'), (r'^op-(ten|hv)', 'holyweek.html'),
        (r'^op-g28|^op-g50|^op-m39|^opX|^op-pax|^op-pater|^op59', 'index.html')]
for f in sorted(glob.glob('gabc/op*.gabc')):
    cid = os.path.basename(f)[:-5]
    if cid in seen or cid == 'op13-tedeum' or cid.startswith(('op30-', 'op-b09-')) or re.search(r'op-passio|^op-hyf-', cid): continue      # op-hyf: the whole hymns, shown in place of their chant
    h = gabc_header(f); typ = h.get('office-part', '')
    if not typ or (typ in SKIP and not re.match(r'^op-ten-h-l0[1-9]$', cid)): continue      # the Lamentations have a melody of their own
    if re.match(r'^op-ten-h-l0[1-9]$', cid): typ = 'Lamentatio'
    if re.search(r'-vel$', cid): continue
    pg = next((p for r, p in PAGE if re.search(r, cid)), 'index.html')
    src = (h.get('book') or 'Dominican books').split(';')[0]
    src = re.sub(r'\s*\(pdf[^)]*\)', '', src)[:110]
    nm = h.get('name', '') or lyrics(f)
    if cid.startswith('op-hy-'):
        # the hymns of St Thomas Aquinas set out in full for the library (tools/hymns/build_aquinas.py): sung nowhere else on the site
        add(cid, nm, typ, h.get('mode', ''), h.get('book', ''), h.get('gregobase', ''), f, [], '', h.get('commentary', ''))
        continue
    add(cid, nm if len(nm) < 70 else lyrics(f), typ, h.get('mode', ''), src, '', f, [['_page', pg]], '')

# ---- the Passions, one entry each (their paragraphs are files of their own)
for k, la, en_name in [('mt', 'Passio secundum Matthæum', 'Palm Sunday'), ('mc', 'Passio secundum Marcum', 'Tuesday of Holy Week'),
                       ('lc', 'Passio secundum Lucam', 'Wednesday of Holy Week'), ('jo', 'Passio secundum Ioannem', 'Good Friday')]:
    first = sorted(glob.glob('gabc/op-passio-%s-0*.gabc' % k))
    first = [f for f in first if re.search(r'\([^)]*[a-m][^)]*\)', open(f, encoding='utf-8').read().split('%%')[-1].replace('(c3)', '').replace('(c4)', ''))]
    if first: add('op-passio-%s' % k, la, 'Passio', '', 'Processionarium O.P. (1913), pp. 435-440: the Dominican Passion tones', '', first[0], [['_page', 'holyweek.html']], en_name)
for k, nm in [('mt', 'The Passion according to Matthew (English, beta)'), ('mc', 'The Passion according to Mark (English, beta)'), ('lc', 'The Passion according to Luke (English, beta)'), ('jo', 'The Passion according to John (English, beta)')]:
    first = sorted(glob.glob('gabc/op-passio-en-%s-0*.gabc' % k))
    first = [f for f in first if re.search(r'\([^)]*[a-m][^)]*\)', re.sub(r'\([cf]b?\d\)', '', open(f, encoding='utf-8').read().split('%%')[-1]))]
    if first: add('op-passio-en-%s' % k, nm, 'Passio', '', gabc_header(first[0]).get('commentary', '')[:110], '', first[0], [['_page', 'holyweek.html']], '')

# ---- the Office (Antiphonarium; GregoBase)
OF = json.load(open('data/chant/office.json', encoding='utf-8'))
KIND = {'hy': 'Hymnus', 're': 'Responsorium', 'rb': 'Responsorium breve'}
for key, v in OF.items():
    cid = str(v[0]).split('~')[0]; f = 'data/chant/op/%s.gabc' % cid
    if not os.path.exists(f) or ('o' + cid) in seen: continue
    seen.add('o' + cid)
    typ = 'Responsorium breve' if '-br-' in cid else KIND.get(key[:2], 'Antiphona')
    if key[:2] in KIND and not key[2:]: typ = 'Antiphona'
    gb = cid if re.match(r'^\d+$', cid) else ''
    add('o' + cid, lyrics(f), typ, v[1] if v[1] not in ('0', '') else '', ('GregoBase, Dominican version' if gb else 'Dominican books, transcribed here'), gb, f, [['_page', 'office.html']], '')

# ---- what the pages draw from a file of its own, without office.json (Joseph, 22 Dec 2026: "Make sure that all the chant also makes it on the library"): the Te Deum, the
# Benedicamus Domino after the Antiphonary of 1933 (js/tones.js BEN), the Alleluia of the Resurrection and the short responsory of Compline in Passiontide (js/office.js)
BEN = {'4206': 'on feasts of the I class', '4227': 'on feasts of Our Lady', '7984': 'on feasts of the II class', '7985': 'on greater Sundays and common Totum Duplex feasts', '7986': 'on Duplex feasts and lesser Sundays', '7993': 'on Semiduplex and Simplex feasts', '7994': 'on ferias'}
for cid, w in BEN.items(): add('o' + cid, 'Benedicámus Dómino', 'Benedicamus Domino', '', 'Antiphonarium O.P. (1933), pp. 11-12', cid, 'data/chant/op/%s.gabc' % cid, [['_page', 'office.html']], 'Let us bless the Lord. ℟. Thanks be to God.', 'Sung at Lauds and Vespers ' + w + '.')
TDE = 'We praise thee, O God: we acknowledge thee to be the Lord. '
TDL = [l for l in json.load(open('data/rites/habit.json', encoding='utf-8'))['editions']['1930']['parts'] if l['id'] == 'pax'][0]['lines']
TDEN = ' '.join(l['en'] for l in TDL if l.get('ve'))
add('oTa1-5', 'Te Deum laudámus', 'Hymnus', '4', 'Antiphonarium O.P. (1933), pp. 140*-143*', '', 'data/chant/op/Ta1-5.gabc', [['_page', 'office.html'], ['_page', 'rites.html']], TDEN, 'All kneel at the verse Te ergo quǽsumus.')
add('op13-tedeum', 'Te Deum laudámus', 'Hymnus', '4', 'Processionarium O.P. (1913), pp. 120-123', '', 'gabc/op13-tedeum.gabc', [['_page', 'rites.html']], TDEN, 'The same notes as in the Antiphonary of 1933; the small strokes between the words are those of the book of 1913.')
# the burial (tools/rites/burial_chant.py): what stands in no other book of the site
BUR = {l['g'][5:-2]: l for p in json.load(open('data/rites/burial.json', encoding='utf-8'))['editions']['1930']['parts'] for l in p['lines'] if l.get('g')}
for f, K in (('subvenite', 'subvenite chorus'), ('antequam', 'antequam commissa'), ('clementissime', 'clem clemb clemc domine'), ('libera', 'libera dies tremens quid nunc creator')):
    f = 'op30-' + f; h = gabc_header('gabc/%s.gabc' % f)
    en = ' '.join(('℣. ' if BUR[k].get('lab') == '℣.' else '') + re.sub(r'\{([^|{}]*)\|[^{}]*\}', r'\1', BUR[k]['en']) for k in K.split())
    add(f, h['name'], h['office-part'], h['mode'], h['book'], '', 'gabc/%s.gabc' % f, [['_page', 'rites.html#burial']], re.sub(r'\[\+|\]| ⁎+', '', en).replace('  ', ' '), h['commentary'] + '.')
# Benediction (tools/rites/benediction.py; Cantus pro Benedictionibus SS. Sacramenti O.P. 1909, tools/chant/ben09): each chant with the English of its place on the rites page
B09 = {}
for p in json.load(open('data/rites/benediction.json', encoding='utf-8'))['editions']['1930']['parts']:
    for l in p['lines']:
        if l.get('g', '').startswith('ben'): B09.setdefault(l['g'].split('.')[0][3:], []).append(l['en'])
for f, k, w in [('tantum-%d' % i, 'tan%d' % i, {1: 'The Order’s first tune.', 2: 'The Order’s second tune.', 3: 'The Order’s third tune.', 4: 'From the Variæ Preces of the Benedictines.', 5: 'From the Manuale of the Benedictines.', 6: 'From the Manuale of the Benedictines.'}[i]) for i in range(1, 7)] + [
        ('osalutaris', 'salut', 'From the hymn Verbum supernum of the Order’s Processionary.'), ('adoro', 'adoro', 'The rhythm of St Thomas Aquinas, with the words “te supplex”.'), ('aveverum', 'ave', ''), ('panis-1', 'panisa', 'From the hymn Sacris solemniis of the Order.'), ('panis-2', 'panisb', 'Another melody, from the Vatican Gradual.'),
        ('venite', 'venite', 'An antiphon of the old Gallican liturgy, used at Lyons.'), ('pontifice', 'papa', 'For the Pope.'), ('tuespetrus', 'petrus', 'For the Pope.'), ('laudate-5', 'laud5', 'Psalm 116, after the blessing; the other verses are sung in the same way.'), ('laudate-6', 'laud6', 'Psalm 116, after the blessing; the other verses are sung in the same way.'),
        ('corjesu', 'cor', 'After the blessing.'), ('parce', 'parce', 'After the blessing.')]:
    f = 'op-b09-' + f; h = gabc_header('gabc/%s.gabc' % f)
    add(f, h['name'], {'Prosa': 'Hymnus', 'Psalmus': 'Versus', 'Versiculus': 'Versus', 'Invocatio': 'Antiphona'}.get(h['office-part'], h['office-part']), h['mode'], h['book'], '', 'gabc/%s.gabc' % f, [['_page', 'rites.html#benediction']], ' '.join(B09[k]), 'Benediction of the Blessed Sacrament. ' + w)
for cid, typ in (('6913', 'Antiphona'), ('C49-inmanus-pass', 'Responsorium breve')):
    if 'o' + cid not in seen: add('o' + cid, lyrics('data/chant/op/%s.gabc' % cid), typ, '8' if cid == '6913' else '4', 'GregoBase, Dominican version' if cid == '6913' else 'Dominican books, transcribed here', cid if cid == '6913' else '', 'data/chant/op/%s.gabc' % cid, [['_page', 'office.html']], '')
# the tones of the Glória Patri in the responsories and the tunes of the hymns by Hour, season and rank (tools/chant/gloria33.py, hymn_tunes33.py), Antiphonary of 1933
GLEN = 'Glory be to the Father, and to the Son, and to the Holy Ghost.'
for k, w in [(str(i), 'in the great responsories, mode ' + 'I II III IV V VI VII VIII'.split()[i - 1]) for i in range(1, 9)] + [('br4', 'in the short responsories, mode IV'), ('br6a', 'in the short responsories, mode VI, with Allelúia'), ('br6', 'in the short responsories, mode VI, without Allelúia')]:
    f = 'data/chant/op/A33-gloria-%s.gabc' % k
    add('oA33-gloria-' + k, 'Glória Patri, ' + w.split(', ')[0].replace('in the great responsories', 'in Responsóriis prolíxis').replace('in the short responsories', 'in Responsóriis brévibus'), 'Toni Communes', re.sub(r'\D', '', k), 'Antiphonarium O.P. (1933), %s' % ('p. 4' if k[:2] == 'br' else 'pp. 2-4'), '', f, [['_page', 'office.html']], GLEN, 'The verse Glória Patri ' + w + '. The Processionarium of 1913 has the same notes.')
have = {x[0] for x in out}
HYEN = {'ant': 'That we may sing more fully the glory of Antoninus, breathe now upon our hearts, O almighty God.', 'ave': 'Hail, thou star of ocean, kindly Mother of God, and ever Virgin, happy gate of heaven.',
        'comp': 'While the crime of Adam is loosed by the flowing of the blood of Christ, the pleasure of Eve is paid for by the weeping of the Virgin Mary.', 'dom6': 'O mighty Ruler, God of truth, who orderest the changes of things, who givest the morning its brightness, and the noonday its fires:',
        'ecd': 'Behold, now the shadow of night groweth thin, the glowing dawn of light shineth: with all our strength let us all entreat the Almighty.', 'istd': 'This hallowed Confessor of the Lord was sober, chaste and quiet, while this present life quickened the limbs of his body.',
        'pam': 'Now that the star of light has risen, let us humbly pray to God that in the deeds of the day he may keep us from harm.', 'smd': 'The glorious joys of the merits of the Saints let us sing, O companions, and their valiant deeds: for our heart burneth to set forth in song that most excellent race of conquerors.'}
HYEN['issd'] = HYEN['istd']
for f in sorted(glob.glob('data/chant/op/A33-hy-*.gabc')):
    h = gabc_header(f); gid = {'pam': 5653, 'dom6': 9902, 'ant': 5548, 'comp': 5681, 'istd': 6414, 'issd': 6944, 'smd': 6588, 'ave': 10008, 'ecd': 6808}.get(os.path.basename(f)[7:-5])
    if gid and str(gid) not in have and 'o%d' % gid not in have:
        add('o' + os.path.basename(f)[:-5], lyrics(f), 'Hymnus', h.get('mode', ''), 'Antiphonarium O.P. (1933)', str(gid), f, [['_page', 'office.html']], HYEN[os.path.basename(f)[7:-5]], 'One strophe, for its melody: ' + h.get('name', '') + '.')
# the tunes of the hymns by rank in the Antiphonary of 1862 (tools/office/hymntones09.py): the 1909 Office
for cid, md, pg, w in (('J1-807-1', '1', 't. I, p. *74', 'on Totum Duplex feasts'), ('J1-807-2', '1', 't. I, p. *74', 'on Duplex feasts'), ('J1-808-1', '8', 't. I, p. *75', 'on Simplex feasts'),
                       ('J1-790-1', '7', 't. I, p. *57', 'on Totum Duplex feasts'), ('J2-690-1', '1', 't. II, p. *2', 'on feasts of Our Lady'), ('J2-693-1', '1', 't. II, p. *5', 'on feasts of Our Lady'),
                       ('J2-693-2', '2', 't. II, p. *5', 'the other tone, on Saturdays and lesser days of Our Lady')):
    f = 'data/chant/op/%s.gabc' % cid
    en = 'Him whom earth, and sea, and sky worship, adore and proclaim, who ruleth the threefold frame of things, the cloister of Mary beareth.' if cid.startswith('J2-693') else HYEN['ave'] if cid == 'J2-690-1' else HYEN['smd'] if cid == 'J1-790-1' else HYEN['istd']
    if 'o' + cid not in {x[0] for x in out}: add('o' + cid, lyrics(f), 'Hymnus', md, 'Antiphonarium O.P. (1862), ' + pg, '', f, [['_page', 'office.html']], en, 'One strophe, for its melody: ' + w + '.')
# the other tunes of the hymns, each once with its first strophe, by the rule of the day (hymntones09.py, hymntones54.js) and at Compline (telucis09.py, js/office.js)
HYT = json.load(open('tools/library/hymn_tunes.json', encoding='utf-8'))
for cid, (md, src, w, en) in HYT.items():
    f = 'data/chant/op/%s.gabc' % cid
    if 'o' + cid not in {x[0] for x in out}: add('o' + cid, lyrics(f), 'Hymnus', md, src, '', f, [['_page', 'office.html']], en, 'One strophe, for its melody: the tune ' + w + '.' if 'telucis' not in cid else 'At Compline ' + w + '.')
# the hymn of Matins at Christmas in the Matutinum of 1936 (the 1862 book's own reading of it is tied to the words: J1-199-1)
add('oM36-hy-nat', lyrics('data/chant/op/M36-hy-nat.gabc'), 'Hymnus', '1', 'Matutinum O.P. (1936), pp. 25-26', '', 'data/chant/op/M36-hy-nat.gabc', [['_page', 'office.html']], 'O Christ, Redeemer of all, only Son of the Father, alone born of the Father ineffably before all beginning.', 'At Matins of Christmas. The Antiphonary of 1862 has a flat at “Solus”.')
VCEN = ' '.join(l['en'] for l in [q for q in json.load(open('data/rites/habit.json', encoding='utf-8'))['editions']['1930']['parts'] if q['id'] == 'ves'][0]['lines'] if l.get('hy')).replace(' / ', ' ')
for x in out:
    if x[0] == 'o7240': x[8] = VCEN; x[7] = [['_page', 'office.html'], ['_page', 'rites.html']]
    if x[0] in ('7347', '7348', 'op-abl-a18', 'o4578', 'oJ1-75-1'): x[7] = x[7] + [['_page', 'rites.html']]

# ---- the hymns sung whole (tools/hymns/build_full.py): the library shows gabc/op-hyf-<id>.gabc where there is one, and the
# stanzas that could not be set in notes as text (tools/hymns/extra_text.json)
EXTRA = json.load(open('tools/hymns/extra_text.json', encoding='utf-8')) if os.path.exists('tools/hymns/extra_text.json') else {}
def first_line(f):
    # a hymn is named by its first line: the words up to the first bar
    b = open(f, encoding='utf-8').read().split('%%')[-1]
    b = re.sub(r"<sp>'(ae|æ)</sp>", 'ǽ', b); b = re.sub(r'<sp>(ae|æ)</sp>', 'æ', b)
    out_, cur = [], ''
    for t, n in re.findall(r'([^()]*)\(([^)]*)\)', b):
        t = re.sub(r'<[^>]+>', '', t)
        if re.match(r'^[cf]b?\d$', n.strip()): continue
        if t.strip() and re.search(r'[A-Za-zÀ-ÿǽœŒǼ]', t): cur += (' ' if t[:1].isspace() and cur else '') + t.strip()
        elif re.match(r'^(;\d?|:|::)$', n.strip()) and len(cur.split()) >= 4: break
    return re.sub(r'^\d+\.\s*', '', cur).strip().rstrip(',;:.')
# an antiphon and a canticle verse that the Office files call hymns
for x in out:
    if x[0] in ('o5238', 'o6705'): x[2] = 'Antiphona'
for x in out:
    if x[2] != 'Hymnus' or x[0] in ('oTa1-5', 'op13-tedeum'): continue
    fl = first_line(x[6]) if x[0] not in ('6986', '7136', 'op13-glorialaus', 'o5238', 'o6705') else ''
    if 3 <= len(fl) <= 70: x[1] = fl
    full = 'gabc/op-hyf-%s.gabc' % x[0]
    if os.path.exists(full):
        x[6] = full
        cm = gabc_header(full).get('commentary', '')
        while len(x) < 10: x.append('')
        x[9] = (x[9] + ' ' if x[9] else '') + cm
    if x[0] in EXTRA:
        while len(x) < 11: x.append('')
        x[9] = (x[9] + ' ' if x[9] else '') + 'The other stanzas, from ' + EXTRA[x[0]][0] + ', are printed below: their syllables do not match the melody line for line.'
        x[10] = EXTRA[x[0]][1]

# ---- English for the chants that had none (Joseph, 5 Dec 2026: "make sure all of the chants have a English translation, even
# if it's an AI translation"): tools/library/en_extra.json, {id: [English, source]}. The source is 'do' (the Office's English
# on this site, from Divinum Officium), 'site' (English found elsewhere on the site) or 'ai' (AI translation, not yet checked
# by a human translator); the chant's page says so under the English (ensrc below).
ENX = json.load(open('tools/library/en_extra.json', encoding='utf-8')) if os.path.exists('tools/library/en_extra.json') else {}
ensrc = {}
for x in out:
    if x[0].startswith('op30-') or (x[0].startswith('op-b09-') and not re.match('op-b09-(tantum|laudate|tuespetrus)', x[0])): ensrc[x[0]] = 'ai'      # (the English of the burial and of Benediction on rites.html)
    if x[0].startswith('op-b09-tantum'): ensrc[x[0]] = 'dm'
    if not x[8] and x[0] in ENX:
        x[8] = ENX[x[0]][0]
        if ENX[x[0]][1] in ('do', 'ai'): ensrc[x[0]] = ENX[x[0]][1]
# the rest: the English that stands beside the same Latin in the Office on this site ('of')
def letters(t):
    t = re.sub(r'<[^>]+>', ' ', t); t = re.sub(r'℣\.|℟\.(?:br\.)?|\bAnt\.|\*|†', ' ', t).lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')
    import unicodedata; return re.sub(r'[^a-z]', '', ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)))
def office_english():
    """the antiphons (and hymns) line by line, a responsory with its verse: {letters of the Latin: English}"""
    A, Q = {}, {}
    for r in ('office', 'office1909'):
        C = json.load(open('data/%s/common.json' % r, encoding='utf-8')); done = set()
        for f in sorted(glob.glob('data/%s/20*/*.json' % r)):
            D = json.load(open(f, encoding='utf-8')); B = D.get('b', {})
            for h in D['h'].values():
                for row in h:
                    if len(row) < 2 or tuple(row[:2]) in done: continue
                    done.add(tuple(row[:2])); la, en = [[l for l in (B.get(q) or C.get(q) or '').split('\n') if '<n>' not in l] for q in row[:2]]
                    if len(la) != len(en): continue
                    for k, (a, b) in enumerate(zip(la, en)):
                        if 'præparatione' in a or 'in preparation' in b or not b.strip(): continue
                        if re.match(r'<r>℟\.', a) and k + 1 < len(la) and re.match(r'<r>℣\.', la[k + 1]) and len(letters(a)) > 17: Q.setdefault(letters(a), (b + ' ' + en[k + 1], a))
                        elif len(letters(a)) > 8: A.setdefault(letters(re.sub(r'^<r>[^<]*</r>\s*', '', a)), (b, a))
    return A, Q
# a key of office.json that begins with "re", "hy" or "rb" is a responsory, a hymn or a short responsory only when that is a mark: "Revértere in terram", "Regnávit Dóminus", "Hymnum
# cantáte" are antiphons (found 24 Dec 2026: 60 antiphons stood in the Library as responsories): the Office's own line says which
A, Q = office_english(); TIED = {}
for k_, v_ in OF.items(): TIED.setdefault('o' + str(v_[0]).split('~')[0], []).append(k_)
QALL, ntyp = set(Q), 0
for x in out:
    if x[2] not in ('Responsorium', 'Hymnus', 'Responsorium breve') or x[0] not in TIED or '-br-' in x[0]: continue
    if all(t in A and t[2:] not in A and not any(q.startswith(t[2:][:40]) for q in QALL) for t in TIED[x[0]]): x[2] = 'Antiphona'; ntyp += 1
print('antiphons that had been called responsories or hymns', ntyp)
need = [x for x in out if not x[8]]
if need:
    QK = sorted(Q, key=len, reverse=True); AK = sorted((k for k in A if len(k) > 30), key=len, reverse=True)
    def words_of(f):
        b = open(f, encoding='utf-8').read().split('%%')[-1]; b = re.sub(r"<sp>'?(ae|æ)</sp>", 'æ', b); b = re.sub(r'<sp>(oe|œ)</sp>', 'œ', b); b = re.sub(r'<eu>.*?</eu>', '', b); b = re.sub(r'<sp>.*?</sp>', '', b)
        b = re.sub(r'<v>[^<]*?(ae|oe)[^<]*</v>', r'\1', b); return re.sub(r'\([^)]*\)', '', b)
    for x in need:
        if not os.path.exists(x[6]): continue
        k = letters(re.split(r'T\.? ?P\.', re.sub(r'<[^>]+>', '', words_of(x[6])))[0]); k = re.sub(r'euouae$', '', k); en = None
        if x[2] in ('Responsorium', 'Responsorium breve'): q = next((q for q in QK if k.startswith(q)), None); en = Q.get(q)
        else: en = A.get(k) or A.get(re.sub(r'(alleluia)+$', '', k)) if 'alleluia' not in k[-8:] else A.get(k)
        if not en:       # by the words of the Office that the chant is tied to (data/chant/office.json): the score's own words may differ a little
            for t in TIED.get(x[0], []):
                u = (t[2:] if x[2] != 'Antiphona' and t[:2] in KIND or t[:2] == 'iv' and x[2] == 'Antiphona' else t).split('_')[0]
                en = A.get(u) or Q.get(u) or Q.get(next((q for q in QK if u.startswith(q)), None)) or A.get(next((q for q in AK if u.startswith(q)), None) if x[2] == 'Hymnus' else None)
                if not en and len(u) > 24: en = Q.get(next((q for q in QK if q.startswith(u)), None)) or A.get(next((q for q in AK if q.startswith(u)), None))
                if en: break
        if en:
            en, la = en
            if re.match(r'^oT?[JN]', x[0]) or x[0][1:3] in ('Ta',):   # (the first words as the Office has them: the reader of the staves cut some words in two)
                w = re.sub(r'<[^>]+>|⟦[^⟧]*⟧|⟨[^⟩]*⟩|\*', '', re.sub(r'^\s*<r>[^<]*</r>', '', la)).split(); x[1] = ' '.join(w[:7]).rstrip(',;:.') + ('…' if len(w) > 7 else '')
            en = re.sub(r'<r>℣\.</r>', '℣.', en); en = re.sub(r'<[^>]+>', '', en).replace(' / ', ' ').replace(' * ', ' '); en = re.sub(r'⟦[^⟧]*⟧|⟨[^⟩]*⟩', '', en)
            x[8] = re.sub(r'\s+', ' ', re.sub(r'^\s*℟\.(br\.)?\s*', '', en)).strip(); x[8] = re.sub(r'^Ant\.\s*', '', x[8]); ensrc[x[0]] = 'of'
# names: no marks of the engraver, no "Ant.", and where the score gives two readings of a word, the words of the Office
for x in out:
    if x[0][0] != 'o' or x[0][:2] == 'op': continue
    x[1] = re.sub(r',(?=[a-zà-ÿ])', ', ', re.sub(r'\s*\*\s*', ' ', re.sub(r'\\greheightstar\s*', '', re.sub(r'^Ant\.\s*', '', x[1])))).replace('  ', ' ')
    if ')' in x[1]:
        la = next((A[t][1] for t in TIED.get(x[0], []) if t in A), None)
        if la: w = re.sub(r'<r>[^<]*</r>|<[^>]+>|⟦[^⟧]*⟧|⟨[^⟩]*⟩|\*', '', la).split(); x[1] = ' '.join(w[:7]).rstrip(',;:.') + ('…' if len(w) > 7 else '')
        else: print('NAME', x[0], x[1])
print('English', sum(1 for x in out if x[8]), 'of', len(out), {k: list(ensrc.values()).count(k) for k in ('do', 'ai', 'of')})

types = {}
for x in out: types[x[2]] = types.get(x[2], 0) + 1
srcs = {}
for x in out:
    s0 = re.sub(r',? p+\. .*$', '', x[4]); srcs[s0] = srcs.get(s0, 0) + 1
open('data/library.js', 'w', encoding='utf-8').write(
    '/* The chant library (library.html), built by tools/library/build_library.py: [id, incipit, type, mode, source, gregobase id,\n'
    '   file, uses [[mass key or "_page", title]], English]; ensrc: where the English is from, when not the site\'s own. */\n'
    'window.LIBRARY = ' + json.dumps({'chants': out, 'ensrc': ensrc}, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('chants', len(out), 'bytes', os.path.getsize('data/library.js'))
print(sorted(types.items(), key=lambda x: -x[1]))
print(sorted(srcs.items(), key=lambda x: -x[1])[:15])

# the compact index for the search box (js/shell.js): [id, incipit, type, mode, source]
ix = [[x[0], x[1], x[2], x[3], re.sub(r',? p+\. .*$', '', x[4])[:60]] for x in out if x[1]]
open('data/library_ix.js', 'w', encoding='utf-8').write('/* The chant library, for the search box: built by tools/library/build_library.py */\n'
    'window.LIBRARY_IX = ' + json.dumps(ix, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('search index', os.path.getsize('data/library_ix.js'))

