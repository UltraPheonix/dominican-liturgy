#!/usr/bin/env python3
"""FIX entries for the 1954 Office from the laptop's LABELLING of the Breviarium S.O.P. 1924 (Theissling): every block of the
book's Proper of the Saints carries a label "<part>.<piece>" (mat.l4, all.oratio, mat.homily_ref ...). This takes, for the feasts
of the Proper of the Saints on the days of tools/office/diff54.json, what build54.py takes from a Semiduplex / Duplex / Totum
Duplex (communis) feast (§ XII.6, pp. [22]-[23]) and writes it, marked "machine reading, not yet checked against the book", to
    tools/office/b24/fix/sancti_labels.json   (feasts)
    tools/office/b24/fix/commune_labels.json  (an 'Aliud Evangelium' of a Common named by a feast and not yet read by eye)
Checked entries (fix/sancti_*.json, fix/commune_*.json read by eye) are never replaced: checked beats machine (build54 keeps
the checked one when both exist).

The text is exactly as the machine read it, except: words broken at a line end are joined ("salú-\\ntem" -> "salútem", only
before a small letter) and markdown marks (**, leading #) are dropped. Nothing is filled in: a feast is left out (and the reason
printed) when the book's page asks for something build54 does not do, or when a piece cannot be placed with certainty:
  - § XII.3 (p. [22]): feasts of the Lord, B. M. V., Angels, St John Baptist, St Joseph, Apostles, Evangelists, I and II class
    feasts keep the Psalms of the Common: build54 gives the Psalms of the feria;
  - § XII.4: a feast with its own antiphons keeps them with their Psalms: build54 has no place for them;
  - a feast "ut in Festo ..." of another feast, the Christmas season (printed in the Proper of Time), Paschaltide (§ XII.10);
  - a Common the site does not have yet (Martyrs, Doctors, B. M. V., Apostles ...);
  - a label, rubric or reference this script does not understand;
  - lessons missing, out of order beyond a plain mis-numbered heading, a prayer without its conclusion.

python3 tools/office/b24/labels24.py [LABELS_DIR]        (default /home/claude/labels)
"""
import json, os, re, sys, glob, subprocess, unicodedata, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
LAB = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/labels'
MARK = 'machine reading (labelled), not yet checked against the book'
ROMAN = {'j': 1, 'i': 1, 'ij': 2, 'ii': 2, 'iij': 3, 'iii': 3, 'iv': 4, 'v': 5, 'vj': 6, 'vi': 6, 'vij': 7, 'vii': 7,
         'viij': 8, 'viii': 8, 'ix': 9}
RNUM = r'(?:viij|viii|vij|vii|iij|iii|ij|ii|iv|ix|vj|vi|v|j|i)'

def plain(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower().replace('æ', 'ae').replace('œ', 'oe')

# ------------------------------------------------------------------ text as machine-read, joined at the line ends
def _join(m):
    a, b = m.group(1), m.group(2)
    return a + b if b.islower() else m.group(0)

def clean(t):
    t = t.replace('**', '')
    t = re.sub(r'(?m)^#+\s*', '', t)
    t = re.sub(r'(\w)-\s*\n\s*(\w)', _join, t)          # "salú-\ntem"
    t = re.sub(r'(\w)- (\w)', _join, t)                   # "salú- tem" (a line end the reader made a space)
    return re.sub(r'\s+', ' ', t.replace('\n', ' ')).strip()

def join_texts(ts):
    out = ''
    for t in ts:
        if not out: out = t; continue
        if out.endswith('-') and re.match(r'\w', t) and t[0].islower() and re.search(r'\w-$', out): out = out[:-1] + t
        else: out += ' ' + t
    return out

# ------------------------------------------------------------------ the site's data
def engine(years):
    out = {}
    for y in years:
        r = subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), str(y)], capture_output=True, text=True, check=True, cwd=REPO)
        for d in json.loads(r.stdout): out[d['date']] = d
    return out

def kal39():
    s = open(os.path.join(REPO, 'data', 'kalendar39.js'), encoding='utf-8').read()
    return json.loads(s[s.index('{'):s.rindex('}') + 1])

def fix_files():
    """key -> (file, entry) of every FIX entry; checked = read by eye"""
    F = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'fix', '*.json'))):
        if os.path.basename(f) in ('sancti_labels.json', 'commune_labels.json'): continue
        for k, v in json.load(open(f, encoding='utf-8')).items():
            if not k.startswith('_'): F[k] = (os.path.basename(f), v)
    return F

# ------------------------------------------------------------------ Commons
COMMON_NAMES = [(r'nec Virginis nec Martyris', 'nec'), (r'Virginis non Martyris', 'virg'), (r'Virginis (?:et )?Martyris', 'virg_mart'),
                (r'Confessoris non Pontificis', 'conf'), (r'Confessoris Pontificis', 'conf_pont'), (r'Abbatis', 'abb'),
                (r'Doctoris', '-Doctoris'), (r'Martyr', '-Martyrum'), (r'Apostol', '-Apostolorum'), (r'B\. Mari', '-B. M. V.'),
                (r'Dedicationis', '-Dedicationis'), (r'unius Confessoris', 'conf?')]
COMMON_FILES = {'conf': 'commune_unius_confessoris_non_pontificis.json', 'conf_pont': 'commune_unius_confessoris_pontificis.json',
                'abb': 'commune_unius_abbatis.json', 'virg': 'commune_unius_virginis_non_martyris.json',
                'virg_mart': 'commune_unius_virginis_martyris.json', 'nec': 'commune_unius_nec_virginis_nec_martyris.json'}

def common_named(s):
    for rx, k in COMMON_NAMES:
        if re.search(rx, s): return k
    return None

def common_of_title(title):
    t = plain(title)
    if re.search(r'\bmart|\bmm\b', t): return None
    if 'virg' in t: return 'virg'
    if 'vid' in t or 'matr' in t: return 'nec'
    if 'abb' in t: return 'abb'
    if re.search(r'\bep\.|episc|pap', t): return 'conf_pont'
    if 'conf' in t: return 'conf'
    return None

def chain_of(key, C):
    out = []
    while key:
        out.append(key); key = C[key].get('inherit')
    return out

def incipit_in(inc, text, n=3):
    w = re.findall(r'\w+', plain(inc))[:n]
    t = ' '.join(re.findall(r'\w+', plain(text)))
    return bool(w) and ' '.join(w) in t

# ------------------------------------------------------------------ the units
def load_unit(path):
    d = json.load(open(path, encoding='utf-8'))
    return d

def head_tokens(d):
    t = ' '.join(b[2] for b in d['blocks'][:6] if b[0] in ('heading', 'title', 'rank'))
    return plain(t)

STOP = set('sancti sanctae sanctorum beati beatae conf confessoris virg virginis mart martyris episc episcopi ep et ac papae ordinis '
           'praed praedicatorum op o p in de die abb abbatis vid viduae doct eccl ecclesiae duplex semiduplex totum simplex oratio '
           'confessorum virginum martyrum sociorum soc'.split())
def name_tokens(s):
    return {w for w in re.findall(r'[a-z]{4,}', plain(s).replace('j', 'i')) if w not in STOP}

SEC = [(r'\bIN (?:I|j) NOCTURNO\b', 'noct1'), (r'\bIN II NOCTURNO\b', 'noct2'), (r'\bIN III NOCTURNO\b', 'noct3'),
       (r'\bAD LAUDES\b', 'laud'), (r'\b(?:AD I VESPERAS|IN I VESPERIS|IN j VESPERIS)\b', 'v1'),
       (r'\b(?:AD II VESPERAS|IN II VESPERIS|AD VESPERAS)\b', 'v2'), (r'\bAD MATUTINUM\b', 'mat'),
       (r'\bAD (?:PRIMAM|TERTIAM|SEXTAM|NONAM)\b', 'hours'), (r'TEMPORE PASCHALI', 'pasch')]

KNOWN_RUBRICS = [
    (r'^Omnia,? (?:quæ hic (?:posita|notata) non sunt,? fiant |)de Communi (.*?)(?: præter| pag|\.|$)', 'common'),
    (r'^Omnia de Communi (.*?) præter hic posita', 'common'),
    (r'^In Quadragesima Homilia Feriæ cum suis RR\.?$', 'lent_homily'),
    (r'^Ad Vesperas et ad Matutinum sic incipit Hymnus:?$', 'hymn2'),
]

class Skip(Exception):
    pass

def parse(d, C, title):
    """-> (entry, notes) or raise Skip(reason)"""
    blocks = [(b[0], b[1], clean(b[2])) for b in d['blocks']]
    unsupported = []; rubrics = []; mems = []; notes = []
    sec = 'head'; ev = []
    for lab, cat, t in blocks:
        if lab in ('heading', 'title', 'rank') or (lab == 'commemoration' and cat.startswith('Sect') and re.match(r'^Oratio$', t)):
            for rx, s in SEC:
                if re.search(rx, t): sec = s
            m = re.match(r'^L[eé]ctio\s+(%s)\b\.?\s*(.*)$' % RNUM, t)
            if m and lab == 'heading': ev.append(('lhead', ROMAN[m.group(1)], m.group(2).strip(), sec)); continue
            ev.append(('head', t, sec)); continue
        ev.append((lab, t, sec))
    # ---- what is printed
    P = {}; ora = []
    les = {}       # (sec, n) -> list of text parts
    groups = []    # lessons in printed order: dict(sec, num_head, num_label, parts, heads, resp)
    cur = None; pending_heads = []; last = None
    for e in ev:
        kind = e[0]
        if kind == 'lhead':
            cur = {'sec': e[3], 'nh': e[1], 'nl': None, 'parts': [], 'heads': pending_heads + [('lhead', e[2])], 'resp': None}
            groups.append(cur); pending_heads = []; last = 'lhead'; continue
        if kind == 'head':
            h, s = e[1], e[2]
            if any(re.search(rx, h) for rx, _ in SEC):          # a new part of the Office: nothing carries over
                cur = None; pending_heads = []; last = 'sec'; continue
            if s == 'head' or re.match(r'^(Oratio|Duplex|Semiduplex|Totum|Simplex|Die \d)', h): continue
            if h.startswith('(Ex ') and s == 'noct2': notes.append('II Nocturn source: ' + h); continue
            if cur and cur['nl'] == 7 and cur['parts'] and cur['resp'] is None and s == 'noct3': cur['heads'].append(('mid', h))
            else: pending_heads.append(('head', h))
            continue
        lab, t, s = e
        part, _, piece = lab.partition('.')
        if lab in ('all.oratio', 'v1.oratio', 'laud.oratio', 'v2.oratio') and s not in ('pasch',):
            if last == lab and ora: ora[-1][1].append(t)
            else: ora.append((lab, [t]))
            last = lab; continue
        m = re.match(r'^(mat|pasch)\.l([1-9])$', lab)
        if m:
            if m.group(1) == 'pasch' or s == 'pasch': unsupported.append(lab); continue
            n = int(m.group(2))
            if cur is None or (cur['nl'] not in (None, n)) or (cur['resp'] is not None):
                cur = {'sec': s, 'nh': None, 'nl': n, 'parts': [], 'heads': pending_heads, 'resp': None}; groups.append(cur); pending_heads = []
            cur['nl'] = n; cur['parts'].append(t); last = lab; continue
        m = re.match(r'^mat\.r([1-9])$', lab)
        if m:
            if cur is None: unsupported.append(lab + ' (no lesson before it)'); continue
            if cur['resp'] is not None: unsupported.append(lab + ' (second responsory after one lesson)'); continue
            cur['resp'] = [int(m.group(1)), t]; last = lab; continue
        if lab == 'mat.resp':
            if last and re.match(r'^mat\.r[1-9]$', last) and cur and cur['resp']:
                cur['resp'][1] = join_texts([cur['resp'][1], t]); continue
            unsupported.append('mat.resp: ' + t[:60]); continue
        if lab in ('mat.homily_ref', 'mat.lessons_ref'):
            if cur is not None and cur['nl'] == 7 and cur['parts'] and s == 'noct3' and not re.match(r'^(Homilia in Evangelium|Lectiones)', t):
                cur['heads'].append(('mid', t)); continue            # "(In Apolog. de fuga sua)" read as a reference
            if s == 'noct3' and re.match(r'^Homil[ií]a sancti|^Homil[ií]a ven', t):
                pending_heads.append(('head', t)); continue
            P.setdefault('_refs', []).append((s, t)); last = lab; continue
        if lab == 'mat.ev':
            if s == 'noct3' and re.match(r'^In illo t[eé]mpore', t): P['_ev7text'] = t; continue
            unsupported.append(lab + ': ' + t[:50]); continue
        if lab == 'rubric':
            rubrics.append((s, t)); last = lab; continue
        if lab == 'commemoration':
            mems.append(t); last = lab; continue
        if lab == 'v1.hymn':
            P['_hymn'] = t; continue
        unsupported.append(lab + ': ' + t[:50])
    # ---- rubrics
    flags = set(); common_rubric = None
    for s, t in rubrics:
        for rx, k in KNOWN_RUBRICS:
            m = re.match(rx, t)
            if m:
                flags.add(k)
                if k == 'common': common_rubric = m.group(1)
                break
        else:
            if s == 'pasch' or t.startswith('TEMPORE PASCHALI'): notes.append('Paschaltide rubric (not used outside Paschaltide): ' + t); continue
            unsupported.append('rubric: ' + t)
    if unsupported: raise Skip('labels or rubrics this script does not take: ' + ' | '.join(unsupported))
    # ---- the prayer
    oras = [(l, join_texts(p)) for l, p in ora]
    if not oras: raise Skip('prayer not found')
    if len(set(o for _, o in oras)) > 1: raise Skip('more than one prayer printed: ' + ' | '.join('%s: %s' % (l, o[:40]) for l, o in oras))
    P['oratio'] = oras[0][1]
    if not re.search(r'(Per|Per eúmdem|Per eumdem|Per eúndem|Qui vivis|Qui tecum vivit|Qui tecum|Qui vivit)\.?$', P['oratio']):
        raise Skip('the prayer does not end with its conclusion (cut short?): ...' + P['oratio'][-50:])
    # ---- the lessons, by nocturn, in printed order
    by = {'noct1': [], 'noct2': [], 'noct3': []}
    for g in groups:
        if g['sec'] not in by: raise Skip('a lesson outside the three Nocturns (%s)' % g['sec'])
        by[g['sec']].append(g)
    for sec, base in (('noct1', 1), ('noct2', 4), ('noct3', 7)):
        gs = by[sec]
        if not gs: continue
        if len(gs) != 3: raise Skip('%s: %d lessons printed, not 3' % (sec, len(gs)))
        for j, g in enumerate(gs):
            n = base + j
            if not g['parts']: raise Skip('%s: lesson %d has no text' % (sec, n))
            if g['nl'] != n or (g['nh'] not in (None, n)):
                notes.append('lesson %d: label says %s, heading says %s; placed by its printed order as lesson %d (the %s of the %s)'
                             % (n, g['nl'], g['nh'], n, ['first', 'second', 'third'][j], sec))
            if g['resp'] and g['resp'][0] != n: raise Skip('%s: responsory %d after lesson %d' % (sec, g['resp'][0], n))
            g['n'] = n
    def resp(r):
        r = re.sub(r'^R\.\s*%s\.?\s*' % RNUM, 'R. ', r[1])
        return r if r.startswith('R. ') else 'R. ' + r
    # I Nocturn: own lessons (with or without own responsories), or "Lectiones ... de Communi"
    for g in by['noct1']:
        n = g['n']; P['l%d' % n] = join_texts(g['parts'])
        if g['resp']: P['r%d' % n] = resp(g['resp'])
        lh = [h for k, h in g['heads'] if k == 'lhead' and h]
        if lh: P['l%dref' % n] = lh[0]
        if n == 1:
            hs = [h for k, h in g['heads'] if k == 'head' and re.match(r'^(De |Incipit|Ex )', h)]
            if hs: P['ev1'] = hs[-1]
    if by['noct1'] and 'ev1' not in P: raise Skip('I Nocturn: own lessons without the book they are read from')
    for g in by['noct2']:
        n = g['n']; P['l%d' % n] = join_texts(g['parts'])
        if g['resp']: P['r%d' % n] = resp(g['resp'])
    if not all(P.get('l%d' % n) for n in (4, 5, 6)): raise Skip('II-Nocturn lessons not all printed (Common lessons?)')
    if by['noct3']:
        g7 = by['noct3'][0]
        evt = P.pop('_ev7text', None)
        parts = g7['parts']
        if not evt and parts and re.match(r'^In illo t[eé]mpore', parts[0]): evt, parts = parts[0], parts[1:]
        if not evt or not re.search(r'Et r[eé]liqua\.$', evt): raise Skip('III Nocturn: the Gospel of the homily not found')
        heads = g7['heads']
        evh = [h for k, h in heads if 'Evangélii' in h or 'Evangelii' in h]
        cap = [re.sub(r'^.*?(Cap\.)', r'\1', h) for k, h in heads if k == 'lhead' and h.startswith('Cap')]
        hom = [h for k, h in heads if re.match(r'^(Homil[ií]a|Sermo|Ex )', h)]
        ref = [h.strip('() ') for k, h in heads if k == 'mid' and h.startswith('(')] or [h.strip('() ') for k, h in heads if h.startswith('(')]
        if not (evh and cap and hom and ref) or not parts: raise Skip('III Nocturn: heading of the Gospel or homily not all found')
        P['ev7'] = {'head': evh[0], 'cap': cap[0], 'text': evt, 'hom': hom[0], 'ref': ref[0]}
        P['l7'] = join_texts(parts)
        if g7['resp']: P['r7'] = resp(g7['resp'])
        for g in by['noct3'][1:]:
            P['l%d' % g['n']] = join_texts(g['parts'])
            if g['resp']: P['r%d' % g['n']] = resp(g['resp'])
    # ---- references to the Common
    refs = P.pop('_refs', [])
    named = None; noct3 = None; l13 = None
    for s, t in refs:
        m = re.match(r'^(Post Cineres,? )?Lectiones (.*?),? (?:ut in|de) Communi (.*?),? (?:pag|p)\.', t)
        if m and s == 'noct1':
            l13 = (bool(m.group(1)), m.group(2), m.group(3), t); continue
        m = re.match(r'^Homil[ií]a in Evangelium (.*?),? (?:ut in|de) Communi (.*?)[,.] ?(?:pag?\.\s*([\d*]+))?', t)
        if m and s == 'noct3':
            noct3 = (m.group(1), m.group(2), m.group(3), t); continue
        raise Skip('reference not understood: ' + t)
    return P, {'rubrics': rubrics, 'flags': flags, 'common_rubric': common_rubric, 'mems': mems, 'notes': notes, 'l13': l13,
               'noct3': noct3, 'groups': by}

# ------------------------------------------------------------------ an 'Aliud Evangelium' of a Common, from its labels
def common_gospel(base, incipit, C, LC):
    """the homily of a Common whose Gospel begins with incipit: a checked one, else one read from the Common's labels"""
    fam = [k for k in C if base in chain_of(k, C)] + [k for k in LC if base in chain_of(k, {**C, **LC})]
    for k in fam:
        cc = C.get(k) or LC.get(k)
        e = cc.get('mat', {}).get('ev')
        if e and incipit_in(incipit, e['text'].split(':', 2)[-1]) and all(cc['mat'].get('l%d' % n) for n in (7, 8, 9)):
            return k, (k in LC)
    f = COMMON_FILES.get(base)
    if not f: return None, False
    d = json.load(open(os.path.join(LAB, 'labels_1924_commune', f), encoding='utf-8'))
    B = [(b[0], clean(b[2])) for b in d['blocks']]
    for i, (lab, t) in enumerate(B):
        if lab == 'mat.l7' and re.match(r'^In illo t[eé]mpore', t) and incipit_in(incipit, t.split(':', 2)[-1]):
            # the Gospel: the headings before it; then the homily's heading(s); l7 r7 l8 r8 l9 r9 in this order, nothing else
            hb = [x for x in B[max(0, i - 3):i] if x[0] in ('heading', 'mat.ev')]
            head = [x[1] for x in hb if 'Evangélii' in x[1]]; cap = [re.sub(r'^.*?(Cap\.)', r'\1', x[1]) for x in hb if re.match(r'^Lectio vij Cap', x[1])]
            j = i + 1; hom = []; ref = []
            while j < len(B) and B[j][0] in ('heading', 'mat.homily_ref'):
                (ref if B[j][1].startswith('(') else hom).append(B[j][1]); j += 1
            seq = []; k = j
            want = ['mat.l7', 'mat.r7', 'heading', 'mat.l8', 'mat.r8', 'heading', 'mat.l9', 'mat.r9']
            while k < len(B) and len(seq) < 12:
                lab2, t2 = B[k]
                if seq and seq[-1][0] == lab2 and lab2.startswith('mat.l'): seq[-1] = (lab2, join_texts([seq[-1][1], t2]))
                else: seq.append((lab2, t2))
                k += 1
                if lab2 == 'mat.r9': break
            labs = [x[0] for x in seq]
            hds = [x[1] for x in seq if x[0] == 'heading']
            if labs != want or hds != ['Lectio viij', 'Lectio ix'] or not (head and cap and len(hom) == 1 and len(ref) == 1):
                return None, False
            if not re.search(r'Et r[eé]liqua\.$', t): return None, False
            sx = dict((x[0], x[1]) for x in seq if x[0] != 'heading')
            r = lambda s: re.sub(r'^R\.\s*%s\.?\s*' % RNUM, 'R. ', s)
            key = base + '_' + re.findall(r'\w+', plain(incipit))[0]
            LC[key] = {'pages': 'pdf pp. %d-%d — %s' % (d['pages'][0], d['pages'][1], MARK), 'inherit': base, 'machine': True,
                       'note': 'Aliud Evangelium (%s) of %s, from the labelled Common (%s).' % (incipit, f[:-5], MARK),
                       'mat': {'ev': {'page': 'pdf pp. %d-%d — %s' % (d['pages'][0], d['pages'][1], MARK), 'head': head[0], 'cap': cap[0],
                                      'text': t, 'hom': hom[0], 'ref': ref[0].strip('() ')},
                               'l7': sx['mat.l7'], 'r7': r(sx['mat.r7']), 'l8': sx['mat.l8'], 'r8': r(sx['mat.r8']),
                               'l9': sx['mat.l9'], 'r9': r(sx['mat.r9'])}}
            return key, True
    return None, False

# ------------------------------------------------------------------ the saint's name in its cases (as printed; regular forms)
def names_of(title, P):
    m = re.search(r'\b(?:S|B|BB|SS)\.\s+([A-Z][a-zæœ]+)', title)
    if not m: return None, None
    g = plain(m.group(1))
    txt = ' '.join([P.get('oratio', '')] + [P.get('l%d' % n, '') for n in range(1, 10)])
    words = re.findall(r'[^\W\d_]+', txt)
    def find(p): return next((w for w in words if plain(w) == p and w[0].isupper()), None)
    found = {}
    if g.endswith('i'):                     # Dominici, Francisci, Nicolai: -us
        st = g[:-1]
        nom = find(st + 'us'); gen = find(g)
        if not nom: return None, None
        a = nom[:-2]
        f = {'nom': nom, 'gen': gen or a + 'i', 'dat': find(st + 'o') or a + 'o', 'acc': find(st + 'um') or a + 'um',
             'voc': find(st + 'e') or (a + 'e' if not plain(a).endswith('i') else a)}
    elif g.endswith('ae'):                  # Franciscæ: -a
        st = g[:-2]
        nom = find(st + 'a')
        if not nom: return None, None
        a = nom[:-1]
        f = {'nom': nom, 'gen': find(g) or a + 'æ', 'dat': a + 'æ', 'acc': find(st + 'am') or a + 'am', 'voc': nom}
    else:
        return None, None
    formed = [k for k, v in f.items() if not any(w == v for w in words)]
    return f, formed

# ------------------------------------------------------------------ one feast
EXCEPT = r'(B\. Mari|Mariæ V|S\. Mariæ|B\. M\. V\.$|Apostol|Evangelist|Cathedra|Archangel|Angelorum|Joannis Baptist|Joseph|Domini\b|Crucis|Sanguinis|Corporis Christi)'

def feast_entry(e, path, C, LC, title):
    d = load_unit(path)
    if d.get('problems'): raise Skip('the labelling flagged problems: ' + '; '.join(d['problems'][:3]))
    if re.search(EXCEPT, title) and not re.search(r'Servorum B\. M\. V\.', title):
        raise Skip('§ XII.3 (p. [22]): a feast of the Lord, B. M. V., Angels, Apostles ... keeps the Psalms of the Common at Matins and Vespers; build54 gives the feria\'s')
    if re.search(r'\bDoct\.', title): raise Skip('the Common of a Doctor (p. 88*) is not on the site yet')
    if re.search(r'\bMart\.|\bMM\.', title): raise Skip('the Common of Martyrs is not on the site yet')
    labs = set(b[0] for b in d['blocks'])
    own_ants = sorted(l for l in labs if re.match(r'^(mat|laud|v1|v2)\.ant\d?$', l))
    if own_ants: raise Skip('§ XII.4 (p. [22]): own antiphons (%s) are kept with their Psalms; build54 has no place for them' % ', '.join(own_ants))
    for b in d['blocks']:
        if b[0] == 'rubric' and re.search(r'ut in Festo|fiant ut in|ut in Festis', b[2]) and 'Communi' not in b[2]:
            raise Skip('the Office is "as in" another feast: ' + clean(b[2]))
        if b[0] == 'other_feast': raise Skip('a block of another Office in the unit: ' + clean(b[2]))
    P, info = parse(d, C, title)
    # the Common: the rubric "Omnia ... de Communi X", the references, the title - they must agree
    seen = set()
    if info['common_rubric']: seen.add(common_named(info['common_rubric']))
    if info['noct3']: seen.add(common_named(info['noct3'][1]))
    if info['l13']: seen.add(common_named(info['l13'][2]))
    ct = common_of_title(title)
    seen.discard(None)
    if 'conf?' in seen:
        seen.discard('conf?')
        if ct in ('conf', 'conf_pont'): seen.add(ct)
        else: raise Skip('"de Communi unius Confessoris": Pontiff or not is not said and the title does not tell')
    bad = [s for s in seen if s.startswith('-')]
    if bad: raise Skip('the Common of %s is not on the site yet' % bad[0][1:])
    base = None
    hom_key = None
    if info['noct3']:
        nb = common_named(info['noct3'][1])
        if nb == 'conf?': nb = ct
        hom_key, new = common_gospel(nb, info['noct3'][0], C, LC)
        if not hom_key: raise Skip('the homily "%s" of the Common is not on the site and could not be read whole from the Common\'s labels' % info['noct3'][0])
    rubric_base = common_named(info['common_rubric']) if info['common_rubric'] else None
    if rubric_base == 'conf?': rubric_base = ct
    cands = [x for x in (rubric_base, common_named(info['noct3'][1]) if info['noct3'] else None) if x and x != 'conf?']
    if info['noct3'] and common_named(info['noct3'][1]) == 'conf?': cands.append(ct)
    cands = set(cands) or ({ct} if ct else set())
    if len(cands) != 1: raise Skip('the Common is not certain: %s (title: %s)' % (sorted(cands), ct))
    base = cands.pop()
    if ct and ct != base and not (ct == 'conf' and base == 'abb'): raise Skip('the Common named (%s) does not agree with the title (%s)' % (base, ct))
    if base not in C: raise Skip('Common %s not on the site' % base)
    if not info['noct3'] and not P.get('l7'): raise Skip('III Nocturn: neither own lessons nor a homily of the Common')
    out = {'title': title, 'rank': None, 'common': base, 'machine': True,
           'pages': 'pdf pp. %d-%d — %s' % (d['pages'][0], d['pages'][1], MARK), 'labels': os.path.relpath(path, LAB)}
    rk = re.search(r'\b(Totum Duplex|Duplex|Semiduplex|Simplex)\b', ' '.join(b[2] for b in d['blocks'][:6] if b[0] in ('rank', 'title', 'heading')))
    if not rk: raise Skip('rank not found')
    out['rank'] = rk.group(1)
    for k in ['oratio', 'ev1', 'l1ref', 'l1', 'r1', 'l2ref', 'l2', 'r2', 'l3ref', 'l3', 'r3', 'l4', 'r4', 'l5', 'r5', 'l6', 'r6', 'ev7', 'l7', 'r7', 'l8', 'r8', 'l9', 'r9']:
        if k in P: out[k] = P[k]
    if hom_key and hom_key != base: out['noct3'] = hom_key
    if info['noct3']: out['noct3_note'] = 'machine reading: ' + info['noct3'][3]
    if info['l13']:
        post, inc, cn, t = info['l13']
        cc = [C[k] for k in chain_of(base, C) if C[k].get('mat', {}).get('l1')]
        if not cc or not incipit_in(inc, cc[0]['mat']['l1']): raise Skip('I Nocturn: the Common\'s lessons "%s" are not on the site' % inc)
        out['l13_note'] = 'machine reading: ' + t
        if not post: out['l13_common'] = True       # "Post Cineres": only after Ash Wednesday - then the feria has no Scripture
                                                    # (§ XII.5) and build54 takes the Common's lessons already
    if 'hymn2' in info['flags']:
        h = P.get('_hymn', '')
        if not re.match(r'^Iste Conféssor Dómini sacrátus,? Sóbrius', h): raise Skip('hymn rubric not understood: ' + h)
        hy = C['conf_pont']['v1']['hymn']; note = C['conf_pont']['v1']['hymn_note']
        st = hy.split('//')
        if not (st[1].startswith('Qui pius') and st[2].startswith('Ob sacrum cujus') and 'Ob sacrum cujus, etc., ut supra' in note):
            raise Skip('the second form of Iste Confessor could not be made from the Common')
        l1 = st[0].split('/')[0]; l2 = st[1].split('/')[1:]
        out['v1'] = {'hymn': '/'.join([l1] + l2) + '//' + '//'.join(st[2:])}
        out['hymn_note'] = ('machine reading: "Ad Vesperas et ad Matutinum sic incipit Hymnus: %s" - the second form as printed in the '
                            'Common, p. 75*: "%s"' % (h, note.split(': ', 1)[-1]))
    elif '_hymn' in P: raise Skip('a hymn of its own: not taken')
    if 'lent_homily' in info['flags']: out['lent_note'] = 'machine reading: In Quadragesima Homilia Feriæ cum suis RR. (build54: § VIII.1)'
    if info['mems']: out['mem_note'] = 'machine reading: ' + ' / '.join(info['mems'])
    if info['notes']: out['label_notes'] = info['notes']
    nm, formed = names_of(title, P)
    if not nm: raise Skip("the saint's name forms were not found in the text")
    out['names'] = nm
    if formed: out['names_note'] = 'formed by the regular declension (not in the feast\'s text): ' + ', '.join('%s %s' % (k, nm[k]) for k in formed)
    return out, info

def label_file(key, title, date, K):
    """the labelled unit of this feast: by its day in the 1939 calendar and its heading"""
    md = None
    for mmdd, ents in K.items():
        for t, rank, k, note in ents:
            if k == key and t == title: md = mmdd
    if not md: return None, 'not a fixed day of the calendar (data/kalendar39.js)'
    mm, dd = md[:2], md[2:]
    if (mm == '12' and int(dd) >= 24) or (mm == '01' and int(dd) <= 13):
        return None, 'Christmas season: printed in the Proper of Time'
    tk = name_tokens(title)
    for f in (os.path.join(LAB, 'labels_breviarium_1924', '%s-%s.json' % (mm, dd)), os.path.join(LAB, 'labels_breviarium_1924', '%s-%s_2.json' % (mm, dd))):
        if not os.path.exists(f): continue
        ht = name_tokens(head_tokens(json.load(open(f, encoding='utf-8'))))
        if tk & ht: return f, None
    return None, 'no labelled unit of %s-%s whose heading names the feast' % (mm, dd)

def main():
    eng = engine([2026, 2027]); K = kal39(); F = fix_files()
    C = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'fix', 'commune_*.json'))):
        if os.path.basename(f) == 'commune_labels.json': continue
        C.update({k: v for k, v in json.load(open(f, encoding='utf-8')).items() if not k.startswith('_')})
    LC = {}
    diff = json.load(open(os.path.join(REPO, 'tools/office/diff54.json'), encoding='utf-8'))
    out = {}; rep = []; done = {}
    for date in sorted(diff):
        e = eng.get(date)
        if not e: rep.append((date, '?', 'not in the engine')); continue
        key, title = e.get('key'), e.get('title')
        if e.get('kind') != 'feast': rep.append((date, title, 'not a feast of the Proper of the Saints (%s)' % e.get('kind'))); continue
        if e['cls'] not in ('SD', 'D', 'TD', 'S'):
            rep.append((date, title, 'rank %s: not built by build54 (I/II class or three lessons, § XII.3 / § XII.7)' % e['rank'])); continue
        if e.get('season') in ('pasch', 'pasc'): rep.append((date, title, 'Paschaltide (§ XII.10, one Nocturn): build54 builds outside Paschaltide only')); continue
        if key in F:
            rep.append((date, title, ('machine24 entry kept (%s)' if F[key][1].get('machine') else 'checked entry kept (%s)') % F[key][0])); continue
        if key in done: rep.append((date, title, done[key])); continue
        path, why = label_file(key, title, date, K)
        if not path: done[key] = 'not done: ' + why; rep.append((date, title, done[key])); continue
        try:
            ent, info = feast_entry(e, path, C, LC, title)
        except Skip as x:
            done[key] = 'not done: %s [%s]' % (x, os.path.basename(path)); rep.append((date, title, done[key])); continue
        out[key] = ent; done[key] = 'taken from %s' % os.path.relpath(path, LAB); rep.append((date, title, done[key]))
    out['_about'] = ('Breviarium S.O.P. 1924: the laptop\'s labelling of the Proper of the Saints (%s/labels_breviarium_1924), taken by '
                     'tools/office/b24/labels24.py. Every piece: %s.' % (os.path.basename(LAB.rstrip('/')), MARK))
    json.dump(out, open(os.path.join(HERE, 'fix', 'sancti_labels.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if LC:
        LC['_about'] = 'Breviarium S.O.P. 1924, Commons: homilies named by a feast and not yet read by eye, from the laptop\'s labelling (labels_1924_commune). %s.' % MARK
        json.dump(LC, open(os.path.join(HERE, 'fix', 'commune_labels.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    elif os.path.exists(os.path.join(HERE, 'fix', 'commune_labels.json')):
        os.remove(os.path.join(HERE, 'fix', 'commune_labels.json'))
    for r in rep: print('%s  %-50s %s' % (r[0], (r[1] or '')[:50], r[2]))
    print(len([k for k in out if not k.startswith('_')]), 'feasts taken;', len([k for k in LC if not k.startswith('_')]), 'Common homilies')

if __name__ == '__main__':
    main()
