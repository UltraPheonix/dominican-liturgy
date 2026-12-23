"""Build the 1909 Dominican Office (Cormier) -> data/office1909/ (same format as data/office/).
Stage 1 (this file): the Ordinary + Psalter for every day of the range (tools/b09/psalter1909.json); parts that belong to the
Proprium de Tempore / Sanctorale are marked 'in preparation'. Days whose Office is wholly proper (Christmas to the Epiphany
octave, the Triduum, Easter week, Ascension to the octave of Corpus Christi) get a notice only.
usage: python3 tools/b09/build.py   (needs the Divinum Officium clone, see HANDOFF)"""
import json, os, re, glob, hashlib, datetime, difflib, unicodedata
JUBE9 = ['⟦c⟧<r>℣.</r> Jube domne benedícere.',     # as printed, Breviarium p. 295 (vol 1 pdf 381): 'Jube domne benedícere. omnibus semper præmittitur Benedictionibus'
         '⟦a⟧<r>℣.</r> Jube Dómine benedícere.']    # praying alone: Joseph's ruling, 10 Dec 2026
JUBE9_EN = ['⟦c⟧<r>℣.</r> Pray, sir, a blessing.', '⟦a⟧<r>℣.</r> Pray, Lord, a blessing.']
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
DO = '/home/claude/divinumofficium/divinum-officium/web/www/horas'
OUT = os.path.join(REPO, 'data', 'office1909')
FROM, TO = datetime.date(2026, 11, 1), datetime.date(2027, 12, 31)
if os.environ.get('B9_FROM'):   # a quick trial build of a few days into another folder
    FROM, TO = datetime.date.fromisoformat(os.environ['B9_FROM']), datetime.date.fromisoformat(os.environ['B9_TO']); OUT = os.environ['B9_OUT']
P = json.load(open(os.path.join(HERE, 'psalter1909.json')))
T = json.load(open(os.path.join(HERE, 'tempora1909.json')))
LES = json.load(open(os.path.join(HERE, 'lessons1909.json')))
def tkey(d):
    s, wk, n, prop = season(d); w = (d.weekday() + 1) % 7
    if s == 'adv': return 'adv%d-%d' % (n, w)
    if s != 'adv' and okey(d): return None
    if s == 'pt' and w == 6 and (d + datetime.timedelta(days=1)) == adv1(d.year): return 'pre-adv'
    return None
OFF = json.load(open(os.path.join(HERE, 'offices1909.json'))) if os.path.exists(os.path.join(HERE, 'offices1909.json')) else {}
RANKS = [('totum duplex', 4), ('duplex', 3), ('semiduplex', 2), ('simplex', 1), ('trium lect', 1), ('iij. lect', 1)]
def san_rank(o):
    t = (o.get('title', '') + ' ' + (o.get('rank') or '')).lower().replace('dupi.ex', 'duplex').replace('dupl ex', 'duplex')
    for k, v in RANKS:
        if k in t: return v, k
    return 0, None
SAN = {}
for k, o in OFF.items():
    if not k.startswith('S:'): continue
    md = k.split(':')[1]; ti = re.sub(r'\s+', ' ', o.get('title', '')).strip()
    if not re.match(r'^(S|Ss|B|Bb|In|Cáth|Cath)\b', ti) or len(ti) < 10 or not o.get('oratio'): continue
    r, rn = san_rank(o)
    ti = re.split(r'\s(?:In [IL1]\. Vesperis|In i\. Vesperis|Hymnus|Oratio|Ad |Omnia|Invitatorium|In I\. Nocturno)', ti)[0]
    ti = re.sub(r'\s*(Totum Duplex|Totum DUPL\S*|duplex|Duplex|Semiduplex|Simplex|simplex)\.?.*$', '', ti, flags=re.I).strip(' .,')
    ti = re.sub(r'Ord\.?,?\s*\S{1,3}[\.,]?\s*\S{0,4}[A-Z<>/\^\*\.]{2,6}\S*', 'Ord. Præd.', ti)
    ti = re.sub(r'\bViro\.', 'Virg.', ti); ti = re.sub(r'\bCONE\.', 'Conf.', ti); ti = re.sub(r'\bCONF\b', 'Conf', ti)
    ti = ' '.join(w if not (w.isupper() and len(w) > 3) else w.capitalize() for w in ti.split())
    if md not in SAN or r > SAN[md]['r']: SAN[md] = {'r': r, 'rank': rn, 'title': ti, 'oratio': o['oratio']}
CAL = {}
for l in open(os.path.join(HERE, 'calendar1909.txt'), encoding='utf-8'):
    if l.startswith('#') or '|' not in l: continue
    md, ti, rk = (l.rstrip('\n').split('|') + ['', ''])[:3]
    CAL.setdefault(md, []).append({'title': ti, 'rank': rk or None})
RV = {'Totum Duplex': 4, 'Solemnis': 3, 'Duplex': 3, 'Semiduplex': 2, 'Simplex': 1, 'Tres Lectiones': 1, 'Novem Lectiones': 0, 'Memoria': 0, 'Infra Octavam Solemnem': 1, 'Infra Octavam Simplicem': 1}   # the days within an Octave (Rubr. gen. § XXI-XXII)
def celebrable(d, s, w, rk):
    """provisional precedence (Rubricae generales to be applied fully): privileged Sundays (Advent, Septuagesima–Passiontide)
    and the ferias of Ash Wednesday and Holy Week exclude every feast; other Sundays yield to Duplex and Totum Duplex; Lenten
    ferias admit Duplex and Totum Duplex; other ferias admit every feast of three or more lessons"""
    # Low Sunday is the octave day of Easter (Ordo 1913, 30 Mar: 'IN ALBIS. Dies octava Resurrect.'; Ordo 1916, 30 Apr: 'DOM. in Albis.
    # Dies oct. Resurrectionis ... Solemnissima', S. Catharina Senensis not kept): Rubr. gen. § XXIV n. 2 (vol. 1 p. l) 'omnia festa
    # Duplicia, et supra, occurrentia a Dominica in Ramis Palmarum usque ad Octavam Paschæ inclusive ... transferenda sunt'; § III n. 3
    # (p. xxxviiij) 'in Dominicis a Septuagesima usque ad Dominicam in Albis ... impedita censeantur'
    if w == 0: return s not in ('adv', 'sept', 'quad', 'pass') and rk >= 3 and (d - easter(d.year)).days != 7
    if s in ('cin',) and d.weekday() == 2: return False
    if s == 'pass' and (d - (easter(d.year) - datetime.timedelta(days=7))).days >= 0: return False
    if s in ('quad', 'pass', 'cin'): return rk >= 3
    return rk >= 1
def celeb9(d, c, rk):
    """celebrable(), and for a day within an Octave (entries made by oct_entries9): Rubr. gen. § XXI n. 1 (vol. 1 pdf 53) 'de eis
    quotidie infra Octavam ... fit totum Officium (nisi a majori solemnitate præoccupentur)', also in Lent (§ XXI n. 2 'ut in
    Quadragesima'; § XXII n. 4, pdf 55: 'Si Feria quarta Cinerum evenerit infra Octavam, de ea (Feria nimirum) fiet Officium');
    on a Sunday only within a solemn Octave outside Advent and Septuagesima-Lent: § XXII n. 6 (pdf 55) 'Dominica infra has Octavas
    solum habebit Memoriam', n. 5 'Quæcumque Octava Solemnis occurrens in Adventu, et a Septuagesima usque ad Pascha ... in illa
    parte Officii quæ est de Dominica ... consideretur tamquam Octava Simplex'; § XXI n. 8 (pdf 54) of a simple Octave 'Die vero
    Dominica fiet tantum Memoria de Octava in Laudibus et Vesperis'"""
    O = c.get('_oct'); s = season(d)[0]; w = (d.weekday() + 1) % 7
    if c.get('_sunpriv'): return True      # § III n. 5: sunpriv9
    if not O: return celebrable(d, s, w, rk)
    if c.get('rank') == 'Memoria': return False
    if s == 'cin' and d.weekday() == 2: return False
    if w == 0: return O['kind'] == 'sol' and s not in ('adv', 'sept', 'cin', 'quad', 'pass')
    return True
PAIRS = {('b', 'o'), ('d', 'e'), ('d', 'a'), ('b', 'a'), ('h', 'o'), ('f', 'i'), ('t', 'i'), ('r', 'i'), ('d', 'o'), ('c', 'e'), ('a', 'e'), ('i', 'e'), ('i', 'l'), ('l', 'i'), ('n', 'u'), ('u', 'n'), ('t', 'f'), ('r', 'c'), ('e', 'c'), ('o', 'a'),
         ('a', 'o'), ('k', 'e'), ('h', 'b'), ('b', 'h'), ('i', 't'), ('f', 's'), ('s', 'f'), ('e', 'a'), ('m', 'n'), ('n', 'm')}
def ocr_word(x, LD):
    """an OCR word not in the dictionary: one substitution of a usual OCR confusion (pastdris -> pastóris, concade -> concéde);
    junk of 1-3 letters not in the dictionary is dropped (None)"""
    m = re.match(r'^(\W*)([A-Za-z]+)(\W*)$', x)
    if not m: return x
    import latcount as LC
    pre, core, post = m.groups(); b = LD.base(core); n = LC.N.get(b, 0)
    if n >= 3: return x
    if len(core) <= 3 and re.fullmatch(r'[Il][il]+', core): return pre.strip() + post.strip() or None
    if len(core) <= 3 and n == 0 and core.lower() not in ('et', 'in', 'ad', 'ut', 'a', 'e', 'o'): return pre.strip() + post.strip() or None
    c = [k for k in LD.near(b) if [(p, q) for p, q in zip(b, k) if p != q][0] in PAIRS and LC.N.get(k, 0) >= max(10, 20 * n)]
    if len(c) > 1: c = sorted(c, key=lambda k: -LC.N.get(k, 0))[:1] if LC.N.get(c[0], 0) > 0 and sorted((LC.N.get(k, 0) for k in c))[-1] >= 5 * sorted((LC.N.get(k, 0) for k in c))[-2] else []
    if len(c) != 1: return x
    h = LD.D[c[0]]; h = h[:1].upper() + h[1:] if core[:1].isupper() else h
    return pre + h + post
def clean_prayer(t):
    """last repairs of a saint's prayer from the OCR: end at the conclusion, the drop-capital, æ read as 'se' / 'a?' / 'a:', dictionary words"""
    import latdict as LD
    m = re.search(r'\s(?:Ad (?:Utr|Matut|Laudes|Benedi|Magni|Mem|I+\. Vesp|Vesp|ii?j?\.)|Super Psalm|Invitatorium|Lectio [ivx]|Hymnus|In I+\. Noct|Capitulum|Die [IVXLivxl]+\.)', t)
    if m: t = t[:m.start()]
    m = re.search(r'\b(?:Per (?:Dóminum|Dominum|eúndem|eumdem|Christum)\b[^.]{0,120}|Qui (?:tecu\w|vivis|cum Patre)\b[^.]{0,160}|[PF][eo]r)\s*[.*,]', t)
    if m:
        c = m.group(0)
        end = ' Qui vivis.' if 'vivis' in c else ' Qui tecum.' if re.match(r'Qui (?:tecu|cum)', c) else ' Per eúndem.' if re.search(r'e[uú]n?m?dem', c) else ' Per Christum.' if 'Christum' in c else ' Per Dóminum.'
        t = t[:m.start()].rstrip(' ,;:.*') + '.' + end
    w = t.split()
    if w and w[0][:1].islower():   # drop-capital displaced: 'ómine Jesu Christe, qui D beátum' -> 'Dómine Jesu Christe, qui beátum'
        for i in range(1, min(len(w), 14)):
            if re.fullmatch(r'[A-Z]', w[i]): w[0] = w[i] + w[0]; del w[i]; break
    out = []
    for x in w:
        m = re.match(r'^(\W*)([A-Za-z]+?)(se|a\?|a:|ae|æ)(\W*)$', x)
        if m and m.group(3) != 'æ' and LD.base(m.group(2) + 'ae') in LD.D and LD.base(m.group(2) + m.group(3)) not in LD.D:
            h = LD.D[LD.base(m.group(2) + 'ae')]; h = h[:1].upper() + h[1:] if m.group(2)[:1].isupper() else h
            out.append(m.group(1) + h + m.group(4).replace('?', '').replace(':', '')); continue
        y = LD.fix_word(x)
        if y == x: y = ocr_word(x, LD)
        if y is not None: out.append(y)
    t = ' '.join(out)
    t = re.sub(r'(\w) i (?=[a-z])', r'\1; ', t); t = re.sub(r'[*"]', '', t); t = re.sub(r'a\?(?=\s|$)', 'æ', t); t = re.sub(r'\s{2,}', ' ', t)
    t = re.sub(r'\s+([;:,.])', r'\1', t); t = re.sub(r'([;:,])(?=\w)', r'\1 ', t)
    return t
_OFFM = None; _FP = {}
def final_prayer(t):
    """clean_prayer, then align once more with the Divinum Officium corpus (offices.fix_short) now that run-ons are cut"""
    global _OFFM
    if not t: return t
    if t in _FP: return _FP[t]
    if _OFFM is None:
        import offices as _o; _OFFM = _o
    k = t; t = clean_prayer(t); u = _OFFM.fix_short(t, 0.6)
    u = clean_prayer(u) if u else t
    if not re.search(r'(?:Per [^.]{0,40}|Qui [^.]{0,40})\.$', u):   # conclusion lost by the OCR: the book's rule (to the Son: Qui vivis)
        u = u.rstrip(' .') + ('. Qui vivis.' if re.match(r'(?:Dómine )?Jesu Christe|Dómine Jesu', u) else '. Per Dóminum.')
    _FP[k] = u
    return _FP[k]
def san_oratio(d, title):
    """the prayer of a saint from the extracted Sanctorale (offices.py), matched by date and name.
    Joseph 9 Dec 2026: only text read by eye goes live, so the machine reading is no longer used (None)."""
    return None
    md = d.strftime('%m-%d'); best, br = None, 0.0
    tn = nb(title)
    for k, o in OFF.items():
        if not k.startswith('S:' + md + ':') or not o.get('oratio'): continue
        r_ = difflib.SequenceMatcher(None, tn[:40], nb(o.get('title', ''))[:40]).ratio()
        if r_ > br: best, br = o['oratio'], r_
    o = final_prayer(best) if best and br >= 0.45 else None
    return o if o and machine_ok(o) else None
def okey(d):
    """key of the extracted Proprium de Tempore (offices.py) for a date"""
    s, wk, n, prop = season(d); w = (d.weekday() + 1) % 7; E = easter(d.year)
    if s == 'pe': return 'pe%d-%d' % (n, w) if n else None
    if s == 'sept': return 'sept%d-%d' % (1 + (d - (E - datetime.timedelta(days=63))).days // 7, w)
    if s == 'cin': return 'cin-%d' % w
    if s == 'quad': return 'quad%d-%d' % (n, w)
    if s == 'pass': return 'pass%d-%d' % (1 + (d - (E - datetime.timedelta(days=14))).days // 7, w)
    if s == 'pasch': return 'pasch%d-%d' % (n, w)
    if s == 'pt' and n and w == 0:   # after Trinity only the Sunday propers are keyed by number (ferial lessons follow the 'historiae')
        for k in ('pt%d-0' % n, 'pt%d-0+' % n):
            if 'post' in OFF.get(k, {}).get('title', '').lower(): return k
    return None
def TP(d, k):
    v = TP0(d, k)
    return v if v is None or machine_ok(v) else None
# the Proper of Time read by eye against the page (fix/tempora_*.json, TEMPORA_EYEPASS.md; Joseph 9 Dec 2026): keys as okey()
VT = {}
HYMALT9 = {}
HYPAGE9 = {('Verbum supérnum pródiens', '2'): 'A Patre olim',   # the book's page names which of two hymns with one incipit
           ('Verbum supérnum pródiens', '195'): 'A Patre olim'}    # the Vigil of Christmas prints Advent's hymn in full (vol. 1 p. 195, pdf 281), not Corpus Christi's
for _f in sorted(glob.glob(os.path.join(HERE, 'fix', 'tempora_*.json')), key=lambda f: ('tempora_hist' in f, f)):   # hist last: its pent42/pent63 corrected the earlier files' slips (PR #3)
    try: VT.update(json.load(open(_f, encoding='utf-8')).get('days', {}))
    except Exception as _e: print('tempora fix file', _f, _e)
def _dig(e, *ks):
    for k in ks:
        e = e.get(k) if isinstance(e, dict) else None
    return e
def VTP(d, k):
    """a piece of the day's Proper of Time from the eye-checked files, or None"""
    ok = key9(d)
    if not ok or not VT or '-' not in ok or ok.startswith('nat-'): return None
    e = VT.get(ok, {}); w = ok.rsplit('-', 1)[1]; sun = VT.get(ok.rsplit('-', 1)[0] + '-0', {})
    nx = VT.get(key9(d + datetime.timedelta(days=1)) or '', {})
    if k == 'oratio_week':      # a Sunday resumed after the 21st (and its week): the prayer of that Sunday after the Epiphany at every Hour (vol. 2 pp. 358-359, pdf 440-441; § XXXIV n. 1; Ordo 1913, 2 Nov.)
        r_ = resum9(d - datetime.timedelta(days=(d.weekday() + 1) % 7)) if ok.startswith('pt') else None
        return (r_ or {}).get('oratio') or e.get('oratio') or sun.get('oratio')
    if k == 'invit': return _dig(e, 'mat', 'invit')
    if k == 'laudes':
        a = _dig(e, 'laud', 'ants'); return a if isinstance(a, list) and len(a) == 5 else None
    if k == 'bened': return _dig(e, 'laud', 'bened')
    if k == 'magn': return _dig(nx, 'v1', 'magn') if w == '6' else _dig(e, 'v2', 'magn')
    if k == 'oratio_vesp' and w == '6': return nx.get('oratio')
    return None
def TP0(d, k):
    return VTP(d, k)      # only the eye-checked files (fix/tempora_*.json); tempora1909.json (normalized spelling) and the machine Sanctorale/Tempore are no longer read
def TP0_old(d, k):
    x = T['days'].get(tkey(d) or '', {})
    if k in x: return x.get(k)
    v = VTP(d, k)
    if v: return v
    ok = okey(d)
    if not ok: return None
    o = OFF.get(ok, {}); w = ok.rsplit('-', 1)[1]
    if k == 'oratio_week':
        return final_prayer(o.get('oratio') or OFF.get(ok.rsplit('-', 1)[0] + '-0', {}).get('oratio'))
    if k == 'magn' and w == '6':   # First Vespers of the coming Sunday
        nx = okey(d + datetime.timedelta(days=1)); return OFF.get(nx or '', {}).get('magn1') or o.get('magn2')
    if k == 'oratio_vesp' and w == '6':
        nx = okey(d + datetime.timedelta(days=1)); return final_prayer(OFF.get(nx or '', {}).get('oratio'))
    m = {'invit': 'invit', 'laudes': 'laudes', 'bened': 'bened', 'magn': 'magn2'}.get(k)
    v = o.get(m) if m else None
    if k == 'laudes' and v and len(v) < 5: return None
    return v

def nb(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z]', '', s.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i'))

# ---------- 1954 library (fixed texts and hymns, with their English) ----------
lib, pair = {}, {}
lib.update(json.load(open(os.path.join(REPO, 'data/office/common.json'))))
for f in sorted(glob.glob(os.path.join(REPO, 'data/office/20*/*.json'))):
    d = json.load(open(f)); lib.update(d['b'])
    for rows in d['h'].values():
        for r in rows:
            if len(r) == 2: pair.setdefault(r[0], r[1])
OLDSH = {}
def inline_old(t):
    """a block borrowed from the 1954 data may point to a 1954 psalm shard (§NN.hash): put the psalm text in instead"""
    def rep(m):
        sh = m.group(1)
        if sh not in OLDSH:
            f = os.path.join(REPO, 'data/office/psalter', sh + '.json')
            OLDSH[sh] = json.load(open(f)) if os.path.exists(f) else {}
        return OLDSH[sh].get(sh + '.' + m.group(2), m.group(0))
    return re.sub(r'^§(\d\d)\.(\S+)$', lambda m: m.group(0) if m.group(2)[:1] in 'LE' and m.group(2)[1:2].isdigit() else rep(m), t, flags=re.M)
def L(i): return inline_old(lib[i]), inline_old(lib[pair[i]])
HYMN = {}; HYMNF = {}
NOTE9_RE = re.compile(r'^⟦[a-z]*⟧<n>.*</n>\n', re.M)     # the bearing-in-choir lines after.sh puts into the 1954 blocks (v542): not part of the hymn
for k, v in lib.items():
    m = re.search(r'(?:<r>Hymnus</r>|<h>Hymnus</h>)\n(<c>.</c>[^\n]+)', v)
    if m and k in pair:
        key = nb(re.sub(r'<[^>]+>', '', m.group(1))); HYMNF.setdefault(key, k)
        HYMN.setdefault(key[:18], k)
for k, v in lib.items():     # then the 1954 blocks rewritten since (bearing lines before the hymn, no drop capital): only hymns not found above
    m = re.search(r'(?:<r>Hymnus</r>|<h>Hymnus</h>)\n((?:<c>.</c>)?[^\n<]{2}[^\n]+)', NOTE9_RE.sub('', v))
    if m and k in pair:
        key = nb(re.sub(r'<[^>]+>', '', m.group(1)))[:18]
        if not any(kk.startswith(key) or key.startswith(kk) for kk in HYMN): HYMN[key] = k
def hymn_body(text):
    """the hymn part of a 1954 block: from the Hymnus heading to the Amen"""
    m = re.search(r'(?:<r>Hymnus</r>|<h>Hymnus</h>|<r>Hymn</r>|<h>Hymn</h>)\n([\s\S]*?Amen\.)', NOTE9_RE.sub('', text))
    return m.group(1).strip() if m else None
def hymn(incipit):
    q0 = nb(incipit); q = q0[:18]       # two hymns may have their first eighteen letters in common (Pange lingua gloriósi Prœlium; Pange lingua gloriósæ Vírginis)
    k = next((v for kk, v in HYMNF.items() if kk.startswith(q0)), None) if len(q0) > 18 else None
    k = k or HYMN.get(q) or next((v for kk, v in HYMN.items() if kk.startswith(q) or q.startswith(kk)), None)
    if not k: raise SystemExit('hymn not found: ' + incipit)
    la, en = hymn_body(lib[k]), hymn_body(lib[pair[k]])
    return la, en

# ---------- Divinum Officium: Latin -> English for single lines (antiphons, versicles, chapters) ----------
def do_sections(path):
    out, cur = {}, None
    for l in open(path, encoding='utf-8'):
        l = l.rstrip('\n')
        m = re.match(r'^\[(.+)\]', l)
        if m: cur = m.group(1); out[cur] = []; continue
        if cur is not None and l.strip(): out[cur].append(l)
    return out
EN = {}
for lf in glob.glob(DO + '/Latin/**/*.txt', recursive=True):
    ef = lf.replace('/Latin/', '/English/')
    if not os.path.exists(ef) or 'Psalmorum' in lf: continue
    try: ls, es = do_sections(lf), do_sections(ef)
    except Exception: continue
    for sec, ll in ls.items():
        el = es.get(sec)
        if not el or len(el) != len(ll): continue
        for a, b in zip(ll, el):
            a = re.sub(r'^(V\.|R\.|Ant\.|v\.|r\.)\s*', '', a.split(';;')[0]); b = re.sub(r'^(V\.|R\.|Ant\.|v\.|r\.)\s*', '', b.split(';;')[0])
            if a.startswith(('!', '@', '$', '&', '_')) or len(nb(a)) < 6: continue
            EN.setdefault(nb(a), b.replace('*', '').replace('  ', ' ').strip())
ENKEYS = list(EN)
def en(la):
    k = nb(la)
    if k in EN: return EN[k]
    m = difflib.get_close_matches(k, [x for x in ENKEYS if abs(len(x) - len(k)) < 6], n=1, cutoff=0.93)
    return EN[m[0]] if m else None

# ---------- psalms: shards '§NN.Lxxx' / '§NN.Exxx' ----------
SH = {}
OCT = {chr(ord('a') + i): (1 + 8 * i, 8 + 8 * i) for i in range(22)}
def psalm_lines(num, lang):
    n = int(re.match(r'\d+', str(num)).group())
    f = '%s/%s/Psalterium/Psalmorum/Psalm%d.txt' % (DO, 'Latin' if lang == 'la' else 'English', n)
    out = []
    for l in open(f, encoding='utf-8'):
        l = l.strip()
        # DO numbers half-verses '92:1a', '92:1b' (50 psalms): before 2026-12-03 these lines were dropped (Ps 99 came out empty,
        # Ps 92 with 2 of its 7 lines). Shown as in the 1954 psalter: the verse number without the letter, inline '(4a)' cut.
        m = re.match(r'^(\d+):(\d+)[a-z]?\s+(.*)$', l)
        if not m:
            if l and not l.startswith('(') and n == 234: out.append((0, l))
            continue
        v = int(m.group(2)); t = re.sub(r'\s*[+‡]\s*', ' ', m.group(3)); t = re.sub(r'^\((?:Fit reverentia:|Bow head)\)\s*', '', t)
        t = re.sub(r'\s*\(\d+[a-z]?\)\s*', ' ', t).strip()
        out.append((v, '<n>%s:%s</n> %s' % (m.group(1), m.group(2), t.strip())))
    s = str(num)
    if s.startswith('118') and len(s) == 4: a, b = OCT[s[3]]; out = [x for x in out if a <= x[0] <= b]
    if s == '30a': out = [x for x in out if x[0] <= 6]
    if n == 234: out = [(0, l if l.startswith('<n>') else l) for _, l in out]
    return [x[1] for x in out]
OLD9 = {}
# a verse the source of the psalms left out: Ps. 94, 6, printed on the Epiphany, In III. Nocturno (vol. 1 p. 252, pdf 338, read on the page):
# 'Veníte adorémus, et procidámus : et plorémus ante Dóminum, qui fecit nos. * Quia ipse est Dóminus Deus noster :'
PSADD9 = {'09.L94': ('<n>94:5</n>', '<n>94:6</n> Veníte adorémus, et procidámus: et plorémus ante Dóminum, qui fecit nos. * Quia ipse est Dóminus Deus noster:'),
          '09.E94': ('<n>94:5</n>', '<n>94:6</n> Come let us adore and fall down: and weep before the Lord that made us. For he is the Lord our God:')}     # Douay-Rheims
def psadd9(key, t):
    if key not in PSADD9 or PSADD9[key][1].split(' ')[0] in t: return t
    a, x = PSADD9[key]; L_ = t.split('\n'); i = next(k for k, l in enumerate(L_) if l.startswith(a)); return '\n'.join(L_[:i + 1] + [x] + L_[i + 1:])
def psref(num, lang):
    n = int(re.match(r'\d+', str(num)).group()); shard = '%02d' % min(n // 10, 99)
    key = '%s.%s%s' % (shard, 'L' if lang == 'la' else 'E', num)
    if key not in SH.setdefault(shard, {}):
        if not os.path.isdir(DO):      # no copy of the old source here: the psalm as the 1909 psalter already gives it (psalter09.py writes it again)
            f = os.path.join(REPO, 'data', 'office1909', 'psalter', shard + '.json'); OLD9.setdefault(shard, json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {})
            if key in OLD9[shard]: SH[shard][key] = psadd9(key, OLD9[shard][key]); return '§' + key
        SH[shard][key] = psadd9(key, '\n'.join(psalm_lines(num, lang)))
    return '§' + key
CANT = {210: ('Canticum trium Puerorum', 'Canticle of the Three Children', 'Dan 3'), 221: ('Canticum Isaiæ', 'Canticle of Isaias', 'Isa 12'),
        222: ('Canticum Ezechíæ', 'Canticle of Ezechias', 'Isa 38'), 223: ('Canticum Annæ', 'Canticle of Anna', '1 Reg 2'),
        224: ('Canticum Moysis', 'Canticle of Moses', 'Exod 15'), 225: ('Canticum Habacuc', 'Canticle of Habacuc', 'Hab 3'),
        226: ('Canticum Moysis', 'Canticle of Moses', 'Deut 32'), 231: ('Canticum Zachariæ', 'Canticle of Zachary', 'Luc 1'),
        232: ('Canticum B. Mariæ Virginis', 'Canticle of the Blessed Virgin Mary', 'Luc 1'), 233: ('Canticum Simeonis', 'Canticle of Simeon', 'Luc 2'),
        234: ('Symbolum S. Athanasii', 'Athanasian Creed', '')}
def pstitle(num, lang):
    s = str(num); n = int(re.match(r'\d+', s).group())
    if n in CANT: c = CANT[n]; return (c[0] if lang == 'la' else c[1]) + (' (%s)' % c[2] if c[2] else '')
    w = 'Psalmus' if lang == 'la' else 'Psalm'
    if s.startswith('118') and len(s) == 4: a, b = OCT[s[3]]; return '%s 118(%d-%d)' % (w, a, b)
    if s == '30a': return '%s 30(2-6)' % w
    return '%s %d' % (w, n)

# ---------- blocks ----------
COMMON = {}
NMT = [None]   # title of the feast being built: its 'N.' (Common lessons, responsories) get the saint's name
# the hymns come from the library of the 1954 Office (HYMN, HYALL), with their English; where their words are not those of the 1909 Breviary, the page's words
# (vol. 1, seen on the images, 22 Dec 2026): (a line of the hymn, wrong, right)
HYWORDS9 = [(re.compile(a), [(re.compile(x), y) for x, y in L]) for a, L in (
    (r'Jam,? Christe sol just', [(r'Mentis diéscant', 'Mentis dehíscant'), (r'ans tempus accept', 'a tempus accept'), (r'p[æǽ]nitens', 'pœnitens'), (r'p[æǽ]niténti', 'pœniténti'), (r'cor tribue\b', 'cor tríbue')]),      # p. 21, pdf 107
    (r'cce [ij]am noctis', [(r't(</[ch]>)? Deus nostri miser', r't\1 Deus noster miser'), (r'Regna polorum', 'Regna polórum'), (r'Cunctipoténtem:', 'Cunctipoténtem.'), (r'miserátus, omnem', 'miserátus omnem'), (r'et nobis,? pietáte Patris\b,?', 'et nobis, pietáte Patris,')]),                                                        # p. 21, pdf 107
    (r'octe surgéntes', [(r'réboat per omnem', 'réboat in omni'), (r'Glória mundum', 'Glória mundo'), (r'páriter canéntes,', 'páriter canéntes')]),                  # p. 2, pdf 88
    (r'ummi largítor', [(r'offend[ií]sse monstrat?\b', 'offendísse monstrat'), (r'precámur,? Dómine', 'precámur Dómine')]),                                              # pp. 2-3, pdf 88-89
    (r'ange,? lingua gloriósi\W+(?:<br>)?\s*[Pp]r', [(r'[Cc]rucis troph[æǽ]o', 'crucis trophæum'), (r'Atque ventre', 'Ac de ventre'), (r'Carne amíctus', 'Caro factus'), (r'Usqueqáque', 'Usquequáque')]),      # p. 3, pdf 89
    (r'ustr(?:is|a) sex', [(r'Sputa, clavi', 'Spina, clavi'), (r'Usqueqáque', 'Usquequáque'), (r'implens córporis(?!,)', 'implens córporis,'), (r'Et rigor, lent', 'Et rigor lent')]),                          # p. 22, pdf 108
    (r'exílla Regis', [(r'In hac triúmphi glória', 'Hoc Passiónis témpore'), (r'Sequens stropha dicitur flexis genibus\.', 'Hic genuflectitur usque ad Te summa.'), (r'fidéli cármine,', 'fidéli cármine'), (r'est patibulo\b', 'est patíbulo'), (r'Fulget Crucis', 'Fulget crucis')]),     # p. 128, pdf 214
    (r'ox clara', [(r'Ab [æǽ]thre', 'Ab æthere'), (r'Sed nos pius', 'Sed pius nos'), (r'In sæculórum sæcula', 'In sempitérna sæcula')]),     # pp. 20-21, pdf 106-107
    (r'ónditor alme', [(r'hágie', 'ágie'), (r'In sæculórum sæcula', 'In sempitérna sæcula')]),                           # p. 127, pdf 213
    (r'd cenam Agni', [(r'Et Paradísum réserans', 'Et réserans Paradísum'), (r'Cuius', 'Cujus')]),                      # p. 129, pdf 215
    (r'ermóne blando', [(r'pergunt cóncite\b', 'pergunt cóncitæ'), (r'Predíxit', 'Prædíxit')]),                          # p. 22, pdf 108
    (r'u,? Christe,? nostrum', [(r'Claráre nube', 'Clarére nube')]),                                                     # p. 541, pdf 627
    (r'hriste,? qui lux es', [(r'ténebras détegis', 'tenébras détegis'), (r'in te requies\b', 'in te réquies')]),         # p. 152, pdf 238; Completorium 1911, p. 52
    (r'(?:I|J)</c>esu,? nostra redémptio|[IJ]esu,? nostra redémptio', [(r'(?<!\w)(<c>)?I(</c>)?esu', r'\1J\2esu')]),    # p. 153, pdf 239
    (r'[Vv]</c>?[ií]rginis [Pp]roles|[Vv][ií]rginis [Pp]roles', [(r'trop[æǽ]um', 'trophæum')]))]                          # p. 87*, pdf 1393; p. 724, pdf 810
def hywords9(t):
    if '<br>' in t or 'ymnus' in t or t.startswith('<c>'):
        for a, L in HYWORDS9:
            if a.search(re.sub(r'</?[ch]>', '', t)):
                for x, y in L: t = x.sub(y, t)
    return t
import acc09
import fill09 as FL9
def put(la, en_):
    same_ = la == en_; la = la if la.startswith('<h>Martyrologium</h>') else acc09.acc(hywords9(la)); en_ = la if same_ else en_      # the Martyrology of 1890 stands as it was read on its own page (fidei, filii, affixus without the accent)
    if NMT[0] and 'N.' in la:
        import names1909 as _nm
        la = _nm.fill(la, NMT[0])
        if en_ and 'N.' in en_: en_ = _nm.fill_en(en_, NMT[0])
    ids = []
    for t in (la, en_ if en_ is not None else la):
        i = hashlib.sha1(t.encode()).hexdigest()[:10]
        mk = set(re.findall('[\ue000-\ue0ff]', t))
        if mk: t = re.sub('[\ue000-\ue0ff]', '', t); MROWS9.setdefault(i, set()).update(mk)     # a machine reading (labels1909.json 'commons')
        COMMON[i] = t; ids.append(i)
    return ids
GP = {'la': '<r>℣.</r> Glória Patri, et Fílio, * et Spirítui sancto.\n<r>℟.</r> Sicut erat in princípio, et nunc, et semper, * et in sǽcula sæculórum. Amen.',
      'en': '<r>℣.</r> Glory be to the Father, and to the Son, * and to the Holy Ghost.\n<r>℟.</r> As it was in the beginning, is now, * and ever shall be, world without end. Amen.'}
NOGP = {210, 62}   # no Gloria after the Benedicite; Ps 62 joined to 66
PROPER = {'la': '<n>De Proprio de Tempore (in præparatione).</n>', 'en': '<n>From the Proper of Time (in preparation).</n>'}
ANT_PH = [None]     # a saint's day: a missing antiphon is not 'de Proprio de Tempore'
def antph9(f):
    def g(*a, **k):
        old = ANT_PH[0]; ANT_PH[0] = {'la': '<n>Antiphona (in præparatione).</n>', 'en': '<n>Antiphon (in preparation).</n>'}
        try: return f(*a, **k)
        finally: ANT_PH[0] = old
    return g
def ant_en(a):
    e = en(a); return e if e else a
def psalms_block(groups, ants, head=None, lang='la', single=None, gp=True):
    """groups: [[ps,...],...]; ants: list (one per group) or None; single: one antiphon over all"""
    rows = []
    for gi, g in enumerate(groups):
        L_ = []
        if head and gi == 0: L_.append('<h>%s</h>' % head[lang])
        a = single if single is not None else (ants[gi] if ants else None)
        if a is None and (gi == 0 or single is None) and ants is not None: L_.append((ANT_PH[0] or PROPER)[lang])
        at = (a if lang == 'la' else ant_en(a)) if a else None
        if at and (single is None or gi == 0): L_.append('<r>Ant.</r> ' + at)
        for p in g:
            L_ += ['<r>%s</r>' % pstitle(p, lang), psref(p, lang)]
        if gp and g[-1] not in NOGP and not (len(g) == 1 and g[0] == 210): L_.append(GP[lang])
        if at and (single is None or gi == len(groups) - 1): L_.append('<r>Ant.</r> ' + at)
        rows.append('\n'.join(L_))
    return rows
def psalm_rows(groups, ants=None, head=('Psalmi', 'Psalms'), single=None, gp=True):
    la = psalms_block(groups, ants, {'la': head[0], 'en': head[1]}, 'la', single, gp)
    en_ = psalms_block(groups, ants, {'la': head[0], 'en': head[1]}, 'en', single, gp)
    return [put(a, b) for a, b in zip(la, en_)]
def VR(v, lang):
    if lang == 'la': return '<r>℣.</r> %s\n<r>℟.</r> %s' % (v[0], v[1])
    return '<r>℣.</r> %s\n<r>℟.</r> %s' % (ant_en(v[0]), ant_en(v[1]))
def vr_row(v): return put(VR(v, 'la'), VR(v, 'en'))
def note_row(la, en_): return put('<n>%s</n>' % la, '<n>%s</n>' % en_)

# ---------- calendar ----------
def easter(y):
    a = y % 19; b, c = divmod(y, 100); d, e = divmod(b, 4); f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    mo, da = divmod(h + l - 7 * m + 114, 31); return datetime.date(y, mo, da + 1)
def adv1(y):
    x = datetime.date(y, 12, 25); return x - datetime.timedelta(days=(x.weekday() + 1) % 7 or 7) - datetime.timedelta(weeks=3)
ROM = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV', 'XV', 'XVI', 'XVII', 'XVIII', 'XIX', 'XX', 'XXI', 'XXII', 'XXIII', 'XXIV', 'XXV', 'XXVI', 'XXVII', 'XXVIII']
FER = ['Feria Secunda', 'Feria Tertia', 'Feria Quarta', 'Feria Quinta', 'Feria Sexta', 'Sabbato']
def season(d):
    """(season, week title, wholly proper?)"""
    y = d.year; E = easter(y); A = adv1(y); dd = lambda n: E + datetime.timedelta(days=n)
    if d >= A and d <= datetime.date(y, 12, 23): return 'adv', 'Adventus', 1 + (d - A).days // 7, False
    if d >= datetime.date(y, 12, 24) or d <= datetime.date(y, 1, 13): return 'nat', None, 0, True
    if d < dd(-63): sun1 = datetime.date(y, 1, 14) + datetime.timedelta(days=(6 - datetime.date(y, 1, 14).weekday()) % 7); return 'pe', 'post Octavam Epiphaniæ', 1 + (d - sun1).days // 7 if d >= sun1 else 0, False
    if d < dd(-46): return 'sept', ['Septuagesimæ', 'Sexagesimæ', 'Quinquagesimæ'][(d - dd(-63)).days // 7], 0, False
    if d < dd(-42): return 'cin', 'post Cineres', 0, False
    if d < dd(-14): return 'quad', 'Quadragesimæ', 1 + (d - dd(-42)).days // 7, False
    if d < dd(-3): return 'pass', ['in Passione', 'in Ramis Palmarum'][(d - dd(-14)).days // 7], 0, False
    if d < dd(7): return 'tri', None, 0, True
    if d < dd(39): return 'pasch', 'post Pascha', (d - dd(7)).days // 7, False
    if d < dd(68): return 'pent', None, 0, True
    sun1 = dd(70); return 'pt', 'post Octavam Trinitatis', 0 if d < sun1 else 1 + (d - sun1).days // 7, False
def title(d, s, wk, n):
    w = (d.weekday() + 1) % 7
    if s == 'adv': base = 'Hebdomadam %s Adventus' % ROM[n]; sun = 'Dominica %s Adventus' % ROM[n]
    elif s in ('pe', 'pt'): base = 'Hebdomadam %s %s' % (ROM[n], wk) if n else wk; sun = 'Dominica %s %s' % (ROM[n], wk)
    elif s == 'sept': sun = 'Dominica in ' + wk.replace('æ', 'a'); base = 'Hebdomadam ' + wk
    elif s == 'cin': return (FER[d.weekday()] if w else '') + ' post Cineres'
    elif s == 'quad': sun = 'Dominica %s in Quadragesima' % ROM[n]; base = 'Hebdomadam %s Quadragesimæ' % ROM[n]
    elif s == 'pass': sun = 'Dominica ' + wk; base = 'Hebdomadam ' + ('Passionis' if wk == 'in Passione' else 'Majorem')
    elif s == 'pasch': sun = 'Dominica in Albis' if n == 0 else 'Dominica %s post Octavam Paschæ' % ROM[n]; base = 'Hebdomadam %s post Octavam Paschæ' % ROM[n] if n else 'Hebdomadam in Albis'
    else: return ''
    if w == 0: return sun
    return '%s infra %s' % (FER[d.weekday()], base)

# ---------- the Hours ----------
LIB = {'mat_incipit': 'f6e9c602cd', 'incipit': '1cd0d177c3', 'conclusio': 'b1197cf6e2', 'compl_incipit': '36189bfff7', 'compl_lectio': '15ad8f25a1',
       'compl_conf': '0516270dcd', 'compl_deus': '35d01ad901', 'compl_oratio': '690c2baea0', 'compl_concl': 'e5045c9ece', 'compl_salve': '54ef816215',
       'pretiosa': '31b1e06fb7', 'pret2': '41aa67ac4c', 'regula': 'a92d9fb405'}
# the fixed parts of the Hours read by eye on the 1909 Breviary (fix/ordinarium1909.json; Joseph 10 Dec 2026: never the 1954 library);
# a line may carry role flags ⟦…⟧ that js/office.js resolves (c choir, a alone, s priest or deacon, l not in sacred orders, f full rubrics)
ORD9 = json.load(open(os.path.join(HERE, 'fix', 'ordinarium1909.json'), encoding='utf-8'))['blocks']
ORDMAP9 = {'incipit': 'incipit', 'mat_incipit': 'mat_incipit', 'conclusio': 'conclusio', 'compl_incipit': 'compl_incipit', 'compl_lectio': 'compl_lectio',
           'compl_conf': 'compl_conf', 'compl_deus': 'compl_deus', 'compl_oratio': 'compl_oratio', 'compl_concl': 'compl_concl', 'compl_salve': 'compl_salve'}
def ordt9(key, tp=False):
    return ORD9[key]['la'].replace('{TP}', ' Allelúia.' if tp else '')
def tp_compl9(d):
    """'T. P. Allelúia.' at the Salve after Compline (p. 151): Easter day to the Friday after Pentecost (Paschaltide ends at None of
    the Saturday)"""
    k = (d - easter(d.year)).days; return 0 <= k <= 54
def ord_row(key, fix=None, tp=False):
    la = ordt9(key, tp)
    if fix: la = fix(la, 'la')
    return P9(la)
def ordl9(key): t = ordt9(key); return t, t
def lib_row(name, fix=None):
    if name in ORDMAP9: return ord_row(ORDMAP9[name], fix)
    la, en_ = L(LIB[name])
    if fix: la, en_ = fix(la, 'la'), fix(en_, 'en')
    return put(la, en_)
def laus(t, lang, s):
    """Laus tibi instead of Alleluia from Septuagesima to Holy Thursday"""
    if s in ('sept', 'cin', 'quad', 'pass'):
        return t.replace('<c>A</c>llelúia.', '<c>L</c>aus tibi Dómine, Rex ætérnæ glóriæ.').replace('<c>A</c>lleluia.', '<c>P</c>raise be to thee, O Lord, King of eternal glory.')
    return t
BEN = {0: ['Benedictióne perpétua benedícat nos Pater ætérnus.', 'Unigénitus Dei Fílius nos benedícere et adjuváre dignétur.', 'Spíritus Sancti grátia illumináre dignétur sensus et corda nostra.'],
       1: ['Deus Pater omnípotens sit nobis propítius et clemens.', 'Ad gáudia paradísi perdúcat nos misericórdia Christi.', 'Ignem sui amóris accéndat Deus in córdibus nostris.'],
       2: ['Evangélica léctio sit nobis salus et protéctio.', 'Divínum auxílium máneat semper nobíscum.', 'Ad societátem cívium supernórum perdúcat nos Rex Angelórum.']}
BEN_EN = {0: ['May the everlasting Father bless us with an everlasting blessing.', 'May the only-begotten Son of God vouchsafe to bless and help us.', 'May the grace of the Holy Spirit vouchsafe to enlighten our senses and hearts.'],
          1: ['May God the Father almighty be gracious and merciful unto us.', 'May the mercy of Christ bring us to the joys of paradise.', 'May God kindle in our hearts the fire of his love.'],
          2: ['May the Gospel reading be our salvation and protection.', 'May the divine assistance remain with us always.', 'May the King of Angels bring us to the fellowship of the citizens of heaven.']}
ROMN = ['', 'i', 'ii', 'iii', 'iv', 'v', 'vi', 'vii', 'viii', 'ix']
def resp_block(r, lang, last):
    a, b, vs = r['a'], r['b'], r['v']
    if r.get('ferial') and len(vs) > 1: vs = vs[-1:]; b2 = None
    if lang == 'en': a, b, vs = ant_en(a), ant_en(b), [ant_en(v) for v in vs]
    out = ['<r>℟.</r> %s * %s' % (a, b)]
    rep = ' '.join(b.split()[:3]).rstrip(',:;') + '.'
    for v in vs:
        out.append('<r>℣.</r> %s %s' % (v, '' if nb(v)[-12:] in nb(a + b) else rep))
    if r.get('gloria') and not r.get('ferial'):
        out.append(('<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. ' if lang == 'la' else '<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. ') + rep)
    return '\n'.join(out)
def day_lessons(d):
    ls = day_lessons0(d); ns = [x.get('n') for x in ls]
    return [] if len(ns) != len(set(ns)) else ls
def day_lessons0(d):
    return []     # Joseph 9 Dec 2026: lessons only from the eye-checked files (ov9 / lessons_mix9); the machine lessons are no longer read
def day_lessons0_old(d):
    k = tkey(d)
    if k and k in LES: return LES[k]
    ok = okey(d)
    return OFF.get(ok, {}).get('lessons', []) if ok else []
def sunday_resp_source(d):
    """the Sunday whose responsories ('historia') serve the week: this week's Sunday, else the nearest earlier one that has them"""
    for back in range(0, 8):
        x = d - datetime.timedelta(days=(d.weekday() + 1) % 7 + 7 * back)
        ls = day_lessons(x)
        if sum(1 for y in ls if 'resp' in y) >= 6: return ls
        if season(x)[0] != season(d)[0]: break
    return []
_CL = {}
def cut_lesson(t):
    """a lesson ends before the responsory, the next lesson or the next Hour (the OCR parse can run on, e.g. the third lesson
    into its responsory and Lauds); OCR words repaired as in clean_prayer"""
    if t in _CL: return _CL[t]
    import latdict as LD
    k = t
    m = re.search(r'\s(?:Ante Laudes|Ad Laudes|Ad Matutinum|Capitulum\.|Hymnus\.|In I+\. Nocturno|Super Psalm|Invitatorium|Dicátur Cánticum|Psalmi(?:,| et| de| ut)|Lectio [ivxj]+\.|'
                  r'\S{1,3}\.?\s?(?:j|ij|iij|iv|v|vj|vij|viij|ix)\.\s+[A-Z])', t)
    if m and m.start() > 80: t = t[:m.start()].rstrip()
    out = []
    for x in t.split():
        y = LD.fix_word(x)
        if y == x: y = ocr_word(x, LD)
        if y is not None: out.append(y)
    t = ' '.join(out); t = re.sub(r'\s+([;:,.?!])', r'\1', t)
    _CL[k] = t
    return t
def lessons_rows(d, ls, noc, sunday):
    rows = [put('<n>Pater noster secreto.</n>', '<n>Our Father silently.</n>')]
    hom = any(x.get('homily_head') for x in ls)
    for i, x in enumerate(ls):
        bi = (x['n'] - 1) % 3; bset = 2 if (sunday and noc == 2) or (not sunday and hom) else (noc if sunday else 0)
        if bset == 2 and not hom: b_la, b_en = 'Ille nos benedícat, qui sine fine vivit et regnat.', 'May he bless us who liveth and reigneth without end.'
        else: b_la, b_en = BEN[bset][bi], BEN_EN[bset][bi]
        la = ['<h>Lectio %s</h>' % ROMN[x['n']], *JUBE9, '<r>Benedictio.</r> ' + b_la, '<r>℟.</r> Amen.']
        en_ = ['<h>Lesson %d</h>' % x['n'], *JUBE9_EN, '<r>Blessing.</r> ' + b_en, '<r>℟.</r> Amen.']
        head = [h for h in x.get('head', []) if not h.startswith('Cap')]
        t = cut_lesson(x['la'])
        ok = 'verified' in str(x.get('src', '')) or machine_ok([t, x.get('gospel') or '']) and all(head_ok(h) for h in head + [x.get('homily_head') or ''])
        if ok and head: la.append('<r>%s</r>' % ' '.join(head))
        if ok and x.get('ref'): la.append('<r>%s</r>' % x['ref']); en_.append('<r>%s</r>' % x['ref'])
        if ok and x.get('gospel'):
            la.append('<c>%s</c>%s' % (x['gospel'][0], x['gospel'][1:])); en_.append(ant_en(x['gospel']) if en(x['gospel']) else x['gospel'])
            la.append('<r>%s</r>' % x['homily_head']); en_.append('<r>%s</r>' % x['homily_head'])
        if ok: la.append('<c>%s</c>%s' % (t[0], t[1:])); en_.append(x.get('en') or t)
        else: la.append('<n>Lectio (in præparatione).</n>'); en_.append('<n>Lesson (in preparation).</n>')
        if x.get('close') == 'haec' or (x.get('ref', '').startswith('Isa') and d.month == 12):
            la.append('Hæc dicit Dóminus Deus: Convertímini ad me, et salvi éritis.\n<r>℟.</r> Deo grátias.'); en_.append('Thus saith the Lord God: Be converted to me, and you shall be saved.\n<r>℟.</r> Thanks be to God.')
        else:
            la.append('Tu autem, Dómine, miserére nostri.\n<r>℟.</r> Deo grátias.'); en_.append('But thou, O Lord, have mercy on us.\n<r>℟.</r> Thanks be to God.')
        if x.get('resp') and not machine_ok([v for v in x['resp'].values() if isinstance(v, str)] + [v for v in x['resp'].get('v', []) if isinstance(v, str)]):
            la.append('\n<h>Responsorium %s</h>\n<n>Responsorium (in præparatione).</n>' % ROMN[x['n']]); en_.append('\n<h>Responsory</h>\n<n>Responsory (in preparation).</n>')
        elif x.get('resp'):
            la.append('\n<h>Responsorium %s</h>\n' % ROMN[x['n']] + resp_block(x['resp'], 'la', i == len(ls) - 1)); en_.append('\n<h>Responsory</h>\n' + resp_block(x['resp'], 'en', i == len(ls) - 1))
        rows.append(put('\n'.join(la), '\n'.join(en_)))
    return rows
def resp_text(r, lang):
    a, b, v = r; rep = b.split()[0].rstrip(',.:') + '.'
    if lang == 'la': return '<r>℟.</r> %s * %s\n<r>℣.</r> %s %s\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. %s\n\n' % (a, b, v, rep, rep)
    return '<r>℟.</r> %s * %s\n<r>℣.</r> %s\n\n' % (ant_en(a), ant_en(b), ant_en(v))
def week_oratio(d, s):
    if s != 'adv': return TP(d, 'oratio_week')
    return g9(VT9.get('adv%d-0' % season(d)[2]), 'oratio')
def six_before_vigil(d):
    if d.month != 12 or d.day < 17 or d.day > 23 or d.weekday() == 6: return False
    n = sum(1 for k in range(d.day + 1, 24) if datetime.date(d.year, 12, k).weekday() != 6)
    return n < 6
def chapter_hymn_row(cap, extra_head=('Capitulum Hymnus Versus', 'Chapter Hymn Verse'), resp=None):
    if not cap: return put('<h>Capitulum Hymnus Versus</h>\n' + PROPER['la'], '<h>Chapter Hymn Verse</h>\n' + PROPER['en'])
    ref, txt, hy, v, r = cap; hla, hen = hymn(hy)
    la = '<h>%s</h>\n<r>%s</r>\n<c>%s</c>%s\n<r>℟.</r> Deo grátias.\n\n%s<r>Hymnus</r>\n%s\n\n%s' % (extra_head[0], ref, txt[0], txt[1:], resp_text(resp, 'la') if resp else '', hla, VR([v, r], 'la'))
    e = en(txt); e = e if e else txt
    en_ = '<h>%s</h>\n<r>%s</r>\n<c>%s</c>%s\n<r>℟.</r> Thanks be to God.\n\n%s<r>Hymn</r>\n%s\n\n%s' % (extra_head[1], ref, e[0], e[1:], resp_text(resp, 'en') if resp else '', hen or hla, VR([v, r], 'en'))
    return put(la, en_)
def gospel_row(which, ant):
    num, h = (231, ('Canticum: Benedictus', 'Canticle: Benedictus')) if which == 'b' else (232, ('Canticum: Magnificat', 'Canticle: Magnificat')) if which == 'm' else (233, ('Canticum: Nunc dimittis', 'Canticle: Nunc dimittis'))
    return psalm_rows([[num]], [ant], head=h)[0]
DV9L = '⟦s⟧<r>℣.</r> Dóminus vobíscum.\n⟦s⟧<r>℟.</r> Et cum spíritu tuo.\n⟦l⟧<r>℣.</r> Dómine exáudi oratiónem meam.\n⟦l⟧<r>℟.</r> Et clamor meus ad te véniat.\n'
DV9E = '⟦s⟧<r>℣.</r> The Lord be with you.\n⟦s⟧<r>℟.</r> And with thy spirit.\n⟦l⟧<r>℣.</r> O Lord, hear my prayer.\n⟦l⟧<r>℟.</r> And let my cry come unto thee.\n'
def oratio_row(ferial_preces=False, text=None):
    la = '<h>Oratio</h>\n'; en_ = '<h>Prayer</h>\n'
    if ferial_preces:
        la += '<n>Preces feriales:</n>\n<c>K</c>ýrie, eléison. Christe, eléison. Kýrie, eléison.\n<n>Pater noster secreto.</n>\n<r>℣.</r> Et ne nos indúcas in tentatiónem.\n<r>℟.</r> Sed líbera nos a malo.\n'
        en_ += '<n>Ferial preces:</n>\n<c>L</c>ord, have mercy. Christ, have mercy. Lord, have mercy.\n<n>Our Father silently.</n>\n<r>℣.</r> And lead us not into temptation.\n<r>℟.</r> But deliver us from evil.\n'
    if text:
        la += DV9L + '<c>O</c>rémus.\n<c>%s</c>%s\n<r>℟.</r> Amen.' % (text[0], text[1:])
        e = en(text); en_ += DV9E + '<c>L</c>et us pray.\n%s\n<r>℟.</r> Amen.' % (e or text)
        return put(la, en_)
    la += DV9L + '<c>O</c>rémus.\n' + PROPER['la']
    en_ += DV9E + '<c>L</c>et us pray.\n' + PROPER['en']
    return put(la, en_)
def bvmoct9(d):
    """a Sunday 'de ea' within a simple octave of Our Lady (a solemn one counts as simple in Advent and from Septuagesima to Easter, § XXII n. 5, vol. 1 p. xlix, pdf 55) has no other Memoria of her:
    § XXXII n. 8 (p. lxj, pdf 67) 'Exceptis Dominicis infra Octavas Simplices beatæ Virginis'; Ordos 1884, 1890, 1913, 14 Dec.: 'In L. m. oct.' (vol. 1 pdf 67)"""
    return any(0 < (d - O['bd']).days < 7 and re.search(r'B\. ?M(?:aríæ|\.)', O['base']) and not re.search(r'Sponsi|Patris|Matris', O['base']) for O in octaves9(d.year))
def memoria_row(hour, s):
    rows = []
    if s == 'pasch':
        m = P['MEM_CRUCIS']; a = m[hour][0]
        rows.append(put('<h>Memoria de Cruce</h>\n<r>Ant.</r> %s\n%s\n<c>O</c>rémus.\n<c>%s</c>%s' % (a, VR(m['v'], 'la'), m['oratio'][0], m['oratio'][1:]),
                        '<h>Commemoration of the Cross</h>\n<r>Ant.</r> %s\n%s\n<c>L</c>et us pray.\n%s' % (ant_en(a), VR(m['v'], 'en'), ant_en(m['oratio']))))
    m = P['MEM_BVM']; a, v, r = m[hour]
    if s == 'pasch': v, r = alla9(v), alla9(r)      # 'T. P. Allelúia' (vol. 1 pp. 22-23, 130, pdf 108-109, 216)
    rows.append(put('<h>Memoria de Beata Maria</h>\n<r>Ant.</r> %s%s\n%s\n<c>O</c>rémus.\n<c>%s</c>%s' % (a, ' Allelúia.' if s == 'pasch' else '', VR([v, r], 'la'), m['oratio'][0], m['oratio'][1:]),
                    '<h>Commemoration of Our Lady</h>\n<r>Ant.</r> %s\n%s\n<c>L</c>et us pray.\n%s' % (ant_en(a), VR([v, r], 'en'), ant_en(m['oratio']))))
    return rows
def sv(dct, s, default=None):
    """seasonal value: s, or the per-annum group"""
    if s in dct: return dct[s]
    if s in ('pe', 'sept', 'pt', 'cin') and 'pa' in dct: return dct['pa']
    if s == 'cin' and 'sept' in dct: return dct['sept']
    if s in ('sept', 'cin') and 'pe' in dct: return dct['pe']
    return default
def matins(d, s, w):
    rows = [put('<h>Ante Matutinum</h>\n<n>Pater noster et Credo in Deum secreto.</n>', '<h>Before Matins</h>\n<n>Our Father and the Apostles\' Creed silently.</n>'),
            lib_row('mat_incipit', lambda t, l: laus(t, l, s))]
    X9 = ov9(d) if season(d)[0] in OV9_SEASONS else {}; M9 = X9.get('mat') or {}; pref9(d)
    iv9 = M9.get('invit'); iv9 = res9(iv9, 'ant') if iv9 and isref9(iv9) else iv9
    inv = iv9 or TP(d, 'invit') or (P['INVIT'][str(w)] if s in ('pe', 'sept', 'pt') else None)
    pa_ = s == 'pass'; rows.append(lat9(invit_row(inv, w, pa_, key9(d) == 'pass2-0')) if iv9 else invit_row(inv, w, pa_))
    hy = sv(P['HYMN_MAT'], s); hy9 = hy9t(M9.get('hymn')) if M9.get('hymn') else None
    if hy9: rows.append(hyrow9(hy9))
    else: rows.append(put('<h>Hymnus</h>\n' + (hymn(hy)[0] if hy else PROPER['la']), '<h>Hymn</h>\n' + ((hymn(hy)[1] or hymn(hy)[0]) if hy else PROPER['en'])))
    if w == 0 and s == 'pasch' and X9: return rows + pasch_sun_mat9(d, X9)
    if w == 0:
        for ni, noc in enumerate(P['SUN_MAT']):
            a = noc['ant'].get('pt' if s == 'pt' else 'pe' if s in ('pe', 'sept', 'cin', 'quad') else s)
            head = ('In %s Nocturno' % ['I', 'II', 'III'][ni], '%s Nocturn' % ['First', 'Second', 'Third'][ni])
            if s == 'pasch': a = None
            na9 = g9(M9, 'nants', ni)
            if isinstance(na9, list) and len(na9) == 1 and na9[0] and not (a and re.search(r'\bpag\. \d+\.?$', na9[0])): a = [res9(na9[0], 'ant') or na9[0]]      # a cue ('Aña Magíster dicit., pag. 15.', vol. 1 p. 402, pdf 488) is the psalter's own antiphon of the season (p. 15, pdf 101)
            elif isinstance(na9, list) and len(na9) == len(noc['groups']) and all(na9): a = na9
            if a and len(a) == 1: rows += psalm_rows(noc['groups'], None, head, single=a[0])
            else: rows += psalm_rows(noc['groups'], a or [None] * len(noc['groups']), head)
            v = sv(noc['v'], s) if s != 'cin' else noc['v']['pa']
            v9 = res9(g9(M9, 'nvr', ni), 'vr') if g9(M9, 'nvr', ni) else None
            rows.append(P9(VR(v9, 'la')) if v9 else vr_row(v) if v else put(PROPER['la'], PROPER['en']))
            ls = day_lessons(d); ns = [3 * ni + 1, 3 * ni + 2, 3 * ni + 3]
            if any(str(n) in (M9.get('lessons') or {}) or str(n) in (M9.get('resp') or {}) for n in ns):
                rows += lessons_mix9(d, M9, [x for x in ls if 3 * ni < x['n'] <= 3 * ni + 3], ns, ni, True)
            elif ls: rows += lessons_rows(d, [x for x in ls if 3 * ni < x['n'] <= 3 * ni + 3], ni, True)
            else: rows.append(note_row('Lectiones et Responsoria de Proprio de Tempore (in præparatione).', 'Lessons and responsories from the Proper of Time (in preparation).'))
        if s not in ('adv', 'sept', 'cin', 'quad', 'pass'):
            rows.append(put('<h>Te Deum</h>\n<r>%s</r>\n%s' % (pstitle(0, 'la') if False else 'Canticum SS. Ambrosii et Augustini', TEDEUM[0]), '<h>Te Deum</h>\n%s' % TEDEUM[1]))
    else:
        groups, ants, v = P['FER_MAT'][str(w)]
        ok = s in ('pe', 'sept', 'cin', 'quad', 'pass', 'pt', 'adv')
        rows += psalm_rows(groups, ants if ok else [None] * 6, ('In Nocturno', 'Nocturn'))
        if s in P['FER_MAT_V']: v = P['FER_MAT_V'][s][(w - 1) % 3]
        v9 = res9(g9(M9, 'nvr', 0), 'vr') if g9(M9, 'nvr', 0) else None
        rows.append(P9(VR(v9, 'la')) if v9 else vr_row(v) if ok else put(PROPER['la'], PROPER['en']))
        ls = day_lessons(d)
        if any(str(n) in (M9.get('lessons') or {}) or str(n) in (M9.get('resp') or {}) for n in (1, 2, 3)):
            sun = sunday_resp_source(d)
            if ls and not any('resp' in x for x in ls) and sun:
                noc = {1: 0, 4: 0, 2: 1, 5: 1, 3: 2, 6: 2}[w]
                ls = [dict(x, resp=dict(sun[3 * noc + i]['resp'], ferial=(noc == 0 and i == 0))) if 3 * noc + i < len(sun) and 'resp' in sun[3 * noc + i] else x for i, x in enumerate(ls)]
            rows += lessons_mix9(d, M9, ls, [1, 2, 3], 0, False)
        elif ls:
            sun = sunday_resp_source(d)
            if not any('resp' in x for x in ls) and sun:      # 'Responsoria Historiæ Dominicalis … secundum ordinem Nocturnorum'
                noc = {1: 0, 4: 0, 2: 1, 5: 1, 3: 2, 6: 2}[w]
                ls = [dict(x, resp=dict(sun[3 * noc + i]['resp'], ferial=(noc == 0 and i == 0))) if 3 * noc + i < len(sun) and 'resp' in sun[3 * noc + i] else x for i, x in enumerate(ls)]
            rows += lessons_rows(d, ls, 0, False)
        else: rows.append(note_row('Tres Lectiones cum Responsoriis de Proprio de Tempore (in præparatione).', 'Three lessons with responsories from the Proper of Time (in preparation).'))
    return rows
def invit_row(ant, w, passio=False, stop=False):
    """passio: 'Non dicatur Glória Patri sed post ultimum Versum bis ex integro repetatur Invitatorium' (Passion Sunday, vol. 1 p. 402, pdf 488; Mon-Wed of Holy Week,
    pp. 419, 421, 423, pdf 505, 507, 509). stop, Palm Sunday: 'Dicto ultimo Versu Psalmi Venite exsultémus. usque ad verba Semper hi errant corde. inclusive, prætermisso
    Glória Patri., bis ex integro repetatur Invitatorium' (p. 412, pdf 498)"""
    if not ant: return put('<h>Invitatorium</h>\n' + PROPER['la'], '<h>Invitatory</h>\n' + PROPER['en'])
    full = ant; half = ant.split('* ')[-1]
    # The first verse. The words that are the Invitatory itself are not said again in the Psalm: 'Veníte, exsultémus Dómino : * Jubilémus Deo salutári nostro. Quo dicto, sequitur ℣. Præoccupémus'
    # (Sundays per annum, vol. 1 p. 1, pdf 87); 'Veníte, * Exsultémus Dómino. Quo dicto, sequitur in Psalmo ℣. Jubilémus Deo salutári nostro. etc.' (Monday, p. 47, pdf 133);
    # Tuesday ('Jubilémus Deo * Salutári nostro.', p. 61, pdf 147) in the same way. 'Præoccupémus fáciem Dómini, * Et in psalmis jubilémus ei' (Septuagesima to Quinquagesima, p. 331, pdf 417):
    # 'VENITE exsultémus Dómino : jubilémus Deo salutári nostro. Dicto salutári nostro, resumitur Invitatorium'. Every other Invitatory: the whole verse.
    k_ = nb(ant)
    first = {'veniteexsultemusdominoiubilemusdeosalutarinostro': 'Præoccupémus fáciem ejus in confessióne, et in psalmis jubilémus ei.',
             'veniteexsultemusdomino': 'Jubilémus Deo salutári nostro: præoccupémus fáciem ejus in confessióne, et in psalmis jubilémus ei.',
             'iubilemusdeosalutarinostro': 'Præoccupémus fáciem ejus in confessióne, et in psalmis jubilémus ei.',
             'praeoccupemusfaciemdominietinpsalmisiubilemusei': 'Veníte, exsultémus Dómino: jubilémus Deo salutári nostro.'}.get(k_, 'Veníte, exsultémus Dómino: jubilémus Deo salutári nostro: præoccupémus fáciem ejus in confessióne, et in psalmis jubilémus ei.')
    vs = [first, 'Quóniam Deus magnus Dóminus, et Rex magnus super omnes deos: quóniam non repéllet Dóminus plebem suam: quia in manu ejus sunt omnes fines terræ, et altitúdines móntium ipse cónspicit.',
          'Quóniam ipsíus est mare, et ipse fecit illud, et áridam fundavérunt manus ejus: <n>(genuflectitur)</n> veníte adorémus, et procidámus ante Deum: plorémus coram Dómino, qui fecit nos: quia ipse est Dóminus Deus noster: nos autem pópulus ejus, et oves páscuæ ejus.',
          'Hódie, si vocem ejus audiéritis, nolíte obduráre corda vestra, sicut in exacerbatióne secúndum diem tentatiónis in desérto: ubi tentavérunt me patres vestri, probavérunt, et vidérunt ópera mea.',
          'Quadragínta annis próximus fui generatióni huic, et dixi: Semper hi errant corde: ipsi vero non cognovérunt vias meas: quibus jurávi in ira mea: Si introíbunt in réquiem meam.']
    # 'Quóniam Deus magnus Dóminus, * Et Rex magnus super omnes deos' (II Lent, p. 371, pdf 457): after the first verse and the Invitatory, 'Quo dicto sequitur : ℣. Quóniam non repéllet'
    if k_ == 'quoniamdeusmagnusdominusetrexmagnussuperomnesdeos': vs[1] = 'Q' + vs[1].split(' super omnes deos: q')[1]
    # 'Hódie si vocem Dómini audiéritis, * Nolíte obduráre corda vestra' (Passion Sunday, p. 402, pdf 488): 'Quo dicto sequitur : ℣. Sicut in exacerbatióne'
    if k_ == 'hodiesivocemdominiaudieritisnoliteobdurarecordavestra': vs[3] = 'S' + vs[3].split(' corda vestra, s')[1]
    if stop: vs[-1] = vs[-1].split(' ipsi vero')[0].rstrip(':') + '.'
    out = ['<h>Invitatorium</h>', '<r>Ant.</r> ' + full]
    for i, v in enumerate(vs):
        out += ['<r>℣.</r> ' + v, '<r>Ant.</r> ' + (full if i % 2 == 0 else half)]
    if passio: out += ['<r>Ant.</r> ' + full]      # the last verse is already followed by the whole Invitatory: said a second time
    else: out += [GP['la'].split('\n')[0].replace(' * ', ' ') + ' ' + GP['la'].split('\n')[1].replace('<r>℟.</r> ', '').replace(' * ', ' '),      # no asterisks here (vol. 1 p. 2, pdf 88)
                  '<r>Ant.</r> ' + half, '<r>Ant.</r> ' + full]
    # once whole before the first verse: 'Invitatorium. Veníte, exsultémus Dómino : * Jubilémus Deo salutári nostro. Quo dicto sequitur ℣. Præoccupémus ... Deinde repetitur : Veníte' (vol. 1 p. 1, pdf 87);
    # 'primo semel dicitur Invitatorium integrum, deinde primus Versus Psalmi, et iterum totum Invitatorium' (Cæremoniale 1869, n. 225)
    la = '\n'.join(out[:2] + ['<n>Quo dicto, séquitur:</n>'] + out[2:])
    e = ant_en(full)
    en_ = '<h>Invitatory</h>\n<r>Ant.</r> %s\n<n>Psalm 94 (Venite), the antiphon repeated after each verse, whole or in part, as in the Latin.</n>' % e
    return put(la, en_)
def lauds(d, s, w):
    va = P['V_ANTE_LAUDES']; v = va.get(s) or (va['sun_pa'] if w == 0 else va['fer_pa'])
    if s in ('sept', 'cin') and w == 0: v = va['sun_pa']
    inc_la, inc_en = ordl9('incipit_laud')
    X9 = ov9(d) if s in OV9_SEASONS else {}; La9 = X9.get('laud') or {}; pref9(d)
    al9 = res9(X9.get('al') or g9(X9, 'mat', 'al'), 'vr') if (X9.get('al') or g9(X9, 'mat', 'al')) else None
    if al9 and nb(al9[0] + al9[1]) == nb(v[0] + v[1]): al9 = None     # the psalter's versicle: kept with its English
    if al9: rows = [P9(laus(inc_la.replace('<h>Incipit</h>\n', '<h>Incipit</h>\n' + VR(al9, 'la') + '\n'), 'la', s))]
    else: rows = [put(laus(inc_la.replace('<h>Incipit</h>\n', '<h>Incipit</h>\n' + VR(v, 'la') + '\n'), 'la', s), laus(inc_en.replace('<h>Start</h>\n', '<h>Start</h>\n' + VR(v, 'en') + '\n'), 'en', s))]
    a9 = La9.get('ants') if isinstance(La9.get('ants'), list) and len(La9['ants']) == 5 else None; a1 = res9(La9.get('ant'), 'ant') if La9.get('ant') else None
    if w == 0:
        groups = P['LAUDS_SUN_SEPT'] if s in ('sept', 'quad', 'pass') else P['LAUDS_SUN']
        a = P['LAUDS_SUN_ANT'].get(s); la5 = a9 or (TP(d, 'laudes') if not a1 else None)
        if a1: a = a1
        rows += psalm_rows(groups, la5, single=None) if la5 else psalm_rows(groups, None if a else [None] * 5, single=a)
        cap = sv(P['CAP']['laud_sun'], s)
    else:
        groups, ants = P['LAUDS_FER'][str(w)]
        if six_before_vigil(d): ants = g9(VT9.get('adv-six'), 'ants', str(w)) or [None] * 5
        if a9 and len(groups) == 5: ants = a9
        if s == 'pasch': groups = P['LAUDS_SUN']; rows += psalm_rows(groups, None, single=a1 or 'Allelúia, allelúia.')
        elif a1 and not a9: rows += psalm_rows(groups, None, single=a1)
        else: rows += psalm_rows(groups, ants)
        cap = sv(P['CAP']['laud_fer'], s)
    rows.append(capmix9(cap, La9) or chapter_hymn_row(cap))
    b = res9(La9.get('bened'), 'ant') or TP(d, 'bened') or (P['BENED_FER'].get(str(w)) if w and s in ('pe', 'pt') else None)
    rows.append(gospel_row('b', b))
    o9 = res9(La9.get('oratio') or X9.get('oratio'), 'or') if (La9.get('oratio') or X9.get('oratio')) else None
    rows.append(oratio_row(ferial_preces=bool(w) and s != 'pasch', text=o9 or TP(d, 'oratio_laudes') or week_oratio(d, s)))
    rows += comms_ord9(La9.get('commem'), s, w)
    # Rubr. gen. § XXXII n. 8 (vol. 1 p. lxj): 'in omnibus Dominicis per totum annum, quando de Dominica agitur, fit Memoria de beata
    # Virgine in Laudibus per Antiphonam SUB TUUM PRÆSIDIUM' - Lent and Passiontide too (Ordo 1913, 23 Feb, 9 and 16 Mar: 'In L. m. B. V. M.')
    if w == 0 and s in ('adv', 'pe', 'pt', 'sept', 'quad', 'pass', 'pasch') and not bvmoct9(d): rows += memoria_row('Laudes', s)
    elif w and s == 'pasch': rows += memoria_row('Laudes', s)[:1]
    if (d - easter(d.year)).days == 7: rows = rows[:-1]      # Low Sunday: 'in Laudibus Dominicæ in Albis, excepta Memoria de Cruce' (Cæremoniale 1869, n. 153 D); its page prints that alone (vol. 1 p. 507, pdf 593); Ordos 1884, 1890, 1913, 1916: 'In L. m. Cruc.'
    rows.append(lib_row('conclusio'))
    return rows
# U+2063 after '℟.br.' = 'Non repetatur': the short responsory is not begun again after the cantor (finish09.py, cell). Terce, Sext and None from
# Septuagesima to Palm Sunday: 'Non repetatur ℟. (et sic in aliis ℟℟. quæ ad Tertiam, Sextam et Nonam deinceps notabuntur in Dominicis usque ad Dominicam in Ramis
# palmarum inclusive), sed immediate sequitur ℣.' (vol. 1 p. 336, pdf 422); the weekdays of Lent say 'Responsorium ... Dominicæ' (p. 39, pdf 125), those of Passiontide
# have it so printed (p. 40, pdf 126: '* Et de manu canis únicam meam. ℣. Salva me ... Et de manu. ℟. Erue a frámea'); Compline's In pace, p. 152 (pdf 238)
NR9 = '\u2063'
def nonrep9(rows, s, w):
    if not (s in ('quad', 'pass') or s == 'sept' and w == 0): return rows
    return [put(*(COMMON[k].replace('<r>℟.br.</r> ', '<r>℟.br.</r>%s ' % NR9) for k in r)) if '<r>℟.br.</r> ' in COMMON.get(r[0], '') else r for r in rows]
def little(d, s, w, hour):
    r = little_(d, s, w, hour); return r if hour == 'Prima' else nonrep9(r, s, w)
def little_(d, s, w, hour):
    rows = [ord_row('incipit_prime' if hour == 'Prima' else 'incipit', lambda t, l: laus(t, l, s))]
    hla, hen = hymn(P['HOUR_HYMN'][hour])
    if s == 'pasch' and dox9(d): rows.append(hyrow9(swap9(hla, dox9(d))))      # the two Paschal strophes (dox9)
    else: rows.append(put('<h>Hymnus</h>\n' + hla, '<h>Hymn</h>\n' + (hen or hla)))
    sa = sv(P['HOUR_ANT'][hour], s) if s != 'cin' else P['HOUR_ANT'][hour]['pe']
    a = sa[0 if w == 0 else 1] if sa else None
    la5 = TP(d, 'laudes') if w == 0 else None
    X9 = ov9(d) if s in OV9_SEASONS else {}; H9_ = X9.get(HSEC9[hour]) or {}
    a5_9 = g9(X9, 'laud', 'ants') if w == 0 and isinstance(g9(X9, 'laud', 'ants'), list) and len(g9(X9, 'laud', 'ants')) == 5 else None
    if a5_9: la5 = a5_9
    if la5: a = la5[{'Prima': 0, 'Tertia': 1, 'Sexta': 2, 'Nona': 4}[hour]]
    if H9_.get('ant'): a = res9(H9_['ant'], 'ant') or a
    if hour == 'Prima':
        groups = P['PRIME_PS_SUN_SEPT'] if (w == 0 and s in ('sept', 'quad', 'pass')) else P['PRIME_PS']
        if w == 0 and s not in ('sept', 'quad', 'pass'): groups = groups + [[234]]
        if w == 0 and s in ('sept', 'quad', 'pass'): groups = groups + [[234]]
    else: groups = P['HOUR_PS'][hour]
    rows += psalm_rows(groups, None, single=a) if a else psalm_rows(groups, [None] + [False] * (len(groups) - 1))
    if hour == 'Prima':
        sun_cap = w == 0     # p. 31: Regi sæculórum on Sundays and feasts, Pacem et veritátem on ferias (Paschaltide too)
        cap = ('1. Tim. 1.', 'Regi sæculórum immortáli, et invisíbili, soli Deo honor et glória in sæcula sæculórum. Amen.') if sun_cap else ('Zach. 8.', 'Pacem et veritátem dilígite, ait Dóminus omnípotens.')
        js = s not in ('pass',)
        la = '<h>Capitulum Responsorium Versus</h>\n<r>%s</r>\n<c>%s</c>%s\n<r>℟.</r> Deo grátias.\n\n' % (cap[0], cap[1][0], cap[1][1:])
        tpp = js and alle9(d) and (d - easter(d.year)).days >= 7     # Paschaltide (vol. 1 pdf 593): '℟. Jesu Christe Fili Dei vivi miserére nobis, * Allelúia, allelúia. ... ℣. Exsúrge Dómine, ádjuva nos, allelúia.'
        if tpp: la += '<r>℟.br.</r> Jesu Christe Fili Dei vivi miserére nobis, * Allelúia, allelúia. Jesu Christe.\n<r>℣.</r> %s Allelúia, allelúia.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. Jesu Christe.\n\n' % (prime_v9(d) or 'Qui sedes ad déxteram Patris.')
        elif js: la += '<r>℟.br.</r> Jesu Christe Fili Dei vivi * Miserére nobis. Jesu Christe.\n<r>℣.</r> %s Miserére nobis.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. Jesu Christe.\n\n' % ('Qui ventúrus es in mundum.' if s == 'adv' else 'Qui sedes ad déxteram Patris.')
        la += '<r>℣.</r> Exsúrge Dómine ádjuva nos, allelúia.\n<r>℟.</r> Et líbera nos propter nomen tuum, allelúia.' if tpp else '<r>℣.</r> Exsúrge Dómine ádjuva nos.\n<r>℟.</r> Et líbera nos propter nomen tuum.'
        e1 = en(cap[1]) or cap[1]
        en_ = '<h>Chapter Responsory Verse</h>\n<r>%s</r>\n%s\n<r>℟.</r> Thanks be to God.\n\n' % (cap[0], e1)
        if tpp: en_ += '<r>℟.br.</r> Jesus Christ, Son of the living God, have mercy on us, * Alleluia, alleluia. Jesus Christ.\n<r>℣.</r> %s Alleluia, alleluia.\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. Jesus Christ.\n\n' % {'Qui surrexísti a mórtuis.': 'Who didst rise from the dead.', 'Qui scandis supra sídera.': 'Who dost ascend above the stars.'}.get(prime_v9(d) or '', 'Who sittest at the right hand of the Father.')
        elif js: en_ += '<r>℟.br.</r> Jesus Christ, Son of the living God, * Have mercy on us. Jesus Christ.\n<r>℣.</r> Who sittest at the right hand of the Father. Have mercy on us.\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. Jesus Christ.\n\n'
        en_ += '<r>℣.</r> Arise, O Lord, help us, alleluia.\n<r>℟.</r> And deliver us for thy name\'s sake, alleluia.' if tpp else '<r>℣.</r> Arise, O Lord, help us.\n<r>℟.</r> And deliver us for thy name\'s sake.'
        rows.append(put(la, en_))
        rows += prime_tail9(sun_cap)
        return rows
    hc = P['HOUR_CAP'][hour]; c = hc.get(s) or (hc['sun_pa'] if w == 0 else hc['fer_pa'])
    if s == 'cin': c = hc['fer_pa'] if w else hc['sun_pa']
    same9 = c[2] is not None and not H9_.get('resp') and (not H9_.get('cap') or nb((res9(H9_['cap'], 'cap') or ('', ''))[1]) == nb(c[1])) \
        and (not H9_.get('vr') or nb(''.join(res9(H9_['vr'], 'vr') or ('', ''))) == nb(c[5] + c[6]))
    if any(H9_.get(k) for k in ('cap', 'resp', 'vr')) and not same9:     # the pieces read by eye, the rest of the psalter (Latin only)
        c9 = res9(H9_['cap'], 'cap') if H9_.get('cap') else (c[0], c[1])
        r9 = rbr9(H9_['resp']) if isinstance(H9_.get('resp'), list) else None
        v9 = res9(H9_['vr'], 'vr') if H9_.get('vr') else (c[5], c[6]) if c[2] is not None else None
        if r9 is None and c[2] is not None:
            r1, r2, rv = c[2], c[3], c[4]; gl = '' if s == 'pass' else '\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. %s' % r1.rstrip(',:')
            r9 = ('<r>℟.br.</r> %s * %s %s' % (r1, r2, r1.rstrip(',:') if s not in ('quad', 'pass') else '')).rstrip() + '\n<r>℣.</r> %s %s%s' % (rv, r2.split()[0].rstrip(',.:') + '.', gl)
        rows.append(P9('<h>Capitulum Responsorium Versus</h>\n' + ('<r>%s</r>\n%s\n<r>℟.</r> Deo grátias.' % (c9[0], cf9(c9[1])) if c9 else ph9('Capitulum')) + '\n\n' + (r9 or ph9('Responsorium breve')) + '\n\n' + (VR(v9, 'la') if v9 else ph9('Versus'))))
        rows.append(oratio_row(ferial_preces=bool(w) and s != 'pasch', text=week_oratio(d, s)))
        rows.append(lib_row('conclusio'))
        return rows
    ref, txt = c[0], c[1]; e = en(txt) or txt
    la = '<h>Capitulum Responsorium Versus</h>\n<r>%s</r>\n<c>%s</c>%s\n<r>℟.</r> Deo grátias.\n\n' % (ref, txt[0], txt[1:]); en_ = '<h>Chapter Responsory Verse</h>\n<r>%s</r>\n%s\n<r>℟.</r> Thanks be to God.\n\n' % (ref, e)
    if c[2] is None:
        la += PROPER['la'].replace('De Proprio de Tempore', 'Responsorium breve et Versus de Dominica'); en_ += PROPER['en']
    else:
        r1, r2, rv, v, r = c[2:]; inc = r1.split()[0].rstrip(',:')
        gl = '' if s == 'pass' else '\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. %s' % r1.rstrip(',:')
        la += ('<r>℟.br.</r> %s * %s %s' % (r1, r2, r1.rstrip(',:') if s not in ('quad', 'pass') else '')).rstrip() + '\n<r>℣.</r> %s %s%s\n\n%s' % (rv, r2.split()[0].rstrip(',.:') + '.', gl, VR([v, r], 'la'))
        en_ += '<r>℟.br.</r> %s * %s\n<r>℣.</r> %s\n\n%s' % (ant_en(r1 + ' ' + r2), '', ant_en(rv), VR([v, r], 'en'))
    rows.append(put(la, en_))
    rows.append(oratio_row(ferial_preces=bool(w) and s != 'pasch', text=week_oratio(d, s)))
    rows.append(lib_row('conclusio'))
    return rows
def vespers(d, s, w):
    if tkey(d) == 'pre-adv': s = 'adv'
    rows = [lib_row('incipit', lambda t, l: laus(t, l, s))]
    groups, ants = P['VESP'][str(w)]
    dn = d + datetime.timedelta(days=1)
    V9 = {}
    hw3_ = (d - easter(d.year)).days == -4      # Wednesday of Holy Week, 'AD VESPERAS. ... nec fiant Prostrationes ... Non dicantur Preces ... Oratio. Réspice ... Non fiat aliqua Memoria.' (vol. 1 pp. 425-426, pdf 511-512)
    if s in OV9_SEASONS and (w != 6 or season(dn)[0] in OV9_SEASONS) and not (w == 6 and feastwins9(dn)) and not (w != 6 and feastwins9(d)):
        pref9(dn if w == 6 else d)
        V9 = sat_v1_9(d) if w == 6 else dict((ov9(d).get('v2') or {}), _oratio=ov9(d).get('oratio'))
    a9 = res9(V9.get('ant'), 'ant') if V9.get('ant') else None
    if a9: rows += psalm_rows(groups, None, single=a9)
    elif s == 'pasch': rows += psalm_rows(groups, None, single=P['VESP_PASCH_ANT'].get(str(w), P['VESP_PASCH_ANT']['fer']))
    elif w == 0 and s not in ('pe', 'sept', 'pt', 'quad', 'pass', 'cin', 'adv'): rows += psalm_rows(groups, [None] * 5)
    else: rows += psalm_rows(groups, ants)
    key = 'vesp_sun' if w == 0 else 'vesp_sat' if w == 6 else 'vesp_fer'
    rows.append(capmix9(sv(P['CAP'][key], s), V9) or chapter_hymn_row(sv(P['CAP'][key], s), resp=TP(d, 'vesp_r')))
    m = res9(V9.get('magn'), 'ant') or TP(d, 'magn')
    if s == 'adv' and d.month == 12 and d.day >= 17: m = g9(VT9.get('adv-oant'), 'ants', str(d.day))
    if s in ('pe', 'pt') and 1 <= w <= 5 and not m: m = P['MAGN_FER'][str(w)]
    if s == 'pe' and w == 6: m = P['MAGN_SAT_PE']
    rows.append(gospel_row('m', m))
    rows.append(oratio_row(ferial_preces=1 <= w <= 5 and not hw3_ and s not in ('pasch',) and not (s == 'adv' and d.month == 12 and d.day >= 17),
                           text=res9(V9.get('oratio') or V9.get('_oratio'), 'or') or TP(d, 'oratio_vesp') or (week_oratio(d, s) if w != 6 else None)))
    rows += comms_ord9(V9.get('commem'), s, w)
    # § XXXII n. 8: 'In Vesperis per Antiphonam REGALI EX PROGENIE' on every Sunday de ea (Ordo 1913, 16 Mar, Palm Sunday: 'In V. m. B. V. M.
    # (per Anam: Regali ...)')
    if w == 0 and s in ('adv', 'pe', 'pt', 'sept', 'quad', 'pass', 'pasch') and not bvmoct9(d): rows += memoria_row('Vespera', s)
    elif s == 'pasch': rows += memoria_row('Vespera', s)[:1]
    rows.append(lib_row('conclusio'))
    return rows
COMPR9 = {     # the forms of the short responsory of Compline as the Psalter prints them
    # p. 152 (pdf 238): 'R. In pace in idípsum * Dórmiam et requiéscam. Non repetatur, sed immediate dicatur V. Si dédero ... Dórmiam. Glória. R. In pace.'
    'pace': ('<r>℟.br.</r>\u2063 In pace in idípsum * Dórmiam et requiéscam.\n<r>℣.</r> Si dédero somnum óculis meis, et pálpebris meis dormitatiónem. Dórmiam.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. In pace.',
             '<r>℟.br.</r> In peace, in the selfsame, * I will sleep and I will rest.\n<r>℣.</r> If I shall give sleep to my eyes, or slumber to my eyelids. I will sleep.\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. In peace.'),
    # p. 150 (pdf 236): 'R. In manus tuas Dómine * Comméndo spíritum meum. In manus. V. Redemísti me Dómine Deus veritátis. Comméndo. Glória. In manus.'
    'manus': ('<r>℟.br.</r> In manus tuas, Dómine, * Comméndo spíritum meum.\n<r>℣.</r> Redemísti me, Dómine, Deus veritátis. Comméndo.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. In manus.',
              '<r>℟.br.</r> Into thy hands, O Lord, * I commend my spirit.\n<r>℣.</r> Thou hast redeemed me, O Lord, God of truth. I commend.\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. Into thy hands.'),
    # p. 153 (pdf 239), Paschal time: 'R. In manus tuas Dómine comméndo spíritum meum, * Allelúia, allelúia. In manus. V. Redemísti me Dómine, Deus
    # veritátis. Allelúia, allelúia. Glória. In manus.'
    'al': ('<r>℟.br.</r> In manus tuas Dómine comméndo spíritum meum, * Allelúia, allelúia.\n<r>℣.</r> Redemísti me Dómine, Deus veritátis. Allelúia, allelúia.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. In manus.',
           '<r>℟.br.</r> Into thy hands, O Lord, I commend my spirit, * Alleluia, alleluia.\n<r>℣.</r> Thou hast redeemed me, O Lord, God of truth. Alleluia, alleluia.\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. Into thy hands.')}
# Passiontide, p. 153: 'Et omisso Glória Patri., reincipitur R. In manus. (In Festis tamen Sanctorum dicitur R. In manus. cum Glória Patri.)'
COMPR9['manus0'] = tuple('\n'.join(x.split('\n')[:2]) for x in COMPR9['manus'])
def complof9(d):
    """the Office whose Vespers are said on d, and so its Compline: (the entry of off9, its day), or (None, None) when it is of the season
    (the Sunday, the feria). By vpair9; where that leaves the day to the Proper of Time, by its own entry"""
    dn = d + datetime.timedelta(days=1); r = vpair9(d); A, B = off9(d), off9(dn)
    if r in ('v1', 'split'): return B, dn
    if r in ('v2', 'oct'): return A, d
    if r: return None, None                      # 'splitsun': a Capitulo de Dominica; 'v2s': the Sunday's II Vespers
    TD = {'kind': 'tempus', 'cls': 4}
    ev = eve9(d)
    if ev and ev[0] in TOTUM9: return TD, dn     # I Vespers of a Totum Duplex of the Proper of Time
    if key9(d) in TOTUM9 and proper9_ok(d): return TD, d
    if animarum9(d) and B['kind'] == 'feast': return B, dn       # vol. 2 p. 943: the Vespers after All Souls are of the following Office
    if A['kind'] == 'feast' and A['cls'] > 1: return A, d        # a feast of three lessons ends at None (§ XIII n. 1)
    return None, None
def proper9_ok(d):
    """the day's Proper of Time is what is said (a Friday after the octave of Corpus Christi kept by a Duplex is not)"""
    return not (key9(d) == 'pt0-5' and any(RV.get(c['rank'] or '', 0) >= 3 for c in ECAL.get(d, [])))
def compr9(d):
    """which short responsory Compline has. 'R. In manus tuas. per totum annum dicantur ad Completorium, nisi aliter signetur' (vol. 1 p. 293, pdf 379).
    Otherwise signed:
    (1) p. 152 (pdf 238), under the heading 'A SABBATO POST CINERES AD SABBATUM ANTE DOMINICAM IN PASSIONE': 'Sequens R. In pace. dicatur tantum in
    Sabbatis et Dominicis diebus, in festis Duplicibus et Totis Duplicibus ad utrumque Completorium, et infra Octavas Solemnes. (Ceteris autem
    diebus, dicatur R. In manus., pag. 150.)' (Ordo 1913, 8 Feb., the Saturday after Ash Wednesday: 'In Compl. dic. R. In pace usque ad Sab. ante
    Dom. in Pass. exclus.');
    (2) p. 153 (pdf 239), 'A SABBATO ANTE DOMINICAM IN PASSIONE AD CENAM DOMINI EXCLUSIVE': 'omisso Glória Patri., reincipitur R. In manus. (In
    Festis tamen Sanctorum dicitur R. In manus. cum Glória Patri.)' (Completorium 1911, pdf 33: 'quando de Tempore agitur'; Ordo 1916, 8 Apr.: 'In Compl.
    R. In manus. cum Gloria Patri. usque ad Dom. Palmarum exclus. (quia non agitur de Tempore)');
    (3) p. 153, 'A SABBATO POST PASCHA AD SABBATUM POST PENTECOSTEN' ('exclusive', Completorium 1911, pdf 19): with the double Allelúia;
    (4) Christmas: 'Ab hac die usque in crastinum Octavæ Epiphaniæ exclusive, quotidie dicuntur Responsoria Horarum cum Allelúia' (p. 214, pdf 300);
    from the first Compline: 'In Nativitate Domini. Ad I. Completorium. R. In manus tuas. cum Allelúia. quotidie dicatur usque ad Octavam diem
    Epiphaniæ inclusive, etiam in Festo et in Octava Sanctorum Innocentium Martyrum' (Completorium S.O.P. 1911, p. 40); the Innocents (p. 771, pdf 857);
    13 Jan. (p. 287, pdf 373);
    (5) Compline's is one of the Responsoria Horarum ('a Fratre qui scriptus est ad Responsoria Horarum ... addito vel omisso Allelúia., juxta
    Rubricas', Completorium 1911, pp. 7-8). A Totum Duplex: 'Responsoria Horarum, etiam extra tempus Paschale, dicuntur cum duplici ALLELUIA,
    præterquam a Septuagesima usque ad Pascha' (§ XVI, pdf 51). Solemn Octaves: 'dicuntur quotidie (extra Septuagesimam tamen) cum ALLELUIA; quod
    etiam servetur in festis Duplicibus, et in Octavis aut festis Simplicibus, infra Octavas Solemnes occurrentibus' (§ XXII n. 2, pdf 55); on their
    Sundays the Office is of the Octave (§ XXII n. 6), but in Advent it is of the Sunday, from the Chapter of the Saturday's Vespers, and the
    Octave counts there as a Simplex one (§ XXII n. 5), 'absque ALLELUIA' (§ XXI n. 3; Ordo 1913, 14 Dec.: 'RR. hor. sine Allel.')"""
    n = (easter(d.year) - d).days; md = d.strftime('%m%d')
    if md >= '1224' or md <= '0113' or -54 <= n <= -6: return 'al'
    if -67 <= n <= -60: return 'al'      # Corpus Christi and its octave: printed so, and 'Eodem modo dicatur Completorium per totam Octavam, etiam in festis Sanctorum' (vol. 2 pdf 258)
    o, od = complof9(d)
    if 16 <= n <= 43: return 'pace' if d.weekday() in (5, 6) or (o and o['cls'] >= 3) or (o and in_solemn_oct9(od)) else 'manus'
    if 4 <= n <= 15: return 'manus' if o else 'manus0'
    if n <= 0 or n > 64:      # outside Septuagesima (its Saturday, n = 64, is after the last Allelúia) to Easter
        if o and (o['cls'] >= 4 or o['cls'] == 3.5 or in_solemn_oct9(od)): return 'al'
    return 'manus'
# 'Benedicámus Dómino, allelúia, allelúia. ℟. Deo grátias, allelúia, allelúia. Et sic cum duplici Allelúia. dicatur Benedicámus. in Laudibus et in Vesperis tam in
# Dominicis quam in festis Simplicibus et supra; et etiam in Officiis Votivis usque ad j. Vesperas Trinitatis exclusive. In Officio vero Feriæ et trium Lectionum, et
# infra Octavas non Solemnes dicitur cum uno Allelúia. Ad ceteras autem Horas Benedicámus Dómino. nunquam dicitur cum Allelúia' (Easter Lauds, vol. 1 p. 483, pdf 569;
# § XIV n. 3, pdf 50). And the Vespers of the Saturday before Septuagesima: 'Benedicámus Dómino, allelúia, allelúia. ... Nec deinceps dicatur Allelúia. usque ad
# Sabbatum sanctum: sed in principio Horarum ... pro Allelúia, dicatur: Laus tibi Dómine Rex ætérnæ glóriæ' (p. 331, pdf 417)
def bened9(d, H, vk=None):
    n = (d - easter(d.year)).days
    if n == -64: k = {'Vespera': 2}; H['Completorium'] = [put(laus(COMMON[r[0]], 'la', 'sept'), laus(COMMON[r[1]], 'en', 'sept')) if '<c>A</c>llelúia.' in COMMON.get(r[0], '') else r for r in H.get('Completorium') or []]
    elif 0 <= n < 55:
        def of(o, od):
            if vk and od == d: return 2
            if not o or o['kind'] == 'fer': return 2 if od and od.weekday() == 6 else 1
            if o['kind'] == 'feast': return 1 if o['cls'] < 2 else 2
            return 2
        a = off9(d); dn = d + datetime.timedelta(days=1); o, od = complof9(d)
        # the Vigil of Pentecost: 'subditur: Benedicámus Dómino, allelúia. R. Deo grátias, allelúia' (vol. 1 p. 558, pdf 644)
        if n == 48: a = {'kind': 'fer'}
        k = {'Laudes': of(a if a['kind'] != 'other' else {'kind': 'tempus'}, d),
             'Vespera': 2 if n < 7 or n >= 49 or w7(d) == 0 or w7(dn) == 0 or votday9(dn) else of(o, od)}
    else: return
    A = {1: (', allelúia', ', alleluia'), 2: (', allelúia, allelúia', ', alleluia, alleluia')}
    for h, m in k.items():
        for i, r in enumerate(H.get(h) or []):
            la, en_ = COMMON.get(r[0], ''), COMMON.get(r[1], '')
            if not la.startswith('<h>Conclusio</h>') or 'Benedicámus Dómino.' not in la: continue
            f = lambda t, a, b, x: re.sub(r'(<r>℣\.</r> %s)\.(\n(?:⟦\w*⟧)?<r>℟\.</r> %s)\.' % (a, b), r'\1%s.\2%s.' % (x, x), t)
            H[h][i] = put(f(la, 'Benedicámus Dómino', 'Deo grátias', A[m][0]), f(en_, 'Let us bless the Lord', 'Thanks be to God', A[m][1]))
def w7(d): return (d.weekday() + 1) % 7
AFTTP9 = (('Dei Génitrix intercéde pro nobis', 'Mother of God, pray for us'), ('Post partum Virgo invioláta permansísti', None), ('Ora pro nobis beáte Pater Domínice', None), ('Ut digni efficiámur promissiónibus Christi', None),
          ('Fiat pax in virtúte tua', None), ('Et abundántia in túrribus tuis', None), ('Salve Regína, mater', None), ('Pie Pater Domínice', None))
def aftertp9(d, H):
    """Salve Regína, Pie Pater and their versicles after the Hours in Paschaltide: 'In omni Officio usque ad festum Trinitatis exclusive (præterquam in Officio quotidiano B. Mariæ V. et in Officio
    Defunctorum) addatur Allelúia. in fine Invitatoriorum, Antiphonarum, Responsoriorum et Versiculorum' (vol. 1 p. 508, pdf 594); § II (p. xxxviij, pdf 42): from the Mass of Holy Saturday to the
    first Vespers of the Trinity"""
    k = (d - easter(d.year)).days
    if not 0 <= k <= 55: return
    for h, R in H.items():
        if h == 'Completorium' or (k == 55 and h == 'Vespera'): continue
        for i, r in enumerate(R or []):
            la, en_ = COMMON.get(r[0], ''), COMMON.get(r[1], '')
            if 'Salve Regína, mater' not in la: continue
            j = la.index('Salve Regína, mater'); L, E = la.split('\n'), en_.split('\n'); q = la[:j].count('\n')
            for n in range(q, len(L)):
                if any(a in L[n] for a, _ in AFTTP9) and 'llelúia' not in L[n]:
                    L[n] = re.sub(r'\.?\s*$', '', L[n]) + ', allelúia.'
                    if len(E) == len(L) and E[n].strip(): E[n] = re.sub(r'\.?\s*$', '', E[n]) + ', alleluia.'
            R[i] = put('\n'.join(L), '\n'.join(E))
def complresp9(d, H):
    """the responsory of a Compline built in the ordinary way (In pace or In manus) in the form of its day"""
    for i, r in enumerate(H.get('Completorium') or []):
        la, en_ = COMMON.get(r[0], ''), COMMON.get(r[1], '')
        m = re.search(r'<r>℟\.br\.</r> In (?:pace in idípsum|manus tuas)', la); e = re.search(r'<r>℟\.br\.</r> In(?:to thy hands| peace)', en_)
        if not la.startswith('<h>Capitulum</h>') or not m: continue
        if not e: e = re.search(r'<r>℟\.br\.</r>', en_)
        f_ = compr9(d)
        if f_ == 'al' and '* Allelúia, allelúia' in la: return      # printed so on the day's own page (Corpus Christi, vol. 2 pdf 258)
        x = COMPR9[f_]; H['Completorium'][i] = put(la[:m.start()] + x[0], en_[:e.start()] + x[1]); return
# 'A SABBATO POST CINERES AD SABBATUM ANTE DOMINICAM IN PASSIONE ... Hymnus Christe qui lux es ... Sequens Antiphona dicatur ad Nunc dimittis quotidie usque ad
# Sabbatum ante Dominicam iij. Quadragesimæ exclusive, exceptis Festis beatæ Virginis et diebus infra Octavam Annuntiationis: Aña. Evígila super nos ... Sequens vero
# Antiphona cum suo ℣. dicatur ad Nunc dimittis quotidie a Sabbato ante Dominicam iij. Quadragesimæ usque ad Sabbatum ante Dominicam in Passione exclusive' (vol. 1
# pp. 152-153, pdf 238-239); 'A SABBATO ANTE DOMINICAM IN PASSIONE AD CENAM DOMINI EXCLUSIVE ... Aña. O Rex glorióse' (p. 153; Ordo 1913, 8 March); also on the
# feasts of Saints ('etiam in festis Sanctorum', Completorium 1911, p. 50)
MEDIA9 = 'Média vita in morte sumus: quem quǽrimus adjutórem, nisi te Dómine, qui pro peccátis nostris juste irásceris? * Sancte Deus, sancte fortis, sancte et miséricors Salvátor, amáræ morti ne tradas nos.'
MEDIAV9 = 'Ne projícias nos in témpore senectútis: cum defécerit virtus nostra, ne derelínquas nos Dómine.'
def nunc9(d, s):
    C = P['COMPL']; n = (easter(d.year) - d).days
    if 30 <= n <= 43: return C['nunc']['quad1']
    if 16 <= n <= 29: return MEDIA9
    if 4 <= n <= 15: return C['nunc']['pass']
    if n in (-38, -48): return VT9['pent39' if n == -38 else 'pent49']['compl']['nunc_ant']      # 'Tempore Ascensionis: Allelúia, Ascéndens Christus'; 'In Festo et infra Octavam Pentecostes: Allelúia, Spíritus Paráclitus' (vol. 1 p. 154, pdf 240), from the first Compline of the feast
    return C['nunc']['pasch'] if s == 'pasch' else C['nunc']['pa']
def complhy9(d, s):
    C = P['COMPL']; n = (easter(d.year) - d).days
    return C['hymn']['quad'] if 4 <= n <= 43 else C['hymn']['pasch'] if s == 'pasch' else C['hymn']['pa']
def nuncrow9(n):
    """the Nunc dimittis with its antiphon; the ℣. of Média vita after it, as it is printed (vol. 1 pp. 152-153) and sung (Completorium 1911, pp. 55-56)"""
    r = gospel_row('n', n)
    if n != MEDIA9: return r
    def f(t, e):
        out = []
        for l in t.split('\n'):
            out.append(l)
            if l.startswith('<r>Ant.</r>'): out.append('<r>℣.</r> ' + e)
        return '\n'.join(out)
    x = f(COMMON[r[0]], MEDIAV9 + ' ' + MEDIA9.split('* ')[1]); return put(x, f(COMMON[r[1]], PREPE9))
PREPE9 = 'English in preparation'
def compline(d, s, w, raw=False):
    E = easter(d.year)
    if not raw and s == 'pasch' and 39 <= (d - E).days <= 47:      # pent39 rubrics: 'Istæ duæ Strophæ Tu esto. et Glória tibi Dómine, qui scandis. dicantur in fine omnium
        # Hymnorum ejusdem metri usque ad Pentecosten exclusive, etiam in festis Sanctorum'; 'Hæc Antiphona [ad Nunc dimittis] dicatur ... usque ad Completorium Vigiliæ Pentecostes exclusive, etiam in festis Sanctorum'
        return compl9(d, s, w, {}, inpace=w in (0, 6), dox=dox9(d))
    rows = [lib_row('compl_incipit'), lib_row('compl_lectio'), lib_row('compl_conf'), lib_row('compl_deus', lambda t, l: laus(t, l, s))]
    C = P['COMPL']
    rows += psalm_rows(C['ps'], None, single=C['ant']['pasch'] if s == 'pasch' else C['ant']['pa'])
    inpace = w in (0, 6) and s not in ('pass',)
    la = '<h>Capitulum</h>\n<r>Jer 14</r>\n<c>T</c>u in nobis es, Dómine, et nomen sanctum tuum invocátum est super nos: ne derelínquas nos, Dómine Deus noster.\n<r>℟.</r> Deo grátias.\n\n<h>Responsorium</h>\n'
    en_ = '<h>Chapter</h>\n<r>Jer 14</r>\n<c>T</c>hou, O Lord, art among us, and thy holy name is called upon by us: forsake us not, O Lord our God.\n<r>℟.</r> Thanks be to God.\n\n<h>Responsory</h>\n'
    if inpace:
        la += '<r>℟.br.</r> In pace in idípsum * Dórmiam et requiéscam.\n<r>℣.</r> Si dédero somnum óculis meis, et pálpebris meis dormitatiónem. Dórmiam.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. In pace.'
        en_ += '<r>℟.br.</r> In peace, in the selfsame, * I will sleep and I will rest.\n<r>℣.</r> If I shall give sleep to my eyes, or slumber to my eyelids. I will sleep.\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. In peace.'
    else:
        al = ' Allelúia, allelúia.' if s == 'pasch' else ''
        la += '<r>℟.br.</r> In manus tuas, Dómine, * Comméndo spíritum meum.%s\n<r>℣.</r> Redemísti me, Dómine, Deus veritátis. Comméndo.%s' % (al, '' if s == 'pass' else '\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. In manus.')
        en_ += '<r>℟.br.</r> Into thy hands, O Lord, * I commend my spirit.\n<r>℣.</r> Thou hast redeemed us, O Lord, God of truth. I commend.' + ('' if s == 'pass' else '\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost. Into thy hands.')
    rows.append(put(la, en_))
    hy = complhy9(d, s)
    hla, hen = hymn(hy); al = ', allelúia' if s == 'pasch' else ''
    rows.append(put('<h>Hymnus</h>\n%s\n\n<r>℣.</r> Custódi nos, Dómine, ut pupíllam óculi%s.\n<r>℟.</r> Sub umbra alárum tuárum prótege nos%s.' % (hla, al, al),
                    '<h>Hymn</h>\n%s\n\n<r>℣.</r> Keep us, O Lord, as the apple of thine eye.\n<r>℟.</r> Protect us under the shadow of thy wings.' % (hen or hla)))
    rows.append(nuncrow9(nunc9(d, s)))
    prec = False
    rows += [lib_row('compl_oratio'), lib_row('compl_concl'), ord_row('compl_salve', tp=tp_compl9(d))]
    return rows
def prime_tail9(regi):
    """Prime after ℣. Exsúrge (pp. 31-33, 25-27): Confiteor (the build turns it into the Preces on their days), the prayer of the
    chapter said, Pretiosa, the lesson (de Constitutionibus; main() puts the Gospel's form on its days), Ps. 116 and Actiones nostras"""
    return [ord_row('prime_conf'), ord_row('prime_oratio_regi' if regi else 'prime_oratio_pacem'),
            P9('<h>Martyrologium</h>\n<n>Lectio de Martyrologio (in præparatione).</n>'), ord_row('pretiosa'),
            ord_row('pretiosa_lectio_const'), ord_row('pretiosa_finis')]
# ---------- Martyrology 1890 at Prime, and the Constitutions at the Pretiosa (Joseph 11 Dec 2026) ----------
# Martyrologium O.P. 1890: entries 1 Jan-10 Mar (mart1890.json), 11-30 Mar (mart1890_b.json), 31 Mar-31 Dec (mart1890_c.json, from the
# word-checked reading; hand changes per decision 3). The next day's entry is read (pdf 8R: 'Legitur autem semper præcedenti die
# Lectio illa, quæ memorias Sanctorum sequentis diei continet'); Luna from the year's epact (luna1890.py, checked against the printed
# day tables, tools/handoff/mart-wire.md). An entry with anything not read on the scan stays 'in præparatione'.
import luna1890 as _luna
MART9 = {}
for _f in ('mart1890.json', 'mart1890_b.json', 'mart1890_c.json'):
    _p = os.path.join(HERE, 'fix', _f)
    if os.path.exists(_p):
        for _k, _v in json.load(open(_p, encoding='utf-8'))['days'].items(): MART9.setdefault(_k, _v)
MARTF9 = json.load(open(os.path.join(HERE, 'fix', 'mart1890.json'), encoding='utf-8'))['front']
# what the reading of the machine got wrong, the words that lie under the slips pasted in this copy, the slips themselves and the notes of the margin (r2_rules.json, _martfix; each read on the page, 22 Dec. 2026)
for _k, _x in json.load(open(os.path.join(HERE, 'fix', 'r2_rules.json'), encoding='utf-8')).get('_martfix', {}).items():
    if _k.startswith('_'): continue
    _t = MART9[_k]['text']
    for _a, _b in _x['sub']:
        assert _t.count(_a) == 1, (_k, _a); _t = _t.replace(_a, _b)
    MART9[_k] = dict(MART9[_k], text=_t.strip(), notes=_x.get('notes') or [])
for _k, _x in MART9.items():      # a first letter torn off its word by the reading: 'R omæ', 'M edioláni' (but 'E quibus', 'A nativitáte')
    if _x.get('text'): MART9[_k] = dict(_x, text=re.sub(r'(?<!\w)([A-ZÆ]) (?!quibus|cujus|quo\b|dilúvio|nativitáte|natis|xx\b|i\b)([a-zæœáéíóúý]{2,})', r'\1\2', _x['text']))
LUNAW9 = ['prima', 'secúnda', 'tértia', 'quarta', 'quinta', 'sexta', 'séptima', 'octáva', 'nona', 'décima', 'undécima', 'duodécima',
          'tértia décima', 'quarta décima', 'quinta décima', 'sexta décima', 'décima séptima', 'décima octáva', 'décima nona', 'vicésima']
def lunaw9(n): return LUNAW9[n - 1] if n <= 20 else ('trigésima' if n == 30 else 'vicésima ' + LUNAW9[n - 21])
MPH9 = None
_MEN = {'januárii': 'January', 'februárii': 'February', 'mártii': 'March', 'aprílis': 'April', 'maii': 'May', 'júnii': 'June', 'júlii': 'July',
        'augústi': 'August', 'septémbris': 'September', 'octóbris': 'October', 'novémbris': 'November', 'decémbris': 'December'}
_ORDEN = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth', 'thirteenth',
          'fourteenth', 'fifteenth', 'sixteenth', 'seventeenth', 'eighteenth', 'nineteenth', 'twentieth', 'twenty-first', 'twenty-second',
          'twenty-third', 'twenty-fourth', 'twenty-fifth', 'twenty-sixth', 'twenty-seventh', 'twenty-eighth', 'twenty-ninth', 'thirtieth']
def mart_date_en9(t):
    """the English heading for the day t: '(The third day before) the Kalends/Nones/Ides of ...'"""
    big = t.month in (3, 5, 7, 10); non, ides = (7, 15) if big else (5, 13)
    if t.day == 1: return 'The Kalends of %s' % t.strftime('%B')
    if t.day == non: return 'The Nones of %s' % t.strftime('%B')
    if t.day == ides: return 'The Ides of %s' % t.strftime('%B')
    if t.day < non: n, what, m = non - t.day + 1, 'Nones', t.strftime('%B')
    elif t.day < ides: n, what, m = ides - t.day + 1, 'Ides', t.strftime('%B')
    else:
        nx = (t.replace(day=28) + datetime.timedelta(days=4)).replace(day=1); n = (nx - t).days + 1; what, m = 'Kalends', nx.strftime('%B')
    return ('The day before the %s of %s' % (what, m)) if n == 2 else ('The %s day before the %s of %s' % (_ORDEN[n - 1], what, m))
MARTEN9 = {}
_pe = os.path.join(HERE, 'fix', 'mart1890_en.json')
if os.path.exists(_pe): MARTEN9 = json.load(open(_pe, encoding='utf-8'))['days']
def _rub9(t):      # what the choir does at the Nativity of the Lord (Martyrologium O.P. 1890, 25 Dec., pdf 159: 'Prosternant se fratres, et facto signo a Prælato, surgant') stands for the choir also without the full rubrics
    return re.sub(r'\s*⟪r⟫(.*?)⟪/r⟫\s*', lambda m: '\n%s<n>%s</n>\n' % ('⟦c⟧' if re.match(r'hic altiori voce|Prosternant se fratres|here it is said in a louder|The brethren prostrate', m.group(1).strip()) else '', m.group(1).strip()), t)
def mart9(d):
    t = d + datetime.timedelta(days=1); k = t.strftime('%m-%d'); e = MART9.get(k); age = _luna.age(t)
    if e and e.get('text'):      # the slips pasted in the copy, for the days of 'Mutanda et addenda' (r2_rules.json, _mart); a movable feast 'post Kalendarum et Lunæ pronuntiationem immediate præponatur'
        # (Rubricæ Martyrologii, pdf 8R): the Holy Name, first Sunday after the octave of the Epiphany
        x = R2_9['_mart'].get(k); tx = e['text']
        if x and x['instead'] and x['instead'] in tx: tx = tx.replace(x['instead'], x['text'], 1)
        elif x and not x['instead']: tx = x['text'] + ' ' + tx
        if any(c['title'] == 'SS. Nóminis Jesu' for c in mov9(t.year).get(t, [])): tx = R2_9['_mart']['SS. Nóminis Jesu']['text'] + ' ' + tx
        e = dict(e, text=tx)
    # the other movable feasts and the slip of 20 March stand on a line of their own before the entry; Easter's on Easter day itself 'antequam legantur Kalendæ' (r2_rules.json, _festmob: Martyrologium 1890, pp. xj-xij)
    fm_ = R2_9['_festmob']; pre_, k_ = [], (t - easter(t.year)).days
    if str(k_) in fm_['day']: pre_.append(fm_['day'][str(k_)])
    ft_ = feast_day(t) if not hard_proper(t) else None; ft_ = re.sub(r'\s*\(translatum\)', '', ft_['fe']['title']) if ft_ else None
    if ft_ in fm_['title']: pre_.append(fm_['title'][ft_])
    if k in fm_['slip']: pre_.append(fm_['slip'][k][:2])
    eas_ = [fm_['easter']] if k_ == 1 else []
    if not e or e.get('not_ok') or not e.get('text'):
        dl = (e or {}).get('date_line')
        return P9('<h>Martyrologium</h>\n' + ''.join(x[0] + '\n' for x in eas_) + ('%s : Luna %s.\n' % (dl, lunaw9(age)) if dl else '') + ''.join(x[0] + '\n' for x in pre_) + '<n>Lectio de Martyrologio (in præparatione).</n>')
    concl = MARTF9['conclusio']['text'].split('\n')
    la = ['<h>Martyrologium</h>'] + [x[0] for x in eas_] + ['%s : Luna %s.' % (e['date_line'].rstrip(' .'), lunaw9(age))] + [x[0] for x in pre_] + [
          _rub9('<c>%s</c>%s' % (e['text'][0], e['text'][1:])), concl[0], '<r>℟.</r> ' + concl[1].lstrip('℟. ').strip(),
          '⟦f⟧<n>Martyrologium Ordinis Prædicatorum, 1890: %s.</n>' % re.sub(r'(\d)([LR])\b', r'\1 \2', e.get('pages', '')).rstrip('.')] + ['⟦f⟧<n>%s</n>' % x for x in e.get('notes') or []]
    en = MARTEN9.get(k)
    if not en: return P9('\n'.join(la))
    en_ = ['<h>Martyrology</h>'] + [x[1] for x in eas_] + ['%s : the %s day of the moon.' % (mart_date_en9(t), _ORDEN[age - 1])] + [x[1] for x in pre_] + [_rub9('<c>%s</c>%s' % (en[0], en[1:])),
           'And elsewhere, many other holy Martyrs and Confessors, and holy Virgins.', '<r>℟.</r> Thanks be to God.',
           '⟦f⟧<n>English: an AI translation (Claude, 2026), not yet checked by a person.</n>']
    return put('\n'.join(la), '\n'.join(en_))
CONST9 = json.load(open(os.path.join(HERE, 'fix', 'constitutions1890.json'), encoding='utf-8'))['portions']
CONSTPH9 = None
def const9(i):
    """the i-th portion of the Constitutions (running cycle, Joseph 11 Dec 2026), with the formula of the rubric (Martyrologium 1890,
    scan mart-0120L): 'Incipit Prólogus ... Vel Séquitur in Prólogo ... Vel Incipit prima Distínctio ... Vel Séquitur in
    Constitutiónibus : Distinctióne prima. De Officio Ecclésiæ : primo Capítulo.'"""
    p = CONST9[i % len(CONST9)]; dn = {1: 'prima', 2: 'secúnda'}.get(p['dist'])
    if p['dist'] == 0: f = 'Incipit Prólogus Constitutiónum Fratrum sacri Ordinis Prædicatórum.' if p['part'] == 1 else 'Séquitur in Prólogo Constitutiónum.'
    elif p['part'] == 1: f = ('Incipit %s Distínctio Constitutiónum. ' % dn if p['ch'] == 1 else '') + p['heading']
    else:
        h = re.sub(r'\s*Capitulum\.$', '', p['heading']); h = re.sub(r'um\b', 'o', h.split(':')[-1].strip()) if ':' in h else ''
        f = 'Séquitur in Constitutiónibus : Distinctióne %s. %s : %s Capítulo.' % (dn, p['title'], h)
    paras = p['text'].split('\n')
    blk = ['⟦c⟧<n>De Constitutionibus (read on in order; on this site a running cycle from the First Sunday of Advent 2026).</n>', '⟦c⟧<r>%s</r>' % f]
    blk += ['⟦c⟧' + x for x in paras[:-1]] + ['⟦c⟧' + paras[-1] + ' Tu autem Dómine miserére nostri.', '⟦c⟧<r>℟.</r> Deo grátias.',
            '⟦f⟧<n>Constitutiones, in Martyrologio O.P. 1890, pdf %s.</n>' % ', '.join(sorted({str(int(x[5:9]) + 42) for x in p['pages']}, key=int))]
    return P9(ordt9('pretiosa_lectio_const').replace('<r>℟.</r> Amen.\n', '<r>℟.</r> Amen.\n' + '\n'.join(blk) + '\n', 1))
CONSTEPOCH9 = datetime.date(2026, 11, 29)
def proper_day(d):
    r = note_row('Officium hujus diéi totum próprium est (Proprium de Tempore): in præparatione.', 'The Office of this day is entirely proper (Proper of Time): in preparation.')
    return {h: [r] for h in ('Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Completorium')}

def hard_proper(d):
    """days whose proper Office excludes every feast: Christmas to the Epiphany octave, Holy Thursday to Low Saturday,
    Ascension Day, Pentecost and its octave, Corpus Christi"""
    s = season(d)[0]
    # nat-0110 (vol. 1): 'Si Inventio Domini in die x. Januarii evenerit, festum B. Gundisalvi transferetur in Feriam ij. proxime sequentem,
    # et carebit j. Vesperis': that Monday (11 Jan 2027) keeps his Office within the octave
    if s == 'nat' and d.month == 1 and d.day == 11 and inv_date9(d.year).day == 10: return False
    if s in ('nat', 'tri'): return True
    if s == 'pent':
        k = (d - easter(d.year)).days
        # § XXII n. 2 (vol. 1 p. xlix): 'excepta die octava Ascensionis, in qua nullum festum debet celebrari' and § XXIV n. 8 (p. lj):
        # 'Omnia festa Duplicia, et supra, occurrentia in die Ascensionis, vel in ejus die octava, sunt etiam transferenda' (k = 46);
        # § XXIII (p. l): 'INFRA Octavas Solemnissimas, vel in ipsis Octavis ... non fit de aliquo Sancto Officium, neque Memoria' and
        # § XXIV n. 4 (p. lj): all feasts 'quæ evenerint in festo Corporis Christi usque ad Feriam sextam post Octavam Corporis Christi
        # inclusive' are transferred (k = 60-67; the Friday, k = 68, is the Sacred Heart's). St John Baptist and SS. Peter and Paul,
        # which § XXIII n. 1 keeps within this octave, cannot fall in it in 2026-2027 (Corpus Christi 27 May 2027).
        # § XXIV n. 7 (p. lj): 'Si aliquod festum Duplex, aut majus occurrerit in Vigilia Pentecostes, non celebretur ... sed post festum
        # Trinitatis transferatur, aut post Octavam Corporis Christi' (k = 48)
        return k in (39, 46, 48) or 49 <= k <= 56 or 60 <= k <= 67
    return False
def seats9(y):
    """Rubr. gen. § XXIV n. 13 (vol. 1 p. lij): the Annunciation 'si venerit in Dominica Passionis, transferendum erit ad Feriam secundam
    immediate sequentem ... Si vero occurrerit in Hebdomada Majori, vel Paschali, transferendum erit (pari cum privilegio) in Feriam
    secundam post Dominicam in Albis'; St Joseph 'si occurrerit in Dominica Passionis, transferatur in Feriam secundam immediate
    sequentem; et quoties inciderit in Majorem Hebdomadam, reponatur in Feria quarta post Dominicam in Albis, tamquam in sede propria'
    (Ordo 1913, Easter 23 Mar: 31 Mar 'ANNUNTIATIO B. V. M.', 2 Apr 'S. JOSEPH C. SPON. B. V. M.'). {title start: (own day, seat)}"""
    E = easter(y); one = datetime.timedelta(days=1); r = {}
    ann, jos = datetime.date(y, 3, 25), datetime.date(y, 3, 19)
    if ann == E - 14 * one: r['Annuntiátio'] = (ann, E - 13 * one)
    elif E - 7 * one <= ann <= E + 7 * one: r['Annuntiátio'] = (ann, E + 8 * one)
    if jos == E - 14 * one: r['S. Joseph Conf. Sponsi'] = (jos, E - 13 * one)
    elif E - 7 * one <= jos < E: r['S. Joseph Conf. Sponsi'] = (jos, E + 10 * one)
    return r
def sunpriv9(d, c):
    """Rubr. gen. § III n. 5 (vol. 1 p. xxxix): '... Conceptionis immaculatæ B. M. V. die 8. Decembris, S. Thomæ Aquinatis die 7. Martii,
    S. Patriarchæ Joseph ... die 19. Martii, et Annuntiationis B. M. V. die 25 Martii : quæ celebranda sunt, etiam quacumque die
    Dominica; nisi evenerint prima Dominica Adventus, aut prima Quadragesimæ, vel Dominica in Passione, vel a Dominica in Ramis Palmarum,
    usque ad Dominicam in Albis inclusive' (the Patron, Dedication and Title of a church are not in the calendar of this site)"""
    if (d.weekday() + 1) % 7 != 0: return False
    k = (d - easter(d.year)).days
    if d == adv1(d.year) or k in (-42, -14) or -7 <= k <= 7: return False
    md, t = d.strftime('%m-%d'), c['title']
    return ((md == '12-08' and t.startswith('Concéptio immaculáta')) or (md == '03-07' and t.startswith('S. Thomæ Aquinátis'))
            or (md == '03-19' and t.startswith('S. Joseph Conf. Sponsi')) or (md == '03-25' and t.startswith('Annuntiátio')))
ECAL = {}
QSTART9 = datetime.date(2026, 9, 22)
PASSN9 = re.compile(r'^(?:Oratio D\. N\. J\. C\.|Commemoratio Passionis|SS\. Lanceæ|SS\. Sindonis|SS\. Quinque Vulnerum|Pretiosissimi Sanguinis)')      # the feasts of the Passion (§ XXIV n. 2)
def free_lent9(d, prop):
    """the vacant ferias from d to the Saturday before Palm Sunday, d counted: days with no feast Simplex or above of their own (§ XXIV n. 16)"""
    E_ = easter(d.year); n = 0; x = d
    while x < E_ - datetime.timedelta(days=7):
        ev = CAL.get(x.strftime('%m-%d'), []) + mov9(x.year).get(x, [])
        if x == d or (x.weekday() != 6 and not any(c['rank'] in ('Simplex', 'Duplex', 'Totum Duplex', 'Solemnis') for c in ev)): n += 1
        x += datetime.timedelta(days=1)
    return n
def next_transfer9(d, pending, prop):
    """which of the waiting feasts takes the vacant feria d. § XXIV n. 13 (vol. 1 p. lij-liij, pdf 58-59): 'Festa Duplicia, et supra, transferenda
    sunt eo ordine, quo venerunt ... Excipiuntur etiam festa duodecim Apostolorum, ac festa Sanctorum Ordinis nostri (non autem festa Translationis,
    vel Commemorationis eorum, aut Beatorum Ordinis nostri), quæ præponuntur in celebratione omnibus aliis festivitatibus æqualis ritus : sed festa
    Apostolorum præponuntur festis Sanctorum Ordinis nostri. Similiter festum Totum Duplex habens Octavam debet transferri prius quam alia festa Tota
    Duplicia, quæ non habent Octavas'. So the first come, whatever its rite (Ordo 1913: B. Andreas, Duplex, of 19 Jan. on 26 Feb., S. Agnes, Totum
    Duplex, of 21 Jan. on 27 Feb.; S. Benedictus D. on 16 June, S. Gabriel T. D. on 19 June); before them all, also before a Duplex that came
    earlier, the privileged: the Apostles, then the Saints of the Order, then a Totum Duplex with an Octave (Ordo 1913: SS. Philip and James of
    1 May on 21 May, S. Antoninus of 10 May on 3 June, B. Sibyllina, Duplex, of 18 March only on 7 June). The feasts of the Passion (n. 2, pdf 56): 'transferenda sunt eo ordine, quo venerunt, dummodo infra Quadragesimam hæc
    translatio fiat; nam illa festa non sunt celebranda extra Quadragesimam, nec sunt omittenda' (Ordo 1890: Comm. Passionis of 11 Feb. on 27 Feb.,
    after B. Bernardus of 9 Feb., before B. Gregorius of 16 Feb.; Ordo 1884: SS. Lanceæ of 7 March after B. Henricus of 2 March): in their order, in
    Lent; before the others only when the vacant ferias left in Lent would not suffice (Ordo 1913: Pret. Sanguinis of 7 March on 11 March, before
    S. Agatha of 5 Feb.)"""
    lent = season(d)[0] in ('cin', 'quad', 'pass')
    P_ = [c for c in pending if lent or not PASSN9.match(c['title'])]
    if not P_: return None
    def priv(c):
        if c['rank'] != 'Totum Duplex': return 3
        if xlevel9(c['title']) in (2, 1) and not re.match(r'(?:Convérsio|Commemorátio|Impréssio)', c['title']): return 2 - xlevel9(c['title'])
        return 2 if re.sub(r'\s*\(translatum\)', '', c['title']) in OCTBASE9 else 3
    order = sorted(P_, key=priv)      # stable: the first come among equals
    if lent:
        pas = [i for i, c in enumerate(order) if PASSN9.match(c['title'])]
        if pas and pas[-1] >= free_lent9(d, prop): return order[pas[0]]
    return order[0]
def annex9(ents, moved):
    """§ XII n. 3 (vol. 1 p. xliij, pdf 49): 'Si festum aliquod habeat Memoriam Sancti annexam, illudque transferri contingat, transferatur simul et Memoria';
    § XXIV n. 10 (p. lij, pdf 58). The Memoria printed under a feast
    that moves ('In j. Vesperis et Laudibus Memoria S. Timothei', p. 852, pdf 938) goes with it and stands on the new day (Ordo 1913: 2 March 'et S. Polycarpi
    E. M.', 3 March 'B. Margaritæ (e 26. Jan.) In L. m. fer. et Polyc.', nothing on 26 January). The days left: (the entries without it, the Memoriae)"""
    if not any(RV.get(c['rank'] or '', 0) >= 3 for c in moved): return ents, []
    ax = [c for c in ents if c['rank'] == 'Memoria' and not c['title'].startswith(('Octava ', 'Dies infra')) and c['title'] in ANNEX9]
    return [c for c in ents if c not in ax], [dict(c) for c in ax]
# the Memoriae the calendar prints under a Duplex or Totum Duplex of the same day
ANNEX9 = {c['title'] for es_ in CAL.values() if es_ and RV.get(es_[0]['rank'] or '', 0) >= 3 for c in es_[1:] if c['rank'] == 'Memoria'}
def tr9(c, ax=()):
    """an impeded feast on the waiting list, with the Memoriae that go with it (annex9)"""
    r = dict(c, title=c['title'] + ' (translatum)')
    if ax: r['_annex'] = list(ax)
    return r
SIMPDAY17 = set()      # the feasts Simplex that give up their day to an impeded feast: § XXIV n. 17
SEATS17 = {}      # {year: how many impeded feasts have no vacant feria left}: § XXIV n. 17
def effective_calendar():
    """§ XXIV n. 17 (vol. 1 p. liij, pdf 59): 'festa Duplicia, et supra, si ad eorum translationem infra annum non sufficiant Feriæ vacantes, transferri
    debent primo in dies Octavas Simplices, deinde in festa Simplicia'. So the year is reckoned twice: first with the vacant ferias alone, to its end, then with
    as many simple octave days on which no feast falls as feasts were left over (2027: four; 27 April and 1 July; which feasts Simplex give up their day the
    book does not say, and none does here). Not before 2027: the list of 2026 does not begin with the year (QSTART9)"""
    SEATS17.clear(); SIMPDAY17.clear()
    for y_ in range(2027, TO.year + 1):      # each year by itself: the waiting list ends with the year
        end_ = datetime.date(y_, 12, 31)
        left_ = _calendar9(end_, None); SEATS17[y_] = left_
        # 'deinde in festa Simplicia': as many feasts Simplex give up their day as impeded feasts are still without one. The book does not say which; taken here: the last of the year, on which the Ordo O.P. let the transferred feast take the
        # day (S. Peter of Alcantara, 19 Oct. 1916: 'B. Mannis C. O. N. ... In L. m. S. Petri'; S. Didacus, 13 Nov. 1890, 1913, 1916: 'In L. m. Did.'), so that no other transferred feast is moved for them
        # (2027: B. John Licius of 14 Nov. and B. Zedislava of 28 Nov. find their days, 17 and 23 Dec.)
        left_ = _calendar9(end_, None)
        cand_ = [x for x in (datetime.date(y_, 1, 14) + datetime.timedelta(days=i) for i in range(340)) if x.weekday() != 6 and (CAL.get(x.strftime('%m-%d')) or [{}])[0].get('rank') == 'Simplex' and not CAL[x.strftime('%m-%d')][0]['title'].startswith('Octava ')]
        if left_: SIMPDAY17.update(cand_[-left_:])
    _calendar9(TO, ECAL)
    satmem9(); annivmove9()
def _calendar9(TO, ECAL):
    """the calendar entries of each date, with impeded Duplex and Totum Duplex feasts transferred to the next free day
    (Rubricae generales: translatio); a transferred feast is marked '(translatum)'"""
    seats_ = dict(SEATS17)
    d = min(QSTART9, FROM - datetime.timedelta(days=40)); pending = []      # always from the same day: the transfers do not depend on the days asked for
    while d <= TO + datetime.timedelta(days=1):
        s, wk, n, prop = season(d); w = (d.weekday() + 1) % 7
        # § XXIV n. 17 (vol. 1 p. liij): 'si ad eorum translationem infra annum non sufficiant Feriæ vacantes': the waiting list is the year's
        if d.month == 1 and d.day == 1: pending = []
        ents = [dict(c) for c in CAL.get(d.strftime('%m-%d'), [])]
        for key_, (fr_, to_) in seats9(d.year).items():      # § XXIV n. 13: the Annunciation and St Joseph to their fixed seats
            if d == fr_: ents = [c for c in ents if not c['title'].startswith(key_)]
            if d == to_:
                f_ = next(c for c in CAL[fr_.strftime('%m-%d')] if c['title'].startswith(key_))
                moved_ = [c for c in ents if RV.get(c['rank'] or '', 0) >= 3]      # 'translato quocumque festo etiam æqualis'
                ents, ax_ = annex9(ents, moved_)
                for i_, c in enumerate(moved_): pending.append(tr9(c, ax_ if i_ == 0 else ()))
                ents = [dict(f_, title=f_['title'] + ' (translatum)')] + [c for c in ents if c not in moved_]
                if f_['title'] in OCTBASE9: OCTSHIFT9[(d.year, f_['title'])] = d      # § XXIV n. 10 (pdf 58): 'Cum transfertur festum habens Octavam, etiam Octava transferatur' (Ordo 1913: Annunciation 31 March, 'Oct.' 7 April)
        if s not in ('nat', 'tri'): ents = mov_ents9(d, ents, pending)      # the movable feasts (p. xx)
        main_ = ents[0] if ents else None
        if main_ and sunpriv9(d, main_): main_['_sunpriv'] = True
        if main_ and RV.get(main_['rank'] or '', 0) >= 3 and main_['rank'] != 'Solemnis' and s not in ('nat',) and not main_.get('_sunpriv') and (hard_proper(d) or (not prop and not celebrable(d, s, w, RV[main_['rank']]))):
            ents, ax_ = annex9(ents, [main_]); pending.append(tr9(main_, ax_)); ents = ents[1:]
            # no Memoria of it on its own day: § XXIV n. 15 (pdf 59) 'Festa Duplicia, et supra, non habent tempus determinatum suæ
            # translationis' (a Memoria on the day only under n. 17, when no free day is left in the year); Ordo 1913, 21 Jan: S. Agnes
            # impeded by the Oratio D. N. J. C., no Memoria of her ('V. de sequ. m. praec.')
        # § XXIV n. 2 (vol. 1 pdf 57): impeded feasts are transferred 'in Ferias non impeditas festo Simplici, et supra'
        # (a Simplex that the day does not admit, e.g. in Lent, does not impede it; Sundays are not 'Feriæ')
        # All Souls is no vacant feria (Rubr. gen. § I n. 3, vol. 1 p. xxxviiij: 'in die Animarum' nine lessons; Ordo 1913, 3 Nov: 'COMM. OO.
        # FID. DEFUNCT. — N. (9. Lect.)'): § XXIV n. 16 (p. liij) 'Feria vacans non impedita'
        real_ = octday_shift9(d, list(ents))      # with the octave days that follow a transferred feast
        free = not hard_proper(d) and w != 0 and not any(c['title'].startswith('Commemorátio Ómnium Fidélium') for c in ents) and not any(c['rank'] in ('Simplex', 'Duplex', 'Totum Duplex', 'Solemnis') and (prop or celebrable(d, s, w, RV[c['rank']])) for c in real_)
        # § XXIV n. 17: a simple octave day on which no feast falls (its own Office then has a Memoria, § XXI n. 7)
        so_ = seats_.get(d.year, 0) > 0 and w != 0 and not hard_proper(d) and any(c['title'].startswith('Octava ') for c in real_) and all(c['title'].startswith('Octava ') and c['rank'] == 'Simplex' for c in real_ if RV.get(c['rank'] or '', 0) >= 1)
        so2_ = d in SIMPDAY17 and not hard_proper(d) and not any(RV.get(c['rank'] or '', 0) >= 3 for c in real_)
        if pending and (free or so_ or so2_) and (prop or celebrable(d, s, w, 3)):
            nx_ = next_transfer9(d, pending, prop)
            if so_ and nx_ is not None: seats_[d.year] -= 1
            if nx_ is not None: pending.remove(nx_); ents = [nx_] + ents + nx_.pop('_annex', [])
            b_ = re.sub(r'\s*\(translatum\)', '', ents[0]['title']) if nx_ is not None else ''
            if b_ in OCTBASE9 and ents[0]['rank'] == 'Totum Duplex': OCTSHIFT9[(d.year, b_)] = d      # § XXIV n. 10: octaves9, octday_shift9
        # nat-0110 (vol. 1): 'Si Inventio Domini in die x. Januarii evenerit, festum B. Gundisalvi transferetur in Feriam ij. proxime
        # sequentem, et carebit j. Vesperis, de quibus fiet sola Memoria in ij. Vesperis Inventionis Domini'
        if s == 'nat' and d.month == 1 and d.day in (10, 11) and inv_date9(d.year).day == 10:
            g_ = [c for c in CAL.get('01-10', []) if c['title'].startswith('B. Gundisálvi')]
            ents = [c for c in ents if not c['title'].startswith('B. Gundisálvi')]
            if d.day == 11 and g_: ents.insert(0, dict(g_[0], title=g_[0]['title'] + ' (translatum)'))
        ents = octday_shift9(d, ents)
        ents = vot_entries9(d, oct_entries9(d, ents))     # the days within Octaves (§ XVIII-XXII) and the weekday votive Offices (§ XVII)
        if ECAL is not None and d >= FROM: ECAL[d] = ents
        d += datetime.timedelta(days=1)
        if ECAL is None and d > TO: return len(pending)

# ---------- 1909 Commune Sanctorum -> whole feast Offices ----------
import commons1909 as CM
import names1909 as NM
import latdict as LD
# ---------- quality gate for machine (OCR) text not yet read by eye (Joseph 26-27 Nov: never show doubtful text) ----------
_KNOWN = None
def _known():
    global _KNOWN
    if _KNOWN is None:
        import latcount as LC
        k = {w for w, n in LC.N.items() if n > 0}
        for _l in open(os.path.join(HERE, 'calendar1909.txt'), encoding='utf-8'):
            k |= {LD.base(w)[:4] + '*' for w in re.findall(r"[A-ZÀ-ÝÆŒ][a-zà-ÿæœǽ]+", _l)}
        for _f in [os.path.join(HERE, 'propers_fix.json')] + sorted(glob.glob(os.path.join(HERE, 'fix', '*.json'))):
            k |= {LD.base(w) for w in re.findall(r"[A-Za-zÀ-ÿæœǽÆŒ]+", open(_f, encoding='utf-8').read())}
        _KNOWN = k
    return _KNOWN
STRAY = re.compile(r'[\^•£$|\\\[\]{}<>@#=~_«»]|\b\w*\d\w*[A-Za-z]|\b[A-Za-z]+\d')
def head_ok(h):
    """a machine-read lesson heading ('Homilía sancti Gregórii Papæ. (Hom. 20. in Evang.)'): no stray character; words outside the
    citation known; inside it no single letter o/s/l standing for a digit (OCR)"""
    if not h: return True
    if STRAY.search(h): return False
    out = re.sub(r'\([^)]*\)?', ' ', h)
    if not machine_ok(out.strip() or 'et'): return False
    return not any(re.search(r'(?<![A-Za-z])[osl]\.', c) for c in re.findall(r'\(([^)]*)\)?', h))
def machine_ok(t):
    """True when a machine-read text has no stray OCR character and no word unknown to the reference corpora (saints' names allowed)"""
    if not t: return False
    if isinstance(t, (list, tuple)): return all(machine_ok(x) for x in t if isinstance(x, str))
    p = re.sub(r'<([ch])>(\w)</\1>', r'\2', str(t)); p = re.sub(r'</?[rchnk]>', ' ', p)
    if STRAY.search(p): return False
    K = _known()
    for w in re.findall(r"[A-Za-zÀ-ÿæœǽÆŒ]+", p):
        if len(w) < 3: continue
        b = LD.base(w)
        if b in K or (w[0].isupper() and b[:4] + '*' in K): continue
        return False
    return True
LP = [[112], [116], [145], [146], [147]]          # 'Laudate pueri cum ceteris' (In Totis Duplicibus ad I. Vesperas, psalter p. 230)
CLES = json.load(open(os.path.join(HERE, 'commonlessons1909.json'))) if os.path.exists(os.path.join(HERE, 'commonlessons1909.json')) else {}
RUNHEAD = re.compile(r'\s(?:(?:Commúne|Commune|Apostolórum|Mártyr(?:is|um)|Confessór(?:is|um)|Pontíf(?:icis|icum)|Vírgin(?:is|um)|Doctóris|Abbátis)\s?){1,4}\.\s(?=[a-zæœáéíóúý])')
RUNHEAD2 = re.compile(r'(?<=[.:;!?])\s(?:(?:Commúne|Commune|Apostolórum|Mártyr(?:is|um)|Confessór(?:is|um)|Pontíf(?:icis|icum)|Vírgin(?:is|um)|Doctóris|Abbátis)\s?){2,4}\.(?=\s[A-Z])')
def unhead(t):
    """drop a page's running head (e.g. 'Mártyris Pontíficis.') that the OCR left inside a lesson"""
    if not isinstance(t, str): return t
    t = RUNHEAD.sub(' ', t)
    return RUNHEAD2.sub(' ', t)
for _ls in CLES.values():
    for _x in _ls: _x['la'] = unhead(_x.get('la'))
AI = ' [AI translation]'
def cmerge(a, b):
    out = dict(a)
    for k, v in b.items():
        if k in ('base', 'overlay'): continue
        if v == 'by_noct': out[k + '_by_noct'] = True; continue
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            m = dict(out[k])
            for kk, vv in v.items():
                if vv == 'by_noct': m[kk + '_by_noct'] = True
                else: m[kk] = vv
            out[k] = m
        else: out[k] = v
    return out
def cres(cn):
    c = CM.C[cn]
    return cmerge(cres(c['base']), c) if c.get('base') else cmerge({}, c)
def common_full(cn, tp):
    F = cres(cn); F['_cn'] = cn
    if tp and cn in CM.TP_OF:
        F = cmerge(F, cres(CM.TP_OF[cn])); F['_tp'] = True
    return F
def lesson_chain(cn):
    out, c = [], cn
    while c:
        out.append(c); c = CM.C[c].get('base')
    return out
def common_of(t):
    c9 = (PFIX.get(t) or {}).get('common') if isinstance(PFIX.get(t), dict) else None
    if c9: return c9      # a wholly proper Office read by eye (fix/s_proper.json) on the Common its rubrics name for what they do not print: All Saints, II Vespers 'Psalmus Dixit Dóminus. cum ceteris, ut in Communi plurimorum Martyrum, pag. 62*' (vol. 2 p. 937, 968)
    if re.search(r'Vigíl|Anniversár|Defunct', t): return None
    # several Confessors or Virgins: the book has no Common of several; Joseph 10 Dec 2026 (ruling 10): the singular Common with the plural
    # pieces each feast prints (Seven Founders, BB. Diana, Cecilia and Amata, SS. Vedast and Amand)
    if re.search(r'Dedicát|Dedicat', t): return 'ded'
    if re.search(r'Sponsi|Patris B', t): return 'conf'
    if re.search(r'Matris B', t): return 'nec'
    if re.search(r'B\. ?Maríæ (?:Virg|V\.)|B\. ?M\. ?V|Maríæ Virg|Maríæ ad Nives|Deíparæ|Rosárii|Lauretán', t): return 'bvm'
    if re.search(r'Dómini|Nóminis Jesu|Jesu Christi|Crucis|Trinit|Ómnium|Archáng|Angelórum|Michaél|Baptíst|Relíqui|S\. P\. N\. Domínici|Epiph|Sacrament|Cordis|Sepult', t): return None
    if re.search(r'Stigmatum S\. Francísci', t): return 'conf'
    if re.search(r'Catharínæ', t) and re.search(r'Stigmat', t): return 'virg'
    if re.search(r'Cáthedra|ante Portam', t): return 'apost'
    if re.search(r'Maríæ Magdal', t): return 'nec'
    if re.search(r'Apóst|Apostol', t): return 'apost'
    if re.search(r'Evang', t): return 'evang'
    if re.search(r'\bMM\.|Mártyrum|Sociórum|Sóciis', t): return 'mm'
    if re.search(r'V(?:irg)?\. et M(?:art)?\.|feminárum Protomárt', t): return 'virg_mart'
    if re.search(r'\bVirg\.|\bV\. O\.P|Vírginum', t): return 'virg'
    if re.search(r'Mart\.|Mártyris', t) and re.search(r'\bEp\.|Papæ|Pont', t): return 'mart_pont'
    if re.search(r'Mart\.|Protomárt|Mártyris', t): return 'mart'
    if re.search(r'Doct', t): return 'doct'
    if re.search(r'Abb', t): return 'abb'
    if re.search(r'Conf\.', t) and re.search(r'\bEp\.|Papæ|Pont', t): return 'conf_pont'
    if re.search(r'Conf\.|Confessórum|Regis', t): return 'conf'
    if re.search(r'Vid\.|Víduæ|Pœnit|Reg[íi]næ', t): return 'nec'
    return None
def feast_common(d, t):
    """the Common of a calendar entry; an octave day takes the Common of its feast"""
    if re.sub(r'\s*\(translatum\)', '', t) in MOVT9 and not ((PFIX.get(re.sub(r'\s*\(translatum\)', '', t)) or {}).get('common') or (PFIX.get(t) or {}).get('ut_in_festo')): return None      # the movable feasts print their own Office: no Common in its place until it is read (fix/s_whole.json)
    m = re.match(r'(?:Dies )?Octava (.+)$', t)
    if m:
        uf = (PFIX.get(t) or {}).get('ut_in_festo') if isinstance(PFIX.get(t), dict) else None
        if uf: return common_of(uf)     # an octave day read by eye 'ut in Festo' (fix/s_proper.json): its feast's Common (Octava Assumptionis, vol. 2 p. 715)
        o_ = next((o for o in OCTDEF9 if o['title'] == t), None)
        if o_: return common_of(o_['base'])      # by the feast itself, not by the calendar seven days back: the octave day of a transferred feast moves with it (§ XXIV n. 10)
        key = nb(m.group(1))[:12]
        for back in range(7, 9):
            for c in CAL.get((d - datetime.timedelta(days=back)).strftime('%m-%d'), []):
                if key and key[:10] in nb(c['title']): return common_of(c['title'])
        return None
    return common_of(t)
def alla(t):
    if not t or re.search('allel[uú][ij]a', t.lower()): return t
    return re.sub(r'[\s.:;,!?]*$', '', t) + ', allelúia.'
def tp_of(d):
    k = (d - easter(d.year)).days; return 0 <= k <= 55
# hymns: every hymn of the 1954 library, matched on its whole incipit (several hymns share 18 letters)
HYALL = []
for k, v in lib.items():
    if k not in pair: continue
    for m in re.finditer(r'(?:<r>Hymnus</r>|<h>Hymnus</h>)\n(?:<n>[^\n]*</n>\n)?((?:<c>.</c>)[\s\S]*?Amen\.)', v):
        la = m.group(1); e = hymn_body(lib[pair[k]]); HYALL.append((nb(re.sub(r'<[^>]+>', '', la)), la, e or la))
def stanza(lines): return '<h>%s</h>%s' % (lines[0][0], '\n'.join([lines[0][1:]] + lines[1:]))
TP_LA = {'resurr': [['Quǽsumus, Auctor ómnium,', 'In hoc Paschali gáudio,', 'Ab omni mortis ímpetu', 'Tuum defénde pópulum.'],
                    ['Glória tibi, Dómine,', 'Qui surrexísti a mórtuis,', 'Cum Patre et Sancto Spíritu,', 'In sempitérna sǽcula.', 'Amen.']],
         'ascens': [['Tu esto nostrum gáudium,', 'Qui es futúrus prǽmium:', 'Sit nostra in te glória', 'Per cuncta semper sǽcula.'],
                    ['Glória tibi, Dómine,', 'Qui scandis supra sídera,', 'Cum Patre et Sancto Spíritu,', 'In sempitérna sǽcula.', 'Amen.']],
         'bvm': [['María Mater grátiæ,', 'Mater misericórdiæ,', 'Tu nos ab hoste prótege,', 'Et hora mortis súscipe.'],
                 ['Glória tibi, Dómine,', 'Qui natus es de Vírgine,', 'Cum Patre et Sancto Spíritu,', 'In sempitérna sǽcula.', 'Amen.']]}
TP_EN = {'resurr': [['Paschal triumph, paschal joy,', 'Only sin can this destroy;', 'From the death of sin set free,', 'Souls re-born, dear Lord, in Thee.'],
                    ['Hymns of glory, songs of praise,', 'Father, unto thee we raise;', 'Risen Lord, all praise to thee,', 'Ever with the Spirit be.', 'Amen.']],
         'ascens': [['Be thou our joy, who art to be our reward:', 'may our glory be in thee', 'through all the ages for ever.' + AI],
                    ['Glory be to thee, O Lord,', 'who mountest above the stars,', 'with the Father and the Holy Spirit,', 'for everlasting ages.' + AI, 'Amen.']],
         'bvm': [['Mary, Mother of grace,', 'Mother of mercy,', 'shield us from the enemy', 'and receive us at the hour of death.' + AI],
                 ['Glory be to thee, O Lord,', 'who wast born of the Virgin,', 'with the Father and the Holy Spirit,', 'for everlasting ages.' + AI, 'Amen.']]}
def swap_doxology(t, which, lang):
    """replace the hymn's last stanza (its doxology) by the Paschal / Marian stanzas"""
    st = t.rstrip().split('\n\n')
    if len(st) < 3: return t
    new = [stanza(s) for s in (TP_LA if lang == 'la' else TP_EN)[which]]
    have = {nb(re.sub(r'<[^>]+>', '', x))[:30] for x in st[:-1]}
    new = [x for x in new if nb(re.sub(r'<[^>]+>', '', x))[:30] not in have]   # a hymn that already has 'María Mater grátiæ'
    return '\n\n'.join(st[:-1] + new)
FIXHY = set()
def hymn9(spec, d=None, dox=None):
    """a 1909 hymn: spec = incipit or (incipit, word the right variant contains); dox = 'tp' | 'bvm' | None"""
    inc, must = (spec if isinstance(spec, tuple) else (spec, None))
    if inc in CM.HYMN_TEXT: la, e = CM.HYMN_TEXT[inc]
    if inc in FIXHY: return la, e    # printed in the feast itself, doxology included
    if inc in CM.HYMN_TEXT: pass
    else:
        q = nb(inc); c = [(la, e) for n, la, e in HYALL if n.startswith(q[:36])]
        if must: c = [x for x in c if nb(must) in nb(x[0])] or c
        la, e = c[0] if c else hymn(inc)
    if dox == 'tp' and d is not None:
        k = (d - easter(d.year)).days; which = 'ascens' if 39 <= k <= 48 else 'resurr'
        la, e = swap_doxology(la, which, 'la'), swap_doxology(e, which, 'en')
    elif dox == 'bvm': la, e = swap_doxology(la, 'bvm', 'la'), swap_doxology(e, 'bvm', 'en')
    return la, e
def resp9(r, lang):
    """Matins responsory (a, b, [verses], gloria); gloria: False | True | (repeat after verse, repeat after Gloria)"""
    a, b, vs, g = r
    rep_v = rep_g = None
    if isinstance(g, tuple): rep_v, rep_g = g
    dflt = ' '.join(b.split()[:3]).rstrip(',:;.') + '.'
    rep_v = rep_v or dflt; rep_g = rep_g or rep_v
    if lang == 'en': a, b, vs = ant_en(a), ant_en(b), [ant_en(v) for v in vs]
    out = ['<r>℟.</r> %s * %s' % (a, b)]
    for v in vs: out.append('<r>℣.</r> %s %s' % (v, rep_v if lang == 'la' else ''))
    if g and not (isinstance(g, tuple) and g[1] is False): out.append(('<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. %s' % rep_g) if lang == 'la' else '<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost.')
    return '\n'.join(x.rstrip() for x in out)
def v1resp(r, lang):
    """the Responsory of I Vespers: (a, b, verse, repeat after verse, repeat after Gloria)"""
    a, b, v, rv, rg = r
    if lang == 'la': return '<r>℟.</r> %s * %s\n<r>℣.</r> %s %s\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. %s\n\n' % (a, b, v, rv, rg)
    return '<r>℟.</r> %s * %s\n<r>℣.</r> %s\n<r>℣.</r> Glory be to the Father, and to the Son, and to the Holy Ghost.\n\n' % (ant_en(a), ant_en(b), ant_en(v))
def chapter_of(F, part):
    c = F[part]['cap'] if isinstance(F.get(part), dict) else None
    while isinstance(c, str): c = F[c]['cap']
    return c
def cap_hymn9(cap, hy, vr, d, dox=None, resp=None, head=('Capitulum Hymnus Versus', 'Chapter Hymn Verse')):
    ref, txt = cap; hla, hen = hymn9(hy, d, dox)
    e = en(txt) or txt
    la = '<h>%s</h>\n<r>%s</r>\n<c>%s</c>%s\n<r>℟.</r> Deo grátias.\n\n%s<r>Hymnus</r>\n%s\n\n%s' % (head[0], ref, txt[0], txt[1:], v1resp(resp, 'la') if resp else '', hla, VR(vr, 'la'))
    en_ = '<h>%s</h>\n<r>%s</r>\n<c>%s</c>%s\n<r>℟.</r> Thanks be to God.\n\n%s<r>Hymn</r>\n%s\n\n%s' % (head[1], ref, e[0], e[1:], v1resp(resp, 'en') if resp else '', hen, VR(vr, 'en'))
    return put(la, en_)
def good_lessons(ls):
    out = {}
    for x in ls or []:
        try: n = int(x.get('n'))
        except Exception: continue
        m = re.match(r'(?:vulgate|DO) ([\d.]+)', str(x.get('src', '')))
        if n in out or not m or float(m.group(1)) < 0.75 or len(x.get('la', '')) < 80: 
            out.setdefault(n, None); continue
        out[n] = dict(x, n=n)
    return out
def lesson9(n, x, bl, rsp, lang_note):
    la = ['<h>Lectio %s</h>' % ROMN[n], *JUBE9, '<r>Benedictio.</r> ' + bl[0], '<r>℟.</r> Amen.']
    en_ = ['<h>Lesson %d</h>' % n, *JUBE9_EN, '<r>Blessing.</r> ' + bl[1], '<r>℟.</r> Amen.']
    if x:
        t = x['la']
        ok = 'verified' in str(x.get('src', '')) or machine_ok([t, x.get('gospel') or '']) and head_ok(x.get('homily_head') or '')
        if ok and x.get('ref'): la.append('<r>%s</r>' % x['ref']); en_.append('<r>%s</r>' % x['ref'])
        if ok and x.get('gospel'):
            la.append('<c>%s</c>%s' % (x['gospel'][0], x['gospel'][1:])); en_.append(ant_en(x['gospel']))
            if x.get('homily_head'): la.append('<r>%s</r>' % x['homily_head']); en_.append('<r>%s</r>' % x['homily_head'])
        if ok: la.append('<c>%s</c>%s' % (t[0], t[1:])); en_.append(x.get('en') or t)
        else: la.append('<n>%s</n>' % lang_note[0]); en_.append('<n>%s</n>' % lang_note[1])
    else:
        la.append('<n>%s</n>' % lang_note[0]); en_.append('<n>%s</n>' % lang_note[1])
    if x and ok and 'Convertímini ad me, et salvi éritis.' in x['la'][-60:]: la.append('<r>℟.</r> Deo grátias.'); en_.append('<r>℟.</r> Thanks be to God.')     # p. 295, as in lesson9r
    else: la.append('Tu autem, Dómine, miserére nostri.\n<r>℟.</r> Deo grátias.'); en_.append('But thou, O Lord, have mercy on us.\n<r>℟.</r> Thanks be to God.')
    if rsp:
        la.append('\n<h>Responsorium %s</h>\n' % ROMN[n] + resp9(rsp, 'la')); en_.append('\n<h>Responsory</h>\n' + resp9(rsp, 'en'))
    return put('\n'.join(la), '\n'.join(en_))
FEAST_NOTE = []
def noct_of_feria(w): return {0: 0, 1: 0, 4: 0, 2: 1, 5: 1, 3: 2, 6: 2}[w]
def feast_matins(d, s, w, F, fe, o, rk):
    tp = F.get('_tp'); M_ = F['mat']; three = fe['rank'] == 'Tres Lectiones'
    rows = [put('<h>Ante Matutinum</h>\n<n>Pater noster et Credo in Deum secreto.</n>', '<h>Before Matins</h>\n<n>Our Father and the Apostles\' Creed silently.</n>'),
            lib_row('mat_incipit', lambda t, l: laus(t, l, s))]
    inv = (o or {}).get('invit') if (o or {}).get('invit') and len(o['invit']) < 160 and '*' in o['invit'] else None
    if three and not tp: inv = inv or (M_.get('tl') or {}).get('invit')
    rows.append(invit_row(inv or M_['invit'], 9))
    hla, hen = hymn9(M_['hymn'], d, 'tp' if tp and F.get('v1', {}).get('tp_stanzas') else ('bvm' if F['_cn'] == 'bvm' else None))
    rows.append(put('<h>Hymnus</h>\n' + hla, '<h>Hymn</h>\n' + hen))
    PL = good_lessons((o or {}).get('lessons')); has_proper = bool((o or {}).get('lessons'))
    CL = {}
    for c in lesson_chain(F['_cn']):
        for x in CLES.get(c, []): CL.setdefault(x['n'], x)
    bset = M_.get('benedictiones')
    def bless(n, noc):
        if bset: return bset[n - 1], en(bset[n - 1]) or bset[n - 1]
        return BEN[noc][(n - 1) % 3], BEN_EN[noc][(n - 1) % 3]
    def lesson_src(n):
        if PL.get(n): return PL[n]
        if has_proper and n in PL: return None    # the feast prints its own lesson n, not yet verified: never the Common's in its place    # a proper legend exists but its text is not clean yet
        return CL.get(n)
    NOTE = ('Lectio (in præparatione).', 'Lesson (in preparation).')
    if tp:
        noc = noct_of_feria(w); ps, ants, v = M_['noct'][noc]
        if M_.get('op_rule') and re.search(r'O\.\s?P|Ord', fe['title']):
            ps0, ants0, _ = M_['noct'][0]; rows += psalm_rows([ps0], None, ('In Nocturno', 'Nocturn'), single=None) if False else []
            rows += psalm_rows([[p] for p in ps0], [alla(a) for a in ants0], ('In Nocturno', 'Nocturn')); rows.append(vr_row(M_['op_v']))
        else:
            rows += psalm_rows([[p] for p in ps], None, ('In Nocturno', 'Nocturn'), single=M_['ant']); rows.append(vr_row([alla(v[0]), alla(v[1])]))
        rs = M_['resp']
        if M_.get('resp_by_noct') or not isinstance(rs, list) or len(rs) != 3:
            base9 = cres(F['_cn'])['mat']['resp']; rs = [(a, alla(b), vv, g) for a, b, vv, g in base9[3 * noc:3 * noc + 3]]
        for i in range(3):
            n = [1, 4, 5][i]; x = lesson_src(n) if i else (lesson_src(1) or lesson_src(4))
            rows.append(lesson9(i + 1, x, bless(3 * noc + i + 1, noc), rs[i], NOTE))
        rows.append(put('<h>Te Deum</h>\n<r>Canticum SS. Ambrosii et Augustini</r>\n%s' % TEDEUM[0], '<h>Te Deum</h>\n%s' % TEDEUM[1]))
        return rows
    if three:
        tl = M_.get('tl') or {}
        allps = [p for noc in M_['noct'] for p in noc[0]]
        rows += psalm_rows([[p] for p in allps], None, ('In Nocturno', 'Nocturn'), single=tl.get('ant') or M_['noct'][0][1][0])
        rows.append(vr_row(M_['noct'][0][2]))
        noc = noct_of_feria(w); rs = M_['resp'][3 * noc:3 * noc + 3]
        if F['_cn'] in ('virg', 'virg_mart'): rs = M_['resp'][6:9]
        for i in range(3):
            x = PL.get(i + 1) or (PL.get(4 + i) if i == 2 else None)
            rows.append(lesson9(i + 1, x, bless(i + 1, 0), rs[i], NOTE))
        return rows
    for ni in range(3):
        ps, ants, v = M_['noct'][ni]
        head = ('In %s Nocturno' % ['I', 'II', 'III'][ni], '%s Nocturn' % ['First', 'Second', 'Third'][ni])
        rows += psalm_rows([[p] for p in ps], ants, head)
        rows.append(vr_row(v))
        for k in range(3):
            n = 3 * ni + k + 1
            rows.append(lesson9(n, lesson_src(n), bless(n, ni), M_['resp'][n - 1], NOTE))
    if not (rk == 1 and s in ('sept', 'cin', 'quad', 'pass')):
        rows.append(put('<h>Te Deum</h>\n<r>Canticum SS. Ambrosii et Augustini</r>\n%s' % TEDEUM[0], '<h>Te Deum</h>\n%s' % TEDEUM[1]))
    return rows
def clean_proper(o, k, maxlen=420):
    v = (o or {}).get(k)
    if not v or not isinstance(v, str) or len(v) > maxlen or re.search(r'Psalm|pag\.|Capitul|Hymnus|Ana\.|\bT\.|\?\.', v): return None
    return v
def feast_oratio(d, fe, F):
    t0 = re.sub(r'\s*\(translatum\)', '', fe['title'])
    if (PFIX.get(t0) or {}).get('oratio'): return PFIX[t0]['oratio']
    o = san_oratio(d, fe['title'])
    if o and re.search(r'prævení|vigíli', o, re.I): o = None
    return o or F.get('oratio')
def feast_lauds(d, s, w, F, fe, o, rk, oratio, comms):
    tp = F.get('_tp'); La = F['laud']; three = fe['rank'] == 'Tres Lectiones'
    v = F['al']
    inc_la, inc_en = ordl9('incipit_laud')
    rows = [put(laus(inc_la.replace('<h>Incipit</h>\n', '<h>Incipit</h>\n' + VR(v, 'la') + '\n'), 'la', s), laus(inc_en.replace('<h>Start</h>\n', '<h>Start</h>\n' + VR(v, 'en') + '\n'), 'en', s))]
    ants = La['ant'] if not F.get('add_alleluia') else [alla(a) for a in La['ant']]
    pl = (o or {}).get('laudes')
    if isinstance(pl, list) and len(pl) == 5 and all(isinstance(a, str) and len(a) < 300 for a in pl) and not tp: ants = pl
    groups = P['LAUDS_SUN_SEPT'] if s in ('sept', 'quad', 'pass', 'cin') else P['LAUDS_SUN']
    rows += psalm_rows(groups, None, single=ants[0]) if three else psalm_rows(groups, ants)
    vr = La['vr'] if not F.get('add_alleluia') else [alla(x) for x in La['vr']]
    dox = 'tp' if tp and La.get('tp_stanzas') else ('bvm' if F['_cn'] == 'bvm' else None)
    rows.append(cap_hymn9(chapter_of(F, 'laud'), La['hymn'], vr, d, dox))
    b = clean_proper(o, 'bened') or (alla(La['bened']) if F.get('add_alleluia') else La['bened'])
    rows.append(gospel_row('b', b))
    rows.append(oratio_row(False, oratio))
    rows += comms('Laudes')
    rows.append(lib_row('conclusio'))
    return rows, ants
NOMINA = re.compile(r'^(Deus|De[io]|Dómin|Christ|Jesu|Jesus|María|Marí|Spirit|Spírit|Patr|Fíli|Sanct|Israël|Jerúsalem|Sion)')
def lc1(x):
    """lower-case the first letter of a joined clause, except a sacred or proper name"""
    return x if not x or NOMINA.match(x) else x[0].lower() + x[1:]
def rbr(r1, r2, rv, alle, lang):
    """short responsory of the Hours; alle = the Totum Duplex form with a double Allelúja"""
    if lang == 'en':
        return '<r>℟.br.</r> %s\n<r>℣.</r> %s' % (ant_en(r1 + ' ' + r2), ant_en(rv))
    if alle and 'allelúia' not in r2.lower():
        R = (r1.rstrip(' ,:;') + ' ' + lc1(r2)).rstrip(' .,:;')
        return '<r>℟.br.</r> %s, * Allelúia, allelúia. %s.\n<r>℣.</r> %s Allelúia.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. %s.' % (R, R, rv.rstrip(' .,:;') + '.', R)
    rep1 = r1.rstrip(' ,:;'); rep2 = r2.rstrip(' .,:;')
    return '<r>℟.br.</r> %s * %s %s, %s.\n<r>℣.</r> %s %s.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. %s, %s.' % (r1, r2, rep1, lc1(rep2), rv, rep2, rep1, lc1(rep2))
def feast_little(d, s, w, hour, F, fe, ants, oratio, rk):
    tp = F.get('_tp')
    rows = [ord_row('incipit_prime' if hour == 'Prima' else 'incipit', lambda t, l: laus(t, l, s))]
    dox = 'bvm' if F['_cn'] == 'bvm' else None
    hla, hen = hymn9(P['HOUR_HYMN'][hour], d, dox); rows.append(put('<h>Hymnus</h>\n' + hla, '<h>Hymn</h>\n' + hen))
    a = ants[{'Prima': 0, 'Tertia': 1, 'Sexta': 2, 'Nona': 4}[hour]]
    groups = P['PRIME_PS'] if hour == 'Prima' else P['HOUR_PS'][hour]
    rows += psalm_rows(groups, None, single=a)
    if hour == 'Prima':
        pv = 'Qui natus es de Vírgine María.' if F['_cn'] == 'bvm' else 'Qui surrexísti a mórtuis.' if tp else 'Qui sedes ad déxteram Patris.'
        cap = ('1. Tim. 1.', 'Regi sæculórum immortáli, et invisíbili, soli Deo honor et glória in sæcula sæculórum. Amen.')
        la = '<h>Capitulum Responsorium Versus</h>\n<r>%s</r>\n<c>%s</c>%s\n<r>℟.</r> Deo grátias.\n\n' % (cap[0], cap[1][0], cap[1][1:])
        if tp: la += '<r>℟.br.</r> Jesu Christe Fili Dei vivi miserére nobis, * Allelúia, allelúia. Jesu Christe.\n<r>℣.</r> %s Allelúia, allelúia.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. Jesu Christe.\n\n' % pv     # vol. 1 pdf 593
        else: la += '<r>℟.br.</r> Jesu Christe Fili Dei vivi * Miserére nobis. Jesu Christe.\n<r>℣.</r> %s Miserére nobis.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. Jesu Christe.\n\n' % pv
        la += '<r>℣.</r> Exsúrge Dómine ádjuva nos%s.\n<r>℟.</r> Et líbera nos propter nomen tuum%s.' % ((', allelúia',) * 2 if tp else ('', ''))
        en_ = '<h>Chapter Responsory Verse</h>\n<r>%s</r>\n%s\n<r>℟.</r> Thanks be to God.\n\n<r>℟.br.</r> Jesus Christ, Son of the living God, * Have mercy on us.\n<r>℣.</r> %s\n\n<r>℣.</r> Arise, O Lord, help us.\n<r>℟.</r> And deliver us for thy name\'s sake.' % (cap[0], en(cap[1]) or cap[1], ant_en(pv))
        rows.append(put(la, en_))
        rest = little(d, s, 0, 'Prima')     # a feast: Regi sæculórum, so In hac hora (p. 301)
        i = next((k for k, r in enumerate(rest) if 'Capitulum Responsorium' in COMMON[r[0]]), None)
        rows += rest[i + 1:] if i is not None else []
        return rows
    t = F[{'Tertia': 't', 'Sexta': 's', 'Nona': 'n'}[hour]]
    ref, txt = t[0], t[1]
    if isinstance(txt, str) and txt in ('v1', 'laud'): txt = chapter_of(F, txt)[1]
    r1, r2, rv, V, R = t[2:]
    alle = rk >= 4 and s not in ('sept', 'cin', 'quad', 'pass') and not tp
    if F.get('add_alleluia') and tp: r2 = 'Allelúia, allelúia.' if 'allelúia' not in r2.lower() else r2; V, R = alla(V), alla(R)
    e = en(txt) or txt
    la = '<h>Capitulum Responsorium Versus</h>\n<r>%s</r>\n<c>%s</c>%s\n<r>℟.</r> Deo grátias.\n\n%s\n\n%s' % (ref, txt[0], txt[1:], rbr(r1, r2, rv, alle, 'la'), VR([V, R], 'la'))
    en_ = '<h>Chapter Responsory Verse</h>\n<r>%s</r>\n%s\n<r>℟.</r> Thanks be to God.\n\n%s\n\n%s' % (ref, e, rbr(r1, r2, rv, alle, 'en'), VR([V, R], 'en'))
    rows.append(put(la, en_))
    rows.append(oratio_row(False, oratio))
    rows.append(lib_row('conclusio'))
    return rows
def feast_vespers(d, s, w, F, fe, o, which, oratio, comms, ants_l=None, split_from=None):
    """which = 1 (I Vespers, on the eve) or 2; split_from = (F, fe, o, oratio) of the following feast when Vespers are divided
    'a capitulo de sequenti'"""
    tp = F.get('_tp'); rk = RV.get(fe['rank'] or '', 0)
    rows = [lib_row('incipit', lambda t, l: laus(t, l, s))]
    if which == 1:
        V1 = F['v1']; ant = V1['ant'] if not F.get('add_alleluia') else alla(V1['ant'])
        if rk >= 4 and V1.get('ps', 'lp') == 'lp': rows += psalm_rows(LP, None, single=ant)
        elif rk >= 2: g, _ = P['VESP'][str(w)]; rows += psalm_rows(g, None, single=ant)
        else: g, a = P['VESP'][str(w)]; rows += psalm_rows(g, a)
    else:
        V2 = F['v2']; ant = V2.get('ant') or (ants_l[0] if ants_l else F['laud']['ant'][0])
        if F.get('add_alleluia'): ant = alla(ant)
        rows += psalm_rows([[p] for p in V2.get('ps') or cres(F['_cn'])['v2']['ps']], None, single=ant)
    if split_from:
        F, fe, o, oratio = split_from; which = 1; tp = F.get('_tp'); rk = RV.get(fe['rank'] or '', 0)
        rows.append(note_row('A capítulo de sequénti: %s.' % fe['title'], 'From the chapter, of the following feast: %s.' % fe['title']))
    part = 'v1' if which == 1 else 'v2'
    X = F[part]
    vr = X.get('vr') or F['v1']['vr']
    if F.get('add_alleluia'): vr = [alla(x) for x in vr]
    hy = X.get('hymn') or F['v1']['hymn']
    dox = 'tp' if tp and (X.get('tp_stanzas') or F['v1'].get('tp_stanzas')) else None
    rows.append(cap_hymn9(chapter_of(F, part) if X.get('cap') else chapter_of(F, 'v1'), hy, vr, d, dox, resp=F['v1'].get('resp') if which == 1 and rk >= 3 else None))
    m = clean_proper(o, 'magn1' if which == 1 else 'magn2') or X.get('magn')
    if F.get('add_alleluia'): m = alla(m)
    rows.append(gospel_row('m', m))
    rows.append(oratio_row(False, oratio))
    rows += comms('Vespera')
    rows.append(lib_row('conclusio'))
    return rows
def proper_entry(d, title):
    """the extracted Sanctorale entry (offices.py) of a feast, matched by date and name"""
    md = d.strftime('%m-%d'); best, br = None, 0.0; tn = nb(title)
    for k, o in OFF.items():
        if not k.startswith('S:' + md + ':'): continue
        r_ = difflib.SequenceMatcher(None, tn[:40], nb(o.get('title', ''))[:40]).ratio()
        if r_ > br: best, br = o, r_
    return best if br >= 0.45 else None

def office_season(d, s):
    """the season used for a feast's Office on a day whose Tempore is wholly proper but admits feasts"""
    # B. Gundisalvi within the octave of the Epiphany is not in Paschal time: Compline has Te lucis with the strophe 'Glória tibi Dómine, qui
    # apparuísti', 'in fine omnium Hymnorum ejusdem metri, etiam de Sanctis per Octavam Epiphaniæ' (vol. 1 p. 247, pdf 333)
    if s == 'nat': return 'nat'
    if s in ('pent', 'tri'): return 'pasch' if (d - easter(d.year)).days < 49 else 'pt'
    return s
FD_CACHE = {}
PROP = {}
try:
    for _k, _v in json.load(open(os.path.join(HERE, 'propers1909.json'), encoding='utf-8')).items(): PROP[_k.split('|', 1)[1]] = _v
except FileNotFoundError: pass
# the dots reading of the Sanctorale (Joseph's laptop, 12 Dec 2026; tools/b09/mkdots.py, proper.py with B09_OCRDIR): Joseph chose
# "Live now, marked": where a feast has no entry read by eye, its own pieces are taken from this reading when every word is known
# (machine_ok), and the Office says that it is a machine reading not yet checked by eye (o['machine'])
DOTS = {}
# OFF (12 Dec 2026, same day): the parse of the dots reading can file one feast's pieces under another when a heading is missed
# (B. Sebastian Maggi, 16 Dec, got the antiphons of the Exspectatio partus, 18 Dec). Taken only per feast once its chunk is
# checked (tools/b09/dots_ok.json: titles whose pieces were checked to belong to them).
_DOTS_OK = set(json.load(open(os.path.join(HERE, 'dots_ok.json')))) if os.path.exists(os.path.join(HERE, 'dots_ok.json')) else set()
for _f in sorted(glob.glob(os.path.join(HERE, 'propers1909_dots*.json'))) if _DOTS_OK else []:
    for _k, _v in json.load(open(_f, encoding='utf-8')).items():
        if _v and _k.split('|', 1)[1] in _DOTS_OK: DOTS[_k.split('|', 1)[1]] = _v
PFIX = {}
try: PFIX = json.load(open(os.path.join(HERE, 'propers_fix.json'), encoding='utf-8'))
except FileNotFoundError: pass
for _f in sorted(glob.glob(os.path.join(HERE, 'fix', '*.json')), key=lambda f: (f.endswith('r2_rules.json'), f)):   # one file per helper / stretch of the calendar, same format; r2_rules.json (22 Dec 2026) last
    try:   # entries for the same feast in several files are merged key by key (fix/h00.json adds prayers to b05's octave)
        for _k, _v in json.load(open(_f, encoding='utf-8')).items():
            if _k.startswith('_'): continue
            PFIX[_k] = dict(PFIX[_k], **_v) if isinstance(PFIX.get(_k), dict) and isinstance(_v, dict) else _v
    except Exception as _e: print('fix file', _f, _e)
# fix/s_proper.json: an octave day printing 'In tribus Nocturnis, Psalmi, Antiphonæ et ℣℣. ut in Festo' and 'AD LAUDES ET HORAS. Omnia
# ut in Festo' (Octava Omnium Sanctorum, vol. 2 p. 954, 957) takes the feast's pieces under its own ('ut_in_festo' = the feast's key);
# the feast's own I Vespers prayer is not taken (the octave day prints its own Oratio at I Vespers, p. 953)
for _k, _v in list(PFIX.items()):
    if isinstance(_v, dict) and isinstance(PFIX.get(_v.get('ut_in_festo')), dict):
        _b = {k_: v_ for k_, v_ in PFIX[_v['ut_in_festo']].items() if k_ not in ('pages', 'title', 'rank', 'rubrics', 'note', 'not_ok', 'v1.oratio', 'comm', 'common', 'lessons', 'lesson_heads', 'resp', 'gospel7', 'homily7')}
        PFIX[_k] = dict(_b, **_v)
R2_9 = json.load(open(os.path.join(HERE, 'fix', 'r2_rules.json'), encoding='utf-8'))      # the tables of the second round (keys '_...')
# The Common of Our Lady, 'IN FESTIS B. MARIÆ VIRGINIS' (vol. 1 pp. 1*-11*, pdf 1307-1317), for every feast on that Common that prints nothing else:
# 'AD UTRUMQUE COMPLETORIUM. Super Psalmos Aña. Virgo María, non est tibi símilis ... In fine Hymni dicantur duæ Strophæ María Mater. et Glória tibi ...
# Dicantur etiam ad Laudes et ad omnes Horas, Vesperis tantum exceptis. Ad Nunc dimittis Aña. Corde et ánimo' (p. 1*); 'AD PRIMAM. R. Jesu Christe.
# V. Qui natus es de Vírgine María.' (p. 10*, pdf 1316); her blessings before the lessons (p. xij, pdf 86; 'nisi quando Officium est de B. Maria V.,
# cujus propriæ Benedictiones positæ sunt ante Psalterium', p. 295, pdf 381)
BVMC9 = R2_9['_bvm']
def bvmdef9():
    for t_ in {c_['title'] for e_ in CAL.values() for c_ in e_ if c_['rank'] in ('Totum Duplex', 'Duplex')} | {k_ for k_ in PFIX if isinstance(PFIX[k_], dict) and PFIX[k_].get('common') == 'bvm'}:
        if t_.startswith('Octava') or common_of(t_) != 'bvm': continue
        X_ = PFIX.setdefault(t_, {})
        if not (isinstance(X_.get('compl'), dict) and X_['compl'].get('nunc_ant')): X_['compl'] = BVMC9['compl']
        for k_ in ('hymn_dox', 'benedictions'):
            if not X_.get(k_): X_[k_] = BVMC9[k_]
        if not (X_.get('prime') or {}).get('resp_verse') and not (X_.get('prime') or {}).get('rb_vr'): X_['prime'] = dict(X_.get('prime') or {}, rb_vr=BVMC9['rb_vr'])
        SPROP9.add(t_)
def with_proper(F, o, title):
    """the feast's own pieces over its Common. ONLY texts verified by eye against the page images are used (propers_fix.json and
    fix/*.json; EYEPASS.md): explicit pieces, and the machine reading (propers1909.json) when its entry says 'ok' (after 'sub').
    An unverified machine reading is never shown: its lessons only mark that the feast prints lessons of its own (so that the
    Common's are not put in their place) when the feast has no verified entry yet."""
    M0 = PROP.get(title) or {}; X = PFIX.get(title) or {}; MD = DOTS.get(title) or {}
    # an entry that only gives the prayer (fix/h00.json) says nothing about the feast's lessons: treat it as no entry here
    X = {k: v for k, v in X.items() if k not in ('pages', 'note', 'oratio', 'at')}
    # the old machine reading of the Sanctorale (offices1909.json: magn, bened, laudes, invit …) was never verified: only its title is kept
    o = {k: v for k, v in (o or {}).items() if k in ('title', 'rank')}
    if not M0 and not X and not MD: return F, o
    P = {}
    if X.get('ok'):
        def sb(v):
            if isinstance(v, str):
                for a_, b_ in X.get('sub', []): v = v.replace(a_, b_)
                return v
            if isinstance(v, dict): return {k: sb(x) for k, x in v.items()}
            if isinstance(v, list): return [sb(x) for x in v]
            return v
        P = sb(M0); no = set(X.get('not_ok', []))
        P['lessons'] = [dict(x, src='DO 1.00 (verified by eye)') for x in P.get('lessons', []) if ('lectio %s' % x.get('n')) not in no]
        for sec in ('v1', 'mat', 'laud', 'v2'):
            if isinstance(P.get(sec), dict): P[sec] = {k: v for k, v in P[sec].items() if '%s.%s' % (sec, k) not in no}
        for x in P['lessons']:
            if x.get('resp') and ('resp %s' % x.get('n')) in no: x.pop('resp')
    mach = []
    if MD and not X.get('ok'):   # the machine reading where nothing was read by eye: each piece only when all its words are known
        for sec in ('v1', 'mat', 'laud', 'v2'):
            for k, v in (MD.get(sec) or {}).items():
                if isinstance(v, (str, list)) and v and machine_ok(v) and '%s.%s' % (sec, k) not in X and not (P.get(sec) or {}).get(k):
                    P.setdefault(sec, {}); P[sec] = dict(P[sec], **{k: v}); mach.append('%s.%s' % (sec, k))
        if not P.get('lessons') and MD.get('lessons'):
            P['lessons'] = [dict(x, src='machine') for x in MD['lessons']]
            for x in P['lessons']:
                if x.get('resp') and not machine_ok([v for v in x['resp'].values() if isinstance(v, str)] + [v for v in x['resp'].get('v', []) if isinstance(v, str)]): x.pop('resp')
    F = dict(F)
    def get(sec, k):
        if '%s.%s' % (sec, k) in X: return X['%s.%s' % (sec, k)]
        return (P.get(sec) or {}).get(k)
    for sec, keys in (('v1', ('ant', 'ants', 'magn', 'resp', 'cap', 'vr')), ('laud', ('ant', 'bened')), ('v2', ('ant', 'magn'))):
        for k in keys:
            v = get(sec, k)
            if v and isinstance(F.get(sec), dict):
                if k == 'resp' and len(v) == 4: v = list(v) + [v[3]]
                if k == 'resp' and v[4] is False: v = list(v[:4]) + [v[3]]
                if k == 'vr' and F.get('_tp'): v = [alla(x) for x in v]   # Paschaltide: allelúja on a verified versicle
                F[sec] = dict(F[sec], **{k: tuple(v) if k in ('resp', 'vr') else v})
    if X.get('al'): F['al'] = tuple(alla(x) for x in X['al']) if F.get('_tp') else tuple(X['al'])
    for sec in ('v1', 'mat', 'laud', 'v2'):       # a hymn printed in the feast itself (verified by eye)
        hy = X.get(sec + '.hymn')
        if hy and isinstance(F.get(sec), dict):
            inc = hy[0].split(' / ')[0].rstrip(',.:;')
            q_ = nb(inc)[:18]; known = inc in CM.HYMN_TEXT or any(n.startswith(nb(inc)[:36]) for n, _, _ in HYALL) or any(kk.startswith(q_) or q_.startswith(kk) for kk in HYMN)
            if not (X.get('machine') and known): CM.HYMN_TEXT[inc] = (CM._hy(hy), CM._hy(hy)); FIXHY.add(inc)   # a machine reading never replaces a hymn known from elsewhere
            F[sec] = dict(F[sec], hymn=inc)
    M_ = dict(F['mat']); tp = F.get('_tp')
    iv = get('mat', 'invit')
    if iv and len(iv) < 220 and '*' in iv: M_['invit'] = iv
    na = get('mat', 'nants')
    if X.get('psalms') and not tp and len(M_.get('noct', [])) == 3 and len(X['psalms']) == 3:   # the feast prints its own Matins psalms
        M_['noct'] = [(list(X['psalms'][i]),) + tuple(M_['noct'][i][1:]) for i in range(3)]
    if na and not tp and len(M_.get('noct', [])) == 3 and len(na) == 3:
        nv = X.get('mat.nvr') or (P.get('mat') or {}).get('nvr') or [None] * 3
        nv = list(nv) + [None] * (3 - len(nv))
        M_['noct'] = [(M_['noct'][i][0], na[i] if len(na[i]) == len(M_['noct'][i][1]) else M_['noct'][i][1], tuple(nv[i]) if nv[i] and len(nv[i]) == 2 else M_['noct'][i][2]) for i in range(3)]
    if not tp and isinstance(M_.get('resp'), list) and len(M_['resp']) == 9:
        rs = {}
        for x in P.get('lessons', []):
            r = x.get('resp'); n = x.get('n')
            if r and isinstance(n, int) and 1 <= n <= 9 and r.get('a') and r.get('b'): rs[n] = (r['a'], r['b'], r.get('v') or [], bool(r.get('gloria')))
        for n, r in (X.get('resp') or {}).items():
            if str(n).isdigit() and 1 <= int(n) <= 9 and len(r) >= 4: rs[int(n)] = (r[0], r[1], r[2] if isinstance(r[2], list) else [r[2]], tuple(r[3]) if isinstance(r[3], list) else r[3])
        if rs: M_['resp'] = [rs.get(n, M_['resp'][n - 1]) for n in range(1, 10)]   # verified responsories; the others are the Common's, as the page directs
    F['mat'] = M_
    ls = list(P.get('lessons', []))
    if X.get('lessons'):
        def les(n, t):
            x = dict(n=int(n), la=t, src='DO 1.00 (verified by eye)', head=[], close=None)
            if X.get('gospel%s' % n): x['gospel'] = X['gospel%s' % n]; x['homily_head'] = X.get('homily%s' % n)
            return x
        ls = [x for x in ls if str(x.get('n')) not in X['lessons']] + [les(n, t) for n, t in X['lessons'].items() if str(n).isdigit() and isinstance(t, str)]
    XL = {k: v for k, v in X.items() if k in ('lessons', 'ok', 'resp', 'not_ok', 'sub') or k.startswith(('gospel', 'homily'))}   # antiphons/versicles alone say nothing about the lessons
    if not XL and MD.get('lessons'):   # not yet read by eye: the dots reading, marked (Joseph, 12 Dec 2026: "Live now, marked")
        ls = [dict(x, src='machine') for x in MD['lessons']]; mach.append('lessons')
    elif not XL and M0.get('lessons'):   # not yet read by eye: the feast's own lessons are marked 'in preparation', never shown unverified
        ls = [dict(x, src='doubtful') for x in M0['lessons']]
    if ls:
        o = dict(o or {}); o['lessons'] = sorted(ls, key=lambda x: x.get('n') or 0)
    elif XL:
        o = dict(o or {}); o.pop('lessons', None)
    if mach: o = dict(o or {}); o['machine'] = mach
    return F, o
def feast_day(d):
    """the winning feast of a day with a Common to render it: dict(fe, cn, F, o, rk) or None"""
    if d in FD_CACHE: return FD_CACHE[d]
    r = None; s = season(d)[0]; w = (d.weekday() + 1) % 7
    if not hard_proper(d):
        for c in ECAL.get(d, []):
            rk = RV.get(c['rank'] or '', 0)
            # Rubr. gen. § XIII n. 9 (vol. 1 p. xliv): 'in Feriam tertiam, vel quintam, vel Sabbatum ... nunquam potest de festis trium
            # Lectionum fieri Officium; sed hæc cedunt Officiis votivis destinatis pro dictis Feriis'; n. 6 (p. xliii): then 'fiet tunc
            # Memoria illius, quando transferri non potest' (vot_entries9 puts the votive Office only where nothing above three lessons is kept)
            if c.get('_vot') and c['rank'] == 'Officium votivum': break
            if rk >= 1 and (season(d)[3] or celeb9(d, c, rk)):
                if c.get('_vot'): break      # the weekday votive Office: votive9()
                if c.get('_oct'):            # a day within an Octave: the feast's Office read by eye (octE9)
                    O = c['_oct']; cn = feast_common(O['bd'], O['base'])
                    if cn:
                        F0, o0 = with_proper(NM.fill_all(common_full(cn, tp_of(d)), O['base']), proper_entry(O['bd'], O['base']), O['base'])
                        r = dict(fe=c, cn=cn, F=F0, o=o0, rk=rk, oct=O)
                    break
                cn = feast_common(d, re.sub(r'\s*\(translatum\)', '', c['title']))
                if cn:
                    ti0 = re.sub(r'\s*\(translatum\)', '', c['title'])
                    F0, o0 = with_proper(NM.fill_all(common_full(cn, tp_of(d)), c['title']), proper_entry(d, ti0), ti0)
                    r = dict(fe=c, cn=cn, F=F0, o=o0, rk=rk)
                break
    FD_CACHE[d] = r; return r
def day_rank(d):
    """rank of the Office of a day for concurrence (Vespers)"""
    if hard_proper(d): return 6
    s = season(d)[0]; w = (d.weekday() + 1) % 7
    for c in ECAL.get(d, []):
        rk = RV.get(c['rank'] or '', 0)
        if rk >= 1 and (season(d)[3] or celeb9(d, c, rk)): return rk
    if w == 0: return 5 if s in ('adv', 'sept', 'quad', 'pass') else 2.5
    return 0
def comm_ant(c, hour):
    """antiphon and versicle of a commemoration: the feast's proper Benedictus / Magnificat antiphon where clean, else its
    Common's (Lauds: Benedictus antiphon and Lauds versicle; Vespers: of I Vespers for tomorrow's feast, else of II Vespers)"""
    try:
        cn = feast_common(c['_d'], c['title'])
        if not cn or cn not in CM.C: return None
        F = NM.fill_all(common_full(cn, tp_of(c['_d'])), c['title'])
        # the feast's own antiphon only when read by eye (fix files); the machine reading (propers1909/offices) misfiles
        # antiphons, e.g. St Mary Magdalene's 'In diébus illis: Múlier' under St Jerome Emiliani (1909 p. 609 prints no antiphon)
        X = PFIX.get(re.sub(r'\s*\(translatum\)', '', c['title'])) or {}
        if hour == 'Laudes': a = X.get('laud.bened') or F['laud'].get('bened'); v = X.get('laud.vr') or F['laud'].get('vr')
        elif c.get('_v1'): a = X.get('v1.magn') or F['v1'].get('magn'); v = X.get('v1.vr') or F['v1'].get('vr')
        else: a = X.get('v2.magn') or F.get('v2', {}).get('magn') or F['v1'].get('magn'); v = X.get('v2.vr') or F.get('v2', {}).get('vr') or F['v1'].get('vr')
        if not a or not v: return None
        if not machine_ok(a): a = F['laud'].get('bened') if hour == 'Laudes' else (F['v1'].get('magn') if c.get('_v1') else (F.get('v2', {}).get('magn') or F['v1'].get('magn')))
        if not a: return None
        if F.get('_tp') or F.get('add_alleluia'): a, v = alla(a), [alla(x) for x in v]
        return a, v
    except (KeyError, TypeError):
        return None
def comm_rows(entries):
    def f(hour):
        out = []
        for c in entries:
            if c['rank'] in (None, ''): continue
            X = PFIX.get(re.sub(r'\s*\(translatum\)', '', c['title'])) or {}
            at = mem_at9(c['title'])   # Hours the page prints the Memoria at ('v1', 'laud', 'v2'), e.g. 'In Laudibus Memoria' (1909 p. 673)
            if at and ('laud' if hour == 'Laudes' else 'v1' if c.get('_v1') else 'v2') not in at: continue
            orat = X.get('oratio') or san_oratio(c['_d'], c['title'])   # the prayer read by eye first (fix files)
            if orat and re.search(r'prævení', orat) and not X.get('oratio'): orat = None
            if orat: orat = NM.fill(orat, c['title'])
            la = '<h>Commemoratio</h>\n<n>%s%s</n>' % (c['title'], '' if orat else ' (Oratio in præparatione)')
            en_ = '<h>Commemoration</h>\n<n>%s%s</n>' % (c['title'], '' if orat else ' (prayer in preparation)')
            av = comm_ant(c, hour)
            if av:
                a, v = av
                la += '\n<r>Ant.</r> %s\n%s' % (a, VR(v, 'la')); en_ += '\n<r>Ant.</r> %s\n%s' % (ant_en(a), VR(v, 'en'))
            if orat: la += '\n<c>O</c>rémus.\n<c>%s</c>%s\n<r>℟.</r> Amen.' % (orat[0], orat[1:]); en_ += '\n<c>L</c>et us pray.\n%s\n<r>℟.</r> Amen.' % (en(orat) or orat)
            out.append(put(la, en_))
        return out
    return f
# Rubr. gen. § XII (vol. 1 p. xliij): 'FESTUM tunc dicitur solam Memoriam habere, cum per Antiphonam, Versiculum, et Orationem celebratur,
# vel in Laudibus tantum ut aliqua; vel in primis Vesperis, et in Laudibus, ut alia plura ... Omnia tamen hujusmodi festa in
# peculiaribus suis locis notantur in corpore Breviarii': never at II Vespers. The Hours the book prints for the Memoriae that the eye
# files do not carry ('at'), from the rubric line on the feast's page (labels of the 1909 volumes; pdf pages of the feast's unit):
MEMAT9 = {('01-18', 'Prisc'): (['v1', 'laud'], 'vol. 1 pdf 912-917: In j. Vesperis et Laudibus Memoria S. Priscæ'),
          ('01-19', 'Felic'): (['v1', 'laud'], 'vol. 1 pdf 917-919: In j. Vesperis et Laudibus Memoria S. Felicis'),
          ('01-23', 'Emerent'): (['v1', 'laud'], 'vol. 1 pdf 930-938: In j. Vesperis et Laudibus Memoria S. Emerentianæ'),
          ('01-24', 'Timoth'): (['v1', 'laud'], 'vol. 1 pdf 938-939: In j. Vesperis et Laudibus Memoria S. Timothei'),
          ('01-26', 'Polycarp'): (['v1', 'laud'], 'vol. 1 pdf 945-947: In j. Vesperis et Laudibus Memoria S. Polycarpi'),
          ('01-27', 'Julian'): (['v1', 'laud'], 'vol. 1 pdf 947-948: In j. Vesperis et Laudibus Memoria S. Juliani'),
          ('01-28', 'Agnet'): (['v1', 'laud'], 'vol. 1 pdf 949-955: In j. Vesperis et Laudibus fiat Memoria de S. Agnete ... secundo'),
          ('01-29', 'Octava'): (['v1', 'laud'], 'vol. 1 pdf 955-957: In j. Vesperis et Laudibus Memoria de Octava die S. Vincentii'),
          ('01-29', 'Pauli'): (['v1', 'laud'], 'vol. 1 pdf 955-957: Item in j. Vesperis et Laudibus Memoria S. Pauli primi Eremitæ'),
          ('02-06', 'Vedast'): (['v1', 'laud'], 'vol. 1 pdf 976-977: In j. Vesperis Memoria SS. Vedasti et Amandi; Memoria (Laudes); Ordo 1913, 5-6 Feb'),
          ('02-09', 'Apollon'): (['v1', 'laud'], 'vol. 1 pdf 981-982: In j. Vesperis et Laudibus Memoria S. Apolloniæ'),
          ('02-21', 'Valentin'): (['v1', 'laud'], 'vol. 1 pdf 1015-1016: In j. Vesperis et Laudibus Memoria S. Valentini'),
          ('10-05', 'Placid'): (['v1', 'laud'], 'vol. 2 pdf 948-949: In j. Vesperis et Laudibus Memoria SS. Placidi ac Sociorum'),
          ('10-11', 'Leodegar'): (['v1', 'laud'], 'vol. 2 pdf 963: MEMORIA IN I. VESPERIS ET LAUDIBUS'),
          ('10-14', 'Callist'): (['v1', 'laud'], 'vol. 2 pdf 966-968: In j. Vesperis et Laudibus Memoria S. Callisti; Ordo 1913, 13-14 Oct'),
          ('10-20', 'Sergi'): (['laud'], 'vol. 2 pdf 979: In Laudibus Memoria SS. Sergii, Bacchi, Marcelli et Apuleii'),
          ('10-22', 'Hilarion'): (['v1', 'laud'], 'vol. 2 pdf 983-985: In j. Vesperis et Laudibus Memoria S. Hilarionis'),
          ('11-11', 'Menn'): (['laud'], 'vol. 2 pdf 1051-1057: In Laudibus Memoria S. Mennæ; Ordo 1913 and 1916, 10-11 Nov'),
          ('08-11', 'Tiburt'): (['v1', 'laud'], 'vol. 2 pp. 682, 684, pdf 764, 766: I Vespers of the octave day of S. Dominic, \'Deinde fiat Memoria de S. Tiburtio Martyre. Aña. Inclytus Martyr\''),
          ('11-13', 'Brit'): (['laud'], 'vol. 2 pdf 1060-1061: In Laudibus Memoria S. Britii; Ordo 1913, 12-13 Nov'),
          ('11-24', 'Chrysogon'): (['v1', 'laud'], 'vol. 2 pdf 1088-1090: In j. Vesperis et Laudibus Memoria S. Chrysogoni; Ordo 1913, 23-24 Nov'),
          ('11-27', 'Vital'): (['v1', 'laud'], 'vol. 2 pdf 1098-1100: In j. Vesperis et Laudibus Memoria SS. Vitalis et Agricolæ; Ordo 1913, 26-27 Nov'),
          ('11-29', 'Saturnin'): (['laud'], 'vol. 2 pdf 1102-1103 (vol. 1 pdf 771-772): In Laudibus Memoria S. Saturnini'),
          ('12-02', 'Bibian'): (['v1', 'laud'], 'vol. 1 pdf 777-780 (vol. 2 pdf 1109-1111): Ad Memoriam S. Bibianæ in j. Vesperis ... in Laudibus; Ordo 1913, 1 Dec'),
          ('12-07', 'Octava'): (['v1', 'laud'], 'vol. 1 pdf 787-788: IN OCTAVA S. ANDREÆ. MEMORIA IN I. VESP. ET LAUD.'),
          ('12-11', 'Damas'): (['v1', 'laud'], 'vol. 1 pdf 810: MEMORIA IN I. VESP. ET LAUD.')}
_MEMAT9 = {}
def mem_at9(t):
    """the Hours of a feast's Memoria: the eye files' 'at', else MEMAT9; a Memoria whose page is not yet read: Lauds only (never II Vespers, § XII)"""
    t = re.sub(r'\s*\(translatum\)', '', t)
    at = (PFIX.get(t) or {}).get('at') if isinstance(PFIX.get(t), dict) else None
    if at: return at
    if not _MEMAT9:
        for md_, ents_ in CAL.items():
            for c_ in ents_:
                if c_['rank'] != 'Memoria': continue
                a_ = unicodedata.normalize('NFD', c_['title']); a_ = ''.join(ch for ch in a_ if unicodedata.category(ch) != 'Mn')
                for (m_, k_), (h_, _) in MEMAT9.items():
                    if m_ == md_ and k_ in a_: _MEMAT9[c_['title']] = h_
        _MEMAT9['_'] = True
    return _MEMAT9.get(t) or (['laud'] if any(c_['title'] == t and c_['rank'] == 'Memoria' for ents_ in CAL.values() for c_ in ents_) else None)
def v1_memoriae(dn, win_title):
    """tomorrow's Memoriae that the page prints at the feast's I Vespers ('In j. Vesperis et Laudibus Memoria', e.g. 1909 p. 610)"""
    # and the octave day of a simple Octave under a greater feast (its I Vespers, 'In primis Vesperis Octavæ diei Officium fiet ... excepta Antiphona ad Magnificat',
    # § XXI n. 4, vol. 1 pdf 54; the octave day of a solemn Octave the same (S. Thomas, 13 March: 'AD I. VESPERAS. ... Antiphona ad Magnificat et Oratio ut in j. Vesperis Festi', p. 967,
    # pdf 1053; Ordo 1913, 13 Mar.: 'V. de sequ. m. praec. oct. Thom. et fer.'); Ordo 1916, 19 Feb.: 'In V. m. Dom. et oct. diei S. Cath.', 14 Sept.: 'In V. m. seq. et oct. diei Nat.')
    return [dict(c, _d=dn, _v1=True) for c in ECAL.get(dn, []) if c['title'] != win_title
            and ('v1' in (mem_at9(c['title']) or []) or c['rank'] in ('Simplex', 'Solemnis') and c['title'].startswith('Octava ') or c['rank'] == 'Tres Lectiones' and (win_title or dn.weekday() == 6) and not c['title'].startswith('Octava ')
                 or c['rank'] == 'Simplex' and win_title and not c.get('_vot') and not c.get('_oct') and not c['title'].startswith('Octava '))]      # § XXXII n. 3 (vol. 1 p. lx, pdf 66): 'De festo Duplici, et supra, semper fiat Memoria in Vesperis, quando eas impeditas habuerit. Idem fiat de festo Simplici': S. Peter of Alcantara, 18 Oct., S. Didacus, 12 Nov. (Ordos 1884, 1890, 1913, 1916)
def others(d, win_title, laud=False):
    # a feast of three lessons that yields to the votive Office has its Memoria at I Vespers and Lauds only (§ XIII n. 6, vol. 1 p. xliii
    # 'fiet Memoria in Vesperis, et in Laudibus'; the Office of three lessons has no II Vespers, n. 1 'terminabitur in Nona'; Ordo 1913,
    # 9-10 Nov: 'In V. m. sequ. ... SS. 4. Coron.', 'In L ... m. SS. 4. Cor.'): v1mem_post9 gives it at the Vespers before
    # § XIII n. 8 (pdf 50) and Ordo 1913 (14 June 'In V. m. sequ. ... SS. Viti', 15 June 'In L. m. ...'): the same under any greater Office
    return [dict(c, _d=d) for c in ECAL.get(d, []) if c['title'] != win_title and not (c['rank'] == 'Tres Lectiones' and not laud and (win_title or votday9(d) or d.weekday() == 6))]

# ======================= the Proper of Time read by eye (fix/tempora_*.json, TEMPORA_EYEPASS.md) =======================
# Joseph 9 Dec 2026: every piece of these files goes live where it belongs, and nothing that is not read by eye replaces one of
# them. A piece missing from them, or listed in their not_ok, stays 'in præparatione' (never invented). The blocks made here from
# these files have no English yet: their English block is the Latin block, so the page shows the Latin alone (psalms and
# canticles keep their English). Ordinary parts (Deus in adjutorium, psalms, Te Deum ...) come from the existing psalter.
VT9, HYM9, PH9, FEASTS9 = {}, {}, {}, {}
_ROMN9 = {'j': 1, 'i': 1, 'ij': 2, 'ii': 2, 'iij': 3, 'iii': 3, 'iv': 4, 'v': 5, 'vj': 6, 'vi': 6, 'vij': 7, 'vii': 7, 'viij': 8, 'viii': 8, 'ix': 9}
def _pop(d_, *ks):
    for k in ks:
        if isinstance(d_, dict): d_.pop(k, None)
def _drop_notok(e):
    """an entry without the pieces its own not_ok list names (pieces of another file are not touched: they were read there)"""
    if not isinstance(e, dict): return e
    e = json.loads(json.dumps(e))
    for k, v in list(e.items()):
        if isinstance(v, dict) and k == 'sundays': e[k] = {kk: _drop_notok(vv) for kk, vv in v.items()}
    M_ = e.get('mat') if isinstance(e.get('mat'), dict) else {}
    for s in e.get('not_ok') or []:
        s = str(s).strip()
        m = re.match(r'mat\.(lessons|resp)\.(\w+)', s)
        if m: _pop(M_.get(m.group(1)), m.group(2)); continue
        m = re.match(r'mat\.lessons (\d+)-(\d+)', s)
        if m: _pop(M_.get('lessons'), *[str(i) for i in range(int(m.group(1)), int(m.group(2)) + 1)]); continue
        if s.startswith('mat.lessons') or s.startswith('mat (') or s == 'mat.resp':
            if s != 'mat.resp':
                _pop(M_, 'lessons', *[k for k in list(M_) if k.startswith(('gospel', 'homily'))])
            if 'resp' in s or s.startswith('mat ('): _pop(M_, 'resp')
            if 'nocturn antiphon' in s or s.startswith('mat ('): _pop(M_, 'nants', 'nant')
            if s.startswith('mat ('): _pop(M_, 'nvr')
            continue
        m = re.match(r'Lectio (j|ij|iij|iv|v|vj|vij|viij|ix)\b', s)
        if m:
            _pop(e.get('lessons'), str(_ROMN9[m.group(1)])); _pop(M_.get('lessons'), str(_ROMN9[m.group(1)]))
        if 'magn_sat' in s: _pop(e, 'magn_sat')
    return e
def _merge9(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        out = dict(a)
        for k, v in b.items(): out[k] = _merge9(a[k], v) if k in a else v
        return out
    return b
for _f in sorted(glob.glob(os.path.join(HERE, 'fix', 'tempora_*.json')), key=lambda f: ('tempora_hist' in f, f)):
    _J = json.load(open(_f, encoding='utf-8'))
    for _k, _v in _J.get('days', {}).items(): VT9[_k] = _merge9(VT9.get(_k, {}), _drop_notok(_v))
    for _k, _v in (_J.get('hymns') or {}).items():
        if _k in HYM9 and HYM9[_k] != _v: HYMALT9.setdefault(_k, [HYM9[_k]]).append(_v)   # two hymns with one incipit (Advent's and Corpus Christi's Verbum supérnum)
        HYM9[_k] = _v
    for _k, _v in (_J.get('per_hebdomadam') or {}).items():
        if not _k.startswith('_'): PH9[_k] = _v
    for _k, _v in (_J.get('feasts') or {}).items():
        if not _k.startswith('_'): FEASTS9[_k] = _v
VT.clear(); VT.update(VT9)     # VTP reads the same merged entries (pasch2/hist add to an entry of another file instead of replacing it)
def g9(e, *ks):
    for k in ks:
        if isinstance(e, dict): e = e.get(k)
        elif isinstance(e, list) and isinstance(k, int) and -len(e) <= k < len(e): e = e[k]
        else: return None
    return e
for _e in VT9.values():     # a responsory printed with a different repeat after each verse (Advent I, ℟. Aspíciens)
    _rv, _r1 = g9(_e, 'mat', 'resp1_verses'), g9(_e, 'mat', 'resp', '1')
    if isinstance(_rv, list) and isinstance(_r1, list) and len(_r1) >= 3:
        _vv = [x for x in _rv if isinstance(x, list) and len(x) == 2 and not x[0].startswith('Glória Patri')]
        _gg = [x[1] for x in _rv if isinstance(x, list) and len(x) == 2 and x[0].startswith('Glória Patri')]
        _e['mat']['resp']['1'] = [_r1[0], _r1[1], _vv, [None, _gg[0]] if _gg else False]
# ---- every text of the files by kind, to resolve the book's cross-references ('Multifáriam., ut in Laudibus') ----
REF9 = re.compile(r'\s*\((?:ut |pag\.|Psalterium)[^)]*\)\s*$|,?\s*ut (?:in (?:Laudibus|j\.|ij\.|I+\.|Vesperis|Festo|Psalterio|Circumcisione|Nativitate|Dominica|die|Communi|Octava|Nocturno)|supra|infra)[^.]{0,60}\.?\s*$|\.?,?\s*pagg?\.\s*[\d*\-, et.]+\s*$|,?\s*ibidem\.?\s*$')
def isref9(s): return isinstance(s, str) and len(s) < 140 and bool(REF9.search(s))
POOL9 = {'ant': [], 'or': [], 'cap': [], 'vr': []}
def _pool9(key, x, fld='', sec=''):
    if isinstance(x, dict):
        for k, v in x.items(): _pool9(key, v, k, sec or (k if isinstance(v, dict) else ''))
        return
    key = (key, sec)
    if fld in ('cap',) and isinstance(x, list) and len(x) == 2 and all(isinstance(y, str) for y in x) and len(x[1]) > 30: POOL9['cap'].append((key, tuple(x))); return
    if fld in ('vr', 'al', 'ante_laudes_vr', 'vr_after') and isinstance(x, list) and len(x) == 2 and all(isinstance(y, str) for y in x): POOL9['vr'].append((key, tuple(x))); return
    if fld in ('nvr',) and isinstance(x, list):
        for y in x:
            if isinstance(y, list) and len(y) == 2 and all(isinstance(z, str) for z in y): POOL9['vr'].append((key, tuple(y)))
        return
    if fld in ('oratio', 'oratio_after', 'postcommunio') and isinstance(x, str) and len(x) > 40 and not isref9(x): POOL9['or'].append((key, x)); return
    if fld in ('ant', 'ants', 'magn', 'bened', 'nants', 'nant', 'magn_sat', 'nunc', 'nunc_ant', 'invit') :
        for y in (x if isinstance(x, list) else [x]):
            if isinstance(y, list):
                for z in y:
                    if isinstance(z, str) and len(z) > 25 and not isref9(z): POOL9['ant'].append((key, z))
            elif isinstance(y, str) and len(y) > 25 and not isref9(y): POOL9['ant'].append((key, y))
        return
    if isinstance(x, list):
        for y in x:
            if isinstance(y, dict): _pool9(key[0], y, '', key[1])
for _k, _v in VT9.items(): _pool9(_k, _v)
for _k, _v in PH9.items(): _pool9('ph-' + _k, _v)
for _sec in P['CAP'].values():     # the psalter as a second witness (existing data): only when the files have nothing
    for _x in _sec.values():
        if isinstance(_x, list) and len(_x) == 5: POOL9['cap'].append((('psalter', ''), (_x[0], _x[1]))); POOL9['vr'].append((('psalter', ''), (_x[3], _x[4])))
def res9(s, kind, prefer=()):
    """the full text a piece of the files stands for: itself, or, when it is an incipit with a reference ('Ante lucíferum. (ut
    in ij. Vesperis Epiphaniæ)', 'Te Deum Patrem.'), the one text of the files that begins so (the entries in prefer first);
    None when it cannot be told"""
    if s is None: return None
    if isinstance(s, (list, tuple)):
        if kind in ('vr', 'cap') and len(s) == 2 and not isref9(s[-1]): return tuple(s)
        if len(s) == 1 and isinstance(s[0], str): s = s[0]
        else: return None
    if not isinstance(s, str): return None
    ref = isref9(s); s0 = s
    for _ in range(3): s0 = REF9.sub('', s0).strip()
    s0 = re.sub(r'^(?:Oratio|Aña\.?|Antiphona)\s+', '', s0).rstrip(' .,;:')
    prefer = tuple(prefer) + tuple(PREF9)
    short = len(s0) < 32 and not re.fullmatch(r'(?:Allel[uú][ij]a,?\s*)+', s0, re.I) and 'Benedíctus Dóminus Deus Israel' not in s0
    if kind in ('ant', 'or') and not ref and not short: return s
    q = nb(s0)
    if not q: return None
    def full(x): return x[1] if kind in ('cap',) else x
    cand = [(k, x) for k, x in POOL9[kind] if nb(x[1] if kind == 'cap' else (x[0] if kind == 'vr' else x)).startswith(q)]
    cand = [(k, x) for k, x in cand if len(nb(x[1] if kind == 'cap' else (x[0] if kind == 'vr' else x))) > len(q) + 2 or kind in ('cap', 'vr')]
    if not cand: return None if (ref or kind in ('cap', 'vr')) else s
    eye = [c for c in cand if c[0][0] != 'psalter'] or cand
    sec = 'v2' if re.search(r'ij\. Vesperis|II\. Vesperis', s) else 'v1' if re.search(r'j\. Vesperis', s) else 'laud' if 'Laudibus' in s else None
    for p_ in prefer:
        pc = [x for k, x in eye if k[0] == p_]
        if sec and [x for k, x in eye if k == (p_, sec)]: return [x for k, x in eye if k == (p_, sec)][0]
        if len(set(pc)) == 1 or (pc and kind in ('cap', 'vr')): return pc[0]
        top = [x for k, x in eye if k == (p_, '')]
        if top and kind == 'or': return top[0]     # the day's prayer as printed at its head (the Lauds prayer)
    texts = {x for k, x in eye}
    if len(texts) == 1: return texts.pop()
    return None
# ---- blocks (Latin only) ----
PREF9 = []
RELATED9 = {'nat-0105': ['nat-0105-dom', 'nat-0101'], 'nat-0113': ['nat-0106', 'nat-octep'], 'nat-1230': ['nat-1230-dom', 'nat-1225'], 'nat-inv': ['nat-0106'],
            'nat-0101': ['nat-1225'], 'nat-1224': ['nat-1225']}
def pref9(d):
    k = key9(d); r = [k] + RELATED9.get(k, [])
    if k in OCTEP9: r += ['nat-octep', 'nat-0106']
    if k and re.fullmatch(r'pent5[0-5]', k): r += ['pent49']
    if k and re.fullmatch(r'tri[1-6]', k): r += ['tri0', 'tri1']
    if k and re.fullmatch(r'pent4[0-8]', k): r += ['pent39']
    PREF9[:] = r
def P9(la): return put(la, None)
def ph9(what): return '<n>%s (in præparatione).</n>' % what
def cf9(t): return '<c>%s</c>%s' % (t[0], t[1:]) if t else t
def rr9(t): return re.sub(r'\s*([℣℟])\.\s', r' <r>\1.</r> ', t).strip() if t else t
def _hyfmt(plain):
    """a printed hymn -> the page's format; a rubric printed inside it ('[Hic genuflectitur usque ad Genitóri.]') stays a rubric"""
    st = [s.strip() for s in re.split(r'\n\s*\n', plain.strip()) if s.strip()]
    out = []
    for i, s in enumerate(st):
        ls = [l.strip() for l in s.split('\n')]; rub = []
        while ls and re.fullmatch(r'\[[^\]]*\]', ls[0]): rub.append('<n>%s</n>' % ls.pop(0)[1:-1])
        f = CM._hy([' / '.join(ls)])
        if i: f = re.sub(r'^<c>(.)</c>', r'<h>\1</h>', f)
        out.append('\n'.join(rub + [f]))
    return '\n\n'.join(out)
def _st9(plain): return [s.strip() for s in re.split(r'\n\s*\n', plain.strip()) if s.strip()]
TPFORM9 = {'S. Gabriélis Archángeli', 'Annuntiátio B. M. Virg.', 'Octava Annuntiatiónis B. Maríæ Virg.', 'S. Vincéntii Ferrérii Conf. O.P.', 'Octava S. Vincéntii O.P.', 'Patrocinium S. Joseph Confessoris Sponsi B. Mariæ Virginis'}     # feasts whose Paschal form (fix files, '— Tempore Paschali': vol. 1 pp. 1006, 1033, 1039, 1069, 1075) replaces the other in Paschal time
def PX9(t, d):
    """the pieces read by eye of a feast (or of its octave day), in the form of the season"""
    t = re.sub(r'\s*\(translatum\)', '', t or ''); X = PFIX.get(t); X = X if isinstance(X, dict) else {}
    T = PFIX.get(t + ' — Tempore Paschali') if t in TPFORM9 and d and tp_of(d) else None
    if not isinstance(T, dict): return X
    Y = dict(X); Y.update({k: v for k, v in T.items() if k not in ('title', 'pages', 'note', 'not_ok', 'homily_form')}); Y['not_ok'] = [x for x in T.get('not_ok') or [] if ':' not in x]
    H = T.get('homily_form')
    if isinstance(H, dict) and _homily_day9(d):      # 'Si vero legenda fuerit Homilia Dominicæ primæ post Octavam Paschæ, dabuntur Benedictiones et dicentur Lectiones cum Responsoriis, ut hic notatum est' (vol. 1 p. 1041, pdf 1127)
        for k in ('benedictions', 'lessons', 'lesson_heads', 'resp'):
            if H.get(k): Y[k] = dict(Y.get(k) or {}, **H[k])
        Y['benedictions'] = {k: re.sub(r'\s*℟\. Amen\.?$', '', v) if isinstance(v, str) else v for k, v in (Y.get('benedictions') or {}).items()}
        Y['lesson_heads'] = {k: re.sub(r' Jam tempus est\. et ℟\. iij\..*$', ' (Hom. in Annunt. B. M. V.)', v) if isinstance(v, str) else v for k, v in (Y.get('lesson_heads') or {}).items()}      # the page's reference written out (vol. 1 p. 1040, pdf 1126)
        if H.get('gospel1'): Y['gospel1'] = H['gospel1']
    return Y
PANGE9 = 'Pange lingua gloriósi Prœlium certáminis (pag. 3)'
def hyplain9(spec, abbr_from=None):
    """the printed (eye-checked) text of a hymn, plain, with an abbreviated last stanza ('Glória tibi Dómine. etc. ut in j.
    Vesperis.') filled from the hymn abbr_from; None if not in the files or not resolvable"""
    if not spec or not isinstance(spec, str): return None
    if '\n' in spec: return spec
    if re.match(r'Pange lingua', spec) and re.search(r'pag\. 3\b', spec): return HYM9.get(PANGE9)    # the Passiontide hymn of the psalter (vol. 1 p. 3, pdf 89), not Corpus Christi's
    inc = re.sub(r'^Hymnus\s+', '', spec.strip()); paren = '(' in inc
    inc0 = re.split(r'\s*\(|\.,|,? pag\.', inc)[0].strip(' .,')
    t = HYM9.get(spec) or HYM9.get(inc0)
    pg = re.search(r'pag\. (\d+)', spec)
    if pg and (inc0, pg.group(1)) in HYPAGE9:
        t = next((x for x in HYMALT9.get(inc0, [t]) if HYPAGE9[(inc0, pg.group(1))] in x), t)
    if t is None:
        q = nb(inc0)
        ks = [k for k in HYM9 if ('(' in k) == paren and (nb(k).startswith(q) or q.startswith(nb(re.split(r'\s*\(', k)[0])))]
        if len(ks) == 1: t = HYM9[ks[0]]
    if t is None: return None
    st = _st9(t)
    last = st[-1]
    if re.search(r'\betc\.|ut in j\. Vesperis', last) and len(last) < 90:
        src = _st9(hyplain9(abbr_from) or '') if abbr_from else []
        incs = [x.strip() for x in re.split(r'\.\s', re.split(r'\s*etc\.', last)[0]) if x.strip()]
        rep = []
        for i_ in incs:
            m = [x for x in src if nb(x).startswith(nb(i_))]
            if not m: return None
            rep.append(m[0])
        st = st[:-1] + rep
    return '\n\n'.join(st)
def hy9t(spec, abbr_from=None, dox=None):
    """a hymn for the page: the eye-checked text, else (an incipit from the Psalterium) the existing 1909 library; dox =
    the seasonal last stanza(s) for hymns of that metre"""
    p_ = hyplain9(spec, abbr_from)
    if p_ is None and HYM9.get(spec) and not HYMALT9.get(spec):      # the hymn is known, only its last strophe ('etc. ut in j. Vesperis') is not found: never another hymn of the same first words (30 Dec. had All Saints')
        print('hymn: last strophe not found:', spec); return None
    if p_:
        if dox and not re.search(r'Veni Creátor|Verbum supérnum', p_[:40]): p_ = '\n\n'.join(noseas9(_st9(p_)[:-1]) + dox)
        return _hyfmt(p_)
    if not spec or '\n' in spec: return None
    inc = re.split(r'\s*\(|\.,|,? pag\.', re.sub(r'^Hymnus\s+', '', spec))[0].strip(' .,')
    if re.match(r'Pange lingua', spec) and re.search(r'pag\. 3\b', spec): inc = P['HYMN_MAT']['pass']
    try: la = hymn9(inc)[0]
    except SystemExit: return None
    return swap9(la, dox) if dox else la
def noseas9(st):
    """strophes without the 'Quǽsumus Auctor ómnium' at their end: it is one of the 'Duæ ultimæ Strophæ ab Octava Paschæ ad Vigiliam Ascensionis' (vol. 1 p. 154, pdf 240) and goes when others take the
    place of these two; in the octave of the Annunciation it stands first of the three that are said (p. 1034, 1037, pdf 1120, 1123), once"""
    st = list(st)
    while st and nb(re.sub(r'<[^>]+>', '', st[-1])).startswith(('quaesumusauctoromnium', 'quaesumus auctor omnium')): st.pop()
    return st
def swap9(la, dox):
    st = la.rstrip().split('\n\n')
    if len(st) < 2: return la
    new = [re.sub(r'^<c>(.)</c>', r'<h>\1</h>', _hyfmt(s)) for s in dox]
    return '\n\n'.join(noseas9(st[:-1]) + new)
_OCTX9 = None
def octx9(d):
    """(title, entry) of the feast whose printed rubrics run through its octave on d ('per_octavam' in fix/s_proper.json), from the
    feast's day to the octave day: the Immaculate Conception, vol. 1 p. 703-704 ('Sic dicatur Completorium per totam Octavam ...';
    'Prædictæ vero duæ Strophæ ... hodie et per Octavam quando fit de Octava, dicantur post omnes Hymnos ... Dicantur etiam in
    festis Sanctorum infra Octavam post omnes Hymnos ejusdem metri. Omittantur tamen in Officiis de Tempore Adventus.') and p. 714
    (Prime: '℟. Jesu Christe. ℣. Qui natus es de Vírgine María. ¶ Et dicatur per totam Octavam, nisi fiat Officium de Tempore.')"""
    global _OCTX9
    if _OCTX9 is None:
        _OCTX9 = [(md, c['title'], PFIX[c['title']]) for md, ents in CAL.items() for c in ents
                  if isinstance(PFIX.get(c['title']), dict) and (PFIX[c['title']].get('per_octavam') or (PFIX.get(c['title'] + ' — Tempore Paschali') or {}).get('per_octavam')) and not PFIX[c['title']].get('ut_in_festo')]
    for md, t, X in _OCTX9:
        fd = OCTSHIFT9.get((d.year, t)) or datetime.date(d.year, int(md[:2]), int(md[3:5]))
        if 0 <= (d - fd).days <= 7:
            X = PX9(t, d)
            if X.get('per_octavam'): return t, X
    # the feasts that move with the Sunday: the Rosary, first Sunday of October ('Sic dicatur Completorium per totam Octavam, etiam in festis Sanctorum. Prædictæ vero duæ Strophæ ... dicantur ad Primam, Tertiam, Sextam, Nonam et
    # Completorium quando fit Officium de SS. Rosario, et ad quoscumque Hymnos ejusdem metri in festis Sanctorum, per totam Octavam', vol. 2 p. 827, pdf 909)
    for fd, ents in mov9(d.year).items():
        if 0 <= (d - fd).days <= 7:
            for c in ents:
                if isinstance(PFIX.get(c['title']), dict) and PFIX[c['title']].get('per_octavam') and not c['title'].startswith('Octava '): return c['title'], PX9(c['title'], d)
    return None
SPROP9 = set(json.load(open(os.path.join(HERE, 'fix', 's_proper.json'), encoding='utf-8'))) | set(json.load(open(os.path.join(HERE, 'fix', 's_whole.json'), encoding='utf-8'))) | set(json.load(open(os.path.join(HERE, 'fix', 's_machine09.json'), encoding='utf-8')))
SPROP9 |= {k for k, v in R2_9.items() if isinstance(v, dict) and v.get('whole')}
bvmdef9()
def _ctitle9(r):
    m = re.match(r'<h>Commemoratio</h>\n<n>(.+?)</n>', COMMON.get(r[0], '')); return m.group(1) if m else None
def _octgen9(t):
    m = re.match(r'(?:Dies )?(?:[Ii]nfra )?Octava[m]? (.+)$', re.sub(r'\s*\(translatum\)', '', t or '')); return m.group(1) if m else None      # the octave of a feast that was moved, too
def prunemem9(rows, omit=None, own=None):
    """one Memoria of an octave at an Hour: the octave day's (its I Vespers) over the day within the octave's, and no Memoria twice;
    'omit': the Memoria a feast's rubric leaves out (Translatio Domus Lauretanæ, vol. 1 p. 717: 'Hodie in utrisque Vesperis et
    Laudibus omittitur Memoria de Octava Immaculatæ Conceptionis')"""
    ts = [_ctitle9(r) for r in rows]
    octday = {_octgen9(t) for t in ts if t and t.startswith('Octava ')}
    out, seen = [], set()
    for r, t in zip(rows, ts):
        if t:
            if t in seen or (omit and omit in t) or (not t.startswith('Octava ') and _octgen9(t) in octday): continue
            if own and _octgen9(t) == own: continue      # the Office of the Hour is of this octave itself (I Vespers of its octave day)
            seen.add(t)
        out.append(r)
    return out
def octeve9(d, s, w, FX, TX, vnext9, H):
    """the evening of d under the rubrics a feast prints for itself and its octave (fix/s_proper.json 'compl', 'per_octavam',
    'omit_mem'): Immaculate Conception, vol. 1 p. 704 'Sic dicatur Completorium per totam Octavam, etiam in festis, nisi aliter
    notetur, vel nisi Vesperæ præcedentes de Tempore fuerint in Sabbato vel in Dominica'; Translatio Domus Lauretanæ, p. 717 'AD
    UTRUMQUE COMPLETORIUM ...'; and one Memoria of an octave at Lauds and Vespers (prunemem9)"""
    def ent(F_):
        if not F_: return None, {}
        t_ = re.sub(r'\s*\(translatum\)', '', F_['fe']['title'])
        return t_, PX9(t_, d)
    ft, FXe = ent(FX); VO = TX if vnext9 else FX; vt, VOe = ent(VO)
    if H.get('Laudes'): H['Laudes'] = prunemem9(H['Laudes'], FXe.get('omit_mem'), _octgen9(FX['fe']['title']) if FX else None)
    if H.get('Vespera'): H['Vespera'] = prunemem9(H['Vespera'], VOe.get('omit_mem'), _octgen9(VO['fe']['title']) if VO else None)
    if VOe.get('mem_adv_vr') and H.get('Vespera'):      # 'Ad Memoriam de Adventu Aña O. ℣. Ex Sion spécies decóris ejus.' (Expectation, vol. 1 pp. 735, 742, pdf 821, 828)
        H['Vespera'] = [P9(re.sub(r'<r>℣\.</r> Roráte cæli.*?\n<r>℟\.</r> [^\n]*', lambda m_: VR(VOe['mem_adv_vr'], 'la'), COMMON[r_[0]], flags=re.S)) if _ctitle9(r_) and 'Roráte cæli' in COMMON[r_[0]] else r_ for r_ in H['Vespera']]
    C9, dx = None, None
    # only the Compline of the wholly proper Offices (fix/s_proper.json, {ant, nunc_ant} with hymn_dox); the 'compl' notes of other
    # files (Expectation, Auxilium Christianorum, Presentation: other shapes, strophes in their rubric) are not placed yet
    if isinstance(VOe.get('compl'), dict) and (vt in SPROP9 or (VOe.get('ut_in_festo') in SPROP9)) and 'nunc_ant' in VOe['compl']: C9, dx = VOe['compl'], VOe.get('compl_dox') or VOe.get('hymn_dox')     # compl_dox: strophes printed for the Compline hymn only (Compassio, vol. 1 pdf 749)
    else:
        ox = octx9(d)
        if ox and (ox[1].get('per_octavam') or {}).get('compl') and ox[1].get('compl'):
            tempore = VO is None and d.weekday() in (5, 6)      # 'Vesperæ præcedentes de Tempore ... in Sabbato vel in Dominica'
            octave_day_ends = vnext9 and ox[0] != vt and octx9(d + datetime.timedelta(days=1)) is None    # the octave day's Vespers given to the next Office
            if not tempore and not octave_day_ends: C9, dx = ox[1]['compl'], ox[1].get('hymn_dox')
    if not C9 and vnext9 and VO and VOe.get('hymn_dox') and not (d.month == 1 and d.day <= 13): C9, dx = {}, VOe.get('compl_dox') or VOe['hymn_dox']      # 'IN UTROQUE COMPLETORIO. In fine Hymni dicatur hæc Stropha' (Holy Name, vol. 1 p. 815, pdf 901)
    if C9 is not None:
        fs = office_season(d, s)
        H['Completorium'] = compl9(d, fs, w, {'ant': C9.get('ant'), 'nunc_ant': C9.get('nunc_ant')}, inpace=w in (0, 6) and fs != 'pass',
                                   dox=['\n'.join(x.split(' / ')) for x in dx] if dx else None)
# hymns of the iambic dimeter (the metre of Jam lucis, Te lucis ...) in the Commons of the Saints: in feasts of Saints within the
# octave the Immaculate Conception's two strophes are said 'post omnes Hymnos ejusdem metri' (vol. 1 p. 704)
IAMB9 = ('Jesu Redémptor ómnium', 'Jesu coróna celsior', 'Jesu coróna vírginum', 'Deus tuórum mílitum', 'Ætérna Christi múnera',
         'Christo profúsum sánguinem', 'Exsúltet orbis gáudiis', 'Rex glorióse mártyrum', 'Martyr Dei, qui únicum', 'Pia mater et húmilis',
         'Adest triúmphus nóbilis', 'Exsúltet claro sídere')      # S. Peter Martyr, 9 December 2027, within the octave of the Conception ('post omnes Hymnos ejusdem metri', vol. 1 p. 704, pdf 790)
#      # the last: S. Jane Frances, 21 August, within the octave of the Assumption (vol. 2 p. 697, pdf 779)
def iamb9(la):
    first = re.sub(r'<[^>]+>', '', (la or '').split('\n')[0])
    return any(nb(first).startswith(nb(x)) for x in IAMB9)
def dox9(d):
    """the seasonal doxology of hymns of the iambic metre (Jam lucis, Nunc Sancte, Rector, Rerum, Te lucis), as the Proper of Time
    prints it: Christmas, Epiphany, Inventio, Ascension, Pentecost week, Corpus Christi"""
    E_ = easter(d.year); k = (d - E_).days; md = d.strftime('%m%d'); key = key9(d)
    FX_ = feast_day(d) if not hard_proper(d) else None
    hd_ = PX9(FX_['fe']['title'], d).get('hymn_dox') if FX_ else None
    if hd_: return ['\n'.join(x.split(' / ')) for x in hd_]     # a feast's own last stanza 'in fine Hymnorum ad Horas' (Transfiguration, vol. 2 p. 667; Compline p. 658)
    ox = octx9(d)       # the strophes a feast prints for its octave (Immaculate Conception, vol. 1 p. 704): never in an Office of the Tempore
    if FX_ and ox and (ox[1].get('per_octavam') or {}).get('dox') and ox[1].get('hymn_dox'): return ['\n'.join(x.split(' / ')) for x in ox[1]['hymn_dox']]
    def lastn(inc, n=1):
        t = hyplain9(inc); return _st9(t)[-n:] if t else None
    if key == 'nat-inv': return lastn('Jesu magíster córdium')
    if md >= '1225' or md <= '0105': return lastn('Veni Redémptor géntium')
    if '0106' <= md <= '0113': return lastn('Hostis Heródes ímpie')
    # 'In fine Hymni Jam lucis., omissa Stropha Deo Patri., hæ duæ dicuntur: Quǽsumus, Auctor ómnium ... Glória tibi Dómine, Qui surrexísti a mórtuis ... Duæ
    # prædictæ Strophæ dicantur in fine omnium Hymnorum ejusdem metri, etiam in festis Sanctorum, usque ad j. Vesperas Ascensionis Domini' (vol. 1 p. 507,
    # pdf 593; p. 22, pdf 108: 'nisi aliter notetur')
    if 6 <= k <= 38: return ['\n'.join(x.split(' / ')) for x in R2_9['_dox']['resurr']]
    if 39 <= k <= 48: return lastn('Ætérne Rex altíssime', 2)
    if 49 <= k <= 55: return lastn('Beáta nobis gáudia', 2)
    if 60 <= k <= 67:
        t = g9(VT9.get('pent60'), 'compl', 'hymn'); return _st9(t)[-1:] if t else None
    return None
def resp9L(r):
    """Matins responsory [a, b, [verses], gloria] (EYEPASS.md): gloria False | True | [repeat after verse, after Glória or False]"""
    if not isinstance(r, (list, tuple)) or len(r) < 3: return None
    a, b, vs = r[0], r[1], r[2]; g = r[3] if len(r) > 3 else False
    if isinstance(vs, str): vs = [vs]
    rv = rg = None
    if isinstance(g, (list, tuple)): rv, rg = (list(g) + [None, None])[:2]
    dflt = ' '.join(b.split()[:3]).rstrip(',:;.') + '.'
    rv = rv or dflt
    out = ['<r>℟.</r> %s * %s' % (a, b)] + ['<r>℣.</r> %s %s' % ((v[0], rr9(v[1])) if isinstance(v, (list, tuple)) else (v, rr9(rv))) for v in vs]   # a verse may carry its own printed repeat
    if g is True: out.append('<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. %s' % rr9(rv))
    elif isinstance(g, (list, tuple)) and rg: out.append('<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. %s' % rr9(rg))
    return '\n'.join(out)
def rbr9(r, br=True):
    """short responsory [a, rest, verse, repeat after verse, repeat after Glória] as printed (Glória only when printed)"""
    if not isinstance(r, (list, tuple)) or len(r) < 3 or not all(isinstance(x, str) for x in r[:3]): return None
    rv = r[3] if len(r) > 3 and isinstance(r[3], str) else ''; rg = r[4] if len(r) > 4 and isinstance(r[4], str) else ''
    if br: rv = re.sub(r'\s*(?:<r>)?℟\.(?:</r>)? .*$', '', rv)      # 'Et de manu. ℟. Erue.' (Passiontide, p. 406, pdf 492): the whole ℟. again, finish09.py
    out = ['<r>%s</r> %s * %s' % ('℟.br.' if br else '℟.', r[0], r[1]), ('<r>℣.</r> %s %s' % (r[2], rr9(rv))).rstrip()]
    if rg: out.append('<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. %s' % rr9(rg))
    return '\n'.join(out)
def vr9(v):
    v = res9(v, 'vr') if v is not None else None
    return VR(v, 'la') if v else ph9('Versus')
def capblk9(cap, hy=None, vr=None, resp=None, head='Capitulum Hymnus Versus', with_hymn=True):
    cap = res9(cap, 'cap') if cap is not None else None
    L_ = ['<h>%s</h>' % head]
    L_ += ['<r>%s</r>' % cap[0], cf9(cap[1]), '<r>℟.</r> Deo grátias.'] if cap else [ph9('Capitulum')]
    if resp is not None: L_ += ['', rbr9(resp, br=head != 'Capitulum Hymnus Versus') or ph9('Responsorium')]
    if with_hymn: L_ += ['', '<r>Hymnus</r>', hy or ph9('Hymnus')]
    L_ += ['', vr9(vr) if vr is not None else ph9('Versus')]
    return P9('\n'.join(L_))
def orblk9(text, dv=True, head='Oratio', note=None, amen=True, end=None):
    t = res9(text, 'or') if text else None
    L_ = ['<h>%s</h>' % head] + (['<n>%s</n>' % note] if note else [])
    if dv: L_ += DV9L.rstrip('\n').split('\n') + ['<c>O</c>rémus.']
    L_ += [cf9(t)] + (['<r>℟.</r> Amen.'] if amen else []) if t else [ph9('Oratio')]
    return P9('\n'.join(L_ + ([end] if end else [])))
def note9(t): return P9('<n>%s</n>' % t)
def comm9(c):
    """a Memoria printed in the files {title, ant, vr, oratio}"""
    a = res9(c.get('ant'), 'ant'); v = res9(c.get('vr'), 'vr'); o = res9(c.get('oratio'), 'or')
    t = re.sub(r'^(?:Ad (?:II\.|I\.) Vesperas:|Ad Memoriam|Memoria)\s*', '', c.get('title') or '').strip(' :')
    L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % (c.get('title') or '')]
    L_.append('<r>Ant.</r> %s' % a if a else ph9('Antiphona'))
    L_.append(VR(v, 'la') if v else ph9('Versus'))
    L_ += ['<c>O</c>rémus.', cf9(re.sub(r'\s*℟\. Amen\.$', '', o)), '<r>℟.</r> Amen.'] if o else [ph9('Oratio')]
    return P9('\n'.join(L_))
def conclusio9(alle=False):
    if not alle: return lib_row('conclusio')
    return lib_row('conclusio', lambda t, l: t.replace('Benedicámus Dómino.\n<r>℟.</r> Deo grátias.', 'Benedicámus Dómino, allelúia, allelúia.\n<r>℟.</r> Deo grátias, allelúia, allelúia.') if l == 'la' else t)
def psnum9(x):
    """psalm numbers of a printed reference ('Psalmus 68. Salvum me fac', 'Canticum Moysis. Exodi 15', 'Cum invocárem.')"""
    s = str(x)
    for pat, n in ((r'Exodi 15|Cantémus Dómino', 224), (r'Habacuc', 225), (r'Ezechi', 222), (r'Zachari', 231), (r'B\. Mari|Magnificat', 232), (r'Nunc dim', 233),
                   (r'^Cum invocárem', 4), (r'^In te Dómine sperávi', '30a'), (r'^Ecce nunc', 133), (r'Quicúmque', 234)):
        if re.search(pat, s): return n
    m = re.search(r'Psalmus (\d+)', s)
    return int(m.group(1)) if m else None
def psnums9(s):
    """the psalms a rubric names ('Psalmi 109. Dixit Dóminus., 110., 115. ...'): numbers before a full stop"""
    s = re.sub(r'pagg?\.\s*[\d\-]+\.?', '', s or '')
    return [int(x) for x in re.findall(r'(?<![\d:])(\d{1,3})\.(?!\d)', s)]
def noct_psalms9(s):
    """'In I. Nocturno: Psalmi 8., 18., 23.; In II. Nocturno: …' -> [[8,18,23],[…],[…]]"""
    parts = re.split(r'In (?:I|II|III)\. Nocturno:?', s or '')
    out = [psnums9(p_) for p_ in parts if psnums9(p_)]
    return out
BLESS_RE = re.compile(r'\s*℟\.\s*Amen\.\s*$')
def head9(h):
    h = re.sub(r'In (?:I|II|III)\. Nocturno\.\s*', '', h or '', flags=re.I)
    h = re.sub(r'Lectio [ivxj]+\b\.?(?:\s*\((?:vel|In)[^)]*\))?', '', h)
    return re.sub(r'\s{2,}', ' ', h).strip(' ')
# the heading of the Gospel where the file read by eye gives the Gospel without it: 'Léctio sancti Evangélii secúndum ... Lectio vij. Cap. ...', by the first words (each page: machine text of the 1909 volumes, 22 Dec. 2026)
GHEAD9 = [
    ('Dixit Jesus discípulis suis: Cum audiéritis prœlia', 'Léctio sancti Evangélii secúndum Lucam. Cap. 21.'),      # vol. 2 p. 60*
    ('Loquénte Jesu ad turbas, extóllens', 'Léctio sancti Evangélii secúndum Lucam. Cap. 11.'),      # vol. 2 pdf 572
    ('Dixit Jesus discípulis suis: Vos estis sal terræ', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 5.'),      # vol. 2 p. 80*
    ('Dixit Jesus discípulis suis: Ecce ego mitto vos', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 10.'),      # vol. 2 pdf 607, 641
    ('Dixit Jesus turbis: Si quis venit ad me', 'Léctio sancti Evangélii secúndum Lucam. Cap. 14.'),      # vol. 2 pdf 611
    ('Elisabeth implétum est tempus', 'Léctio sancti Evangélii secúndum Lucam. Cap. 1.'),      # vol. 2 pdf 622
    ('Dixit Jesus turbis parábolam hanc: Símile est regnum cælórum grano', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 13.'),      # vol. 1 pdf 1134
    ('Dixit Jesus discípulis suis: Atténdite a ferménto', 'Léctio sancti Evangélii secúndum Lucam. Cap. 12.'),      # vol. 2 pdf 627
    ('Venit Jesus in partes Cæsaréæ', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 16.'),      # vol. 2 pdf 634
    ('Accéssit ad Jesum mater filiórum', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 20.'),      # vol. 2 pdf 533
    ('Exsúrgens María', 'Léctio sancti Evangélii secúndum Lucam. Cap. 1.'),      # vol. 2 pdf 650
    ('Dixit Jesus discípulis suis: Quisquis non recéperit', 'Léctio sancti Evangélii secúndum Marcum. Cap. 10.'),      # vol. 2 pdf 660
    ('Cómpulit Jesus discípulos', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 14.'),      # vol. 2 pdf 664
    ('Dixit Jesus discípulis suis: Beáti éritis cum vos óderint', 'Léctio sancti Evangélii secúndum Lucam. Cap. 6.'),      # vol. 2 pdf 673
    ('Erant appropinquántes ad Jesum', 'Léctio sancti Evangélii secúndum Lucam. Cap. 15.'),      # vol. 2 pdf 552
    ('Videns Jesus turbas, ascéndit in montem', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 5.'),      # vol. 2 p. 65*
    ('Dixit Jesus discípulis suis: Audístis quia dictum est: Díliges', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 5.'),      # vol. 2 pdf 680
    ('Dixit Jesus discípulis suis: Nihil est opértum', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 10.'),      # vol. 2 pdf 556
    ('Missus est Angelus Gábriel a Deo', 'Léctio sancti Evangélii secúndum Lucam. Cap. 1.'),      # vol. 1 pdf 797, 807, 817; vol. 2 pdf 853
    ('Dixit Jesus discípulis suis: Si quis vult post me veníre, ábneget semetípsum, et tollat crucem suam, et', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 16.'),      # vol. 2 pdf 875
    ('Dixit Jesus discípulis suis: Si quis vult post me veníre, ábneget semetípsum, et tollat crucem suam quotídie', 'Léctio sancti Evangélii secúndum Lucam. Cap. 9.'),      # vol. 2 pdf 595
    ('Dixit Jesus discípulis suis: Cum persequéntur vos in civitáte', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 10.'),      # vol. 2 pdf 565
    ('Sedénte Jesu super montem Olivéti', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 24.'),      # vol. 2 pdf 589
    ('Dixit Jesus discípulis suis parábolam hanc: Símile est regnum cælórum thesáuro', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 13.'),      # vol. 1 pdf 813
    ('Liber generatiónis Jesu Christi', 'Léctio sancti Evangélii secúndum Matthæum. Cap. 1.'),      # vol. 2 pdf 844
    ('Thomas unus ex Duódecim', 'Léctio sancti Evangélii secúndum Joánnem. Cap. 20.'),      # vol. 1 pdf 832
]
def ghead9(g):
    t = nb(re.sub(r'^In illo témpore\s*:?\s*', '', re.sub(r'<[^>]+>', '', g or '')))
    return next((h for a, h in GHEAD9 if t.startswith(nb(a))), None)
def lesson9r(n, txt, head=None, gospel=None, homily=None, bless=None, resp=None, tu_autem=True, close=None, extra=None, has_resp=True):
    if gospel or homily:      # the source under the Father's name, r2 '_homsrc'
        hs_ = next((x_ for x_ in R2_9['_homsrc']['t'] if nb(re.sub(r'<[^>]+>', '', txt or '')).startswith(nb(x_[0]))), None)
        if hs_ and (hs_[1] or not homily) and '(' not in (homily or ''): homily = ('%s %s' % ((homily or hs_[1]).strip(), hs_[2])).strip()
    if not head and not gospel: head = next((h for a_, h, _p in R2_9['_heads']['t'] if nb(re.sub(r'<[^>]+>', '', txt or '')).startswith(nb(a_))), None)      # the heading of the lesson, r2 '_heads'
    la = ['<h>Lectio %s</h>' % ROMN[n]]
    if bless: la += [*JUBE9, '<r>Benedictio.</r> ' + BLESS_RE.sub('', bless), '<r>℟.</r> Amen.']
    if gospel and txt and not re.search(r'sancti Evang', head or ''): head = ghead9(gospel) or head
    if head and txt: la.append('<r>%s</r>' % head)
    if gospel and txt: la.append(cf9(gospel))
    if homily and txt: la.append('<r>%s</r>' % homily)
    la.append(cf9(txt) if txt else ph9('Lectio'))
    if extra: la += extra
    # 'Per hanc clausulam Tu autem. terminantur semper Lectiones, nisi ... ubi loco Tu autem. erit signatum ut dicatur: Hæc dicit Dóminus Deus. etc.' (vol. 1 p. 295, pdf 381)
    haec_ = bool(txt) and 'Convertímini ad me, et salvi éritis.' in txt[-60:]
    if close == 'haec' or haec_: la.append('<r>℟.</r> Deo grátias.' if haec_ else 'Hæc dicit Dóminus Deus: Convertímini ad me, et salvi éritis.\n<r>℟.</r> Deo grátias.')
    elif tu_autem: la.append('Tu autem, Dómine, miserére nostri.\n<r>℟.</r> Deo grátias.')
    if has_resp: la.append('\n<h>Responsorium %s</h>\n' % ROMN[n] + ((resp9L(resp) if not isinstance(resp, str) else resp) if resp else ph9('Responsorium')))
    return P9('\n'.join(la))
def feria_pick9(x, d):
    """a piece printed by feria ({'Feria secunda et Feria quinta': …} or {'1': …} keyed Monday=1)"""
    if not isinstance(x, dict): return x
    wd = d.isoweekday()
    if str(wd) in x: return x[str(wd)]
    nm = {1: 'secunda', 2: 'tertia', 3: 'quarta', 4: 'quinta', 5: 'sexta', 6: 'Sabbat'}.get(wd)
    for k, v in x.items():
        if nm and nm.lower() in k.lower(): return v
    return None
def mat_lessons9(d, M_, ns, bset=None, sunday_noc=None, close=None, tu_autem=True, bless=True, has_resp=True, resp_src=None):
    """lessons ns (with their responsories) of a Matins entry M_"""
    rows = []
    hom = {n: (M_.get('gospel%d' % n) or M_.get('gospel_%d' % n), M_.get('homily%d' % n) or M_.get('homily_head_%d' % n)) for n in range(1, 10)}
    # a one-Nocturn day prints its homily under 7 (Christmas Eve) or 1
    if ns and ns[0] == 1 and not hom[1][0] and hom[7][0] and not any(k in (M_.get('lessons') or {}) for k in ('4', '7', '8', '9')): hom[1] = hom[7]
    BL = M_.get('benedictions') or {}
    for i, n in enumerate(ns):
        txt = (M_.get('lessons') or {}).get(str(n))
        b = None
        if bless:
            b = BL.get(str(n))
            if not b:
                if bset is None: bset_ = 2 if hom[ns[0]][0] else 0
                else: bset_ = bset
                b = BEN[bset_][i % 3]
                if bset_ == 2 and i == 0 and ns[0] == 1 and len(ns) == 3 and not hom[n][0]: b = 'Ille nos benedícat, qui sine fine vivit et regnat.'     # 'Feria quarta et Sabbato Benedictio Ille nos benedícat. cum ceteris duabus' (v1 pdf 874)
        r = feria_pick9((resp_src or M_.get('resp') or {}).get(str(n)), d)
        extra = None
        if n == 9 and (M_.get('lessons') or {}).get('9b'): extra = [cf9(M_['lessons']['9b'])]
        rows.append(lesson9r(n if len(ns) > 3 or ns[0] != 1 else i + 1, txt, head9((M_.get('lesson_heads') or {}).get(str(n))), hom[n][0], hom[n][1], b, r,
                             tu_autem=tu_autem, close=close if (close and n <= 3) else None, extra=extra, has_resp=has_resp))
        ln = (M_.get('lesson_notes') or {}).get(str(n))     # a misprint corrected, with its page (RULES.md)
        if ln: rows.insert(len(rows) - 1, put('⟦f⟧<n>%s</n>' % ln[0], '⟦f⟧<n>%s</n>' % ln[1]))
    return rows
def ps_rows9(groups, ants, head=('Psalmi', 'Psalms'), single=None, gp=True):
    """psalm rows where a psalm of a group may be unknown (None): its place is marked in preparation"""
    if not any(p_ is None for g in groups for p_ in g): return psalm_rows(groups, ants, head, single=single, gp=gp)
    out = []
    for gi, g in enumerate(groups):
        hd = {'la': head[0], 'en': head[1]} if head and gi == 0 else None
        a = (ants[gi] if ants and gi < len(ants) else None) if single is None else (single if gi == 0 else None)
        if any(p_ is None for p_ in g):
            out.append(P9(('<h>%s</h>\n' % head[0] if hd else '') + ('<r>Ant.</r> %s\n' % a if a else '') + ph9('Antiphona et Psalmus' if not a else 'Psalmus') + ('\n<r>Ant.</r> %s' % a if a and single is None else '')))
        else:
            aa = [a] if single is None else None
            la = psalms_block([g], aa, hd, 'la', single if gi == 0 else None, gp); en_ = psalms_block([g], aa, hd, 'en', single if gi == 0 else None, gp)
            out.append(put(la[0], en_[0]))
    return out

def ss9(d):
    s = season(d)[0]; k = (d - easter(d.year)).days
    if s == 'pent': return 'pasch' if k < 56 else 'pt'
    if s == 'tri': return 'pasch'
    return s
def key9(d):
    """the key of the Proper of Time files for a date (TEMPORA_EYEPASS.md)"""
    s, wk, n, prop = season(d); w = (d.weekday() + 1) % 7; E_ = easter(d.year); k = (d - E_).days
    if s == 'nat':
        md = d.strftime('%m%d')
        if md == '1230': return 'nat-1230-dom' if w == 0 else 'nat-1230-sab' if w == 6 else 'nat-1230'
        if md == '0105': return 'nat-0105-dom' if w == 0 else 'nat-0105'
        if md in ('0102', '0103', '0104'): return 'nat-%s-dom' % md if w == 0 else 'nat-' + md     # the octave days print a Sunday form and a weekday form (v1 pdf 868-890)
        if '0107' <= md <= '0112':
            e6 = datetime.date(d.year, 1, 6)
            inv = e6 + datetime.timedelta(days=3) if e6.weekday() == 6 else e6 + datetime.timedelta(days=(6 - e6.weekday()) % 7)
            if d == inv: return 'nat-inv'
            # the days "de Octava" are counted, not dated: Prima ... Quarta die infra Octavam (v1 pdf 347-355) are the first to fourth
            # days on which the Octave is kept; the Inventio (the Sunday) and B. Gundisalvus (10 Jan., or "in Feriam ij. proxime
            # sequentem" when the Inventio is on the 10th, pdf 355) take the other two
            gon = datetime.date(d.year, 1, 10)
            if gon == inv: gon = inv + datetime.timedelta(days=1)
            n_ = 1 + sum(1 for k_ in range((d - datetime.date(d.year, 1, 7)).days) if datetime.date(d.year, 1, 7 + k_) not in (inv, gon))
            if d != gon and 1 <= n_ <= 4: return 'nat-01%02d' % (6 + n_)
        return 'nat-' + md
    if s == 'tri': return 'tri%d' % k
    if s == 'adv': return 'adv%d-%d' % (n, w)
    if s == 'pent': return 'pent%d' % k
    if s == 'pt': return 'pt%d-%d' % (n, w)
    if s == 'pe': return 'pe%d-%d' % (n, w) if n else 'nat-' + d.strftime('%m%d')
    if s == 'sept': return 'sept%d-%d' % (1 + (d - (E_ - datetime.timedelta(days=63))).days // 7, w)
    if s == 'cin': return 'cin-%d' % w
    if s == 'quad': return 'quad%d-%d' % (n, w)
    if s == 'pass': return 'pass%d-%d' % (1 + (d - (E_ - datetime.timedelta(days=14))).days // 7, w)
    if s == 'pasch': return 'pasch%d-%d' % (n, w)
    return None
OCTEP9 = ('nat-0107', 'nat-0108', 'nat-0109', 'nat-0110', 'nat-0111', 'nat-0112')
CCOCT9 = ('pent61', 'pent62', 'pent63', 'pent64', 'pent65', 'pent66', 'pent67')
CCDAY9 = {'pent61': 'Prima', 'pent62': 'Secunda', 'pent64': 'Tertia', 'pent65': 'Quarta', 'pent66': 'Quinta'}
CCBSET9 = {'pent61': 1, 'pent62': 2, 'pent64': 0, 'pent65': 1, 'pent66': 2}     # 'Benedictio ... cum duabus reliquis de secundo/tertio/primo Nocturno'
def ccoct9(k, e):
    """a day of the Corpus Christi octave: 'PER OCTAVAM CORPORIS CHRISTI. Quando infra Octavam Corporis Christi de ipsa agitur, hoc
    modo fiat Officium, nisi Dominica fuerit' (pent61, v2 pdf 270-271); the Sunday (pdf 274-278) and the Octave day (pdf 281-284)
    with 'Antiphonæ, Psalmi et ℣. ex primo (secundo, tertio) Nocturno Festi' and Lauds, Hours, Vespers 'ut in Festo'"""
    F = json.loads(json.dumps(VT9['pent60'])); B = json.loads(json.dumps(VT9['pent61'])); e = json.loads(json.dumps(e or {}))
    M = e.get('mat') or {}
    for a_, b_ in (('gospel_7', 'gospel7'), ('homily_head_7', 'homily7')):
        if a_ in M: M[b_] = M.pop(a_)
    base = {h: F[h] for h in ('prime', 'terce', 'sext', 'none', 'compl', 'al') if h in F}
    if M.get('ante_laudes_vr'): base['al'] = M['ante_laudes_vr']
    if k in ('pent63', 'pent67'):
        base['laud'] = F['laud']; base['v2'] = {x: y for x, y in F['v2'].items() if x != 'commem'}
        base['mat'] = {x: F['mat'][x] for x in ('invit', 'hymn', 'npsalms', 'nants', 'nvr') if x in F['mat']}
        base['oratio'] = F['oratio']
        if k == 'pent63':      # 'AD VESPERAS. Psalmi, Antiphona super Psalmos, Capitulum et Hymnus ut in ij. Vesperis Festi'; ℣. and Magnificat its own
            vs = e.get('vesp') or {}
            e['v2'] = _merge9(e.get('v2') or {}, {x: vs[x] for x in ('vr', 'magn') if vs.get(x)})
            e['_hours_oratio'] = F['oratio']    # 'AD TERTIAM, SEXTAM ET NONAM. Antiphonæ, Capitula, ℟℟., ℣℣. et Oratio ut in Festo'
        e.pop('laud_rubric', None)
        lr = e.get('laud') or {}
        if isinstance(lr, dict): lr.pop('rubric', None)
    else:
        base['laud'] = B['laud']; base['oratio'] = B['oratio']
        base['v2'] = _merge9({x: y for x, y in F['v2'].items() if x not in ('commem', 'magn', 'vr')}, B['v2'])
        if k == 'pent66':      # the Octave day's I Vespers: 'Psalmi, Antiphona super Psalmos, Capitulum et Hymnus ut in secundis Vesperis Festi' with its ℣. and Magnificat (pdf 281)
            V8 = VT9['pent67'].get('v1') or {}
            base['v2'] = _merge9(base['v2'], {x: V8[x] for x in ('vr', 'magn') if V8.get(x)}); base['v2']['oratio'] = VT9['pent67'].get('oratio') or F['v2'].get('oratio')
        for x in ('invit', 'hymn'): M.pop(x, None)     # 'Invitatorium Christum Regem adorémus. et Hymnus Sacris solémniis. ut in Festo'
        base['mat'] = {'invit': F['mat']['invit'], 'hymn': F['mat']['hymn'], 'npsalms': F['mat']['npsalms'],
                       'nants': [B['per_octavam_nants']['%s die infra Octavam' % CCDAY9[k]]], 'bset': CCBSET9[k]}
        # '¶ Feria sexta infra Octavam Corporis Christi in Laudibus et Vesperis, Sabbato autem in Laudibus tantum, fiat Memoria de Octava SS. Trinitatis.'
        base['commem'] = [c for c in B.get('commem') or [] if k == 'pent61' or (k == 'pent62' and 'Laud' in c.get('title', ''))]
        lo = next((c.get('oratio') for c in base['commem'] if 'Laud' in c.get('title', '')), None)
        for c in base['commem']:
            if c.get('oratio_ref') and not c.get('oratio') and lo: c['oratio'] = lo      # 'Oratio Omnípotens sempitérne Deus., ut supra ad Memoriam ... in Laudibus.'
        e.pop('commem', None)
    e = _merge9(base, e); e['mat'] = _merge9(base['mat'], M)
    e['_ccoct'] = True
    return e
_RES9 = {}
def resum9(d):
    """the entry of a Sunday after the 21st after the octave of Trinity: 'Cum fuerint plures viginti duabus, tunc post vigesimam primam Dominicam resumantur quæ eo anno superfuerunt post Octavam Epiphaniæ,
    quoad Orationem, Lectiones secundi Nocturni, Homiliam, Antiphonam ad Benedictus et Antiphonam ad Magnificat, hoc ordine : ... Si fuerint viginti quinque, Dominica vigesima secunda erit quæ est tertia
    post Octavam Epiphaniæ ; vigesima tertia quæ est quarta, et vigesima quarta quæ est quinta ... Et ultimo loco semper ponitur quæ sequitur hic ordine vigesima secunda' (vol. 2 pp. 358-359, pdf 440-441)"""
    if d in _RES9: return _RES9[d]
    s, wk, n, prop = season(d); r = None
    if s == 'pt' and d.weekday() == 6 and n and n >= 21:
        T_ = (adv1(d.year) - easter(d.year) - datetime.timedelta(days=70)).days // 7
        if n == T_: r = VT9.get('pt22-0')
        elif n >= 22:
            X = VT9.get('pe%d-0' % (5 - (T_ - 1 - n))) or {}; M = X.get('mat') or {}
            r = {'oratio': X.get('oratio'), 'laud': {'bened': g9(X, 'laud', 'bened')}, 'v2': {'magn': g9(X, 'v2', 'magn')},
                 'mat': dict({k: v for k, v in M.items() if k.startswith(('gospel', 'homily'))}, lessons={k: v for k, v in (M.get('lessons') or {}).items() if k in '456789'}, lesson_heads={k: v for k, v in (M.get('lesson_heads') or {}).items() if k in '456789'})}
    _RES9[d] = r; return r
def ent9(d):
    """the day's entry of the files, with what its printed rubrics take from another entry ('ut in Festo', 'ut per Octavam')"""
    k = key9(d); e = resum9(d) or VT9.get(k)
    if k in OCTEP9: return _merge9(VT9.get('nat-octep', {}), e or {})
    if k and k.startswith('pent') and 50 <= int(k[4:]) <= 55 and k in VT9:      # Pentecost week: 'ut in Festo' (pent49 rubrics)
        base = {kk: vv for kk, vv in VT9['pent49'].items() if kk in ('laud', 'prime', 'terce', 'sext', 'none', 'v2', 'compl', 'al')}
        base = json.loads(json.dumps(base))
        for h in ('laud', 'v2'): _pop(base.get(h), 'bened', 'magn', 'oratio', 'ants', 'ant', 'ants_note')
        base['laud']['ant'] = None
        for h in ('prime', 'terce', 'sext', 'none'): _pop(base.get(h), 'ant')
        e = _merge9(base, e)
        e['mat'] = _merge9({'nvr': g9(VT9['pent49'], 'mat', 'nvr'), 'npsalms': g9(VT9['pent49'], 'mat', 'npsalms'), 'invit': None}, e.get('mat') or {})
        e['_week_of'] = 'pent49'
        if any('sola Aña. Factus est repénte' in r_ for r_ in e.get('rubrics') or []) and not g9(e, 'mat', 'nants'):    # Monday: 'Super Psalmos sola Aña. Factus est repénte ...'
            n1 = g9(VT9['pent49'], 'mat', 'nants')
            if isinstance(n1, list) and n1 and n1[0].startswith('Factus est repénte'): e['mat']['nants'] = [n1[0]]
    if k == 'pent46' and k in VT9:     # the Octave day of the Ascension, v1 pdf 637-639
        F = json.loads(json.dumps(VT9['pent39'])); e = json.loads(json.dumps(e)); M = e.get('mat') or {}
        base = {h: F[h] for h in ('laud', 'prime', 'terce', 'sext', 'none', 'v2', 'compl', 'al') if h in F}     # 'AD LAUDES. Omnia ut in Festo'; 'AD HORAS ET II. VESPERAS. Omnia ut in Festo'
        if M.get('ante_laudes_vr'): base['al'] = M['ante_laudes_vr']
        base['mat'] = {x: F['mat'][x] for x in ('hymn', 'nants', 'npsalms', 'nvr') if x in F['mat']}    # 'Hymnus Ætérne Rex altíssime.'; 'IN NOCTURNO. Psalmi, Antiphonæ et ℣. ut in Festo'
        e['v2'] = {}; e.pop('v1', None)
        sun = d - datetime.timedelta(days=4)
        if any(RV.get(c.get('rank') or '', 0) >= RV.get('Duplex', 99) and not c.get('_vot') for c in ECAL.get(sun, [])):     # the Sunday within the octave kept a feast (three lessons in Paschaltide): its homily was not read. 'Si Homilia Dominicæ infra
            # Octavam Ascensionis lecta non fuerit, neque Feria sexta subsequenti legi possit, in ipsa die Octava Ascensionis duæ primæ Lectiones dicantur
            # de Homilia ipsius Dominicæ, ut notatum est pag. 547 ... Tertia vero Lectio erit ut supra' (v1 pdf 638; so read, Joseph 18 Dec 2026)
            S_ = (VT9.get('pent42') or {}).get('mat') or {}
            M = json.loads(json.dumps(M)); L_ = M.setdefault('lessons', {}); H_ = M.get('lesson_heads') if isinstance(M.get('lesson_heads'), dict) else {}
            L_['1'] = S_['lessons']['1']; L_['2'] = S_['lessons']['2']
            H_ = dict(H_); H_['1'] = (S_.get('lesson_heads') or {}).get('1') or H_.get('1'); H_['2'] = 'Lectio ij.'; M['lesson_heads'] = H_
            for x in ('gospel1', 'homily1', 'gospel_1', 'homily_head_1'):
                if S_.get(x): M[x] = S_[x]
            e['_homdom'] = True
        e = _merge9(base, e); e['mat'] = _merge9(base['mat'], M)
    if k in CCOCT9 and k in VT9:     # Corpus Christi octave, v2 pdf 270-284
        e = ccoct9(k, e)
    if k and re.fullmatch(r'tri[1-6]', k) and k in VT9:     # Easter week: 'Hours as on Monday', Vespers and Compline as on Easter day
        b = {'prime': VT9['tri1'].get('prime'), 'terce': VT9['tri1'].get('terce'), 'sext': VT9['tri1'].get('sext'), 'none': VT9['tri1'].get('none')}
        b = json.loads(json.dumps(b)); _pop(b.get('prime'), 'oratio')
        e = _merge9(b, e)
        v2 = dict(VT9['tri0'].get('v2') or {}); [v2.pop(x, None) for x in ('magn', 'oratio', 'commem')]
        if int(k[3:]) > 2: [v2.pop(x, None) for x in ('resp_after', 'vr_after', 'oratio_after')]
        e['v2'] = _merge9(v2, e.get('v2') or {})
        if int(k[3:]) > 3 and not g9(e, 'v2', 'commem'): e['v2']['commem'] = g9(VT9['tri3'], 'v2', 'commem')
        c = dict(VT9['tri0'].get('compl') or {})
        if int(k[3:]) > 2: c.pop('oratio', None)
        e['compl'] = _merge9(c, e.get('compl') or {})
    return e
TOTUM9 = ('nat-1225', 'nat-0101', 'nat-0106', 'nat-inv', 'tri0', 'pent39', 'pent49', 'pent56', 'pent60', 'pt0-5')
def lat9(row): return [row[0], row[0]]
def antemat9(): return put('<h>Ante Matutinum</h>\n<n>Pater noster et Credo in Deum secreto.</n>', '<h>Before Matins</h>\n<n>Our Father and the Apostles\' Creed silently.</n>')
def tedeum9(): return put('<h>Te Deum</h>\n<r>Canticum SS. Ambrosii et Augustini</r>\n%s' % TEDEUM[0], '<h>Te Deum</h>\n%s' % TEDEUM[1])
def hyrow9(t, head='Hymnus'): return P9('<h>%s</h>\n%s' % (head, t or ph9('Hymnus')))
def alle9(d):
    k = (d - easter(d.year)).days; return 0 <= k < 56
def little_ants9(e):
    a5 = g9(e, 'laud', 'ants'); a1 = g9(e, 'laud', 'ant')
    if isinstance(a5, list) and len(a5) == 5: return {'Prima': a5[0], 'Tertia': a5[1], 'Sexta': a5[2], 'Nona': a5[4]}
    if a1: return {h: a1 for h in ('Prima', 'Tertia', 'Sexta', 'Nona')}
    return {}
HSEC9 = {'Prima': 'prime', 'Tertia': 'terce', 'Sexta': 'sext', 'Nona': 'none'}
def vesp1_9(d, kn, en_, s):
    """I Vespers on the eve d of the proper day whose key is kn"""
    V = en_.get('v1') or {}; dn = d + datetime.timedelta(days=1)
    rows = [lib_row('incipit', lambda t, l: laus(t, l, s))]
    ants = V.get('ants'); ant = res9(V.get('ant'), 'ant', ('nat-0106',)) if V.get('ant') else None
    if kn == 'pent49': groups = [[145], [146], [147]]
    elif kn == 'pasch0-0': groups = P['VESP']['6'][0]
    elif kn == 'nat-0113': groups = [[109], [110], [111], [112], [116]]
    else: groups = LP
    if isinstance(ants, list) and len(ants) == 5: rows += psalm_rows(groups, ants)
    else: rows += psalm_rows(groups, None, single=ant) if ant else psalm_rows(groups, [None] * len(groups))
    cap, hy, vr = V.get('cap'), V.get('hymn'), V.get('vr')
    if kn == 'pasch0-0' and not cap:     # 'Capitulum Christus resúrgens. et Hymnus Ad cenam Agni próvidi., ut in Psalterio'
        c = sv(P['CAP']['vesp_sat'], 'pasch'); cap, hy = (c[0], c[1]), c[2]
    if kn == 'nat-0113':
        cap = cap or g9(VT9['nat-0106'], 'v2', 'cap'); hy = hy or g9(VT9['nat-0106'], 'v2', 'hymn')
    rows.append(capblk9(res9(cap, 'cap', (kn, 'nat-0106')) if cap else None, hy9t(hy, abbr_from=hy, dox=None), vr if vr is None else (res9(vr, 'vr', (kn, 'nat-0106')) or vr), resp=V.get('resp')))
    rows.append(gospel_row('m', res9(V.get('magn'), 'ant', (kn,))))
    rows.append(orblk9(V.get('oratio') or en_.get('oratio')))
    for c in V.get('commem') or []:
        if re.search(r'\bsi\b.*Dominica', c.get('title') or '') and d.weekday() != 6: continue
        rows.append(comm9(c))
    if kn == 'pasch0-0':
        m = P['MEM_CRUCIS']; rows += memoria_row('Vespera', 'pasch')[:1]
    rows.append(conclusio9(alle9(dn) and kn != 'pent56'))
    return rows
def compl9(d, s, w, C9=None, ps=None, inpace=None, hymn_none=False, nopsalm90=False, haec=None, oratio=None, dox=None):
    """Compline with the pieces the files print (C9: {ant, nunc|nunc_ant, cap, resp, hymn, vr, oratio}); the rest as in the psalter"""
    C9 = C9 or {}; C = P['COMPL']
    rows = [lib_row('compl_incipit'), lib_row('compl_lectio'), lib_row('compl_conf'), lib_row('compl_deus', lambda t, l: laus(t, l, s))]
    groups = ps or [g for g in C['ps'] if not (nopsalm90 and g == [90])]
    ant = res9(C9.get('ant'), 'ant') if C9.get('ant') else (C['ant']['pasch'] if s == 'pasch' else C['ant']['pa'])
    rows += psalm_rows(groups, None, single=ant)
    if haec:
        rows.append(P9('<r>℟.</r> ' + haec))
    elif C9.get('cap') or C9.get('resp'):
        L_ = ['<h>Capitulum</h>']
        cap = res9(C9.get('cap'), 'cap')
        L_ += ['<r>%s</r>' % cap[0], cf9(re.sub(r'\s*(?:℟|R)\. Deo grátias\.$', '', cap[1])), '<r>℟.</r> Deo grátias.'] if cap else [ph9('Capitulum')]
        L_ += ['', '<h>Responsorium</h>', rbr9(C9.get('resp')) or ph9('Responsorium')]
        rows.append(P9('\n'.join(L_)))
    else:
        r = compline(d, s, w, raw=True); i = next((k for k, x in enumerate(r) if COMMON[x[0]].startswith('<h>Capitulum</h>')), None)
        if inpace is not None and i is not None:
            rr = compline(d, s, 0 if inpace else 2, raw=True)
            i2 = next((k for k, x in enumerate(rr) if COMMON[x[0]].startswith('<h>Capitulum</h>')), None); rows.append(rr[i2])
        elif i is not None: rows.append(r[i])
    if not hymn_none:
        if C9.get('hymn'):
            hla = hy9t(C9['hymn'])
        else:
            hy = complhy9(d, s); hla = hymn9(hy)[0]; dx = dox if dox is not None else dox9(d)
            if dx: hla = swap9(hla, dx)
        v = res9(C9.get('vr'), 'vr') if C9.get('vr') else None
        al = ', allelúia' if s == 'pasch' else ''
        vv = VR(v, 'la') if v else '<r>℣.</r> Custódi nos, Dómine, ut pupíllam óculi%s.\n<r>℟.</r> Sub umbra alárum tuárum prótege nos%s.' % (al, al)
        rows.append(P9('<h>Hymnus</h>\n%s\n\n%s' % (hla or ph9('Hymnus'), vv)))
    n = C9.get('nunc') or C9.get('nunc_ant')
    if not n and s == 'pasch' and 39 <= (d - easter(d.year)).days <= 47: n = g9(VT9.get('pent39'), 'compl', 'nunc_ant')     # 'usque ad Completorium Vigiliæ Pentecostes exclusive, etiam in festis Sanctorum' (pent39)
    n = res9(n, 'ant') if n else nunc9(d, s)
    rows.append(nuncrow9(n))
    rows.append(orblk9(oratio, dv=True) if oratio else lib_row('compl_oratio'))
    rows += [lib_row('compl_concl'), ord_row('compl_salve', tp=tp_compl9(d))]
    return rows
def prime_v9(d):
    """the verse of ℟. Jesu Christe at Prime that a feast prints for the days after it ('Iste ℣. dicatur quotidie ad Primam')"""
    md = d.strftime('%m%d'); k = (d - easter(d.year)).days
    if md >= '1225' or md <= '0105': return g9(VT9.get('nat-1225'), 'prime', 'vr', 0)
    if '0106' <= md <= '0113': return g9(VT9.get('nat-0106'), 'prime', 'vr', 0)
    if 7 <= k <= 38: return 'Qui surrexísti a mórtuis.'     # vol. 1 pdf 593 (Dominica in Albis): '... ¶ Et sic dicatur usque ad Ascensionem, nisi aliter notetur.'
    if 39 <= k <= 48:
        m = re.search(r'V\. ([^.]+\.)', g9(VT9.get('pent39'), 'prime', 'resp_note') or ''); return m.group(1) if m else None
    # 'Versus Qui ventúrus es in mundum. dicatur ad Primam per totum Adventum, etiam in festis Sanctorum, nisi aliter notetur.' (vol. 1 p. 165, pdf 251)
    if season(d)[0] == 'adv': return 'Qui ventúrus es in mundum.'
    return 'Qui sedes ad déxteram Patris.' if k < 0 or k > 55 or k >= 49 else None
def natalle9(d):
    """the short responsories of the Hours with the double Allelúia from Christmas to the octave day of the Epiphany: 'Ab hac die usque in
    crastinum Octavæ Epiphaniæ exclusive, quotidie dicuntur Responsoria Horarum cum Allelúia., excepto festo sanctorum Innocentium' (vol. 1
    p. 214, pdf 300; 'etiam in festis Sanctorum', p. 257, pdf 343); the Innocents: 'Responsoria ad Primam, Tertiam, Sextam et Nonam dicantur
    absque Allelúia., nisi Dominica fuerit' (p. 770, pdf 856): Prime is one of them"""
    md = d.strftime('%m%d')
    return (md >= '1225' or md <= '0113') and not (md == '1228' and d.weekday() != 6)
def horalle9(d, E=None, kk=None):
    """the short responsories of the Hours with the double Allelúia outside Paschal time. Totum Duplex: 'Responsoria Horarum, etiam extra tempus
    Paschale, dicuntur cum duplici ALLELUIA, præterquam a Septuagesima usque ad Pascha' (§ XVI n. 2, vol. 1 pdf 51). Solemn Octaves: 'dicuntur quotidie
    (extra Septuagesimam tamen) cum ALLELUIA; quod etiam servetur in festis Duplicibus, et in Octavis aut festis Simplicibus, infra Octavas Solemnes
    occurrentibus' (§ XXII n. 2, pdf 55; an Advent Sunday in them is of the Sunday, § XXII n. 5). 'R. R. de Communi Sanctorum ad Horas cum duplici
    Allelúia. dicantur in festis Totis Duplicibus et infra Octavas Solemnes extra Septuagesimam' (p. 33*, pdf 1339). Christmas to the Epiphany's octave
    day: natalle9. Prime is one of the Hours ('Responsoria ad Primam, Tertiam, Sextam et Nonam', p. 770, pdf 856).
    E: the feast's Office (_rk 4 also for a day of a solemn Octave; 'Solemnis' is its octave day), kk: the key of a day of the Proper of Time"""
    n = (easter(d.year) - d).days
    if natalle9(d): return True
    if 1 <= n <= 63: return False       # from Septuagesima
    return bool(E and (E['_rk'] >= 4 or E.get('_rank') == 'Solemnis' or in_solemn_oct9(d))) or kk in TOTUM9 + CCOCT9
def allresp9(r):
    """a short responsory of the Common in that form, as the book prints it: 'R. Reges Tharsis et ínsulæ múnera ófferent, * Allelúia, allelúia. Reges
    Tharsis. V. Reges Arabum et Saba dona addúcent. Allelúia. Glória. Reges Tharsis.' (vol. 1 p. 257, pdf 343)"""
    if not isinstance(r, (list, tuple)) or len(r) < 5 or not all(isinstance(x, str) for x in r) or re.search('allel', ' '.join(r[:2]), re.I): return r
    return [r[0].rstrip() + ' ' + lc1(r[1].strip()).rstrip(' .,:;') + ',', 'Allelúia, allelúia.', r[2], 'Allelúia.', r[4]]
def prime9(d, s, e, ant, oratio=None, quicumque=False, hymn=True, dox=None, alle=False, dbl=False):
    """Prime of a proper day: the chapter Regi sæculórum, ℟. Jesu Christe with the verse the files print, then as in the psalter"""
    P_ = e.get('prime') or {}
    rows = [ord_row('incipit_prime', lambda t, l: laus(t, l, s))]
    if hymn: rows.append(hyrow9(swap9(hymn9(P['HOUR_HYMN']['Prima'])[0], dox) if dox else hymn9(P['HOUR_HYMN']['Prima'])[0]))
    groups = P['PRIME_PS'] + ([[234]] if quicumque else [])
    a = res9(P_.get('ant'), 'ant', (key9(d),)) if P_.get('ant') else ant
    rows += psalm_rows(groups, None, single=a) if a else psalm_rows(groups, [None] + [False] * (len(groups) - 1))
    L_ = ['<h>Capitulum Responsorium Versus</h>']
    cap = res9(P_['cap'], 'cap') if isinstance(P_.get('cap'), list) else None
    if not cap: cap = ('1. Tim. 1.', 'Regi sæculórum immortáli, et invisíbili, soli Deo honor et glória in sæcula sæculórum. Amen.')
    L_ += ['<r>%s</r>' % cap[0], cf9(cap[1]), '<r>℟.</r> Deo grátias.', '']
    r5 = P_.get('resp') if isinstance(P_.get('resp'), list) else None
    if r5: L_.append(rbr9(r5))
    else:
        pv = None
        if isinstance(P_.get('vr'), list) and len(P_['vr']) == 1: pv = P_['vr'][0]
        m = re.search(r'V\. ([^.]+\.)', P_.get('resp_note') or '')
        if m: pv = m.group(1)
        pv = pv or prime_v9(d)
        if pv:
            A = ', allelúia, allelúia' if alle else ''
            if alle or dbl or natalle9(d): L_.append(rbr9(['Jesu Christe Fili Dei vivi miserére nobis,', 'Allelúia, allelúia.', pv, 'Allelúia, allelúia.', 'Jesu Christe.']))     # vol. 1 pdf 593: '℟. Jesu Christe Fili Dei vivi miserére nobis, * Allelúia, allelúia. Jesu Christe. ℣. Qui surrexísti a mórtuis. Allelúia, allelúia. Glória. Jesu Christe.'
            else: L_.append('<r>℟.br.</r> Jesu Christe Fili Dei vivi * Miserére nobis%s. Jesu Christe.\n<r>℣.</r> %s Miserére nobis.\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto. Jesu Christe.' % (A, pv))
        else: L_.append(ph9('Responsorium breve'))
    v2 = P_.get('vr') if isinstance(P_.get('vr'), list) and len(P_['vr']) == 2 else None
    L_ += ['', VR(v2, 'la') if v2 else '<r>℣.</r> Exsúrge Dómine ádjuva nos%s.\n<r>℟.</r> Et líbera nos propter nomen tuum%s.' % ((', allelúia',) * 2 if alle else ('', ''))]
    rows.append(P9('\n'.join(L_)))
    rest = little(d, s, 0, 'Prima'); i = next((k for k, r in enumerate(rest) if 'Capitulum Responsorium' in COMMON[r[0]]), None)
    tail = rest[i + 1:] if i is not None else []
    if oratio:     # the day's own prayer at Prime (Holy Week, Easter day)
        end_ = []      # 'Dóminus vobíscum. ℟. Et cum spíritu tuo. Benedicámus Dómino. ℟. Deo grátias.' after the prayer (Easter day, vol. 1 p. 483, pdf 569; Monday and Tuesday, p. 489, pdf 575)
        if 0 <= (d - easter(d.year)).days <= 6:
            q_ = ordt9('prime_oratio_pacem').split('\n'); end_ = [P9('\n'.join(q_[next(i for i, x in enumerate(q_) if x == '<r>℟.</r> Amen.') + 1:]).strip('\n'))]
        tail = [y for r in tail for y in ([orblk9(oratio)] + end_ if COMMON[r[0]].startswith('<h>Oratio') else [r])]
    return rows + tail
def little9(d, s, e, hour, ant, oratio, dox=None, laudcap=None, hymn_override=None, alle_conc=False):
    X = e.get(HSEC9[hour]) or {}
    rows = [lib_row('incipit', lambda t, l: laus(t, l, s))]
    hy = hymn_override or hymn9(P['HOUR_HYMN'][hour])[0]
    if dox and not hymn_override: hy = swap9(hy, dox)
    rows.append(hyrow9(hy))
    a = res9(X.get('ant'), 'ant', (key9(d),)) if X.get('ant') else ant
    groups = P['HOUR_PS'][hour]
    rows += psalm_rows(groups, None, single=a) if a else psalm_rows(groups, [None] + [False] * (len(groups) - 1))
    cap = X.get('cap')
    if (not cap and re.search(r'ut in Laudibus', X.get('cap_note') or '')) or (isinstance(cap, str) and 'ut in Laudibus' in cap): cap = laudcap
    rows.append(capblk9(cap, vr=X.get('vr'), resp=X.get('resp') if isinstance(X.get('resp'), list) else None, head='Capitulum Responsorium Versus', with_hymn=False))
    rows.append(orblk9(X.get('oratio') or oratio))
    rows.append(conclusio9(False))
    return rows
AL9 = {'pent48': ['Ascéndo ad Patrem meum et Patrem vestrum, allelúia.', 'Deum meum et Deum vestrum, allelúia.'],      # Ordo 10 May 1913, the Vigil of Pentecost: 'Ante L. V. Ascendo...'; the versicle of the feast, vol. 1 p. 540, pdf 626
       'nat-1225': ['Puer natus est nobis.', 'Et fílius datus est nobis.']}   # nat-1225 rubric after the Te Deum: the versicle before Lauds
def lauds9(d, s, e, kk, nocap=False, alle=False, comms=()):
    La = e.get('laud') or {}
    al = e.get('al') or g9(e, 'mat', 'al') or g9(e, 'mat', 'ante_laudes_vr') or AL9.get(kk)
    inc_la, inc_en = ordl9('incipit_laud')
    rows = [P9(laus(inc_la.replace('<h>Incipit</h>\n', '<h>Incipit</h>\n' + (VR(al, 'la') if al else ph9('Versus')) + '\n'), 'la', s))]
    a5 = La.get('ants'); a1 = La.get('ant')
    if isinstance(a5, list) and len(a5) == 5: rows += psalm_rows(P['LAUDS_SUN'], a5)
    elif a1: rows += psalm_rows(P['LAUDS_SUN'], None, single=res9(a1, 'ant', (kk,)))
    else: rows += psalm_rows(P['LAUDS_SUN'], [None] * 5)
    if not nocap: rows.append(capblk9(La.get('cap'), hy9t(La.get('hymn'), abbr_from=g9(e, 'v1', 'hymn')), La.get('vr')))
    rows.append(gospel_row('b', res9(La.get('bened'), 'ant', (kk,))))
    rows.append(orblk9(La.get('oratio') or e.get('oratio')))
    for c in list(La.get('commem') or []) + list(comms):
        rows.append(comm9(c))
    rows.append(conclusio9(alle))
    if kk == 'nat-1225':
        # vol. 1 p. 212 (pdf 298): 'Finito Te Deum., si Missa immediate non sequatur, dicatur: V. Puer natus est nobis.'; p. 213 (pdf 299), after Lauds
        t0 = COMMON[rows[0][0]]; rows[0] = P9(t0.replace('<h>Incipit</h>\n', '<h>Incipit</h>\n<n>Finito Te Deum., si Missa immediate non sequatur, dicatur:</n>\n', 1))
        rows.append(put(LAUDMISSA9, LAUDMISSA9_EN))
    return rows
LAUDMISSA9 = '\n'.join(['<h>Quando Missa fuerit celebranda</h>',      # the rubric's own words, vol. 1 p. 213 (pdf 299)
    '<n>Prædicto modo dicantur Laudes, quando Missa non celebratur inter Matutinum et Laudes. Quando vero Missa fuerit celebranda, statim post Te Deum. inchoetur; et dicta Communione In splendóribus., absque Versiculo et absque Deus in adjutórium. immediate inchoetur Antiphona j. Laudum.</n>',
    '<n>Non dicatur Capitulum, neque Hymnus, neque ℣., sed immediate post quintam Antiphonam dicatur ad Benedictus Aña. Glória in excélsis Deo.</n>',
    '<n>Repetita post Canticum Antiphona prædicta, dicat Sacerdos, qui cantavit Missam:</n>',
    '<r>℣.</r> Dóminus vobíscum.', '<r>℟.</r> Et cum spíritu tuo.', 'Orémus.',
    'Da nobis, quæsumus Dómine Deus noster: ut qui Nativitátem Dómini nostri Jesu Christi mystériis nos frequentáre gaudémus, dignis conversatiónibus ad ejus mereámur perveníre consórtium: Qui tecum vivit.',
    '<r>℟.</r> Amen.', '<r>℣.</r> Dóminus vobíscum.', '<r>℟.</r> Et cum spíritu tuo.', '<n>Subjungat Diaconus:</n>', '<r>℣.</r> Ite missa est.', '<r>℟.</r> Deo grátias.',
    '<n>Et sic terminentur simul Missa et Laudes.</n>'])
LAUDMISSA9_EN = '\n'.join(['<h>When Mass is to be celebrated</h>',
    '<n>Lauds are said in the aforesaid manner when Mass is not celebrated between Matins and Lauds. But when Mass is to be celebrated, it is begun at once after the Te Deum; and when the Communion In splendóribus has been said, the first antiphon of Lauds is begun at once, without the versicle and without Deus in adjutórium.</n>',
    '<n>Neither chapter, nor hymn, nor versicle is said, but directly after the fifth antiphon there is said at the Benedictus the antiphon Glory to God in the highest.</n>',
    '<n>When this antiphon has been repeated after the canticle, the priest who sang the Mass says:</n>',
    '<r>℣.</r> The Lord be with you.', '<r>℟.</r> And with thy spirit.', 'Let us pray.',
    'Grant us, we beseech thee, O Lord our God: that we who rejoice to keep in these mysteries the Nativity of our Lord Jesus Christ, may by worthy living deserve to come to his fellowship: who liveth and reigneth with thee.',
    '<r>℟.</r> Amen.', '<r>℣.</r> The Lord be with you.', '<r>℟.</r> And with thy spirit.', '<n>The deacon adds:</n>', '<r>℣.</r> Go, the Mass is ended.', '<r>℟.</r> Thanks be to God.',
    '<n>And so the Mass and Lauds end together.</n>'])
def vesp2_9(d, s, e, kk, groups, single=None, ants=None, alle=False, comms=(), cap_from=None):
    V = e.get('v2') or {}
    rows = [lib_row('incipit', lambda t, l: laus(t, l, s))]
    if ants: rows += psalm_rows(groups, ants)
    else: rows += psalm_rows(groups, None, single=single) if single else psalm_rows(groups, [None] * len(groups))
    cap = V.get('cap') or g9(cap_from, 'cap'); hy = V.get('hymn') or g9(cap_from, 'hymn'); vr = V.get('vr') or g9(cap_from, 'vr')
    rows.append(capblk9(res9(cap, 'cap', (kk,)) if cap else None, hy9t(hy, abbr_from=g9(e, 'v1', 'hymn')), vr))
    rows.append(gospel_row('m', res9(V.get('magn'), 'ant', (kk,))))
    rows.append(orblk9(V.get('oratio') or e.get('oratio')))
    own = list(V.get('commem') or []); comms = list(comms)
    if any(c in comms for c in own): own = []     # the caller passed the II Vespers' own Memoriae already, with their conditions applied (sec_comms9); before, each came twice
    seen = []
    for c in own + comms:
        if c in seen: continue     # the same Memoria printed twice in the files (the Octave of the Epiphany's and the day's own)
        seen.append(c); rows.append(comm9(c))
    rows.append(conclusio9(alle))
    return rows

def R9(e, pat):
    return [r for r in (e.get('rubrics') or []) if re.match(pat, r)]
def notes9(rs): return [note9(r) for r in rs]
def comm_for9(e, where, d):
    """entry-level Memoriae (key 'commem') that the title places at Lauds ('laud') or Vespers ('v2'), conditions applied"""
    out = []
    for c in e.get('commem') or []:
        t = c.get('title') or ''
        if re.search(r'\bsi\b[^,]*Dominica', t) and d.weekday() != 6: continue
        at = 'laud' if re.search(r'Laud', t) else 'v1' if re.search(r'(?<![iI])j\. Vesperis|(?<!I)I\. Vesperas', t) else 'v2' if re.search(r'Vesper', t) else None
        if at == where: out.append(c)
    return out
def sec_comms9(lst, d, inv=None):
    out = []
    for c in lst or []:
        t = c.get('title') or ''
        if inv is not None and 'xij. Januarii' in t:
            if t.startswith('Deinde (nisi') and inv.day == 12: continue
            if t.startswith('Si vero') and inv.day != 12: continue
        out.append(c)
    return out
NATSS9 = ('nat-1226', 'nat-1227', 'nat-1228', 'nat-1229', 'nat-1231')     # the saints of the Christmas octave as vol. 1 prints them (fix/tempora_nat3.json)
NOC_PS9 = {'nat-1226': [[1, 2, 3], [4, 5, 8], [10, 14, 20]], 'nat-1227': [[18, 33, 44], [46, 60, 63], [74, 96, 98]], 'nat-1228': [[1, 2, 7], [8, 10, 14], [23, 24, 71]], 'nat-1229': [[1, 2, 3], [4, 5, 8], [10, 14, 20]], 'nat-1231': [[1, 2, 3], [4, 5, 8], [14, 20, 23]],   # Commune unius Confessoris Pontificis, Psalmi 1-23 (v1 pdf 1374-1379)
             # 'Psalmi de Communi unius Martyris, pag. 39*' (v1 pdf 835); 'de Communi Apostolorum, pag. 27*' (pdf 841)
           'nat-1225': [[2, 18, 44], [47, 71, 84], [88, 95, 97]], 'nat-0101': [[2, 18, 23], [44, 47, 86], [95, 96, 97]],     # vol. 1 p. 230 (2, 18, 23), p. 234 (47, 86), pp. 235-236 (95-97); p. 233, with the first psalm of the II Nocturn, is missing from the scan: Ps. 44 as the Antiphonarium O.P. 1862, t. 1 pp. 219-220 (pdf 224-225), prints it beside the same two others (Ant. iv. ... Ps. Eructávit.; Ant. v. Suscépimus, cum Ps. Magnus Dóminus; Ant. vj. Homo, cum Ps. Fundaménta)
          
           'nat-0106': [[28, 45, 46], [65, 71, 85], [94, 95, 96]], 'nat-0113': [[28, 45, 46], [65, 71, 85], [86, 95, 96]],
           'nat-inv': [[8, 18, 44], [47, 49, 71], [81, 97, 98]]}
NOC_PS9.update({'nat-0102-dom': NOC_PS9['nat-1226'], 'nat-0103-dom': NOC_PS9['nat-1227'], 'nat-0104-dom': NOC_PS9['nat-1228']})   # 'Psalmi ... ut in Festo' (v1 pdf 876)
NATOCT9 = ('nat-0102', 'nat-0102-dom', 'nat-0103', 'nat-0103-dom', 'nat-0104', 'nat-0104-dom')     # the octave days of St Stephen, St John, the Innocents (fix/tempora_nat4.json)
def inv_date9(y):
    e6 = datetime.date(y, 1, 6)
    return e6 + datetime.timedelta(days=3) if e6.weekday() == 6 else e6 + datetime.timedelta(days=(6 - e6.weekday()) % 7)
def matins9(d, s, kk, e):
    M_ = e.get('mat') or {}; w = (d.weekday() + 1) % 7
    rows = [antemat9(), lib_row('mat_incipit', lambda t, l: laus(t, l, s))]
    v1hy = g9(e, 'v1', 'hymn') or g9(VT9.get(e.get('_week_of') or ''), 'v1', 'hymn')
    if kk == 'nat-1230': v1hy = g9(VT9['nat-1225'], 'v1', 'hymn')     # 'Hymnus Christe Redémptor ómnium., ut in Nativitate Domini, pag. 201.' (vol. 1 p. 222, pdf 308), whose last strophe is 'ut in j. Vesperis'
    if kk != 'nat-0106':     # Epiphany: 'Non dicatur Invitatorium, neque Hymnus'
        iv = M_.get('invit'); iv = res9(iv, 'ant', (kk, 'nat-0101')) if iv and isref9(iv) else iv
        rows.append(lat9(invit_row(iv, 9)))
        rows.append(hyrow9(hy9t(M_.get('hymn'), abbr_from=v1hy)))
    three = kk in NOC_PS9 or kk in ('pent56', 'pent60', 'pt0-5', 'pent63', 'pent67')
    if three:
        nps = NOC_PS9.get(kk) or noct_psalms9(M_.get('npsalms')) or [[None] * 3] * 3
        na = M_.get('nants'); nv = M_.get('nvr')
        if kk == 'nat-0113': na = g9(VT9['nat-0106'], 'mat', 'nants'); nv = nv or g9(VT9['nat-0106'], 'mat', 'nvr')
        if isinstance(na, list) and len(na) == 10: na = [na[0:3], na[3:6], [na[7] if kk == 'nat-0113' else na[6], na[8], na[9]]]
        if isinstance(na, list) and len(na) == 9 and all(isinstance(x, str) or x is None for x in na): na = [na[0:3], na[3:6], na[6:9]]
        for ni in range(3):
            head = ('In %s Nocturno' % ['I', 'II', 'III'][ni], '%s Nocturn' % ['First', 'Second', 'Third'][ni])
            a3 = na[ni] if isinstance(na, list) and ni < len(na) and isinstance(na[ni], list) else [None] * 3
            rows += ps_rows9([[p_] for p_ in nps[ni]], a3, head)
            v = nv[ni] if isinstance(nv, list) and ni < len(nv) else None
            rows.append(P9(vr9(v) if v else ph9('Versus')))
            rows += mat_lessons9(d, M_, [3 * ni + 1, 3 * ni + 2, 3 * ni + 3], bset=ni, close='haec' if kk in ('nat-1225', 'nat-1228') and ni == 0 else None)
            if kk == 'nat-1225' and ni == 0:      # vol. 1 p. 203 (pdf 289)
                rows[-3] = P9(re.sub(r'^(<h>Lectio \w+</h>\n)', r'\1<n>Tres Lectiones sequentes legantur sine titulo.</n>\n', COMMON[rows[-3][0]]))
        gen = M_.get('genealogy')
        # 'Postea sequitur: Dóminus vobíscum. R. Et cum spíritu tuo. Inítium sancti Evangélii secúndum Matthæum. R. Glória tibi Dómine. Cap. 1.' (vol. 1
        # p. 211, pdf 297; the Epiphany, 'Sequéntia sancti Evangélii secúndum Lucam', p. 255, pdf 341): said, so shown as said
        mg = re.match(r'(Postea sequitur:) Dóminus vobíscum\. ℟\. Et cum spíritu tuo\. (.+?)\. ℟\. Glória tibi Dómine\. (Cap\. \d+\.)$', (gen or {}).get('rubric', ''))
        if gen and mg: rows.append(P9('<h>Genealogia</h>\n<n>%s</n>\n%s<r>%s. %s</r>\n<r>℟.</r> Glória tibi Dómine.\n%s' % (mg.group(1), DV9L, mg.group(2), mg.group(3), cf9(gen.get('text', '')))))
        elif gen: rows.append(P9('<h>Genealogia</h>\n<n>%s</n>\n%s' % (gen.get('rubric', ''), cf9(gen.get('text', '')))))
        if M_.get('no_tedeum') and w != 0:      # Holy Innocents (v1 pdf 855): 'Non dicatur Canticum Te Deum., sed repetatur ix. Responsorium ... usque ad Versum ..., nisi Dominica fuerit.'
            r9 = (M_.get('resp') or {}).get('9')
            rows.append(P9('<n>%s</n>\n<r>℟.</r> %s * %s' % (M_['no_tedeum'], r9[0], r9[1]) if r9 else '<n>%s</n>' % M_['no_tedeum']))
        else: rows.append(tedeum9())
        return rows
    # one Nocturn
    head = ('In Nocturno', 'Nocturn')
    na = M_.get('nants'); a1 = na[0] if isinstance(na, list) and len(na) == 1 else None
    nv = M_.get('nvr'); v = nv[0] if isinstance(nv, list) and nv else None
    if M_.get('nvr_by_feria') or g9(VT9.get('nat-octep'), 'mat', 'nvr_by_feria') and kk in OCTEP9:
        v = feria_pick9(M_.get('nvr_by_feria') or {}, d) or v
    bset = M_.get('bset')
    if kk == 'nat-1224':
        groups, ants, _ = P['FER_MAT'][str(w)]; rows += psalm_rows(groups, ants, head)
    elif kk in ('nat-1230', 'nat-0105') or kk in OCTEP9:
        # 5 Jan.: 'Super Psalmos sola Aña. Dóminus dixit ad me ... Psalmus Quare fremuérunt gentes. cum octo ceteris ut in Circumcisione, pag. 230. et
        # sequentibus.' (vol. 1 p. 245, pdf 331): the nine psalms of 1 Jan. (NOC_PS9)
        ps9 = {'nat-1230': [2, 18, 44, 47, 71, 84, 88, 95, 97], 'nat-0105': [p_ for g_ in NOC_PS9['nat-0101'] for p_ in g_]}.get(kk, [28, 45, 46, 65, 71, 85, 86, 95, 96])
        rows += psalm_rows([[p_] for p_ in ps9], None, head, single=a1) if a1 else psalm_rows([[p_] for p_ in ps9], [None] + [False] * 8, head)
        if kk in OCTEP9: bset = noct_of_feria(w)
    elif kk in NATOCT9:     # 'Super Psalmos sola Aña ... Psalmus Beátus vir ... cum octo ceteris de Communi unius Martyris, pag. 39*' / 'ut in Festo'; 'Benedictiones secundum Feriam' (v1 pdf 874, 881, 888)
        ps9 = [p_ for g in NOC_PS9[M_['psalms_of']] for p_ in g] if M_.get('psalms_of') else [p_ for nc in cres(M_['psalms_common'])['mat']['noct'] for p_ in nc[0]]
        rows += psalm_rows([[p_] for p_ in ps9], None, head, single=a1); bset = noct_of_feria(w)
    else:
        nps = [psnum9(x) for x in M_['psalms']] if isinstance(M_.get('psalms'), list) else (psnums9(M_.get('npsalms')) or [])
        if kk == 'tri5' or kk == 'tri6' or not nps: nps = nps or [None, None, None]
        ants = na if isinstance(na, list) and len(na) == 3 else None
        rows += ps_rows9([[p_] for p_ in nps], ants, head, single=a1 if not ants else None) if (ants or a1) else ps_rows9([[p_] for p_ in nps], [None, False, False], head)
    rows.append(P9(vr9(v) if v else ph9('Versus')))
    rows += mat_lessons9(d, M_, [1, 2, 3], bset=bset)
    if M_.get('machine_note'): rows.insert(2, note_row(M_['machine_note'], 'The lessons and responsories are a machine reading of the 1909 Breviary, not yet checked against the book.'))
    if not (kk == 'nat-1224' or M_.get('no_tedeum')): rows.append(tedeum9())     # pent48 (vol. 1 pdf 645): 'Non dicatur Te Deum. nec repetatur iij. R.'
    return rows
def proper9(d):
    """the whole Office of a day of the Proper of Time that is wholly proper, from the files; None if they have no entry for it"""
    kk = key9(d); s = season(d)[0]; w = (d.weekday() + 1) % 7; pref9(d)
    if kk in ('tri-3', 'tri-2', 'tri-1'): return triduum9(d, kk, VT9[kk])
    if kk and re.fullmatch(r'tri[0-6]', kk) and kk in VT9: return easter9(d, kk, ent9(d))
    if kk == 'nat-0111' and inv_date9(d.year).day == 10: return None      # B. Gundisalvi transferred here (rubric in nat-0110)
    if kk == 'pt0-5' and any(RV.get(c['rank'] or '', 0) >= 3 for c in ECAL.get(d, [])): return None    # precedence with a Duplex feast of the day: not decided here
    ok = kk in NATSS9 or kk in ('nat-1224', 'nat-1225', 'nat-1230', 'nat-0101', 'nat-0105', 'nat-0106', 'nat-inv', 'nat-0113', 'pent39', 'pent48', 'pent49', 'pent56', 'pent60', 'pt0-5') \
        or kk in CCOCT9 or kk == 'pent46' or kk in OCTEP9 or (kk and re.fullmatch(r'pent5[0-5]', kk) and kk in VT9) or (kk in NATOCT9 and kk in VT9)
    if not ok: return None
    e = ent9(d)
    if not e: return None
    ss = 'pasch' if s in ('pent',) and (d - easter(d.year)).days < 56 else ('pt' if s in ('pent', 'pt') else s)
    if s == 'nat': ss = 'nat'
    dox = dox9(d); alle = alle9(d) and kk in TOTUM9 + tuple('pent%d' % i for i in range(50, 56))
    H = {'Matutinum': matins9(d, ss, kk, e)}
    # Lauds
    lc = list(comm_for9(e, 'laud', d)); oc = [dict(c, _d=d) for c in ECAL.get(d, []) if c.get('_oct') and not c['_oct'].get('tempo')] if kk in ('pent46', 'pent48') else []
    if kk in OCTEP9 or kk == 'nat-0113': pass
    H['Laudes'] = lauds9(d, ss, e, kk, nocap=(kk == 'nat-1225'), alle=alle, comms=lc)
    if oc:      # before the Memoria of Our Lady (§ XXXIII n. 3)
        i_ = next((i for i, r in enumerate(H['Laudes']) if i and re.match(r'<h>(Commemoratio|Memoria|Conclusio)', COMMON[r[0]])), len(H['Laudes']) - 1)
        H['Laudes'][i_:i_] = comm_eye9(oc, 'Laudes')
    # Little Hours
    la = little_ants9(e); src = e; laudcap = g9(e, 'laud', 'cap')
    if kk in OCTEP9: src = _merge9({h: VT9['nat-0106'].get(h) for h in ('terce', 'sext', 'none')}, {'prime': e.get('prime')}); la = dict(little_ants9(VT9['nat-0106']), Prima=g9(e, 'prime', 'ant'))
    if kk == 'nat-1230': src = _merge9({h: VT9['nat-1230-dom'].get(h) for h in ('terce', 'sext', 'none')}, {'prime': e.get('prime') or {}}); la = dict(little_ants9(VT9['nat-1230-dom']), Prima=g9(e, 'laud', 'ant'))
    if kk in CCOCT9: la = little_ants9(VT9['pent60']); laudcap = g9(VT9['pent60'], 'laud', 'cap')     # 'AD HORAS. Omnia dicantur ut in Festo' (pent61, pent63, pent67)
    orat = e.get('_hours_oratio') or e.get('oratio') or g9(e, 'laud', 'oratio')
    pal = alle9(d)
    # 'in omnibus Dominicis, nisi festum Totum Duplex evenerit, dicatur Symbolum sancti Athanasii' (vol. 1 p. 29, pdf 115); 'Si in die Dominica de eo
    # fiat Officium, in Prima dimittitur Symbolum S. Athanasii : excepto festo SS. Trinitatis, in quo dicitur' (§ XVI n. 2, pdf 51): not on the
    # Finding of our Lord nor at Pentecost (Ordo 1913, 12 Jan. and 11 May: no 'Q.')
    H['Prima'] = prime9(d, ss, src, la.get('Prima'), quicumque=((w == 0 and kk not in NATSS9 + TOTUM9) or kk == 'pent56'), dox=dox, alle=pal, dbl=horalle9(d, kk=kk))
    for h in ('Tertia', 'Sexta', 'Nona'):
        hov = hy9t(g9(e, 'terce', 'hymn')) if (h == 'Tertia' and g9(e, 'terce', 'hymn')) else None
        H[h] = little9(d, ss, src, h, la.get(h), orat, dox=dox, laudcap=laudcap, hymn_override=hov)
    # Vespers: I Vespers of tomorrow's proper day, else II Vespers
    H['Vespera'], H['Completorium'] = vespers_compl9(d, ss, kk, e, w)
    # the octave of the Epiphany is a Simplex one ('Ad Primam et Completorium dicuntur Preces', § XXI n. 3, pdf 54). Prime: 'Preces et Oratio In hac hora'
    # (vol. 1 p. 260, pdf 346); the octave day: 'Preces (nisi Dominica fuerit)' (p. 286, pdf 372; Ordo 1913, 13 Jan.: 'In Prim. preces'). Compline: 'Si in
    # Vesperis Officium fuerit de Octava, dicantur Preces in Completorio, finita post Canticum Nunc dimittis. Aña Allelúia, Omnes de Saba vénient.'
    # (p. 261, pdf 347); the eve of the octave day: 'Finita post Canticum Nunc dimíttis Antiphona, dicantur Preces' (p. 282, pdf 368); its own evening:
    # 'Omittantur Preces' (p. 287, pdf 373). Not when the evening is of tomorrow's feast (the Inventio, B. Gundisalvi)
    if w != 0 and (kk in OCTEP9 or kk == 'nat-0113'):
        preces_put9(H, compl=kk in OCTEP9 and (eve9(d) or ('nat-0113',))[0] == 'nat-0113' and off9(d + datetime.timedelta(days=1))['kind'] != 'feast')
    if kk == 'pent48':      # Preces printed out at Prime, then 'Dómine Deus omnípotens, qui ad princípium'; 'Ad reliquas Horas non dicantur Preces' (vol. 1 p. 559, pdf 645; Ordo 10 June 1916: 'In Prim. Preces; Cap. Pacem... Or. Domine Deus...')
        preces_put9(H, compl=False); H['Prima'] = [ord_row('prime_oratio_pacem') if r[0] == ord_row('prime_oratio_regi')[0] else r for r in H['Prima']]
    if w != 0 and (kk in NATOCT9 or kk == 'nat-0105'): preces_put9(H, compl=kk != 'nat-0105')     # 'Preces, ut pag. 32. notatum est' / 'Preces ut pag. 151.' (v1 pdf 876, 890; nat-0105: 'Preces et Oratio In hac hora', pdf 331)
    return H
def preces_put9(H, prime=True, compl=True):
    conf, vis = ord_row('prime_conf')[0], ord_row('compl_oratio')[0]
    if prime: H['Prima'] = [ord_row('prime_preces') if r[0] == conf else r for r in H.get('Prima') or []]
    C = H.get('Completorium') or []
    i = next((k for k, r in enumerate(C) if r[0] == vis or COMMON[r[0]].startswith('<h>Oratio')), None)
    if compl and i is not None and any(r[0] == ord_row('compl_concl')[0] for r in C): C.insert(i, ord_row('compl_preces'))
def eve9(d):
    """(key, entry) of tomorrow when its I Vespers are printed in the files and take today's Vespers"""
    dn = d + datetime.timedelta(days=1); kn = key9(dn)
    if kn in ('nat-1225', 'nat-0101', 'nat-0106', 'nat-inv', 'nat-0113', 'pent39', 'pent49', 'pent56', 'pent60', 'pasch0-0') and g9(VT9.get(kn), 'v1'):
        if kn == 'nat-0113' and dn.weekday() == 6: return None
        return kn, VT9[kn]
    return None
def vespers_compl9(d, ss, kk, e, w):
    ev = eve9(d); dn = d + datetime.timedelta(days=1)
    if ev:
        kn, en_ = ev
        V = vesp1_9(d, kn, en_, ss)
        if kn == 'pasch0-0':
            V = [r for r in V if 'Memoria de Cruce' not in COMMON[r[0]]]
            V = V[:-1] + [comm9(c) for c in comm_for9(en_, 'v1', d)] + V[-1:]
        C9 = en_.get('compl_v1') or (VT9['nat-1225'].get('compl') if kn == 'nat-0101' else en_.get('compl') if kn in ('nat-0106', 'nat-inv', 'nat-0113') else None)
        if kn == 'nat-0113': C9 = g9(VT9, 'nat-octep', 'compl')
        if kn == 'pasch0-0': return V, compline(d, 'pasch', w)
        sN = 'pasch' if kn.startswith('pent') and kn != 'pent56' else ('pt' if kn in ('pent56', 'pent60') else ss)
        C = compl9(d, sN if kn.startswith('pent') else (ss if ss != 'nat' else 'pa'), w, C9, inpace=True, dox=dox9(dn) or False)
        return V, C
    V2 = e.get('v2') or {}
    E_ = easter(d.year); k = (d - E_).days; alle = alle9(d) and kk not in ('pent56', 'pent60')
    vc = list(sec_comms9(V2.get('commem'), d, inv_date9(d.year))) + comm_for9(e, 'v2', d)
    # on the Ascension only the next day's Office has its Memoria (Ordo 1913, 1 May: 'In L. nulla m. ... In V. m. seq. tantum'); on its octave day the next and the Saints'
    # octaves (Ordo 1913, 8 May: 'In L. m. Pii ... In V. m. sequ. et Pii'); on Trinity Sunday the next (Ordo 1913, 18 May: 'In V. m. seq.')
    EV_ = []
    if kk in ('pent39', 'pent46', 'pent56'):
        TX_ = feast_day(dn); nx_ = [dict(TX_['fe'], _d=dn, _v1=True, _next=True)] if TX_ and not TX_.get('oct') and TX_['fe']['rank'] != 'Tres Lectiones' else []
        if not (kk == 'pent56' and nx_ and any((nx_[0]['title'] or '')[:14] in (c.get('title') or '') for c in vc)): EV_ = comm_eye9(nx_ + ([dict(c, _d=d) for c in ECAL.get(d, []) if c.get('_oct') and not c['_oct'].get('tempo')] if kk == 'pent46' else []), 'Vespera')
    if kk == 'nat-inv' and d.day == 10:     # nat-0110: B. Gundisalvi 'carebit j. Vesperis, de quibus fiet sola Memoria in ij. Vesperis Inventionis Domini'
        g_ = [c for c in ECAL.get(d + datetime.timedelta(days=1), []) if c['title'].startswith('B. Gundisálvi')]
        G_ = PFIX.get('B. Gundisálvi Conf. O.P.') or {}
        if g_ and G_.get('v1.magn') and G_.get('oratio'):     # his I Vespers (vol. 1 p. 805-806): Ad Magnificat Aña., 'V. Ora pro nobis beáte Gundisálve. R. Ut digni efficiámur promissiónibus Christi.', Oratio
            # before the octave's: 'Memoria festi Simplicis, et supra, præcedit Memoriam Octavæ non solemnis' (§ XXXIII n. 1, vol. 1 pdf 68), and the page prints
            # the octave's as 'Deinde ... de Octava Epiphaniæ Memoria sic fiat' (p. 281, pdf 367)
            vc = [{'title': g_[0]['title'], 'ant': G_['v1.magn'], 'vr': ['Ora pro nobis beáte Gundisálve.', 'Ut digni efficiámur promissiónibus Christi.'], 'oratio': G_['oratio']}] + vc
    if kk == 'nat-1225':
        V = vesp2_9(d, ss, e, kk, [[109], [110], [111], [129], [131]], ants=V2.get('ants'), alle=False, comms=vc, cap_from=e.get('v1'))
    elif kk in NATSS9 and kk != 'nat-1231':     # (31 Dec, Simplex: 'no II Vespers'; I Vespers of the Circumcision) 'AD II. VESPERAS. Psalmi et Antiphonæ de Nativitate, pag. 214.' (v1 pdf 840, 846)
        V = vesp2_9(d, ss, e, kk, [[109], [110], [111], [129], [131]], ants=g9(VT9['nat-1225'], 'v2', 'ants'), alle=False, comms=comm_for9(e, 'v2', d))
    elif kk == 'nat-1230':
        V = [lib_row('incipit', lambda t, l: laus(t, l, ss))] + psalm_rows([[109], [110], [111], [129], [131]], g9(VT9['nat-1225'], 'v2', 'ants'))
        V.append(note9('Capitulum, Hymnus et quæ sequuntur de j. Vesperis S. Silvestri, ut die xxxj. Decembris notatum est.'))
        V.append(P9('<h>Capitulum Hymnus Versus</h>\n' + ph9('Capitulum, Hymnus, Versus de j. Vesperis S. Silvestri')))
        V.append(gospel_row('m', (PFIX.get('S. Silvéstri Papæ et Conf.') or {}).get('v1.magn'))); V.append(orblk9(None))      # 'Ad Magnificat Aña. Conféssor Dómini Silvéster', before and after the Canticle
        V += [comm9(c) for c in g9(VT9['nat-0101'], 'v1', 'commem')[1:] if False] + [comm9(c) for c in vc]
        V.append(conclusio9(False))
    elif kk == 'nat-0101':
        try: g = [[p_] for p_ in cres('virg')['v2']['ps']]
        except Exception: g = None
        V = vesp2_9(d, ss, e, kk, g or [[None]] * 5, single=V2.get('ant'), comms=vc, cap_from=e.get('v1')) if g else None
    elif kk == 'nat-0106' or kk in OCTEP9 or kk == 'nat-inv':
        F6 = VT9['nat-0106'].get('v2') or {}
        single = res9(V2.get('ant'), 'ant', ('nat-0106',)) if V2.get('ant') else F6.get('ant')
        if kk in OCTEP9: vc = vc + [c for c in VT9['nat-octep'].get('commem', []) if 'Vesper' in c.get('title', '')]
        V = vesp2_9(d, ss, e, kk, [[109], [110], [111], [112], [116]], single=single, comms=vc, cap_from=F6 if kk != 'nat-inv' else e.get('v1'))
    elif kk == 'nat-0113':
        V = [lib_row('incipit', lambda t, l: laus(t, l, ss))] + psalm_rows([[109], [110], [111], [112], [116]], [None, False, False, False, False])
        V.append(note9('Antiphona super Psalmos, Capitulum, Responsorium, Hymnus, ℣., Antiphona ad Magnificat et Oratio de j. Vesperis S. Hilarii.'))
        V.append(P9('<h>Capitulum Hymnus Versus</h>\n' + ph9('de j. Vesperis S. Hilarii')))
        V.append(gospel_row('m', None)); V.append(orblk9(None))
        V += [comm9(c) for c in vc]; V.append(conclusio9(False))
    elif kk in NATOCT9:     # 'AD II. VESPERAS. Super Psalmos Aña. ... Psalmus Dixit Dóminus. cum ceteris de Communi ...' (v1 pdf 872, 880, 887)
        V = vesp2_9(d, ss, e, kk, [[p_] for p_ in cres(V2['psalms_common'])['v2']['ps']], single=V2.get('ant'), comms=comm_for9(e, 'v2', d))
    elif kk == 'nat-1224' or kk == 'nat-0105':
        V = None
    else:     # Ascension, Pentecost and its week, Trinity, Corpus Christi, Sacred Heart
        F_ = VT9['pent49'] if e.get('_week_of') == 'pent49' else e
        ps = psnums9(g9(F_, 'v2', 'psalms')) or [None] * 5
        single = g9(F_, 'v2', 'ant')
        V = vesp2_9(d, ss, e, kk, [[p_] for p_ in ps], single=single, alle=alle, comms=vc, cap_from=e.get('v1') if kk == 'pent56' else None)
        if EV_: V[-1:-1] = EV_
    if V is None: V = vespers(d, ss if ss != 'nat' else 'adv', w)
    # Compline
    if kk == 'pent60' or kk in CCOCT9: C = compl9(d, 'pt', w, e.get('compl'), inpace=True)     # '¶ Eodem modo dicatur Completorium per totam Octavam' (pent60)
    elif kk in ('pent56', 'pt0-5'): C = compline(d, 'pt', w)
    elif kk == 'pent39': C = compl9(d, 'pasch', w, e.get('compl'), inpace=True)
    elif kk == 'pent49' or (kk and re.fullmatch(r'pent5[0-4]', kk)): C = compl9(d, 'pasch', w, VT9['pent49'].get('compl'), inpace=True, nopsalm90=True)
    elif kk.startswith('nat-'):
        md = d.strftime('%m%d')
        C9 = (VT9['nat-1225'].get('compl') if (md >= '1225' or md <= '0104') else VT9['nat-octep'].get('compl') if md >= '0106' else None)
        if kk == 'nat-inv': C9 = e.get('compl')
        C = compl9(d, ss if ss != 'nat' else 'pa', w, C9, inpace=kk in TOTUM9 or md >= '1225')
    else: C = compline(d, ss, w)
    return V, C

def ps50_9(): return put(psalms_block([[50]], None, None, 'la', None, False)[0], psalms_block([[50]], None, None, 'en', None, False)[0])
def cant9(num, ant, gp=True, ant_after_only=False):
    h = {231: ('Canticum: Benedictus', 'Canticle: Benedictus'), 232: ('Canticum: Magnificat', 'Canticle: Magnificat'), 233: ('Canticum: Nunc dimittis', 'Canticle: Nunc dimittis')}[num]
    if ant_after_only:
        return [psalm_rows([[num]], None, h, gp=gp)[0], P9('<r>Ant.</r> %s' % ant if ant else ph9('Antiphona'))]
    return [psalm_rows([[num]], [ant], h, gp=gp)[0]]
OD9 = json.load(open(os.path.join(HERE, 'fix', 'eyepass_grok.json'), encoding='utf-8'))['offices']['officium-defunctorum']
REQ9 = put('Réquiem ætérnam dona eis Dómine: * et lux perpétua lúceat eis.', 'Eternal rest grant unto them, O Lord: * and let perpetual light shine upon them.')
def dps9(items, head=None):
    """the psalms of the Office of the Dead (vol. 1 pp. 174*-193*): each psalm (or psalms said as one), 'Réquiem ætérnam' in place of
    Glória Patri ('Iste ℣. dicatur in fine singulorum Psalmorum et Canticorum'), and its antiphon after it, as the book prints it"""
    rows = []
    for i, (ps, ant) in enumerate(items):
        hd = {'la': head[0], 'en': head[1]} if head and i == 0 else None
        hd2 = (('Canticum: Magnificat', 'Canticle: Magnificat') if ps == [232] else ('Canticum: Benedictus', 'Canticle: Benedictus') if ps == [231] else None)
        if hd2: hd = {'la': hd2[0], 'en': hd2[1]}
        la = psalms_block([ps], None, hd, 'la', None, False)[0]; en_ = psalms_block([ps], None, hd, 'en', None, False)[0]
        rows += [put(la, en_), REQ9]
        if ant: rows.append(P9('<r>Ant.</r> %s' % re.sub(r'\s+([:;?!])', r'\1', ant)))     # the page's spacing before the colon, as written elsewhere on the site
    return rows
def dorat9(which):
    """the prayers after the Office of the Dead: 'Fidelium' alone (All Souls, Lauds: 'Oratio tamen Fidélium. sola dicatur') or the
    three of the ordinary Office for the Brethren, Sisters, Familiars and Benefactors (book 177*-178*)"""
    O = {re.match(r'(Oratio \w+)', o).group(1) if re.match(r'Oratio \w+\.', o) else str(i): o for i, o in enumerate(OD9['oratio'])}
    fid = 'Fidélium Deus ómnium cónditor et redémptor, animábus famulórum famularúmque tuárum remissiónem cunctórum tríbue peccatórum: ut indulgéntiam, quam semper optavérunt, piis supplicatiónibus consequántur. Qui vivis et regnas cum Deo Patre in unitáte Spíritus sancti Deus, per ómnia sæcula sæculórum.'
    L_ = ['<r>℣.</r> A porta ínferi.', '<r>℟.</r> Erue Dómine ánimas eórum.', '<r>℣.</r> Dóminus vobíscum.', '<r>℟.</r> Et cum spíritu tuo.', '<c>O</c>rémus.']
    if which == 'fidelium': L_ += [cf9(fid), '<r>℟.</r> Amen.']
    else:
        L_ += [cf9('Deus, véniæ largítor et humánæ salútis auctor, quæsumus cleméntiam tuam: ut nostræ congregatiónis fratres, soróres, familiáres et benefactóres, qui ex hoc sæculo transiérunt, beáta María semper Vírgine intercedénte cum ómnibus Sanctis tuis, ad perpétuæ beatitúdinis consórtium perveníre concédas.'),
               cf9('Deus, qui nos patrem et matrem honoráre præcepísti, miserére cleménter animábus paréntum nostrórum: eorúmque peccáta dimítte, nosque eos in ætérnæ claritátis gáudio fac vidére.'), cf9(fid), '<r>℟.</r> Amen.']
    L_ += ['<n>Finita ultima Oratione, non subdatur Dóminus vobíscum., neque Benedicámus Dómino., neque Fidélium., sed tantum:</n>', '<r>℣.</r> Requiéscant in pace.', '<r>℟.</r> Amen.']
    return P9('<h>Oratio</h>\n' + '\n'.join(L_))
def dvesp9(which='ordinarium'):
    """the Vespers of the Dead (book 175*-178*)"""
    V = OD9['v1']; ps = [114, 119, 120, 129, 137]
    rows = [note9('Absque Pater noster. absolute inchoetur:')]
    rows += dps9([([p], a) for p, a in zip(ps, V['ants'])], ('Psalmi', 'Psalms'))
    rows += dps9([([232], V['magn'])])
    rows += [note9('Finita post Canticum Antiphona, dicatur secreto Pater noster., deinde legendo voce mediocri:')] + dps9([([145], None)]) + [dorat9(which)]
    return rows
def dlaud9(which):
    """the Lauds of the Dead (book 187*-193*): 62 and 66 under one antiphon ('Hic non dicitur Réquiem'), and 148-150"""
    L = OD9['laud']; a = L['ants']
    rows = [note9('Ad Laudes immediate inchoetur:')]
    rows += dps9([([50], a[0]), ([64], a[1]), ([62, 66], a[2]), ([222], a[3]), ([148, 149, 150], a[4])], ('Psalmi', 'Psalms'))
    rows += dps9([([231], L['bened'])])
    rows += [note9('Finita post Canticum Antiphona, dicatur secreto Pater noster., deinde legendo voce mediocri:')] + dps9([([129], None)]) + [dorat9(which)]
    return rows
def animae9(d, w):
    """2 November (vol. 2 pp. 938-943, fix/s_octnov.json, read by eye): Matins and Lauds of the Dead with its own lessons and
    responsories, the Hours as the page sets them, the Gospel at Pretiosa"""
    A = PFIX.get('Commemorátio Ómnium Fidélium Defunctórum') or {}; M_ = OD9['mat']; R_ = A.get('rubrics') or []
    H = {}
    rows = [note9(R_[0]), note9(R_[1])]
    ps = [5, 6, 7, 22, 24, 26, 39, 40, 41]
    RS = {k: v for k, v in (A.get('resp') or {}).items() if k != '9'}
    r9 = A.get('resp9_printed') or ''
    r9 = re.sub(r'^℟\. ix\.\s*', '<r>℟.</r> ', r9); r9 = re.sub(r'\s*℣\. ([ivxj]+)\.\s*', lambda m: '\n<r>℣.</r> ', r9); r9 = re.sub(r'\s*℟\.\s*(?=Líbera me)', '\n<r>℟.</r> ', r9)
    RS['9'] = '\n'.join(R2_9['_r9def']['la']) if R2_9.get('_r9def') else r9      # with the repetitions the page gives only by their cues
    LH = {k: re.sub(r'^IN I+\. NOCTURNO\.\s*', '', v) for k, v in (A.get('lesson_heads') or {}).items()}
    for ni in range(3):
        head = ('In %s Nocturno' % ['I', 'II', 'III'][ni], '%s Nocturn' % ['First', 'Second', 'Third'][ni])
        rows += dps9([([ps[3 * ni + j]], M_['nants'][ni][j]) for j in range(3)], head)
        rows.append(P9(VR(M_['nvr'][ni], 'la') + '\nPater noster.\n<r>℣.</r> Et ne nos indúcas in tentatiónem.\n<r>℟.</r> Sed líbera nos a malo.'))      # after each of the three versicles (vol. 2 pp. 180*, 183*, 186*, pdf 1294, 1297, 1300)
        if ni == 0: rows.append(note9(R_[3]))
        rows += mat_lessons9(d, {'lessons': A.get('lessons') or {}, 'lesson_heads': LH, 'resp': RS}, [3 * ni + 1, 3 * ni + 2, 3 * ni + 3], tu_autem=False, bless=False)
    rows.append(note9('Quo dicto, statim inchoentur Laudes.'))
    H['Matutinum'] = rows
    H['Laudes'] = [note9(next((r for r in R_ if r.startswith('AD LAUDES')), ''))] + dlaud9('fidelium')
    fid = dorat9('fidelium')
    for h in ('Prima', 'Tertia', 'Sexta', 'Nona'):
        rb = [re.split(r'\s*Deinde ', r)[0] for r in R_ if r.startswith('AD PRIMAM' if h == 'Prima' else 'AD TERTIAM')]
        rows = notes9(rb[:1])
        rows += psalm_rows(P['PRIME_PS'] if h == 'Prima' else P['HOUR_PS'][h], None, gp=False)
        rows.append(P9('<r>Ant.</r> Réquiem ætérnam dona eis Dómine: et lux perpétua lúceat eis.'))
        if h == 'Prima': rows.append(ord_row('prime_conf'))
        rows.append(fid)
        if h == 'Prima': rows += notes9([r for r in R_ if r.startswith('AD PRETIOSA')][:1])
        if h == 'Nona': rows += notes9([r for r in R_ if r.startswith('Finita Nona')][:1])
        H[h] = rows
    return H
PN9L, PNC9L = '<n>Pater noster, secreto.</n>', '<n>Pater noster, et Credo in Deum, secreto.</n>'
def pater9(rows, line):
    """the Pater noster (and Credo) said in secret, in the first piece of rows with a heading, under its heading: 'Dicto Pater noster. et Credo in Deum., postquam
    versis vultibus ad Altare Fratres se signaverint, dicantur tres Psalmi' (vol. 1 pp. 436-479)"""
    i = next(i for i, r in enumerate(rows) if COMMON[r[0]].startswith('<h>')); h, _, b = COMMON[rows[i][0]].partition('\n')
    e = COMMON[rows[i][1]] if len(rows[i]) > 1 else None; he, _, be = (e or '').partition('\n')
    return rows[:i] + [put('%s\n%s\n%s' % (h, line, b), '%s\n%s\n%s' % (he, {PN9L: '<n>Our Father, silently.</n>'}.get(line, '<n>Our Father, and I believe in God, silently.</n>'), be) if e else None)] + rows[i + 1:]
def pret_tri9(e):
    """Prime of the three days, after the prayer (vol. 1 pp. 443, 463, 477-478, pdf 529, 549, 563-564): 'Pronuntiatis Luna et quæ de Calendario et Martyrologio pronuntianda sunt,
    et responso Deo grátias., dicatur Pretiósa. ... Deinde, omisso Glória Patri., subjungatur: Kyrie eléison ... Psalmus 116 ... omisso Glória Patri ... Non dicatur Fidélium ánimæ.'
    Thursday the Gospel John 13, Friday 'cum Lectione tamen de Constitutionibus', Saturday the Gospel Matthew 28, all printed on the page"""
    cut = lambda t, l: '\n'.join(x for x in t.split('\n') if not re.match(r'^(?:<n>Deinde Glória Patri|<c>G</c>lória Patri)', x))
    rows = [P9('<h>Martyrologium</h>\n<n>Lectio de Martyrologio (in præparatione).</n>'), ord_row('pretiosa', cut)]
    pt = g9(e, 'pretiosa', 'text'); g = next((x[len('Evangelium. '):] for x in pt if x.startswith('Evangelium. ')), None) if isinstance(pt, list) else g9(e, 'pretiosa', 'gospel')
    if g:
        m = re.match(r'^Secúndum (\S+) Cap\. (\d+)\. (.+?) Tu autem Dómine', g)
        gl = '<r>Secúndum %s Cap. %s.</r>\n%s Tu autem Dómine miserére nostri.\n<r>℟.</r> Deo grátias.' % (m.group(1), m.group(2), cf9(m.group(3)))
        rows.append(P9('\n'.join(x for x in ordt9('pretiosa_lectio_evang').replace('{GOSPEL}', gl).split('\n') if not re.match(r'^(?:⟦a⟧<n>Fratres qui|⟦a⟧<r>Secúndum Joánnem\. Cap\. 1|⟦a⟧<c>I</c>n princípio|⟦a⟧<r>℟\.</r> Deo|⟦c⟧<n>Lectio de Evangelio:)', x))))
    else: rows.append(ord_row('pretiosa_lectio_const'))
    rows.append(ord_row('pretiosa_finis', lambda t, l: cut(t, l).split('\n<n>Si non sequatur')[0]))
    return rows
KYRTRI9 = {'tri-3': ['Qui passúrus advenísti propter nos.', 'Qui expánsis in cruce mánibus traxísti ómnia ad te sæcula.', 'Qui prophétice prompsísti: Ero mors tua, o mors.'],
           'tri-2': ['Agno miti básia cui lupus dedit venenósa.', 'Vita in ligno móritur: inférnus et mors lugens spoliátur.', 'Te qui vincíri voluísti, nosque a mortis vínculis eripuísti.'],
           'tri-1': ['Qui passúrus advenísti propter nos.', 'Qui expánsis in cruce mánibus traxísti ómnia ad te sæcula.', 'Qui prophétice prompsísti: Ero mors tua o mors.']}
def kyrie_tri9(kk):
    """after the antiphon of Benedictus on the three days, as printed (vol. 1 pp. 441-442, 462-463, 476-477, pdf 527-528, 548-549, 562-563): 'duo Fratres stantes ante gradus Altaris dicant: Kyrie eléison. Et
    Choro respondente Kyrie eléison ... Deinde alii duo Fratres stantes in medio Chori dicant: Dómine miserére. Et Chorus respondeat: Christus Dóminus factus est obédiens usque ad mortem. ... Item Fratres
    ante gradus dicant alta voce: Mortem autem crucis.' The words that are said stand as text; who says them, for the choir"""
    g, c, m = ['⟦c⟧<n>%s</n>' % x for x in ('Duo Fratres ante gradus Altaris:', 'Chorus:', 'Alii duo Fratres in medio Chori:')]
    K, D = [g, 'Kyrie eléison.', c, 'Kyrie eléison.', g, 'Kyrie eléison.'], [m, 'Dómine miserére.', c, 'Christus Dóminus factus est obédiens usque ad mortem.']
    L_ = K + D + [x for i, v in enumerate(KYRTRI9[kk]) for x in (g, ('<r>℣.</r> ' if i else '') + v, c, 'Christe eléison.')] + D + K + D + ['⟦c⟧<n>Fratres ante gradus, alta voce:</n>', 'Mortem autem crucis.']
    return P9('<h>Post Benedictus</h>\n' + '\n'.join(L_))
def triduum9(d, kk, e):
    """Holy Thursday, Good Friday, Holy Saturday as the 1909 Breviary prints them: the printed directions stand as rubrics in their
    places, with the psalms of the psalter and the texts of the day"""
    M_ = e.get('mat') or {}; T3 = VT9['tri-3']
    H = {}
    # Matins
    # 'Pater noster. secreto' before the lessons: 'Dicto Pater noster. secreto, non pronuntietur Et ne nos.' (pp. 437, 453, 468)
    rows = notes9(R9(e, r'(?:Feria VI\. in Parasceve\. |Sabbato Sancto\. )?Ad Matutinum'))
    if kk == 'tri-3': rows += notes9(R9(e, r'¶ Non dicatur Glória Patri'))
    nps = [psnum9(x) for x in M_.get('psalms') or []]; na = M_.get('nants') or [[None] * 3] * 3; nv = M_.get('nvr') or [None] * 3
    for ni in range(3):
        head = ('In %s Nocturno' % ['I', 'II', 'III'][ni], '%s Nocturn' % ['First', 'Second', 'Third'][ni])
        rows += ps_rows9([[p_] for p_ in nps[3 * ni:3 * ni + 3]], na[ni], head, gp=False)
        rows.append(P9(vr9(nv[ni]) if nv[ni] else ph9('Versus')))
        rows += notes9(R9(e, r'Post ℣\. %s\.? (?:et III\. )?Nocturni' % ['I', 'II', 'III'][ni]) or (R9(T3, r'Post ℣\. II\. et III\. Nocturni') if ni else []))
        rows.append(P9(PN9L)); rows += mat_lessons9(d, M_, [3 * ni + 1, 3 * ni + 2, 3 * ni + 3], bless=False, tu_autem=False)
    rows += notes9(R9(T3, r'¶ Hoc triduo, finito ix'))
    H['Matutinum'] = pater9(rows, PNC9L)
    # Lauds
    La = e.get('laud') or {}
    lp = [psnum9(x) for x in La.get('psalms') or [] if psnum9(x) != 231]
    groups = [[lp[0]], [lp[1]], [lp[2], lp[3]], [lp[4]], lp[5:8]] if len(lp) == 8 else P['LAUDS_SUN_SEPT']
    rows = notes9(R9(e, r'Ad Laudes'))
    rows += psalm_rows(groups, La.get('ants') or [None] * 5, gp=False)
    rows += cant9(231, La.get('bened'), gp=False)
    rows += notes9(R9(e, r'Finita (?:Antiphona post Benedictus|post Benedictus)') + R9(e, r'Interim')) + [kyrie_tri9(kk)] + notes9(R9(e, r'Finito Versu'))
    # 'Non dicatur Qui tecum., neque Amen., neque Benedicámus Dómino., neque Fidélium.; sed dicto post Orationem Pater noster., facto signo surgant omnes' (pp. 442, 458, 473)
    rows.append(P9(PN9L)); rows.append(ps50_9()); rows.append(orblk9(La.get('oratio') or e.get('oratio'), dv=False, amen=False, end=PN9L))
    if kk == 'tri-3': rows += notes9(R9(e, r'¶ (?:Hac die non fiant|Usque ad Completorium|Antiphonæ vero Salve)'))
    H['Laudes'] = rows
    # Prime (with the Pretiosa) and the Little Hours
    for h in ('Prima', 'Tertia', 'Sexta', 'Nona'):
        X = e.get(HSEC9[h]) or {}
        rb = R9(e, r'Ad Primam') if h == 'Prima' else R9(e, r'Ad Tertiam')
        rows = notes9(rb)
        a = X.get('ant') or g9(e, 'prime', 'ant') or g9(e, 'terce', 'ant')
        rows += psalm_rows(P['PRIME_PS'] if h == 'Prima' else P['HOUR_PS'][h], None, single=a, gp=False)
        rows = pater9(rows, PNC9L if h == 'Prima' else PN9L)
        if any('Psalmum 50' in r for r in rb): rows.append(P9(PN9L)); rows.append(ps50_9())
        rows.append(orblk9(X.get('oratio') or g9(e, 'terce', 'oratio') or g9(e, 'prime', 'oratio') or La.get('oratio'), dv=False, amen=False, end=None if h == 'Prima' else PN9L))
        if h == 'Prima':
            rows += pret_tri9(e)
        if h == 'Nona': rows += notes9(R9(e, r'Hodie finita Nona'))
        H[h] = rows
    # Vespers
    V = e.get('v2') or {}
    rows = notes9(R9(e, r'Ad Vesperas'))
    if kk == 'tri-1':
        rows += notes9(R9(e, r'¶ Qui Vesperas privatim'))
        rows += psalm_rows([[116]], None, single=V.get('ant'))
        rows += cant9(232, V.get('magn'))
        rows.append(orblk9(V.get('postcommunio') or V.get('oratio')))
        # 'Benedicámus Dómino, allelúia, allelúia. ℟. Deo grátias, allelúia, allelúia. Non subjungatur Fidélium., neque Pater noster., neque Salve Regína.' (p. 479, pdf 565)
        c_ = COMMON[conclusio9(True)[0]]; k_ = c_.index('Deo grátias, allelúia, allelúia.') + len('Deo grátias, allelúia, allelúia.')
        rows.append(P9(c_[:k_])); rows = pater9(rows, PN9L)
    else:
        VV = V if V.get('psalms') else (T3.get('v2') or {})
        vp = [psnum9(x) for x in VV.get('psalms') or [] if psnum9(x) != 232]
        rows += psalm_rows([[p_] for p_ in vp], VV.get('ants') or [None] * 5, gp=False)
        rows += cant9(232, V.get('magn'), gp=False)
        rb = R9(e, r'Ad Vesperas')
        rows = pater9(rows, PN9L)
        if any('Psalmum 50' in r for r in rb): rows.append(P9(PN9L)); rows.append(ps50_9())
        if kk == 'tri-3': rows += notes9(R9(e, r'¶ Ubi Vesperæ extra Missam'))
        rows.append(orblk9(V.get('oratio') or La.get('oratio'), dv=False, amen=False, end=PN9L))
    H['Vespera'] = rows
    # Compline
    C = e.get('compl') or {}
    rows = notes9(R9(e, r'Ad Completorium'))
    if kk == 'tri-1':
        rows += [lib_row('compl_incipit'), lib_row('compl_lectio'), lib_row('compl_conf'), lib_row('compl_deus', lambda t, l: t)]
        # 'Dicantur tres Psalmi terminando quemlibet cum Glória Patri. ... deinde immediate Canticum Nunc dimíttis. cum Glória Patri. Aña. Allelúia, allelúia, allelúia, allelúia. ... Detur
        # Benedictio, et dicatur Aña Salve Regína., superaddendo Allelúia. in fine, sicut et post Versiculum Dignáre.; ac more solito terminetur Completorium.' (p. 479, pdf 565)
        rows += psalm_rows([[4], ['30a'], [133]], None)
        rows += cant9(233, C.get('ant'), ant_after_only=True)
        rows += [orblk9(C.get('oratio')), lib_row('compl_concl'), ord_row('compl_salve', tp=True)]
    else:
        rows += psalm_rows(P['COMPL']['ps'], None, gp=False)
        rows += cant9(233, C.get('ant'), gp=False, ant_after_only=True)
        rows = pater9(rows, PN9L)      # 'Pater noster. et Credo in Deum. secreto. Benedictio non datur, omittitur Aña Salve Regína.' (pp. 446, 465)
        if any('Psalmum 50' in r for r in R9(e, r'Ad Completorium')): rows.append(P9(PN9L)); rows.append(ps50_9())
        rows.append(orblk9(C.get('oratio') or La.get('oratio'), dv=False, amen=False, end=PNC9L))
    H['Completorium'] = rows
    return H
def easter9(d, kk, e):
    """Easter day and its week (one Nocturn, no hymns, ℟. Hæc dies at the Hours)"""
    M_ = e.get('mat') or {}; T0 = VT9['tri0']; n = int(kk[3:]); s = 'pasch'
    H = {}
    rows = [antemat9(), lib_row('mat_incipit')]
    rows.append(lat9(invit_row(M_.get('invit'), 9)) if M_.get('invit') else P9('<h>Invitatorium</h>\n' + ph9('Invitatorium')))
    nps = [psnum9(x) for x in M_.get('psalms') or []] or [None, None, None]
    na = M_.get('nants')
    head = ('In Nocturno', 'Nocturn')
    if isinstance(na, list) and len(na) == 3: rows += ps_rows9([[p_] for p_ in nps], na, head)
    elif isinstance(na, list) and len(na) == 1: rows += ps_rows9([[p_] for p_ in nps], None, head, single=na[0])
    else: rows += ps_rows9([[p_] for p_ in nps], [None, False, False], head)
    nv = M_.get('nvr') or {5: g9(VT9.get('tri2'), 'mat', 'nvr'), 6: g9(VT9.get('tri3'), 'mat', 'nvr')}.get(n)
    rows.append(P9(vr9(nv[0]) if nv else ph9('Versus')))
    rows += mat_lessons9(d, M_, [1, 2, 3], bset=2)
    rows.append(tedeum9())
    H['Matutinum'] = rows
    La = e.get('laud') or {}
    H['Laudes'] = lauds9(d, s, e, kk, nocap=True, alle=True)
    oratio_l = La.get('oratio') or e.get('oratio')
    a5 = g9(T0, 'laud', 'ants')
    for h in ('Prima', 'Tertia', 'Sexta', 'Nona'):
        X = e.get(HSEC9[h]) or {}
        rows = [ord_row('incipit_prime' if h == 'Prima' else 'incipit')]      # 'Ad Primam. Dicto Pater noster., Credo. et ℣. Deus in adjutórium.' (vol. 1 pp. 483, 489, pdf 569, 575)
        a = X.get('ant') or (a5[{'Prima': 0, 'Tertia': 1, 'Sexta': 2, 'Nona': 4}[h]] if n == 0 else La.get('ant'))
        groups = P['PRIME_PS'] if h == 'Prima' else P['HOUR_PS'][h]
        rows += psalm_rows(groups, None, single=a) if a else psalm_rows(groups, [None] + [False] * (len(groups) - 1))
        if n == 6: rows += notes9(R9(e, r'Ad Horas'))
        else:
            hd = X.get('resp_haec') or g9(T0, HSEC9[h], 'resp_haec') or g9(T0, 'terce', 'resp_haec')
            rows.append(P9('<r>℟.</r> %s' % hd if hd else ph9('Responsorium')))
        if h == 'Prima':
            rest = little(d, s, 0, 'Prima'); i = next((k for k, r in enumerate(rest) if 'Capitulum Responsorium' in COMMON[r[0]]), None)
            tail = rest[i + 1:] if i is not None else []
            po = X.get('oratio') or (g9(VT9['tri1'], 'prime', 'oratio') if n == 2 else None) or (g9(T0, 'prime', 'oratio') if n == 0 else None)
            if po:      # 'Dóminus vobíscum. Benedicámus Dómino.' after the prayer (vol. 1 pp. 483, 489, pdf 569, 575)
                q_ = ordt9('prime_oratio_pacem').split('\n'); end_ = P9('\n'.join(q_[next(i for i, x in enumerate(q_) if x == '<r>℟.</r> Amen.') + 1:]).strip('\n'))
                tail = [y for r in tail for y in ([orblk9(po), end_] if COMMON[r[0]].startswith('<h>Oratio') else [r])]
            rows += tail
        else:
            rows.append(orblk9(oratio_l)); rows.append(conclusio9(False))
        H[h] = rows
    # Vespers (Saturday: I Vespers of Low Sunday)
    if n == 6:
        H['Vespera'] = vesp1_9(d, 'pasch0-0', VT9['pasch0-0'], s)
        H['Vespera'] = [r for r in H['Vespera'] if 'Memoria de Cruce' not in COMMON[r[0]]]
        H['Vespera'] = H['Vespera'][:-1] + [comm9(c) for c in comm_for9(VT9['pasch0-0'], 'v1', d)] + H['Vespera'][-1:]
        H['Completorium'] = compline(d, 'pasch', 6)
        return H
    V = e.get('v2') or {}
    rows = [lib_row('incipit')]
    vp = [psnum9(x) for x in g9(T0, 'v2', 'psalms') or []]
    rows += psalm_rows([[p_] for p_ in vp], None, single=V.get('ant'))
    rows.append(P9('<r>℟.</r> %s' % V['resp_haec'] if V.get('resp_haec') else ph9('Responsorium')))
    rows += cant9(232, V.get('magn'))
    rows.append(orblk9(V.get('oratio') or oratio_l))
    if V.get('resp_after'):
        rows.append(P9('<h>Responsorium</h>\n' + resp9L(V['resp_after']) + ('\n\n' + VR(V['vr_after'], 'la') if V.get('vr_after') else '') +
                       ('\n<c>O</c>rémus.\n' + cf9(V['oratio_after']) + '\n<r>℟.</r> Amen.' if V.get('oratio_after') else '')))
        for c in g9(T0, 'v2', 'commem') or []: rows.append(comm9(c))
    elif V.get('commem'):
        for c in V['commem']: rows.append(comm9(c))
    rows.append(conclusio9(True))
    H['Vespera'] = rows
    C = e.get('compl') or {}
    cps = [psnum9(x) for x in C.get('psalms') or [] if psnum9(x) != 233] or [4, '30a', 133]
    H['Completorium'] = compl9(d, s, (d.weekday() + 1) % 7, {'ant': C.get('ant'), 'nunc_ant': C.get('nunc_ant')}, ps=[[p_] for p_ in cps],
                               haec=C.get('resp_haec'), hymn_none=True, oratio=C.get('oratio'))
    return H

# ---- ordinary days of the Proper of Time: the pieces of the files over the psalter ----
HIST_BLOCK9 = {'aug': 'hist-sap', 'sept1': 'hist-job', 'sept2': 'hist-job', 'sept3': 'hist-tob', 'sept4': 'hist-judith', 'sept5': 'hist-esth', 'oct': 'hist-mach',
               'nov1': 'hist-ezech', 'nov2': 'hist-ezech', 'nov3': 'hist-dan', 'nov4': 'hist-proph', 'nov5': 'hist-proph'}
RESP_OF9 = {'hist-judith': 'hist-tob', 'hist-esth': 'hist-tob', 'hist-dan': 'hist-ezech', 'hist-proph': 'hist-ezech'}
FIRST9 = {('aug', 1), ('sept', 1), ('sept', 3), ('oct', 1), ('nov', 1)}
def first_sun9(y, m):
    """Rubricae generales § IV (v2 pdf 41): the Sunday on the Kalends or nearest to them is the first Sunday of the month"""
    k = datetime.date(y, m, 1); wd = k.isoweekday()
    return k if wd == 7 else (k - datetime.timedelta(days=wd) if wd <= 3 else k + datetime.timedelta(days=7 - wd))
def month_sun9(d):
    for m, nm in ((11, 'nov'), (10, 'oct'), (9, 'sept'), (8, 'aug')):
        f = first_sun9(d.year, m)
        if d >= f:
            n = 1 + (d - f).days // 7
            # 'Si mensis Novembris quinque Dominicas habuerit, omnes Lectiones ut signatæ sunt legantur. Si vero quatuor tantum Dominicas habuerit, Lectiones sequentis Dominicæ et Hebdomadæ de Ezechiele
            # dimittantur, et quæ pro tertia Dominica et Hebdomada notatæ sunt, in Dominica et Hebdomada secunda; et quæ pro quarta, in tertia; et quæ pro quinta, in quarta recitentur' (vol. 2 p. 311, pdf 393)
            if nm == 'nov' and n >= 2 and (adv1(d.year) - f).days // 7 == 4: n += 1
            return nm, n
    return None
def histkey9(d):
    s, wk, n, prop = season(d)
    if s != 'pt' or not n: return None
    ms = month_sun9(d)
    if ms is None: return 'reg'
    blk = HIST_BLOCK9.get(ms[0] if ms[0] in ('aug', 'oct') else '%s%d' % ms); return RESP_OF9.get(blk, blk)
def firsthist9(d):
    """is d the first Sunday on which this Historia is read? 'In sequentibus omnibus aliis Dominicis, quando de Dominica agitur, postquam Historia dominicalis fuerit semel lecta, loco ix. Responsorii
    dicatur sequens ℟. Honor, virtus' (vol. 2 p. 212, pdf 294); 'Hoc ℟. ix. Ornavérunt. semel lecto, loco illius in sequentibus Dominicis dicatur' (p. 288, pdf 370): not the first by number, but
    the first whose Office is of the Sunday"""
    k = histkey9(d); x = d - datetime.timedelta(days=7)
    while histkey9(x) == k and k:
        if not feast_day(x): return False
        x -= datetime.timedelta(days=7)
    return True
def hist9(d):
    """for a Sunday after the octave of Trinity or of the Epiphany: (I-Nocturn sub-entry or None, entry with the Historia's nine
    responsories, key of its ℟. ix alternative, first Sunday of the Historia?)"""
    s, wk, n, prop = season(d)
    if d.weekday() != 6: return None
    if s == 'pe' and n: return None, g9(VT9.get('pe1-0'), 'mat'), g9(VT9.get('pe1-0'), 'mat', 'resp9_alt', 'resp'), n == 1
    if s != 'pt' or not n: return None
    ms = month_sun9(d)
    if ms is None:
        return g9(VT9.get('hist-reg'), 'sundays', 'pt%d-0' % n), g9(VT9.get('pt1-0'), 'mat'), g9(VT9.get('pt1-0'), 'mat', 'resp_ix_alt'), firsthist9(d)
    nm, N = ms; blk = HIST_BLOCK9.get(nm if nm in ('aug', 'oct') else '%s%d' % (nm, N))
    if not blk or blk not in VT9: return None
    rb = VT9.get(RESP_OF9.get(blk, blk), {})
    return g9(VT9[blk], 'sundays', '%s%d-0' % (nm, N)), rb, rb.get('resp_ix_alt'), firsthist9(d)
OV9_SEASONS = ('adv', 'pe', 'sept', 'cin', 'quad', 'pass', 'pasch', 'pt')
def comms_ord9(lst, s, w):
    """Memoriae printed in full in the files (Holy Week: of Our Lady, of St Dominic) on a day built over the psalter; the Memoria of
    Our Lady that the psalter adds on Sundays is not doubled"""
    out = []
    for c in lst or []:
        if not (isinstance(c.get('ant'), str) and len(c['ant']) > 40 and isinstance(c.get('oratio'), str) and len(c['oratio']) > 40): continue
        if re.search(r'Maria|Maríæ', c.get('title') or '') and (w == 0 and s in ('pe', 'pt', 'sept', 'quad', 'pass', 'pasch') or s == 'pasch'): continue      # Palm Sunday prints it out (vol. 1 pp. 418, pdf 504): once
        out.append(comm9(c))
    return out
def pasch_sun_mat9(d, X9):
    """a Sunday after Easter: one Nocturn, Psalms 1, 2, 3 (pasch1-0: 'Prædictum Invitatorium, Hymnus, Psalmi, Antiphona super Psalmos et V.
    dicantur in Dominicis usque ad Ascensionem'; Low Sunday: 'ut in die Paschæ')"""
    M_ = X9.get('mat') or {}; kk = key9(d); src = VT9.get('tri0' if kk == 'pasch0-0' else 'pasch1-0', {}).get('mat') or {}
    na = M_.get('nants') or src.get('nants'); nv = M_.get('nvr') or src.get('nvr')
    head = ('In Nocturno', 'Nocturn'); ps = [[1], [2], [3]]
    rows = psalm_rows(ps, na, head) if isinstance(na, list) and len(na) == 3 else psalm_rows(ps, None, head, single=na[0]) if isinstance(na, list) and na else psalm_rows(ps, [None, False, False], head)
    rows.append(P9(vr9(nv[0]) if nv else ph9('Versus')))
    rows += mat_lessons9(d, M_, [1, 2, 3], bset=2)
    rows.append(tedeum9())
    return rows
def feastwins9(d):
    """a feast of the calendar takes the day (its Office, or the psalter 'intérim' under its name): the Tempore's pieces stay off"""
    s = season(d)[0]; w = (d.weekday() + 1) % 7
    return any(RV.get(c['rank'] or '', 0) >= 1 and celeb9(d, c, RV.get(c['rank'] or '', 0)) for c in ECAL.get(d, []) if not c.get('_vot'))
FORCE9 = [False]      # the feria under a feast is wanted (its Scripture, for the feast's first Nocturn: fmat9)
def ov9(d, force=False):
    """the day's pieces from the files for the hours built over the psalter, with what the printed rubrics extend to other days
    (force: also on a day a feast takes, for the Sunday's Memoria)"""
    kk = key9(d); s, wk, n, prop = season(d); w = (d.weekday() + 1) % 7
    force = force or FORCE9[0]
    if (feastwins9(d) and not force) or (kk or '').startswith('nat-') and not (FORCE9[0] and s == 'pe'): return {}
    e = json.loads(json.dumps(resum9(d) or VT9.get(kk) or {}))
    base = {}
    if w == 0 and s in ('pe', 'pt') and n:
        P1 = VT9.get('pe1-0', {})
        base = {'laud': {k: g9(P1, 'laud', k) for k in ('ant', 'cap', 'hymn', 'vr')}, 'v2': {k: g9(P1, 'v2', k) for k in ('cap', 'hymn', 'vr')},
                'mat': {'invit': g9(VT9.get('pe1-0' if s == 'pe' else 'pt1-0'), 'mat', 'invit'), 'hymn': g9(P1, 'mat', 'hymn')}, 'al': g9(P1, 'mat', 'al')}
    if w and s in ('pe', 'sept'): base = {'laud': {'cap': g9(VT9.get('pe1-1'), 'laud', 'cap'), 'vr': g9(VT9.get('pe1-1'), 'laud', 'vr')}}
    if w and s == 'cin' and w >= 4: base = {'laud': {'vr': g9(VT9.get('pe1-1'), 'laud', 'vr')}}
    if w and s == 'quad':
        Q = VT9.get('quad1-1', {}); base = {'laud': {k: g9(Q, 'laud', k) for k in ('cap', 'hymn', 'vr')}, 'v2': {k: g9(Q, 'v2', k) for k in ('cap', 'hymn', 'vr')}}
    if w == 0 and s == 'quad' and n > 1:
        Q = VT9.get('quad1-0', {}); base = {h: {'cap': g9(Q, h, 'cap')} for h in ('terce', 'sext', 'none')}
        for h in ('laud', 'v2'): base[h] = {k: g9(Q, h, k) for k in ('cap', 'hymn', 'vr')}
    if s == 'pasch' and w and 'pasch%d' % n in PH9:
        base = _merge9(base, {'laud': {'bened': PH9['pasch%d' % n].get('bened')}, 'v2': {'magn': PH9['pasch%d' % n].get('magn')}})
    if s == 'pt' and w and w != 6:
        sun = d - datetime.timedelta(days=w); h_ = hist9(sun)
        base = _merge9(base, {'laud': {'bened': g9(VT9.get('hist-reg'), 'weekday_ant', 'bened')}, 'v2': {'magn': g9(h_[0], 'magn_sat') if h_ and h_[0] else None}})
    if s == 'pe' and w and w != 6: base = _merge9(base, {'laud': {'bened': g9(VT9.get('pe1-1'), 'laud', 'bened')}})
    if s == 'adv' and w: base = adv_base9(d, kk, n, w)
    h_ = hist9(d)
    if h_:
        sub, rs, alt, first = h_; M_ = dict(e.get('mat') or {})
        L_ = dict((sub or {}).get('lessons') or {}); L_.update(M_.get('lessons') or {}); M_['lessons'] = L_
        LH = dict((sub or {}).get('lesson_heads') or {}); LH.update(M_.get('lesson_heads') or {}); M_['lesson_heads'] = LH
        R_ = dict((rs or {}).get('resp') or {})
        if not first and alt: R_['9'] = alt
        R_.update(M_.get('resp') or {})
        M_['resp'] = R_
        e['mat'] = M_
    def clean(x):
        if isinstance(x, dict): return {k: clean(v) for k, v in x.items() if v is not None}
        return x
    return _merge9(clean(base), e)
ADV_EMBER9 = ('adv3-3', 'adv3-5', 'adv3-6')
def adv_base9(d, kk, n, w):
    """an Advent weekday: what its Sunday prints for the week (adv1-0: 'Hujus diei Capitula, Hymni, VV. et RR. Horarum dicantur suis
    locis, quando agitur de Adventu'; adv1-1: the invitatory Regem ventúrum 'quotidie per Adventum in profestis diebus ... præterquam in
    jejuniis Quatuor Temporum', 'Responsoria Historiæ Dominicalis dicantur etiam profestis diebus per Adventum secundum ordinem
    Nocturnorum, præterquam in jejuniis Quatuor Temporum', 'Oratio Dominicæ dicatur ad Laudes, Tertiam, Sextam, Nonam et Vesperas')"""
    S0 = VT9.get('adv%d-0' % n, {})
    base = {'laud': {k: g9(S0, 'laud', k) for k in ('cap', 'hymn', 'vr')}, 'v2': {k: g9(S0, 'v2', k) for k in ('cap', 'hymn', 'vr')}, 'oratio': S0.get('oratio')}
    if kk in ADV_EMBER9:
        base['mat'] = {'hymn': g9(S0, 'mat', 'hymn')}; return base
    noc = {1: 0, 4: 0, 2: 1, 5: 1, 3: 2, 6: 2}[w]; R = g9(S0, 'mat', 'resp') or {}
    rr = {str(i + 1): R.get(str(3 * noc + i + 1)) for i in range(3)}
    rv = g9(S0, 'mat', 'resp1_verses')
    if noc == 0 and rr.get('1') and isinstance(rv, list) and len(rv) >= 3:
        # adv1-0: 'Quando hoc R. dicendum erit infra Hebdomadam, dicatur tantum cum tertio V. Excita Domine. et resumptione Qui regnaturus es in populo Israel., sine Gloria Patri.'
        rr['1'] = [rr['1'][0], rr['1'][1], [rv[2][0]], [rv[2][1], None]]
    base['mat'] = {'invit': g9(VT9.get('adv1-1'), 'mat', 'invit'), 'hymn': g9(S0, 'mat', 'hymn'), 'resp': {k: v for k, v in rr.items() if v}}
    return base
def sat_v1_9(d):
    """pieces of tomorrow's I Vespers (Saturday evening): the Sunday's v1, the Historia's ℟. and Magnificat antiphon"""
    dn = d + datetime.timedelta(days=1); s, wk, n, prop = season(dn)
    V = dict(g9(VT9.get(key9(dn)), 'v1') or {})
    if s == 'adv':      # the Saturday prints the Sunday's I Vespers (℟., Magnificat, prayer) under its own v2; the chapter, hymn and ℣. as on pre-adv
        V = dict(g9(VT9.get('pre-adv' if n == 1 else key9(d)), 'v1' if n == 1 else 'v2') or {})
        for k in ('cap', 'hymn', 'vr'):
            if not V.get(k): V[k] = g9(VT9.get('pre-adv'), 'v1', k)
        V['oratio'] = V.get('oratio') or g9(VT9.get(key9(dn)), 'oratio')
        if isinstance(V.get('magn'), str) and V['magn'].startswith('O. pro die'): V['magn'] = g9(VT9.get('adv-oant'), 'ants', str(d.day)) if d.month == 12 and d.day >= 17 else None
        V['_oratio'] = V['oratio']
        return V
    if s in ('pe', 'pt', 'sept') and n is not None:
        P1 = VT9.get('pe1-0', {})
        for k in ('cap', 'hymn', 'vr'):
            if not V.get(k) and s != 'sept': V[k] = g9(P1, 'v1', k)
    h_ = hist9(dn)
    if h_:
        sub, rs, alt, first = h_
        if not V.get('magn') and sub and sub.get('magn_sat'): V['magn'] = sub['magn_sat']
        if first and not V.get('resp'):
            r = (rs or {}).get('sat_vesp_resp') if isinstance(rs, dict) else None
            if r: V['resp'] = list(r[:2]) + [r[2][0] if isinstance(r[2], list) else r[2]] + (list(r[3]) if isinstance(r[3], list) else [None, None])
        if not first: V.pop('resp', None)
    V['_oratio'] = V.get('oratio') or g9(VT9.get(key9(dn)), 'oratio')
    return V
def capmix9(cap, sec, hymn_ok=True):
    """chapter-hymn-versicle block of the psalter (cap = (ref, txt, hymn, V, R)) with the pieces of the files (sec) in their place"""
    c9 = res9(sec.get('cap'), 'cap') if sec.get('cap') is not None else None
    hy = hy9t(sec.get('hymn')) if sec.get('hymn') else None
    v9 = res9(sec.get('vr'), 'vr') if sec.get('vr') is not None else None
    if not (c9 or hy or v9 or sec.get('resp')): return None
    if cap and not sec.get('resp') and (not c9 or nb(c9[1]) == nb(cap[1])) and (not v9 or nb(v9[0] + v9[1]) == nb(cap[3] + cap[4])) \
            and (not sec.get('hymn') or nb(re.split(r'\s*\(|\.,|,? pag\.', re.sub(r'^Hymnus\s+', '', sec['hymn']))[0])[:14] == nb(cap[2])[:14]):
        return None      # the psalter's block already says the same: kept, with its English
    if cap:
        c9 = c9 or (cap[0], cap[1]); hy = hy or hymn(cap[2])[0]; v9 = v9 or (cap[3], cap[4])
    return capblk9(c9, hy, v9, resp=sec.get('resp') if isinstance(sec.get('resp'), list) and len(sec['resp']) >= 3 else None)
def lessons_mix9(d, M9, ls, ns, noc, sunday):
    """lessons ns: the text and responsory read by eye where the files have them, else the existing reading (machine, gated)"""
    rows = [put('<n>Pater noster secreto.</n>', '<n>Our Father silently.</n>')]
    byn = {x.get('n'): x for x in ls}
    L9 = M9.get('lessons') or {}; R9_ = M9.get('resp') or {}
    for i, n in enumerate(ns):
        x = byn.get(n)
        if str(n) not in L9 and str(n) not in R9_:
            if x: rows += lessons_rows(d, [x], noc, sunday)[1:]
            else: rows.append(lesson9r(n, None, bless=(BEN[noc] if sunday else BEN[0])[i % 3], resp=None, has_resp=sunday or n <= 3))
            continue
        txt = L9.get(str(n)); hd = head9((M9.get('lesson_heads') or {}).get(str(n))); gos = M9.get('gospel%d' % n) or M9.get('gospel_%d' % n); hom = M9.get('homily%d' % n) or M9.get('homily_head_%d' % n)
        if not txt and x:     # the existing (machine) lesson, as lessons_rows would show it
            t = cut_lesson(x['la']); head = [h for h in x.get('head', []) if not h.startswith('Cap')]
            if 'verified' in str(x.get('src', '')) or machine_ok([t, x.get('gospel') or '']) and all(head_ok(h) for h in head + [x.get('homily_head') or '']):
                txt = t; hd = hd or ' '.join(head) or None; gos = gos or x.get('gospel'); hom = hom or x.get('homily_head')
        r = R9_.get(str(n))
        r = feria_pick9(r, d) if isinstance(r, dict) else r
        if r is None and x and x.get('resp') and machine_ok([v for v in x['resp'].values() if isinstance(v, str)] + [v for v in x['resp'].get('v', []) if isinstance(v, str)]):
            r = resp_block(x['resp'], 'la', False)
        hm = bool(M9.get('gospel%d' % ns[0]) or M9.get('gospel_%d' % ns[0]) or M9.get('gospel7'))
        if (M9.get('benedictions') or {}).get(str(n)): b = M9['benedictions'][str(n)]
        elif sunday: b = BEN[noc][i % 3] if not (noc == 2 and not gos and not hm) else BEN[2][i % 3]
        elif gos or hm: b = BEN[2][i % 3]
        else:      # 'Quando autem dicuntur tantum tres Lectiones ... Tres namque primæ dicentur Feria ij. et Feria v., tres secundæ Feria iij. et Feria vj., ultimæ vero tres Feria iv. et Sabbato' (vol. 1 p. 295, pdf 381);
            # Tuesday and Wednesday of Holy Week print it: 'Benedictiones ij. Nocturni Deus Pater omnípotens. etc.', 'iij. Nocturni Ille nos benedícat. etc.' (pp. 421, 424, pdf 507, 510)
            bn_ = noct_of_feria((d.weekday() + 1) % 7); b = 'Ille nos benedícat, qui sine fine vivit et regnat.' if bn_ == 2 and i == 0 else BEN[bn_][i % 3]
        cl = 'haec' if (season(d)[0] == 'adv' and re.search(r'Isaí', (M9.get('lesson_heads') or {}).get(str(ns[0])) or '')) else None
        rows.append(lesson9r(n, txt, hd, gos, hom, b, r, has_resp=bool(r) or sunday or (not sunday and n <= 3), close=cl))
    if sunday and noc == 2 and season(d)[0] == 'adv':   # adv1-0: no Te Deum; the ninth responsory repeated (printed rubric)
        rows += notes9(R9(VT9.get('adv1-0', {}), r'¶ Non dicitur Te Deum'))
    return rows


TEDEUM = None
# ======================= saints' days from the Commons read by eye (fix/commune1909_eyepass.json, COMMONS_EYEPASS.md) =======================
# Joseph 9 Dec 2026: a feast is built from its Common as printed (read by eye) with the feast's own pieces (fix/*.json) over it. The
# Common's psalm numbers come from the eye files' notes (the psalms are printed in full there and not retyped). A piece the eye files
# do not hold, or hold in not_ok, stays 'in præparatione'. No English is generated: these blocks are Latin only.
_EJ9 = json.load(open(os.path.join(HERE, 'fix', 'commune1909_eyepass.json'), encoding='utf-8'))
try: _EJ9['commons'].update(json.load(open(os.path.join(HERE, 'fix', 's_proper.json'), encoding='utf-8')).get('_commons') or {})    # 'In Festis B. Mariæ Virginis', vol. 2 p. 1*-11*
except FileNotFoundError: pass
# the 1909 Breviary as labelled on Joseph's laptop (tools/b09/labels1909.py -> labels1909.json; Dec 2026). 'plain': feasts whose
# printed pages give nothing of their own but the prayer and the lessons read by eye, and send the rest to the Common (Rubr. gen.
# § X, vol. 1 p. xlj: 'vel si ibi non habentur, ex Communi Sanctorum assumi debent'); each checked against its page (title, name,
# prayer, no signpost of an antiphon, hymn, chapter, versicle or responsory of its own, the lessons read by eye). For these the old
# machine reading (propers1909.json), which had filed other feasts' antiphons under them, is no sign of pieces of their own.
LB9 = json.load(open(os.path.join(HERE, 'labels1909.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'labels1909.json')) else {}
PLAIN9 = LB9.get('plain') or {}
# the page prints no antiphons, hymns or chapters of its own (read on the images, 18 Dec 2026), though the labels found some there:
# everything but the prayer and the lessons from the Common (Rubr. gen. § X), in Paschaltide the Paschal Common
for _t, _pg in (('S. Athanásii Ep. Conf. et Eccl. Doct.', 'v1 pdf 1214-1215; v2 pdf 518-519'), ('S. Gregórii Nazianzéni Ep. Conf. et Eccl. Doct.', 'v1 pdf 1237; v2 pdf 535-536'),
                ('S. Scholásticæ Virg.', 'v1 pdf 982-983')):
    PLAIN9.setdefault(_t, {'pages': _pg, 'printed': ['Oratio', 'Lectiones']})
# labels1909.json 'commons': a Common not yet read by eye (the Dedication, vol. 1 p. 12*-26*), read by machine on both printings of
# it (vol. 1 and vol. 2) and kept piece by piece only where the two readings agree word for word (or one of them is confirmed by a line
# read by eye) and no word bears an accent never found so in the texts read by eye. Every Office that uses one of its pieces says so.
# Each of its texts carries an invisible mark (a private-use character at its end, one per piece) that put() takes off again: an Hour
# showing such a text gets a note naming the piece and the pages (mnote9), wherever the text lands (the feast, its eve, a Memoria).
MCOM9, MPIECE9 = {}, {}
MNAME9 = {'v1.ants': ('Antiphona ad j. Vesperas', 'antiphon at I Vespers'), 'v1.vr': ('℣. ad j. Vesperas', 'versicle at I Vespers'),
          'v1.magn': ('Ant. ad Magnificat in j. Vesperis', 'Magnificat antiphon at I Vespers'), 'mat.invit': ('Invitatorium', 'invitatory'),
          'mat.nants': ('Antiphonæ Nocturnorum', 'antiphons of the Nocturns'), 'mat.nvr': ('℣℣. Nocturnorum', 'versicles of the Nocturns'),
          'laud.ants': ('Antiphonæ ad Laudes', 'antiphons at Lauds'), 'laud.cap': ('Capitulum ad Laudes', 'chapter at Lauds'),
          'laud.vr': ('℣. ad Laudes', 'versicle at Lauds'), 'laud.bened': ('Ant. ad Benedictus', 'Benedictus antiphon'),
          'v2.ants': ('Antiphona ad ij. Vesperas', 'antiphon at II Vespers'), 'v2.magn': ('Ant. ad Magnificat in ij. Vesperis', 'Magnificat antiphon at II Vespers'),
          'al': ('℣. ante Laudes', 'versicle before Lauds')}
def _mark9(x, ch):
    if isinstance(x, str): return x + ch
    if isinstance(x, list): return [_mark9(y, ch) for y in x]
    return x
for _cn, _c in (LB9.get('commons') or {}).items():
    if _cn in (R2_9.get('_common') or {}):      # read on the page since (r2_rules.json, _common): no mark of a machine reading
        _EJ9['commons']['Machine reading: ' + _cn] = json.loads(json.dumps(R2_9['_common'][_cn])); MCOM9[_cn] = ('Machine reading: ' + _cn, _c.get('pages')); continue
    _c2 = json.loads(json.dumps({k: v for k, v in _c.items() if not k.startswith('_') and k != 'pages'}))
    for _sec, _d in list(_c2.items()):
        if not isinstance(_d, dict): continue
        for _k, _v in list(_d.items()):
            if _sec == 'v2' and _k == 'cap': continue        # 'Capitulum, Hymnus et ℣. ut in j. Vesperis.' (a printed reference)
            if isinstance(_v, dict):                         # responsories, lessons: one mark each
                for _n in list(_v):
                    _r = {'1': 'j', '2': 'ij', '3': 'iij', '4': 'iv', '5': 'v', '6': 'vj', '7': 'vij', '8': 'viij', '9': 'ix'}.get(_n, _n)
                    _ch = chr(0xE000 + len(MPIECE9)); MPIECE9[_ch] = (_cn, ('Responsorium %s' % _r, 'responsory %s' % _r.replace('j', 'i')) if _k == 'resp' else ('Lectio %s' % _r, 'lesson %s' % _r.replace('j', 'i'))); _v[_n] = _mark9(_v[_n], _ch)
            elif _v is not None:
                _ch = chr(0xE000 + len(MPIECE9)); MPIECE9[_ch] = (_cn, MNAME9.get('%s.%s' % (_sec, _k), ('%s.%s' % (_sec, _k),) * 2)); _d[_k] = _mark9(_v, _ch)
    if _c2.get('al'): _ch = chr(0xE000 + len(MPIECE9)); MPIECE9[_ch] = (_cn, MNAME9['al']); _c2['al'] = _mark9(_c2['al'], _ch)
    _EJ9['commons']['Machine reading: ' + _cn] = _c2
    MCOM9[_cn] = ('Machine reading: ' + _cn, _c.get('pages'))
# labels1909.json 'lessons': lessons a feast prints that the eye files do not hold. Every lesson the page prints is the feast's own
# (the Common's never stands in its place); the machine reading goes in, marked, where its words pass machine_ok (feast9).
LBL9 = {}
_RN9 = {'1': 'j', '2': 'ij', '3': 'iij', '4': 'iv', '5': 'v', '6': 'vj', '7': 'vij', '8': 'viij', '9': 'ix'}
for _t, _e in (LB9.get('lessons') or {}).items():
    MCOM9.setdefault(_t, (None, _e.get('pages'))); _chs = {}
    for _n in (_e.get('lessons') or {}):
        _ch = chr(0xE000 + len(MPIECE9)); MPIECE9[_ch] = (_t, ('Lectio %s' % _RN9[_n], 'lesson %s' % _RN9[_n].replace('j', 'i'))); _chs[_n] = _ch
    LBL9[_t] = dict(_e, _ch=_chs)
MROWS9 = {}      # block id -> the machine pieces in it
MRX9 = re.compile('[\ue000-\ue0ff]')
HYMC9 = dict(_EJ9.get('hymns') or {})      # the Commons' hymns, apart from HYM9 (three incipits are also hymns of the Proper of Time)
CN_EYE9 = {'apost': 'Commune unius vel plurium Apostolorum', 'evang': 'Commune unius Evangelistæ', 'mart_pont': 'Commune unius Martyris Pontificis',
           'mart': 'Commune unius Martyris non Pontificis', 'mm': 'Commune plurimorum Martyrum', 'conf_pont': 'Commune unius Confessoris Pontificis',
           'doct': 'Commune unius Doctoris', 'conf': 'Commune unius Confessoris non Pontificis', 'abb': 'Commune unius Abbatis',
           'virg_mart': 'Commune unius Virginis Martyris', 'virg': 'Commune unius Virginis non Martyris', 'mart_fem': 'Commune unius Sanctæ Martyris tantum',
           'nec': 'Commune unius nec Virginis nec Martyris', 'bvm': 'Commune in Festis B. Mariæ Virginis'}
for _cn, (_t, _) in MCOM9.items(): CN_EYE9.setdefault(_cn, _t)
TP_EYE9 = {'apost': 'Commune unius seu plurium Apostolorum Tempore Paschali', 'evang': 'Commune unius Evangelistæ Tempore Paschali',
           'mart_pont': 'Commune unius Martyris Tempore Paschali', 'mart': 'Commune unius Martyris Tempore Paschali', 'mm': 'Commune plurimorum Martyrum Tempore Paschali',
           'conf_pont': 'Commune unius Confessoris Tempore Paschali', 'doct': 'Commune unius Confessoris Tempore Paschali', 'conf': 'Commune unius Confessoris Tempore Paschali',
           'abb': 'Commune unius Confessoris Tempore Paschali', 'virg_mart': 'Commune unius Virginis Tempore Paschali', 'virg': 'Commune unius Virginis Tempore Paschali',
           'mart_fem': 'Commune unius Sanctæ Martyris tantum Tempore Paschali', 'nec': 'Commune unius nec Virginis nec Martyris Tempore Paschali'}
# 'Omnia ut in Communi …, præter hic posita' (the rubric at the head of each of these Commons)
EYE_BASE9 = {'Commune unius Martyris non Pontificis': 'Commune unius Martyris Pontificis', 'Commune unius Doctoris': 'Commune unius Confessoris Pontificis',
             'Commune unius Confessoris non Pontificis': 'Commune unius Confessoris Pontificis', 'Commune unius Abbatis': 'Commune unius Confessoris Pontificis',
             'Commune unius Virginis non Martyris': 'Commune unius Virginis Martyris',
             'Commune unius Evangelistæ Tempore Paschali': 'Commune unius seu plurium Apostolorum Tempore Paschali',
             'Commune unius Evangelistæ': 'Commune unius vel plurium Apostolorum'}     # 'in tribus Nocturnis … ut in Communi Apostolorum, pag. 27*'
# psalm numbers as the eye files' notes give them (printed in full, not retyped); bvm and ded have no eye Common: the old Commons' numbers
EYEPS9 = {'apost': ([[18, 33, 44], [46, 60, 63], [74, 96, 98]], [109, 112, 115, 125, 138]), 'mart_pont': ([[1, 2, 3], [4, 5, 8], [10, 14, 20]], [109, 111, 112, 115, 125]),
          'mm': ([[1, 2, 10], [14, 15, 23], [32, 33, 45]], [109, 112, 115, 125, 139]), 'conf_pont': ([[1, 2, 3], [4, 5, 8], [14, 20, 23]], [109, 111, 112, 115, 125]),
          'virg_mart': ([[8, 18, 23], [44, 45, 86], [95, 96, 97]], [109, 112, 121, 126, 147])}
EYEPS9['bvm'] = ([[8, 18, 23], [44, 45, 86], [95, 96, 97]], EYEPS9['virg_mart'][1])     # In Festis B. M. V. p. 2*-7* (printed in full); ij. Vesperæ 'Psalmus Dixit Dóminus. cum ceteris de Communi unius Virginis, pag. 96*' (p. 11*)
for _a, _b in (('evang', 'apost'), ('mart', 'mart_pont'), ('doct', 'conf_pont'), ('conf', 'conf_pont'), ('abb', 'conf_pont'), ('virg', 'virg_mart'), ('nec', 'virg_mart'), ('mart_fem', 'virg_mart')):
    EYEPS9[_a] = EYEPS9[_b]
# the pieces each Common's not_ok names (COMMONS_EYEPASS.md): they stay 'in præparatione'
# (the Magnificat antiphon of a Virgin's I Vespers, 'introívit cum eo ad núptias', vol. 1 p. 87*, pdf 1393, where the e of 'eo' is worn: the same words stand clear
# on p. 86*, pdf 1392, and in S. Agnes's Memoria, p. 863, pdf 949)
NOTOK_C9 = {}      # all settled on clearer prints of the same words (r09b, 22 Dec 2026, report section 9)
NOTOK_HY9 = set()
ALLE2_9 = '℟℟. de Communi Sanctorum ad Horas cum duplici Allelúia. dicantur in festis Totis Duplicibus et infra Octavas Solemnes extra Septuagesimam.'   # Commune Apostolorum, vol. 1 p. 33* (pdf 1339, seen)
def _nce9(t, c):
    c = json.loads(json.dumps(c)); M = c.get('mat')
    if not c.get('al'):      # 'Ante Laudes ℣. … ℟. …' given only as a rubric
        for r_ in c.get('rubrics') or []:
            m_ = re.match(r'Ante Laudes ℣\. (.+?) ℟\. (.+)$', r_)
            if m_: c['al'] = [m_.group(1).strip(), m_.group(2).strip()]
    if isinstance(M, dict):
        hs = M.get('lesson_heads')
        if isinstance(hs, str): M.pop('lesson_heads'); M['_proprl'] = True     # 'Lectiones propriæ.' (Evangelists): no lessons of the Common
        for k_ in ('nants', 'nvr', 'resp'):     # 'ut in Communi Apostolorum, pag. 27*…': taken from the base Common (EYE_BASE9)
            if isinstance(M.get(k_), str): M.pop(k_)
        if isinstance(hs, list):
            hs = [h for h in hs if not h.startswith('Lessons not printed')]
            st = 7 if len(hs) == 3 else 1      # the Abbot prints only the III Nocturn
            M['lesson_heads'] = {str(st + i): h for i, h in enumerate(hs)}
        if M.get('gospel7') and M.get('homily7'):     # here homily7 is the text of lesson vii; its heading is in the head after ' — '
            M['lessons'] = dict(M.get('lessons') or {}, **{'7': M['homily7']})
            a, _, b = ((M.get('lesson_heads') or {}).get('7') or '').partition(' — ')
            M.setdefault('lesson_heads', {})['7'] = a; M['homily7'] = b or None
    for p_ in NOTOK_C9.get(t, []):
        x = c
        for k in p_[:-1]: x = x.get(k) if isinstance(x, dict) else None
        if isinstance(x, dict): x.pop(p_[-1], None)
        elif isinstance(x, list) and isinstance(p_[-1], int) and p_[-1] < len(x): x[p_[-1]] = None
    return c
EYEC9 = {t: _nce9(t, c) for t, c in _EJ9['commons'].items()}
def _ce9(t):
    c = EYEC9.get(t)
    if c is None: return {}
    b = EYE_BASE9.get(t)
    if not b: return json.loads(json.dumps(c))
    out = _ce9(b)
    for k, v in c.items():
        if k == 'mat' and isinstance(v, dict) and (v.get('lessons') or v.get('lesson_heads') or v.get('_proprl')):
            m = dict(out.get('mat') or {})
            for x in ('lessons', 'lesson_heads', 'gospel7', 'homily7'): m.pop(x, None)
            out['mat'] = _merge9(m, v)
        elif k == 'oratio': out[k] = v or out.get(k)
        elif isinstance(v, dict): out[k] = _merge9(out.get(k) or {}, v)
        else: out[k] = v
    return out
def alla9(t):
    """'addito suis locis Allelúia' (Commons of Paschal time)"""
    if not isinstance(t, str) or not t or re.search(r'allelúia', t, re.I): return t
    return re.sub(r'[\s.:;,!?]*$', '', t) + ', allelúia.'
def _sec_note9(x): return isinstance(x, dict) and set(x) <= {'note', 'hymn'} and 'note' in x
def eye_common9(cn, tp):
    """the Common of cn as printed, with the Paschal-time Common over it in Paschal time"""
    if cn in MCOM9 and tp: return {'_cn': cn}      # the machine Common leaves off 'T. P. Allelúia.': not used in Paschal time
    E = _ce9(CN_EYE9.get(cn, '')); E['_cn'] = cn
    if not tp or cn not in TP_EYE9: return E
    T = _ce9(TP_EYE9[cn]); E['_tp'] = True; E['_normal_mat'] = E.get('mat') or {}
    for sec in ('v1', 'laud', 'terce', 'sext', 'none', 'v2'):
        x = T.get(sec)
        if x is None: continue
        if _sec_note9(x):       # 'Omnia ut in Communi … alterius Temporis, addito suis locis Allelúia'
            y = dict(E.get(sec) or {})
            for k in ('ant', 'magn', 'bened'):
                if isinstance(y.get(k), str): y[k] = alla9(y[k])
            if isinstance(y.get('ants'), list): y['ants'] = [alla9(a) for a in y['ants']]
            if isinstance(y.get('vr'), list): y['vr'] = [alla9(v) for v in y['vr']]
            if 'resp' in y:
                r_ = y.get('resp')
                if sec in ('terce', 'sext', 'none') and isinstance(r_, list) and len(r_) >= 5 and all(isinstance(x_, str) for x_ in r_[:5]):
                    # 'addito suis locis Allelúia' (the Paschal Commons of a Virgin, vol. 1 p. 125*): in the places the Paschal Commons
                    # print it (Apostles, Martyrs, Confessors, pp. 113*-124*: 'X, * Allelúia, allelúia. ℣. Y. * Allelúia. Glória. X.')
                    y['resp'] = [re.sub(r'[.:;,]*$', ',', (r_[0].rstrip(' ,') + ' ' + r_[1][:1].lower() + r_[1][1:]).strip(), count=1), 'Allelúia, allelúia.', r_[2], 'Allelúia.', r_[4]]
                else: y['resp'] = None        # the short responsory's Paschal form is not printed here
            if x.get('hymn'): y['hymn'] = x['hymn']
            E[sec] = y
        else: E[sec] = x
    if T.get('mat'): E['mat'] = dict(T['mat'])
    # 'Hymnus Vírginis Proles., de Communi unius Virginis alterius Temporis' (vol. 1 pdf 1431): the hymn of that Common as printed there,
    # i.e. for a Virgin not Martyr its own form '(non Martyris)'
    if cn == 'virg' and re.search(r'alterius Temporis', str((E.get('mat') or {}).get('hymn') or '')) and (E.get('_normal_mat') or {}).get('hymn'): E['mat']['hymn'] = E['_normal_mat']['hymn']
    if cn == 'virg_mart': E['mat'].pop('resp', None)     # 'Si de Virgine Martyre … tria Responsoria ex Communi unius Virginis Martyris alterius Temporis' (not printed here)
    if T.get('al'): E['al'] = T['al']      # the Paschal Common's own ℣. before Lauds
    elif isinstance(E.get('al'), list): E['al'] = [alla9(v) for v in E['al']]
    E['oratio'] = T.get('oratio') or E.get('oratio')
    E['rubrics'] = (T.get('rubrics') or []) + (E.get('rubrics') or [])
    return E
def _hst9(text): return '\n\n'.join(s.replace(' / ', '\n') for s in text) if isinstance(text, list) else text
def hyc9(spec, d=None, title=None):
    """a hymn of the Commons (or printed in the feast: a list of stanzas) for the page; None when not in the eye files"""
    if not spec: return None
    if isinstance(spec, list): return _hyfmt(_hst9(spec))
    s0 = spec.strip()
    if s0 in NOTOK_HY9: return None
    t = HYMC9.get(s0)
    if t is None:
        inc = re.split(r'\s*\(|\.,|\.\s|,? pag\.', re.sub(r'^Hymnus\s+', '', s0))[0].strip(' .,')
        if inc in NOTOK_HY9: return None
        q = nb(inc); paren = '(' in s0 and 'Tempore Paschali' in s0
        ks = [k for k in HYMC9 if ('Tempore Paschali' in k) == paren and nb(re.split(r'\s*\(', k)[0]).startswith(q[:18])]
        if len(ks) > 1: ks = [k for k in ks if '(' not in k] or ks
        if len(ks) == 1: t = HYMC9[ks[0]]
        else: return hy9t(spec)
    if t.startswith('In fine vero Hymni'):     # 'omissa Stropha Sit Christe Rex piíssime., dicantur, pro Tempore, Strophæ sequentes'
        base = HYMC9.get(re.sub(r'\s*\(Tempore Paschali\)$', '', s0))
        k = (d - easter(d.year)).days if d else 0
        parts = re.split(r'\n\s*¶ Tempore (Resurrectionis|Ascensionis):\s*\n', t)
        alt = dict(zip(parts[1::2], parts[2::2]))
        add = alt.get('Ascensionis' if 39 <= k <= 48 else 'Resurrectionis')
        if not base or not add: return None
        st = [x for x in _st9(base) if not x.startswith('Sit Christe')]
        return _hyfmt('\n\n'.join(st + _st9(add)))
    t = hyseason9(t, d, title)
    return _hyfmt(t) if t else None
DUAE9 = {'Ætérna Christi múnera (Tempore Paschali)': 'Exsúltet cælum láudibus (Tempore Paschali)',     # 'Duæ ultimæ Strophæ, pro Tempore ut in j. Vesperis, pag. 114*.'
         'Martyr Dei, qui únicum (Tempore Paschali)': 'Deus tuórum mílitum (Tempore Paschali)'}           # '… pag. 117*.'
def _tppair9(t, d):
    """the two stanzas '¶ Tempore Resurrectionis' / '¶ Tempore Ascensionis' of a Paschal printing, by the day"""
    k = (d - easter(d.year)).days if d else 0
    parts = re.split(r'\n\s*¶ Tempore (Resurrectionis|Ascensionis):\s*\n', t)
    return dict(zip(parts[1::2], parts[2::2])).get('Ascensionis' if 39 <= k <= 48 else 'Resurrectionis')
def hyseason9(t, d, title=None):
    """a Commons hymn as printed -> the hymn to be said: the Paschal stanzas for the day, 'Duæ ultimæ Strophæ … ut in j.
    Vesperis', and Iste Conféssor on a day that is not the Saint's natalis (the rubric printed under it)"""
    body = t.split('\n\n¶')[0]
    if '¶ Tempore Resurrectionis' in t:
        add = _tppair9(t, d)
        return body + '\n\n' + add if add else None
    m = re.search(r'\n\nDuæ ultimæ Strophæ[^\n]*$', body)
    if m:
        src = next((k for k, v in HYMC9.items() if v == t and k in DUAE9), None)
        add = _tppair9(HYMC9.get(DUAE9.get(src), ''), d) if src else None
        return body[:m.start()] + '\n\n' + add if add else None
    # 'Si in aliquo die celebretur Officium alicujus Confessoris, et non sit natalis ipsius, præfatus Hymnus ita inchoetur: Iste Conféssor Dómini
    # sacrátus / Sóbrius, castus fuit et quiétus, / Vita dum præsens vegetávit ejus / Córporis artus. / Ob sacrum cujus, etc., ut supra.' (vol. 1
    # p. 68*, pdf 1374; the same p. 122*, pdf 1428). Not his natalis: a feast kept on another day than its own ('translatum'), and an Ordination,
    # Translation, Conversion. (Feasts whose own day in the Calendar is not the day of death are not settled here.)
    if t.startswith('Iste Conféssor') and title and (title.endswith('(translatum)') or re.match(r'(?:Translátio|Convérsio|Ordinátio|Impréssio|Octava|Dies Octava|Commemorátio)', title)):
        st = _st9(body); i = next((j for j, x in enumerate(st) if x.startswith('Ob sacrum')), None)
        if i is not None: return '\n\n'.join(['Iste Conféssor Dómini sacrátus\nSóbrius, castus fuit et quiétus,\nVita dum præsens vegetávit ejus\nCórporis artus.'] + st[i:])
    return body
FE9 = {}
_OWNMAP9 = {('v1', 'ant'): ('v1', 'ants'), ('v1', 'magn'): ('v1', 'magn'), ('mat', 'invit'): ('mat', 'invit'), ('mat', 'nants'): ('mat', 'nants'),
            ('mat', 'nvr'): ('mat', 'nvr'), ('laud', 'ant'): ('laud', 'ants'), ('laud', 'bened'): ('laud', 'bened'), ('v2', 'ant'): ('v2', 'ants'), ('v2', 'magn'): ('v2', 'magn')}
def _common_prayer_ok9(d, title, co):
    """the Common's prayer stands for a feast with no prayer read by eye only where the machine reading of the day shows the same prayer"""
    md = d.strftime('%m-%d'); best, br = None, 0.0; tn = nb(title)
    for k, o in OFF.items():
        if not k.startswith('S:' + md + ':') or not o.get('oratio'): continue
        r_ = difflib.SequenceMatcher(None, tn[:40], nb(o.get('title', ''))[:40]).ratio()
        if r_ > br: best, br = o['oratio'], r_
    if not best or br < 0.45: return False
    a_ = nb(re.split(r'\bN\.', co)[0])[:60]; b_ = nb(best)[:len(a_)]
    return len(a_) >= 25 and difflib.SequenceMatcher(None, a_, b_).ratio() >= 0.85
def _own_resp9(title):
    """the responsory numbers the machine reading found printed in the feast itself"""
    if title in PLAIN9: return {str(n) for n in PLAIN9[title].get('own_resp') or []}
    P_ = PROP.get(title) or {}
    r_ = {str(x.get('n')) for x in P_.get('lessons', []) if x.get('resp')}
    r_ |= {m.group(1) for q_ in P_.get('q') or [] if isinstance(q_, str) for m in [re.match(r'resp (\d)', q_)] if m}
    return r_
def _own_lessons9(title):
    """the lesson numbers the machine reading found printed in the feast itself (not yet read by eye)"""
    if title in PLAIN9: return set(PLAIN9[title].get('own_lessons') or [])
    return {x.get('n') for x in (PROP.get(title) or {}).get('lessons', []) if isinstance(x.get('n'), int)}
def pasch_alle9(E):
    """'In omni Officio usque ad festum Trinitatis exclusive (præterquam in Officio quotidiano B. Mariæ V. et in Officio Defunctorum) addatur Allelúia. in fine
    Invitatoriorum, Antiphonarum, Responsoriorum et Versiculorum' (vol. 1 p. 508, pdf 594; § II); so the pages of the feasts print them (S. Agnes, pdf 1178-1181;
    S. Peter, pdf 1199-1203; S. Pius, pdf 1222-1225; S. Antoninus, pdf 1238-1242). The proper last strophes 'Tempore Resurrectionis' and 'Tempore
    Ascensionis' are put in by hyres9"""
    al = lambda x: alla9(x) if isinstance(x, str) and not isref9(x) and not re.search(r'ut in |de Communi', x) else x
    pair = lambda v: [al(x) for x in v] if isinstance(v, list) and len(v) == 2 and all(isinstance(x, str) for x in v) else v
    for s_ in ('v1', 'laud', 'v2'):
        S = E.get(s_)
        if not isinstance(S, dict): continue
        for k in ('magn', 'bened'):
            if S.get(k): S[k] = al(S[k])
        if isinstance(S.get('ants'), list): S['ants'] = [al(x) for x in S['ants']]
        if S.get('vr'): S['vr'] = pair(S['vr'])
        r = S.get('resp')
        if isinstance(r, list) and len(r) >= 3 and isinstance(r[1], str) and not re.search('allel', ' '.join(x for x in r if isinstance(x, str)), re.I): S['resp'] = [r[0], alla9(r[1])] + list(r[2:4]) + (['Allelúia.'] if len(r) > 4 else [])
    M = E.get('mat')
    if isinstance(M, dict) and isinstance(M.get('invit'), str): M['invit'] = al(M['invit'])
    if isinstance(E.get('al'), list): E['al'] = pair(E['al'])
    for h in ('terce', 'sext', 'none'):
        if isinstance(E.get(h), dict):
            if E[h].get('vr'): E[h]['vr'] = pair(E[h]['vr'])
            if E[h].get('ant'): E[h]['ant'] = al(E[h]['ant'])
def rb1_9(s):
    """a short responsory typed in one line ('A * B. A... V. C. B... Glória. A...'), as [A, B, C, repeat after the verse, repeat after Glória]"""
    m = re.match(r'^(.+?)\s*\*\s*(.+?)\s+(?:V|℣)\.\s+(.+)$', s or '')
    if not m: return None
    a, l, r = m.groups(); w = lambda x: nb(x.split()[0]) if x.split() else ''
    S = re.split(r'(?<=[.!?]) (?=[A-ZÆŒÁÉÍÓÚ])', l)
    if len(S) > 1 and w(S[-1]) == w(a): S = S[:-1]
    b = ' '.join(S); r, _, g = r.partition(' Glória. '); S = re.split(r'(?<=[.!?]) (?=[A-ZÆŒÁÉÍÓÚ])', r); c = ''
    if len(S) > 1 and w(S[-1]) == w(b): c = S[-1]; S = S[:-1]
    return [a, b, ' '.join(S), c, g]
def feast9(d, FX):
    """the feast's Office from the eye files: its Common, then its own pieces (flat keys of the fix files) over it"""
    title = re.sub(r'\s*\(translatum\)', '', FX['fe']['title']); key = (d, title)
    if key in FE9: return FE9[key]
    tp = tp_of(d); cn = FX['cn']; E = eye_common9(cn, tp)
    X = dict(PFIX.get(title) or {}); no = set(X.get('not_ok') or [])
    if tp and title in TPFORM9 and isinstance(PFIX.get(title + ' — Tempore Paschali'), dict):     # 'TEMPORE PASCHALI, in festo S. Gabrielis fiat Officium ut infra notatum est' (vol. 1 p. 1006)
        X = dict(PX9(title, d)); no = set(X.get('not_ok') or [])
    E['_full'] = FX['fe']['rank'] != 'Tres Lectiones' and (not tp or 'mat.nants' in X or 'mat.nants1' in X or any(str(n) in (X.get('lessons') or {}) for n in range(4, 10)))
    E['_pasch_full'] = bool(tp and E['_full']); E['_own_nants1'] = X.get('mat.nants1'); E['_feast_resp_own'] = bool(X.get('resp'))
    PF_ = (PASCH9.get('forms') or {}).get(title) if tp else None
    if PF_ and PF_.get('from'): PF_ = dict(PF_, invit=(PFIX.get(PF_['from']) or {}).get('mat.invit'))
    if PF_ and PF_.get('invit'): X['mat.invit'] = PF_['invit']
    if tp and E['_full']:      # a feast printing its own three Nocturns keeps them in Paschal time: the Common's Nocturns, with the Paschal invitatory and hymn
        T_ = E.get('mat') or {}; E['mat'] = dict(E.get('_normal_mat') or {}, invit=T_.get('invit'), hymn=T_.get('hymn'))
    M = dict(E.get('mat') or {}); E['mat'] = M
    for sec in ('v1', 'laud', 'v2'): E[sec] = dict(E.get(sec) or {})
    own = set()
    def setp(sec, k, v):
        if v is None or ('%s.%s' % (sec, k)) in no: return
        E[sec][k] = v; own.add('%s.%s' % (sec, k))
    for fk, v in X.items():
        m = re.fullmatch(r'(v1|v2|laud|mat)\.(ant|ants|magn|bened|cap|resp|vr|hymn|invit|nants|nvr|nants[123]|nvr[123]|oratio)', fk)
        if not m: continue
        sec, k = m.groups()
        if sec == 'mat' and k[-1] in '123':      # the antiphons (the versicle) of one Nocturn, each printed in the feast: S. Laurence, S. Hyacinth, S. Augustine and his octave day, S. Rose, SS. John and his companions (vol. 2 pdf 672-673, 759-762, 783-784, 812-813, 822-823, 832-835)
            base = list(M.get(k[:-1]) or [None, None, None]); base[int(k[-1]) - 1] = v; M[k[:-1]] = base; own.add('mat.' + k); continue
        if sec == 'mat': setp('mat', k, v); continue
        if k == 'ant' and isinstance(v, list): k = 'ants'
        if k == 'ant': k = 'ants'; v = [v]
        setp(sec, k, v)
    if E['mat'] is not M: M = E['mat']
    if 'v1.hymn' in own and 'v2.hymn' not in own and 'v2.hymn' not in no: E['v2']['hymn'] = E['v1']['hymn']      # 'AD II. VESPERAS ... Hymnus Lauda mater Ecclésia., ut in j. Vesperis' (vol. 2 pdf 554, 666, 676, 700, 722, 787, 815, 825, 962, 974, 1095)
    if E['v2'].get('ants') == ['ut in j. Vesperis']: E['v2']['ants'] = E['v1'].get('ants')      # 'Antiphona super Psalmos ... ut in j. Vesperis' (Oratio D. N. J. C., vol. 1 p. 592)
    for h, fk in (('terce', 'tert'), ('sext', 'sext'), ('none', 'non')):
        x = X.get(fk)
        if isinstance(x, dict):
            y = dict(E.get(h) or {})
            if x.get('cap'): y['cap'] = x['cap']
            if x.get('ant'): y['ant'] = x['ant']      # the Hour's antiphon printed in the feast itself (Dedications, vol. 2 p. 977-978: 'AD TERTIAM. Aña. Hæc est domus Dómini ...')
            rb = x.get('rb')
            if isinstance(rb, str):     # '… * … V. … Glória …' printed in one line
                mm_ = re.match(r'(.+?)\s*\*\s*(.+?)\s*V\.\s*(.+?)\s*(?:Glória\.?\s*(.*))?$', rb)
                y['resp'] = None if not mm_ else rb
            elif isinstance(rb, list): y['resp'] = rb1_9(rb[0]) if len(rb) == 1 else rb
            if x.get('vr'): y['vr'] = x['vr']
            E[h] = y; own.add(h)
    if X.get('al'): E['al'] = [alla9(v) for v in X['al']] if tp else X['al']
    if X.get('psalms'): E['_psalms'] = X['psalms']
    if X.get('psalms_v2'): E['_psalms_v2'] = X['psalms_v2']
    if X.get('psalms_v1'): E['_psalms_v1'] = X['psalms_v1']     # I Vespers psalms printed in the feast ('Psalmus Crédidi. cum ceteris ut in secundis Vesperis', vol. 1 pdf 678)
    if X.get('resp'):
        R = dict(M.get('resp') or {})
        for n, r in X['resp'].items():
            if ('resp %s' % n) not in no: R[str(n)] = r
        M['resp'] = R
    L_ = dict(M.get('lessons') or {}); LH = dict(M.get('lesson_heads') or {})
    fl = {str(n): t for n, t in (X.get('lessons') or {}).items() if ('lectio %s' % n) not in no}
    if X.get('ok') and PROP.get(title):       # the machine reading accepted by eye after its 'sub' replacements
        for x in PROP[title].get('lessons', []):
            t = x.get('la') or ''
            for a_, b_ in X.get('sub', []): t = t.replace(a_, b_)
            if ('lectio %s' % x.get('n')) not in no: fl.setdefault(str(x.get('n')), t)
    for n in fl:
        L_[n] = fl[n]; LH.pop(n, None)        # the feast's own lesson: the Common's heading does not go with it
    E['_feast_lessons'] = dict(fl)
    if X.get('gospel7'): M['gospel7'] = X['gospel7']; M['homily7'] = X.get('homily7'); LH.pop('7', None)
    elif (X.get('common') or X.get('ut_in_festo')) and ('7' in fl or 'lectio 7' in no): M.pop('gospel7', None); M.pop('homily7', None)     # or not printed ('Homilia Dominicæ', octave day of St Dominic p. 684)     # a wholly proper Office whose lesson vij is a sermon (All Saints p. 934, its octave day p. 956): no Gospel of the Common
    if not fl and not X.get('ok'):           # the feast prints lessons of its own that are not yet read by eye: never the Common's in their place
        for n in _own_lessons9(title): L_.pop(str(n), None); LH.pop(str(n), None)
    for n in [x for x in no if re.fullmatch(r'lectio \d', x)]: L_.pop(n.split()[1], None)
    LL = LBL9.get(title)
    if LL:      # labels1909.json 'lessons': the lessons the page prints are the feast's own; the machine reading where its words pass
        for n in LL.get('own') or []:
            if str(n) not in fl: L_.pop(str(n), None); LH.pop(str(n), None)
        if 7 in (LL.get('own') or []) and '7' not in fl and not X.get('gospel7'): M.pop('gospel7', None); M.pop('homily7', None)     # not the Common's Gospel
        for n, t_ in (LL.get('lessons') or {}).items():
            if n in fl or ('lectio %s' % n) in no or not machine_ok(t_): continue
            hd_ = (LL.get('lesson_heads') or {}).get(n)
            if hd_ and not head_ok(hd_): continue
            if n == '7' and not (machine_ok(LL.get('gospel7') or '') and head_ok(LL.get('homily7') or '')): continue
            L_[n] = t_ + LL['_ch'][n]
            if hd_: LH[n] = hd_ + LL['_ch'][n]
            if n == '7': M['gospel7'] = LL['gospel7'] + LL['_ch'][n]; M['homily7'] = LL['homily7'] + LL['_ch'][n]
    if not X.get('ok'):         # responsories the feast prints itself, not yet read by eye: never the Common's in their place
        R = dict(M.get('resp') or {}); xr = {str(n) for n in (X.get('resp') or {})}
        for n in _own_resp9(title):
            if str(n) not in xr: R[str(n)] = None
        M['resp'] = R
    for n, h_ in (X.get('lesson_heads') or {}).items():      # the heading the feast prints over its own lesson (book, source line, 'Léctio sancti Evangélii secúndum ... Cap.')
        n = str(n)
        if h_ and isinstance(h_, str) and ((n in fl and L_.get(n) == fl[n]) or (n == '7' and X.get('gospel7'))): LH[n] = h_.split(' … ')[0].strip()     # '… Homilía' is the homily's title, given apart
    if not tp and '7' not in fl and not X.get('gospel7') and not X.get('ok') and '7' not in {str(n) for n in (LL or {}).get('own') or []}:
        h9 = R2_9['_hom'].get(title)      # 'Homilia in Evangelium Sint lumbi. de Communi unius Confessoris non Pontificis, pag. 83*' (the page of each feast: r2_rules.json, _hom)
        Mh = (EYEC9.get(h9['c']) or {}).get('mat') if isinstance(h9, dict) else None
        if Mh and (Mh.get('lessons') or {}).get('7'):
            for n in ('7', '8', '9'):
                L_.pop(n, None); LH.pop(n, None)
                if (Mh.get('lessons') or {}).get(n): L_[n] = Mh['lessons'][n]
                if (Mh.get('lesson_heads') or {}).get(n): LH[n] = Mh['lesson_heads'][n]
            M['gospel7'] = Mh.get('gospel7'); M['homily7'] = Mh.get('homily7')
    # § X n. 5 (vol. 1 p. xlj, pdf 45): the lessons of the first Nocturn are 'ex sacra Scriptura, quæ vel in propriis locis reperiuntur, vel in currenti Feria';
    # the Common's only where the page names them ('Lectiones Beátus vir. de Communi ...'; 'Post Cineres, Lectiones ... de Communi', i.e. from Ash Wednesday
    # to Easter), and where the feria has a homily (r2_rules.json, _noct1)
    if title in N3DOM9: E['_n1fer'] = True
    # the page may give lessons of its own for one season only: S. Francis of Paula, 'IN I. NOCTURNO. Tempore Quadragesimæ. De libro Proverbiórum.' (vol. 1 p. 1042, pdf 1128): kept outside Lent
    # (translated to June), the Scripture of the current feria (§ X n. 5); r2_rules.json, _noct1, k 'quad'
    if (R2_9['_noct1'].get(title) or {}).get('k') == 'quad' and season(d)[0] not in ('cin', 'quad', 'pass') and not tp:
        E['_n1fer'] = True
        for n in ('1', '2', '3'): L_.pop(n, None); LH.pop(n, None)
    if not tp and '1' not in fl and not X.get('ok') and FX['fe']['rank'] in ('Totum Duplex', 'Duplex', 'Simplex', 'Solemnis') and '1' not in {str(n) for n in (LL or {}).get('own') or []} and not re.match(r'(?:Dies )?(?:[Ii]nfra )?Octava', title):
        n1 = R2_9['_noct1'].get(title); n1 = n1 if isinstance(n1, dict) else {}
        cin_ = season(d)[0] in ('cin', 'quad', 'pass')
        if n1.get('c') and (n1['k'] == 'commune' or cin_):
            M1 = (EYEC9.get(n1['c']) or {}).get('mat') or {}
            for n in ('1', '2', '3'):
                if (M1.get('lessons') or {}).get(n):
                    L_[n] = M1['lessons'][n]; LH.pop(n, None)
                    if (M1.get('lesson_heads') or {}).get(n): LH[n] = M1['lesson_heads'][n]
        elif not cin_: E['_n1fer'] = True      # fmat9 puts the Scripture of the day in, when the day has it
    M['lessons'] = L_; M['lesson_heads'] = LH
    if isinstance(X.get('benedictions'), dict) and title in SPROP9: M['benedictions'] = {k: re.sub(r'\s*(?:R\.|℟\.)\s*Amen\.\s*$', '', v) for k, v in X['benedictions'].items()}     # a feast printing its own blessings (Purissimi Cordis, vol. 2 pp. 389-393)
    oct_ = bool(re.match(r'(?:Dies )?Octava|In Octava', title)) and not PFIX.get(title)
    if oct_:     # an octave day not yet read by eye: its lessons, responsories and antiphons are proper or the feast's, never the Common's
        M['lessons'] = {}; M['lesson_heads'] = {}; M['resp'] = {str(n): None for n in range(1, 10)}; M.pop('gospel7', None); M.pop('homily7', None)
    o = X.get('oratio'); co = E.get('oratio')
    if isinstance(co, list): co = next((x for x in co if isinstance(x, str) and not x.startswith('¶')), None)
    if not o and co and not _common_prayer_ok9(d, title, co): co = None     # the feast may print a prayer of its own not yet read by eye: never the Common's in its place
    E['oratio'] = o or co
    P_ = {} if title in PLAIN9 else (PROP.get(title) or {})      # labels1909.json 'plain': the page prints no antiphons of its own
    propant = oct_ or any((P_.get(a_) or {}).get(b_) for a_, b_ in _OWNMAP9) or any(re.match(r'(v1|v2|laud)\.(ant|magn|bened)|mat\.(invit|nants|nvr)', q_) for q_ in P_.get('q') or [] if isinstance(q_, str))
    xparts = any(re.fullmatch(r'(v1|v2|laud|mat)\.\w+', k_) for k_ in X)      # the eye pass read this feast's antiphons: what it left out is the Common's
    for (ps_, pk_), (es_, ek_) in _OWNMAP9.items():     # the book prints antiphons of its own (machine reading, used only as a marker; such feasts print the whole set): none read by eye stands in the Common's text
        if not propant: break
        if xparts and not ((P_.get(ps_) or {}).get(pk_)): continue
        if ('%s.%s' % (es_, ek_)) in own or ('%s.%s' % (es_, ek_)) in no: continue
        if (es_, ek_) == ('mat', 'nants') and 'mat.nants1' in own:
            a_ = list(M.get('nants') or [None]); M['nants'] = a_[:1] + [None] * (len(a_) - 1 or 2); continue
        if (es_, ek_) == ('mat', 'nvr') and 'mat.nvr1' in own:
            a_ = list(M.get('nvr') or [None]); M['nvr'] = a_[:1] + [None] * (len(a_) - 1 or 2); continue
        if es_ == 'mat': M[ek_] = None
        else: E[es_][ek_] = None
    if propant and not xparts:      # such feasts often print their own hymns, chapters and versicles too (as the eye-read ones show): none read by eye stands in the Common's text
        for sec_, ks_ in (('v1', ('hymn', 'cap', 'vr')), ('mat', ('hymn',)), ('laud', ('hymn', 'cap', 'vr')), ('v2', ('hymn', 'cap', 'vr'))):
            for k_ in ks_:
                if ('%s.%s' % (sec_, k_)) in own: continue
                if sec_ == 'mat': M[k_] = None
                else: E[sec_][k_] = None
        for h_ in ('terce', 'sext', 'none'):
            if h_ not in own: E[h_] = dict(E.get(h_) or {}, cap=None, resp=None, vr=None)
        if not X.get('al'): E['al'] = None     # the versicle before Lauds
    E['_v1oratio'] = X.get('v1.oratio')
    if re.search(r'Confessórum|Vírginum', title):     # several Saints with the singular Common (ruling 10): a Common piece naming one 'N.' does not fit them: 'in præparatione'
        def scrub(x):
            if isinstance(x, str): return None if re.search(r'(^|\s)N\.', x) else x
            if isinstance(x, list): return None if any(isinstance(y, str) and re.search(r'(^|\s)N\.', y) for y in x) else [scrub(y) if isinstance(y, (list, dict)) else y for y in x]
            if isinstance(x, dict): return {k: (scrub(v) if not k.startswith('_') else v) for k, v in x.items()}
            return x
        for k_ in [k for k in E if not k.startswith('_')]: E[k_] = scrub(E[k_])
    M_s = E.get('mat') if isinstance(E.get('mat'), dict) else None
    if E.get('_cn') == 'abb' and M_s is not None and not any(str(i) in (M_s.get('lessons') or {}) for i in (1, 2, 3)):
        # Commune unius Abbatis (vol. 1 pdf 1391): 'IN I. NOCTURNO. Lectiones de Scriptura currente ..., nisi aliter notetur.'
        oc = g9(VT9.get(key9(d) or ''), 'mat') or {}; ol = oc.get('lessons') or {}; oh = oc.get('lesson_heads') or {}
        if all(str(i) in ol for i in (1, 2, 3)) and not oc.get('gospel1'):
            M_s['lessons'] = dict(M_s.get('lessons') or {}, **{str(i): ol[str(i)] for i in (1, 2, 3)})
            lh = M_s.get('lesson_heads'); lh = dict(lh) if isinstance(lh, dict) else {}
            for i in (1, 2, 3): lh[str(i)] = oh.get(str(i)) or 'Lectio %s.' % ['j', 'ij', 'iij'][i - 1]
            M_s['lesson_heads'] = lh
    if tp: pasch_alle9(E)
    E['_own'] = own; E['_title'] = title; E['_rk'] = FX['rk']; E['_rank'] = FX['fe']['rank']; E['_transl'] = '(translatum)' in FX['fe']['title']
    FE9[key] = E
    return E
def capres9(E, sec):
    """a chapter the book gives by reference ('Diléctus Deo., ut in Laudibus', '(… ut in j. Vesperis)')"""
    c = g9(E, sec, 'cap')
    if isinstance(c, list) and len(c) == 2 and re.search(r'\(ut in (?:Laudibus|j\. Vesperis)\)$', str(c[1])): c = c[1]
    if isinstance(c, list): return c
    if isinstance(c, str):
        src = 'laud' if re.search(r'Laudibus|ut ad Vesperas et Laudes', c) and sec != 'laud' else 'v1'
        if src == sec: return None
        r = g9(E, src, 'cap'); return r if isinstance(r, list) else None
    return None
def vrres9(E, sec):
    v = g9(E, sec, 'vr')
    if isinstance(v, list): return v
    if isinstance(v, str): r = g9(E, 'v1', 'vr'); return r if isinstance(r, list) else None
    return None
# the feasts within the octave of the Rosary that say it under their own hymns: S. Francis, 'Infra Octavam SS. Rosarii, post Stropham Domum, portam., addantur hæ Strophæ: María Mater ... Glória tibi Dómine' (vol. 2 p. 855,
# pdf 937; Matins, pp. 855-856), 'ante ultimam Stropham. Patri, Nato., dicatur : María Mater' (Lauds, p. 861, pdf 943); S. Louis Bertrand, 'ante ultimam Stropham dicatur : María Mater' (pp. 874, 875, 879, pdf 956, 957, 961)
OWNMM9 = {'S. P. N. Francísci Conf.': {'v1': 'post', 'mat': 'post', 'laud': 'ante'}, 'S. Ludovíci Bertrándi Conf. O.P.': {'v1': 'ante', 'mat': 'ante', 'laud': 'ante'}}
def hyres9(E, sec, d):
    la = hyres9_(E, sec, d); ox = octx9(d) if d else None
    ow = OWNMM9.get(re.sub(r'\s*\(translatum\)', '', E.get('_title') or ''), {}) if la and ox and ox[0].startswith('Festivitas SS. Rosarii') else {}
    ow = ow.get(sec) or (ow.get('v1') if sec == 'v2' and g9(E, 'v2', 'hymn') == g9(E, 'v1', 'hymn') else None)      # II Vespers 'ut in j. Vesperis' (S. Louis Bertrand, vol. 2 p. 880, pdf 962)
    if ow and 'aría Mater' not in la:
        am = re.search(r'\n?\s*Amen\.\s*$', la); bd = la[:am.start()] if am else la.rstrip(); st = bd.split('\n\n')
        nw = [re.sub(r'^<c>(.)</c>', r'<h>\1</h>', re.sub(r'\s*Amen\.\s*$', '', _hyfmt('\n'.join(x.split(' / '))))) for x in ox[1]['hymn_dox']]
        return '\n\n'.join(st + nw if ow == 'post' else st[:-1] + nw[:1] + st[-1:]) + (am.group(0) if am else '\nAmen.')
    if la and ox and ox[0] != re.sub(r'\s*\(translatum\)', '', E.get('_title') or '') and (ox[1].get('per_octavam') or {}).get('dox') and iamb9(la):
        la = swap9(la, ['\n'.join(x.split(' / ')) for x in ox[1]['hymn_dox']])     # a Saint's feast within the octave: 'post omnes Hymnos ejusdem metri' (vol. 1 p. 704)
    return la
def hyres9_(E, sec, d):
    h = g9(E, sec, 'hymn')
    if isinstance(h, str) and re.search(r'ut in j\. Vesperis', h): h = g9(E, 'v1', 'hymn')
    # 'Tempore Resurrectionis' / 'Tempore Ascensionis': the feast's own hymns end with the strophes printed under them (S. Peter Martyr, S. Pius V, S. Antoninus)
    q_ = PX9(E.get('_title'), d).get('tp_dox') if d and tp_of(d) else None
    if q_ and isinstance(h, list): h = list(h[:-q_.get('drop', 1)]) + q_['ascens' if (d - easter(d.year)).days >= 39 else 'resurr']
    return hyc9(h, d, (E.get('_title') or '') + (' (translatum)' if E.get('_transl') else ''))
def ants5_9(E):
    a = g9(E, 'laud', 'ants')
    if isinstance(a, list) and len(a) == 1 and isinstance(a[0], str) and 'ut in Communi Apostol' in a[0]:     # 'Sancti tui. et ceteræ quatuor ut in Communi Apostolorum Temporis Paschalis'
        a = g9(EYEC9.get('Commune unius seu plurium Apostolorum Tempore Paschali'), 'laud', 'ants')
    return a if isinstance(a, list) and len(a) == 5 else None
def three9(E): return E['_rank'] == 'Tres Lectiones' or bool(E.get('_octday'))     # a day within an Octave: 'prima tantum Antiphona super Psalmos' at Lauds (§ XXI n. 3, vol. 1 pdf 54)
def tdeum9(s): return s not in ('sept', 'cin', 'quad', 'pass')     # 'Te Deum. dicatur, nisi infra Septuagesimam.'
# ======================= Paschal time: one Nocturn for every feast (fix/pasch09.json) =======================
# Rubr. gen. § X n. 2 (vol. 1 p. xlj, pdf 45): 'Festa quælibet Simplicia, et supra, tria semper Nocturna habebunt in Matutinis ... præterquam
# tempore Paschali, quo unicum semper est Nocturnum, cum Psalmis tribus, et tribus Lectionibus, ac Responsoriis tribus.'
PASCH9 = json.load(open(os.path.join(HERE, 'fix', 'pasch09.json'), encoding='utf-8'))
PASCH9['rules'].update(R2_9['_pasch'].get('rules') or {}); [PASCH9['rules'].pop(k_, None) for k_ in R2_9['_pasch']['forms']]
PASCH9['forms'].update(R2_9['_pasch']['forms'])      # the Patronage of S. Joseph (vol. 1 pp. 677-682), the octave day of the Annunciation (pp. 1039-1042)
HOMDOM9 = {'Octava S. Catharínæ Senénsis O.P.'}      # their page puts the Sunday's homily in the first two lessons without printing the form
def nofer9(d):
    """§ X n. 8 (vol. 1 p. xlij, pdf 46): 'Sicut etiam desumentur ex Communi, si festa non habent proprias, et celebrentur in Dominicis temporis Paschalis, Feria secunda Rogationum,
    et Vigilia Ascensionis, quarum Lectiones sunt de Homilia'"""
    return d.weekday() == 6 or (d - easter(d.year)).days in (36, 38)
def paschrule9(title, d, E):
    """a feast of nine lessons that falls in Paschaltide, its page giving no Paschal form (feasts of February moved after Easter): § X n. 8 'prima et secunda, aut saltem prima, erunt de sacra
    Scriptura, similiter vel propriæ, vel Feriæ currentis, vel ex Communi, eo modo, quo dictum est num. 5'; Ordo 1913, 5 Apr., B. Gregorius X (e 16 Febr.; page: 'Post Cineres, Lectiones ... de
    Communi'): '1. Lect. de Scrip. curr. — 2. et 3. — tres lect. II. Noct. divisae'; 16 Apr., B. Villana (e 28 Febr.): '1. lect. de Cant: In lectulo... 2. et 3. erunt lect. II. Noct. divisa 5a'"""
    FL = E.get('_feast_lessons') or {}; k1 = (R2_9['_noct1'].get(title) or {}).get('k')
    if not all(FL.get(k) for k in '456'): return None
    f1 = 'C1' if k1 == 'commune' or (nofer9(d) and not (FL.get('1') and k1 is None)) else 1 if FL.get('1') and k1 is None else 'F1'
    return {'lessons': [f1, {'five': 1}, {'five': 2}]}
def allrM9(r, last):
    """a responsory of the Common of the other season 'cum Allelúia. In tertio ℟. post Glória Patri., omissa resumptione, statim dicatur Allelúia' (vol. 1 pp. 127*-128*, pdf 1433-1434)"""
    if not isinstance(r, list) or len(r) < 4: return r
    return [r[0], alla9(r[1]), r[2], [r[3][0], 'Allelúia.' if last else False]]
def homdom9(d, X):
    """the octave day of a feast on which the homily of the Sunday before is read, no other day of the week being free (§ XXII n. 8, vol. 1 p. l, pdf 56): lessons i-ii of it, iii = the first of the
    octave day's own ('prima Lectio et secunda Lectio erunt de ea, tertia vero erit secunda ex suprapositis, scilicet Sex annos nata', vol. 1 p. 1143, pdf 1229; Ordo 7 May 1913)"""
    sun = d - datetime.timedelta(days=(d.weekday() + 1) % 7); S_ = (ent9(sun) or {}).get('mat') or {}; L = S_.get('lessons') or {}
    if not (L.get('1') and L.get('2') and S_.get('gospel1')): print('no homily of the Sunday for', d); return X
    H = X.get('lesson_heads') or {}; H_ = S_.get('lesson_heads') or {}
    return dict(X, lessons={'1': L['1'], '2': L['2'], '3': (X.get('lessons') or {}).get('2')}, gospel1=S_['gospel1'], homily1=S_.get('homily1'),
                lesson_heads={'1': H_.get('1'), '2': 'Lectio ij.', '3': re.sub(r'Lectio ij\.', 'Lectio iij.', H.get('2') or 'Lectio iij.')}, _homdom=True)
def pasch_noct9(d, s, w, E):
    """the one Nocturn of a feast of nine lessons in Paschal time: rows after the hymn, or None (not such a day)"""
    title = re.sub(r'\s*\(translatum\)', '', E.get('_title') or '')
    F_ = (PASCH9.get('forms') or {}).get(title); R_ = (PASCH9.get('rules') or {}).get(title)
    if not (F_ or R_): R_ = paschrule9(title, d, E)
    if not (F_ or R_ or E.get('_pasch_full')): return None
    if (PFIX.get(title) or {}).get('tp_three') and not F_: return None      # a feast that prints its three Nocturns (Patrocinium S. Joseph outside Paschaltide, vol. 2 pp. 367-371); on its own Sunday vol. 1 pp. 678-680, pdf 764-766, 'IN NOCTURNO'
    cn = E['_cn']; noc = noct_of_feria(w); rows = []
    NM = (_ce9(CN_EYE9[cn]).get('mat') or {}) if cn in CN_EYE9 else {}; TC = (_ce9(TP_EYE9[cn]).get('mat') or {}) if cn in TP_EYE9 else {}
    PSc = (EYEPS9.get(cn) or (None,))[0] or [n[0] for n in cres(cn)['mat']['noct']]
    op = bool(re.search(r'O\.\s?P\.', E.get('_title') or ''))
    X = dict(F_ or {})
    if X.get('from'):        # a Paschal form already read by eye in another fix file
        T_ = PFIX.get(X['from']) or {}
        if X['from'].endswith(' — Tempore Paschali'): T_ = dict(T_, **{k_: PX9(title, d).get(k_) for k_ in ('lessons', 'lesson_heads', 'resp', 'benedictions', 'gospel1')})
        X.update({'ants': (T_.get('mat.nants') or [None])[0], 'vr': (T_.get('mat.nvr') or [None])[0], 'lessons': T_.get('lessons'), 'lesson_heads': T_.get('lesson_heads'),
                  'resp': T_.get('resp'), 'benedictions': T_.get('benedictions')})
        if T_.get('psalms'): X['psalms'] = T_['psalms'][0] if isinstance(T_['psalms'][0], list) else T_['psalms']
        h1 = (X.get('lesson_heads') or {}).get('1') or ''
        if T_.get('gospel1') and '…' in h1:       # the Gospel's first words and the homily's title stand between the heading and the lesson
            X['lesson_heads'] = dict(X['lesson_heads'], **{'1': h1.split('…')[0].strip()}); X['gospel1'] = T_['gospel1']; X['homily1'] = h1.split('…')[1].strip()
    if title.startswith('Octava ') and title in HOMDOM9 and _homily_day9(d): X = homdom9(d, X); R_ = None
    ants = X.get('ants'); ps = X.get('psalms'); vr = X.get('vr')
    O1_ = PFIX.get(title) or {}      # a page with one Nocturn alone: 'IN NOCTURNO. Super Psalmos Aña. Christum sub Serto spíneo ... Psalmus Beátus vir, qui non ábiit. cum duobus ceteris ut in j. Nocturno de Communi unius Martyris' (vol. 1 p. 1102, pdf 1188)
    if not ants and isinstance(O1_.get('mat.nants'), list) and len(O1_['mat.nants']) == 1 and len(O1_['mat.nants'][0]) == 1:
        ants = O1_['mat.nants'][0][0]; ps = ps or PSc[0]; vr = (O1_.get('mat.nvr') or [None])[0]
    if R_ and R_.get('vr'): vr = R_['vr']
    if not ants:
        if op:       # TP Commons (vol. 1 pp. 113*-125*): 'In festo ... Ordinis Prædicatorum dicantur super Psalmos tres Antiphonæ, vel propriæ, si habentur,
                     # vel ex primo Nocturno de Communi ... alterius Temporis, addito singulis Antiphonis Allelúia. Psalmi vero tres ex primo etiam Nocturno
                     # ejusdem Communis accipiantur. Post tertiam Antiphonam dicatur ℣. ... cum Allelúia.'
            own = (E.get('_own_nants1') or None)
            a3 = own or ((NM.get('nants') or [None])[0])
            ants = [alla9(a) for a in a3] if isinstance(a3, list) and len(a3) == 3 else None
            ps = ps or PSc[0]; v0 = (NM.get('nvr') or [None])[0]; vr = vr or ([alla9(x) for x in v0] if isinstance(v0, list) else None)
        else:        # 'Super Psalmos sola Aña. ... Tres Psalmi et ℣. de Communi ... alterius Temporis secundum ordinem Nocturnorum'
            a1 = (TC.get('nants') or [None])[0]; ants = a1 if isinstance(a1, str) else None
            ps = ps or PSc[noc]; v0 = (NM.get('nvr') or [None] * 3)[noc]; vr = vr or ([alla9(x) for x in v0] if isinstance(v0, list) else None)
    ps = ps or PSc[0]      # Patrocinium S. Joseph: 'Psalmi ex j. Nocturno de Communi unius Confessoris, pag. 68*' (vol. 1 p. 678, pdf 764)
    if isinstance(ants, str): rows += ps_rows9([[p_] for p_ in ps], None, ('In Nocturno', 'Nocturn'), single=ants)
    elif ants: rows += ps_rows9([[p_] for p_ in ps], ants, ('In Nocturno', 'Nocturn'))
    else: rows += ps_rows9([[p_] for p_ in ps], [None, False, False], ('In Nocturno', 'Nocturn'))
    rows.append(P9(vr9(vr) if vr else ph9('Versus')))
    L = dict(X.get('lessons') or {}); H = dict(X.get('lesson_heads') or {}); RS = dict(X.get('resp') or {})
    if R_ and R_.get('keep'):      # the day's own three lessons and responsories as built (only the psalms and antiphons follow the Order's rule)
        M0 = E.get('mat') or {}; L = {k: v for k, v in (M0.get('lessons') or {}).items() if k in ('1', '2', '3')}; H = {k: v for k, v in (M0.get('lesson_heads') or {}).items() if k in ('1', '2', '3')}
        RS = {k: v for k, v in (M0.get('resp') or {}).items() if k in ('1', '2', '3')}
        for k_ in ('gospel1', 'homily1'):
            if M0.get(k_): X[k_] = M0[k_]
    if R_:
        FL = (E.get('_feast_lessons') or {})
        for i, spec in enumerate(R_.get('lessons') or [], 1):
            if i == 1 and spec in (None, 'F1') and not L.get('1') and nofer9(d): spec = 'C1'      # § X n. 8
            elif i == 1 and spec is None and not L.get('1'): spec = 'F1'
            t, h = pasch_lesson9(d, spec, FL, NM)
            if t: L[str(i)] = t
            if not h and (spec in (4, '4') or isinstance(spec, dict) and spec.get('five') == 1):      # the book or author over the fourth lesson
                h4_ = re.sub(r'^IN II\. NOCTURNO\.\s*|\s*Lectio iv\.', '', str(((PFIX.get(title) or {}).get('lesson_heads') or {}).get('4') or '')).strip()
                if h4_ and not nb(t or '').startswith(nb(h4_)[:20]): h = h4_
            if h: H[str(i)] = h
    if R_ and R_.get('resp'):      # the feast's responsories chosen like its lessons (Apparition of St Michael: Joseph, 18 Dec 2026, 'Follow the lessons')
        FR = (E.get('mat') or {}).get('resp') or {}
        RS = {str(i): FR.get(str(n)) for i, n in enumerate(R_['resp'], 1) if FR.get(str(n))}
    if not RS:
        tr = TC.get('resp') or {}
        if E.get('_feast_resp_own'): tr = {}
        RS = {k: v for k, v in tr.items() if k in ('1', '2', '3')}
        if not RS and cn in ('nec', 'mart_fem'):      # 'Tria Responsoria ... alterius Temporis secundum ordinem Nocturnorum semper desumantur' (p. 128*; Ordo 1913, 16-19 Apr.)
            RS = {str(i): allrM9((NM.get('resp') or {}).get(str(3 * noc + i)), i == 3) for i in (1, 2, 3)}
    if L.get('1') and not re.search(r'Cap\.|Hom|Serm|[Ll]éctio s', H.get('1') or ''):      # the book of Scripture over the first lesson, from the page it is taken from
        for L0_, H0_ in ((NM.get('lessons') or {}, NM.get('lesson_heads') or {}), ((PFIX.get(title) or {}).get('lessons') or {}, (PFIX.get(title) or {}).get('lesson_heads') or {})):
            if L0_.get('1') and nb(L0_['1'])[:60] == nb(L['1'])[:60] and H0_.get('1'): H['1'] = re.sub(r'^IN I\. NOCTURNO\.\s*', '', H0_['1']); break
    M3 = {'lessons': L, 'lesson_heads': H, 'resp': RS}
    if X.get('gospel1'): M3['gospel1'] = X['gospel1']; M3['homily1'] = X.get('homily1')
    if X.get('benedictions'): M3['benedictions'] = {k: re.sub(r'\s*(?:R\.|℟\.)\s*Amen\.\s*$', '', v) for k, v in X['benedictions'].items()}
    elif noc == 2:      # 'Feria quarta et Sabbato Benedictio Ille nos benedícat. cum ceteris duabus' (the TP Commons and the Paschal forms)
        M3['benedictions'] = {'1': 'Ille nos benedícat, qui sine fine vivit et regnat.', '2': BEN[2][1], '3': BEN[2][2]}
    if X.get('_homdom'): M3['benedictions'] = {'1': BEN[2][0], '2': BEN[2][1], '3': BEN[2][2]}      # 'Quotiescumque in aliqua Feria legitur Homilia, toties dicendæ sunt Benedictiones tertii Nocturni' (p. 295, pdf 381)
    rows += mat_lessons9(d, M3, [1, 2, 3], bset=noc)
    if E.get('_pasch_note'): rows.insert(0, note_row(*E['_pasch_note']))
    rows.append(tedeum9())
    return rows
def pasch_lesson9(d, spec, FL, NM):
    """one lesson by the feast's printed rule: 'C1' the Common's first lesson; 'F1' the first lesson of the occurring feria; 'n' the feast's
    lesson n; {'join': [4, 5, 6], 'split': words, 'part': 1|2} lessons read as one and divided where the page sets * ('bipartitæ per *')"""
    if spec == 'C1': return (NM.get('lessons') or {}).get('1'), re.sub(r'^IN I\. NOCTURNO\.\s*', '', (NM.get('lesson_heads') or {}).get('1') or '') or None
    if spec in ('F1', 'F2'):
        n_ = spec[1]; m = (ent9(d) or {}).get('mat') or {}; return (m.get('lessons') or {}).get(n_), (m.get('lesson_heads') or {}).get(n_)
    if isinstance(spec, dict) and spec.get('five'):      # 'tres lect. II. Noct. divisae', 'divisa 5a' (Ordo 1913, 5 and 16 Apr.): iv with the first half of v; the rest of v with vj. Where v is parted the book does not say: at the full stop nearest its middle
        S5 = re.split(r'(?<=[.!?]) (?=[A-ZÆŒÁÉÍÓÚ])', FL['5']); T5 = len(FL['5'])
        k = min(range(1, len(S5)), key=lambda i: abs(len(' '.join(S5[:i])) - T5 / 2)) if len(S5) > 1 else 1
        return ('\n'.join([FL['4'], ' '.join(S5[:k])]) if spec['five'] == 1 else '\n'.join([x for x in (' '.join(S5[k:]), FL['6']) if x])), None
    if isinstance(spec, dict):
        t = ' '.join(FL.get(str(n)) or '\0' for n in spec['join'])
        if '\0' in t or spec['split'] not in t: return None, None
        a, b = t.split(spec['split'], 1); return (a.rstrip() if spec['part'] == 1 else (spec['split'] + b)), None
    return FL.get(str(spec)), None
@antph9
def fmat9(d, s, w, E):
    M = E.get('mat') or {}; cn = E['_cn']; tp = E.get('_tp'); three = three9(E)
    rows = [antemat9(), lib_row('mat_incipit', lambda t, l: laus(t, l, s))]
    PN = pasch_noct9(d, s, w, E) if tp_of(d) and not three and not E.get('_octday') else None
    iv = M.get('invit')
    if three and 'mat.invit' not in E['_own']: iv = g9(E, 'trium_lectionum', 'invit') or iv
    rows.append(lat9(invit_row(iv, 9)) if iv else P9('<h>Invitatorium</h>\n' + ph9('Invitatorium')))
    rows.append(hyrow9(hyres9(E, 'mat', d)))
    if PN is not None: return rows + PN
    PS = E.get('_psalms') or (EYEPS9.get(cn) or (None,))[0] or [n[0] for n in cres(cn)['mat']['noct']]
    na = M.get('nants'); nv = M.get('nvr')
    # a feast printed only in the Paschal form, one Nocturn under one antiphon, its own: SS. Coronæ spineæ (vol. 1 p. 1102: 'IN NOCTURNO.
    # Super Psalmos Aña. ... Psalmus Beátus vir, qui non ábiit. cum duobus ceteris ut in j. Nocturno de Communi unius Martyris';
    # benedictions 'secundum ordinem Nocturnorum')
    one = isinstance(na, list) and len(na) == 1 and isinstance(na[0], list) and len(na[0]) == 1 and 'mat.nants' in E['_own']
    if one or (tp and not E['_full'] and not three):     # Paschal time: one Nocturn; psalms and ℣. of the Common of the other season by the order of the Nocturns (TP Commons' rubric)
        noc = noct_of_feria(w); NM_ = E.get('_normal_mat') or {}
        a1 = na[0] if isinstance(na, list) and na and isinstance(na[0], str) else None
        v = g9(NM_, 'nvr', noc); v = [alla9(x) for x in v] if isinstance(v, list) else None
        if re.search(r'O\.\s?P\.', E['_title']): a1, v = None, None      # a Saint of the Order: other antiphons and ℣. (rubric), not yet wired
        if one: a1, v = na[0][0], (nv[0] if isinstance(nv, list) and nv and isinstance(nv[0], list) else None)
        ps1 = PS[0] if one else PS[noc]
        rows += ps_rows9([[p_] for p_ in ps1], None, ('In Nocturno', 'Nocturn'), single=a1) if a1 else ps_rows9([[p_] for p_ in ps1], [None, False, False], ('In Nocturno', 'Nocturn'))
        rows.append(P9(vr9(v) if v else ph9('Versus')))
        rows += mat_lessons9(d, M, [1, 2, 3], bset=noc)
        rows.append(tedeum9()); return rows
    if three:
        noc = noct_of_feria(w); a1 = g9(E, 'trium_lectionum', 'nant')
        allps = [p_ for g in PS for p_ in g]
        rows += ps_rows9([[p_] for p_ in allps], None, ('In Nocturno', 'Nocturn'), single=a1) if a1 else ps_rows9([[p_] for p_ in allps], [None] + [False] * 8, ('In Nocturno', 'Nocturn'))
        v = nv[0] if isinstance(nv, list) and nv else None
        rows.append(P9(vr9(v) if v else ph9('Versus')))
        L3 = M.get('lessons') or {}
        M3 = dict(M, lessons={'1': L3.get('1'), '2': L3.get('2'), '3': L3.get('3') or L3.get('4')}, resp={str(i + 1): (M.get('resp') or {}).get(str(3 * noc + i + 1)) for i in range(3)})
        rows += mat_lessons9(d, M3, [1, 2, 3], bset=0)
        # Rubr. gen. § XIII n. 4 (vol. 1 p. xliij), the feast of three lessons: 'Canticum TE DEUM. semper omittatur'
        if E['_rank'] != 'Tres Lectiones' and tdeum9(s): rows.append(tedeum9())
        return rows
    for ni in range(3):
        head = ('In %s Nocturno' % ['I', 'II', 'III'][ni], '%s Nocturn' % ['First', 'Second', 'Third'][ni])
        a3 = na[ni] if isinstance(na, list) and ni < len(na) and isinstance(na[ni], list) else [None] * 3
        v = nv[ni] if isinstance(nv, list) and ni < len(nv) else None
        if tp and not ('mat.nants' in E['_own'] or (ni == 0 and 'mat.nants1' in E['_own'])): a3 = [alla9(a) if a else a for a in a3]   # the Common's, 'addito Allelúia'
        if tp and isinstance(v, list) and not ('mat.nvr' in E['_own'] or (ni == 0 and 'mat.nvr1' in E['_own'])): v = [alla9(x) for x in v]
        rows += ps_rows9([[p_] for p_ in PS[ni]], a3, head)
        rows.append(P9(vr9(v) if v else ph9('Versus')))
        rows += mat_lessons9(d, M, [3 * ni + 1, 3 * ni + 2, 3 * ni + 3], bset=ni, close='haec' if ni == 0 and season(d)[0] == 'adv' and re.search(r'Isaí', str((M.get('lesson_heads') or {}).get('1') if isinstance(M.get('lesson_heads'), dict) else '')) else None)     # the Advent close of Isaias' lessons
    if E.get('_n1fer'):
        FORCE9[0] = True
        try: sun = apo9(d) or fer_les9(d, s, w, (1, 2, 3))
        finally: FORCE9[0] = False
        if 57 <= (d - easter(d.year)).days <= 59:      # 'Si in hac Feria secunda et sequentibus aliis duabus contigerit fieri Officium de aliquo Sancto non habente Lectiones
            # proprias aut de Communi in primo Nocturno, legantur duæ Lectiones de Feria; et tertia erit prima ex illis quæ habentur in Communi Sanctorum pro primo Nocturno de Scriptura' (vol. 2 p. 173, pdf 255)
            l1_ = next(COMMON[r[0]] for r in rows if COMMON.get(r[0], '').startswith('<h>Lectio j</h>') or COMMON.get(r[0], '').startswith('<h>Lectio i</h>')).split('\n\n<h>Responsorium')[0].split('\n')
            a_ = next(j for j, x in enumerate(l1_) if x == '<r>℟.</r> Amen.') + 1; sun[3] = [x for x in l1_[a_:] if not re.match(r'(?:Tu autem,? Dómine|<r>℟\.</r> Deo grátias)', x)]
        if not all(n in sun for n in (1, 2, 3)): print('no Scripture of the day for the first Nocturn', d, E.get('_title'))
        if all(n in sun for n in (1, 2, 3)) and not any('In illo témpore' in x or 'Homilía' in x for x in sun[1]): put_les9(rows, sun)
    if N3DOM9.get(re.sub(r'\s*\(translatum\)', '', E.get('_title') or '')) and d.weekday() != 6:
        sun = sunhom9(d)
        if sun: put_les9(rows, sun)
        else: print('no homily of the Sunday for', d)
    # Te Deum: § XV n. 1 (vol. 1 p. xlv) the Duplex 'Canticum TE DEUM semper dicitur' (and so the Totum Duplex, § XVI, and the octave day
    # of a solemn Octave, § XXII n. 2 p. xlix 'Canticum TE DEUM. semper dicitur, etiam infra Septuagesimam'); the Simplex (and the octave
    # day of a simple Octave, § XXI n. 4 'servato modo festi Simplicis'): § XIV n. 2 p. xliv 'semper dicatur, nisi a Septuagesima usque
    # ad Dominicam in Ramis Palmarum' (tdeum9). Ordo 1913, 18 Jan: 'In Mat. omitt. Te Deum, cum de Temp. agitur'.
    if E['_rank'] in ('Totum Duplex', 'Duplex', 'Solemnis') or tdeum9(s): rows.append(tedeum9())
    else:      # § XIV n. 2 (vol. 1 p. xliv, pdf 50), from Septuagesima to Palm Sunday: 'et tunc loco ejus, nonum Responsorium repetatur usque ad Versum exclusive'
        r9_ = (M.get('resp') or {}).get('9')
        if isinstance(r9_, (list, tuple)) and len(r9_) >= 2: rows.append(P9('<n>Et tunc loco ejus, nonum Responsorium repetatur usque ad Versum exclusive.</n>\n<r>℟.</r> %s * %s' % (r9_[0], r9_[1])))
    return rows
@antph9
def flauds9(d, s, E, comms):
    La = E.get('laud') or {}; al = E.get('al')
    inc_la, _ = ordl9('incipit_laud')
    rows = [P9(laus(inc_la.replace('<h>Incipit</h>\n', '<h>Incipit</h>\n' + (VR(al, 'la') if isinstance(al, list) else ph9('Versus')) + '\n'), 'la', s))]
    a5 = ants5_9(E)
    if a5 and three9(E): rows += psalm_rows(P['LAUDS_SUN'], None, single=a5[0])
    elif a5: rows += psalm_rows(P['LAUDS_SUN'], a5)
    else: rows += psalm_rows(P['LAUDS_SUN'], [None] * 5)
    rows.append(capblk9(capres9(E, 'laud'), hyres9(E, 'laud', d), vrres9(E, 'laud')))
    rows.append(gospel_row('b', La.get('bened')))
    rows.append(orblk9(E.get('oratio')))
    rows += comms
    rows.append(conclusio9(False))
    return rows
# 'Si festum Purificationis B. Mariæ V. in Septuagesima, vel post Septuagesimam evenerit, omittatur Allelúia. in sequentibus Horarum Responsoriis' (vol. 1
# p. 882, pdf 968). The three responsories without it, with their star, as the book prints them on the Annunciation in Lent (pp. 1022-1023, pdf 1108-1109)
PLAINR9 = {
    'Sancta Dei Génitrix': ['Sancta Dei Génitrix,', 'Virgo semper María.', 'Intercéde pro nobis ad Dóminum Deum nostrum.', 'Virgo semper María.', 'Sancta Dei Génitrix.'],
    'Post partum Virgo': ['Post partum Virgo', 'Invioláta permansísti.', 'Dei Génitrix intercéde pro nobis.', 'Invioláta permansísti.', 'Post partum Virgo.'],
    'Speciósa facta es': ['Speciósa facta es,', 'Et suávis.', 'In delíciis tuis sancta Dei Génitrix.', 'Et suávis.', 'Speciósa facta es.']}
@antph9
def flittle9(d, s, E, hour):
    a5 = ants5_9(E) or [None] * 5; a = a5[{'Prima': 0, 'Tertia': 1, 'Sexta': 2, 'Nona': 4}[hour]]
    tp = bool(E.get('_tp'))
    if hour == 'Prima':
        # the ℣. of ℟. Jesu Christe the feast prints ('prime': {'resp_verse'}), or its octave's ('per totam Octavam, nisi fiat Officium
        # de Tempore', Immaculate Conception, vol. 1 p. 714)
        rv = (PX9(E.get('_title'), d).get('prime') or {}).get('resp_verse')
        rb_ = (PX9(E.get('_title'), d).get('prime') or {}).get('rb_vr')
        mrb = re.match(r'℟\.\s*(.+?)\s*℣\.\s*(.+)$', rb_ or '')
        if not rv and mrb: rv = [mrb.group(1), mrb.group(2)]     # 'AD PRIMAM. R. Jesu Christe. V. Qui ...' as one line (Purissimi Cordis, vol. 2 p. 393; Passion feasts, vol. 1 pdf 678-763)
        ox = octx9(d)
        if not rv and ox and (ox[1].get('per_octavam') or {}).get('prime'): rv = (ox[1].get('prime') or {}).get('resp_verse')      # the Rosary: 'Iste ℣. dicatur per totam Octavam, etiam in festis Sanctorum' (vol. 2 p. 836, pdf 918)
        pe = {'prime': {'vr': [rv[1]]}} if isinstance(rv, list) and len(rv) == 2 else {}
        # Rubr. gen. § XV n. 2 (vol. 1 p. xlv), the Duplex: 'Si in Dominica occurrerit, dicitur semper in Prima Symbolum S. Athanasii
        # QUICUMQUE VULT SALVUS ESSE' (Ordo 1913, 23 Nov: S. Clemens, Duplex, on the last Sunday after Pentecost: 'Q.'); the Totum Duplex
        # omits it (§ XVI n. 2: 'in Prima dimittitur Symbolum S. Athanasii: excepto festo SS. Trinitatis')
        return prime9(d, s, pe, a, dox=dox9(d), alle=tp or 7 <= (d - easter(d.year)).days < 56, quicumque=d.weekday() == 6 and (E.get('_rank') == 'Duplex' or bool(E.get('_octsun'))), dbl=horalle9(d, E))
    sec = HSEC9[hour]; X = dict(E.get(sec) or {})
    if isinstance(X.get('ant'), str) and sec in E.get('_own', ()): a = X['ant']     # printed for this Hour in the feast (read by eye)
    X['cap'] = capres9(E, sec); X['vr'] = vrres9(E, sec)
    r = X.get('resp')
    if isinstance(r, str):      # printed in one line: '… * … V. … Glória. …'
        m = re.match(r'(.+?)\s*\*\s*(.+?)\s*V\.\s*(.+?)\s*(?:Glória\.?\s*(.*))?$', r)
        X['resp'] = [m.group(1), m.group(2), m.group(3), '', m.group(4) or ''] if m else None
    r0 = X.get('resp')
    if s in ('sept', 'cin', 'quad', 'pass') and isinstance(r0, list) and len(r0) > 1 and str(r0[1]).startswith('Allelúia'):
        q = next((v for k, v in PLAINR9.items() if r0[0].startswith(k)), None)
        if q: X['resp'] = r0 = list(q)
        else: print('ALLELUIA after Septuagesima', d, hour, r0[0])
    if not tp and horalle9(d, E): X['resp'] = allresp9(r0)
    rows = little9(d, s, {sec: X}, hour, a, E.get('oratio'), dox=dox9(d))
    if not X.get('resp'):
        i = next((k for k, x in enumerate(rows) if 'Capitulum Responsorium Versus' in COMMON[x[0]]), None)
        if i is not None:
            la = COMMON[rows[i][0]]
            if '<r>℟.</r> Deo grátias.\n\n' in la: la = la.replace('<r>℟.</r> Deo grátias.\n\n', '<r>℟.</r> Deo grátias.\n\n' + ph9('Responsorium breve') + '\n\n', 1)
            elif ph9('Capitulum') + '\n\n' in la: la = la.replace(ph9('Capitulum') + '\n\n', ph9('Capitulum') + '\n\n' + ph9('Responsorium breve') + '\n\n', 1)
            rows[i] = P9(la)
    # § XVI n. 2 (vol. 1 p. xlv) the Totum Duplex; § XXII n. 2 (p. xlix) within solemn Octaves 'quod etiam servetur in festis Duplicibus,
    # et in Octavis aut festis Simplicibus, infra Octavas Solemnes occurrentibus' (extra Septuagesimam)
    printed_ = X.get('resp') is r0 and any('℟.br.' in COMMON.get(x[0], '') and 'Allelúia, allelúia' in COMMON.get(x[0], '') for x in rows)
    if (E['_rk'] >= 4 or (in_solemn_oct9(d) and not printed_)) and not tp and s not in ('sept', 'cin', 'quad', 'pass'): rows.insert(-2, note9(ALLE2_9))
    return rows
@antph9
def fvesp9(d, s, w, E, which, comms, split=None, ps_from=None):
    """which = 1 (I Vespers, on the eve) or 2; split = E of the following feast when Vespers are divided 'a capitulo de sequenti'"""
    cn = E['_cn']; rk = E['_rk']; nm0 = NMT[0]; NMT[0] = E['_title']
    rows = [lib_row('incipit', lambda t, l: laus(t, l, s))]
    if which == 1:
        a = (g9(E, 'v1', 'ants') or [None])[0]
        if a and cn == 'apost' and s in ('sept', 'cin', 'quad', 'pass') and re.search(r'allelúia\.$', a):
            a = re.sub(r',?\s*allelúia\.$', ', dicit Dóminus.', a)     # '(Infra Septuagesimam non dicitur allelúia., sed dicit Dóminus.)'
        # § XVI n. 1 (vol. 1 pdf 51): 'In festo toto Duplici, sive de Tempore ... sive de Sanctis, ad primas Vesperas dicuntur hi Psalmi :
        # LAUDATE PUERI; LAUDATE DOMINUM OMNES; LAUDA ANIMA MEA; LAUDATE DOMINUM QUONIAM; LAUDA JERUSALEM; ut notatur in Psalterio pag. 145.
        # præterquam in festis Commemorationis Dominicæ Passionis, Quinque Vulnerum D. N. J. C. et Compassionis beatæ Mariæ Virginis'
        td = rk >= 4 and not re.search(r'Passiónis|Vúlnerum|Compassiónis', E['_title'])
        # § XXI n. 4 (pdf 54): 'In primis Vesperis Octavæ diei Officium fiet, sicut in aliis ejusdem Octavæ diebus, excepta Antiphona ad
        # Magnificat, quæ sumetur ex primis Vesperis festi' (§ XXII n. 1: the same in solemn Octaves): the feast's Vespers psalms
        od = E['_title'].startswith('Octava ') and E['_rank'] in ('Solemnis', 'Simplex')
        if E.get('_psalms_v1'): g = [[p_] for p_ in E['_psalms_v1']]; rows += psalm_rows(g, None, single=a) if a else psalm_rows(g, [None] * len(g))
        elif cn in ('apost', 'evang') or td: rows += psalm_rows(LP, None, single=a) if a else psalm_rows(LP, [None] * 5)
        elif od or (ps_from and rk >= 2):
            # § XV n. 1 (pdf 51): the Duplex 'in primis Vesperis ... habebit Antiphonam propriam, vel ex Communi desumptam, super quinque
            # Psalmos, (qui erunt de Feria currente, vel de festo præcedenti, vel de Octava, si infra eam celebretur)'
            src = E if od else ps_from
            if od: a = a or (g9(E, 'v2', 'ants') or [None])[0]
            g = [[p_] for p_ in (EYEPS9.get(src['_cn']) or (None, cres(src['_cn'])['v2']['ps']))[1]]
            rows += psalm_rows(g, None, single=a) if a else psalm_rows(g, [None] * len(g))
        elif rk >= 2: g, _ = P['VESP'][str(w)]; rows += psalm_rows(g, None, single=a) if a else psalm_rows(g, [None] * len(g))
        else: g, aa = P['VESP'][str(w)]; rows += psalm_rows(g, aa)
    else:
        a = (g9(E, 'v2', 'ants') or [None])[0]
        g = [[p_] for p_ in (E.get('_psalms_v2') or (EYEPS9.get(cn) or (None, cres(cn)['v2']['ps']))[1])]     # psalms printed in the feast (Transfiguration ij. Vesperæ, vol. 2 p. 668-670: 109, 110, 111, 112, 116)
        rows += psalm_rows(g, None, single=a) if a else psalm_rows(g, [None] * len(g))
    if split:
        E = split; which = 1; NMT[0] = E['_title']
        rows.append(note9('A capítulo de sequénti: %s.' % E['_title'].rstrip('.')))
    sec = 'v1' if which == 1 else 'v2'
    cap = capres9(E, sec); vr = vrres9(E, sec) if which == 2 else g9(E, 'v1', 'vr')
    rs = g9(E, 'v1', 'resp') if which == 1 and E['_rk'] >= 3 and not (E['_title'].startswith('Octava ') and E['_rank'] in ('Solemnis', 'Simplex')) else None      # the eve of an octave day: 'Capitulum, Hymnus, ℣. Antiphona ad
    # Magnificat et Oratio ut in j. Vesperis Festi' (vol. 2 p. 750, pdf 832; vol. 1 p. 729, pdf 815), no Responsory: § XXI n. 4 'sicut in aliis ejusdem Octavæ diebus'; Ordos 1884, 1890, 1913, 1916: 'a cap. (sine R.)'
    rows.append(capblk9(cap, hyres9(E, sec, d), vr, resp=rs))
    pr_ = (PFIX.get(re.sub(r'\s*\(translatum\)', '', E['_title'])) or {}).get('v1.prosa') if which == 1 else None
    if pr_:      # the Purification (vol. 1 p. 875, pdf 961): 'Dum Virgo. Glória Patri et Fílio et Spirítui sancto. Omissa resumptione, statim dicatur Prosa sequens: Invioláta ...'
        t_ = COMMON[rows[-1][0]]; a_, b_ = t_.split('\n\n<r>Hymnus</r>', 1)
        a_ = re.sub(r'\n<r>℣\.</r> Glória Patri[^\n]*$', '', a_)
        rows[-1] = P9('%s\n<r>℣.</r> Glória Patri, et Fílio, et Spirítui Sancto.\n\n<h>Prosa</h>\n<n>%s</n>\n%s\n\n<r>Hymnus</r>%s' % (a_, pr_[0], pr_[1], b_))
    rows.append(gospel_row('m', g9(E, sec, 'magn')))
    rows.append(orblk9((E.get('_v1oratio') if which == 1 else None) or E.get('oratio')))
    rows += comms
    rows.append(conclusio9(False))
    NMT[0] = nm0
    return rows
def comm_eye9(entries, hour):
    """commemorations from the eye files: the feast's own antiphon, versicle and prayer, else its Common's"""
    out = []
    for c in entries:
        if c.get('rank') in (None, ''): continue
        if c['title'].startswith('Anniversárium'):
            # an Anniversary of the dead of the Order is an Office of the Dead said besides the Office of the day, not a Memoria: the
            # Memoriae of Rubr. gen. § XXXII (vol. 1 pp. lx-lxij) do not include it, and the Ordo 1913 gives none (5 Sept., 10 Nov.:
            # 'In L. m. Ros.', 'In L ... m. SS. 4. Cor. et Theod.'; 'Omnia ut in Anniv. 4. Febr.')
            continue      # its Office stands after Compline: dead9
        if c.get('_vot'):      # a votive Office ends at None; when impeded, its Memoria (§ XXXII n. 7: at Lauds only, see VOTVESP9)
            if c['rank'] == 'Memoria' and (hour == 'Laudes' or VOTVESP9): out.append(votcomm9(c, hour))
            continue
        if c.get('_oct') and c['_oct']['base'].startswith('SS. Petri et Pauli Ap') and c.get('_d') and (c['_d'].month, c['_d'].day) == (6, 30) and ECAL.get(c['_d']) and ECAL[c['_d']][0]['title'].startswith('Commemorátio S. Pauli'):
            # 30 June: Lauds 'Fiat Memoria S. Petri', Vespers only of the octave day of S. John (vol. 2 pp. 560-562, pdf 642-644; Ordo 1913: 'In L. m. S. Petri et Bapt. — V. a cap. de sequ. m. praec. et oct. Bapt.')
            if hour == 'Laudes': m_ = R2_9['_octtempo']['S. Petri']; out.append(P9('\n'.join(['<h>Commemoratio</h>', '<n>S. Petri Apóstoli</n>', '<r>Ant.</r> ' + m_['laud'][0], VR(m_['laud'][1], 'la'), '<c>O</c>rémus.', cf9(m_['or']), '<r>℟.</r> Amen.'])))
            continue
        if c.get('_oct'): out.append(octcomm9(c, hour)); continue
        t = re.sub(r'\s*\(translatum\)', '', c['title']); X = PFIX.get(t) or {}
        at = mem_at9(c['title']); where = 'laud' if hour == 'Laudes' else 'v1' if c.get('_v1') else 'v2'     # § XII: mem_at9
        if at and where not in at: continue
        cn = feast_common(c['_d'], t)
        E = feast9(c['_d'], dict(fe=c, cn=cn, rk=RV.get(c['rank'] or '', 0))) if cn else {}
        if where == 'laud': a, v = g9(E, 'laud', 'bened'), vrres9(E, 'laud') if E else None
        elif where == 'v1': a, v = g9(E, 'v1', 'magn'), g9(E, 'v1', 'vr')
        else: a, v = g9(E, 'v2', 'magn'), vrres9(E, 'v2') if E else None
        # a feast that has a Memoria only, or an octave day, prints one antiphon and ℣. for each Hour (fix files: 'v1.ant', 'laud.ant', 'v2.ant' of such entries)
        lone_ = c['rank'] == 'Memoria' or t.startswith('Octava ')
        if lone_ and isinstance(X.get(where + '.ant'), str) and not X.get(where + ('.bened' if where == 'laud' else '.magn')): a = X[where + '.ant']
        if isinstance(X.get(where + '.vr'), list): v = X[where + '.vr']
        own_ = (E.get('_own') or set()) if E else set()
        ac_ = not (lone_ and X.get(where + '.ant')) and (where + ('.bened' if where == 'laud' else '.magn')) not in own_
        vc_ = not X.get(where + '.vr') and (where + '.vr') not in own_
        o = (X.get('v2.oratio') if where == 'v2' else None) or X.get('oratio') or (E.get('oratio') if E else None)
        f = lambda x: NM.fill(x, t) if isinstance(x, str) else ([NM.fill(y, t) for y in x] if isinstance(x, list) else x)
        a, v, o = f(a), f(v), f(o)
        L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % c['title'], '<r>Ant.</r> %s' % a if a else ph9('Antiphona'), VR(v, 'la') if isinstance(v, list) else ph9('Versus')]
        L_ += ['<c>O</c>rémus.', cf9(re.sub(r'\s*℟\. Amen\.$', '', o)), '<r>℟.</r> Amen.'] if o else [ph9('Oratio')]
        out.append(P9('\n'.join(L_)))
        if a and isinstance(v, list): MEMTAG9[out[-1][0]] = (KIND9.get(cn), ac_, vc_, t, E.get('_tp') if E else None, where)
    return out
MEMTAG9 = {}      # block id of a Memoria -> (kind of Saint, antiphon from the Common?, ℣. from the Common?, title, Paschal time?)
KIND9 = {'conf': 'conf', 'conf_pont': 'conf', 'doct': 'conf', 'abb': 'conf', 'mart': 'mart', 'mart_pont': 'mart', 'mm': 'mm', 'virg': 'virg', 'virg_mart': 'virg', 'mart_fem': 'virg'}
KINDC9 = {'conf': 'Commune unius Confessoris Pontificis', 'mart': 'Commune unius Martyris Pontificis', 'mm': 'Commune plurimorum Martyrum', 'virg': 'Commune unius Virginis Martyris'}
def memseq9(kind, sec):
    """the antiphons and ℣℣. 'Si contingat fieri plures Memorias de aliis Confessoribus (Martyribus, Virginibus)' as the Commons print them under each
    Hour (vol. 1 pp. 39*, 46*, 48* one Martyr; 53*, 61*, 63*-64* several Martyrs; 68*, 75*-76*, 78* Confessors; 87*, 95*, 97*-98* Virgins; pdf 1345, 1352, 1354,
    1359, 1367, 1369-1370, 1374, 1381-1382, 1384, 1393, 1401, 1403-1404). In j. Vesperis: 'Pro j. Memoria ... ut ad Magnificat in ij. Vesperis; Pro ij. ...
    quæ est j. Laudum; Pro iij. ... quæ est iv. Laudum'; in Laudibus the ij., iij. and v. of Lauds; in ij. Vesperis 'ut ad Magnificat in j. Vesperis', 'ut infra, in
    Nocturno festi Trium Lectionum', the iv. of Lauds. The ℣℣.: at Vespers those of the Nocturns in order, at Lauds from the third (§ XXXII n. 6, p. lxj)"""
    C_ = _ce9(KINDC9[kind]); a5 = g9(C_, 'laud', 'ants') or [None] * 5; nv = g9(C_, 'mat', 'nvr') or [None] * 3
    tl = g9(C_, 'trium_lectionum', 'nant') or (g9(EYEC9.get(KINDC9[kind]) or {}, 'trium_lectionum', 'nant'))
    if sec == 'laud': return [a5[1], a5[2], a5[4]], [nv[2], nv[1], nv[0]]
    if sec == 'v1': return [g9(C_, 'v2', 'magn'), a5[0], a5[3]], nv
    return [g9(C_, 'v1', 'magn'), tl, a5[3]], nv
def k22(a):
    """the beginning of an antiphon, without the Saint's name in it ('Conféssor Dómini N. astántem plebem')"""
    k = nb(re.split(r'\bN\.', a)[0])[:22]; return 'confessordomini' if k.startswith('confessordomini') else k
_TPC9 = ('Fíliæ Jerúsalem', 'Lux perpétua lucébit', 'In civitáte Dómini')
def memrota9(rows, sec, d=None):
    """§ XXXII n. 6 (vol. 1 p. lxj, pdf 67): 'Si contigerit eodem die plures seorsim Memorias fieri, vel Martyrum vel Confessorum, vel Virginum etc. et Officium
    illius diei ex Communi desumatur, tunc ...' (memseq9). rows: the Hour; sec: 'laud', 'v1' or 'v2' (which Vespers they are). A Memoria with an antiphon or
    ℣. of its own keeps it; one from the Common takes the next of the Common's list when the Office, or a Memoria before it, has the same.
    In Paschaltide (vol. 1 p. 125*, pdf 1431): 'Quod si contingat eodem die fieri Officium de uno vel pluribus Martyribus, aut de uno Confessore, et fieri Memoriam de alio vel
    aliis Martyribus, aut de alio Confessore, ad Magnificat et ad Benedictus dicantur Antiphonæ de Communi Temporis Paschalis; ad Memoriam vero dicantur Antiphonæ de Communi
    alterius Temporis, cum Allelúia' (so § XXXII n. 6: 'prima Memoria ... per Antiphonas ad Magnificat et Benedictus de Communi extra tempus Paschale cum ALLELUIA')"""
    out = list(rows); used, usedv, cnt, memv = set(), set(), {}, set(); tpo = False
    if d:
        x_ = d + datetime.timedelta(days=1) if sec == 'v1' else d; F_ = feast_day(x_) if not hard_proper(x_) else None
        tpo = bool(F_ and KIND9.get(feast_common(x_, re.sub(r'\s*\(translatum\)', '', F_['fe']['title']))) in ('conf', 'mart', 'mm'))
    for i, r in enumerate(out):
        t = COMMON.get(r[0], '')
        if re.match(r'<h>Canticum: (Benedictus|Magnificat)', t):
            m = re.search(r'<r>Ant\.</r> (.+)', t)
            if m: used.add(k22(m.group(1))); tpo = tpo and m.group(1).startswith(_TPC9)
        elif t.startswith('<h>Capitulum') and '℣' in t:
            m = re.findall(r'^<r>℣\.</r> (.+)$', t, re.M)
            if m: usedv.add(nb(m[-1])[:22])
        tag = MEMTAG9.get(r[0])
        if tag and tag[4] and tag[1] and tag[0] in ('conf', 'mart', 'mm') and tpo:
            t = COMMON[r[0]]; w_ = tag[5]; C_ = _ce9(KINDC9[tag[0]]); a = g9(C_, w_, 'bened' if w_ == 'laud' else 'magn'); m = re.search(r'<r>Ant\.</r> (.+)', t)
            if a and m.group(1).startswith(_TPC9):
                if k22(a) in used: a = next((x for x in memseq9(tag[0], w_)[0] if x and k22(x) not in used), a)
                used.add(k22(a)); out[i] = P9(t[:m.start(1)] + alla9(NM.fill(a, tag[3])) + t[m.end(1):])
        if not tag or not tag[0] or tag[4]:
            if t.startswith('<h>Commemoratio') or t.startswith('<h>Memoria'):      # an octave's Memoria keeps its own pieces; a Memoria from the Common after it does not say the same again
                t = COMMON[out[i][0]]; m = re.search(r'<r>Ant\.</r> (.+)', t); v = re.search(r'<r>℣\.</r> (.+)\n<r>℟\.</r> (.+)', t)
                if v and tag and tag[0] in KINDC9 and nb(v.group(1))[:22] in memv:      # Paschaltide: 'Versiculus vero desumatur ex Communi alterius Temporis, addito Allelúia' (vol. 1 p. 125*), and there 'Versiculi autem hoc ordine dicantur' (pp. 39*, 48* ...)
                    q = next((x for x in memseq9(tag[0], sec)[1] if x and nb(x[0])[:22] not in memv), None)
                    if q: t = t[:v.start()] + '<r>℣.</r> %s\n<r>℟.</r> %s' % (alla9(q[0]), alla9(q[1])) + t[v.end():]; out[i] = P9(t); v = re.search(r'<r>℣\.</r> (.+)', t)
                if v: memv.add(nb(v.group(1))[:22])
                if m: used.add(k22(m.group(1)))
                if v: usedv.add(nb(v.group(1))[:22])
            continue
        kind, ac, vc, title_, *_ = tag; m = re.search(r'<r>Ant\.</r> (.+)\n<r>℣\.</r> (.+)\n<r>℟\.</r> (.+)', t)
        if not m: continue
        A_, V_ = memseq9(kind, sec); a, v = m.group(1), (m.group(2), m.group(3)); n = cnt.get(kind, 0)
        if ac and k22(a) in used:
            q = next((x for x in A_[n:] + A_[:n] if x and k22(x) not in used), None)
            if q: a = NM.fill(q, title_)
        if vc:      # at Lauds the Common's own ℣. for the first when nothing before it has it; else the list
            if sec == 'laud':
                if nb(v[0])[:22] in usedv: v = tuple(next((x for x in V_ if x and nb(x[0])[:22] not in usedv), v))
            elif n < 3 and V_[n]:
                v = tuple(V_[n])
                if n and nb(v[0])[:22] in usedv: v = tuple(next((x for x in V_ if x and nb(x[0])[:22] not in usedv), v))
        cnt[kind] = n + 1; used.add(k22(a)); usedv.add(nb(v[0])[:22])
        t2 = t[:m.start()] + '<r>Ant.</r> %s\n<r>℣.</r> %s\n<r>℟.</r> %s' % (a, v[0], v[1]) + t[m.end():]
        if t2 != t: out[i] = P9(t2)
    return out

# ---- concurrence of Vespers by the 1909 Rubricae generales (vol. 1 pdf 42-62), checked against the Ordo O.P. 1913 ----
def sunmem9(dsun, where):
    """the Sunday's Memoria. Rubr. gen. § XXXII n. 1 (vol. 1 pdf 66): 'Per totum annum, cum de Dominica non agitur, Sabbato
    præcedenti in Vesperis, et ipsa die in Laudibus, et in secundis Vesperis, fiat illius Memoria'. where = 'v1' (on the
    Saturday evening), 'laud' or 'v2'. Its antiphon is the Sunday's own Magnificat / Benedictus antiphon, its versicle that of
    the Hour, its prayer the Sunday's; a piece not in the files read by eye stays 'in præparatione'."""
    s, wk, n, prop = season(dsun)
    if (dsun - easter(dsun.year)).days == 42:      # vol. 1 pp. 548-549 (pdf 634-635), and p. 547 (pdf 633): 'In Vesperis [of the Saturday] nihil fiat de Dominica' (Ordo 1913, 3-4 May)
        q_ = R2_9['_octtempo']['dom'] if where != 'v1' else None
        return [P9('<h>Commemoratio</h>\n<n>Dominica infra Octavam Ascensiónis</n>\n<r>Ant.</r> %s\n%s\n<c>O</c>rémus.\n%s\n<r>℟.</r> Amen.' % (q_['laud' if where == 'laud' else 'v2'][0], VR(q_['laud' if where == 'laud' else 'v2'][1], 'la'), cf9(q_['or'])))] if q_ else []
    if prop or s in ('nat', 'tri', 'pent'): return []
    t = title(dsun, s, wk, n)
    if where == 'v1':
        V = sat_v1_9(dsun - datetime.timedelta(days=1)); cap = sv(P['CAP']['vesp_sat'], s)
        a = res9(V.get('magn'), 'ant'); v = res9(V.get('vr'), 'vr') if V.get('vr') else (tuple(cap[3:5]) if cap else None); X = ov9(dsun, True); o = res9(X.get('oratio'), 'or') or res9(V.get('_oratio'), 'or') or week_oratio(dsun, s)      # the prayer of the Sunday itself, also where a Sunday after the Epiphany is resumed (31 Oct., 14 Nov. 2027: vol. 2 pdf 440-441)
    elif where == 'laud':
        X = ov9(dsun, True); La = X.get('laud') or {}; cap = sv(P['CAP']['laud_sun'], s)
        a = res9(La.get('bened'), 'ant') or TP(dsun, 'bened'); v = res9(La.get('vr'), 'vr') if La.get('vr') else (tuple(cap[3:5]) if cap else None)
        o = res9(La.get('oratio') or X.get('oratio'), 'or') if (La.get('oratio') or X.get('oratio')) else (TP(dsun, 'oratio_laudes') or week_oratio(dsun, s))
    else:
        X = ov9(dsun, True); V = X.get('v2') or {}; cap = sv(P['CAP']['vesp_sun'], s)
        a = res9(V.get('magn'), 'ant') or TP(dsun, 'magn'); v = res9(V.get('vr'), 'vr') if V.get('vr') else (tuple(cap[3:5]) if cap else None)
        o = res9(V.get('oratio') or X.get('oratio'), 'or') if (V.get('oratio') or X.get('oratio')) else (TP(dsun, 'oratio_vesp') or week_oratio(dsun, s))
    L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % t, '<r>Ant.</r> %s' % a if a else ph9('Antiphona'), VR(list(v), 'la') if v else ph9('Versus')]
    L_ += ['<c>O</c>rémus.', cf9(re.sub(r'\s*℟\. Amen\.$', '', o)), '<r>℟.</r> Amen.'] if o else [ph9('Oratio')]
    return [P9('\n'.join(L_))]
def omitsun9(y):
    """{day: key} of the Sundays after the octave of the Epiphany that the year neither keeps nor resumes after the 21st Sunday after the octave of Trinity.
    'Si autem in toto isto Tempore tot non supersint Dominicæ ut in illis possint resumi Officia earum omnium Dominicarum, quæ post Octavam Epiphaniæ omissæ
    fuerant; tunc Feria vj. aut alia vacante Hebdomadæ ante Septuagesimam, legantur Oratio, Homilia et Añæ ad Benedictus et Magnificat Dominicæ quæ non potest
    resumi. Si tamen in casibus prædictis non erit aliqua Feria vacans ... tunc Feria minoris solemnitatis festo occupata infra Hebdomadam ante Septuagesimam,
    fiat Memoria Dominicæ ... per Añas ad Benedictus et Magnificat et Orationem illius Dominicæ proprias' (vol. 1 pp. 289-290, pdf 375-376; § XXXII n. 1,
    p. lx; Ordo 1913, 13 Jan.: 'In L. m. Dom. I. p. O. E. quae resumi non potest'). Of two feasts of one rite the day of a Beatus is the less solemn"""
    E_ = easter(y); one = datetime.timedelta(days=1); sept = E_ - 63 * one
    h = datetime.date(y, 1, 14); h += datetime.timedelta(days=(6 - h.weekday()) % 7); kept = max(0, (sept - h).days // 7)
    places = max(0, ((adv1(y) - 7 * one) - (E_ + 70 * one)).days // 7 + 1 - 22)      # the Sundays beyond 22 after the octave of Trinity
    lost = list(range(kept + 1, 6))[:max(0, 5 - kept - places)]
    days = [sept - k * one for k in range(1, 7)][::-1]; days = [x for x in days if x > datetime.date(y, 1, 12)]
    def rank_(x):
        c = next((c for c in ECAL.get(x, []) if RV.get(c['rank'] or '', 0) >= 1 and not c.get('_vot')), None)
        return (CLS9.get(c['rank'], 0), 0 if c['title'].startswith(('B. ', 'BB. ')) else 1) if c else (0, 0)
    out = {}
    for n in lost:
        free = [x for x in days if x not in out]
        if free: out[min(free, key=rank_)] = n
    return out
_OS9 = {}
def supsun9(d, where):
    """the Memoria of omitsun9 at Lauds ('laud') and Vespers ('v2')"""
    if season(d)[0] not in ('pe', 'nat') or d.month != 1: return []
    if d.year not in _OS9: _OS9[d.year] = omitsun9(d.year)
    n = _OS9[d.year].get(d)
    if not n: return []
    X = VT9.get('pe%d-0' % n) or {}; cap = sv(P['CAP']['laud_sun' if where == 'laud' else 'vesp_sun'], 'pe')
    a = res9(g9(X, where, 'bened' if where == 'laud' else 'magn'), 'ant'); v = tuple(cap[3:5]) if cap else None; o = res9(X.get('oratio'), 'or')
    L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % title(datetime.date(2001, 1, 7), 'pe', 'post Octavam Epiphaniæ', n), '<r>Ant.</r> %s' % a if a else ph9('Antiphona'), VR(list(v), 'la') if v else ph9('Versus')]
    L_ += ['<c>O</c>rémus.', cf9(re.sub(r'\s*℟\. Amen\.$', '', o)), '<r>℟.</r> Amen.'] if o else [ph9('Oratio')]
    return [P9('\n'.join(L_))]
# § XXV n. 4 (pdf 60): these 'semper habebunt duas integras Vesperas, sive ante, sive post quæcumque festa ordinaria, etiam Ordinis
# nostri' (Epiphany ... Rosary; S. Thomas Aquinas, S. Joseph, B. Dominic, All Saints); n. 8 (pdf 61): 'Omnia festa beatæ Mariæ, quæ
# sub ritu Totius Duplicis celebrabuntur, habebunt semper duas integras Vesperas ... Excipiuntur etiam festa purissimi Cordis B. M.
# Virginis, beatæ Mariæ de Monte Carmelo, et beatæ Mariæ de Mercede, si concurrerint cum festis Apostolorum, aut Sanctorum Ordinis
# nostri'; n. 5-6 (pdf 60-61): the Apostles and the Saints of the Order (not their Translations or Commemorations, nor the Beati)
# have both Vespers against any ordinary Totum Duplex; the Saints of the Order yield to the Apostles and to the feasts of n. 4.
XN4_9 = re.compile(r'Epiphan|Ascénsio|Trinitát|Córporis Christi|Concéptio immaculáta|Purificátio|Annuntiátio|Assúmptio|Rosárii|Rosarii|^S\. Thomæ Aquinátis|^S\. Joseph Conf\. Sponsi|^S\. Domínici|^Festívitas Ómnium Sanctórum$')
XLOW9 = re.compile(r'purissimi Cordis|puríssimi Cordis|Monte Carmélo|Mercéde', re.I)
def xlevel9(t):
    t = re.sub(r'\s*\(translatum\)', '', t)
    if t.startswith('Patrocinium S. Joseph'): return 0       # not a feast of Our Lady (her name is in the title)
    if XN4_9.search(t): return 3
    if re.search(r'B\. Maríæ|B\. Mariæ|Beátæ Maríæ|B\. M\. V|Domus Lauretánæ', t) and not re.match(r'^(S|SS|B|BB)\. ', t): return 0.9 if XLOW9.search(t) else 3   # Joseph 10 Dec 2026: the Translation of the Holy House of Loreto is a feast of Our Lady (n. 8)
    # Joseph 10 Dec 2026 (ruling 8): n. 5 'festa Apostolorum' include the Conversion and the Commemoration of St Paul, and the
    # Saints of the Order the Stigmata of St Francis; NOT the Chair of St Peter
    if re.match(r'^(Convérsio S\. Pauli|Commemorátio S\. Pauli)', t): return 2
    if re.match(r'^Impréssio Stigmatum S\. Francísci', t): return 1
    if re.match(r'^(Translátio|Commemorátio|Convérsio|Cáthedra|Impréssio)', t): return 0
    if re.search(r'Ap[óo]stol', t) and re.match(r'^SS?\. ', t): return 2
    if re.match(r'^SS?\. ', t) and 'O.P.' in t: return 1
    return 0
CLS9 = {'Totum Duplex': 4, 'Solemnis': 3.5, 'Duplex': 3, 'Semiduplex': 2, 'Simplex': 2, 'Tres Lectiones': 1, 'Infra Octavam Solemnem': 2.5, 'Infra Octavam Simplicem': 1.5}   # 'Solemnis' = the day octave of a solemn Octave
def animarum9(x):
    """2 November, the Commemoration of All the Faithful Departed (calendar 1909: 'Novem Lectiones'; Rubr. gen. § I n. 3, pdf 42:
    'præterquam in triduo ante Pascha, et in die Animarum'; Ordo 1913, 3 Nov: 'COMM. OO. FID. DEFUNCT. — N. (9. Lect.)')"""
    return any(c['title'].startswith('Commemorátio Ómnium Fidélium Defunctórum') for c in ECAL.get(x, [])[:1])
_OF9 = {}
def off9(x):
    """the Office of a day for concurrence: dict(kind='feast'|'sun'|'fer'|'other', cls, lvl, F)"""
    if x in _OF9: return _OF9[x]
    s, wk, n, prop = season(x); w = (x.weekday() + 1) % 7
    r = {'kind': 'other'}
    if animarum9(x): pass
    # the Vigil of Christmas has no I Vespers: its page begins 'AD MATUTINUM' (vol. 1 p. 195, pdf 281); for the concurrence it is a feria of
    # Advent. A Duplex on 23 Dec. keeps its II Vespers with the feria's Memoria (§ XV with § XIV; § XXXII nn. 2-3, vol. 1 pdf 66; Ordo 1913,
    # 23 Dec.: 'In V. m. sequ. (Ana: O Emanuel)')
    elif key9(x) == 'nat-1224': r = {'kind': 'fer'}
    elif not hard_proper(x) and not (prop and s in ('nat', 'tri') and not (s == 'nat' and x.month == 1 and x.day == 11)):     # B. Gundisalvi on 11 Jan (hard_proper)
        F = feast_day(x)
        if F: r = {'kind': 'feast', 'cls': CLS9.get(F['fe']['rank'], 0), 'lvl': xlevel9(F['fe']['title']), 'F': F, 'oct': F.get('oct')}
        elif not prop and not feastwins9(x): r = {'kind': 'sun' if w == 0 else 'fer'}
    _OF9[x] = r; return r
def _cls9(x):
    o = off9(x); return o['cls'] if o['kind'] == 'feast' else (3 if o['kind'] == 'sun' else 0)
_VP9 = {}
def vpair9(d):
    """how the Vespers of day d are shared with day d+1 (§ XXV, pdf 60-62): 'v1' (I Vespers of the next, Memoria of today),
    'v2' (II Vespers of today, Memoria of the next), 'split' (a Capitulo de sequenti, Memoria of today), 'v2s' (the Sunday's
    II Vespers with a Memoria of the next), or None (left as built before: the Proper of Time, feasts with no Office yet)"""
    if d in _VP9: return _VP9[d]
    dn = d + datetime.timedelta(days=1); A, B = off9(d), off9(dn); r = None
    ka, kb = A['kind'], B['kind']
    OA, OB = A.get('oct'), B.get('oct')
    sod = ka == 'feast' and A['F']['fe']['title'].startswith('Octava ') and A['F']['fe']['rank'] == 'Simplex'
    if OA and OB and OA['base'] == OB['base']: r = 'oct'      # two days of one octave: its Vespers ('Reliqua omnia sicut in principali festo', § XXI n. 3)
    # § XXI n. 8 (vol. 1 pdf 54): 'In Sabbatis infra has Octavas, aut in die Octava, Officium Dominicæ incipiet a Capitulo; Psalmi autem
    # et Antiphona erunt de Octava, et fiet Memoria ipsius post MAGNIFICAT'; § XXII n. 4-5 (pdf 55) the same for a solemn Octave in
    # Advent and from Septuagesima ('Officium Dominicæ incipiat in Sabbato præcedenti a Capitulo')
    elif (OA or sod) and kb == 'sun': r = 'splitsun'
    # § XXV n. 15 (vol. 1 pdf 62-63): 'Cum festum Simplex celebratur in Sabbato, in secundis Vesperis incipiet Officium Dominicæ a Capitulo;
    # Psalmi vero et Antiphona erunt festi Simplicis. Quod si habuerit primas Vesperas Feria sexta impeditas, in Sabbato habebit secundas
    # integras, cum Memoria Dominicæ.'
    elif ka == 'feast' and A['F']['fe']['rank'] == 'Simplex' and kb == 'sun':
        # '... Si tamen Responsorium Historiæ fuerit dicendum, tunc Psalmi et Antiphona erunt festi Simplicis; Capitulum vero, et reliqua erunt de Dominica'
        r = 'splitsun' if vpair9(d - datetime.timedelta(days=1)) in ('v1', 'split') or sat_v1_9(d).get('resp') else 'v2'
    # § XXII n. 10 (pdf 56): 'Quando infra Octavas Solemnes celebratur de festo Duplici (et idem de Octava, aut festo Simplici) in
    # primis Vesperis incipiat Officium a Capitulo : Psalmi autem, et Antiphonæ erunt de Octava, si illa die Officium fieret de Octava'
    elif OA and OA['kind'] == 'sol' and kb == 'feast' and not OB and B['cls'] in (2, 3): r = 'split'
    # § XIV n. 1 (pdf 50): 'Officium festi Simplicis, nisi a majori festo præcedenti impediatur, a Capitulo in primis Vesperis inchoetur :
    # Psalmi autem cum suis Antiphonis erunt de Feria currente; vel si infra aliquas Octavas celebretur, Psalmi et Antiphonæ erunt de Octava'
    elif OA and kb == 'feast' and not OB and B['cls'] == 2 and not B['F']['fe']['title'].startswith('Octava '): r = 'split'
    # B. Gundisalvi within the Epiphany octave (vol. 1 p. 812: 'AD II. VESPERAS ... Memoria de Octava Epiphaniæ'): his II Vespers, the next day being of the octave
    elif ka == 'feast' and kb == 'other' and key9(dn) in OCTEP9 and (PFIX.get(re.sub(r'\s*\(translatum\)', '', A['F']['fe']['title'])) or {}).get('commem'): r = 'v2'
    elif 'other' in (ka, kb): r = None
    elif ka == 'fer': r = 'v1' if kb == 'feast' else None
    elif ka == 'sun':
        # § III n. 1 (pdf 42): the Sunday 'festis Duplicibus æquipolleat'; § XXV n. 12 (pdf 62): 'Si vero festum Dominicæ successerit,
        # Officium Duplicis incipiet a Capitulo'; n. 2: the greater feast (Totum Duplex) has both Vespers (Ordo 1913: 23 Feb, Dom. III
        # Quadr. 'V. de sequ.' S. Matthias; 9 Feb, Dom. I Quadr. 'V. a cap. de sequ.' S. Scholastica, Duplex); n. 15: 'Si tandem Officio
        # Dominicæ successerit festum Simplex, in primis Vesperis solam Memoriam habebit'; § XIII n. 5 (pdf 49): a feast of three
        # lessons on the Monday 'in primis Vesperis habebit tantum Memoriam'
        if kb == 'feast': r = {4: 'v1', 3: 'split'}.get(B['cls'], 'v2s')
    elif ka == 'feast':
        ca = A['cls']
        if ca == 1: r = 'v1' if kb == 'feast' else None      # § XIII n. 1: the Office of three lessons 'terminabitur in Nona'
        elif kb == 'sun': r = 'v2' if ca >= 3 else None       # § XXV n. 12: 'Si festum Duplex, vel majus in quocumque Sabbato celebretur, integras Vesperas habebit in ipso Sabbato cum Memoria Dominicæ, etiamsi Dominica non sit habitura secundas Vesperas'
        elif kb == 'fer': r = 'v2'
        else:
            cb = B['cls']
            if cb == 1: r = 'v2'
            # § XXII n. 10 (pdf 56): 'Si vero festum Duplex ... occurrerint ante diem Octavam, Officium diei Octavæ Solemnis incipiet a
            # Capitulo: si autem post diem Octavam, in primis Vesperis solam habebunt Memoriam' (Ordo 1913, 7 Nov: 'V. a cap. de sequ.')
            elif ca == 3 and cb == 3.5: r = 'split'
            elif ca == 4 and cb == 4:
                la, lb = A['lvl'], B['lvl']
                if lb > la: r = 'v1'
                elif la > lb: r = 'v2'
                # '... ita tamen, quod quodlibet festum Totum Duplex debet ad minus unas integras Vesperas habere' (§ XXV n. 3, pdf 60): when the second loses its own second
                # Vespers to a greater feast, it has its first (S. Catherine of Siena between S. Peter Martyr and the Apostles Philip and James; Ordo 1913, 29 Apr.: 'V. de sequ. m. praec.')
                elif la in (1, 2) and vpair9(dn) in ('v1', 'split'): r = 'v1'
                elif la > 0: r = 'v2'     # both privileged with two integral Vespers: the first keeps them (§ XXV n. 3; Joseph 10 Dec 2026, ruling 7)
                else:   # § XXV n. 3: 'primum duas integras Vesperas habebit, secundum vero solam Memoriam in primis Vesperis ... ita tamen, quod quodlibet festum Totum Duplex debet ad minus unas integras Vesperas habere'
                    r = 'v1' if vpair9(dn) in ('v1', 'split') else 'v2'
            elif ca != cb: r = 'v2' if ca > cb else 'v1'     # n. 2 (the greater has both Vespers), n. 13 (Duplex after Simplex)
            else: r = _chain9(d)
    _VP9[d] = r; return r
def _chain9(d):
    """two or more Duplex (or Simplex) feasts in a row: § XXV n. 10 (pdf 61-62) and n. 14"""
    c = _cls9(d); one = datetime.timedelta(days=1)
    r0 = d
    while off9(r0 - one)['kind'] == 'feast' and _cls9(r0 - one) == c: r0 -= one
    r1 = d + one
    while off9(r1 + one)['kind'] == 'feast' and _cls9(r1 + one) == c: r1 += one
    k = (r1 - r0).days + 1
    nxt = off9(r1 + one)
    ii_imp = nxt['kind'] == 'feast' and nxt['cls'] > c and nxt['cls'] != 3.5   # the last one's II Vespers taken by a greater feast (a Sunday does not: n. 12; a solemn octave day only 'a Capitulo': § XXII n. 10, Ordo 1913 4-7 Nov)
    if k == 2:
        # 'Si festum Duplex post aliud Duplex evenerit, et primum non habuit primas Vesperas impeditas, in secundis Psalmi et Antiphona
        # erunt primi festi, et incipiet Officium secundi Duplicis a Capitulo cum Memoria primi : si tamen secundum similiter secundas suas
        # Vesperas impeditas non habeat. Idem fiet, cum primum habuit primas Vesperas impeditas, et sequens habiturum est secundas a majori
        # solemnitate etiam impeditas. Quod si primum festum Duplex habuit impeditas primas Vesperas, et sequens non habet impeditas
        # secundas; primo Duplici debentur secundæ Vesperæ cum Memoria secundi ... si primum Duplex non habuit primas Vesperas impeditas,
        # et sequens secundas impeditas habuerit : primum Duplex solum habebit Memoriam in secundis Vesperis, quæ erunt integræ sequentis'
        i_imp = vpair9(d - one) != 'v1'
        return 'split' if i_imp == ii_imp else ('v2' if i_imp else 'v1')
    # 'In concurrentia tamen trium vel plurium festorum Duplicium immediate sibi succedentium, servetur quantum fieri potest, ut primum
    # Duplex utrasque Vesperas integras habeat ... et pariter alia sequentia habebunt integras secundas Vesperas. Si vero ultimum Duplex
    # habebit secundas Vesperas impeditas, primæ ejus Vesperæ erunt a Capitulo.' (Ordo 1913, 17-19 Feb: 'In V. m. sequ.', 'V. a cap. de
    # sequ.', 'V. de sequ.' Desponsatio)
    return 'split' if (d + one == r1 and ii_imp) else 'v2'
def cut_psalms9(rows):
    """the Incipit and psalms of a Vespers built over the psalter (up to the Chapter)"""
    for i, (la, _) in enumerate(rows):
        if i and re.match(r'<h>Capitulum', COMMON.get(la, '')): return rows[:i]
    return None
def feriamem9(d, where):
    """the feria's Memoria on a feast in Advent and Lent. Rubr. gen. § XXXII n. 2 (vol. 1 pdf 66): 'De Feria fiat quotidie Memoria
    in Adventu, et Quadragesima, et tribus diebus Rogationum, cum aliquod festum in iisdem contigerit celebrari' (Ordo 1913, Lent:
    'In L. m. fer.', 'In V. m. sequ. et fer.'); by § XXXIII n. 2 it follows the Memoriae of Duplex feasts and Octaves and goes before
    those of lesser feasts. Not on Sundays, nor at the Saturday's Vespers (the Vespers of the Sunday)."""
    s, wk, n, prop = season(d); w = (d.weekday() + 1) % 7
    # 'et tribus diebus Rogationum' (Ordo 1913, 28-29 Apr: 'In L. m. ... Rog.', 'V. de sequ. m. praec. et Rog.'); the Wednesday's
    # Vespers are the Ascension's (I Vespers, proper)
    rog = 36 <= (d - easter(d.year)).days <= 38
    if (s not in ('adv', 'cin', 'quad', 'pass') and not rog) or w == 0 or (where == 'v2' and w == 6): return []
    if s == 'pass' and (d - (easter(d.year) - datetime.timedelta(days=7))).days >= 0: return []
    X = ov9(d, True)
    if where == 'laud': S_ = X.get('laud') or {}; a = res9(S_.get('bened'), 'ant'); cap = sv(P['CAP']['laud_fer'], s)
    else: S_ = X.get('v2') or {}; a = res9(S_.get('magn'), 'ant'); cap = sv(P['CAP']['vesp_fer'], s)
    if where == 'v2' and '1217' <= d.strftime('%m%d') <= '1223': a = g9(VT9.get('adv-oant'), 'ants', str(d.day)) or a      # the antiphon O of the day (vol. 1 pp. 186-187, pdf 272-273; Ordo 1913, 23 Dec.: 'm. ... (Ana: O Emanuel)')
    if where == 'laud' and d.strftime('%m%d') == '1221' and any(c['title'].startswith('S. Thomæ Apóstoli') for c in ECAL.get(d, [])[:1]):
        # 'Ad Memoriam de Adventu, omissa Antiphona Feriæ currentis, dicitur sequens Aña. Nolíte timére: quinta enim die véniet ad vos Dóminus
        # noster. ... Si vero festum S. Thomæ transferatur, dimittatur Aña Nolíte timére., et dicatur Antiphona signata ad Benedictus Feriæ
        # currentis.' (vol. 1 p. 747, pdf 833; the same p. 188, pdf 274)
        a = 'Nolíte timére: quinta enim die véniet ad vos Dóminus noster.'
    if rog and (d - easter(d.year)).days < 38:      # Monday and Tuesday alike (vol. 1 pp. 534-535, pdf 620-621): Lauds 'Aña. Pétite, et dábitur vobis ... Oratio Præsta'; Vespers 'Aña. Omnis, qui petit, áccipit ... Oratio Deus, a quo bona cuncta procédunt'
        X3 = ov9(easter(d.year) + datetime.timedelta(days=36), True); a = res9((X3.get('laud') or {}).get('bened') if where == 'laud' else (X3.get('v2') or {}).get('magn'), 'ant')
        if a and (d - easter(d.year)).days == 37: a = a.replace('quærite, et', 'quærite et').replace('pulsáte, et', 'pulsáte et')      # as p. 535 prints them for the Tuesday
        S_ = dict(S_, oratio=X3.get('oratio') if where == 'laud' else (ent9(easter(d.year) + datetime.timedelta(days=35)) or {}).get('oratio'))
    v = res9(S_.get('vr'), 'vr') if S_.get('vr') else (tuple(cap[3:5]) if cap else None)
    o = res9(S_.get('oratio') or X.get('oratio'), 'or') if (S_.get('oratio') or X.get('oratio')) else week_oratio(d, s)
    L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % (title(d, s, wk, n) or 'De Feria'), '<r>Ant.</r> %s' % a if a else ph9('Antiphona'), VR(list(v), 'la') if v else ph9('Versus')]
    L_ += ['<c>O</c>rémus.', cf9(re.sub(r'\s*℟\. Amen\.$', '', o)), '<r>℟.</r> Amen.'] if o else [ph9('Oratio')]
    return [P9('\n'.join(L_))]
def nomem9(entries, TX):
    """without the octaves 'de sola Memoria' where the evening is of a Duplex or above: 'Dimittitur hæc Memoria, si in diebus infra Octavam occurrant festa
    Duplicia, et supra, aut Octavæ Solemnes, et supra' (§ XIX n. 2, vol. 1 pdf 53)"""
    if not TX or RV.get(TX['fe']['rank'] or '', 0) < 3: return entries
    return [c for c in entries if (c.get('_oct') or {}).get('kind') != 'mem']
def vesp_plan9(d, s, w, FX, H):
    """the Vespers of day d by vpair9; returns False when the plan leaves the day as built before"""
    r = vpair9(d)
    if r is None: return False
    dn = d + datetime.timedelta(days=1); TX = off9(dn).get('F'); wn = (dn.weekday() + 1) % 7
    sunA = w == 0; sunB = wn == 0 and off9(dn)['kind'] == 'sun'
    oth = others(d, FX['fe']['title'] if FX else '')
    if r == 'v1':
        v1mem_ = v1_memoriae(dn, TX['fe']['title'])
        hi, lo = hi_lo9(([dict(FX['fe'], _d=d)] if FX and FX['fe']['rank'] != 'Tres Lectiones' else []) + nomem9(oth, TX) + [c for c in v1mem_ if _mprio9(c) < 1]); v1mem_ = [c for c in v1mem_ if _mprio9(c) > 0]
        if re.match(r'Assúmptio|Ascénsio', TX['fe']['title']):     # § XXI n. 6 (pdf 54): 'in utrisque Vesperis et Laudibus festorum Ascensionis, et Assumptionis B. Mariæ : in quibus de Octavis Simplicibus nulla fit Memoria'
            hi = [c for c in hi if (c.get('_oct') or {}).get('kind') != 'simp']; lo = [c for c in lo if (c.get('_oct') or {}).get('kind') != 'simp']
        cm = comm_eye9(hi, 'Vespera') + (sunmem9(d, 'v2') if sunA else []) + lowmem9(lo + v1mem_, feriamem9(d, 'v2') + supsun9(d, 'v2'), 'Vespera')
        # § XXV n. 13 (pdf 62): 'Si festum Duplex post festum Simplex, vel infra Octavam, aut post Octavam diem Octavarum Simplicium
        # evenerit : in primis Vesperis Psalmi erunt de festo vel Octava Simplici; Antiphona, Capitulum, et quæ sequuntur, erunt de festo Duplici'
        H['Vespera'] = fvesp9(d, office_season(dn, season(dn)[0]), w, EX9(dn, TX), V1_9(TX), cm, ps_from=EX9(d, FX) if FX and (FX.get('oct') or FX['fe']['rank'] == 'Simplex') else None)
    elif r == 'v2':
        nx = [dict(TX['fe'], _d=dn, _v1=True, _next=True)] if TX and not (TX['fe']['rank'] == 'Tres Lectiones' and FX['fe']['rank'] in ('Duplex', 'Totum Duplex')) else []
        hi, lo = hi_lo9(nx + oth)
        sm = sunmem9(dn, 'v1') if sunB else (sunmem9(d, 'v2') if sunA else [])
        ownm_ = (PFIX.get(re.sub(r'\s*\(translatum\)', '', FX['fe']['title'])) or {}).get('commem')
        H['Vespera'] = fvesp9(d, office_season(d, s), w, EX9(d, FX), 2, [comm9(c) for c in comm_for9({'commem': ownm_}, 'v2', d)] + comm_eye9(hi, 'Vespera') + sm + lowmem9(lo, feriamem9(d, 'v2') + supsun9(d, 'v2'), 'Vespera'))
    elif r == 'split':
        if FX:
            hi, lo = hi_lo9([dict(FX['fe'], _d=d)] + nomem9(oth, TX))
            H['Vespera'] = fvesp9(d, office_season(d, s), w, EX9(d, FX), 2, comm_eye9(hi, 'Vespera') + (sunmem9(d, 'v2') if sunA else []) + lowmem9(lo, feriamem9(d, 'v2') + supsun9(d, 'v2'), 'Vespera'), split=EX9(dn, TX))
        else:       # the Sunday's psalms and antiphons, the Duplex from the Chapter, Memoria of the Sunday (§ XXV n. 12)
            ps = cut_psalms9(vespers(d, s, w))
            if not ps: return False
            body = fvesp9(d, office_season(dn, season(dn)[0]), w, EX9(dn, TX), V1_9(TX), sunmem9(d, 'v2') + comm_eye9(nomem9(oth, TX) + v1_memoriae(dn, TX['fe']['title']), 'Vespera'))
            k = next(i for i, (la, _) in enumerate(body) if i and re.match(r'<h>Capitulum', COMMON.get(la, '')))
            H['Vespera'] = ps + [note9('A capítulo de sequénti: %s.' % TX['fe']['title'].rstrip('.'))] + body[k:]
    elif r == 'oct':     # the Vespers of the octave, Memoria of the Sunday that follows within it (§ XXII n. 6: 'Dominica infra has Octavas solum habebit Memoriam')
        hi, lo = hi_lo9(oth)
        sm = sunmem9(dn, 'v1') if wn == 0 else []
        H['Vespera'] = fvesp9(d, office_season(d, s), w, EX9(d, FX), 2, comm_eye9(hi, 'Vespera') + sm + lowmem9(lo, feriamem9(d, 'v2') + supsun9(d, 'v2'), 'Vespera'))
    elif r == 'splitsun':     # § XXI n. 8: the octave's psalms and antiphon, the Sunday from the Chapter, Memoria of the octave
        V_ = fvesp9(d, office_season(d, s), w, EX9(d, FX), 2, [])
        k_ = next((i for i, (la, _) in enumerate(V_) if i and re.match(r'<h>Capitulum', COMMON.get(la, ''))), None)
        S_ = vespers(d, s, w); j_ = next((i for i, (la, _) in enumerate(S_) if i and re.match(r'<h>Capitulum', COMMON.get(la, ''))), None)
        if k_ is None or j_ is None: return False
        hi, lo = hi_lo9([dict(FX['fe'], _d=d)] + oth)
        H['Vespera'] = V_[:k_] + [note9('A capítulo de Dominica.')] + S_[j_:-1] + comm_eye9(hi + lo, 'Vespera') + S_[-1:]
    elif r == 'v2s':    # the Sunday's II Vespers with a Memoria of the following feast (§ XXV n. 15; § XIII n. 5)
        V = vespers(d, s, w)
        i_ = max(i for i, (la, _) in enumerate(V) if COMMON.get(la, '').startswith('<h>Oratio'))
        H['Vespera'] = V[:i_ + 1] + comm_eye9([dict(TX['fe'], _d=dn, _v1=True)], 'Vespera') + V[i_ + 1:]
    return True

# ---- the Office of Our Lady on Saturday ('In Sabbatis per annum. Officium B. Mariæ Virginis.', pp. 150*-158*) ----
SATB9 = (_EJ9.get('commons') or {}).get('Officium B. Mariæ Virginis in Sabbato') or {}
SOLOCT9 = []
for _l in open(os.path.join(HERE, 'calendar1909.txt'), encoding='utf-8'):
    _p = _l.rstrip('\n').split('|')
    if len(_p) >= 3 and not _l.startswith('#') and _p[1].startswith('Octava') and _p[2] == 'Solemnis': SOLOCT9.append(_p[0])
def in_solemn_oct9(d):
    """within a solemn Octave of the Sanctorale (the whole Office of the Octave is said)"""
    # 'ad Matutinum Dominicæ Palmarum omnino cesset qualiscumque Octava' (§ XXII n. 5, pdf 55): S. Joseph's, whose octave day would be 26 March (so the Preces
    # of Monday to Wednesday in Holy Week, vol. 1 pp. 420, 423, 426, pdf 506, 509, 512); the octave of a transferred feast goes with it (§ XXIV n. 10)
    if -7 <= (d - easter(d.year)).days < 7: return False
    return any(O['kind'] == 'sol' and 0 < (d - O['bd']).days < 7 for O in octaves9(d.year))
def ember_sat9(d):
    """the Ember Saturdays of Advent and September (those of Lent and Pentecost fall in excluded seasons)"""
    if d == adv1(d.year) + datetime.timedelta(days=20): return True
    x = datetime.date(d.year, 9, 14); wed = x + datetime.timedelta(days=(2 - x.weekday()) % 7 or 7)
    return d == wed + datetime.timedelta(days=3)
def sat_bvm9(d):
    """Rubr. Gen. § XVII n. 1 (1909 Breviary): the Office of Our Lady on every Saturday of the year, except in Lent, on the Ember
    days, within and on the Octaves of which the whole Office is said, on feasts Simplex and above, on Vigils with their own
    Mass, and when the Sunday's Historia or Homily can be read on no other day. Kept back, to be settled: a feast of three
    lessons on a Saturday stays as the build has it; Paschal time is not wired (no such Saturday falls in 2026-27)"""
    if d.weekday() != 5 or not SATB9 or hard_proper(d): return False
    if season(d)[0] not in ('adv', 'pe', 'sept', 'pt'): return False
    if ember_sat9(d) or in_solemn_oct9(d): return False
    for c in ECAL.get(d, []):     # a feast of three lessons yields: § XIII n. 6 (vol. 1 pdf 49-50) '... et Sabbatis, cum de B. Virgine agendum est' (its Memoria)
        if c['title'].startswith('Vigília') or (RV.get(c['rank'] or '', 0) >= 1 and c['rank'] != 'Tres Lectiones'): return False
    sun = d - datetime.timedelta(days=6)
    if day_rank(sun) not in (5, 2.5) and all(day_rank(sun + datetime.timedelta(days=i)) >= 1 for i in range(1, 6)): return False   # the impeded Sunday's Homily is read on the Saturday
    return True
def _satsec9(txt):
    """the seasonal parts of the Vespers or Lauds text: {season heading: {'ant', 'or'}} with the cross-references resolved"""
    out, cur = {}, None; lines = txt.split('\n')
    for i, l in enumerate(lines):
        l = l.strip()
        if re.fullmatch(r'[A-ZÆŒ ]+:', l): cur = l[:-1]; out[cur] = {}; continue
        if not cur: continue
        m = re.match(r'Ad (?:Benedictus|Magnificat) vel ad Memoriam in (?:Laudibus|Vesperis) Aña\. (.+)$', l)
        if m:
            a = m.group(1); m2 = re.match(r'(.+?\.) et Oratio (.+?\.),? ut supra', a)
            if m2: out[cur]['ant_inc'], out[cur]['or_inc'] = m2.group(1), m2.group(2)
            else: out[cur]['ant'] = a
            continue
        if l == 'Oratio.' and i + 1 < len(lines): out[cur]['or'] = lines[i + 1].strip(); continue
        m = re.match(r'Oratio (.+?\.),? ut supra', l)
        if m: out[cur]['or_inc'] = m.group(1)
    full_a = [v['ant'] for v in out.values() if v.get('ant')]; full_o = [v['or'] for v in out.values() if v.get('or')]
    def find(inc, pool):
        q = inc.rstrip('.').strip(); r = [x for x in pool if x.startswith(q)]
        return r[0] if len(set(r)) == 1 else None
    for v in out.values():
        if 'ant_inc' in v: v['ant'] = find(v['ant_inc'], full_a)
        if 'or_inc' in v: v['or'] = find(v['or_inc'], full_o)
    return out
def _satkey9(d):
    s = season(d)[0]
    if s == 'adv': return 'PER ADVENTUM'
    if s == 'pt': return 'AB OCTAVA TRINITATIS AD ADVENTUM'
    if s in ('pe', 'sept') and d < datetime.date(d.year, 2, 2): return 'AB OCTAVA EPIPHANIÆ AD FESTUM PURIFICATIONIS'
    return 'A FESTO PURIFICATIONIS AD RAMOS PALMARUM'
def _satbr9(t):
    """a short responsory printed 'A, * B. A. ℣. V. B. Glória. A.' -> [A, B, V, repeat after ℣., repeat after Glória]"""
    m = re.match(r'℟\. (.+?) \* (.+?\.) .+? ℣\. (.+?\.) (.+?\.) Glória\. (.+)$', t)
    return [m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)] if m else None
def _satmr9(t):
    """a Matins responsory '℟. j. A * B ℣. V — R. [Glória. G]' -> [A, B, [[V, R]], gloria]"""
    m = re.match(r'℟\. [ij]+\. (.+?) \* (.+?) ℣\. (.+?) — (.+?)(?: Glória\. (.+))?$', t)
    if not m: return None
    return [m.group(1), m.group(2), [[m.group(3), m.group(4)]], [None, m.group(5)] if m.group(5) else False]
def _satvr9(t):
    m = re.match(r'℣\.? (.+?) ℟\. (.+)$', t.strip()); return [m.group(1), m.group(2)] if m else None
def _sathour9(key):
    """{ant, cap, resp, vr} of a Little Hour as printed"""
    L_ = [l.strip() for l in (SATB9.get(key) or '').split('\n')]; X = {}
    for i, l in enumerate(L_):
        if l.startswith('Aña. '): X['ant'] = l[5:]
        elif re.match(r'Capitulum\. ', l) and i + 1 < len(L_): X['cap'] = [l[len('Capitulum. '):], L_[i + 1]]
        elif re.match(r'Capitulum Sicut cinnamómum', l): X['cap'] = SAT_CAP9
        elif l.startswith('℟. '): X['resp'] = _satbr9(l)
        elif l.startswith('℣'): X['vr'] = _satvr9(l)
    return X
def _satv1cap9():
    L_ = [l.strip() for l in (SATB9.get('v1') or '').split('\n')]
    i = next((k for k, l in enumerate(L_) if l.startswith('Capitulum. ')), None)
    return [L_[i][len('Capitulum. '):], L_[i + 1]] if i is not None else None
SAT_CAP9 = _satv1cap9() if SATB9 else None
def _satdox9():
    t = HYMC9.get('Meménto salútis Auctor'); return _st9(t)[-2:] if t else None
def satbvm9(d, s, w, H):
    """the Hours of the Saturday Office of Our Lady, Matins to None (Vespers and Compline of Saturday are of the Sunday)"""
    title = 'Officium B. Mariæ Virginis in Sabbato'; sec = _satkey9(d)
    LA = _satsec9(SATB9.get('laud') or '').get(sec) or {}
    def sept(a): return re.sub(r',\s*allelúia(?=\.$)', '', a) if a and s == 'sept' else a     # '¶ Infra Septuagesimam omittitur Allelúia.'
    M = SATB9.get('mat') or ''
    g = lambda rx, t=M: (re.search(rx, t, re.M) or [None, None])[1]
    invit = g(r'^Invitatorium\. (.+)$'); nant = g(r'^Super Psalmos sola Aña\. (.+)$')
    nvr = _satvr9(g(r'^(℣\. Speciósa.+)$') or ''); al = _satvr9((g(r'^Ante Laudes (℣\..+)$') or ''))
    resps = [_satmr9(l) for l in M.split('\n') if re.match(r'℟\. [ij]+\. ', l)]
    grad = g(r'^(¶ Quando fit Officium B\. Virginis in Sabbato.+)$', SATB9.get('compline') or '')
    dox = _satdox9(); oratio = LA.get('or')
    out = {}
    # Matins
    rows = ([note9(grad[2:])] if grad else []) + [antemat9(), lib_row('mat_incipit', lambda t, l: laus(t, l, s))]
    rows.append(lat9(invit_row(invit, 9)) if invit else P9('<h>Invitatorium</h>\n' + ph9('Invitatorium')))
    rows.append(hyrow9(hyc9('Quem terra, pontus, æthera', d, title)))
    allps = [8, 18, 23, 44, 45, 86, 95, 96, 97]     # 'Psalmus Dómine Dóminus noster. cum octo ceteris, ut in Festis beatæ Mariæ V.'
    rows += ps_rows9([[p_] for p_ in allps], None, ('In Nocturno', 'Nocturn'), single=nant) if nant else ps_rows9([[p_] for p_ in allps], [None] + [False] * 8, ('In Nocturno', 'Nocturn'))
    rows.append(P9(vr9(nvr) if nvr else ph9('Versus')))
    rows.append(put('<n>Pater noster secreto.</n>', '<n>Our Father silently.</n>'))
    for rx in (r'^(Benedictio Oret voce pia\..+)$', r'^(Prima et secunda Lectio de Feria currente.+)$'):
        x = g(rx)
        if x: rows.append(note9(x))
    fer = {}
    for r in matins(d, s, w):
        m = re.match(r'<h>Lectio (i|ii)</h>\n', COMMON[r[0]])
        if m: fer[m.group(1)] = COMMON[r[0]]
    for n in (1, 2):
        la = fer.get(ROMN[n]); body = None
        if la:
            body = re.split(r'\n+<h>Responsorium', la)[0].split('\n')[1:]
            body = [x for x in body if not re.match(r'(⟦[ca]⟧)?<r>℣\.</r> Jube (domne|Dómine)|<r>Benedictio\.</r>|<r>℟\.</r> Amen\.$', x)]
        L_ = ['<h>Lectio %s</h>' % ROMN[n], *JUBE9, ph9('Benedictio')]
        L_ += body if body else [ph9('Lectio'), 'Tu autem, Dómine, miserére nostri.\n<r>℟.</r> Deo grátias.']
        L_ += ['', '<h>Responsorium %s</h>' % ROMN[n], resp9L(resps[n - 1]) if n - 1 < len(resps) and resps[n - 1] else ph9('Responsorium')]
        rows.append(P9('\n'.join(L_)))
    mon = ['JANUARIO', 'FEBRUARIO', 'MARTIO', 'APRILI', 'MAIO', 'JUNIO', 'JULIO', 'AUGUSTO', 'SEPTEMBRI', 'OCTOBRI', 'NOVEMBRI', 'DECEMBRI'][d.month - 1]
    l3 = (SATB9.get('mat_lessons') or {}).get('3 MENSE ' + mon)
    L_ = ['<h>Lectio iii</h>', *JUBE9, ph9('Benedictio')]
    if l3:
        p3 = l3.split('\n'); k = next(i for i, x in enumerate(p3) if re.match(r'Lectio iij\.$', x.strip()))
        L_ += ['<r>%s</r>' % ' '.join(x.strip() for x in p3[:k]), cf9(re.sub(r'(\w)- (\w)', r'\1\2', ' '.join(p3[k + 1:]).strip()))]
    else: L_.append(ph9('Lectio'))
    L_ += ['Tu autem, Dómine, miserére nostri.\n<r>℟.</r> Deo grátias.', '', '<h>Responsorium iii</h>', resp9L(resps[2]) if len(resps) > 2 and resps[2] else ph9('Responsorium')]
    rows.append(P9('\n'.join(L_)))
    if tdeum9(s): rows.append(tedeum9())      # 'Te Deum. semper dicatur, præterquam infra Septuagesimam.'
    out['Matutinum'] = rows
    # Lauds
    La = SATB9.get('laud') or ''
    lant = g(r'^Super Psalmos Aña\. (.+?) Psalmus Dóminus regnávit', La); lvr = _satvr9(g(r'^(℣\. Elégit.+)$', La) or '')
    inc_la, _ = ordl9('incipit_laud')
    rows = [P9(laus(inc_la.replace('<h>Incipit</h>\n', '<h>Incipit</h>\n' + (VR(al, 'la') if al else ph9('Versus')) + '\n'), 'la', s))]
    rows += psalm_rows(P['LAUDS_SUN'], None, single=lant) if lant else psalm_rows(P['LAUDS_SUN'], [None] * 5)
    rows.append(capblk9(SAT_CAP9, hyc9('O gloriósa Dómina', d, title), lvr))
    rows.append(gospel_row('b', sept(LA.get('ant'))))
    rows.append(orblk9(oratio))
    rows += comm_eye9([dict(c, _d=d) for c in ECAL.get(d, []) if c.get('rank') == 'Memoria'], 'Laudes')
    rows.append(conclusio9(False))
    out['Laudes'] = rows
    # Prime: 'Capitulum Regi sæculórum immortáli., ℟. Jesu Christe. cum ℣. Qui natus es de Vírgine María.; Preces et Oratio In hac hora.'
    Pr = _sathour9('prime'); pv = g(r'cum ℣\. (.+?\.);', SATB9.get('prime') or '')
    rows = prime9(d, s, {'prime': {'vr': [pv]} if pv else {}}, Pr.get('ant'), dox=dox)
    pre = g(r'^(Legendum est de Constitutionibus\.)$', SATB9.get('pretiosa') or '')
    for i, r in enumerate(rows):
        t = COMMON[r[0]]
        if t.startswith('<h>Regula vel Evangelium</h>') and pre:
            rows[i] = P9(re.sub(r'(<r>℟\.</r> Amen\.\n)[\s\S]*?(\n<r>℣\.</r> Tu autem)', lambda m_: m_.group(1) + '<n>%s</n>\n%s' % (pre, ph9('Lectio')) + m_.group(2), t, count=1))
    out['Prima'] = rows
    for hour, key in (('Tertia', 'terce'), ('Sexta', 'sext'), ('Nona', 'none')):
        X = _sathour9(key)
        rows = little9(d, s, {HSEC9[hour]: {'cap': X.get('cap'), 'resp': X.get('resp'), 'vr': X.get('vr')}}, hour, X.get('ant'), oratio, dox=dox)
        if hour == 'Nona': rows.append(note9('Dicta Nona terminatur hoc Officium.'))
        out[hour] = rows
    return out

# ======================= Movable feasts (vol. 1 pdf 24, book p. xx 'FESTA MOBILIA QUÆ ABSUNT A CALENDARIO'; the Rosary: calendar,
# vol. 1 pdf 35 'Dominica in calendis vel prima post calendas Octobris. Festivitas SS. Rosarii B. Mariæ Virg. Totum Duplex cum Octava
# Solemni.') ======================= titles as printed on p. xx; ranks: Totum Duplex (the Offices' headings, e.g. p. 581 'TOTUM DUPLEX',
# p. 677; Ordo 1913: 28 Jan, 14 Feb, 21 Feb, 11 Mar, 14 Mar, 13 Apr, 30 May; Ordo 1916: Translatio S. Catharinæ 'T. D.'). Their
# Offices are not yet read by eye: they take the day with the psalter 'intérim' and their prayer where read (no Common stands in).
# Ruling still open: the Dedication of the Church (p. 11*) is the house's own date (question for Joseph).
def mov9(y):
    """{date: [entry]} of the movable feasts of year y"""
    E_ = easter(y); D = lambda n: E_ + datetime.timedelta(days=n); out = {}
    def put(d, t, rk='Totum Duplex'): out.setdefault(d, []).append(dict(title=t, rank=rk, _mov=True))
    # 'MUTANDA ET ADDENDA. Solemnitas sanctissimi Nominis Jesu Dominica prima post Octavam Epiphaniæ deinceps in toto Ordine celebrabitur' (vol. 1
    # pdf 1560, vol. 2 pdf 1368; Appendix p. 1, pdf 1563; Joseph, 21 Dec 2026). Ordo 1916, 16 Jan.: 'DOM. I. P. O. E. SS. NOMINIS JESU. — A. T. D.
    # (2 cl.) — In L. m. Dom.'. Where that Sunday is Septuagesima (Ordo 1913: kept on 3 Feb.) the build does not reach (not before 2035)
    h = datetime.date(y, 1, 14); h += datetime.timedelta(days=(6 - h.weekday()) % 7)
    if h < D(-63): put(h, 'SS. Nóminis Jesu')
    put(D(-61), 'Oratio D. N. J. C. in Monte Oliveti')                    # Feria iij. post Dom. Septuag.
    put(D(-54), 'Commemoratio Passionis D. N. J. C.')                     # Feria iij. post Dom. Sexag.
    put(D(-52), 'Translatio S. Catharinæ Senensis V. O. P.')              # Feria v. post Dom. Sexag.
    put(D(-37), 'SS. Lanceæ et Clavorum D. N. J. C.')                     # Feria vj. post Dom. j. Quadrag.
    put(D(-30), 'SS. Sindonis D. N. J. C.')                               # Feria vj. post Dom. ij. Quadrag.
    put(D(-23), 'SS. Quinque Vulnerum D. N. J. C.')                       # Feria vj. post Dom. iij. Quadrag.
    put(D(-16), 'Pretiosissimi Sanguinis D. N. J. C.')                    # Feria vj. post Dom. iv. Quadrag.
    # § XXIV n. 2 (vol. 1 pdf 56-57): 'festum Compassionis B. Mariæ celebrandum est Feria sexta post Dominicam Passionis; nec propter aliud
    # festum est transferendum, nisi festum S. Joseph, vel Annuntiationis, aut alicujus Sancti nostri Ordinis occurrerit in illa Feria; et
    # tunc festum Compassionis transferatur in Sabbatum subsequens. Si tamen in dicto Sabbato aliquod festum occurrerit, illud transferatur
    # post Octavam Paschæ' (the feast of the Saturday is moved by effective_calendar, impeded by the Compassion)
    cf = D(-9)
    if any(re.match(r'S\. Joseph Conf|Annuntiátio', c['title']) or re.search(r'O\.P\.', c['title']) for c in CAL.get(cf.strftime('%m-%d'), []) if RV.get(c['rank'] or '', 0) >= 1): cf = D(-8)
    put(cf, 'Compassio B. Mariæ')
    put(D(21), 'Patrocinium S. Joseph Confessoris Sponsi B. Mariæ Virginis')   # Dominica ij. post Octavam Paschæ (p. 677)
    # § XXIV n. 4 (pdf 57): '... usque ad Feriam sextam post Octavam Corporis Christi inclusive, qua Feria celebratur festum SS. Cordis Jesu'
    put(D(68), 'Festum SS. Cordis Jesu')
    put(D(70), 'Purissimi Cordis B. Mariæ V.')                            # Dominica j. post Oct. Trinitatis
    r = datetime.date(y, 10, 1); r += datetime.timedelta(days=(6 - r.weekday()) % 7)
    put(r, 'Festivitas SS. Rosarii B. Mariæ Virg.')
    put(r + datetime.timedelta(days=7), 'Octava SS. Rosarii B. Mariæ Virg.', 'Solemnis')
    # S. Joachim 'Dominica infra Octavam Assumptionis', the Holy Name of Mary on the Sunday within the octave of her Nativity, the Patronage 'Dominica ij. Novembris' (Calendarium, vol. 2 pp. xxviij, xxix, xxxj,
    # pdf 30, 31, 33; pp. 705, 767, 958, pdf 787, 849, 1040). § XXIV n. 9 (vol. 1 p. lij, pdf 58): 'Si festum Exaltationis sanctæ Crucis incidat in Dominicam infra Octavam Nativitatis B. Virginis : celebretur festum
    # Exaltationis, et festum Nominis B. Mariæ transferatur. Si tamen dies octava Nativitatis B. Mariæ in Dominica evenerit, in ea festum Nominis ejusdem celebretur ... Similiter si festum Omnium Sanctorum Ordinis
    # nostri evenerit Dominica secunda Novembris, in qua occurrit festum Patrocinii B. Mariæ, de hoc fiet Officium, et illud transferatur. Similiter etiam si festum S. Hyacinthi Conf. evenerit in Dominica infra
    # Octavam Assumpt. B. M. V. celebretur festum S. Hyacinthi, et festum S. Joachim transferatur. Si tamen dies octava Assumptionis B. Mariæ Virg. in Dominica evenerit, in ea festum S. Joachim celebretur'
    sun_ = lambda m, a: next(x for x in (datetime.date(y, m, a) + datetime.timedelta(days=i) for i in range(7)) if x.weekday() == 6)
    put(sun_(8, 16), 'S. Jóachim Conf. Patris B. Maríæ Virg.'); put(sun_(9, 9), 'SS. Nóminis Maríæ'); put(sun_(11, 8), 'Patrocinium B. Maríæ Virg.')
    return out
MOVT9 = set()
for _y in (2025, 2026, 2027, 2028):
    for _v in mov9(_y).values(): MOVT9 |= {c['title'] for c in _v}
def MOVOCT9(y):
    r = datetime.date(y, 10, 1); r += datetime.timedelta(days=(6 - r.weekday()) % 7)
    return [dict(title='Octava SS. Rosarii B. Mariæ Virg.', gen='SS. Rosarii B. Mariæ Virg.', kind='sol', base='Festivitas SS. Rosarii B. Mariæ Virg.', brank='Totum Duplex', bmd=r.strftime('%m-%d'), bd=r)]
_MOV9 = {}
def mov_ents9(d, ents, pending):
    """put the movable feast of d first; a Duplex or Totum Duplex of the day it impedes is transferred ('(translatum)', as impeded feasts
    are); a lesser feast gives a Memoria. The Lent feasts of the Passion stand 'nisi occurrente Officio potioris ritus' (§ XXIV n. 2): a
    privileged feast of the day (xlevel9 >= 1: n. 4-8 of § XXV) keeps it and the movable one is transferred"""
    if d.year not in _MOV9: _MOV9[d.year] = mov9(d.year)
    mv = _MOV9[d.year].get(d)
    if not mv: return ents
    for m in mv:
        top = ents[0] if ents else None
        if m['rank'] == 'Solemnis':     # § XXII n. 2 (pdf 55): 'Festa Simplicia, et Duplicia, quæ eveniunt in die Octava Solemni, transferantur; Tota Duplicia vero celebrentur'
            if top and top['rank'] == 'Totum Duplex': ents = ents[:1] + [m] + ents[1:]; continue
            moved = [c for c in ents if c['rank'] in ('Duplex', 'Simplex')]; ents, ax = annex9(ents, moved)
            for i, c in enumerate(moved): pending.append(tr9(c, ax if i == 0 else ()))
            ents = [m] + [c for c in ents if c not in moved]; continue
        if top and top['rank'] == 'Solemnis' and m['rank'] == 'Totum Duplex': ents = [m] + ents; continue      # S. Joachim on the octave day of the Assumption: § XXII n. 2 as above; § XXIV n. 9 (vol. 1 p. lij, pdf 58)
        if top and RV.get(top['rank'] or '', 0) >= 3 and xlevel9(top['title']) > xlevel9(m['title']) and xlevel9(top['title']) >= 1:
            pending.append(dict(m, title=m['title'] + ' (translatum)')); continue
        moved = [c for c in ents if RV.get(c['rank'] or '', 0) >= 3]; ents, ax = annex9(ents, moved)
        for i, c in enumerate(moved): pending.append(tr9(c, ax if i == 0 else ()))
        ents = [m] + [dict(c, rank='Memoria') if RV.get(c['rank'] or '', 0) in (1, 2) and not c.get('_oct') else c for c in ents if c not in moved]
    return ents

# ======================= Octaves (Rubr. gen. § XVIII-XXIII, vol. 1 pdf 52-56) =======================
# § XVIII n. 2-6 (pdf 52-53): 'Octavæ Solemnissimæ sunt quatuor ... Octavæ Solemnes sunt : Ascensionis, Trinitatis, immaculatæ
# Conceptionis, Annuntiationis, Assumptionis, et SS. Rosarii beatæ Virginis; S. Joseph ..., SS. Apostolorum Petri et Pauli, beati
# Dominici Patris nostri, Omnium Sanctorum, sancti Augustini, S. Thomæ Aquinatis, S. Francisci de Assisio et S. Catharinæ Senensis.
# Octavæ Simplices sunt : Epiphaniæ, Dedicationis Ecclesiæ, Nativitatis et Visitationis Beatæ Mariæ; necnon SS. Joannis Baptistæ,
# Laurentii ..., Martini ..., Michaëlis ..., S. Mariæ Magdalenæ, et S. Catharinæ Virginis et Martyris ... Petri Martyris, Joannis et
# soc. MM. Gorcom., Pii ..., Antonini, Vincentii, Hyacinthi, Raymundi, Ludovici ..., Catharinæ de Ricciis, Agnetis a Monte Politiano,
# et Rosæ Limanæ ... Octavæ trium Lectionum sunt : ... Stephani ..., Joannis ..., et Innocentium. Octavæ de sola Memoria sunt :
# Sanctorum Andreæ Apostoli, et Vincentii Martyris.' The calendar (vol. 1 pdf 24-37) prints each octave day with its rank: those
# lines (Solemnis / Simplex / Memoria) give the octaves here; the octaves of the Proper of Time (Epiphany, Ascension, Pentecost,
# Trinity, Corpus Christi) and the Christmas ones stay with the Proper of Time. The Rosary (movable) is added by mov9().
OCTK9 = {'Solemnis': 'sol', 'Simplex': 'simp', 'Memoria': 'mem'}
OCTDEF9 = []
for _md, _ents in sorted(CAL.items()):
    for _c in _ents:
        if not _c['title'].startswith('Octava ') or _c['rank'] not in OCTK9 or 'Epiphan' in _c['title']: continue
        _d0 = datetime.date(2001, int(_md[:2]), int(_md[3:])) - datetime.timedelta(days=7)
        _b = next((x for x in CAL.get(_d0.strftime('%m-%d'), []) if x['rank'] == 'Totum Duplex'), None)
        if _b: OCTDEF9.append(dict(title=_c['title'], gen=_c['title'][len('Octava '):], kind=OCTK9[_c['rank']], base=_b['title'], brank=_b['rank'], bmd=_d0.strftime('%m-%d')))
OCTBASE9 = {o['base'] for o in OCTDEF9}
# Rubr. gen. § XXIV n. 10 (vol. 1 p. lij): 'Cum transfertur festum habens Octavam, etiam Octava transferatur': (year, feast) -> the day
# the transferred feast is kept (effective_calendar); its days within the octave and its octave day follow it
OCTSHIFT9 = {}
def octday_shift9(d, ents):
    """the octave day of a transferred feast: off its calendar day, onto the seventh day after the feast as kept"""
    for o in OCTDEF9:
        nd = OCTSHIFT9.get((d.year, o['base']))
        if not nd: continue
        if d.strftime('%m-%d') == (datetime.date(2001, int(o['bmd'][:2]), int(o['bmd'][3:])) + datetime.timedelta(days=7)).strftime('%m-%d'):
            ents = [c for c in ents if c['title'] != o['title']]
        if d == nd + datetime.timedelta(days=7):
            oc = next((c for c in CAL.get((datetime.date(2001, int(o['bmd'][:2]), int(o['bmd'][3:])) + datetime.timedelta(days=7)).strftime('%m-%d'), []) if c['title'] == o['title']), None)
            if oc:
                i = 0
                while i < len(ents) and RV.get(ents[i]['rank'] or '', 0) >= 3: i += 1
                ents.insert(i, dict(oc, title=oc['title'] + ' (translatum)'))
    return ents
def octaves9(y):
    """the octaves of the year y: dict(title, gen, kind, base, brank, bd = the feast's date, or the day a transferred feast is kept)"""
    r = [dict(o, bd=OCTSHIFT9.get((y, o['base'])) or datetime.date(y, int(o['bmd'][:2]), int(o['bmd'][3:]))) for o in OCTDEF9]
    return r + [dict(o) for o in MOVOCT9(y)]
def oct_running9(d):
    """the octaves within which d falls (days 1-6 after the feast); Rubr. gen. § XXII n. 5 (pdf 55): 'ad Matutinum Dominicæ
    Palmarum omnino cesset qualiscumque Octava'; the Paschal Triduum and Easter octave, and the days from the Ascension to the
    octave of Corpus Christi (Proper of Time, § XXIII: within the Octaves Solemnissimæ 'non fit de aliquo Sancto Officium, neque
    Memoria') are left out here"""
    s = season(d)[0]; k_ = (d - easter(d.year)).days
    if 40 <= k_ <= 48 or 57 <= k_ <= 59: return oct_pent9(d, k_)
    if s in ('nat', 'tri', 'pent') or hard_proper(d): return []
    if s == 'pass' and (d - (easter(d.year) - datetime.timedelta(days=7))).days >= 0: return []
    out = []
    for O in octaves9(d.year):
        k = (d - O['bd']).days
        if 1 <= k <= 6: out.append(dict(O, k=k))
    return out
def oct_pent9(d, k):
    """from the Ascension to the Trinity octave (vol. 1 pp. 543-554, pdf 629-640; vol. 2 p. 172, pdf 254): on a feast within the octave of the Ascension (k 40-45) its
    Memoria (p. 543, 'PER OCTAVAM ASCENSIONIS. Ad Memoriam in Laudibus ... in Vesperis'), with those of the Saints' octaves that run (Ordo 1913, 2 May: 'In L. m.
    Asc. Cath. et Petr.'); after it (k 46-48) the Saints' octaves alone (Ordo 1913, 8-9 May: 'In L. m. Pii', 'V. praes. m. Pii'), on the Vigil of Pentecost at Lauds
    ('Si vero infra Octavam aut in die Octava S. Antonini Vigilia aut Festum Pentecostes evenerit, de S. Antonino fiet Memoria in Laudibus Vigiliæ. De eo autem in
    j. Vesperis Pentecostes et deinceps jam non fiet Memoria', pp. 1156-1157, pdf 1242-1243; the same of S. Pius, p. 1140); the octave of the Trinity (k 57-59)"""
    if k >= 57: return [dict(title='Octava SS. Trinitátis', gen='SS. Trinitátis', kind='sol', base='SS. Trinitátis', brank='Totum Duplex', bd=easter(d.year) + datetime.timedelta(days=56), k=k - 56, tempo=True)] if k < 60 else []
    out = [dict(title='Octava Ascensiónis Dómini', gen='Ascensiónis Dómini', kind='sol', base='Ascensiónis Dómini', brank='Totum Duplex', bd=easter(d.year) + datetime.timedelta(days=39), k=k - 39, tempo=True)] if k <= 45 else []
    return out + [dict(O, k=(d - O['bd']).days) for O in octaves9(d.year) if 1 <= (d - O['bd']).days <= 6]
OCTRK9 = {'sol': 'Infra Octavam Solemnem', 'simp': 'Infra Octavam Simplicem'}
def oct_entries9(d, ents):
    """add the days within the octaves to the calendar entries of d, in their place: after the feasts Simplex and above (they take
    the day: § XXI n. 6 'In festis Duplicibus, et supra, quæ eveniunt infra has Octavas ... de Octavis tantum fit Memoria in
    Vesperis et Laudibus'; § XXII n. 9 (pdf 56) 'De festo Simplici fit Officium infra has Octavas'), before the feasts of three
    lessons and the Memoriae (§ XIII n. 6, pdf 49: 'De festo trium Lectionum fiet Memoria ... Idem observabitur infra Octavas
    Simplices'; § XXII n. 3, pdf 55: 'In his Octavis Solemnibus fiat Memoria de festis trium Lectionum ... et de festo habente
    solam Memoriam'). A solemn Octave goes before a simple one. Octaves 'de sola Memoria' (§ XIX, pdf 53): 'non fit aliud Officium
    quam sola Memoria in Vesperis et Laudibus ... Dimittitur hæc Memoria, si in diebus infra Octavam occurrant festa Duplicia, et
    supra, aut Octavæ Solemnes, et supra.' § XXI n. 6: on the Assumption (and the Ascension) 'de Octavis Simplicibus nulla fit
    Memoria'."""
    run = oct_running9(d); k_ = (d - easter(d.year)).days
    # 'Infra Octavam Ascensionis omittitur Memoria de festo trium Lectionum et de festo habente solam Memoriam' (vol. 1 p. 544, pdf 630; Ordo 1913, 3 May, the
    # Finding of the Cross within the octave: 'In L. m. Asc. Cath. et Petri', without SS. Alexander and Companions); 'Per Octavam Trinitatis omittitur Memoria de
    # festo trium Lectionum et de festo habente solam Memoriam' (vol. 2 p. 172, pdf 254)
    if 39 <= k_ <= 46 or 56 <= k_ <= 67: ents = [c for c in ents if c['rank'] not in ('Tres Lectiones', 'Memoria')]
    if k_ == 48: return ents      # the Vigil of Pentecost: Ordo 1913, 10 May, within the octave of S. Pius: only 'm. B. V. M.'; so 1884, 1890, 1916; Cæremoniale n. 153 F
    if not run: return ents
    hi = ('Totum Duplex', 'Duplex', 'Solemnis', 'Simplex', 'Novem Lectiones')
    big = any(RV.get(c['rank'] or '', 0) >= 3 for c in ents)
    sol = any(O['kind'] == 'sol' for O in run)
    assum = any(re.match(r'Assúmptio', c['title']) for c in ents[:1])
    for O in sorted(run, key=lambda o: {'sol': 0, 'simp': 1, 'mem': 2}[o['kind']]):
        if O['kind'] == 'mem':
            # § XIX n. 2 (vol. 1 p. xlvij, pdf 53): 'Dimittitur hæc Memoria, si in diebus infra Octavam occurrant festa Duplicia, et supra'; § III n. 1 (p. xxxviij, pdf 42): 'Dies Dominica
            # festis Duplicibus æquipolleat'; Ordo 1913, Sunday 26 Jan., within the octaves of S. Raymund and S. Vincent: 'In L. m. Raym. et B. V. M.' Only where another octave is kept on that
            # Sunday: S. Andrew's, alone on its Sundays, the Ordos keep (1916, 3 Dec.: 'In L. m. S. Andreæ et B. M. V.'; 1913 and 1884, 7 Dec.) (coordinator, 22 Dec. 2026)
            if big or sol or (d.weekday() == 6 and any(o['kind'] == 'simp' for o in run)): continue
            ents.append(dict(title='Infra Octavam ' + O['gen'], rank='Memoria', _oct=O)); continue
        if O['kind'] == 'simp' and assum: continue
        e = dict(title='Dies infra Octavam ' + O['gen'], rank=OCTRK9[O['kind']], _oct=O)
        i = 0
        while i < len(ents) and (ents[i]['rank'] in hi or (ents[i].get('_oct') and O['kind'] == 'simp')): i += 1
        ents.insert(i, e)
    return ents
def oct_ord9(d, O):
    """the how-manyth day of the octave on which its Office is said ('De octava 1°, 2° ...', Ordo 1913, 7-11 Jan and 23-28 May): the
    day's antiphon is the next of the feast's Nocturn antiphons (§ XXI n. 2 'una tantum Antiphona super Psalmos, incipiendo a prima
    Nocturnorum festi, et sic deinceps')"""
    n = 0
    for j in range(1, O['k'] + 1):
        x = O['bd'] + datetime.timedelta(days=j); F_ = feast_day(x)
        if F_ and F_.get('oct') and F_['oct']['base'] == O['base']: n += 1
    return n
def EX9(d, FX):
    """the Office of a feast or of a day within an octave"""
    return octE9(d, FX) if FX and FX.get('oct') else feast9(d, FX)
def V1_9(TX):
    """a day within an octave has no I Vespers of its own: the Vespers before it are the octave's ('Reliqua omnia sicut in principali
    festo', § XXI n. 3), drawn as the feast's II Vespers with the octave's Magnificat antiphon"""
    return 2 if TX and TX.get('oct') else 1
_OM9 = {}
def _octsrc9(O, d):
    """the eye-read 'PER OCTAVAM' entry of the octave for the season of d (fix files): (rubric text, entry)"""
    s = season(d)[0]; tp = tp_of(d); gen = O['gen']; base = O['base']
    if s in ('cin', 'quad', 'pass'):
        for k, v in PFIX.items():
            if k.startswith('Per Octavam ') and k.endswith('Tempore Quadragesimæ') and k[len('Per Octavam '):].split(' — ')[0] == gen:
                return ' '.join(x for x in v.get('rubrics', []) if isinstance(x, str)), v
    if tp:
        v = PFIX.get(base + ' — Tempore Paschali') or {}
        od = v.get('octave_days') if isinstance(v.get('octave_days'), dict) else None
        if od: return od.get('_rubric', ''), od
        for k, v in PFIX.items():
            if k.startswith('Per Octavam ') and k.endswith('Tempore Paschali') and k[len('Per Octavam '):].split(' — ')[0] == gen:
                return ' '.join(x for x in v.get('rubrics', []) if isinstance(x, str)), v
        return '', {}
    for k in (base, O['title']):
        od = (PFIX.get(k) or {}).get('octave_days')
        if isinstance(od, dict) and re.search(r'Laudibus|Vesperis|Lectio', od.get('_rubric', '')): return od.get('_rubric', ''), od
    return '', {}
_MEND9 = r'(?= ℣\.| V\. | Versiculus| ¶| Oratio| Ad Magnificat| Ad Memoriam in Vesperis| Ad Memoriam in utrisque| IN OCTAVA| Each| Two| PRIMA| When| If|$)'
def parse_mem9(r):
    """the Memoria (and Benedictus / Magnificat antiphon) of an octave from its printed rubric, as the eye pass typed it:
    {'laud': {ant, vr, or ...}, 'v2': {...}}; references ('ut in ij. Vesperis Festi', '℣. de Communi') are kept as such"""
    out = {}
    for sec, rx in (('laud', r'Ad (?:Benedictus,? vel )?(?:ad )?Memoriam (?:de Octava )?in Laudibus,? Aña\.? |Memoria de Octava in Laudibus Aña\.? '),
                    ('v2', r'Ad (?:Magnificat,? vel )?(?:ad )?Memoriam (?:de Octava )?in Vesperis,? (?:Aña\.?|Antiphona) ')):
        m = re.search(rx, r)
        if not m: continue
        rest = r[m.end():]; X = {}
        if rest.startswith('et V. ut in ij. Vesperis Festi'): X['ant_ref'] = X['vr_ref'] = 'v2'; rest = rest[len('et V. ut in ij. Vesperis Festi'):]
        else:
            a = re.match(r'(.+?[.?!])' + _MEND9, rest)
            if not a: out[sec] = X; continue
            X['ant'] = a.group(1); rest = rest[a.end():]
            if re.search(r'ut in (?:secundis|ij\.) Vesperis Festi', X['ant']): X['ant_ref'] = 'v2'; X['ant_inc'] = X.pop('ant').split('.')[0]
        v = re.match(r'\s*[;.]?\s*(?:V\.|℣\.)\s(.+?)\s(?:R\.|℟\.)\s(.+?\.)(?=\s|$)', rest)
        if v and 'Communi' not in v.group(1): X['vr'] = [v.group(1), v.group(2)]; rest = rest[v.end():]
        elif re.match(r'\s*(?:V\.|℣\.|Versiculus) de Communi', rest): X['vr_ref'] = 'communi'
        o = re.match(r'\s*(?:¶[^O]*)?Oratio\.? (.+?)(?= Ad Magnificat| Ad Memoriam| ¶| PRIMA| Each| Two| IN OCTAVA| When| If|$)', rest)
        if o:
            t = o.group(1)
            if re.search(r'(Per\.|Qui vivis\.|Qui tecum\.|Per eúndem\.|Per eúmdem\.)$', t) and len(t) > 80: X['or'] = t
            else: X['or_inc'] = re.split(r'[.,(]', t)[0]
        out[sec] = X
    return out
def octmem9(O, d):
    """{'laud': (ant, vr, oratio), 'v2': (...)} of an octave on day d: the printed 'PER OCTAVAM' rubric; its references resolved to
    the feast's own pieces read by eye ('Oratio ... ut in Laudibus Festi', 'Antiphona et ℣. ut in ij. Vesperis Festi'); where the
    rubric prints no ℣., the feast's ℣. of that Hour ('Reliqua omnia sicut in principali festo', § XXI n. 3, pdf 54); '℣. de Communi'
    = the Common's ℣. of that Hour. A piece not read stays None ('in præparatione')."""
    key = (O['base'], season(d)[0] in ('cin', 'quad', 'pass'), tp_of(d))
    if key in _OM9: return _OM9[key]
    if O.get('tempo'):      # of the Proper of Time (r2_rules.json, _octtempo)
        q_ = R2_9['_octtempo'].get(O['base']) or {}
        _OM9[key] = {s_: ((q_.get(s_) or [None, None])[0], (q_.get(s_) or [None, None])[1], q_.get('or')) for s_ in ('laud', 'v2')}; return _OM9[key]
    r, _ = _octsrc9(O, d); P_ = parse_mem9(r) if r else {}
    cn = feast_common(O['bd'], O['base']); E = None
    if cn: E = feast9(d, dict(fe=dict(title=O['base'], rank=O['brank']), cn=cn, rk=RV.get(O['brank'], 0)))
    fo = (PFIX.get(O['base']) or {}).get('oratio') or (E or {}).get('oratio')
    C_ = eye_common9(cn, tp_of(d)) if cn else {}
    out = {}
    for sec in ('laud', 'v2'):
        X = P_.get(sec) or {}
        a = X.get('ant')
        if X.get('ant_ref') and E:
            a0 = g9(E, 'v2', 'magn'); a = a0 if a0 and (not X.get('ant_inc') or a0.startswith(X['ant_inc'])) else None
        v = X.get('vr')
        if not v and E is not None and P_:
            v = vrres9(E, sec) if X.get('vr_ref') != 'communi' else (g9(C_, sec, 'vr') if isinstance(g9(C_, sec, 'vr'), list) else None)
            if X.get('vr_ref') == 'communi' and isinstance(v, str): v = None
        o = X.get('or')
        if not o and fo and (not X.get('or_inc') or nb(fo).startswith(nb(X['or_inc'])[:12])): o = fo
        q_ = (R2_9['_octmem'].get(O['base']) or {}).get(sec) if not tp_of(d) else None      # the page's 'Per Octavam' (r2_rules.json)
        if q_: a = q_[0]; v = q_[1] or v
        if tp_of(d):
            q_ = (R2_9['_octmem_tp'].get(O['base']) or {}).get(sec)      # vol. 1's 'Per Octavam', Tempore Paschali
            if q_: a = q_[0]; v = [alla9(x) for x in g9(C_, sec, 'vr')] if q_[1] == 'communi' and isinstance(g9(C_, sec, 'vr'), list) else (q_[1] if isinstance(q_[1], list) else v)
            elif isinstance(v, list): v = [alla9(x) for x in v]
        if tp_of(d) and a and 'allelúia' not in a.lower() and 'allelúja' not in a.lower(): a = None    # a Paschal form not read: never the other season's text
        out[sec] = (a, v, o)
    _OM9[key] = out; return out
def _octlesson9(O, d, n):
    """lesson iii of the n-th day of the octave (the eye files key them '1', '2' ... or days[n].lesson3): (text, heading) or (None, None)"""
    r, src = _octsrc9(O, d)
    dd = (src.get('days') or {}).get(str(n)) if isinstance(src, dict) else None
    if isinstance(dd, dict) and dd.get('lesson3'): return dd['lesson3'], re.sub(r'\s*Lectio iij\.$', '', dd.get('lesson_head3') or '')
    t = src.get(str(n)) if isinstance(src, dict) else None
    return (t, None) if isinstance(t, str) else (None, None)
def octE9(d, FX):
    """the Office of a day within an octave (§ XXI n. 2-4, pdf 53-54; § XXII n. 1, pdf 55 'per omnia fiat sicut de Octavis
    Simplicibus'): the feast's Office read by eye, with the octave's Benedictus and Magnificat antiphons"""
    O = FX['oct']; key = ('oct', d, O['base'])
    if key in FE9: return FE9[key]
    ps_ = 'Dominica infra Octavam SS. Petri et Pauli' if O['base'].startswith('SS. Petri et Pauli Ap') and d.weekday() == 6 else None      # its own page: 'Die iv. Julii, si Dominica fuerit, hoc modo fiat Officium' (vol. 2 pp. 573-576, pdf 655-658)
    E = feast9(d, dict(fe=dict(title=ps_ or O['base'], rank=O['brank']), cn=FX['cn'], rk=RV.get(O['brank'], 0)))
    E2 = dict(E); M_ = octmem9(O, d); r, src = _octsrc9(O, d)
    if ps_: r, src = '', {}; E2['_les46'] = True
    E2['laud'] = dict(E.get('laud') or {}, bened=M_['laud'][0]); E2['v2'] = dict(E.get('v2') or {}, magn=M_['v2'][0])
    if isinstance(src, dict) and src.get('laud.bened'): E2['laud']['bened'] = src['laud.bened']
    la = re.search(r'AD LAUDES\. Super Psalmos sola Aña\. (.+?) Psalmus', r or '')
    if la:
        a5 = ants5_9(E) or [None] * 5; E2['laud']['ants'] = [la.group(1)] + list(a5[1:])
    if isinstance(src, dict) and isinstance(src.get('al'), list): E2['al'] = src['al']
    if isinstance(src, dict) and src.get('mat.invit'): E2['mat'] = dict(E['mat'], invit=src['mat.invit'])
    cr_ = capres9(E, 'v2'); vr_ = vrres9(E, 'v2'); hy_ = g9(E, 'v1', 'hymn')     # II Vespers pieces given 'ut in j. Vesperis' (Immaculate Conception, vol. 1 p. 714): resolved before the octave's Vespers take them
    if cr_: E2['v2']['cap'] = cr_
    if vr_: E2['v2']['vr'] = vr_
    if hy_ and isinstance(g9(E, 'v2', 'hymn'), str) and re.search(r'ut in j\. Vesperis', g9(E, 'v2', 'hymn')): E2['v2']['hymn'] = hy_
    E2['v1'] = dict(E2['v2'], resp=None, ants=(E.get('v2') or {}).get('ants'))
    E2['_rk'] = 4 if O['kind'] == 'sol' else 1; E2['_src'] = src
    if d.weekday() == 6: E2['_octsun'] = O       # § XXII n. 6: the Sunday within a solemn Octave: 'Omnia ut in festo' (Ordo 1913, 2 Nov, 25 May)
    else: E2['_octday'] = O
    FE9[key] = E2; return E2
def osun9(d, s, w, E):
    """Matins of the Sunday within a solemn Octave, § XXII n. 6 (vol. 1 pdf 55): 'Dominica infra has Octavas solum habebit Memoriam.
    Lectiones primi Nocturni erunt de Apostolo, signatæ pro Dominica occurrente ... : secundi, de Octava; tertii vero, de Homilia
    dominicali' (Ordo 1913, 2 Nov: 'De Dom. infra oct. OO. Sanct. — Omnia ut in festo. — Lect. I. Noct. de Apost. Dom. curr. — In II.
    Noct. propr. — In. III. Hom. Dom.'): the feast's Matins with the Sunday's lessons i-iii and vii-ix as the Sunday has them; the
    octave's lessons iv-vi are not yet read ('in præparatione')"""
    M0_ = E.get('mat') or {}; k46 = ('4', '5', '6') if E.get('_les46') else ()
    M = dict(M0_, lessons={k: v for k, v in (M0_.get('lessons') or {}).items() if k in k46}, lesson_heads={k: v for k, v in (M0_.get('lesson_heads') or {}).items() if k in k46}); M.pop('gospel7', None); M.pop('homily7', None)
    rows = fmat9(d, s, w, dict(E, mat=M))
    FORCE9[0] = True
    try: sun = fer_les9(d, s, w, (1, 2, 3, 7, 8, 9))
    finally: FORCE9[0] = False
    sun.update(apo9(d) or {})
    for i, r in enumerate(rows):
        m = re.match(r'<h>Lectio ([ivx]+)</h>\n', COMMON[r[0]])
        if not m or ROMN.index(m.group(1)) not in sun: continue
        t = COMMON[r[0]].replace(ph9('Lectio'), '\n'.join(sun[ROMN.index(m.group(1))]), 1)
        if any('Convertímini ad me' in x for x in sun[ROMN.index(m.group(1))][-2:]): t = t.replace('\nTu autem, Dómine, miserére nostri.\n<r>℟.</r> Deo grátias.', '', 1)
        rows[i] = P9(t)
    return rows
def apo9(d):
    """lessons i-iii of a feast of nine lessons, of a day within an octave or of an octave day kept on a Sunday: 'si proprias Lectiones de sacra Scriptura non habuerint, tres primæ erunt Apostoli Pauli,
    signatæ in Dominicis post Octavam Epiphaniæ pro primo Nocturno, et post Octavam Trinitatis pro secundo' (§ X n. 6, vol. 1 p. xlij, pdf 46; 4 July, vol. 2 p. 573, pdf 655: 'Lectiones de Apostolo
    ex secundo Nocturno Dominicæ occurrentis')"""
    s = season(d)[0]
    if d.weekday() != 6 or s not in ('pe', 'pt'): return None
    M = (ent9(d) or {}).get('mat') or {}; L = M.get('lessons') or {}; H = M.get('lesson_heads') or {}; k0 = 3 if s == 'pt' else 0
    if not all(L.get(str(k0 + i)) for i in (1, 2, 3)): return None
    h = lambda i: re.sub(r'^In I{1,2}\. Nocturno\.\s*|\s*Lectio [ivxj]+\.', '', H.get(str(k0 + i)) or '').strip()
    return {i: (['<r>%s</r>' % h(i)] if h(i) else []) + [L[str(k0 + i)]] for i in (1, 2, 3)}
# octave days whose page has 'Homilia Dominicæ' for the third Nocturn: the homily of the Sunday before, which the feast of that Sunday has kept out (§ XXII n. 8, vol. 1 p. l, pdf 56)
N3DOM9 = {'Octava S. Augustíni': "'Lectiones de Scriptura currente, vel (si Dominica fuerit) de Apostolo ... Homilia Dominicæ cum Responsoriis hic positis' (vol. 2 pp. 750, 753, pdf 832, 835); Ordos 1884, 1890, 1913, 1916, 4 Sept.: 'In III. Noct. Hom. Dom. (cuius Evang. in Pret.)'",
          'Octava S. P. N. Francísci': "'IN III. NOCTURNO. Homilia Dominicæ præcedentis. Si vero jam lecta fuerit, dicantur sequentes Lectiones' (vol. 2 p. 864, pdf 946); Ordos 1913 and 1916, 11 Oct.: 'In I. Noct. lect. de fer. curr. — In III. Hom. Dom. (cuius Evang. in Pret.)' (10 Oct. 2027 is S. Louis Bertrand: the Sunday's homily has not been read)"}
def sunhom9(d):
    """lessons vij-ix of the Sunday before d: the Gospel, the homily"""
    M = (ent9(d - datetime.timedelta(days=(d.weekday() + 1) % 7)) or {}).get('mat') or {}; L = M.get('lessons') or {}; g = M.get('gospel7')
    h = re.sub(r'^In III\. Nocturno\.\s*|\s*Lectio vij\.\s*', ' ', (M.get('lesson_heads') or {}).get('7') or '').strip()
    if not (g and h and M.get('homily7') and all(L.get(k) for k in '789')): return None
    return {7: ['<r>%s</r>' % h, re.sub(r'</?c>', '', g), '<r>%s</r>' % M['homily7'], L['7']], 8: [L['8']], 9: [L['9']]}
def put_les9(rows, sun):
    """the lessons of the day (fer_les9) in the place of the feast's in rows already built: the blessing stays, the heading and the text change"""
    for i, r in enumerate(rows):
        t = COMMON.get(r[0], ''); m = re.match(r'<h>Lectio ([ivx]+)</h>\n', t)
        if not m or ROMN.index(m.group(1)) not in sun: continue
        n = ROMN.index(m.group(1)); a, sep, b = t.partition('\n\n<h>Responsorium'); L_ = a.split('\n')
        k = next((j for j in range(len(L_)) if L_[j] == '<r>℟.</r> Amen.'), 0) + 1      # after the blessing
        body = list(sun[n]); haec = any('Convertímini ad me' in x for x in body[-2:])
        rows[i] = P9('\n'.join(L_[:k] + body + ([] if haec else ['Tu autem, Dómine, miserére nostri.', '<r>℟.</r> Deo grátias.'])) + sep + b)
def fer_les9(d, s, w, ns=(1, 2)):
    """lessons i and ii of the feria, as the Office of the feria has them: {1: [lines], 2: [lines]} (only those read by eye)"""
    out = {}
    for r in matins(d, s, w):
        m = re.match(r'<h>Lectio ([ivx]+)</h>\n', COMMON[r[0]])
        if not m or m.group(1) not in ROMN or ROMN.index(m.group(1)) not in ns or 'in præparatione' in COMMON[r[0]].split('<h>Responsorium')[0]: continue
        body = re.split(r'\n+<h>Responsorium', COMMON[r[0]])[0].split('\n')[1:]
        body = [x for x in body if not re.match(r'(?:⟦\w*⟧)?(?:<r>℣\.</r> Jube,? [dD]|<r>Benedictio\.</r>|<r>℟\.</r> Amen\.$|Tu autem,? Dómine|<r>℟\.</r> Deo grátias)', x)]
        if body and 'Convertímini ad me' in body[-1]: body.append('<r>℟.</r> Deo grátias.')      # the Advent close of the lesson, as the feria has it
        out[ROMN.index(m.group(1))] = body
    if not out:      # the week's pages, read for a feast that takes them (r2_rules.json, _feria); the days after Trinity Sunday (tempora_hist.json)
        sn_ = d - datetime.timedelta(days=(d.weekday() + 1) % 7); mk_ = month_sun9(sn_) if sn_ >= first_sun9(d.year, 8) else None      # from the first Sunday of August the lessons go by the weeks of the month
        k_ = '%s%d-%d' % (mk_[0], mk_[1], (d.weekday() + 1) % 7) if mk_ else key9(d)
        # 'Si mensis Septembris habuerit quatuor tantum Dominicas, in hac die [Thursday after the fourth] et duabus sequentibus legantur Lectiones De libro Esther' (vol. 2 p. 281, pdf 363)
        if mk_ and mk_ == ('sept', 4) and d.weekday() >= 3 and month_sun9(sn_ + datetime.timedelta(days=7))[0] == 'oct': k_ = 'sept5-%d' % (d.weekday() - 3)
        F_ = R2_9['_feria'].get(k_) or {}; h_ = F_.get('head'); L_ = F_.get('lessons') or {}
        if not L_ and 57 <= (d - easter(d.year)).days <= 59:
            M_ = (ent9(d) or {}).get('mat') or {}; L_ = {k: v for k, v in (M_.get('lessons') or {}).items() if k in '12'}; h_ = re.sub(r' Lectio j\.', '', (M_.get('lesson_heads') or {}).get('1') or '')
        out = {int(n): (['<r>%s</r>' % h_] if n == '1' and h_ else []) + [t] for n, t in L_.items() if int(n) in ns}
    return out
@antph9
def omat9(d, s, w, E, FX):
    """Matins of a day within an octave. § XXI n. 2 (pdf 53): 'Ad Matutinum, Invitatorium ut suis locis est notatum; Hymnus, et Psalmi
    sicut in festo; una tantum Antiphona super Psalmos, incipiendo a prima Nocturnorum festi ... Tres tantum Lectiones, quarum duæ
    priores erunt de Scriptura, vel de Homilia Feriæ currentis ... et tertia erit de gestis et vita Sancti aut de aliquo Sermone
    Sanctorum. Versiculus ante Lectiones, et tria Responsoria de festo secundum ordinem, quo Historia dominicalis dividitur per Ferias
    (§ VII n. 1) [Ordo 1913: Tuesday ℣. et RR. e II. Noct., Wednesday e III., Thursday e I.]. Canticum TE DEUM quotidie dicatur,
    præterquam infra Septuagesimam'; § XXII n. 2 (pdf 55), solemn octaves: 'Canticum TE DEUM semper dicitur, etiam infra
    Septuagesimam'; § XXI n. 5 (pdf 54): 'Tempore Paschali, infra omnes Octavas ... dicuntur tantum tres Psalmi in Matutinis'."""
    if E.get('_octsun'): return osun9(d, s, w, E)
    O = FX['oct']; k = oct_ord9(d, O) or 1; M = E.get('mat') or {}; cn = E['_cn']; tp = bool(E.get('_tp')); noc = noct_of_feria(w)
    src = E.get('_src') or {}
    rows = [antemat9(), lib_row('mat_incipit', lambda t, l: laus(t, l, s))]
    iv = M.get('invit')
    rows.append(lat9(invit_row(iv, 9)) if iv else P9('<h>Invitatorium</h>\n' + ph9('Invitatorium')))
    rows.append(hyrow9(hyres9(E, 'mat', d)))
    PS = E.get('_psalms') or (EYEPS9.get(cn) or (None,))[0] or [n[0] for n in cres(cn)['mat']['noct']]
    na = M.get('nants'); flat = [a for g in na for a in g] if isinstance(na, list) and all(isinstance(g, list) for g in na) else []
    dd = (src.get('days') or {}).get(str(k)) if isinstance(src, dict) else None
    a1 = dd.get('ant') if isinstance(dd, dict) else (flat[k - 1] if len(flat) == 9 and k <= 9 and flat[k - 1] else None)
    if tp: a1 = alla9(a1) if a1 and 'mat.nants' not in E['_own'] else (a1 if a1 and 'allel' in a1.lower() else None)
    ps = PS[noc] if tp else [p_ for g in PS for p_ in g]
    rows += ps_rows9([[p_] for p_ in ps], None, ('In Nocturno', 'Nocturn'), single=a1) if a1 else ps_rows9([[p_] for p_ in ps], [None] + [False] * (len(ps) - 1), ('In Nocturno', 'Nocturn'))
    nv = M.get('nvr'); v = nv[noc] if isinstance(nv, list) and len(nv) == 3 and isinstance(nv[noc], list) else None
    if tp and v and 'mat.nvr' not in E['_own']: v = [alla9(x) for x in v]
    rows.append(P9(vr9(v) if v else ph9('Versus')))
    rb = src.get('resp_by_feria') if isinstance(src, dict) else None
    R = feria_pick9(rb, d) if rb else {str(i + 1): (M.get('resp') or {}).get(str(3 * noc + i + 1)) for i in range(3)}
    R = R or {}
    fer = fer_les9(d, s, w); bs = 2 if any('In illo témpore' in x for x in fer.get(1, [])) else 0     # a homily: the blessings of the Gospel lessons
    for n in (1, 2):
        L_ = ['<h>Lectio %s</h>' % ROMN[n], '<r>℣.</r> Jube, domne, benedícere.', '<r>Benedictio.</r> ' + BEN[bs][n - 1], '<r>℟.</r> Amen.']
        L_ += fer[n] if fer.get(n) else [ph9('Lectio de Scriptura vel Homilia Feriæ currentis')]
        L_ += ([] if any('Convertímini ad me' in x for x in (fer.get(n) or [])[-2:]) else ['Tu autem, Dómine, miserére nostri.\n<r>℟.</r> Deo grátias.']) + ['\n<h>Responsorium %s</h>\n' % ROMN[n] + (resp9L(R.get(str(n))) if R.get(str(n)) else ph9('Responsorium'))]
        rows.append(P9('\n'.join(L_)))
    t3, h3 = _octlesson9(O, d, k)
    rows.append(lesson9r(3, t3, head=h3, bless=BEN[bs][2], resp=R.get('3')))
    if O['kind'] == 'sol' or tdeum9(s): rows.append(tedeum9())
    return rows
def octcomm9(c, hour):
    """the Memoria of an octave (a day within it): its printed antiphon, ℣. and prayer (octmem9); 'in præparatione' where not read"""
    O = c['_oct']; sec = 'laud' if hour == 'Laudes' else 'v2'; alt_ = False
    a, v, o = octmem9(O, c['_d'])[sec]; q_ = R2_9['_octmem'].get(O['base']) or {}; ordo_ = False
    if not tp_of(c['_d']):
        d_ = c['_d'] + datetime.timedelta(days=1) if sec == 'v2' and vpair9(c['_d']) in ('v1', 'split') else c['_d']; F_ = feast_day(d_) if not hard_proper(d_) else None; ft_ = F_['fe']['title'] if F_ else ''
        kd_ = KIND9.get(feast_common(d_, re.sub(r'\s*\(translatum\)', '', ft_))) if F_ else None
        for s_, cond, v_, why_ in q_.get('alt') or []:      # 'Si de aliquo Confessore fiat Officium, ad Memoriam de Octava S. P. Dominici in Laudibus dicatur ℣. Justus ut palma' (vol. 2 p. 655, pdf 737) and the like (r2_rules.json, _octmem)
            same_ = cond.endswith('=') and cond[:-1] == kd_ and nb((vrres9(EX9(d_, F_), 'laud') or [''])[0]) == nb((v or [''])[0])      # 'conf=': only when the Office of the day has that same ℣. ('et Officium illius diei ex Communi desumatur', § XXXII n. 6)
            if s_ == sec and (cond.startswith('title:') and re.search(cond[6:], ft_) or cond == kd_ or same_): v = v_; alt_ = True
        w_ = (q_.get('vr') or {}).get(sec) if not alt_ else None
        if w_:      # '℣. de Communi unius Virginis'; '℣. de Communi unius Confessoris, secundum ordinem Memoriarum' (S. Martin, vol. 2 p. 974, pdf 1056)
            cn_ = feast_common(O['bd'], O['base']); v = memseq9(KIND9.get(cn_), 'laud' if sec == 'laud' else 'v1')[1][0] if w_ == 'ordo' else g9(_ce9(KINDC9[KIND9.get(cn_)]), sec, 'vr') or v; ordo_ = w_ == 'ordo'
    L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % c['title'], '<r>Ant.</r> %s' % a if a else ph9('Antiphona'), VR(list(v), 'la') if isinstance(v, (list, tuple)) else ph9('Versus')]
    L_ += ['<c>O</c>rémus.', cf9(re.sub(r'\s*℟\. Amen\.$', '', o)), '<r>℟.</r> Amen.'] if o else [ph9('Oratio')]
    r_ = P9('\n'.join(L_))
    if ordo_ and a: MEMTAG9[r_[0]] = (KIND9.get(feast_common(O['bd'], O['base'])), False, True, O['base'], None, sec)
    return r_
def sunsimp9(d):
    """§ XXII n. 5 (vol. 1 p. xlix, pdf 55): 'Quæcumque Octava Solemnis occurrens in Adventu, et a Septuagesima usque ad Pascha, (quo tempore Dominicis diebus debet fieri Officium de Dominica)
    in Missa, et in illa parte Officii quæ est de Dominica ... consideretur tamquam Octava Simplex': its Memoria after the Sunday's (Ordo 1884, 30 March: 'V. a cap. m. Dom. et Ann.'; 1913,
    9 March: 'm. praec. et Thom.'; 1890, 9 March: 'm. pr. et Thom.')"""
    return d is not None and d.weekday() == 6 and season(d)[0] in ('adv', 'sept', 'cin', 'quad', 'pass')
def _mprio9(c):
    """Rubr. gen. § XXXIII n. 1-2 (vol. 1 pdf 68): 'Memoria festi Simplicis, et supra, præcedit Memoriam Octavæ non solemnis; Memoria
    tamen diei Octavæ Simplicis præcedit Memoriam festi Simplicis; Memoria festi Duplicis, et supra, et Octavæ Solemnis, et supra,
    præcedit Memoriam Dominicæ, et festi Simplicis ... Memoria de Octava Simplici ... præcedunt Memorias de beata Virgine in Sabbato;
    de B. Dominico Patre nostro, Feria tertia; de sanctissimo Sacramento, Feria quinta ... Istæ autem supradictæ Memoriæ de beata
    Virgine, etc. præcedunt Memoriam festi trium Lectionum, et festi habentis solam Memoriam : hoc vero præcedit ... Memoriam
    Octavarum habentium solam Memoriam infra ipsas Octavas'"""
    O = c.get('_oct'); rk = c.get('rank') or ''
    # 20 Feb.: 'Ante alias quascumque Memorias, fiat Memoria de S. Joseph' (vol. 1 pp. 898, 902, 903; 'quæ primo omnino loco facienda est', p. 1220)
    if c['title'].startswith('S. Joseph Conf. et Sponsi'): return -2
    if c.get('_next'): return -1      # 'Semper tamen in Vesperis prima Memoria fiat de eo, de quo fiet Officium die sequenti, si alias de eo est facienda sola Memoria' (n. 2)
    if sunsimp9(c.get('_d')) and (O and O['kind'] == 'sol' or rk == 'Solemnis' and c['title'].startswith('Octava ')): return 3 if O else 1
    if O: return {'sol': 0.5, 'simp': 3, 'mem': 6}[O['kind']]      # after the Duplex (0) and the simple day (0.25) kept within it
    if c.get('_vot'): return 4
    if RV.get(rk, 0) >= 3: return 0
    # '... et similiter festum Simplex, aut Octava Simplex, quando celebrantur infra Octavas Solemnes : tunc enim si habeant primas aut secundas Vesperas impeditas a
    # festo Duplici, et supra, Memoriæ illorum præcedunt Memoriam Octavæ, infra quam celebrantur' (§ XXXIII n. 1, pdf 68; Ordo 1913, 6 May: 'In L. m. oct. Pet. Asc. Cat. et Pii')
    if rk == 'Simplex' and c.get('_d') and (in_solemn_oct9(c['_d']) or 39 < (c['_d'] - easter(c['_d'].year)).days <= 46): return 0.25      # Ordo 1913, 5 May: 'In V. m. sequ. oct. Petri, Asc. et Cath.', 6 May: 'V. a cap. de sequ. m. praec. oct. Pet. Asc. et Pii'
    if rk == 'Simplex': return 1 if c['title'].startswith('Octava ') else 2
    if rk == 'Memoria' and not c.get('_vot') and mem_at9(c['title']) == ['laud']: return 5.2      # n. 2: 'Festum habens Memoriam solam in Vesperis et Laudibus, præcedere debet festum de sola Memoria in Laudibus' (11 Sept.: S. Pudentiana, carried with S. Peter
    # Celestine, before SS. Protus and Hyacinth; Ordo 1913, 11 Sept.: 'Magd. Urb. et SS. Proti et Hyacinthi')
    return 5
def hi_lo9(entries):
    """the Memoriae before the Sunday's / feria's (Duplex and above, solemn Octaves) and after it, each in the order of § XXXIII"""
    hi = sorted([c for c in entries if _mprio9(c) < 1], key=_mprio9); lo = sorted([c for c in entries if _mprio9(c) >= 1], key=_mprio9)
    return hi, lo
def lowmem9(lo, fer, hour):
    """the Memoriae after the Sunday's, with that of the feria (Advent, Lent, Rogations) in its place: after a Simplex and a simple Octave ('Memoria de Octava
    Simplici, et Memoria de Adventu, et Quadragesima ... præcedunt Memorias de beata Virgine in Sabbato', § XXXIII n. 2, vol. 1 p. lxij, pdf 68; Ordo 1913, 14 Feb.:
    'In L. m. Cath. et fer.', 20 Feb.: 'In L. m. Jos. oct. Cath. et fer.'), before the others"""
    return comm_eye9([c for c in lo if _mprio9(c) <= 3], hour) + fer + comm_eye9([c for c in lo if _mprio9(c) > 3], hour)

# ======================= Votive Offices on weekdays (Rubr. gen. § XVII, vol. 1 pdf 51-52) =======================
# § XVII n. 2 (pdf 51-52): 'In omnibus tertiis Feriis per totum annum, præterquam in Feria tertia proxime Vigiliam Nativitatis Domini
# antecedente, et deinceps usque ad diem Octavam Epiphaniæ inclusive; et in Quadragesima usque ad Octavam Paschæ inclusive; in tertia
# Rogationum, et deinceps usque ad Octavam Corporis Christi inclusive; et infra Octavas omnes, et in Octavis, de quibus fit totum
# Officium; et in omnibus festis Simplicibus, et supra; et in Vigiliis, quæ habent proprium Officium, vel Missam; et quando Homilia vel
# Historia dominicalis juxta Rubricas illo die est recitanda : fiat Officium de B. P. N. Dominico.' n. 3: 'In omnibus quintis Feriis
# per totum annum, exceptis temporibus, quæ supra num. præcedenti pro Officio de Beato Dominico in Feria tertia excepta sunt, fiat
# Officium de Corpore Christi.' n. 4 (Wednesday, S. Thomas) only 'In omnibus Conventibus, ubi viget studium artium, simul et
# theologiæ', n. 5 by local custom, n. 7 (S. Vincent, first free Monday or Friday of the month) 'recitari potest': these three were
# left off until Joseph's ruling of 12 Dec 2026, no. 6 (VOT_EXTRA9). S. Vincent (Monday, Friday) has no free day between 14 January and 31 March 2027, and then 'nec de ipso Memoria aliqua est facienda in tali mense' (n. 7).
VOTW9 = {1: 'Officium S. P. N. Dominici', 3: 'Officium Corporis Christi'}       # d.weekday(): Tuesday, Thursday
VOTT9 = {'Officium S. Thomæ Aquinatis': 'Officium S. Thomæ Aquinátis (in Feriis quartis)', 'Officium S. P. N. Dominici': 'Officium S. P. N. Domínici (in Feriis tertiis)', 'Officium Corporis Christi': 'Officium de Córpore Christi (in Feriis quintis)',
         'Officium B. Mariæ Virginis in Sabbato': 'Officium B. Maríæ Vírginis in Sabbato'}
VOT_EXTRA9 = {2: 'Officium S. Thomæ Aquinatis'}     # § XVII n. 4 (vol. 1 p. xlvj, pdf 52); Joseph, 12 Dec 2026, no. 6: 'Wednesday St Thomas / monthly St Vincent votive Offices: always as the rubric says; no setting'
def vot_time_excl9(d):
    """the times § XVII n. 2 excepts (also for Thursday, n. 3)"""
    y = d.year; E_ = easter(y); k = (d - E_).days; s = season(d)[0]
    v = datetime.date(y, 12, 24); tue = v - datetime.timedelta(days=(v.weekday() - 1) % 7 or 7)
    if d >= tue or d <= datetime.date(y, 1, 13): return True
    if s in ('cin', 'quad', 'pass', 'tri') or (-46 <= k <= 7): return True
    if 37 <= k <= 67: return True        # Rogation Tuesday (Easter + 37) to the octave day of Corpus Christi (Easter + 67)
    return False
def _homily_day9(d):
    """§ VI / § XVII n. 2: the Homily of an impeded Sunday is read on the first free feria of the week: d is that day"""
    sun = d - datetime.timedelta(days=(d.weekday() + 1) % 7)
    if season(sun)[0] not in ('pe', 'pt', 'pasch') or not ECAL.get(sun): return False
    c0 = ECAL[sun][0]
    if not (RV.get(c0['rank'] or '', 0) >= 3 and celebrable(sun, season(sun)[0], 0, 3)): return False
    x = sun + datetime.timedelta(days=1)
    while x < d:
        if not any(RV.get(c['rank'] or '', 0) >= 1 for c in ECAL.get(x, []) if not c.get('_vot')): return False
        x += datetime.timedelta(days=1)
    return True
WHOLE9 = ('Totum Duplex', 'Duplex', 'Solemnis', 'Simplex', 'Novem Lectiones', 'Infra Octavam Solemnem', 'Infra Octavam Simplicem')
def vot_entries9(d, ents, key=None, mem_only=False):
    """the weekday's votive Office (rank 'Officium votivum', before the feasts of three lessons: § XIII n. 6, pdf 49-50 'De festo trium
    Lectionum fiet Memoria ... Idem et in Feriis tertiis, cum de B. Dominico; et in quintis, cum de SS. Sacramento; et Sabbatis, cum
    de B. Virgine agendum est'), or, when it is impeded, its Memoria (§ XVII n. 6, pdf 52; § XXXII n. 7, pdf 66-67: 'Intermittitur
    autem Memoria hujusmodi ... in festis Duplicibus, et supra, et infra Octavas Solemnissimas, et Solemnes, ac in diebus Octavis
    earum, et a secunda die Januarii usque ad diem Octavam Epiphaniæ inclusive, et in die Animarum')"""
    key = key or VOTW9.get(d.weekday()) or VOT_EXTRA9.get(d.weekday())
    if not key or hard_proper(d) or season(d)[0] in ('tri', 'pent'): return ents
    imp = mem_only or vot_time_excl9(d) or any((c['rank'] in WHOLE9 and not c['title'].startswith('Anniversárium')) or c['title'].startswith('Vigília') for c in ents) or _homily_day9(d)     # an Anniversary (Office of the Dead) does not impede it: § XVII n. 2
    if not imp:
        i = 0
        while i < len(ents) and ents[i]['rank'] in WHOLE9: i += 1
        ents.insert(i, dict(title=VOTT9.get(key, key), rank='Officium votivum', _vot=key)); return ents
    solemn = any((c.get('_oct') or {}).get('kind') == 'sol' or (c['title'].startswith('Octava ') and c['rank'] == 'Solemnis') for c in ents)
    if any(RV.get(c['rank'] or '', 0) >= 3 for c in ents) or solemn or datetime.date(d.year, 1, 2) <= d <= datetime.date(d.year, 1, 13) or animarum9(d) or ents[:1] and ents[0]['title'].startswith('Commemorátio Ómnium Fidélium'):
        return ents
    if season(d)[0] == 'nat': return ents
    ents.append(dict(title=VOTT9.get(key, key), rank='Memoria', _vot=key)); return ents
def _vr9(t):
    """'℣. A ℟. B (…)' -> [A, B]"""
    if isinstance(t, list): return t
    m = re.match(r'℣\.? (.+?) ℟\. (.+?\.)(?:\s*\(.*\))?$', (t or '').strip()); return [m.group(1), m.group(2)] if m else None
def _vcap9(V, x):
    """a chapter: [ref, text], '1. Cor. 11. Text', or a reference to the chapter of I Vespers ('Dóminus Jesus., pag. 144*.', 'Quasi
    stella matutína., ut in Vesperis.')"""
    if isinstance(x, list): return x
    if not isinstance(x, str): return None
    m = re.match(r'^((?:\d\. )?[A-Z][a-z]+\. \d+\.) (.{40,})$', x)
    if m: return [m.group(1), m.group(2)]
    v1 = (V.get('v1') or {}).get('cap'); c = _vcap9({}, v1) if v1 and v1 is not x else None
    if c and nb(x)[:12] and nb(c[1]).startswith(nb(re.split(r'[.,]', x)[0])[:12]): return c
    return None
def _vhy9(x, d, title):
    if not isinstance(x, str) or 'Communi' in x: return None
    return hyc9(re.split(r'\s*\(', x)[0].strip(), d, title)
def _vor9(V):
    o = (V.get('v1') or {}).get('oratio') or (V.get('oratio') or [None])[0]
    return re.sub(r'\s*Per\.$', ' Per Dóminum.', o) if isinstance(o, str) else None
def votmem9(key, d, where):
    """(title, ant, ℣., prayer) of the Memoria of a votive Office: the rubric printed at its end (Dominic p. 139*, Corpus Christi);
    Our Lady on Saturday: 'Ad Benedictus vel ad Memoriam in Laudibus' of the season"""
    V = _EJ9['commons'].get(key) or {}; title = VOTT9.get(key, key)
    if key == 'Officium B. Mariæ Virginis in Sabbato':
        sec = _satkey9(d)
        if where == 'laud':
            LA = _satsec9(SATB9.get('laud') or '').get(sec) or {}; lvr = _satvr9((re.search(r'^(℣\. Elégit.+)$', SATB9.get('laud') or '', re.M) or [None, ''])[1])
            return title, LA.get('ant'), lvr, LA.get('or')
        VA = _satsec9(SATB9.get('v1') or '').get(sec) or {}; vv = _satvr9((re.search(r'^(℣\. Ora pro nobis.+)$', SATB9.get('v1') or '', re.M) or [None, ''])[1])
        return title, VA.get('ant'), vv, VA.get('or')
    r = ' '.join(x for x in V.get('rubrics') or [] if isinstance(x, str) and 'intermittitur' in x)
    if where == 'laud':
        m = re.search(r'in Laudibus (?:vero )?per Añam ([^.]+)\.,? ℣\. ([^.]+)\.', r); a0 = m.group(1) if m else None
        a = (V.get('laud') or {}).get('ben'); v = _vr9((V.get('laud') or {}).get('vr'))
        if m and m.group(2).startswith('de Communi'):     # '℣. de Communi unius Confessoris' (p. 139*): the Common's ℣. at Lauds
            v = g9(eye_common9('conf', tp_of(d)), 'laud', 'vr'); v = v if isinstance(v, list) else None
    else:
        m = re.search(r'in Vesperis per Añam ([^.]+)\.,? ℣\. ([^.]+)\.', r); a0 = m.group(1) if m else None
        a = (V.get('v1') or {}).get('mag'); v = _vr9((V.get('v1') or {}).get('vr'))
    if key == 'Officium S. Thomæ Aquinatis':      # his Office prints no rubric for the Memoria: 'Sanctorum Memoria fiat per Antiphonas proprias ... quæ notantur in Vesperis, vel Laudibus' (§ XXXII n. 6,
        # p. lxj, pdf 67), the same as within his octave (pp. 958-959, pdf 1044-1045): Lauds 'Collaudétur Christus Rex glóriæ' with the ℣. of the Common, Vespers 'O Thoma, laus et glória' ℣. Ora pro nobis
        if where == 'laud': v = g9(eye_common9('conf', tp_of(d)), 'laud', 'vr'); v = v if isinstance(v, list) else None
        return title, a, v, _vor9(V)
    if not (m and a and a.startswith(a0)): a = None
    return title, a, v, _vor9(V)
# the heading of the Memoria of a votive Office: 'Ad Memoriam de S. P. N. Dominico' (Holy Week, p. 420, pdf 506); the others after it
VOTM9 = {'Officium S. Thomæ Aquinatis': 'Memoria de S. Thoma Aquináte', 'Officium S. P. N. Dominici': 'Memoria de S. P. N. Domínico', 'Officium Corporis Christi': 'Memoria de Córpore Christi',
         'Officium B. Mariæ Virginis in Sabbato': 'Memoria de B. Maria Virgine'}
def votcomm9(c, hour):
    t, a, v, o = votmem9(c['_vot'], c['_d'], 'laud' if hour == 'Laudes' else 'v1'); t = VOTM9.get(c['_vot'], t)
    if season(c['_d'])[0] in ('sept',) and a: a = re.sub(r',\s*allelúia(?=\.$)', '', a)
    L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % t, '<r>Ant.</r> %s' % a if a else ph9('Antiphona'), VR(list(v), 'la') if v else ph9('Versus')]
    L_ += ['<c>O</c>rémus.', cf9(re.sub(r'\s*℟\. Amen\.$', '', o)), '<r>℟.</r> Amen.'] if o else [ph9('Oratio')]
    return P9('\n'.join(L_))
VOTVESP9 = False    # the Memoria of an impeded votive Office at Vespers: which Vespers (the eve's or the day's) is a question for Joseph
VOT_SAT9 = True     # I Vespers of the Saturday Office of Our Lady on Friday evening ('Feria sexta præcedenti in Vesperis Psalmi feriales cum suis Antiphonis', p. 150*)
def satmem9():
    """the Memoria of Our Lady on a Saturday whose Office is not of her (§ XXXII n. 7, vol. 1 pdf 66: 'In omnibus Sabbatis per totum
    annum in Vesperis, et Laudibus fiat Memoria de beata Virgine, quotiescumque de ipsa non agitur'), within the exceptions of n. 7;
    the seasons where the Saturday Office is built (sat_bvm9), and Lent (where it is not said: § XVII n. 1)"""
    for d in list(ECAL):
        if d.weekday() != 5 or hard_proper(d) or season(d)[0] not in ('adv', 'pe', 'sept', 'pt', 'cin', 'quad', 'pass'): continue
        if season(d)[0] == 'pass' and (d - (easter(d.year) - datetime.timedelta(days=7))).days >= 0: continue
        if season(d)[0] not in ('cin', 'quad', 'pass') and sat_bvm9(d): continue
        ECAL[d] = vot_entries9(d, ECAL[d], 'Officium B. Mariæ Virginis in Sabbato', mem_only=True)
# the four Anniversaries of the dead, as the list 'Anniversaria Defunctorum in toto Ordine celebranda' announces them (vol. 1 pp. xxxiv-xxxvj, pdf 38-40), and on 4 February the
# Obitus of the Master that stands beside the first: {beginning of the calendar's title: (what the Lector says, its English, the Obitus' prayer said with it)}
ANNIV9 = {'Anniversárium Patrum': ('Anniversárium Patrum et Matrum. <n>Novem Lectiones.</n>\nItem Obitus venerábilis Fratris Vincéntii Ajéllo Lucaniénsis in regno Neapolitáno, Septuagesimisecúndi Magístri Ordinis.',
                                   'Anniversary of the Fathers and Mothers. <n>Nine lessons.</n>\nAlso the obit of the venerable Brother Vincent Ajello of Lucania in the kingdom of Naples, seventy-second Master of the Order.', True),
          'Anniversárium sepult': ('Anniversárium ómnium sepultórum in Cœmetériis nostris. <n>Novem Lectiones.</n>', 'Anniversary of all who are buried in our cemeteries. <n>Nine lessons.</n>', False),
          'Anniversárium Famili': ('Anniversárium familiárium et benefactórum Ordinis nostri. <n>Novem Lectiones.</n>', 'Anniversary of the familiars and benefactors of our Order. <n>Nine lessons.</n>', False),
          'Anniversárium Ómnium': ('Anniversárium ómnium Fratrum et Sorórum Ordinis nostri. <n>Novem Lectiones.</n>', 'Anniversary of all the Brothers and Sisters of our Order. <n>Nine lessons.</n>', False)}
def annivmove9():
    """'Anniversarium quodlibet eo die, quo positum est in Breviario, debet celebrari : nisi in illo die occurrerit Dominica, aut festum de præcepto, vel Totum Duplex, quod ceteris ejusdem ritus in
    concomitantia sit præponendum, aut Feria iv. Cinerum : quo in casu Anniversarium transfertur in sequentem diem similiter non impeditam' (vol. 1 p. 175*, pdf 1481): of these only the Sunday and Ash
    Wednesday can meet the four days"""
    for d in sorted(ECAL):
        for c in [c for c in ECAL[d] if c['title'].startswith('Anniversárium')]:
            e = d
            while e.weekday() == 6 or (easter(e.year) - e).days == 46: e += datetime.timedelta(days=1)
            if e != d:
                ECAL[d] = [x for x in ECAL[d] if x is not c]
                if e in ECAL: ECAL[e] = ECAL[e] + [dict(c, _d=e) if '_d' in c else dict(c)]
import obitus09
def dead9(d, H):
    """the Office of the Dead on the four Anniversaries, a section of its own after Compline as in the 1954 Office: 'Anniversarium quodlibet eo die, quo positum est in Breviario, debet celebrari', moved to the next free day
    from a Sunday, a feast of precept, a Totum Duplex or Ash Wednesday (vol. 1 pp. 174*-175*, pdf 1480-1481); the rows, read on pp. 174*-193* (pdf 1480-1499), are fix/defunctorum09.json"""
    if not any(c['title'].startswith('Anniversárium') for c in ECAL.get(d, [])): return
    H['Defunctorum'] = []
    for r in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 'defunctorum09.json'), encoding='utf-8'))['rows']:
        k = [hashlib.sha1((('en' if i else '') + t).encode()).hexdigest()[:10] for i, t in enumerate(r)]
        for x, t in zip(k, r): COMMON[x] = t
        H['Defunctorum'].append(k)
def annivprime9(d, H):
    """Prime of an Anniversary: 'antequam dicatur Commemoratio Fratrum, dicendum est : ... Anniversarium ... ut infra notatur. Et illico subjungat Lector Item Commemoratio Fratrum' (vol. 1 p. xxxiv, pdf 38);
    after Fidélium ánimæ 'dicatur ... Psalmus 129. De profúndis. (ut in Psalterio ad Vesperas Feriæ quartæ), cum Versu Réquiem ætérnam. et in fine ℣. A porta ínferi.'; 'Si recitatum fuerit Anniversarium, dicto
    Ps. De profúndis., ℣. A porta ínferi., Dóminus vobíscum., Orémus., ut supra, sequitur Oratio : Deus indulgentiárum'; 'Si eadem die Anniversarium et Obitus inciderint, sub una conclusione dicatur utraque
    Oratio' (p. 27, pdf 113). The Master of 4 February has no P (which 'indicat Magistrum Ordinis qui Pontificali dignitate fuerit insignitus'): Sacerdotáli"""
    # said with the Martyrology, which Prime reads for the next day: 'Si vero illo die mensis qui pronuntiatus est in Martyrologio, aliquis Magister Ordinis obierit, vel Anniversarium fuerit' (Cæremoniale 1869, n. 298,
    # p. 76; Ordo 1913, 9 Nov.: 'Cras Anniv. OO. Frat. et Sor.')
    dn = d + datetime.timedelta(days=1)
    c = next((c for c in ECAL.get(dn, []) if c['title'].startswith('Anniversárium')), None); O_ = obitus09.OBITS.get((dn.month, dn.day)); R = []
    if not (c or O_) or not H.get('Prima'): return
    la, en_, ob = next(v for k, v in ANNIV9.items() if c['title'].startswith(k)) if c else (O_[0], O_[1], O_[2:])
    if c and O_ and not ob: la, en_, ob = la + '\nItem ' + O_[0], en_ + '\nAlso ' + O_[1][0].lower() + O_[1][1:], O_[2:]     # a moved Anniversary meeting an Obitus
    if ob is True: ob = (1, False)
    for r in H['Prima']:
        t = COMMON[r[0]]
        if not t.startswith('<h>Commemoratio defunctorum'): R.append(r); continue
        assert t.count('\nCommemorátio Fratrum') == 1, d
        R.append(P9(t.replace('\nCommemorátio Fratrum', '\n' + la + '\nItem Commemorátio Fratrum')))      # the English of these lines: en09.py
        # the rubrics of p. 27, whole and in the page's words
        r1 = ('Si recitatus fuerit Obitus alicujus Magistri Generalis, immediate post Fidélium ánimæ. dicatur pro ejus anima Psalmus 129. De profúndis. (ut in Psalterio ad Vesperas Feriæ quartæ), cum Versu Réquiem ætérnam. et in fine ℣. A porta ínferi.',
              'If the obit of a Master General has been read out, immediately after Fidélium ánimæ is said for his soul Psalm 129, De profúndis (as in the Psalter at Vespers of Wednesday), with the verse Réquiem ætérnam, and at the end ℣. A porta ínferi.')
        r2 = ('Si recitatum fuerit Anniversarium, dicto Ps. De profúndis., ℣. A porta ínferi., Dóminus vobíscum., Orémus., ut supra, sequitur Oratio:', 'If an Anniversary has been read out, when Ps. De profúndis, ℣. A porta ínferi, Dóminus vobíscum and Orémus have been said as above, the prayer follows:')
        r3 = ('Si eadem die Anniversarium et Obitus inciderint, sub una conclusione dicatur utraque Oratio, deinde: Requiéscant in pace. ℟. Amen.', 'If an Anniversary and an obit fall on the same day, both prayers are said under one conclusion, then: May they rest in peace. ℟. Amen.')
        R.append(put('<h>Psalmus 129. De profúndis</h>\n⟦f⟧<n>%s</n>\n<r>Psalmus 129</r>\n§12.L129\nRéquiem ætérnam dona eis Dómine: * et lux perpétua lúceat eis.' % r1[0],
                     '<h>Psalm 129. De profúndis</h>\n⟦f⟧<n>%s</n>\n<r>Psalm 129</r>\n§12.E129\nEternal rest give to them, O Lord: and let perpetual light shine upon them.' % r1[1]))
        vr = lambda a, b: '⟦s⟧<r>℣.</r> %s\n⟦s⟧<r>℟.</r> %s\n' % (a, b); po = obitus09.prayer(*ob) if ob else None
        pa = ('Deus indulgentiárum Dómine, da animábus famulórum famularúmque tuárum, quorum anniversárium depositiónis diem commemorámus, refrigérii sedem, quiétis beatitúdinem et lúminis claritátem.',
              'O God, the Lord of all pardon, grant to the souls of thy servants and handmaids, the anniversary of whose burial we keep, a place of refreshment, the blessedness of rest, and the brightness of light.')
        body = lambda i, per: (('⟦f⟧<n>%s</n>\n' % r2[i] if c else '') + ('⟦f⟧<n>%s</n>\n' % r3[i] if c and ob else '') + (pa[i] + ('' if ob else per) if c else '') + ('\n' if c and ob else '') + (po[i] if ob else ''))
        R.append(put('<r>℣.</r> A porta ínferi.\n<r>℟.</r> Erue Dómine ánimas eórum.\n' + vr('Dóminus vobíscum.', 'Et cum spíritu tuo.') + '⟦l⟧<r>℣.</r> Dómine exáudi oratiónem meam.\n⟦l⟧<r>℟.</r> Et clamor meus ad te véniat.\nOrémus.\n'
                     + body(0, ' Per Christum Dóminum nostrum.') + '\n<r>℟.</r> Amen.\nRequiéscant in pace.\n<r>℟.</r> Amen.',
                     '<r>℣.</r> From the gate of hell.\n<r>℟.</r> Deliver their souls, O Lord.\n' + vr('The Lord be with you.', 'And with thy spirit.') + '⟦l⟧<r>℣.</r> O Lord, hear my prayer.\n⟦l⟧<r>℟.</r> And let my cry come unto thee.\nLet us pray.\n'
                     + body(1, ' Through Christ our Lord.') + '\n<r>℟.</r> Amen.\nMay they rest in peace.\n<r>℟.</r> Amen.'))
    H['Prima'] = R
def votday9(d):
    """the votive Office said on d (its key), or None"""
    return next((c['_vot'] for c in ECAL.get(d, []) if c.get('_vot') and c['rank'] == 'Officium votivum'), None)
def _memrow9(m):
    """a Memoria printed inside the votive Office ({'of', 'ant', 'vr', 'oratio'}): the Memoria of St Francis in the Office of St Dominic"""
    if not isinstance(m, dict) or not m.get('ant'): return None
    v = _vr9(m.get('vr')); o = m.get('oratio')
    if o and re.search(r'ut supra', o): o = None
    return m.get('of'), m['ant'], v, o
def votive9(d, s, w, key):
    """the Hours of a weekday votive Office, Matins to None ('Dicta Nona terminatur hoc Officium'; Vespers are of the feria);
    § XVII n. 8 (pdf 52): 'Officia hujusmodi votiva terminantur in Nona. In Matutinis dicitur Canticum TE DEUM. extra Septuagesimam'"""
    V = _EJ9['commons'][key]; title = VOTT9.get(key, key); tp = tp_of(d); sept = s == 'sept'
    def na(a):
        a = re.sub(r'\s*\((?:Super Psalmos|Ante Laudes)\)$', '', a or '') or None
        if a and sept: a = re.sub(r',\s*allelúia(?=\.$)', '', a)
        return a
    conf = key == 'Officium S. P. N. Dominici'; C_ = eye_common9('conf', tp) if conf else {}
    M = V.get('mat') or {}; out = {}
    oratio = _vor9(V)
    # Matins
    rows = [antemat9(), lib_row('mat_incipit', lambda t, l: laus(t, l, s))]
    iv = M.get('invit'); rows.append(lat9(invit_row(iv, 9)) if iv else P9('<h>Invitatorium</h>\n' + ph9('Invitatorium')))
    rows.append(hyrow9(_vhy9(M.get('hymn'), d, title)))
    if conf: PS = EYEPS9['conf'][0]
    else:
        m_ = re.findall(r'Psalmus (\d+)\.', M.get('psalms_note') or ''); PS = [[int(x) for x in m_[i:i + 3]] for i in (0, 3, 6)] if len(m_) == 9 else None
    a1 = na((M.get('nants') or [None])[0])
    if PS:
        ps = PS[0] if tp else [p_ for g in PS for p_ in g]
        if tp: a1 = None       # the Paschal antiphon is printed apart (not yet read): never the other season's
        rows += ps_rows9([[p_] for p_ in ps], None, ('In Nocturno', 'Nocturn'), single=a1) if a1 else ps_rows9([[p_] for p_ in ps], [None] + [False] * (len(ps) - 1), ('In Nocturno', 'Nocturn'))
    else: rows.append(P9('<h>In Nocturno</h>\n' + ph9('Psalmi')))
    nv = _vr9(M.get('nvr')); rows.append(P9(vr9(nv) if nv and not tp else ph9('Versus')))
    R = M.get('resp') or {}
    if tp: R = {}      # 'Tempore vero Paschali dicantur tria Responsoria de Communi ... ejusdem Temporis' (not wired)
    fer = fer_les9(d, s, w); bs = 2 if any('In illo témpore' in x for x in fer.get(1, [])) else 0
    for n in (1, 2):
        L_ = ['<h>Lectio %s</h>' % ROMN[n], '<r>℣.</r> Jube, domne, benedícere.', '<r>Benedictio.</r> ' + BEN[bs][n - 1], '<r>℟.</r> Amen.']
        L_ += fer[n] if fer.get(n) else [ph9('Lectio de Scriptura currente')]
        L_ += ([] if any('Convertímini ad me' in x for x in (fer.get(n) or [])[-2:]) else ['Tu autem, Dómine, miserére nostri.\n<r>℟.</r> Deo grátias.']) + ['\n<h>Responsorium %s</h>\n' % ROMN[n] + (resp9L(R.get(str(n))) if R.get(str(n)) else ph9('Responsorium'))]
        rows.append(P9('\n'.join(L_)))
    mon = ['JANUARIO', 'FEBRUARIO', 'MARTIO', 'APRILI', 'MAIO', 'JUNIO', 'JULIO', 'AUGUSTO', 'SEPTEMBRI', 'OCTOBRI', 'NOVEMBRI', 'DECEMBRI'][d.month - 1]
    l3 = (M.get('lessons') or {}).get('3 MENSE ' + mon); h3 = t3 = None
    if l3:
        m_ = re.match(r'^(.*?)\s*Lectio iij\.\s*(.+)$', l3, re.S)
        if m_: h3, t3 = m_.group(1).strip() or None, re.sub(r'(\w)- (\w)', r'\1\2', m_.group(2).strip())
    rows.append(lesson9r(3, t3, head=h3, bless=BEN[bs][2], resp=R.get('3')))
    if tdeum9(s): rows.append(tedeum9())
    out['Matutinum'] = rows
    # Lauds
    LA = V.get('laud') or {}
    al = _vr9(re.sub(r'\s*\(Ante Laudes\)$', '', LA.get('vr_before') or ''))
    inc_la, _ = ordl9('incipit_laud')
    rows = [P9(laus(inc_la.replace('<h>Incipit</h>\n', '<h>Incipit</h>\n' + (VR(al, 'la') if al and not tp else ph9('Versus')) + '\n'), 'la', s))]
    lant = na((LA.get('ants') or [None])[0]) if not tp else None
    rows += psalm_rows(P['LAUDS_SUN'], None, single=lant) if lant else psalm_rows(P['LAUDS_SUN'], [None] * 5)
    rows.append(capblk9(_vcap9(V, LA.get('cap')), _vhy9(LA.get('hymn'), d, title), _vr9(LA.get('vr'))))
    rows.append(gospel_row('b', na(LA.get('ben')) if not tp else None))
    rows.append(orblk9(oratio))
    # Rubr. gen. § XXXIII n. 2 (vol. 1 p. lxij): the Memoria of a feast of three lessons or of a feast 'habentis solam Memoriam' 'præcedit
    # Memoriam de S. Patre Francisco Feria tertia faciendam, et Memoriam Octavarum habentium solam Memoriam infra ipsas Octavas'
    lo_ = hi_lo9([dict(c, _d=d) for c in ECAL.get(d, []) if not (c.get('_vot') and c['rank'] == 'Officium votivum')])[1]
    rows += comm_eye9([c for c in lo_ if _mprio9(c) < 6], 'Laudes')
    fm = _memrow9(LA.get('memoria'))
    if fm and not tp:
        vm = _memrow9((V.get('v1') or {}).get('memoria'))
        o_ = fm[3] or (vm[3] if vm else None)
        L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % fm[0], '<r>Ant.</r> %s' % fm[1], VR(list(fm[2]), 'la') if fm[2] else ph9('Versus')]
        L_ += ['<c>O</c>rémus.', cf9(re.sub(r'\s*Per\.$', ' Per Dóminum.', o_)), '<r>℟.</r> Amen.'] if o_ else [ph9('Oratio')]
        rows.append(P9('\n'.join(L_)))
    rows += comm_eye9([c for c in lo_ if _mprio9(c) >= 6], 'Laudes')
    rows.append(conclusio9(False))
    out['Laudes'] = rows
    # Little Hours
    dox = None
    m_ = re.search(r'Hymni ad Primam, Tertiam, Sextam et Nonam sic concludantur: (.+?\. Amen\.)', ' '.join(x for x in V.get('rubrics') or [] if isinstance(x, str) and 'Extra Tempus Paschale' in x))
    if m_ and not tp: dox = [m_.group(1).replace(' / ', '\n')]
    pa = na(LA.get('ants', [None])[0]) if not tp else None
    PR = V.get('prime') or {}; pv = re.search(r'cum ℣\. (.+?\.)', PR.get('note') or '')
    out['Prima'] = prime9(d, s, {'prime': {'vr': [pv.group(1)]} if pv else {}}, pa, dox=dox)
    for hour, k_ in (('Tertia', 'terce'), ('Sexta', 'sext'), ('Nona', 'none')):
        X = V.get(k_) or {}
        cap = _vcap9(V, X.get('cap'))
        resp = _satbr9(X['resp']) if isinstance(X.get('resp'), str) else None; vr = _vr9(X.get('vr'))
        if conf and not resp:
            CX = C_.get(k_) or {}; resp = CX.get('resp') if isinstance(CX.get('resp'), list) else None; vr = vr or (CX.get('vr') if isinstance(CX.get('vr'), list) else None)
        a = na(X.get('ant')) if not tp else None
        rows = little9(d, s, {HSEC9[hour]: {'cap': cap, 'resp': resp, 'vr': vr}}, hour, a, oratio, dox=dox)
        if hour == 'Nona': rows.insert(-1, note9('Dicta Nona terminatur hoc Officium.'))
        out[hour] = rows
    return out
def votv1_9(d, s, w, key, comms):
    """I Vespers of a votive Office on the evening before: 'Feria ... præcedenti in Vesperis Psalmi feriales cum suis Antiphonis'
    (pp. 133*, 143*, 150*), then its Chapter, Hymn, ℣., Magnificat antiphon and prayer, and the Memoriae"""
    V = _EJ9['commons'][key]; title = VOTT9.get(key, key); X = V.get('v1') or {}
    rows = vespers(d, s, w); ps = cut_psalms9(rows)
    if not ps: return None
    if key == 'Officium B. Mariæ Virginis in Sabbato':
        sec = _satkey9(d + datetime.timedelta(days=1)); VA = _satsec9(SATB9.get('v1') or '').get(sec) or {}
        vv = _satvr9((re.search(r'^(℣\. Ora pro nobis.+)$', SATB9.get('v1') or '', re.M) or [None, ''])[1])
        cap, hy, vr, mg, o = SAT_CAP9, hyc9('Ave maris stella', d, title), vv, VA.get('ant'), VA.get('or')
        fm = None
    else:
        cap, hy, vr, mg, o = _vcap9(V, X.get('cap')), _vhy9(X.get('hymn'), d, title), _vr9(X.get('vr')), X.get('mag'), _vor9(V)
        fm = _memrow9(X.get('memoria'))
    if season(d + datetime.timedelta(days=1))[0] == 'sept' and mg: mg = re.sub(r',\s*allelúia(?=\.$)', '', mg)
    out = ps + [capblk9(cap, hy, vr), gospel_row('m', mg), orblk9(o)]
    if fm:
        L_ = ['<h>Commemoratio</h>', '<n>%s</n>' % fm[0], '<r>Ant.</r> %s' % fm[1], VR(list(fm[2]), 'la') if fm[2] else ph9('Versus')]
        L_ += ['<c>O</c>rémus.', cf9(re.sub(r'\s*Per\.$', ' Per Dóminum.', fm[3])), '<r>℟.</r> Amen.'] if fm[3] else [ph9('Oratio')]
        out.append(P9('\n'.join(L_)))
    return out + comms + [conclusio9(False)]

def preces9(d):
    """Rubr. gen. § XXXIX (p. liv): Preces daily at Prime and Compline, “nisi in Dominica die, festis Duplicibus, et supra, et in omnibus
    diebus Octavarum Solemnium, et supra, et infra has Octavas”; the octaves of Christmas, Easter and Pentecost are the proper seasons"""
    if hard_proper(d) or (d.weekday() + 1) % 7 == 0 or season(d)[0] in ('nat', 'tri', 'pent') or in_solemn_oct9(d): return False
    return day_rank(d) < 3
def gospel9(d, rkname):
    """p. 300: the Gospel at Pretiosa "omnibus diebus Dominicis, et festis Simplicibus et supra, ... Feria iv. in Capite Jejunii ...
    quotidie infra Octavas Solemnes, et Solemnissimas"; “Ceteris vero diebus legendum est de Constitutionibus”"""
    # p. 300 in full (vol 1 pdf 386, read on the page 10 Dec 2026): "omnibus diebus Dominicis, et festis Simplicibus et supra, et in die
    # Octava Octavæ Simplicis, non vero infra Octavam Simplicem. Item in Vigilia Nativitatis Domini ... Item Feria iv. in Capite
    # Jejunii, et Feria v. in Cena Domini. Item in Vigilia Paschæ, et Pentecostes, et quotidie infra Octavas Solemnes, et
    # Solemnissimas. Item in Commemoratione omnium Fidelium Defunctorum." (Tres Lectiones is below Simplex: Constitutions)
    w = (d.weekday() + 1) % 7; E = easter(d.year); k = (d - E).days
    vig = (d.month, d.day) == (12, 24) or k in (-3, -1, 48)          # Vigil of Christmas; Cena Domini; Vigil of Easter; Vigil of Pentecost
    souls = animarum9(d)                                             # All Souls, on whatever day the build keeps it
    # the octaves of the Proper of Time that are Solemn (Easter, Pentecost, Christmas, Epiphany) and Ascension and Corpus Christi:
    # the wholly proper days come here with no rank name, and in_solemn_oct9 covers the saints' octaves only
    md = (d.month, d.day); tempo = 0 <= k <= 7 or 39 <= k <= 46 or 49 <= k <= 67 or md >= (12, 25) or md in ((1, 1), (1, 6), (1, 13))
    # the octave of the Epiphany is Simplex: 'in die Octava Octavæ Simplicis, non vero infra Octavam Simplicem'; its own page: 'AD PRETIOSA. Legendum est de
    # Constitutionibus.' (vol. 1 p. 260, pdf 346; Ordo 1913, 7 Jan.: 'Constit. et Preces in Prima ... Ita fit per tot. oct., cum de ea agitur')
    return w == 0 or rkname in ('Totum Duplex', 'Duplex', 'Solemnis', 'Simplex') or in_solemn_oct9(d) or (season(d)[0] == 'cin' and w == 3) or vig or souls or tempo
def pretg9(d):
    """in Paschaltide, when Matins has no homily: the Gospel 'AD PRETIOSA' of the feast. 'Semper legatur de Evangelio festi' (vol. 1 p. 300, pdf 386): the one printed (r2_rules.json, _pret; the
    others are found by fill09.py in read09/pretiosa1909.json); on a feast of nine lessons moved after Easter the Gospel its page names for the third Nocturn (_hom); on an octave day that has
    the Sunday's homily 'dicatur ad Pretiósa. Evangelium Dominicæ' (p. 1144, pdf 1230; p. 1042, pdf 1128)"""
    if 61 <= (d - easter(d.year)).days <= 66 and d.weekday() != 6 and not feast_day(d):      # 'quotidie infra Octavas Solemnes, et Solemnissimas ... semper legatur de Evangelio festi' (p. 300); the Gospel 'AD PRETIOSA' of the octave day (vol. 2 p. 189, pdf 271)
        return '⟦c⟧<r>Secúndum Joánnem. Cap. 6.</r>\n⟦c⟧<c>I</c>n illo témpore: Dixit Jesus turbis Judæórum: Caro mea, vere est cibus: et sanguis meus, vere est potus. Tu autem Dómine miserére nostri.\n⟦c⟧<r>℟.</r> Deo grátias.'
    FX = feast_day(d); g = None; h = None
    # 11 August: 'IN III. NOCTURNO. Homilia Dominicæ' (vol. 2 p. 684, pdf 766), and when another Gospel's homily is read 'in Pretiósa legetur illud Evangelium quod lectum est in Matutinis' (vol. 1 p. 300,
    # pdf 386); Ordos 1884, 1890, 1913, 11 Aug.: 'cuius Evang. in Pret.'
    dom_ = bool(FX) and not tp_of(d) and d.weekday() != 6 and (FX['fe']['title'].startswith('Octava S. P. N. Domínici') or re.sub(r'\s*\(translatum\)', '', FX['fe']['title']) in N3DOM9)
    t = re.sub(r'\s*\(translatum\)', '', FX['fe']['title']) if FX else ''
    if not dom_ and (not FX or FX.get('oct') or not tp_of(d) and len(R2_9['_pret'].get(t) or ()) < 4): return None      # _pret with a page of its own: a feast that fill09.py does not know, in any season
    if dom_ or _homily_day9(d) and (t in HOMDOM9 or isinstance((PFIX.get(t + ' — Tempore Paschali') or {}).get('homily_form'), dict)):
        g = ((ent9(d - datetime.timedelta(days=(d.weekday() + 1) % 7)) or {}).get('mat') or {}); g = g.get('gospel1') or g.get('gospel7')
    elif isinstance((PFIX.get(t + ' — Tempore Paschali') or {}).get('pretiosa'), list):      # Patrocinium S. Joseph (vol. 1 p. 681, pdf 767)
        P_ = PFIX[t + ' — Tempore Paschali']['pretiosa']; m_ = re.match(r'Secúndum (\S+)\. Cap\. (\d+)', P_[0]); h = m_.groups() if m_ else None; g = re.sub(r'\s*Tu autem Dómine.*$', '', P_[1])
    elif t in R2_9['_pret']: h = R2_9['_pret'][t][:2]; g = R2_9['_pret'][t][2]
    elif any(x['g'] and FL9.same(t, x['title']) for x in FL9.PRET): return None
    else:
        h9 = R2_9['_hom'].get(t); g = ((EYEC9.get(h9['c']) or {}).get('mat') or {}).get('gospel7') if isinstance(h9, dict) else None
    if not g: return None
    g = re.sub(r'\s*(?:Et réliqua|Tu autem)\.$', '', re.sub(r'</?c>', '', g)); h = h or FL9.heading(g)
    if not h: print('Pretiosa: no Evangelist for', d, g[:60]); return None
    return '⟦c⟧<r>Secúndum %s. Cap. %s.</r>\n⟦c⟧%s Tu autem Dómine miserére nostri.\n⟦c⟧<r>℟.</r> Deo grátias.' % (FL9.NAME.get(FL9.K(h[0]).strip(), h[0]), h[1], g)
def pretgosp9(e):
    """the Gospel a day of the Proper of Time prints under 'AD PRETIOSA. Evangelium.' (Christmas: 'Secúndum Joánnem. Cap. 1. In princípio erat
    Verbum', vol. 1 p. 213, pdf 299, not the first Gospel of its Matins); None when the page prints none (then fill09.py: vol. 1 p. 300)"""
    for r in e.get('rubrics') or []:
        m = re.match(r'Ad Pretiosa\. .*?Secúndum (Matth[æǽ]um|Marcum|Lucam|Joánnem)\. Cap\. (\d+)\. (.+?) Tu autem Dómine\.?$', r)
        if m: return '⟦c⟧<r>Secúndum %s. Cap. %s.</r>\n⟦c⟧%s Tu autem Dómine miserére nostri.\n⟦c⟧<r>℟.</r> Deo grátias.' % (m.group(1), m.group(2), cf9(m.group(3)))
    return None
# Ash Wednesday, after None (vol. 1 p. 355, pdf 441), whole
PSPEN9 = ('⟦c⟧<n>Hodie, finita Nona, Fratres in choro prostrati dicant septem Psalmos Pœnitentiales, terminando quemlibet per Glória Patri., et in fine Añam Ne reminiscáris., uti pag. 193*. habetur. '
          'Exsistentes vero extra chorum ad eos recitandos non teneantur. Deinde dicatur: Kyrie eléison. Christe eléison. Kyrie eléison. Pater noster. Quo finito dicat Prior. '
          'Et ne nos indúcas. cum ℣℣., Oratione et Absolutione, ut pag. 198*. notatum est.</n>',
          '⟦c⟧<n>Today, when None is ended, the friars, prostrate in choir, say the seven Penitential Psalms, ending each with Glory be to the Father, and at the end the antiphon '
          'Remember not, as it is given on p. 193*. Those who are outside the choir are not bound to recite them. Then is said: Kyrie eleison. Christe eleison. Kyrie eleison. Our Father. When this is ended the '
          'Prior says, And lead us not, with the versicles, the prayer and the Absolution, as is noted on p. 198*.</n>')
# The Litany of the Saints in choir on the evening before a feria: 'POST Completorium, quantumvis ea die solemne festum fuerit; si nihilominus die sequenti fiat Officium de Feria ... semper legantur
# sero præcedenti, in choro Litaniæ Sanctorum cum Psalmo Deus in adjutorium. ... Exceptis Vigilia Nativitatis Domini, Feria quinta in Cena Domini, et Feria sexta in Parasceve'; 'fratres debent esse
# genuflexi, aut (si fuerint factæ prostrationes in Vesperis) prostrati'; 'Qui autem tunc non fuerint in choro, ad eas recitandas minime teneantur' (§ XXXVIII n. 1, 2, vol. 1 pp. lxiij-lxiv, pdf 69-70; p. 156,
# pdf 242; Palm Sunday, p. 418, pdf 504; Monday and Tuesday of Holy Week, with the Discipline, pp. 421, 423, pdf 507, 509; Ordo 1913, 4 Feb., 17-18 Mar.); the page's own references left out
import lit09
def _PS9(n):
    def f(lg): k = psref(n, lg)[1:]; return SH[k[:2]][k].split('\n')
    return f
def litrows9(d, H):
    """after Compline: on Saturday the Litany of Our Lady after the Salve Regína with its versicle and prayer, before the antiphon of S. Dominic (vol. 1 pp. 154-156, pdf 240-242: 'Omni Sabbato per totum
    annum'); in choir the Litany of the Saints before a feria (pp. 156-159), Psalm 69 with the Preces and Orations alone before the Vigil of Pentecost and the Rogation ferias (p. 159), 'Ad Disciplinas' on the
    evening of a feria (§ XXXVIII n. 4; p. 160), all written out (lit09.py; Joseph, 22 Dec. 2026: nothing of the book is left out)"""
    C = H.get('Completorium')
    if not C: return
    if d.weekday() == 5:
        i = next((i for i, r in enumerate(C) if COMMON[r[0]].startswith('<h>Salve Regina</h>')), None)
        if i is not None:
            C.insert(i + 1, put(*lit09.bvm(-1 <= (d - easter(d.year)).days <= 54)))     # finish09.py puts it before 'De S. P. N. Dominico', which stands in the same piece; the form of Paschal time from Holy Saturday ('dicatur Aña Salve Regína., superaddendo Allelúia.', p. 479, pdf 565) 'usque ad primas Vesperas Trinitatis exclusive' (§ II)
    dn = d + datetime.timedelta(days=1); k = (dn - easter(dn.year)).days; vp = k == 48
    if (feria9(dn) or vp) and (dn.month, dn.day) != (12, 24): C.append(put(*lit09.saints(_PS9(69), vigil=vp or 36 <= k <= 38)))
    if feria9(d) and d.weekday() != 5 and not vp and k not in (-3, -2, -1, 0) and not hard_proper(d):      # 'Diebus quibus Completorium fuit de Feria cum prostrationibus' (Cæremoniale n. 330): not on Saturday (§ XXXVIII n. 6)
        C.append(put(*lit09.discipline(_PS9(50))))
def feria9(d):
    """the Office of d is of the feria"""
    return d.weekday() != 6 and season(d)[0] not in ('nat', 'tri', 'pent') and not hard_proper(d) and not feast_day(d) and not votday9(d) and not animarum9(d) and not (d.weekday() == 5 and sat_bvm9(d)) \
        and not any(c.get('_oct') for c in ECAL.get(d, []))
COMPLEND9 = ('<h>Post Benedictionem</h>\n⟦f⟧<n>Non dicatur Salve Regína., sed post Benedictionem dicto Fidélium ánimæ., Pater noster. et Credo in Deum., Completorium terminetur.</n>\n'
             '<r>℣.</r> Fidélium ánimæ per misericórdiam Dei requiéscant in pace.\n<r>℟.</r> Amen.\n<n>Pater noster, et Credo in Deum, secreto.</n>')
def ordpost9(d, H, rkname, vnext):
    """the Preces at Prime and Compline on their days, and the Gospel's form of the Pretiosa lesson on its days"""
    conf, const, vis = ord_row('prime_conf')[0], ord_row('pretiosa_lectio_const')[0], ord_row('compl_oratio')[0]
    pr = H.get('Prima') or []
    for i, r in enumerate(pr):
        if r[0] == conf and preces9(d): pr[i] = ord_row('prime_preces')
        if r[0] == const and gospel9(d, rkname):
            pr[i] = P9(ordt9('pretiosa_lectio_evang').replace('{GOSPEL}', pretg9(d) or '⟦c⟧' + ph9('Lectio de Evangelio')))
    dn = d + datetime.timedelta(days=1)
    if (d - easter(d.year)).days == -4:      # vol. 1 p. 426, pdf 512: 'Completorium more solito absque Prostrationibus et absque Precibus dicatur, et Benedictio post Completorium detur, et Aquæ benedictæ aspersio fiat.
        # Non dicatur Salve Regína., sed post Benedictionem dicto Fidélium ánimæ., Pater noster. et Credo in Deum., Completorium terminetur.'
        sr_ = ord_row('compl_salve')[0]; C = H.get('Completorium') or []; assert any(r[0] == sr_ for r in C), d
        H['Completorium'] = [P9(COMPLEND9) if r[0] == sr_ else r for r in C]; return
    # before a Sunday the Saturday's Office rules: 'in Completorio utriusque diei' (the Simplex, § XIV n. 4, vol. 1 pdf 50), for the Sunday is kept only from Matins
    # (§ III n. 1) and 'nisi in Dominica die' (§ XXXIX n. 4) does not reach the evening before (Ordo 1913, 4 Jan., a Saturday: 'In Comp. Preces')
    sun_ = vnext and dn.weekday() == 6
    if (preces9(d) and vpair9(d) not in ('v1', 'split') and not eve9(d)) if sun_ else preces9(dn if vnext else d):
        C = H.get('Completorium') or []
        i = next((k for k, r in enumerate(C) if r[0] == vis or COMMON[r[0]].startswith('<h>Oratio')), None)
        if i is not None and any(r[0] == ord_row('compl_concl')[0] for r in C): C.insert(i, ord_row('compl_preces'))
def v1mem_post9(d, H):
    """Rubr. gen. § XII (vol. 1 p. xliij): a feast with only a Memoria 'in primis Vesperis, et in Laudibus' - its Memoria at the Vespers
    of the day before, whatever those Vespers are (II Vespers of a feast, of a Sunday, of a feria; Ordo 1913, 8 Jun 'In V. m. sequ. Dom.
    Ant. et SS. Primi', 11 Jun 'In V. m. sequ. et SS. Basilidis'); the Vespers plans that give tomorrow's I Vespers add it already"""
    dn = d + datetime.timedelta(days=1)
    if hard_proper(d) or hard_proper(dn) or not H.get('Vespera'): return
    have = {_ctitle9(r) for r in H['Vespera']}
    # § XXXII n. 1 (vol. 1 p. lx): 'PER totum annum, cum de Dominica non agitur, Sabbato præcedenti in Vesperis, et ipsa die in Laudibus,
    # et in secundis Vesperis, fiat illius Memoria' (Ordo 1913, 12 and 19 Jul, 2 Aug: 'V. de sequ. m. praec. Dom. (Ana: „Doleo...“)');
    # after the Memoriae of Duplex feasts and solemn Octaves, before the lesser (§ XXXIII n. 1, p. lxij). sunmem9 gives none for the
    # Sundays the rubric excepts (Christmas to Epiphany, within the octaves of the Ascension and Corpus Christi)
    if (dn.weekday() + 1) % 7 == 0 and off9(dn)['kind'] == 'feast' and not any((t_ or '').startswith('Dominica') for t_ in have):
        sm = sunmem9(dn, 'v1')
        if sm:
            hi_t = {c['title'] for c in ECAL.get(d, []) + ECAL.get(dn, []) if _mprio9(c) < 1}
            cix = [i for i, r in enumerate(H['Vespera']) if _ctitle9(r)]
            pos = len(H['Vespera']) - 1
            if cix:
                pos = cix[0]
                for i in cix:
                    if re.sub(r'\s*\(translatum\)', '', _ctitle9(H['Vespera'][i])) in hi_t or _ctitle9(H['Vespera'][i]) in hi_t: pos = i + 1
                    else: break
            for k_, r_ in enumerate(sm): H['Vespera'].insert(pos + k_, r_)
    tw_ = feast_day(dn); tw_ = tw_['fe']['title'] if tw_ and not tw_.get('oct') else ''
    add = [c for c in v1_memoriae(dn, tw_) if c['title'] not in have]
    if votday9(dn): add += [dict(c, _d=dn, _v1=True) for c in ECAL.get(dn, []) if c['rank'] == 'Tres Lectiones' and c['title'] not in have]     # § XIII n. 6, 9
    # each in the place that § XXXIII n. 1-2 gives it among the Memoriae that stand already: the octave day of S. Pius before the Octaves of the Ascension and of S. Antoninus (11 May; Ordo 1913, 5 May: 'In V. m. sequ. oct. Petri,
    # Asc. et Cath.'; vol. 1 pdf 68)
    pr_ = {}
    for d_ in (d, dn):
        for c in ECAL.get(d_, []): pr_.setdefault(re.sub(r'\s*\(translatum\)', '', c['title']), _mprio9(dict(c, _d=d_)))
    def rp_(r):
        t = re.sub(r'\s*\(translatum\)', '', _ctitle9(r) or '')
        if t and t == re.sub(r'\s*\(translatum\)', '', tw_): return -1      # 'prima Memoria fiat de eo, de quo fiet Officium die sequenti' (n. 2)
        return pr_[t] if t in pr_ else 0.9 if t.startswith('Dominica') else 3.5 if t.startswith(('Feria', 'De Feria', 'Sabbat')) else None
    for c in add:
        for mem in comm_eye9([c], 'Vespera'):
            cx_ = [i for i, r in enumerate(H['Vespera']) if _ctitle9(r)]; p_ = _mprio9(c); pos = len(H['Vespera']) - 1
            for i in cx_:
                q_ = rp_(H['Vespera'][i])
                if q_ is not None and q_ > p_: pos = i; break
            H['Vespera'].insert(pos, mem)
    # the Memoria of tomorrow's impeded votive Office (§ XVII n. 6, § XXXII n. 7: 'Intermittitur ... in festis Duplicibus, et supra'): at the Vespers before, as Holy Week prints it: Monday 'Ad
    # Vesperas. ... Ad Memoriam de S. P. N. Dominico' (p. 420, pdf 506), Tuesday Vespers and Wednesday Lauds 'Fiat Memoria de Officio votivo in Feriis quartis celebrari solito' (pp. 423, 425,
    # pdf 509, 511; Ordo 1913, 18 and 19 Mar, 'In V. m. ... Leop. S. Thom.'; Ordo 1916, 18 Apr). Joseph, 12 Dec 2026, no. 5: 'look it up and decide by the books'
    fd_ = feast_day(d); own_ = vpair9(d) not in ('v1', 'split') and fd_ and fd_['rk'] >= 3
    for c in ECAL.get(dn, []):
        if c.get('_vot') and c['rank'] == 'Memoria' and not own_:
            m_ = votcomm9(dict(c, _d=dn), 'Vespera'); a_ = nb(re.search(r'Ant\.</r> (.*)', COMMON[m_[0]]).group(1))[:30] if 'Ant.</r>' in COMMON[m_[0]] else '?'
            if not any(a_ in nb(COMMON.get(r[0], '')) for r in H['Vespera']): H['Vespera'].insert(len(H['Vespera']) - 1, m_)
def sunfirst9(rows, d):
    """Rubr. gen. § XXXIII n. 2 (vol. 1 p. lxij, pdf 68): 'Semper tamen in Vesperis prima Memoria fiat de eo, de quo fiet Officium die sequenti, si alias de eo est facienda sola Memoria':
    on a Saturday before a Sunday 'de ea' the Sunday's Memoria stands before that of a solemn Octave (Ordo 1913, 8 March, S. John of God within the Octave of S. Thomas: 'In V. m. sequ. et Thom.');
    only S. Joseph, 20 Feb., goes before it ('Ante alias quascumque Memorias', p. 898)"""
    dn = d + datetime.timedelta(days=1)
    if d.weekday() != 5 or feast_day(dn) or hard_proper(dn): return rows
    ix = [i for i, r in enumerate(rows) if re.match(r'<h>(Commemoratio|Memoria)', COMMON.get(r[0], ''))]; su = [i for i in ix if re.match(r'<h>Memoria Dominicæ|<h>Commemoratio</h>\n<n>Dominic', COMMON[rows[i][0]])]
    if len(su) != 1 or su[0] == ix[0]: return rows
    j = next((i for i in ix if not re.search(r'S\. Joseph Conf\. et Sponsi', COMMON[rows[i][0]].split('<r>')[0])), None)
    if j is None or j >= su[0]: return rows
    r = rows[su[0]]; o = rows[:su[0]] + rows[su[0] + 1:]; return o[:j] + [r] + o[j:]
def memorder9(rows):
    """Rubr. gen. § XXXIII n. 3 (vol. 1 p. lxij): 'Memoria de Cruce, Paschali tempore, fiat post omnes prænotatas Memorias. Memoria vero de
    beata Virgine, quæ fit Dominicis diebus, fit quovis tempore post omnes Memorias: sicut et Memoria de beata Virgine, quæ fit ab Octava
    sancti Stephani, et deinceps usque ad diem Octavam Epiphaniæ'"""
    hd = lambda r: COMMON.get(r[0], '')
    cr = [r for r in rows if hd(r).startswith('<h>Memoria de Cruce')]; bv = [r for r in rows if hd(r).startswith('<h>Memoria de Beata Maria')]
    if not cr and not bv: return rows
    rest = [r for r in rows if r not in cr and r not in bv]
    k = next((i for i in range(len(rest) - 1, -1, -1) if re.match(r'<h>(Commemoratio|Memoria|Oratio)', hd(rest[i]))), len(rest) - 2) + 1
    return rest[:k] + cr + bv + rest[k:]
def main():
    effective_calendar()
    global TEDEUM
    for k, v in lib.items():
        if '<r>Te Deum</r>\n<c>T</c>e Deum laudámus' in v and k in pair:
            m = re.search(r'<r>Te Deum</r>\n(<c>T</c>e Deum laudámus[\s\S]*)$', v); e = re.search(r'<r>Te Deum</r>\n(<c>W</c>e praise thee[\s\S]*)$', lib[pair[k]])
            if m: TEDEUM = (m.group(1), e.group(1) if e else m.group(1)); break
    if not TEDEUM: raise SystemExit('no Te Deum')
    n = 0; d = FROM; NF = 0
    global CONSTPH9, MPH9
    CONSTPH9 = ord_row('pretiosa_lectio_const')[0]; MPH9 = P9('<h>Martyrologium</h>\n<n>Lectio de Martyrologio (in præparatione).</n>')[0]; CDAYS9, PEND9 = [], []
    while d <= TO:
        s, wk, num, prop = season(d); w = (d.weekday() + 1) % 7
        if prop: H = proper_day(d); t = {'nat': 'Tempus Nativitatis', 'tri': 'Triduum Sacrum et Octava Paschæ', 'pent': 'Ab Ascensione ad Octavam Corporis Christi'}[s]
        else:
            H = {'Matutinum': matins(d, s, w), 'Laudes': lauds(d, s, w), 'Vespera': vespers(d, s, w), 'Completorium': compline(d, s, w)}
            for h in ('Prima', 'Tertia', 'Sexta', 'Nona'): H[h] = little(d, s, w, h)
            t = title(d, s, wk, num)
        rank = 'Psalterium et Proprium de Tempore'
        cal = ECAL.get(d, [])
        if cal and prop and not hard_proper(d) and RV.get(cal[0]['rank'] or '', 0) >= 1:
            ss = 'nat' if s == 'nat' else ('pasch' if (d - easter(d.year)).days < 49 else 'pt')
            H = {'Matutinum': matins(d, ss, w), 'Laudes': lauds(d, ss, w), 'Vespera': vespers(d, ss, w), 'Completorium': compline(d, ss, w)}
            for h in ('Prima', 'Tertia', 'Sexta', 'Nona'): H[h] = little(d, ss, w, h)
            prop = False; t = ''
        FX = feast_day(d) if not hard_proper(d) else None
        NMT[0] = FX['fe']['title'] if FX else None
        rkname9 = FX['fe']['rank'] if FX else None; vnext9 = w == 6
        if FX:
            fe, F, o, rk = FX['fe'], FX['F'], FX['o'], FX['rk']; fs = office_season(d, s); NF += 1
            E9 = EX9(d, FX)      # the Common and the feast's own pieces read by eye
            H['Matutinum'] = omat9(d, fs, w, E9, FX) if FX.get('oct') else fmat9(d, fs, w, E9)
            hi_, lo_ = hi_lo9(others(d, fe['title'], True))     # § XXXII n. 1-2, § XXXIII: Duplex Memoriae, then the Sunday's or the feria's, then the lesser
            ownm_ = (PFIX.get(re.sub(r'\s*\(translatum\)', '', fe['title'])) or {}).get('commem')     # Memoriae the feast's page prints (B. Gundisalvi, vol. 1 pp. 805-812: 'Memoria de Octava Epiphaniæ')
            H['Laudes'] = flauds9(d, fs, E9, [comm9(c) for c in comm_for9({'commem': ownm_}, 'laud', d)] + comm_eye9(hi_, 'Laudes') + (sunmem9(d, 'laud') if w == 0 else []) + lowmem9(lo_, feriamem9(d, 'laud') + supsun9(d, 'laud'), 'Laudes'))
            for h in ('Prima', 'Tertia', 'Sexta', 'Nona'): H[h] = flittle9(d, fs, E9, h)
            H['Completorium'] = compline(d, fs, w) if not PX9(fe['title'], d).get('hymn_dox') else compl9(d, fs, w, {}, inpace=w in (0, 6) and fs != 'pass', dox=dox9(d))
            if (o or {}).get('machine') or (PFIX.get(re.sub(r'\s*\(translatum\)', '', fe['title'])) or {}).get('machine'):   # (Joseph, 12 Dec 2026: "Live now, marked"); fix/s_machine09.json
                mn = note_row('Partes própriæ hujus Officii ex lectióne machinæ sumptæ sunt, nondum cum libro collátæ.',
                              'The proper parts of this Office are a machine reading of the 1909 Breviary, not yet checked against the book.')
                for h in H: H[h].insert(0, mn)
            t = '%s ~ %s' % (fe['title'], fe['rank']); rank = None
        elif cal and not prop:
            w_ = (d.weekday() + 1) % 7
            win, comms = None, []
            for i, c in enumerate(cal):
                rk = RV.get(c['rank'] or '', 0)
                if c.get('_vot'):
                    if c['rank'] == 'Memoria': comms.append(c)
                    continue
                if win is None and rk >= 1 and celeb9(d, c, rk) and not (c['rank'] == 'Tres Lectiones' and votday9(d)): win = c     # § XIII n. 9
                else: comms.append(c)
            if win:
                rk = win['rank']; t = '%s ~ %s' % (win['title'], rk); rank = None; rkname9 = rk
                note = note_row('Hodie: %s (%s). Officium proprium in præparatione; intérim Psalterium de Tempore cum Oratióne Sancti.' % (win['title'], rk),
                                'Today: %s (%s). The proper Office is in preparation; meanwhile the Psalter of the day with the Saint’s prayer.' % (win['title'], rk))
                for h in H: H[h].insert(0, note)
                orat = (PFIX.get(re.sub(r'\s*\(translatum\)', '', win['title'])) or {}).get('oratio') or san_oratio(d, win['title'])   # the prayer read by eye first
                if orat:
                    mem = put('<h>Oratio de Sancto</h>\n<n>%s</n>\n<c>O</c>rémus.\n<c>%s</c>%s\n<r>℟.</r> Amen.' % (win['title'], orat[0], orat[1:]),
                              '<h>Prayer of the Saint</h>\n<n>%s</n>\n<c>L</c>et us pray.\n%s\n<r>℟.</r> Amen.' % (win['title'], en(orat) or orat))
                else: mem = P9('<h>Oratio de Sancto</h>\n<n>%s</n>\n<c>O</c>rémus.\n%s' % (win['title'], ph9('Oratio')))
                for h in ('Laudes', 'Vespera'):     # 'cum Oratióne Sancti': the Saint's prayer in place of the day's (and of the ferial preces)
                    i_ = next((k for k in range(len(H[h]) - 1, -1, -1) if COMMON[H[h][k][0]].startswith('<h>Oratio')), None)
                    if i_ is not None: H[h][i_] = mem
                    else: H[h].insert(len(H[h]) - 1, mem)
                    if w_ == 0:
                        # a feast on a Sunday: the Memoria of Our Lady is the Sunday's own only 'quando de Dominica agitur' (§ XXXII n. 8,
                        # vol. 1 p. lxj); the Sunday has its Memoria 'in Laudibus, et in secundis Vesperis' (§ XXXII n. 1, p. lx)
                        H[h] = [r for r in H[h] if not COMMON[r[0]].startswith('<h>Memoria de Beata Maria')]
                        j_ = next((k for k in range(len(H[h])) if H[h][k] == mem), None)
                        if j_ is not None:
                            for k_, r_ in enumerate(sunmem9(d, 'laud' if h == 'Laudes' else 'v2')): H[h].insert(j_ + 1 + k_, r_)
            for c in comms:
                if c['rank'] in (None, ''): continue
                for h in ('Laudes', 'Vespera'):
                    for mem in comm_eye9([dict(c, _d=d)], h): H[h].insert(len(H[h]) - 1, mem)
        # Vespers by concurrence: I Vespers of tomorrow's feast, II Vespers of today's, or divided a capitulo
        dn = d + datetime.timedelta(days=1); TX = feast_day(dn) if not hard_proper(dn) else None
        rt, rn = day_rank(d), day_rank(dn)
        if vesp_plan9(d, s, w, FX, H):
            if vpair9(d) in ('v1', 'split'): vnext9 = True     # tomorrow's Vespers: its Compline's Preces are tomorrow's (ordpost9)
            elif vpair9(d) in ('v2', 'oct'): vnext9 = False     # today's II Vespers, on a Saturday too: its Compline is today's (the Espousals of Our Lady, 'ad utrumque Completorium', vol. 1 p. 898, pdf 984)
        elif TX and TX['fe']['rank'] != 'Memoria' and (rn > rt or (rn == rt and not FX)):
            vnext9 = True
            cmv = comm_eye9(([dict(FX['fe'], _d=d)] if FX else []) + others(d, FX['fe']['title'] if FX else '') + v1_memoriae(dn, TX['fe']['title']), 'Vespera')
            H['Vespera'] = fvesp9(d, office_season(dn, season(dn)[0]), w, EX9(dn, TX), V1_9(TX), cmv)
        elif FX and TX and rn == rt and FX['fe']['rank'] != 'Tres Lectiones':
            vnext9 = True
            cmv = comm_eye9([dict(FX['fe'], _d=d)] + others(d, FX['fe']['title']), 'Vespera')     # a capitulo de sequenti, Memoria of the day's feast
            H['Vespera'] = fvesp9(d, office_season(d, s), w, EX9(d, FX), 2, cmv, split=EX9(dn, TX))
        elif FX and FX['fe']['rank'] != 'Tres Lectiones' and rt >= rn:
            nxt = ([dict(TX['fe'], _d=dn, _v1=True)] if TX else [])
            H['Vespera'] = fvesp9(d, office_season(d, s), w, EX9(d, FX), 2, comm_eye9(nxt + others(d, FX['fe']['title']), 'Vespera'))
        elif FX:
            H['Vespera'] = vespers(d, office_season(d, s), w)
            for mem in comm_eye9([dict(FX['fe'], _d=d)], 'Vespera'): H['Vespera'].insert(len(H['Vespera']) - 1, mem)
        if FX and hard_proper(dn) and (dn - easter(dn.year)).days == 46 and not eve9(d):
            # the eve of the octave day of the Ascension (no feast on it: hard_proper): § XXII n. 10 (vol. 1 p. l) 'Si vero festum Duplex ...
            # occurrerint ante diem Octavam, Officium diei Octavæ Solemnis incipiet a Capitulo' - the day's psalms, the octave day's Office
            # (Proper of Time, not built yet) from the Chapter, the Memoria of the day's feast; no Memoria of the Cross after the Ascension
            # (§ XXXII n. 9, p. lxj: 'usque ad Vigiliam Ascensionis exclusive')
            # The octave day's I Vespers: 'Capitulum, Hymnus, ℣. et Antiphona ad Magnificat ut in primis Vesperis Festi, pag. 537. Oratio Concéde' (vol. 1 p. 551, pdf 637)
            V_ = fvesp9(d, office_season(d, s), w, EX9(d, FX), 2, [])
            k_ = next((i for i, (la, _) in enumerate(V_) if i and re.match(r'<h>Capitulum', COMMON.get(la, ''))), len(V_) - 1)
            a_ = VT9['pent39'].get('v1') or {}; hi, lo = hi_lo9([dict(FX['fe'], _d=d)] + [c for c in others(d, FX['fe']['title']) if not (c.get('_oct') or {}).get('tempo')])
            H['Vespera'] = V_[:k_] + [note9('A capítulo de sequénti: Octava Ascensiónis.'), capblk9(res9(a_.get('cap'), 'cap', ('pent39',)), hy9t(a_.get('hymn'), abbr_from=a_.get('hymn')), a_.get('vr')), gospel_row('m', res9(a_.get('magn'), 'ant', ('pent39',))),
                                      orblk9(R2_9['_octtempo']['Ascensiónis Dómini']['or'])] + comm_eye9(hi + lo, 'Vespera') + V_[-1:]
            vnext9 = True
        if FX and hard_proper(dn) and (dn - easter(dn.year)).days == 48 and FX['fe']['rank'] != 'Tres Lectiones':      # Ordo 1913, 9 May: 'V. praes. m. Pii'
            hi, lo = hi_lo9(others(d, FX['fe']['title']))
            H['Vespera'] = fvesp9(d, office_season(d, s), w, EX9(d, FX), 2, comm_eye9(hi + lo, 'Vespera'))
        if animarum9(d):     # All Souls (vol. 2 pp. 938-943; the Office of the Dead, vol. 1 pp. 174*-193*: fix/eyepass_grok.json)
            c0 = ECAL[d][0]; t = '%s ~ %s' % (c0['title'], c0['rank']); rank = None
            HA = animae9(d, w); P0 = H.get('Prima') or []
            k_ = next((i for i, r in enumerate(P0) if r[0] == MPH9 or COMMON.get(r[0], '').startswith('<h>Martyrologium')), None)
            tail = P0[k_:] if k_ is not None else []
            const_ = ord_row('pretiosa_lectio_const')[0]; gsp = (PFIX.get(c0['title']) or {}).get('pretiosa_gospel')
            tail = [P9(ordt9('pretiosa_lectio_evang').replace('{GOSPEL}', '⟦c⟧' + cf9(gsp))) if (r[0] == const_ and gsp) else r for r in tail]
            HA['Prima'] = [r for r in HA['Prima'] if not COMMON.get(r[0], '').startswith('<h>Evangelium')] + tail
            V0 = list(H.get('Vespera') or [])
            # vol. 2 p. 943: 'In Vesperis vero sequentibus, super Psalmos Aña. Vidi turbam magnam ... Psalmus Dixit Dóminus. cum ceteris, ut in
            # Communi plurimorum Martyrum, pag. 62*. Capitulum vero, ℟., Hymnus, ℣., Antiphona ad Magnificat et Oratio erunt de beato Simone'
            i0 = next((i for i, r in enumerate(V0) if COMMON.get(r[0], '').startswith('<h>Psalmi')), None)
            i1 = next((i for i, r in enumerate(V0) if COMMON.get(r[0], '').startswith('<h>Capitulum')), None)
            vt_ = next((r for r in (PFIX.get(c0['title']) or {}).get('rubrics') or [] if r.startswith('In Vesperis vero sequentibus')), '')
            m_ = re.search(r'Aña\. (Vidi turbam magnam.+?)\s+Psalmus', vt_)
            if i0 is not None and i1 is not None and m_:
                g_ = [[p_] for p_ in cres('mm')['v2']['ps']]
                V0 = V0[:i0] + [note9(vt_.split(' Capitulum vero')[0])] + psalm_rows(g_, None, single=m_.group(1)) + V0[i1:]
            V0 = [r for r in V0 if 'Commemorátio Omnium Fidélium Defunctórum</n>' not in COMMON.get(r[0], '') and 'Commemorátio Ómnium Fidélium Defunctórum</n>' not in COMMON.get(r[0], '')]   # no Memoria of All Souls at the following Vespers (the page gives only that of the octave)
            PO_ = PFIX.get('Per Octavam Ómnium Sanctórum') or {}     # 'cum Memoria Octavæ per Añam Salvátor., ℣. Lætámini. et Orationem Omnípotens' (p. 943)
            if PO_.get('v2.magn'):
                V0 = [comm9({'title': 'Memoria de Octava Ómnium Sanctórum', 'ant': PO_['v2.magn'], 'vr': PO_['v2.vr'], 'oratio': PO_['oratio']})
                      if (re.search(r'Octav\w* Ómnium Sanctórum', COMMON.get(r[0], '')) and 'Antiphona (in præparatione)' in COMMON.get(r[0], '')) else r for r in V0]
            HA['Vespera'] = V0 or [note_row('Vesperæ (in præparatione).', 'Vespers (in preparation).')]
            HA['Completorium'] = H.get('Completorium') or []
            H = HA
        if animarum9(d + datetime.timedelta(days=1)) and d.weekday() != 5 and H.get('Vespera'):     # All Saints, II Vespers (vol. 2 p. 937):
            # 'Et statim (nisi Sabbatum fuerit) inchoentur Vesperæ Defunctorum, quæ dicantur ut in Officio Defunctorum, p. 175*.'
            # no Memoria of the octave at the II Vespers of the feast itself (2 November being of the dead, the octave stood among the entries of the next day)
            if fe['title'] == 'Festívitas Ómnium Sanctórum': H['Vespera'] = [r for r in H['Vespera'] if not re.match(r'(?:<h>Commemoratio</h>\n<n>|<h>)?(?:Memoria de Octava|Infra Octavam|Dies infra Octavam) [ÓO]mnium Sanct', COMMON.get(r[0], ''))]
            H['Vespera'] = H['Vespera'] + [P9('<h>Vesperæ Defunctorum</h>\n<n>Finita præcedenti Oratione (et facta Memoria Dominicæ, si ea die occurrerit), dicatur: Dóminus vobíscum. ℟. Et cum spíritu tuo. Benedicámus Dómino. ℟. Deo grátias. Et statim (nisi Sabbatum fuerit) inchoentur Vesperæ Defunctorum, quæ dicantur ut in Officio Defunctorum, p. 175*.</n>')] + dvesp9('fidelium')      # 'cum sola Oratione Fidélium Deus ómnium' (vol. 2 p. 938, pdf 1020)
        if not FX and not prop and not animarum9(d) and sat_bvm9(d):      # the Office of Our Lady on Saturday
            H.update(satbvm9(d, s, w, H)); t = 'Officium B. Mariæ Virginis in Sabbato ~ Tres Lectiones'; rank = None
        vk9 = votday9(d) if not FX and not prop else None
        if vk9:      # the weekday votive Office (Rubr. gen. § XVII n. 2-3), Matins to None
            H.update(votive9(d, s, w, vk9)); t = '%s ~ Tres Lectiones' % VOTT9.get(vk9, vk9); rank = None
        vn9 = votday9(dn) or (VOT_SAT9 and 'Officium B. Mariæ Virginis in Sabbato' if dn.weekday() == 5 and not feast_day(dn) and not season(dn)[3] and not animarum9(dn) and sat_bvm9(dn) else None)
        if vn9 and (not FX or FX['fe']['rank'] == 'Tres Lectiones') and not prop and not hard_proper(dn) and (vk9 or not (cal and any(RV.get(c['rank'] or '', 0) >= 1 and celeb9(d, c, RV.get(c['rank'] or '', 0)) and not c.get('_vot') and c['rank'] != 'Tres Lectiones' for c in cal))):
            # I Vespers of tomorrow's votive Office on a feria (or after an Office ending at None)
            cm_ = comm_eye9(hi_lo9([dict(c, _d=d) for c in cal if c.get('rank') == 'Memoria' or (FX and c is FX['fe'])])[1], 'Vespera')
            v_ = votv1_9(d, s, w, vn9, cm_)
            if v_: H['Vespera'] = v_; vnext9 = True
        H9 = proper9(d)     # the wholly proper days, from the Proper of Time read by eye
        if H9:
            H = H9; e9 = VT9.get(key9(d)) or (VT9.get('nat-octep') if key9(d) in OCTEP9 else {}) or {}
            t = '%s ~ %s' % ((e9.get('title') or '').rstrip(' .'), (e9.get('rank') or 'Proprium de Tempore').rstrip(' .')); rank = None
        elif eve9(d):       # I Vespers of tomorrow's proper day
            vnext9 = True
            H['Vespera'], H['Completorium'] = vespers_compl9(d, ss9(d), key9(d) or '', ent9(d) or {}, w)
        if not H9 and FX and FX['fe']['rank'] != 'Tres Lectiones' and key9(dn) in ('pent39', 'pent60'):      # the eve of the Ascension the same: Ordos 1884, 1890, 1913, 1916, 'V. seq. m. pr. (tant.)'; § XXXII n. 3
                 # Ordos 1890, 1913, 1916 on that day: 'V. de sequ. m. praec. (tantum)'; vol. 2 p. 176, pdf 258: no Memoria of the Trinity
            for m_ in comm_eye9([dict(FX['fe'], _d=d)], 'Vespera'): H['Vespera'].insert(len(H['Vespera']) - 1, m_)
        if not H9 and key9(dn) == 'pent60': H['Completorium'] = compl9(d, 'pt', w, VT9['pent60'].get('compl'), inpace=True, dox=dox9(dn) or None)      # 'AD COMPLETORIUM ... Super Psalmos Aña. Miserére mihi' (vol. 2 p. 176, pdf 258)
        if not H9 and not eve9(d): v1mem_post9(d, H)
        if not H9 and not eve9(d): octeve9(d, s, w, FX, TX, vnext9, H)
        # 'usque ad Vigiliam Ascensionis exclusive, exceptis festis Duplicibus ac Totis Duplicibus et diebus infra Octavas Solemnes' (vol. 1 p. 507, pdf 593; § XXXII n. 9;
        # S. George, p. 1101, pdf 1187: 'Memoria de Cruce in Laudibus, si de S. Georgio fiat Officium Simplex extra Octavam Solemnem')
        if FX and not H9 and 7 <= (d - easter(d.year)).days <= 37 and not in_solemn_oct9(d):
            cr_ = {r: x for r, x in (('Laudes', FX['rk'] < 3 and FX['fe']['rank'] != 'Solemnis'), ('Vespera', vpair9(d) in ('v2', 'oct') and FX['rk'] < 3 and FX['fe']['rank'] != 'Solemnis' or vpair9(d) in ('v1', 'split') and TX and TX['rk'] < 3 and TX['fe']['rank'] != 'Solemnis'))}
            for h_, x_ in cr_.items():
                if x_ and H.get(h_) and not any(COMMON.get(r[0], '').startswith('<h>Memoria de Cruce') for r in H[h_]): H[h_].insert(len(H[h_]) - 1, memoria_row(h_, 'pasch')[0])
        dm_ = [r for r in H.get('Laudes') or [] if re.match(r'<h>(?:Commemoratio|Memoria)', COMMON.get(r[0], '')) and 'Benedíctus Redémptor ómnium' in COMMON.get(r[0], '')]
        if len(dm_) > 1: H['Laudes'] = [r for r in H['Laudes'] if r not in dm_[1:]]      # Tuesday of Holy Week: the page prints S. Dominic's Memoria in full (vol. 1 p. 422, pdf 508); said once
        for h_ in ('Laudes', 'Vespera'):
            if h_ == 'Vespera' and H.get(h_) and not H9: H[h_] = sunfirst9(H[h_], d)
            if H.get(h_): H[h_] = memrota9(memorder9(H[h_]), 'laud' if h_ == 'Laudes' else 'v1' if (vnext9 and not votday9(d + datetime.timedelta(days=1))) else 'v2', d)
        if not H9: ordpost9(d, H, rkname9, vnext9)
        else:     # a wholly proper day (e.g. the Vigil of Christmas): only the Gospel's form of the Pretiosa lesson, p. 300
            const = ord_row('pretiosa_lectio_const')[0]
            for i, r in enumerate(H.get('Prima') or []):
                if r[0] == const and (gospel9(d, 'Totum Duplex' if key9(d) in TOTUM9 else None) or g9(ent9(d) or {}, 'pretiosa', 'gospel')):     # a day that prints its Gospel 'AD PRETIOSA' (In Octava Ascensionis, v1 pdf 638-639)
                    H['Prima'][i] = P9(ordt9('pretiosa_lectio_evang').replace('{GOSPEL}', pretgosp9(ent9(d) or {}) or pretg9(d) or '⟦c⟧' + ph9('Lectio de Evangelio')))
        complresp9(d, H); bened9(d, H, vk9); aftertp9(d, H)
        if key9(d) == 'cin-3' and H.get('Nona'): H['Nona'].append(put(*PSPEN9))
        litrows9(d, H)
        if H.get('Prima'):
            H['Prima'] = [mart9(d) if r[0] == MPH9 else r for r in H['Prima']]
            if any(r[0] == CONSTPH9 for r in H['Prima']): CDAYS9.append(d)
            annivprime9(d, H)
        dead9(d, H)
        for h_ in list(H):      # an Hour showing a machine-read piece says which, and where it is printed (labels1909.json; Joseph, 12 Dec 2026: "Live now, marked")
            mk_ = sorted({c for r in H[h_] for c in MROWS9.get(r[0], ())})
            if mk_:
                nm_ = []
                for c in mk_:
                    if MPIECE9[c][1] not in nm_: nm_.append(MPIECE9[c][1])
                src_ = sorted({MCOM9[MPIECE9[c][0]][1] for c in mk_})
                H[h_].insert(0, note_row('Ex lectióne machinæ, nondum cum libro collátæ: %s (%s).' % (', '.join(x[0] for x in nm_), '; '.join(src_)),
                                         'Machine reading of the 1909 Breviary, not yet checked against the book: %s (%s).' % (', '.join(x[1] for x in nm_), '; '.join(src_))))
        day = {'t': [t if rank is None else '%s ~ %s' % (t, rank)], 'tv': [], 'h': H, 'p': {}, 'b': {}}
        PEND9.append((d, day))
        d += datetime.timedelta(days=1); n += 1
    # the Constitutions: the k-th Constitution day from the First Sunday of Advent 2026 reads portion k (before it, counted back)
    after = [x for x in CDAYS9 if x >= CONSTEPOCH9]; before = [x for x in CDAYS9 if x < CONSTEPOCH9]
    IDX = {x: i for i, x in enumerate(after)}; IDX.update({x: -(len(before) - i) for i, x in enumerate(before)})
    for d_, day in PEND9:
        if d_ in IDX: day['h']['Prima'] = [const9(IDX[d_]) if r[0] == CONSTPH9 else r for r in day['h']['Prima']]
        os.makedirs(os.path.join(OUT, str(d_.year)), exist_ok=True)
        json.dump(day, open(os.path.join(OUT, str(d_.year), d_.strftime('%m-%d') + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump(COMMON, open(os.path.join(OUT, 'common.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    os.makedirs(os.path.join(OUT, 'psalter'), exist_ok=True)
    for k, v in SH.items(): json.dump(v, open(os.path.join(OUT, 'psalter', k + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump({'from': FROM.isoformat(), 'to': TO.isoformat()}, open(os.path.join(OUT, 'range.json'), 'w'))
    print(n, 'days;', NF, 'feasts from the Commons;', len(COMMON), 'blocks;', len(SH), 'shards')
if __name__ == '__main__': main()
