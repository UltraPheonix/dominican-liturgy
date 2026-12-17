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
    b = re.sub(r'\([^)]*\)', '', b); b = re.sub(r'<[^>]+>', '', b); b = re.sub(r'\[[^\]]*\]', '', b)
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
    if cid in seen or re.search(r'op-passio|^op-hyf-', cid): continue      # op-hyf: the whole hymns, shown in place of their chant
    h = gabc_header(f); typ = h.get('office-part', '')
    if not typ or typ in SKIP: continue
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
for k, nm in [('mt', 'The Passion according to Matthew (English, beta)'), ('lc', 'The Passion according to Luke (English, beta)'), ('jo', 'The Passion according to John (English, beta)')]:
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
    typ = KIND.get(key[:2], 'Antiphona')
    if key[:2] in KIND and not key[2:]: typ = 'Antiphona'
    gb = cid if re.match(r'^\d+$', cid) else ''
    add('o' + cid, lyrics(f), typ, v[1] if v[1] not in ('0', '') else '', ('GregoBase, Dominican version' if gb else 'Dominican books, transcribed here'), gb, f, [['_page', 'office.html']], '')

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
        if t.strip() and re.search(r'[A-Za-zÀ-ÿ]', t): cur += (' ' if t[:1].isspace() and cur else '') + t.strip()
        elif re.match(r'^(;\d?|:|::)$', n.strip()) and len(cur.split()) >= 4: break
    return re.sub(r'^\d+\.\s*', '', cur).strip().rstrip(',;:.')
# an antiphon and a canticle verse that the Office files call hymns
for x in out:
    if x[0] in ('o5238', 'o6705'): x[2] = 'Antiphona'
for x in out:
    if x[2] != 'Hymnus': continue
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
    if not x[8] and x[0] in ENX:
        x[8] = ENX[x[0]][0]
        if ENX[x[0]][1] in ('do', 'ai'): ensrc[x[0]] = ENX[x[0]][1]
print('English', sum(1 for x in out if x[8]), 'of', len(out), {k: list(ensrc.values()).count(k) for k in ('do', 'ai')})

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

