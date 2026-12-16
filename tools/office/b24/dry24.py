#!/usr/bin/env python3
"""DRY RUN of the whole 1954 Office from the Breviarium S.O.P. 1924 (Joseph, 16 Dec 2026): for each date asked, the engine
(js/orank.js) names the Office; each variable piece of each Hour (a "slot": invitatory, hymn, antiphons, versicles, lessons,
responsories, chapters, short responsories, Benedictus / Magnificat antiphons, prayer) is looked for
   1. in tools/office/b24/fix/*.json (read by eye: checked),
   2. in the laptop's labels of the 1924 book (/home/claude/labels: machine reading, not yet checked),
and is otherwise MISSING. Divinum Officium / 1962 text is never a source: the site's current text is only a witness, compared
slot by slot (accents, æ/ae, j/i, punctuation and case normalised) -> tools/office/b24/xcheck.json.
Nothing is written to data/office: this only reports what a build would take, from where, and what it lacks.

Labels are not trusted blindly: Proper of Time and Saints pieces are taken by their label only when the printed text agrees
(an "Ad Benedictus" piece must begin "Ad Benedictus Ant." ...); Psalter units are read by their printed season headings and the
shape of each piece (Capitulum / Hymnus / V. / Ant.), because their part labels are often wrong (e.g. Advent chapter labelled
pasch.cap). Lessons must come three to a nocturn, in order.

python3 tools/office/b24/dry24.py DATE [DATE ...]   ->  tools/office/b24/dry/<DATE>.json, tools/office/b24/xcheck.json, a summary
"""
import json, os, re, sys, glob, datetime, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
import labels24 as L24
LAB = '/home/claude/labels'
COMMON = json.load(open(os.path.join(REPO, 'data/office/common.json'), encoding='utf-8'))
WD = ['feria_secunda', 'feria_tertia', 'feria_quarta', 'feria_quinta', 'feria_sexta', 'sabbato', 'dominica']
ROMN = ['', 'i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix', 'x', 'xi', 'xii', 'xiii', 'xiv', 'xv', 'xvi', 'xvii', 'xviii', 'xix', 'xx', 'xxi']

def norm(s):
    s = re.sub(r'<([ch])>(\w)</\1>', r'\2', s or '')          # the initial letter in its own tag
    s = re.sub(r'^[A-Z][\w.]* \d[\w, .-]* \| ', '', s)            # "Eccli. 45 | " (the chapter's reference)
    s = re.sub(r'^(R\.\s*(?:(?:viij|viii|vij|vii|iij|iii|ij|ii|iv|ix|vj|vi|v|j|i)\.\s*)?|Invitatorium\s+)', '', s)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()
    s = s.replace('æ', 'ae').replace('œ', 'oe').replace('ǽ', 'ae').replace('j', 'i').replace('v', 'u')
    s = re.sub(r'[^a-z0-9 ]', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()

# ------------------------------------------------------------------ the labelled units
def unit(d, name):
    p = os.path.join(LAB, d, name if name.endswith('.json') else name + '.json')
    if not os.path.exists(p): return None
    x = json.load(open(p, encoding='utf-8'))
    x['file'] = os.path.relpath(p, LAB)
    x['bl'] = [(b[0], L24.clean(b[2])) for b in x['blocks']]
    return x

def tempora_unit(key, date):
    """the Proper of Time unit for an engine temporal key (Adv3s, Quad6f, Pasc0t, Pent8 ...)"""
    d = datetime.date.fromisoformat(date); wd = d.weekday()
    m = re.match(r'^(Adv|Quad|Pasc|Pent|Epi)(\d+)([mtwhfs]?)$', key or '')
    T = 'labels_1924_tempora'
    fx = {'m': 'feria_secunda', 't': 'feria_tertia', 'w': 'feria_quarta', 'h': 'feria_quinta', 'f': 'feria_sexta', 's': 'sabbato'}
    special = {'Quad6': 'dominica_in_ramis_palmarum', 'Quad6f': 'feria_vi_in_parasceve', 'Quad5': 'dominica_in_passione',
               'Pasc0': 'sabbato_sancto__in_die_sancto_paschae_seu_dominica_resurrectionis_domini',
               'Pasc0t': 'feria_iii_infra_hebd_paschae__feria_tertia', 'Pent0': 'in_vigilia_pentecostes__dominica_pentecostes'}
    if key in special:
        cands = [f for f in glob.glob(os.path.join(LAB, T, special[key] + '*.json'))]
        return unit(T, os.path.basename(sorted(cands)[0])) if cands else None
    if not m: return None
    s, n, f = m.group(1), int(m.group(2)), m.group(3)
    if s == 'Adv':
        nm = ('dominica_%s_adventus' % ROMN[n]) if not f else ('infra_hebdom_%s_adventus__%s' % (ROMN[n], fx[f]))
    elif s == 'Quad':
        nm = ('infra_hebd_%s_quadragesimae__%s' % (ROMN[n], fx[f])) if f else None
    else:
        return None
    cands = sorted(glob.glob(os.path.join(LAB, T, nm + '*.json'))) if nm else []
    return unit(T, os.path.basename(cands[0])) if cands else None

# ------------------------------------------------------------------ Psalter sections, read by their printed headings
# a season heading names the start of its range before " AD ": "AB OCTAVA EPIPHANIÆ AD SEPTUAG. ET AB OCTAVA TRINITATIS AD ADVENTUM"
SEASON = [('annum', r'OCTAVA EPIPHAN|OCTAVA TRINITATIS|PER ANNUM'), ('pasch', r'PASCH|RESURRECTIONIS|IN ALBIS'),
          ('pass', r'IN PASSIONE'), ('quad', r'QUADRAG|CINERES'), ('sept', r'SEPTUAG'), ('adv', r'ADVENT')]

def psalter_sections(u):
    """[(season, kind, ref, text)] read by the printed text, not by the part labels"""
    out = []; season = 'gen'; expect = None; ref = ''
    bl = u['bl']
    k = next((i for i, (lab, t) in enumerate(bl) if t == 'AD VESPERAS'), None)
    if k is not None and any(re.search(r'I VESPERAS', t) for lab, t in bl[:k]) is False and k > 0: bl = bl[k:]   # Sunday unit: I Vespers first
    for lab, t in bl:
        up = t.upper()
        if t == up and len(t) > 6 or re.match(r'^(IN ADVENTU|A DOMINICA|DOMINICIS|AB OCTAVA|A FERIA|A SEPTUAG|TEMPORE|SABBAT)', t):
            head = re.split(r'\bAD\b', up)[0] if re.match(r'^(A|AB|DOMINICA|DOMINICIS)\b', up) else up
            for s, rx in SEASON:
                if re.search(rx, head): season = s; break
            expect = None; continue
        m = re.match(r'^Capitulum\s*(.*)$', t)
        if m and lab in ('heading', 'rubric') or (m and len(t) < 30):
            expect = 'cap'; ref = m.group(1); continue
        if re.match(r'^Hymnus$', t): expect = 'hymn'; continue
        if lab.endswith('psalm'): continue
        if re.match(r'^(Per Annum: )?Ant\.', t): out.append((season, 'ant', '', re.sub(r'^(Per Annum: )?Ant\.\s*', '', t))); expect = None; continue
        if re.match(r'^V\.? ', t) and ' R. ' in t: out.append((season, 'V', '', t)); expect = None; continue
        if re.match(r'^R\. ', t): out.append((season, 'resp', '', t)); continue
        if expect == 'cap':
            if out and out[-1][1] == 'cap' and out[-1][0] == season: out[-1] = (season, 'cap', ref, L24.join_texts([out[-1][3], t]))
            else: out.append((season, 'cap', ref, t))
            continue
        if expect == 'hymn':
            if out and out[-1][1] == 'hymn' and out[-1][0] == season: out[-1] = (season, 'hymn', '', out[-1][3] + ' / ' + t)
            else: out.append((season, 'hymn', '', t))
    return out

def ps_pick(secs, season, kind):
    r = [x for x in secs if x[1] == kind and x[0] == season]
    return r

# ------------------------------------------------------------------ the site's current slots (a witness only)
def site_slots(date):
    p = os.path.join(REPO, 'data/office', date[:4], date[5:] + '.json')
    if not os.path.exists(p): return {}
    d = json.load(open(p, encoding='utf-8'))
    T = lambda i: d['b'].get(i) or COMMON.get(i, '')
    S = {}
    for h, rows in d['h'].items():
        na = 0; nv = 0
        for la, en in rows:
            t = T(la)
            if h == 'Matutinum' and t.startswith('<h>Invitatorium'):
                m = re.search(r'<r>Ant\.</r> (.*)', t); S['Matutinum.inv'] = (m.group(1) if m else '', la, en)
            for m in re.finditer(r'(?m)^<r>Ant\.</r> (.*)\n<r>(Psalmus|Canticum)', t):
                na += 1; S['%s.ant%d' % (h, na)] = (m.group(1), la, en)
            m = re.search(r'<h>Lectio (\d)</h>\n(.*?)\n<r>℣\.</r> Tu autem', t, re.S)
            if m:
                body = re.sub(r'^(?:.*\n)*?(?=<c>)', '', m.group(2)) if '<c>' in m.group(2) else m.group(2)
                S['Matutinum.l%s' % m.group(1)] = (body, la, en)
                r = re.search(r'Deo grátias\.\n\n(<r>℟\.</r> .*?)(?:\n\n|$)', t, re.S)
                if r: S['Matutinum.r%s' % m.group(1)] = (r.group(1), la, en)
            if re.match(r'^<r>℣\.</r> [^\n]*\n<r>℟\.</r> [^\n]*$', t) and h == 'Matutinum':
                nv += 1; S['Matutinum.V%d' % nv] = (t, la, en)
            if t.startswith('<h>Capitulum'):
                m = re.search(r'^<h>Capitulum[^\n]*\n(?:<r>[^\n]*</r>\n)?(.*?)\n<r>℟\.</r> Deo grátias', t, re.S)
                if m: S['%s.cap' % h] = (m.group(1), la, en)
                m = re.search(r'<r>Hymnus</r>\n(.*?)\n\n<r>℣\.</r>', t, re.S)
                if m: S['%s.hymn' % h] = (m.group(1), la, en)
                m = re.search(r'<r>℟\.br\.</r> (.*?)\n', t)
                if m: S['%s.rbr' % h] = (m.group(1), la, en)
            if t.startswith('<h>Hymnus'): S['%s.hymn' % h] = (t, la, en)
            if t.startswith('<h>Canticum: Benedictus'): S['Laudes.ben'] = (re.search(r'<r>Ant\.</r> (.*)', t).group(1), la, en)
            if t.startswith('<h>Canticum: Magnificat'): S['Vespera.magn'] = (re.search(r'<r>Ant\.</r> (.*)', t).group(1), la, en)
            if t.startswith('<h>Oratio'):
                m = re.search(r'Orémus\.\n(.*?)\n<h>', t, re.S)
                if m: S['%s.oratio' % h] = (m.group(1), la, en)
    return S

# ------------------------------------------------------------------ the Office of a date
class Slots:
    def __init__(s): s.S = {}; s.q = []; s.notes = []
    def put(s, slot, text, src, page='', file='', why=''):
        if slot in s.S and s.S[slot]['src'] != 'missing': return
        s.S[slot] = {'text': text, 'src': src, 'page': page, 'file': file, 'why': why}
    def miss(s, slot, why): s.put(slot, '', 'missing', why=why)

def fix_feast(key):
    import build54 as B
    if key not in B.FIX or 'common' not in B.FIX.get(key, {}): return None
    return B.Feast(key, {})

def feast_slots(S, F, e, date):
    """a 9-lesson Semiduplex / Duplex / Totum Duplex (communis) feast: § XII.6 pp. [22]-[23]"""
    import build54 as B
    src = lambda c: 'fix' if c and 'machine reading' not in c else 'labels'
    def g(part, k, slot):
        v, c = F.get(part, k)
        if isinstance(v, str) and v in ('v1', 'laud'): v, c = F.get(v, k)
        if v is None: S.miss(slot, '%s.%s neither in the Proper nor in the Common' % (part, k)); return
        S.put(slot, v if isinstance(v, str) else ' | '.join(v) if isinstance(v[0], str) else str(v), src(c), c or '')
    g('mat', 'inv', 'Matutinum.inv'); g('v1', 'hymn', 'Matutinum.hymn')
    for n in range(1, 10):
        P = F.P
        if P.get('l%d' % n): S.put('Matutinum.l%d' % n, P['l%d' % n], src(P['pages']), P['pages'])
        if P.get('r%d' % n): S.put('Matutinum.r%d' % n, P['r%d' % n], src(P['pages']), P['pages'])
    for part, h in (('laud', 'Laudes'), ('v2', 'Vespera')):
        g(part, 'cap', h + '.cap'); g(part, 'hymn', h + '.hymn')
    g('laud', 'ben', 'Laudes.ben'); g('v2', 'magn', 'Vespera.magn')
    for part, h in (('tert', 'Tertia'), ('sext', 'Sexta'), ('non', 'Nona')):
        g(part, 'rbr', h + '.rbr')
    o = F.P.get('oratio') or F.get('oratio', 'la')[0]
    for h in ('Laudes', 'Vespera', 'Tertia'): S.put(h + '.oratio', B.names(o, F.nm), src(F.P['pages']), F.P['pages'])

def temporal_slots(S, u, date, e):
    if not u: S.q.append('no labelled unit of the Proper of Time found for %s' % e['key']); return
    labs = {}
    for lab, t in u['bl']: labs.setdefault(lab, []).append(t)
    pg = 'pdf pp. %d-%d — machine reading' % tuple(u['pages'])
    def take(lab, slot, rx=None, strip=None):
        v = labs.get(lab)
        if not v: return False
        t = L24.join_texts(v) if lab.split('.')[1].startswith(('l', 'oratio')) is False else v[0]
        t = v[0] if lab in ('laud.ben', 'v2.magn', 'v1.magn', 'mat.inv') else t
        if rx and not re.match(rx, t): S.q.append('%s: label %s does not begin as expected: %s' % (date, lab, t[:60])); return False
        if strip: t = re.sub(strip, '', t)
        S.put(slot, t, 'labels', pg, u['file']); return True
    take('laud.ben', 'Laudes.ben', r'^Ad Benedictus', r'^Ad Benedictus\s*(Ant\.)?\s*')
    take('v2.magn', 'Vespera.magn', r'^Ad Magnificat', r'^Ad Magnificat\s*(Ant\.)?\s*')
    take('mat.inv', 'Matutinum.inv')
    # the day's own Lauds antiphons (Sundays of Advent, Lent ...): before the Psalter's
    la = [t for lab, t in u['bl'] if re.match(r'^laud\.ant[1-5]?$', lab)]
    if len(la) == 5:
        for i, t in enumerate(la): S.put('Laudes.ant%d' % (i + 1), re.sub(r'^(Ad Laudes\s*)?(Ant\.\s*)?', '', t), 'labels', pg, u['file'])
    elif la: S.q.append('%s: %d own Lauds antiphons labelled, not 5 - not taken' % (u['file'], len(la)))
    ors = labs.get('all.oratio', []) + labs.get('laud.oratio', [])
    if ors: S.put('Laudes.oratio', ors[0], 'labels', pg, u['file'])
    # lessons: own lessons of the day, three to a nocturn, in order
    n9 = e.get('lessons', 3)
    les = {}
    for lab, t in u['bl']:
        m = re.match(r'^mat\.l([1-9])$', lab)
        if m: les.setdefault(int(m.group(1)), []).append(t)
    for n in sorted(les): S.put('Matutinum.l%d' % n, L24.join_texts(les[n]), 'labels', pg, u['file'])
    for n in range(1, 10):
        if labs.get('mat.r%d' % n): S.put('Matutinum.r%d' % n, labs['mat.r%d' % n][0], 'labels', pg, u['file'])
    want = range(1, 10) if n9 == 9 else range(1, 4)
    for n in want:
        if 'Matutinum.l%d' % n not in S.S: S.miss('Matutinum.l%d' % n, 'lesson %d not in %s' % (n, u['file']))
        if 'Matutinum.r%d' % n not in S.S:
            S.miss('Matutinum.r%d' % n, 'responsory %d not printed on this day: the Sunday\'s historia by the order of the ferias '
                   '(§ IX, pp. [20]-[21]) - not yet resolved' % n)

def psalter_slots(S, date, e, hours_seasonal=True):
    """antiphons of the weekday; Lauds and Vespers chapter, hymn, V. of the season (Advent ferias: § rubric pdf 292-293,
    'de Tempore Adventus, ut in Psalterio, pag. 69 / pag. 87' = Monday's Lauds / Vespers)"""
    d = datetime.date.fromisoformat(date); wd = WD[d.weekday()]
    season = {'adv': 'adv', 'quad': 'quad', 'pass': 'pass', 'pasch': 'pasch', 'sept': 'sept'}.get(e.get('season'), 'annum')
    for hour, nm in (('Laudes', 'ad_laudes'), ('Vespera', 'ad_vesperas')):
        u = unit('labels_1924_psalter', '%s_%s' % (wd, nm)) or unit('labels_1924_psalter', '%s_%s_i' % (wd, nm))
        if wd == 'dominica' and hour == 'Laudes':      # Sunday Lauds runs over three labelled units (I, II, and the chapters)
            parts = [unit('labels_1924_psalter', 'dominica_ad_laudes_%s' % x) for x in ('i', 'ii')] + [u]
            u = dict(u); u['bl'] = [b for x in parts if x for b in x['bl']]
        if not u: S.q.append('Psalter unit %s_%s not labelled' % (wd, nm)); continue
        secs = psalter_sections(u)
        ants = [x for x in secs if x[1] == 'ant' and x[0] == 'gen']
        for i, a in enumerate(ants[:5]): S.put('%s.ant%d' % (hour, i + 1), a[3], 'labels', 'pdf pp. %d-%d — machine reading' % tuple(u['pages']), u['file'])
        if hours_seasonal:
            src = u
            if wd != 'dominica' and not (wd == 'sabbato' and hour == 'Vespera'):
                # the ferial chapter, hymn and V. of each season are printed once, at Monday's Lauds and Vespers (Advent:
                # 'de Tempore Adventus, ut in Psalterio, pag. 69 / pag. 87', rubric pdf 292-293)
                src = unit('labels_1924_psalter', 'feria_secunda_%s' % nm)
            ss = psalter_sections(src) if src else []
            for kind in ('cap', 'hymn', 'V'):
                r = ps_pick(ss, season, kind)
                if r: S.put('%s.%s' % (hour, kind), r[0][3], 'labels', 'pdf pp. %d-%d — machine reading' % tuple(src['pages']), src['file'])
                else: S.miss('%s.%s' % (hour, kind), 'no %s for season %s in %s' % (kind, season, src and src['file']))

def build(date, eng):
    e = eng[date]; S = Slots()
    S.nm = {}
    S.office = '%s ~ %s (%s, %s)' % (e['title'] or e['rank'], e['rank'], e['kind'], e['key'])
    k = e['kind']
    if k in ('feast',) and e['cls'] in ('SD', 'D', 'TD', 'S'):
        F = fix_feast(e['key'])
        if F:
            S.notes.append('feast from fix/ (%s): Proper %s, Common chain %s' % (e['key'], F.P.get('pages'), [c.get('pages') for c in F.chain]))
            feast_slots(S, F, e, date); S.nm = F.nm
            if e.get('season') in ('pasch',): S.q.append('Paschaltide feast: one Nocturn (§ XII.10) - the Common of Paschaltide not on the site')
        else:
            S.q.append('feast %s: no entry in fix/ or labels24 yet (see labels24.py report)' % e['key'])
        psalter_slots(S, date, e, hours_seasonal=False)
        if e['season'] in ('adv', 'quad', 'pass') or any(m.get('kind') == 'feria' for m in e['laudes']['memoriae']):
            S.notes.append('feria commemorated at Lauds/Vespers: its antiphon and prayer from the Proper of Time unit')
            tu = tempora_unit(next((m['key'] for m in e['laudes']['memoriae'] if m.get('kind') == 'feria'), None), date)
            if tu: S.notes.append('commemoration source: ' + tu['file'])
            else: S.q.append('the feria commemorated has no labelled unit found')
    elif k == 'temporal' and e['cls'] in ('SUN', 'SUN1', 'SUN2', 'FER', 'FERM'):
        u = tempora_unit(e['key'], date)
        temporal_slots(S, u, date, e)
        psalter_slots(S, date, e)
        if e['cls'] == 'FERM' and e.get('lessons') == 3:
            S.notes.append('major feria: one nocturn of 9 psalms, 3 lessons (§ XII.7 cauto / § III)')
    else:
        S.q.append('%s (%s): a proper Office (octave day, Christmas, Epiphany, Holy Week, Easter, Pentecost, B. M. V. on Saturday, '
                   'All Souls) - its builder is not written yet; units found are listed' % (e['title'] or e['rank'], k))
        u = tempora_unit(e['key'], date)
        if u:
            temporal_slots(S, u, date, e); S.notes.append('Proper of Time unit: %s (%d blocks, problems: %s)' % (u['file'], len(u['bl']), u.get('problems')))
        if k == 'bvmSat':
            c = unit('labels_1924_commune', 'officium_b_mariae_v_in_sabbato')
            S.notes.append('B. M. V. in Sabbato: %s pdf %s, labelling problems: %s' % (c['file'], c['pages'], c.get('problems')[:3]))
        if e['key'] == 'S1102':
            c = unit('labels_1924_commune', 'officium_defunctorum')
            S.notes.append('All Souls: Officium defunctorum %s pdf %s; Saints unit 11-02 (%s)' % (c['file'], c['pages'],
                           'present' if os.path.exists(os.path.join(LAB, 'labels_breviarium_1924/11-02.json')) else 'absent'))
        if k == 'octday':
            S.notes.append('Octave day (rubric 3): antiphons and psalms (and I-Nocturn lessons) of the weekday, the rest of the feast; '
                           'Advent commemorated - the feast is %s' % e.get('octaveOf'))
    return e, S

# ------------------------------------------------------------------ main
def main():
    dates = sys.argv[1:]
    import subprocess
    eng = {}
    for y in sorted(set(d[:4] for d in dates)):
        for x in json.loads(subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), y], capture_output=True, text=True, check=True, cwd=REPO).stdout):
            eng[x['date']] = x
    os.makedirs(os.path.join(HERE, 'dry'), exist_ok=True)
    XC = []; summ = []
    for date in dates:
        e, S = build(date, eng)
        cur = site_slots(date)
        xc = []
        import build54 as B
        if e['vesperae']['of'] != 'cur':
            for k in [k for k in S.S if k.startswith('Vespera.')]: del S.S[k]
            S.notes.append('Vespers are of the following day (engine: %s): not part of this day\'s dry run' % e['vesperae'].get('cite'))
        for slot, v in sorted(S.S.items()):
            if v['src'] == 'missing' or slot not in cur: continue
            v['text'] = B.names(v['text'], S.nm)
            a, b = norm(v['text']), norm(cur[slot][0])
            if slot.endswith('.rbr'): a = a[:len(b)]           # the site keeps the first line of a short responsory
            if a and b and a != b:
                xc.append({'date': date, 'hour': slot.split('.')[0], 'slot': slot.split('.')[1], '1924': v['text'], 'current': cur[slot][0],
                           'page': v['page'], 'label_file': v['file'], 'src': v['src']})
        en_keep = sum(1 for slot, v in S.S.items() if v['src'] != 'missing' and slot in cur and norm(v['text'])[:len(norm(cur[slot][0]))] == norm(cur[slot][0]))
        XC += xc
        c = {'fix': 0, 'labels': 0, 'missing': 0}
        for v in S.S.values(): c[v['src']] = c.get(v['src'], 0) + 1
        json.dump({'date': date, 'office': S.office, 'slots': S.S, 'notes': S.notes, 'questions': S.q, 'xcheck': len(xc)},
                  open(os.path.join(HERE, 'dry', date + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        summ.append((date, S.office, c, len(xc), en_keep, [k for k, v in sorted(S.S.items()) if v['src'] == 'missing'], S.q, S.notes))
    json.dump(XC, open(os.path.join(HERE, 'xcheck.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for d, o, c, n, ek, miss, q, notes in summ:
        print('== %s %s\n   slots: fix %d, labels %d, missing %d; xcheck %d; English kept (Latin identical) %d' % (d, o, c['fix'], c['labels'], c['missing'], n, ek))
        if miss: print('   missing:', ', '.join(miss))
        for x in notes: print('   note:', x)
        for x in q: print('   Q:', x)

if __name__ == '__main__':
    main()
