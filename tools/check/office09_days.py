"""Day-by-day check of the 1909 Office against the Ordo O.P. 1913 (and 1916), for the rubric audit (tools/check/office_rubric_audit_1909.md).

    python3 tools/check/office09_days.py [--no-build FACTS.json] [--out tools/check/out/office09_days.json]

1. Runs tools/b09/build.py in-process into a scratch folder (the repo's data/office1909 is not touched), recording for every day
   which function built its Vespers (I or II Vespers, of which Office, 'a capitulo' or not), and reads from the built day:
   title, rank, number of lessons and Nocturns, Te Deum, Quicumque, Preces (Lauds, Prime, Vespers, Compline), the
   commemorations at Lauds and Vespers.
2. Pairs each date with the Ordo 1913 entry for the same liturgical day (labels in /home/claude/labels/labels_ordo_1913: the same
   month-day for the Sanctorale; the same place in the Proper of Time for Sundays and ferias: Easter 1913 = 23 March,
   Advent 1913 = 30 November) and compares Office, rank, Lauds and Vespers commemorations and the form of Vespers.
   The rules the Ordo does not print every day (Te Deum, Preces, Quicumque, lessons) are checked against the Rubricae generales.
3. Writes one record per date and a summary of the disagreements by type."""
import argparse, collections, datetime, glob, json, os, re, sys, tempfile, unicodedata

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LAB = '/home/claude/labels'
HOURS = ['Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Completorium']


def build_facts():
    sys.path.insert(0, os.path.join(REPO, 'tools', 'b09')); sys.argv = ['build.py']
    import build as B
    B.OUT = tempfile.mkdtemp(prefix='o09_')
    REC = {}

    def reg(o, info):
        if isinstance(o, list): REC[id(o)] = (info, o)
        return o

    def wrap(name, fn):
        orig = getattr(B, name)
        def w(*a, **k):
            r = orig(*a, **k); fn(r, a, k); return r
        setattr(B, name, w)
    wrap('fvesp9', lambda r, a, k: reg(r, {'fn': 'feast', 'of': a[3].get('_title'), 'which': a[4],
                                           'split': (k.get('split') or {}).get('_title') if k.get('split') else None}))
    wrap('vespers', lambda r, a, k: reg(r, {'fn': 'psalter', 'of': str(a[0])}))
    wrap('votv1_9', lambda r, a, k: reg(r, {'fn': 'votive_v1', 'of': a[3]}) if r else None)
    wrap('vespers_compl9', lambda r, a, k: reg(r[0], {'fn': 'proper_eve', 'of': a[2]}) if r and r[0] else None)
    wrap('satbvm9', lambda r, a, k: reg((r or {}).get('Vespera'), {'fn': 'sat_bvm'}))
    wrap('votive9', lambda r, a, k: reg((r or {}).get('Vespera'), {'fn': 'votive', 'of': a[3]}))
    wrap('proper9', lambda r, a, k: reg((r or {}).get('Vespera'), {'fn': 'proper_day'}))
    wrap('prunemem9', lambda r, a, k: reg(r, REC[id(a[0])][0]) if id(a[0]) in REC else None)
    DAYS = {}
    jd = json.dump

    def dump(obj, fp, *a, **k):
        if isinstance(obj, dict) and 'h' in obj and 't' in obj:
            m = re.search(r'(\d{4})/(\d\d)-(\d\d)\.json$', fp.name)
            if m:
                d = datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
                v = obj['h'].get('Vespera')
                DAYS[d.isoformat()] = {'t': obj['t'][0], 'h': {h: [r[0] for r in obj['h'].get(h, [])] for h in HOURS},
                                       'vrec': (REC.get(id(v)) or (None,))[0], 'vpair': B._VP9.get(d), 'solemn_oct': bool(B.in_solemn_oct9(d))}
        return jd(obj, fp, *a, **k)
    json.dump = dump
    B.main()
    json.dump = jd
    C = B.COMMON
    out = {}
    for ds, x in DAYS.items():
        out[ds] = facts(x, C)
    return out


def txt(C, ids): return [C.get(i, '') for i in ids]


def comms_of(blocks):
    r = []
    for t in blocks:
        m = re.match(r'<h>Commemoratio</h>\n<n>([^<]*)</n>', t)
        if m: r.append(m.group(1).strip()); continue
        m = re.match(r'<h>(Memoria de [^<]*|Oratio de Sancto)</h>', t)
        if m: r.append(m.group(1))
    return r


def facts(x, C):
    H = {h: txt(C, x['h'][h]) for h in HOURS}
    t, _, rk = x['t'].partition(' ~ ')
    mat = '\n'.join(H['Matutinum'])
    f = {'title': t.strip(), 'rank': rk.strip(),
         'lessons': len(set(re.findall(r'<h>Lectio ([ivx]+)</h>', mat))),
         'nocturns': len(re.findall(r'<h>In (?:I|II|III) Nocturno</h>', mat)) or (1 if '<h>In Nocturno</h>' in mat else 0),
         'te_deum': '<h>Te Deum</h>' in mat,
         'quicumque': 'Symbolum S. Athanasii' in '\n'.join(H['Prima']),
         'preces': {h: bool(re.search(r'<h>Preces</h>|Preces feriales', '\n'.join(H[h]))) for h in ('Laudes', 'Prima', 'Tertia', 'Vespera', 'Completorium')},
         'lauds_comms': comms_of(H['Laudes']), 'vesp_comms': comms_of(H['Vespera']),
         'vesp': x['vrec'], 'vpair': x['vpair'],
         'vesp_note': [re.sub(r'<[^>]+>', '', s)[:90] for s in H['Vespera'] if re.search(r'A capítulo de', s)],
         'placeholder': sum('in præparatione' in s for h in HOURS for s in H[h]), 'solemn_oct': x.get('solemn_oct')}
    if not f['vesp'] and f['vesp_note']: f['vesp'] = {'fn': 'split_note', 'of': f['vesp_note'][0]}
    return f


# ---------------------------------------------------------------- the Ordo
def strip_acc(s):
    s = unicodedata.normalize('NFD', s); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return s.replace('æ', 'ae').replace('œ', 'oe').replace('Æ', 'Ae').replace('ǽ', 'ae').lower()


def ordo(year):
    R = {}
    for f in glob.glob(os.path.join(LAB, 'labels_ordo_%d' % year, '[0-9]*.json')):
        d = json.load(open(f)); R[os.path.basename(f)[:5]] = ' || '.join(b[2].replace('\n', ' ') for b in d['blocks'])
    return R


LOCAL = re.compile(r'\b(CRAC|Crac|CRACOV|Cracov|GR[ÓO]D|Gr[óo]d|LEOPOL|Leopol|PODKAM|Podkam|In Dioec|Lwów)')


def parse_ordo(s):
    """title, rank, Lauds memoriae, Vespers form and memoriae of one Ordo entry (the general part: local calendars cut off)"""
    s = re.sub(r'\*', '', s)
    if 'UBIQUE' in s:
        head = s.split('||')[0]; s = head.split('UBIQUE')[0] + ' — ' + s.split('UBIQUE', 1)[1].lstrip(':* ')
        s2 = s
    else:
        m = LOCAL.search(s); s2 = s[:m.start()] if m and m.start() > 25 else s
    s2 = s2.split('||')[0]
    m = re.match(r'\s*\d+\.\s*[†\s]*(?:\(?\d+\.\)?\s*)?(Fer\.?\s*\d\.?|Sabb\.?|DOM\.?|Dom\.?|Fer)\s*(.*)$', s2)
    wd, rest = (m.group(1), m.group(2)) if m else ('', s2)
    parts = [p.strip() for p in re.split(r'\s+—\s*|\s*—\s+|—', rest)]
    title = parts[0] if parts else ''
    rank = ''
    for p in parts[1:4]:
        q = p.replace(' ', '')
        if re.match(r'^(A\.|R\.|V\.)?T\.?D\.?', q) or 'TD' in q[:4]: rank = 'TD'; break
        if re.match(r'^(A\.|R\.)?D\.?(A\.|R\.)?$', q) or re.match(r'^D\.(\(|A|R|$)', q): rank = 'D'; break
        if re.match(r'^(Simplex|Simpl|S\.)$', q): rank = 'S'; break
        if q.startswith('Solem'): rank = 'Solemnis'; break
        if re.search(r'3\.?Lect|III\.?L', q): rank = '3L'; break
        if re.match(r'^(DEEA|Deea|DEEA\.|Deea\.)', q): rank = 'de ea'; break
    if re.search(r'\(3\.? ?Lect', rest): rank = rank or '3L'
    if re.search(r'DE\.? ?EA|De ea', rest[:80]) and not rank: rank = 'de ea'
    VSTART = r'(?:In V\.\s*m\.|V\.\s*(?:\(psalm\. fer\.\)\s*)?(?:a\s*(?:[A-Z]\.\s*)?cap|ab\s*Ana|(?:[A-Z]\.\s*)?de\s*(?:[A-Z]\.\s*)?seq|seq|praes|fer\b))'
    laud = re.search(r'In\s+(?:[A-Z]\.?\s*){0,3}L\.?\s*(?:[A-Z]\.?\s*){0,2}m\.\s*(.*?)(?=\s+—|\s*' + VSTART + r'|\s+In Prim|\s+In Pret|\s+In Missa|$)', rest)
    lm = laud.group(1).strip(' .') if laud else ''
    vf, vm = None, ''
    v = re.search(r'(' + VSTART + r'\w*\.?(?:\s*(?:[A-Z]\.\s*)?(?:de\s*)?seq\w*\.?)?)(.*?)(?=\s+—|\s+In Comp|\s*\|\||$)', rest)
    if v:
        k = v.group(1)
        vf = 'v2' if k.startswith('In V') else ('split' if ('cap' in k or 'Ana' in k) else ('v2' if 'praes' in k else ('fer' if re.search(r'fer\b', k) and 'seq' not in k else 'v1')))
        vm = v.group(2).strip(' .')
        if k.startswith('In V'): vm = 'sequ. ' + vm
    return {'wd': wd, 'title': title, 'rank': rank, 'laud_m': lm, 'v_form': vf, 'v_m': vm, 'q': bool(re.search(r'—\s*Q\.\s*—|\bQ\.\s*—', rest)),
            'preces': bool(re.search(r'Preces|preces', rest)), 'te_deum': 'Te Deum' in rest}


STOP = {'s', 'ss', 'b', 'bb', 'et', 'soc', 'sociorum', 'mm', 'm', 'mart', 'martyris', 'conf', 'c', 'ep', 'e', 'virg', 'v', 'vid', 'abb',
        'abbatis', 'o', 'n', 'p', 'op', 'ord', 'praed', 'eccl', 'doct', 'ap', 'apostoli', 'apost', 'papae', 'pp', 'episcopi', 'confessoris',
        'virginis', 'martyrum', 'de', 'a', 'in', 'ad', 'ab', 'oct', 'octava', 'octavae', 'dies', 'infra', 'octavam', 'die', 'translatum',
        'st', 'sancti', 'sanctae', 'beati', 'beatae', 'confessorum', 'mm.', 'presb', 'lev', 'reg', 'imp', 'matr', 'prot', 'fund', 'patr',
        'novit', 'prp', 'proto', 'seraf', 'min', 'virginum', 'viduae', 'abbatis', 'diaconi', 'levitae', 'regis', 'pont', 'mem', 'sequ', 'praec',
        'evang', 'evangelistae', 'protomartyris', 'archangeli', 'praecursoris', 'dni', 'domini', 'n', 'j', 'chr', 'christi', 'jesu', 'd'}
ALIAS = {'fer': 'FERIA', 'adv': 'FERIA', 'quadr': 'FERIA', 'dom': 'DOMINICA', 'b v m': 'BVM', 'bvm': 'BVM', 'b. v. m': 'BVM'}


def keys(t):
    t = strip_acc(t).replace('j', 'i'); t = re.sub(r'\(.*?\)', ' ', t)
    if re.search(r'\bb\.? ?v\.? ?m\b|beata maria|memoria de beata', t) and not re.search(r'\b(s|b|ss|bb)\. [a-z]{4,}', t.split('b. v')[0]): return {'BVM'}
    if re.match(r'\s*(feria|de feria)|\badv\b|\bfer\b|quadrag', t) or 'feria' in t.split(' ')[:2]: return {'FERIA'}
    if re.match(r'\s*(dominica|dom\b)', t): return {'DOMINICA'}
    if 'cruce' in t and 'memoria' in t: return {'CRUX'}
    ws = [w for w in re.findall(r'[a-z]+', t) if w not in STOP and len(w) >= 3]
    return {w[:4] for w in ws[:3]}


def split_m(s):
    s = re.sub(r'\(Ana[^)]*\)|\(V\.[^)]*\)|\(e [^)]*\)', ' ', s)
    s = re.sub(r'\bsequ?\.?', ' SEQ, ', s); s = re.sub(r'\bpraec?\.?|\bpr\.', ' PRAEC, ', s)
    return [p.strip(' .') for p in re.split(r',|\bet\b', s) if p.strip(' .')]


def same_name(a, b):
    ka, kb = keys(a), keys(b)
    if not ka or not kb: return False
    if ka & kb: return True
    return any((len(y) == 3 and x.startswith(y)) or (len(x) == 3 and y.startswith(x)) for x in ka for y in kb)     # an abbreviation ('Iul.')


def easter(y):
    a = y % 19; b, c = divmod(y, 100); d, e = divmod(b, 4); f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    n = (h + l - 7 * m + 114); return datetime.date(y, n // 31, n % 31 + 1)


def adv1(y):
    x = datetime.date(y, 12, 25); x -= datetime.timedelta(days=(x.weekday() + 1) % 7 or 7); return x - datetime.timedelta(days=21)


def temporal_1913(d):
    """the 1913 date of the same day of the Proper of Time"""
    E = easter(d.year); A = adv1(d.year)
    if d >= A - datetime.timedelta(days=35): return datetime.date(1913, 11, 30) + (d - A)      # Advent and the last weeks after Pentecost
    if d >= E - datetime.timedelta(days=63): return datetime.date(1913, 3, 23) + (d - E)      # Septuagesima .. November
    return None


def rk_of(b):
    r = b['rank']
    return {'Totum Duplex': 'TD', 'Totum duplex': 'TD', 'Duplex': 'D', 'Simplex': 'S', 'Solemnis': 'Solemnis', 'Tres Lectiones': '3L',
            'Infra Octavam Solemnem': 'infra oct', 'Infra Octavam Simplicem': 'infra oct'}.get(r, r)


STRUCT = re.compile(r'(?i)^(dom\b|dominica|fer\b|feria|adv\b|quadr|sabbato|b\.? ?v\.? ?m|bvm|memoria de b|memoria de cruce|oratio de sancto|officium|'
                    r'off\.|sacram|s\.? ?p\.? ?n\.? ?dom|anniv|deinde)')


def structural(m): return bool(STRUCT.search(m.strip())) or keys(m) & {'BVM', 'FERIA', 'DOMINICA', 'CRUX'}


ALIAS_M = {'ap': r'petri et pauli|apost', 'apost': r'petri et pauli|apost', 'gorc': r'joannis et sociorum|ioannis et sociorum', 'asc': 'ascens',
           'trin': 'trinit', 'nat': 'nativ', 'mart': 'martin', 'ass': 'assumpt', 'laur': 'laurent', 'magd': 'magdal', 'conc': 'concept', 'ded': 'dedic', 'ros': 'rosar', 'raym': 'raymund', 'cath': 'catharin'}


def m_match(o, x):
    oo = re.sub(r'^m\.\s*', '', strip_acc(o).strip(' .')); xx = strip_acc(x).replace('j', 'i')
    for k, v in ALIAS_M.items():
        if re.match(r'^(oct\.?\s*)?%s\.?$' % k, oo) and re.search(v, xx): return True
    if re.match(r'^(a\.\s*)?oct\.?$', oo): return 'octav' in strip_acc(x)
    if re.match(r'^(a\.\s*)?ss\.?\s*(mart|mm|conf|cc)\.?$', oo): return x.startswith('SS.')
    return same_name(re.sub(r'^(A|R|V)\.\s+', '', o), x)


def diff_m(om, bm):
    om = [re.sub(r'^m\.\s*', '', m).strip() for m in om]
    om = [m for m in om if m and m not in ('SEQ', 'PRAEC') and not structural(m) and not re.match(r'^\(?sine R\.?\)?', m)]
    bm = [x for x in bm if not structural(x)]
    return [m for m in om if not any(m_match(m, x) for x in bm)], [x for x in bm if not any(m_match(m, x) for m in om)]


TEMPO = re.compile(r'^(Dominica|Feria|Sabbato|Tempus|In |Per Octavam|Die |Prima die|Secunda die|Tertia die|Ab Ascensione|Officium|Festum SS\. Cordis)')
PT = lambda d: easter(d.year) <= d < easter(d.year) + datetime.timedelta(days=56)      # § II (vol. 1 p. xxxviiij): to I Vespers of Trinity exclusive


def rules(d, b, F):
    """checks by the Rubricae generales 1909 (vol. 1 pp. xxxviij-lxv), independent of the Ordo"""
    out = []; w = (d.weekday() + 1) % 7; E = easter(d.year); k = (d - E).days; rk = b['rank']; t = b['title']
    sept = -63 <= k < -7                                                  # Septuagesima to Palm Sunday
    tempo = bool(TEMPO.match(t)) or 'Psalterium' in rk or 'Proprium de Tempore' in rk
    sunday_office = w == 0 and tempo and not t.startswith('Officium')
    if not tempo and not t.startswith('Officium'):
        if PT(d) and b['nocturns'] > 1: out.append('PT-form: %d Nocturns in Paschal time (§ II p. xxxviiij; § X n. 2 p. xlj: "tempore Paschali, quo unicum semper est Nocturnum")' % b['nocturns'])
        if not PT(d) and rk in ('Totum Duplex', 'Duplex', 'Simplex', 'Solemnis') and b['nocturns'] and b['nocturns'] < 3: out.append('lessons: %s with %d Nocturn(s) outside Paschal time (§ X n. 2)' % (rk, b['nocturns']))
        if rk in ('Totum Duplex', 'Duplex', 'Solemnis') and not b['te_deum']: out.append('Te Deum missing (§ XV n. 1 p. xlv "Canticum TE DEUM semper dicitur")')
        if rk == 'Simplex' and (b['te_deum'] == sept): out.append('Te Deum %s (§ XIV n. 2 p. xliv: "semper dicatur, nisi a Septuagesima usque ad Dominicam in Ramis Palmarum")' % ('said' if sept else 'missing'))
        if rk == 'Tres Lectiones' and b['te_deum']: out.append('Te Deum in a feast of three lessons (§ XIII n. 4 p. xliii "semper omittatur")')
        if rk in ('Totum Duplex', 'Duplex', 'Solemnis', 'Infra Octavam Solemnem') and b['preces']['Prima']: out.append('Preces at Prime on a Duplex / solemn octave (§ XV n. 1; § XXXIX n. 4 p. lxiv)')
        if rk in ('Simplex', 'Tres Lectiones', 'Infra Octavam Simplicem') and not b['preces']['Prima'] and not b.get('solemn_oct'): out.append('Preces at Prime missing (%s: § XIII n. 1 / § XIV n. 4 / § XXI n. 3; § XXXIX n. 4)' % rk)
        if w == 0 and rk == 'Duplex' and not b['quicumque']: out.append('Quicumque missing: Duplex on a Sunday (§ XV n. 2 p. xlv)')
        if w == 0 and rk == 'Totum Duplex' and b['quicumque'] and 'Trinit' not in t: out.append('Quicumque said: Totum Duplex on a Sunday (§ XVI n. 2 p. xlv "dimittitur")')
        if w == 0 and rk in ('Totum Duplex', 'Duplex') and not PT(d) and not any(x.startswith('Dominica') for x in b['lauds_comms']) and not (-7 <= k <= 7):
            out.append('Lauds: no Memoria of the Sunday (§ XXXII n. 1 p. lx)')
    if sunday_office and not PT(d) and not (-7 <= k <= 0) and not ((d.month, d.day) >= (12, 24) or (d.month == 1 and d.day <= 13)):
        if not b['quicumque']: out.append('Quicumque missing on the Sunday (Ordo 1913 "Q." on every Sunday de ea)')
        if not any('Beata Maria' in x or 'B. Maria' in x for x in b['lauds_comms']): out.append('Lauds: no Memoria of Our Lady on the Sunday (§ XXXII n. 8 p. lxj: "SUB TUUM PRÆSIDIUM")')
        if b['lessons'] and b['lessons'] != 9: out.append('lessons: Sunday with %d lessons (§ I n. 3: novem)' % b['lessons'])
    if t.startswith('Feria') or t.startswith('Sabbato infra'):
        if not PT(d) and not b['preces']['Laudes'] and k not in range(-3, 1): out.append('Preces missing at Lauds on a feria (§ XXXIX p. lxiv)')
    if rk == 'Tres Lectiones' and not t.startswith('Officium') and d.weekday() in (1, 3, 5):
        out.append('three-lesson feast on a %s: the votive Office of the day with a Memoria of the feast, or the feast transferred (§ XIII n. 6 and n. 9 p. xliii-xliv)' % ('Tuesday', 'Thursday', 'Saturday')[(d.weekday() - 1) // 2])
    return out


SOLEMN_OCT = set()


def compare(F, O13, O16):
    recs = {}; cnt = collections.Counter(); ex = collections.defaultdict(list)
    MEM = {}       # Memoria-rank saints of each date (from the build's commemorations) to check the II Vespers rule
    for ds in sorted(F):
        d = datetime.date.fromisoformat(ds); b = F[ds]; md = d.strftime('%m-%d')
        t13 = temporal_1913(d)
        P = {k: parse_ordo(v) for k, v in (('fixed', O13.get(md)), ('temporal', O13.get(t13.strftime('%m-%d')) if t13 else None)) if v}
        rec = {'date': ds, 'wd': 'MTWTFSS'[d.weekday()], 'build': {k: b[k] for k in ('title', 'rank', 'lessons', 'nocturns', 'te_deum', 'quicumque', 'preces', 'lauds_comms', 'vesp_comms', 'vesp', 'vpair')},
               'ordo1913': {'fixed': O13.get(md), 'temporal': (t13.isoformat(), O13.get(t13.strftime('%m-%d'))) if t13 else None},
               'ordo1916': O16.get(md), 'issues': []}
        tempo = bool(TEMPO.match(b['title'])) or 'Psalterium' in b['rank']
        pick = None
        for k in (('temporal', 'fixed') if tempo else ('fixed', 'temporal')):
            p = P.get(k)
            if not p: continue
            if tempo and k == 'temporal' and re.search(r'(?i)de\.? ?ea|de oct|adv|quadr|pasch|pentec|p\. ?o\. ?t|dom|q\. ?t|rog|vig|sab|cineres|cinerum|palm|passion|septuag|sexag|quinquag|nativ|epiph|ascens|trinit|corp', p['title'] + ' ' + p['wd']):
                pick = k; break
            if not tempo and same_name(p['title'], b['title']): pick = k; break
        rec['match'] = pick
        for i in rules(d, b, F): rec['issues'].append('rule: ' + i); ty = 'rule: ' + i.split(':')[0].split(' (')[0]; cnt[ty] += 1; ex[ty].append(ds)
        if not pick:
            rec['issues'].append('office: not the same Office as the Ordo 1913 on this day (1913 calendar/weekday or build)')
            cnt['office differs'] += 1; ex['office differs'].append(ds)
        elif not tempo:
            p = P[pick]; rec['ordo'] = p
            br = rk_of(b)
            if p['rank'] and p['rank'] != 'de ea' and br[:2] != p['rank'][:2]:
                rec['issues'].append('rank: build %s, Ordo %s' % (br, p['rank'])); cnt['rank'] += 1; ex['rank'].append(ds)
            miss, extra = diff_m(split_m(p['laud_m']), b['lauds_comms'])
            if miss: rec['issues'].append('lauds: Ordo memoria not in build: %s' % miss); cnt['lauds missing'] += 1; ex['lauds missing'].append(ds)
            if extra: rec['issues'].append('lauds: build memoria not in Ordo: %s' % extra); cnt['lauds extra'] += 1; ex['lauds extra'].append(ds)
            dn = d + datetime.timedelta(days=1); bn = F.get(dn.isoformat())
            pn = parse_ordo(O13[dn.strftime('%m-%d')]) if (pick == 'fixed' and O13.get(dn.strftime('%m-%d'))) else None
            if bn and pn and same_name(pn['title'], bn['title']) and p['v_form'] and not TEMPO.match(bn['title']):
                v = b['vesp'] or {}; bf = None
                if v.get('fn') == 'feast': bf = 'split' if v.get('split') else ('v2' if v.get('which') == 2 and same_name(v.get('of') or '', b['title']) else 'v1')
                elif v.get('fn') == 'split_note' or b['vpair'] == 'splitsun': bf = 'split'
                elif b['vpair'] == 'v2s': bf = 'v2'
                elif v.get('fn') in ('votive_v1', 'proper_eve'): bf = 'v1'
                elif v.get('fn') == 'psalter': bf = 'fer'
                rec['v_build'] = bf
                if bf and bf != p['v_form'] and not (p['v_form'] == 'fer' and bf == 'v1'):
                    rec['issues'].append('vespers form: build %s, Ordo %s' % (bf, p['v_form'])); cnt['vespers form'] += 1; ex['vespers form'].append(ds)
                miss, extra = diff_m(split_m(p['v_m']), [x for x in b['vesp_comms'] if not same_name(x, b['title']) and not same_name(x, bn['title'])])
                if miss: rec['issues'].append('vespers: Ordo memoria not in build: %s' % miss); cnt['vespers missing'] += 1; ex['vespers missing'].append(ds)
                if extra: rec['issues'].append('vespers: build memoria not in Ordo: %s' % extra); cnt['vespers extra'] += 1; ex['vespers extra'].append(ds)
        recs[ds] = rec
    return recs, cnt, ex


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-build', help='facts JSON from an earlier run')
    ap.add_argument('--facts-out', default='/tmp/office09_facts.json')
    ap.add_argument('--out', default=os.path.join(REPO, 'tools', 'check', 'out', 'office09_days.json'))
    a = ap.parse_args()
    F = json.load(open(a.no_build)) if a.no_build else build_facts()
    if not a.no_build: json.dump(F, open(a.facts_out, 'w'), ensure_ascii=False)
    O13, O16 = ordo(1913), ordo(1916)
    recs, cnt, ex = compare(F, O13, O16)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump({'summary': dict(cnt), 'dates_by_type': ex, 'days': recs}, open(a.out, 'w'), ensure_ascii=False, indent=0)
    print('days', len(recs), 'matched', sum(1 for r in recs.values() if r.get('match')))
    for k, v in cnt.most_common(): print('%-18s %d' % (k, v))


if __name__ == '__main__':
    main()
