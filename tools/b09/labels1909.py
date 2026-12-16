"""The 1909 Breviary as labelled on Joseph's laptop (omr_label.py, Qwen3.6-35B-A3B; units split by the printed day heading)
-> tools/b09/labels1909.json, read by build.py.

usage: python3 tools/b09/labels1909.py [LABELS_DIR]      (default /home/claude/labels; the label files are not in the repo)

1. "plain": feasts whose printed pages give nothing of their own but what the eye files already hold (Oratio, lessons) and
   send the rest to the Common. Rubr. gen. § X (vol. 1 p. xlj): 'Antiphonæ, Hymni, Versiculi, Responsoria ... ex propriis
   festivitatum locis, ut in hoc Breviario notantur, vel si ibi non habentur, ex Communi Sanctorum assumi debent'. The old
   machine reading (propers1909.json) had filed other feasts' antiphons under these titles (e.g. Our Lady Help of Christians
   under Bl. Louis Grignon de Montfort, the Rosary under St Jerome), and build.py took them as a sign that the feast prints
   antiphons of its own, so its Common was withheld ('in præparatione'). An entry is written only when every check passes:
     a. the label unit's title names the feast of the site's calendar (calendar1909.txt);
     b. the saint's name is printed in the prayer or, where the prayer does not name him, in lesson iv;
     c. the unit's prayer is the prayer read by eye (fix/*.json);
     d. from the feast's title to its last lesson there is no signpost of a piece of its own (Aña., Ad Magnificat, Ad
        Benedictus, Invitatorium, Hymnus, Capitulum, R., V., AD I. VESPERAS ...), only Oratio, Lectio, Homilia/Lectiones
        '... de Communi ...' and Memoria lines;
     e. the lessons printed are exactly the lessons read by eye.
   The machine text itself is not used for these feasts: what goes live is the Common read by eye.
2. "commons": a Common not yet read by eye (the Dedication), from the labels of both volumes' printing of it (vol. 1 and
   vol. 2 each print the Commune): a piece is taken only when the two readings agree word for word (accents included) and
   its signpost on the page says what it is. These pieces are machine readings: the Office says so and cites the pages.
"""
import json, os, re, sys, glob, unicodedata, difflib
HERE = os.path.dirname(os.path.abspath(__file__))
LROOT = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/labels'
OUTF = os.path.join(HERE, 'labels1909.json')

def clean(t):
    """join words broken at a line end, drop markdown marks and line breaks; nothing else is changed"""
    t = t.replace('**', '').replace('__', '')
    t = re.sub(r'(?<=\w)-\s*\n\s*(?=\w)', '', t)
    t = re.sub(r'\s*\n\s*', ' ', t)
    t = re.sub(r'(?<=[a-zà-ÿæœ])-(?=[a-zà-ÿæœ])', '', t)        # a word broken at a line end whose line break the reader dropped ('eru-pérunt')
    return re.sub(r'\s{2,}', ' ', t).strip()
def join(ts):
    out = ''
    for t in ts:
        t = t.strip()
        if out.endswith('-') and t[:1].isalpha() and t[:1].islower(): out = out[:-1] + t
        elif out: out += ' ' + t
        else: out = t
    return out
def strip_acc(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return s.replace('æ', 'ae').replace('œ', 'oe').replace('Æ', 'Ae').replace('Œ', 'Oe')
def norm(s): return re.sub(r'[^a-z ]', '', re.sub(r'\s+', ' ', strip_acc(s).lower().replace('j', 'i').replace('v', 'u'))).strip()
def sim(a, b):
    A, B = norm(a).split(), norm(b).split()
    m = difflib.SequenceMatcher(None, A, B, autojunk=False)
    return sum(x.size for x in m.get_matching_blocks()) / max(1, len(A), len(B))
ROMAN = {'j': 1, 'ij': 2, 'iij': 3, 'iv': 4, 'v': 5, 'vj': 6, 'vij': 7, 'viij': 8, 'ix': 9}

# ---------------------------------------------------------------- inputs
CAL = {}
for l in open(os.path.join(HERE, 'calendar1909.txt'), encoding='utf-8'):
    if l.startswith('#') or '|' not in l: continue
    p = [x.strip() for x in l.rstrip('\n').split('|')]
    if len(p) >= 3: CAL.setdefault(p[1], []).append(p[0])
PFIX = json.load(open(os.path.join(HERE, 'propers_fix.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'propers_fix.json')) else {}
for f in sorted(glob.glob(os.path.join(HERE, 'fix', '*.json'))):
    try:
        for k, v in json.load(open(f, encoding='utf-8')).items():
            if k.startswith('_'): continue
            PFIX[k] = dict(PFIX[k], **v) if isinstance(PFIX.get(k), dict) and isinstance(v, dict) else v
    except Exception: pass
BREVRUB = json.load(open(os.path.join(os.path.dirname(os.path.dirname(HERE)), 'data', 'brevrub.json'), encoding='utf-8'))['1909']
def rub(sec, n=None):
    for s in BREVRUB['sections']:
        if s['id'] == sec:
            for p in s['paras']:
                if (p.get('n') or '') == (n or ''): return p
def ordo1913(md):
    f = os.path.join(LROOT, 'labels_ordo_1913', md + '.json')
    if not os.path.exists(f): return None
    j = json.load(open(f, encoding='utf-8'))
    return ' || '.join(clean(b[2]) for b in j['blocks'] if b[0] == 'day') or None

# ---------------------------------------------------------------- 1. plain feasts
# (site title, label volume, label unit = the printed day, and which printing): checked one by one, Dec 2026. Feasts of
# 04-29 .. 05-16 are left out on purpose: in Paschal time vol. 1 prints them in another form (one Nocturn) than the vol. 2
# form the eye files hold (a question for Joseph); S. Scholastica translated into Paschal time likewise.
PLAIN = [('B. Gregórii Papæ X Conf.', 1, '02-16'), ('S. Pauli a Cruce Conf.', 1, '04-28'), ('B. Marci Mutinénsis Conf. O.P.', 2, '07-03'),
         ('S. Antónii Maríæ Zaccaría Conf.', 2, '07-05'), ('S. Emýgdii Ep. et Mart.', 2, '08-14'), ('S. Joséphi Calasánctii Conf.', 2, '08-27'),
         ('S. Stéphani Hungáriæ Regis Conf.', 2, '09-02'), ('S. Rosæ a Vitérbio Virg.', 2, '09-07'), ('S. Nicolái a Tolentíno Conf.', 2, '09-10'),
         ('B. Ludovíci Maríæ Grignon de Montfort Conf. O.P.', 2, '05-23'), ('S. Hierónymi Presbyteri, Conf. et Eccl. Doct.', 2, '09-30'),
         ('B. Magdalénæ de Panatériis Virg. O.P.', 2, '10-14'), ('B. Petri de Rúffia Mart. O.P.', 2, '11-07'), ('S. Felícis de Valois Conf.', 2, '11-20'),
         ('B. Sebastiáni Maggi Conf. O.P.', 1, '12-16')]
# the saint's name as printed (stem), for check b
NAME = {'B. Gregórii Papæ X Conf.': 'gregor', 'S. Pauli a Cruce Conf.': 'paul', 'B. Marci Mutinénsis Conf. O.P.': 'marc',
        'S. Antónii Maríæ Zaccaría Conf.': 'antoni', 'S. Emýgdii Ep. et Mart.': 'emygdi', 'S. Joséphi Calasánctii Conf.': 'ioseph',
        'S. Stéphani Hungáriæ Regis Conf.': 'stephan', 'S. Rosæ a Vitérbio Virg.': 'ros', 'S. Nicolái a Tolentíno Conf.': 'nicola',
        'B. Ludovíci Maríæ Grignon de Montfort Conf. O.P.': 'ludouic', 'S. Hierónymi Presbyteri, Conf. et Eccl. Doct.': 'hieronym',
        'B. Magdalénæ de Panatériis Virg. O.P.': 'magdalen', 'B. Petri de Rúffia Mart. O.P.': 'petr', 'S. Felícis de Valois Conf.': 'felic',
        'B. Sebastiáni Maggi Conf. O.P.': 'sebastian'}
STOP = re.compile(r'^(?:DIE [IVXL]+\.|DOMINICA|IN FESTO|FERIA|EADEM DIE|PER OCTAVAM|IN OCTAVA|DIES OCTAVA|AD I\. VESPERAS|AD PRETIOSA)')
SIGN = re.compile(r'\bA[ñn]a\b|Ad Magnificat|Ad Benedictus|Invitatorium|\bHymnus\b|Capitulum|(?:^|\s)[RV]\.\s|\bAD (?:I\. |II\. )?VESPERAS|AD LAUDES|AD MATUTINUM|AD TERTIAM|AD SEXTAM|AD NONAM|AD PRIMAM')
OK_LABELS = re.compile(r'^(heading|title|rank|rubric|commemoration|(all|v1|laud)\.oratio|mat\.(l[1-9]|ev|homily_ref|lessons_ref))$')

def plain_entry(title, vol, md):
    f = os.path.join(LROOT, 'labels_breviarium_1909_v%d' % vol, md + '.json')
    j = json.load(open(f, encoding='utf-8')); B = j['blocks']; why = []
    X = PFIX.get(title) or {}
    # the span: from the first block to the next feast's heading (or the next printed Hour after the lessons)
    en = len(B)
    for i in range(2, len(B)):
        t = clean(B[i][2])
        if STOP.match(t) or B[i][0] in ('other_feast',) or (B[i][0] == 'title' and i > 3): en = i; break
    S = B[:en]; txt = [clean(b[2]) for b in S]
    # a. title
    head = norm(' '.join(t for b, t in zip(S[:4], txt[:4]) if b[0] in ('heading', 'title', 'rank')))
    if NAME[title] not in head.replace(' ', ''): why.append('a: title "%s" does not name the feast' % head[:80])
    if md not in CAL.get(title, []): why.append('a: %s is not the calendar date of the feast' % md)
    # b, c. prayer
    ora = join([t for b, t in zip(S, txt) if b[0].endswith('.oratio') or (b[0] == 'rank' and t.startswith('DEUS'))])
    ora = re.sub(r'^.*?Oratio\.?\s*', '', ora) if 'Oratio' in ora[:40] else ora
    l4 = join(([t for b, t in zip(S, txt) if b[0] == 'mat.l4'] or [t for b, t in zip(S, txt) if b[0] == 'mat.l2'])[:1])
    if NAME[title] not in norm(ora).replace(' ', '') and NAME[title] not in norm(l4[:60]).replace(' ', ''): why.append('b: the name is neither in the prayer nor at the head of the lessons')
    note = None
    if X.get('oratio') and sim(X['oratio'], ora) < 0.85:
        A, E_ = norm(re.sub(r'\s*Per\b.*$', '', ora)).split(), norm(re.sub(r'\s*Per\b.*$', '', X['oratio'])).split()     # the reader lost the prayer's first line: the rest must be the eye-read prayer's end (conclusion aside)
        m = difflib.SequenceMatcher(None, A, E_, autojunk=False); k = sum(x.size for x in m.get_matching_blocks())
        if len(A) >= 15 and k / len(A) >= 0.9 and ' '.join(E_).endswith(' '.join(A[-6:])): note = 'the label lost the first line of the prayer; the rest agrees with the prayer read by eye'
        else: why.append('c: the prayer differs from the eye-read prayer (%.2f)' % sim(X['oratio'], ora))
    if not X.get('oratio'): why.append('c: no prayer read by eye')
    # d. no signpost of a piece of its own
    for b, t in zip(S, txt):
        if b[0] == 'commemoration' or re.match(r'(?:T |¶ )?(?:In j\. Vesperis|In Laudibus|In utrisque)', t): continue
        if not OK_LABELS.match(b[0]): why.append('d: block labelled %s: %s' % (b[0], t[:60]))
        if SIGN.search(re.sub(r'^DIE [IVXL]+\.', '', t)): why.append('d: signpost in "%s"' % t[:70])
    # e. lessons
    printed = sorted({ROMAN[m] for t in txt for m in re.findall(r'L[eé]ctio (ix|viij|vij|vj|v|iv|iij|ij|j)\b', t)})
    eye = sorted(int(n) for n in (X.get('lessons') or {}) if str(n).isdigit())
    refs = [t for t in txt if re.search(r'de Communi|de Scriptura|Lectiones de', t)]
    if printed != eye:
        # 'Lectio j. Beátus vir. de Communi ...' names a lesson of the Common, not a lesson printed here
        own = [n for n in printed if not any(re.search(r'L[eé]ctio %s\.? [^.]*\. de Communi' % r, t) for r, k in ROMAN.items() if k == n for t in txt)]
        if own != eye: why.append('e: lessons printed %s, read by eye %s' % (printed, eye))
    if why: return None, why
    return {'unit': 'labels_breviarium_1909_v%d/%s.json' % (vol, md), 'unit_pages': 'vol. %d, pdf p. %d-%d' % (vol, j['pages'][0], j['pages'][1]),
            'pages': X.get('pages'), 'printed': ['Oratio'] + ['Lectio %s' % n for n in eye] + refs + [t for b, t in zip(S, txt) if b[0] == 'commemoration' and re.match(r'In ', t)],
            'own_lessons': eye, 'own_resp': [], 'rubric': 'Rubr. gen. § X (vol. 1 p. %s): %s' % (rub('X')['page'], rub('X')['la']),
            'ordo1913': ordo1913(md), **({'note': note} if note else {})}, []

# ---------------------------------------------------------------- 2. the Common of the Dedication (machine reading)
def dedication():
    U = {}
    for vol in (1, 2):
        j = json.load(open(os.path.join(LROOT, 'labels_1909_v%d_commune' % vol, 'in_anniversario_dedicationis_ecclesiae.json'), encoding='utf-8'))
        U[vol] = (j, [clean(b[2]) for b in j['blocks']])
    return U

# feasts that print pieces of their own, all of them read by eye, and send the rest to a Common ('Omnia (præter hic posita) ut in
# Anniversario Dedicationis Ecclesiæ, pag. 12*.'): every signpost in the span must be a piece the eye entry holds
WITH_OWN = [('Dedicátio Basílicæ SS. Salvatóris', 2, '11-12'), ('Dedicátio Basilicárum SS. Petri et Pauli Apostolórum', 2, '11-18')]
def own_entry(title, vol, md):
    f = os.path.join(LROOT, 'labels_breviarium_1909_v%d' % vol, md + '.json')
    j = json.load(open(f, encoding='utf-8')); B = j['blocks']; why = []
    X = PFIX.get(title) or {}
    en = len(B)
    for i in range(2, len(B)):
        t = clean(B[i][2])
        if re.match(r'^(?:DIE [IVXL]+\.|EADEM DIE|DOMINICA|IN FESTO|IN OCTAVA|DIES OCTAVA)', t) or B[i][0] == 'other_feast': en = i; break
    txt = [clean(b[2]) for b in B[:en]]
    if not any('DEDICAT' in t.upper() for t in txt[:3]): why.append('a: the title does not name a Dedication')
    if md not in CAL.get(title, []): why.append('a: %s is not the calendar date of the feast' % md)
    rb = ' '.join(X.get('rubrics') or []) if isinstance(X.get('rubrics'), list) else str(X.get('rubrics') or '')
    if 'ut in Anniversario Dedicationis Ecclesiæ, pag. 12*' not in rb: why.append('the eye entry does not record the rubric Omnia ... ut in Anniversario Dedicationis')
    resp = X.get('resp') if isinstance(X.get('resp'), dict) else json.loads(X['resp']) if isinstance(X.get('resp'), str) else {}
    eyeL = sorted(int(n) for n in (X.get('lessons') or {}) if str(n).isdigit()); eyeR = sorted(int(n) for n in resp)
    pl = sorted({ROMAN[m] for t in txt for m in re.findall(r'L[eé]ctio (ix|viij|vij|vj|v|iv|iij|ij|j)\b', t)})
    pr = sorted({ROMAN[m] for t in txt for m in re.findall(r'(?:^|\s)R[v]?\. (ix|viij|vij|vj|v|iv|iij|ij|j)\.', t)})
    if pl != eyeL: why.append('lessons printed %s, read by eye %s' % (pl, eyeL))
    if pr != eyeR: why.append('responsories printed %s, read by eye %s' % (pr, eyeR))
    for h, k in (('AD TERTIAM', 'tert'), ('AD SEXTAM', 'sext'), ('AD NONAM', 'non')):
        if any(t.startswith(h) for t in txt) and not X.get(k): why.append('%s printed, not read by eye' % h)
    hour = None
    for t in txt:
        m = re.match(r'AD (TERTIAM|SEXTAM|NONAM|LAUDES|MATUTINUM|I\. VESPERAS|II\. VESPERAS)', t)
        if m: hour = m.group(1)
        if re.search(r'Ad Magnificat|Ad Benedictus|Invitatorium|\bHymnus\b', t): why.append('signpost "%s"' % t[:50])
        if re.search(r'\bA[ñn]a\b', t) and hour not in ('TERTIAM', 'SEXTAM', 'NONAM'): why.append('antiphon outside the Little Hours "%s"' % t[:50])
    if why: return None, why
    return {'unit': 'labels_breviarium_1909_v%d/%s.json' % (vol, md), 'unit_pages': 'vol. %d, pdf p. %d-%d' % (vol, j['pages'][0], j['pages'][1]),
            'pages': X.get('pages'), 'printed': ['Oratio'] + ['Lectio %s' % n for n in eyeL] + ['R. %s' % n for n in eyeR] + ['Ad Tertiam, Sextam, Nonam'] + [rb[:200]],
            'own_lessons': eyeL, 'own_resp': eyeR, 'common': 'ded',
            'rubric': rb[:200] + ' | Rubr. gen. § X (vol. 1 p. %s): %s' % (rub('X')['page'], rub('X')['la']), 'ordo1913': ordo1913(md)}, []

# feasts whose pages print lessons of their own that the eye files do not hold, while the build showed the Common's lessons in their
# place (St Nicholas, lesson vj; St Francis Xavier, lessons vij-ix): every lesson the page prints is the feast's own (none of the
# Common's), and the machine reading of it goes in where it passes the build's word check, marked
LESSONS = [('S. Nicolái Ep. et Conf.', 1, '12-06'), ('S. Francísci Xavérii Conf.', 1, '12-03')]
RN = {1: 'j', 2: 'ij', 3: 'iij', 4: 'iv', 5: 'v', 6: 'vj', 7: 'vij', 8: 'viij', 9: 'ix'}
def lesson_entry(title, vol, md):
    f = os.path.join(LROOT, 'labels_breviarium_1909_v%d' % vol, md + '.json')
    j = json.load(open(f, encoding='utf-8')); B = j['blocks']; why = []
    X = PFIX.get(title) or {}
    head = norm(' '.join(clean(b[2]) for b in B[:3]))
    key = norm(re.sub(r'^(S|B)\. ', '', title)).split()[0][:6]
    if key not in head.replace(' ', ''): why.append('a: title "%s" does not name the feast' % head[:60])
    if md not in CAL.get(title, []): why.append('a: %s is not the calendar date of the feast' % md)
    en = len(B)
    for i in range(3, len(B)):
        if re.match(r'^(?:DIE [IVXL]+\.|AD LAUDES)', clean(B[i][2])): en = i; break
    S = B[:en]; full = join([clean(b[2]) for b in S])
    eye = {int(n) for n in (X.get('lessons') or {}) if str(n).isdigit()}
    printed = sorted({ROMAN[m] for m in re.findall(r'L[eé]ctio (ix|viij|vij|vj|v|iv|iij|ij|j)\b', full)})
    out = {'unit': 'labels_breviarium_1909_v%d/%s.json' % (vol, md), 'pages': 'Brev. S.O.P. 1909 vol. %d, pdf p. %d-%d' % (vol, j['pages'][0], j['pages'][1]),
           'own': printed, 'lessons': {}, 'lesson_heads': {}, 'refused': {}}
    END = r'(?= R\. (?:%s)\b| L[eé]ctio | IN I+\. NOCTURNO| AD LAUDES|$)'
    for n in printed:
        if n in eye: continue
        rn = RN[n]; nx = '|'.join(RN.values())
        if n == 7:
            m = re.search(r'(L[eé]ctio sancti Evang[ée]lii sec[úu]ndum \w+\.) L[eé]ctio vij\. (Cap\. \d+\.) (IN illo t[ée]mpore.+?Et r[ée]liqua\.) (Homil[íi]a sancti [^.]+\.(?: \([^)]*\))?) (.+?)' + END % nx, full)
            if not m: out['refused'][n] = 'lesson vij not found by its signposts'; continue
            out['lesson_heads']['7'] = m.group(1) + ' ' + m.group(2); out['gospel7'] = m.group(3); out['homily7'] = m.group(4); txt = m.group(5)
        else:
            m = re.search(r'((?:\([^)]*\) |De libro [^.]+\. |De Epístola [^.]+\. )?)L[eé]ctio %s\.? ((?:Cap\. \d+\. )?)(.+?)' % rn + END % nx, full)
            if not m: out['refused'][n] = 'not found by its signpost'; continue
            hd = (m.group(1) + m.group(2)).strip()
            if hd: out['lesson_heads'][str(n)] = hd
            txt = m.group(3)
        # the label of the block where the text begins must agree with the signpost
        lb = [b[0] for b in S if clean(b[2])[:30] and clean(b[2])[:30] in txt[:200]]
        if not lb or lb[0] != 'mat.l%d' % n: out['refused'][n] = 'label %s does not agree with the signpost Lectio %s' % (lb[:1], rn); continue
        out['lessons'][str(n)] = txt
    if why: return None, why
    return out, []

def main():
    out = {'_about': __doc__.strip().split('\n\n')[0] + ' Written by tools/b09/labels1909.py; do not edit by hand.', 'plain': {}, 'refused': {}}
    for title, vol, md in PLAIN:
        e, why = plain_entry(title, vol, md)
        if e: out['plain'][title] = e
        else: out['refused'][title] = why
    for title, vol, md in WITH_OWN:
        e, why = own_entry(title, vol, md)
        if e: out['plain'][title] = e
        else: out['refused'][title] = why
    out['lessons'] = {}
    for title, vol, md in LESSONS:
        e, why = lesson_entry(title, vol, md)
        if e: out['lessons'][title] = e
        else: out['refused'][title] = why
    try:
        import labels1909_ded as LDED
        eye = []
        def walk(x):
            if isinstance(x, str): eye.append(x)
            elif isinstance(x, list): [walk(y) for y in x]
            elif isinstance(x, dict): [walk(y) for k, y in x.items() if k not in ('note', 'pages', '_about')]
        for f in sorted(glob.glob(os.path.join(HERE, 'fix', '*.json'))):      # the 1909 Breviary only (not the 1890 Martyrology or Constitutions)
            if not re.match(r'(constitutions|mart)', os.path.basename(f)): walk(json.load(open(f, encoding='utf-8')))
        out['commons'] = LDED.build(dedication(), clean, join, rub, eye)
    except ImportError: pass
    json.dump(out, open(OUTF, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(out['plain']), 'plain feasts;', len(out['refused']), 'refused:', json.dumps(out['refused'], ensure_ascii=False, indent=1))
if __name__ == '__main__': main()
