#!/usr/bin/env python3
"""Check a built day of the 1954 Office against tools/check/rubric_spec54.json and the engine (js/orank.js).
usage: python3 tools/check/check54.py 2026-12-17 [more dates] [--file path.json] [--list]   (exit 1 if an 'error' rule fails)

Independent checker: every rule is written from the Breviarium S.O.P. 1924 (Rubricae generales, the Psalter and the
model week of Dominica I post Oct. Epiphaniae, pp. 385-401); it never reads the builders (tools/office/b24).  The engine
(tools/office/orank_dump.js) is used only for the rank, class, season, key, grade, octave of a day, and for the rules
that compare with its preces / Te Deum / Memoriae / Compline output (marked 'engine' in the coverage file).
Severities: error = the rubric is certain; warn = needs a human look; question = an open ruling (older rules)."""
import json, re, sys, os, subprocess, datetime, unicodedata
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'office')); from whole import day as whole
SPEC = json.load(open(os.path.join(REPO, 'tools/check/rubric_spec54.json')))['rules']
O_ANT = {'12-17': 'O Sapi', '12-18': 'O Adon', '12-19': 'O radix', '12-20': 'O Clavis', '12-21': 'O Oriens', '12-22': 'O Rex', '12-23': 'O Emm'}
COMPL = {0: (4, 90, 133), 1: (6, 7), 2: (11, 12, 15), 3: (33, 60), 4: (69, 70), 5: (76, 85), 6: (87, 102)}   # Psalter, Compline

# ---------------------------------------------------------------------------------------------------------------------
# The Psalter of the 1924 Breviary (Divino afflatu distribution), read from the Psalter pp. 1-205 (pdf 77-284): the
# headings "Psalmus N, part" of each Hour of each day.  Token 'N' or 'N.k' (k = the printed division j, ij, iij ...);
# canticles 'C:' + the first seven letters of the name ('trium57' = Dan. 3, 57-88 et 56; 'trium52' = Dan. 3, 52-57).
# weekday 0 = Sunday.
P = lambda s: s.split()
PSALTER = {
    'Matutinum': {0: P('1 2 3 8 9.1 9.2 9.3 9.4 10'), 1: P('13 14 16 17.1 17.2 17.3 19 20 29'),
                  2: P('34.1 34.2 34.3 36.1 36.2 36.3 37.1 37.2 38'), 3: P('44.1 44.2 45 47 48.1 48.2 49.1 49.2 50'),
                  4: P('61 65.1 65.2 67.1 67.2 67.3 68.1 68.2 68.3'), 5: P('77.1 77.2 77.3 77.4 77.5 77.6 78 80 82'),
                  6: P('104.1 104.2 104.3 105.1 105.2 105.3 106.1 106.2 106.3')},
    'LaudesI': {0: P('92 99 62 C:trium57 148'), 1: P('46 5 28 C:david 116'), 2: P('95 42 66 C:tobiae 134'),
                3: P('96 64 100 C:judith 145'), 4: P('97 89 35 C:jeremia 146'), 5: P('98 142 84 C:isaiae 147'),
                6: P('149 91 63 C:ecclesi 150')},
    'LaudesII': {0: P('50 117 62 C:trium52 148'), 1: P('50 5 28 C:isaiae 116'), 2: P('50 42 66 C:ezechia 134'),
                 3: P('50 64 100 C:annae 145'), 4: P('50 89 35 C:moysis 146'), 5: P('50 142 84 C:habacuc 147'),
                 6: P('50 91 63 C:moysis 150')},
    'Prima': {0: P('117 118.1 118.2'), 1: P('23 18.1 18.2'), 2: P('24.1 24.2 24.3'), 3: P('25 51 52'),
              4: P('22 71.1 71.2'), 5: P('21.1 21.2 21.3'), 6: P('93.1 93.2 107')},
    'Tertia': {0: P('118.3 118.4 118.5'), 1: P('26.1 26.2 27'), 2: P('39.1 39.2 39.3'), 3: P('53 54.1 54.2'),
               4: P('72.1 72.2 72.3'), 5: P('79.1 79.2 81'), 6: P('101.1 101.2 101.3')},
    'Sexta': {0: P('118.6 118.7 118.8'), 1: P('30.1 30.2 30.3'), 2: P('40 41.1 41.2'), 3: P('55 56 57'),
              4: P('73.1 73.2 73.3'), 5: P('83.1 83.2 86'), 6: P('103.1 103.2 103.3')},
    'Nona': {0: P('118.9 118.10 118.11'), 1: P('31 32.1 32.2'), 2: P('43.1 43.2 43.3'), 3: P('58.1 58.2 59'),
             4: P('74 75.1 75.2'), 5: P('88.1 88.2 88.3'), 6: P('108.1 108.2 108.3')},
    'Vespera': {0: P('109 110 111 112 113'), 1: P('114 115 119 120 121'), 2: P('122 123 124 125 126'),
                3: P('127 128 129 130 131'), 4: P('132 135.1 135.2 136 137'), 5: P('138.1 138.2 139 140 141'),
                6: P('143.1 143.2 144.1 144.2 144.3')},
    'Completorium': {0: P('4 90 133'), 1: P('6 7.1 7.2'), 2: P('11 12 15'), 3: P('33.1 33.2 60'), 4: P('69 70.1 70.2'),
                     5: P('76.1 76.2 85'), 6: P('87 102.1 102.2')},
}
WED_NOCT3_II = P('49.1 49.2 49.3')          # p. 117: III Nocturn II, when Ps. 50 is said at Lauds
PRIME_FEAST = P('53 118.1 118.2')           # pp. 26-27: "semper dicitur Psalmus 53"
PRIME_SEPT = P('92 99 118.1 118.2')         # p. 25: Septuagesima - Palm Sunday, Ps 92 and 99 "loco Psalmi 117"
TD_I_VESP = P('112 116 145 146 147')        # p. 45 and § XIX.1
BLESS = ['Benedictióne perpétua', 'Unigénitus Dei Fílius', 'Spíritus Sancti grátia', 'Deus Pater omnípotens',
         'Ad gáudia Paradísi', 'Ignem sui amóris', 'Ille nos benedícat', 'Divínum auxílium', 'Ad societátem cívium']
BLESS_BVM = ['Alma Virgo vírginum', 'Sancta Dei Génitrix', 'Nos cum Prole pia', 'Ab hoste malígno', 'Jesus Maríæ Fílius',
             'Stella María maris', 'Oret voce pia', 'In omni tribulatióne', 'Ad societátem cívium supernórum perdúcat nos Regína']
EVANGELICA = 'Evangélica léctio'
RULE_TEXT = {1: 'Hæc ígitur sunt', 2: 'Et non dicátis', 3: 'Oratiónibus instáte', 4: 'Lites, aut nullas',
             5: 'Carnem vestram domáte', 6: 'Donet Dóminus'}           # p. 400-401 (pdf 478-479)
TRIDUUM = ('Quad6h', 'Quad6f', 'Quad6s')
SEPT = ('sept', 'quad', 'pass')                                          # Septuagesima .. Holy Saturday
PRIV_OCT = ('Epi', 'CorpusChristi', 'Asc')                                # octaves of the Lord (privileged), besides Christmas/Easter/Pentecost
BVM_FEAST = re.compile(r'(Purificatio|Annuntiatio|Visitatio|Assumptio|Nativitas|Conceptio|Præsentatio|Patrocinium|Expectatio|'
                       r'Maternitas|Septem Dolorum|Compassio|Cordis Immaculati|Immaculati Cordis|Rosarii|Desponsatio|Apparitio|Commemoratio)'
                       r'[^~]{0,40}(B\. ?M\.? ?V|Beatæ Mariæ|B\. Mariæ V|Mariæ Virg|Deiparæ)')
BVM_BY_PAGE = {'S0805', 'S1007', 'PurCordisBMV'}   # (Purissimi Cordis: its nine Benedictions "Alma Virgo vírginum ..." printed with it, Brev. S.O.P. 1909, vol. 2, pp. 390-393, scan 472-475) the Rosary: its nine Benedictions of Our Lady printed with it, pp. 1646-1651 (pdf 1722-1727); S. Mariæ ad Nives, p. 1477 (pdf 1553; image 17 Dec): "Omnia quæ hic notata non sunt (etiam Lectiones primi et tertii Nocturni) dicantur ut in Festis B. Mariæ V."
EXCEPTED_TITLE = re.compile(r'\bDomini\b|Jesu\b|Christi\b|Crucis|Transfig|B(?:eatæ|\.) ?Mari(?:æ|a) V|Mariæ Virg|Deiparæ|'
                            r'Angel|Michaël|Gabri|Raphaël|Baptist|Joseph|Apostol|\bAp\.|Evangel|\bEv\.')
HOURS = ('Matutinum', 'Laudes', 'Prima', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Completorium')
ROM = {'i': 1, 'ii': 2, 'iii': 3, 'iv': 4, 'v': 5, 'vi': 6, 'vii': 7, 'viii': 8, 'ix': 9, 'x': 10, 'xi': 11, 'xii': 12}

def easter(y):
    a, b, c = y % 19, y // 100, y % 100; d, e = b // 4, b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i, k = c // 4, c % 4; l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    return datetime.date(y, (h + l - 7 * m + 114) // 31, (h + l - 7 * m + 114) % 31 + 1)
_ENG = {}
def engine(date):
    if date not in _ENG:
        y, md = date[:4], date[5:]
        _ENG[date] = json.loads(subprocess.run(['node', os.path.join(REPO, 'tools/office/orank_dump.js'), y, md], capture_output=True, text=True, check=True, cwd=REPO).stdout)
    return _ENG[date]
def plain(s):
    s = s[0] if isinstance(s, list) else (s or '')
    s = re.sub(r'<h>(.*?)</h>', r'\n[\1] ', s)
    return re.sub(r'[ \t]+', ' ', re.sub(r'<[^>]+>', ' ', s))
def plain2(s, notes=True):
    """plain text; notes=False drops the printed rubrics (<n>) and the 'T. P. Allelúia' marks (said only in Paschaltide)."""
    s = s[0] if isinstance(s, list) else (s or '')
    if not notes:
        s = re.sub(r'<n>[\s\S]*?</n>', ' ', s)
        s = re.sub(r'\b(?:T\.? ?P\.?|P\.? ?T\.?)\s*Allel[uú][ij]a\.?', ' ', s)
    s = re.sub(r'<h>(.*?)</h>', r'\n[\1]\n', s)
    s = re.sub(r'<c>(.*?)</c>', r'\1', s)
    s = re.sub(r'<[^>]+>', '', s)
    return re.sub(r'[ \t]+', ' ', s)
def fold(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower().replace('æ', 'ae').replace('œ', 'oe').replace('ǽ', 'ae')
def has(t, word):
    return fold(word) in fold(t)
def hours(day):
    return {h: [plain(day['b'].get(r[0], '')) for r in rows] for h, rows in day['h'].items()}

class Ctx:
    def __init__(self, date, day, e):
        self.date, self.day, self.e = date, day, e
        self.dt = datetime.date.fromisoformat(date)
        self.dow, self.md = self.dt.isoweekday() % 7, date[5:]
        self.title = ' '.join(day.get('t', []))
        self.H = hours(day)
        # 1 Nov.: the Vespers of the Dead follow those of All Saints (p. 1744, pdf 1820: "Et statim ... inchoëntur Vesperæ Defunctorum"): the rules are those of the first
        v_ = next((i for i, x in enumerate(self.H.get('Vespera', [])) if '[Vesperæ Defunctorum]' in x), None)
        if v_ is not None: self.H['Vespera'] = self.H['Vespera'][:v_]
        self.R = {h: [dict(key=r[0], la=plain2(day['b'].get(r[0], '')), lx=plain2(day['b'].get(r[0], ''), False),
                           en=plain2(day['b'].get(r[1], '')) if len(r) > 1 else '', raw=day['b'].get(r[0], ''))
                      for r in rows] for h, rows in day['h'].items()}
        if v_ is not None: self.R['Vespera'] = self.R['Vespera'][:next(i for i, x in enumerate(self.R['Vespera']) if 'Vesperæ Defunctorum</h>' in x['raw'])]
        self.ember = bool(re.search(r'Quatuor Temporum|Q\. ?T\.', self.title)) or e.get('key') in ('Adv3w', 'Adv3f', 'Adv3s')
        self._en = None
    @property
    def en(self):
        if self._en is None:
            self._en = engine((self.dt + datetime.timedelta(days=1)).isoformat())
        return self._en
    def office(self, h):
        """the engine record of the Office an Hour belongs to (Vespers / Compline of the following day)"""
        if h == 'Vespera' and self.e['vesperae']['of'] == 'next': return self.en
        if h == 'Completorium' and self.e['completorium'].get('of') == 'next': return self.en
        return self.e
    def text(self, h, notes=False):
        return '\n'.join(r['la'] if notes else r['lx'] for r in self.R.get(h, []))
    def alle_season(self, h):
        """season for the Allelúia rules: the I Vespers of Septuagesima still have it; "Nec deinceps dicatur Allelúia" (p. 431)"""
        o = self.office(h)
        if h == 'Vespera' and o is not self.e and o['season'] in SEPT and self.e['season'] not in SEPT: return self.e['season']
        if h == 'Completorium' and self.en['season'] in SEPT and self.e['season'] not in SEPT: return self.en['season']   # p. 431 (pdf 509; image 16 Dec): after those Vespers "Nec deinceps dicatur Allelúia ... pro Allelúia dicatur: Laus tibi Dómine"
        return o['season']
    def triduum(self, h=None):
        return (self.office(h) if h else self.e)['key'] in TRIDUUM
    def defunct(self):
        return self.e['cls'] == 'DEF'

def seg(t, start, stops=(r'\n\[Capitulum', r'\n\[Hymnus', r'\n\[Responsorium', r'\n\[Oratio')):
    """the part of an Hour from the header `start` to the first of `stops`"""
    m = re.search(start, t)
    if not m: return ''
    rest = t[m.start():]
    ends = [mm.start() for s in stops for mm in [re.search(s, rest[1:])] if mm]
    return rest[:min(ends) + 1] if ends else rest

def ptoks(text):
    """psalm / canticle tokens in order, from the headings 'Psalmus N, part' / 'Canticum ...' (Benedictus, Magnificat,
    Nunc dimittis left out).  A bare 'Psalmus N' beside numbered divisions of N gets its division from its neighbours."""
    out = []
    for m in re.finditer(r'(?m)^[ \t]*(?:Psalmus (\d+)(?:,\s*([ivxlj]+)\.?)?|Canticum ([^\n]{0,60}))[ \t]*$', text):
        if m.group(1):
            p = m.group(2); out.append([m.group(1), ROM.get(p.replace('j', 'i')) if p else None])
        else:
            c = fold(m.group(3)); nxt = fold(text[m.end():m.end() + 40])
            if c.startswith(('zachar', 'b. mar', 'simeon', 'ss. amb')): continue
            name = (re.match(r'[a-z]+', c) or re.match(r'.*', c)).group(0)
            if name == 'trium': name += '52' if re.search(r'\b52\b', c + ' ' + nxt) else '57'
            out.append(['C:' + name[:7], 0])
    bare = []
    for i, (n, k) in enumerate(out):
        if k is None:
            prev = out[i - 1] if i else None; nxt = out[i + 1] if i + 1 < len(out) else None
            if prev and prev[0] == n and prev[1]: out[i][1] = prev[1] + 1; bare.append(n)
            elif nxt and nxt[0] == n and nxt[1]: out[i][1] = max(1, nxt[1] - 1); bare.append(n)
    return ['%s.%d' % (n, k) if (k and not n.startswith('C:')) else n for n, k in out], bare

def hour_psalms(ctx, h):
    t = ctx.text(h)
    if h == 'Matutinum':
        t = re.sub(r'\[Invitatorium\][\s\S]*?(?=\n\[)', '', t)
        t = t.split('[Te Deum]')[0]
    else:
        t = seg(t, r'\[Psalmi\]', (r'\n\[Capitulum', r'\n\[Hymnus', r'\n\[Responsorium', r'\n\[Oratio', r'\n\[Canticum'))
    return ptoks(t)

def sunday_psalm_office(ctx, o):
    """offices that take the Sunday psalms at Lauds and the Hours (p. 13 and pp. 26-27; § XII.3): certain cases only"""
    if o['cls'] in ('TD1', 'TD2'): return True
    if o['key'] in ('Dec24', 'Jan5a', 'Pasc6s'): return True
    if o['cls'].startswith('SUN') and any(m.get('key') == 'SCJ' and m.get('kind') == 'octave' for m in (o.get('laudes') or {}).get('memoriae', [])): return True      # the Sunday within the octave of the Sacred Heart: "Omnia dicuntur ut in festo, præter sequentia" (Antiphonarium S.O.P. 1933, supplement of 1948, p. 12**, pdf 1221); Ordo S.O.P. 1944, 18 June: "Omnia ut in festo SS. Cordis Jesu ... In Prima Ps. Deus in nomine. Ad Horas omnia ut in festo"
    if o['key'] == 'Pent2' and o['cls'].startswith('SUN') and any(m.get('key') == 'CorpusChristi' for m in (o.get('laudes') or {}).get('memoriae', [])): return True      # the Sunday within the octave of Corpus Christi (pdf 813-818): "Antiphonæ, Psalmi et V. ex primo Nocturno Festi", "Psalmi, Antiphonæ, Capitula, R. et V. et Oratio ut in Festo"
    if o['key'] == 'Pasc6': return True      # Dominica infra Octavam Ascensionis, p. 667 (pdf 745): "AD PRIMAM Omnia ut in Festo. Tres Psalmi Deus in nómine tuo, etc. pag. 27"; p. 26 (pdf 104): "in Dominicis ... infra Octavas ... Ascensionis"
    if (o.get('octaveOf') in PRIV_OCT or o['key'].startswith(('Pasc0', 'Pent0'))) and o['cls'] in ('INOCT', 'OCTD', 'SUN', 'SUN1', 'SUN2'): return True
    if o['cls'].startswith('SUN') and o['season'] == 'nat': return True       # Sunday within the octave of Christmas
    return False

XII4_OWN = {   # § XII.4, p. [22] (pdf 42; image 16 Dec): own Matins antiphons are said "cum suis Psalmis"; each feast checked on its page
    'S0205': 'p. 1073 (pdf 1149; image 17 Dec): "Psalmi de Communi unius Virginis, pag. 100* et sequentibus"',
    'S1015': 'p. 1700 (pdf 1776; image 17 Dec): "Psalmi de Communi unius Virginis, pag. 100* et sequentibus"',
    'S1122': 'p. 1800 (pdf 1876; image 17 Dec): "Psalmi de Communi unius Virginis, pag. 100* et sequentibus"',
    'S1206': 'p. 976 (pdf 1050; image 17 Dec): "Ant. Nobilíssimis síquidem ... Psalmi de Communi unius Confessoris, pag. 76*"',
    'S0121': 'p. 1027 (pdf 1103; image 16 Dec): "Psalmus Dómine Dóminus noster, cum ceteris de Communi unius Virginis et Martyris, pag. 100*"',
}
def expected_psalms(ctx, h):
    """-> (list of acceptable token lists, certain?) or None (the Office has its own psalms, not checkable here)"""
    e = ctx.office(h); dow = ctx.dow
    cls, season, key = e['cls'], e['season'], e['key']
    if key in TRIDUUM or cls == 'DEF' or key.startswith('Pasc0'): return None
    if season == 'pasch' and h == 'Matutinum': return None                   # § XII.10: three psalms by the week after Easter
    feria_like = cls in ('FER', 'FERM', 'FERP') or (cls == 'VIG' and key not in ('Dec24', 'Jan5a', 'Pasc6s'))
    sunday = cls.startswith('SUN') and not sunday_psalm_office(ctx, e)
    sunps = sunday_psalm_office(ctx, e)
    excepted = bool(EXCEPTED_TITLE.search(ctx.title if e is ctx.e else (e.get('title') or '')))
    if h == 'Matutinum':
        if sunday: return [PSALTER['Matutinum'][0]], True
        if sunps or cls in ('TD', 'TD1', 'TD2') or key == 'Dec24' or key in XII4_OWN: return None
        wk = PSALTER['Matutinum'][dow]; alts = [wk] + ([wk[:6] + WED_NOCT3_II] if dow == 3 else [])
        if feria_like or cls in ('3L', 'BVM'): return alts, True
        if cls in ('INOCT', 'OCTD'): return alts, False
        return alts, not excepted
    if h == 'Laudes':
        if sunps: return [PSALTER['LaudesI'][0]], True
        if sunday: return [PSALTER['LaudesII' if season in SEPT else 'LaudesI'][0]], True
        if feria_like:
            if key in ('Quad6t', 'Quad6w'): return None
            second = season == 'adv' or season in SEPT or (cls == 'VIG' and season != 'pasch') or (ctx.ember and ctx.dt.month == 9)
            return [PSALTER['LaudesII' if second else 'LaudesI'][dow]], True       # pp. 65, 67; p. 401
        if cls in ('3L', 'BVM'): return [PSALTER['LaudesI'][dow]], True
        return [PSALTER['LaudesI'][dow], PSALTER['LaudesI'][0]], True                # feria I loco, or Sunday with proper antiphons (p. 13)
    if h in ('Prima', 'Tertia', 'Sexta', 'Nona'):
        sun = PRIME_FEAST if h == 'Prima' else PSALTER[h][0]
        if sunps: return [sun], True
        if sunday:
            if h == 'Prima' and key == 'Pasc1': return [PRIME_FEAST], True          # Low Sunday, p. 622 (pdf 700): "AD PRIMAM ... Tres Psalmi Deus in nómine tuo, etc. pag. 27."
            if h == 'Prima': return [PRIME_SEPT if season in SEPT else PSALTER['Prima'][0]], True
            return [PSALTER[h][0]], True
        wk = list(PSALTER[h][dow])
        if h == 'Prima':
            lp, _ = hour_psalms(ctx, 'Laudes')
            if lp and lp[0] == '50': wk = wk + [PSALTER['LaudesI'][dow][0]]   # p. 75 &c.: the fourth psalm
        if feria_like or cls in ('3L', 'BVM'): return [wk], True
        if excepted or cls == 'TD' or cls in ('INOCT', 'OCTD'): return [wk, sun], False
        return [wk], True                                                       # § XII.6: "semper de Feria currenti"
    if h == 'Vespera':
        v = ctx.e['vesperae']
        if v['of'] == 'next':
            n = ctx.en
            if v['how'] == 'integral' and n['cls'] in ('TD', 'TD2') and n['key'] not in ('Pasc6s',) and not re.search(r'Compassion|Dolor', n.get('title') or ''):
                return [TD_I_VESP], not re.search(r'Domini|Jesu|Christi|Crucis|Transfig|Corporis|Cordis|Sanguinis|Nominis', n.get('title') or '')
            if v['how'] == 'integral' and n['cls'] == 'TD1': return [TD_I_VESP], False
            if v['how'] == 'integral' and n['cls'].startswith('SUN') and not sunday_psalm_office(ctx, n) and n['season'] != 'pasch':
                return [PSALTER['Vespera'][6]], True                            # p. 385: the Saturday psalms
            return None
        if cls in ('FER', 'FERM') and not ctx.md >= '12-24' and not ctx.md <= '01-13': return [PSALTER['Vespera'][dow]], True
        if sunday and season not in ('nat', 'pasch'): return [PSALTER['Vespera'][0]], True
        return None
    return None

# ---------------------------------------------------------------------------------------------------------------------
def want_tedeum(ctx):
    """Te Deum from the book (independent of the engine): -> (bool, reason) or None"""
    e = ctx.e; cls, season, key, grade = e['cls'], e['season'], e['key'], e.get('grade') or ''
    if key in TRIDUUM or cls == 'DEF': return False, 'Triduum / All Souls'
    if key == 'S1228' and ctx.dow != 0 and cls != 'OCTD': return False, 'Holy Innocents on a weekday (p. 293)'   # not the octave day: p. 342 (pdf 420), 4 Jan: "Canticum Te Deum laudámus." (image, 16 Dec)
    if key == 'Dec24': return False, 'Vigil of Christmas (p. 250)'
    if key in ('Jan5a', 'Pasc6s'): return True, 'Vigil of the Epiphany (p. 346) / of Pentecost (p. 677, ruling)'
    if cls.startswith('SUN'): return (season not in ('adv',) + SEPT), 'Sunday: not in Advent nor Septuagesima-Easter (p. 9, p. 394)'
    if cls in ('FER', 'FERM', 'FERP', 'VIG'):
        if season == 'pasch': return None
        return False, 'feria / common vigil (p. 399)'
    if cls == '3L': return False, 'feast of three lessons (§ XV.2)'
    if cls in ('D', 'TD', 'TD1', 'TD2'): return True, 'Duplex and above (§ XVIII.1, XIX.2, XX.1)'
    if cls in ('S', 'SD'): return season not in SEPT, 'Simplex/Semiduplex: not Septuagesima-Palm Sunday (§ XVI.1, XVII)'
    if cls == 'BVM': return season not in SEPT, 'Our Lady on Saturday: not in Septuagesima (§ XXI.2)'
    if cls in ('INOCT', 'OCTD'):
        if grade in ('solemnis', 'solemnissima', 'trium'): return True, 'solemn octave / octave day of three lessons (§ XXVI.2, XXVII, XXIV.1)'
        return season not in SEPT, 'simple octave (§ XXV.1)'
    return None

def rbr_alleluia_wanted(ctx):
    e = ctx.e; cls, season, grade = e['cls'], e['season'], e.get('grade') or ''
    if e['key'] == 'S1228' and ctx.dow != 0: return False, ''
    if season == 'pasch' and not e['key'].startswith('Pasc0'): return True, '§ III (p. [18])'
    if ctx.md >= '12-25' or ctx.md <= '01-13': return True, 'p. 267 (pdf 345): to the octave day of the Epiphany'
    if season in SEPT: return False, ''
    if cls in ('TD', 'TD1', 'TD2'): return True, '§ XIX.2 / § XX.1 (p. [27])'
    if cls in ('INOCT', 'OCTD') and grade in ('solemnis', 'solemnissima'): return True, '§ XXVI.2 (p. [30])'
    if cls == 'OCTD' and grade == 'trium': return True, '§ XXIV.1 (p. [29])'
    if e.get('inSolemnOctave') and cls in ('D', 'SD', 'S'): return True, '§ XXVI.2 (p. [30])'
    return False, ''

def lessons(ctx):
    rows = ctx.R.get('Matutinum', [])
    return [(i, r) for i, r in enumerate(rows) if re.match(r'\s*\[Lectio [ivxj]+\]', r['la'])]

def bless_rows(ctx):
    rows = ctx.R.get('Matutinum', [])
    return [(i, r) for i, r in enumerate(rows) if re.match(r'\s*\[Benedictio\]', r['la'])]

LATIN_FUNC = set('et est qui quae quod nobis nos tuam tuum meum meam ad cum sicut domine deus dei sunt non ejus eorum super '
                 'in te tibi tua tuo ut enim autem sed per omnia omnes omnibus ab ex de pro hoc haec eum eam'.split())
ENG_FUNC = set('the and of to is be thy thee thou our us we who that which for with his him he it a an on from by as at all '
               'not my me i you your they them their this these shall will was were are have hath'.split())

# ---------------------------------------------------------------------------------------------------------------------
def sp(name):
    def deco(f): SPECIAL[name] = f; return f
    return deco
SPECIAL = {}

@sp('preces')
def _(c, r, h, txt):
    want = bool(c.e['preces'][r['flag']]); has_ = bool(re.search(r'\[Preces\]', txt)) and not re.search(r'nec Preces dicantur|omitt\w*\.? Preces', txt)
    return want == has_, 'engine says preces %s, the Hour %s them' % (want, 'has' if has_ else 'lacks')
@sp('tedeum')
def _(c, r, h, txt):
    has_ = bool(re.search(r'(?<!Non dicatur Canticum )Te Deum laud', txt)); return has_ == bool(c.e['teDeum']), 'engine Te Deum %s, text %s' % (c.e['teDeum'], has_)
@sp('prime4')
def _(c, r, h, txt):
    if c.defunct(): return None          # p. 1749 (pdf 1825): "dicant Psalmos Deus in nómine tuo, etc. pag. 27", the three of every feast
    if not re.search(r'Psalmus 50\b', '\n'.join(c.H.get('Laudes', []))): return None
    n = len([x for x in c.H[h] if re.search(r'Psalmus \d+', x) and re.search(r'Gl[oó]ria Patri', x)])
    return n >= 4, '%d psalms at Prime (Psalm 50 was said at Lauds): the fourth psalm is only named in the note' % n
@sp('o_antiphon')
def _(c, r, h, txt):
    return O_ANT[c.md].lower() in txt.lower(), 'no antiphon %s...' % O_ANT[c.md]
@sp('ant_repeat')
def _(c, r, h, txt):
    # Compline of the Triduum, one antiphon only, after the psalms and the canticle: p. 558 (pdf 636) "Finito Psalmo Ecce nunc, continuo sequitur Canticum Nunc dimíttis,
    # deinde Ant. Christus factus est"; p. 591 (pdf 669) "deinde immediate Canticum Nunc dimíttis, cum Glória Patri. Ant. Allelúia, allelúia, allelúia, allelúia."
    if h == 'Completorium' and re.match(r'^Quad6[hfs]$', c.e['key'] or ''): return None
    # 2 November, p. 1749 (pdf 1825): "in fine tantum tertii Psalmi dicatur Ant. Réquiem ætérnam dona eis Dómine"
    if c.defunct() and h in ('Prima', 'Tertia', 'Sexta', 'Nona'): return None
    rows = c.H[h]
    i0 = next((i for i, x in enumerate(rows) if x.lstrip().startswith('[Psalmi]')), None)
    if i0 is None: return None
    sg = []
    for x in rows[i0:]:
        if sg and re.match(r'\s*(\[(Capitulum|Benedictio|Lectio|Responsorium|Oratio|Memoria|Conclusio|Modus terminandi)|℣\.)', x): break          # Oratio ...: where no chapter is said (the week of Easter, the Triduum)
        sg.append(x)
    sg = re.sub(r'\s+', ' ', ' '.join(sg))
    ants = set(re.findall(r'Ant\. (.{8,30}?)[\s*]', sg))
    miss = [a for a in ants if sg.count('Ant. ' + a) < 2]
    return not miss, 'antiphon(s) not said again after the psalm(s): ' + ' | '.join(sorted(miss))
@sp('same_collect')
def _(c, r, h, txt):
    if h not in ('Laudes', 'Tertia', 'Sexta', 'Nona', 'Vespera'): return None
    if h == 'Vespera' and r.get('vesp_cur') and c.e['vesperae']['of'] != 'cur': return None
    if h == 'Vespera' and c.e['vesperae']['of'] != 'cur': return None   # Vespers of the following feast, "incipiet a Capitulo" (§ XVIII.1, p. [26], pdf 46; image 16 Dec): its own prayer
    if h == 'Vespera' and c.e['season'] in ('quad', 'pass'): return None   # p. 457 (pdf 535; image 16 Dec): "ad Vesperas autem dicantur propriæ per singulas Ferias notatæ"
    def coll(t):
        m = re.search(r'\[Oratio\]([\s\S]{0,120}?Or[eé]mus\.)?\s*([^\n]{12,60})', t)
        return re.sub(r'\s+', ' ', m.group(2)).strip()[:25].lower() if m else None
    c0 = coll('\n'.join(c.H.get('Laudes', []))); c1 = coll(txt)
    return c0 is not None and (c1 or '').lower() == c0.lower(), 'Lauds "%s" / here "%s"' % (c0, c1)
@sp('compline_psalms')
def _(c, r, h, txt):
    # the Triduum: p. 558 (pdf 636): "Non dicitur Jube domne ... sed, præmisso Pater noster, dicuntur Psalmi de Dominica"; p. 576 (pdf 654): "dicant Psalmos de Dominica"
    want = COMPL[0] if c.e['completorium']['psalms'] == 'dom' or re.match(r'^Quad6[hfs]$', c.e['key'] or '') else COMPL[c.dow]
    nums = [int(x) for x in re.findall(r'Psalmus (\d+)', txt)]
    return bool(nums) and nums[0] in want, 'psalms %s, want %s (%s)' % (nums[:4], want, c.e['completorium']['psalms'])
@sp('compline_lent')
def _(c, r, h, txt):
    n = (easter(c.dt.year) - c.dt).days
    if not 4 <= n <= 43: return None
    of = c.en if c.e['vesperae']['of'] == 'next' and c.en else c.e
    bad = []
    if not re.search(r'Christe,? qui lux es', txt) or 'Te lucis' in txt: bad.append('hymn')
    want = 'O Rex glori' if n <= 15 else 'M[eé]dia vita' if n <= 29 else 'Ev[ií]gila'
    if not re.search(want, txt) and not re.search(r'Mari[aæ]', of.get('title') or ''): bad.append('Ant. ' + want)
    pace = n > 15 and (c.dt.weekday() in (5, 6) or of.get('cls') in ('D', 'TD', 'TD1', 'TD2', 'OCTD'))
    if pace != bool(re.search(r'Responsorium breve\][^\[]{0,40}In pace in id', txt)): bad.append('R. In pace' if pace else 'R. In manus')
    return not bad, 'Lent Compline: ' + ', '.join(bad)
@sp('memoriae')
def _(c, r, h, txt):
    part = 'vesperae' if h == 'Vespera' else 'laudes'
    n = len(re.findall(r'\[(Commemoratio|Memoria)[^\]]*\]', txt)); want = len(c.e[part]['memoriae'])
    return n == want, '%d Memoriae in the text, %d by the engine (%s)' % (n, want, '; '.join(x.get('title') or '' for x in c.e[part]['memoriae']))
@sp('lesson_end')
def _(c, r, h, txt):
    bad = [x.strip()[-50:] for x in c.H[h] if x.strip().startswith('[Lectio') and 'Regula' not in x and not re.search(r'Deo gr[aá]tias\.?\s*$', x.strip())]
    return not bad, 'lessons not ending "R. Deo gratias": ' + ' | '.join(bad)

# --- general -----------------------------------------------------------------------------------------------------------
@sp('count')
def _(c, r, h, txt):
    """count matches of r['pattern'] in the Hour (clean text, or r['text']=='plain'); r['eq'] / r['min'] / r['max'];
    skipped when a printed rubric of the Hour matches r['unless'] (e.g. 'Non dicatur ... Hymnus')"""
    t = c.text(h, notes=r.get('text') == 'plain')
    if r.get('seg'): t = seg(t, r['seg'][0], tuple(r['seg'][1:]))
    if r.get('unless') and re.search(r['unless'], c.text(h, notes=True)): return None
    n = len(re.findall(r['pattern'], t))
    ok = (n == r['eq']) if 'eq' in r else ((n >= r.get('min', 0)) and (n <= r.get('max', 10 ** 6)))
    return ok, '%d x /%s/ (want %s)' % (n, r['pattern'][:50], r.get('eq', '%s..%s' % (r.get('min', 0), r.get('max', '')) ))
@sp('slot_text')
def _(c, r, h, txt):
    bad = [x['key'] for x in c.R[h] if not x['la'].strip()]
    return not bad, 'empty Latin slot(s): ' + ', '.join(bad)
@sp('en_latin')
def _(c, r, h, txt):
    bad = []
    for x in c.R[h]:
        for line in x['en'].split('\n'):
            line = re.sub(r'^\s*\[[^\]]*\]\s*|^\s*(℣\.|℟\.|Ant\.)\s*', '', line).strip()
            if not line or 'English in preparation' in line: continue
            toks = re.findall(r"[^\W\d_]+", line)
            dia = [t for t in toks if re.search(r'[áéíóúǽæœÁÉÍÓÚ]', t)]
            fl = [fold(t) for t in toks]
            lat = sum(1 for t in fl if t in LATIN_FUNC); eng = sum(1 for t in fl if t in ENG_FUNC)
            if len(dia) >= 2 or (lat >= 3 and eng == 0 and len(toks) >= 4):
                bad.append('%s: "%s"' % (x['key'], line[:60]))
    return not bad, 'Latin in the English column: ' + ' | '.join(bad[:4]) + (' (+%d)' % (len(bad) - 4) if len(bad) > 4 else '')
@sp('dup_rows')
def _(c, r, h, txt):
    seen, bad = {}, []
    for x in c.R[h]:
        k = re.sub(r'\s+', ' ', x['lx']).strip()
        if len(k) < 60 or has(k, 'Et ne nos indúcas'): continue     # the Pater / Et ne nos before j, iv, vij (p. 389)
        if k in seen: bad.append('%s = %s: "%s"' % (x['key'], seen[k], k[:50]))
        else: seen[k] = x['key']
    return not bad, 'the same text twice: ' + ' | '.join(bad)
@sp('psalm_dup')
def _(c, r, h, txt):
    toks, _ = hour_psalms(c, h)
    if h == 'Prima': pass
    d = sorted(set(t for t in toks if toks.count(t) > 1))
    return not d, 'psalm(s) said twice in the Hour: ' + ', '.join(d)
@sp('psalm_label')
def _(c, r, h, txt):
    _, bare = hour_psalms(c, h)
    return not bare, 'a division of psalm %s is headed without its number (j, ij ...)' % ', '.join(sorted(set(bare)))
@sp('doubled_word')
def _(c, r, h, txt):
    bad = []
    for x in c.R[h]:
        for m in re.finditer(r'\b([a-zæœáéíóú]{2,})\s+\1\b(?!\s*\d)', x['lx'], re.I):
            if fold(m.group(1)) in ('sanctus', 'amen', 'alleluia', 'ego', 'veni', 'deus', 'eli', 'jerusalem', 'domine', 'sancte',
                                     'quia', 'surge', 'consolamini', 'expergiscere', 'exsurge', 'gaudete', 'amen'): continue
            bad.append('%s: "%s"' % (x['key'], x['lx'][max(0, m.start() - 20):m.end() + 10].replace('\n', ' ')))
    return not bad, 'word doubled: ' + ' | '.join(bad[:4])
@sp('ut_supra')
def _(c, r, h, txt):
    bad = []
    for x in c.R[h]:
        for line in x['lx'].split('\n'):
            if re.search(r'^\s*(℟\.|℣\.|Ant\.)?\s*[^\n]{0,60}\b(ut supra|ut in Psalterio|ut in Communi|ut in Proprio|pag\. \d+)\.?\s*$', line) and len(line) < 90:
                bad.append('%s: "%s"' % (x['key'], line.strip()[:60]))
    return not bad, 'a piece given only by its cue / page, not written out: ' + ' | '.join(bad[:4])
@sp('chapter_dg')
def _(c, r, h, txt):
    bad = []
    for x in c.R[h]:
        if not re.match(r'\s*\[Capitulum\]', x['la']): continue
        body = re.sub(r'^\s*\[Capitulum\]\s*', '', x['lx']).strip()
        if not body: continue
        if not re.search(r'℟\. Deo grátias\.?\s*$', body): bad.append('%s: "...%s"' % (x['key'], body[-40:].replace('\n', ' ')))
    return not bad, 'chapter without "R. Deo grátias": ' + ' | '.join(bad)
@sp('incipit')
def _(c, r, h, txt):
    o = c.office(h)
    if o['key'] in TRIDUUM or c.defunct(): return None
    t = c.text(h)
    m = re.search(r'\n\[(Psalmi|Hymnus|Invitatorium|Nocturn|In I Nocturno)|\nAnt\. ', t)
    s = t[:m.start()] if m else t[:1500]
    if not has(s, 'Deus in adjutórium meum inténde'): return False, 'the Hour does not open with V. Deus in adjutórium (p. 385)'
    laus = c.alle_season(h) in SEPT
    if laus: ok = has(s, 'Laus tibi Dómine') and not re.search(r'allel', fold(s))
    else: ok = re.search(r'allel', fold(s)) is not None and not has(s, 'Laus tibi Dómine')
    return ok, 'opening Glória Patri followed by %s, want %s' % ('"Laus tibi"' if has(s, 'Laus tibi') else ('"Allelúia"' if 'allel' in fold(s) else 'nothing'), '"Laus tibi Dómine, Rex ætérnæ glóriæ"' if laus else '"Allelúia"')
@sp('no_alleluia')
def _(c, r, h, txt):
    o = c.office(h)
    if c.alle_season(h) not in SEPT or o['key'] == 'Quad6s': return None
    bad = []
    for x in c.R[h]:
        if bool(re.match(r'\s*\[Lectio', x['la'])) != bool(r.get('lessons')): continue
        for m in re.finditer(r'allel[uú][ij]a', x['lx'], re.I):
            bad.append('%s: "...%s..."' % (x['key'], x['lx'][max(0, m.start() - 40):m.end()].replace('\n', ' ')))
    return not bad, 'Allelúia between Septuagesima and Easter: ' + ' | '.join(bad[:3])
@sp('pasch_ant')
def _(c, r, h, txt):
    o = c.office(h)
    if o['season'] != 'pasch': return None
    bad = []
    for x in c.R[h]:
        if not re.match(r'\s*\[(Psalmi|Canticum|Invitatorium|Nocturn|In [IVX]+ Nocturno)', x['la']) and not re.match(r'\s*Ant\.', x['lx']): continue
        for line in x['lx'].split('\n'):
            line = line.strip()
            if line.startswith('Ant.') and not re.search(r'allel[uú][ij]a[.!]?\s*$', line, re.I):
                bad.append('%s: "%s"' % (x['key'], line[-50:]))
    return not bad, 'antiphon without Allelúia in Paschaltide: ' + ' | '.join(sorted(set(bad))[:3])
@sp('doxology')
def _(c, r, h, txt):
    md = c.md; o = c.office(h)
    want = None
    if (md >= '12-25' or md <= '01-04') or (md == '12-24' and h in ('Vespera', 'Completorium')): want = 'Qui natus es de Vírgine'
    elif ('01-06' <= md <= '01-13') or (md == '01-05' and h in ('Vespera', 'Completorium')): want = 'Qui apparuísti'
    else:
        ea = easter(c.dt.year); n = (c.dt - ea).days
        if 7 <= n <= 38 and not (n == 38 and h in ('Vespera', 'Completorium')): want = 'Qui surrexísti a mórtuis'   # Low Sunday .. None before the I Vespers of the Ascension
    if o.get('key') == 'Epi1' and h != 'Vespera': want = 'Jesu, tuis obédiens'   # Holy Family: the "nisi aliter notetur" of p. 347; p. 368 (pdf 446): "Sic terminantur Hymni ad Completorium et per Horas" (image, 16 Dec)
    if want and want.startswith('Qui surrexísti') and (o.get('key') == 'S0325' or re.search('Annuntiatio', c.title)) and h != 'Vespera': want = 'Qui natus es de Vírgine'   # the Annunciation, p. 1188 (pdf 1266, image 17 Dec 2026): "Prædictæ duæ ultimæ Strophæ María Mater grátiæ, et Glória tibi Dómine, Qui natus es, dicantur in fine omnium Hymnorum ejusdem metri, præmissa tamen Tempore Paschali Stropha Quæsumus, Auctor ómnium"
    if not want: return None
    bad = []
    for x in c.R[h]:
        if not re.match(r'\s*\[Hymnus\]', x['la']): continue
        if not re.search(r'Jam lucis orto|Nunc sancte nobis|Rector potens|Rerum Deus tenax|Te lucis ante', x['lx']): continue
        if not has(x['lx'], want): bad.append('%s: "...%s"' % (x['key'], re.sub(r'\s+', ' ', x['lx'])[-60:]))
    return not bad, 'hymn without the strophe "Glória tibi Dómine, %s": ' % want + ' | '.join(bad)

# --- Matins ------------------------------------------------------------------------------------------------------------
@sp('lesson_count')
def _(c, r, h, txt):
    n = len(lessons(c)); return n == c.e['lessons'], '%d lessons, the Office has %d' % (n, c.e['lessons'])
@sp('resp_count')
def _(c, r, h, txt):
    n = len([x for x in c.R[h] if re.match(r'\s*\[Responsorium [ivxj]+\]', x['la'])]); return n == c.e['lessons'], '%d responsories for %d lessons' % (n, c.e['lessons'])
@sp('bless_count')
def _(c, r, h, txt):
    if c.triduum() or c.defunct(): return None
    n = len(bless_rows(c)) or sum(1 for x in c.R.get('Matutinum', []) if re.match(r'<h>Lectio ', x['raw']) and '<r>Benedictio.</r>' in x['raw']); return n == c.e['lessons'], '%d blessings for %d lessons' % (n, c.e['lessons'])
@sp('jube')
def _(c, r, h, txt):
    if c.triduum() or c.defunct(): return None
    rows = c.R[h]; bad = []
    for i, x in bless_rows(c):
        before = (rows[i - 1]['lx'] if i else '')[-80:] + x['lx'][:80]
        if not has(before, 'Jube domne benedícere'): bad.append(x['key'])
    return not bad, 'blessing(s) without "Jube domne benedícere" before: ' + ', '.join(bad)
@sp('bless_order')
def _(c, r, h, txt):
    if c.triduum() or c.defunct(): return None
    bl = [re.sub(r'^\s*\[Benedictio\]\s*(Jube domne benedícere\.)?\s*', '', x['lx']).strip() for _, x in bless_rows(c)]
    ls = lessons(c)
    if not bl or len(bl) != len(ls): return None
    # a Sermon whose source is called a homily in brackets ("Sermo sancti Bernárdi Abbatis (Homilia 2 super Missus est)") is no Homily on the
    # Gospel: p. 943 (pdf 1017) "Benedictiones dicantur juxta ordinem Nocturnorum et Feriarum, vel si legenda sit Homilia, de III Nocturno"
    homily = lambda t: bool(re.search(r'Homil[ií]a|L[eé]ctio sancti Evang[eé]lii', re.sub(r'\(Homil[^)]*\)', '', t)))
    bvm_sure = c.e['cls'] == 'BVM' or bool(BVM_FEAST.search(c.title)) or c.e['key'] in BVM_BY_PAGE
    bvm_maybe = bool(re.search(r'B\. ?M\. ?V|Mariæ V|Deiparæ|Mariæ Virg', c.title)) and not bvm_sure
    if bvm_maybe: return None                       # a Saint related to Our Lady (St Joachim, St Joseph ...) or her feast: look by eye
    bvm = bvm_sure
    if len(bl) == 9:
        want = list(BLESS_BVM if bvm else BLESS)
        if homily(ls[6][1]['lx']): want[6] = EVANGELICA
        if c.e['key'].startswith('Dec25'): want = want[:7]
        why = 'nine lessons (p. 390)'
    else:
        if bvm and c.e['cls'] == 'BVM':
            # p. 131* (pdf 2031), seen on the image: the Saturday Office prints its own "Benedictio j. Oret voce pia pro nobis Virgo María ... iij. Ad societátem"; its Lectio iij of the month may be
            # taken from a Father's homily (November: "Ex Homilía ..."), which is no homily on the Gospel of the day
            want = ([EVANGELICA] if any(homily(x['lx']) for _, x in ls[:2]) else [BLESS_BVM[6]]) + BLESS_BVM[7:]; why = "Our Lady's Saturday: the last three (p. [56], p. 131*)"
        elif bvm and any(homily(x['lx']) for _, x in ls): want = [EVANGELICA] + BLESS_BVM[7:]; why = "a homily is read on a feast of Our Lady (p. [56], pdf 76, In Festis B. Mariæ V., III Nocturn; printed so on pp. 1189-1190, pdf 1267-1268)"
        elif any(homily(x['lx']) for _, x in ls): want = [EVANGELICA, BLESS[7], BLESS[8]]; why = 'a homily is read (p. 390)'
        else:
            k = {1: 0, 4: 0, 2: 3, 5: 3, 3: 6, 6: 6, 0: 0}[c.dow]; want = BLESS[k:k + 3]
            why = 'three lessons, %s: the %s three (p. 390)' % (['Sunday', 'Feria ii', 'Feria iii', 'Feria iv', 'Feria v', 'Feria vi', 'Saturday'][c.dow], ['first', 'middle', 'last'][k // 3])
            if bvm: return None
    bad = ['%s: "%s" (want "%s")' % (['j', 'ij', 'iij', 'iv', 'v', 'vj', 'vij', 'viij', 'ix'][i], b[:22], w) for i, (b, w) in enumerate(zip(bl, want)) if not has(b, w)]
    return not bad, why + '; ' + ' | '.join(bad)
@sp('et_ne_nos')
def _(c, r, h, txt):
    if c.triduum() or c.defunct(): return None
    rows = c.R[h]; ls = lessons(c); bad = []
    for n, (i, x) in enumerate(ls):
        if n not in (0, 3, 6): continue
        j = i - 1; before = ''
        while j >= 0 and not re.match(r'\s*\[(Lectio|Responsorium|Hymnus|Invitatorium)', rows[j]['la']):
            before = rows[j]['lx'] + '\n' + before; j -= 1
        if not (has(before, 'Et ne nos indúcas in tentatiónem') and has(before, 'Sed líbera nos a malo')):
            bad.append(['j', 'iv', 'vij'][n // 3])
    return not bad, 'no "Pater noster ... V. Et ne nos indúcas ... R. Sed líbera nos" before lesson ' + ', '.join(bad)
@sp('tu_autem')
def _(c, r, h, txt):
    if c.triduum() or c.defunct(): return None
    bad = []
    for _, x in lessons(c):
        body = re.sub(r'\s*℟\. Deo grátias\.?\s*$', '', x['lx'].strip())
        if not (re.search(r'Tu autem,? Dómine,? miserére nostri\.?$', body) or re.search(r'Hæc dicit Dóminus[^\n]{0,80}$', body)):
            bad.append('%s: "...%s"' % (re.match(r'\s*\[(Lectio [ivxj]+)\]', x['la']).group(1), body[-45:].replace('\n', ' ')))
    return not bad, 'lesson not closed by "Tu autem Dómine miserére nostri" (or the marked "Hæc dicit Dóminus"): ' + ' | '.join(bad)
@sp('lesson_homily')
def _(c, r, h, txt):
    bad = []
    for _, x in lessons(c):
        t = x['lx']
        m = re.search(r'Et r[eé]liqua\.', t)
        if not m or not re.search(r'L[eé]ctio sancti Evang[eé]lii|In illo t[eé]mpore', t): continue
        after = re.sub(r'Tu autem[\s\S]*$', '', t[m.end():]).strip()
        if len(after) < 150: bad.append('%s: %d characters after "Et réliqua."' % (re.match(r'\s*\[(Lectio [ivxj]+)\]', x['la']).group(1), len(after)))
    return not bad, 'the Gospel is read without its homily in the same lesson: ' + ' | '.join(bad)
@sp('tedeum_rank')
def _(c, r, h, txt):
    w = want_tedeum(c)
    if w is None: return None
    has_ = bool(re.search(r'Te Deum laudámus', c.text(h)))
    return has_ == w[0], 'Te Deum %s in the text, the book wants %s: %s' % ('present' if has_ else 'absent', 'it' if w[0] else 'none', w[1])
@sp('resp_repeat')
def _(c, r, h, txt):
    w = want_tedeum(c)
    if w is None or w[0] or c.triduum(): return None
    rows = c.R[h]
    idx = [i for i, x in enumerate(rows) if re.match(r'\s*\[Responsorium [ivxj]+\]', x['la'])]
    if not idx: return None
    last = rows[idx[-1]]['lx']; m = re.search(r'℟\.\s*([^\n*]{10,30})', last)
    after = '\n'.join(x['lx'] for x in rows[idx[-1] + 1:])
    rep = bool(m) and fold(m.group(1)[:18]) in fold(after)
    must = c.e['cls'] in ('S', 'SD', 'BVM') or (c.e['cls'] in ('INOCT', 'OCTD') and (c.e.get('grade') or '') == 'simplex') or (c.e['key'] == 'S1228' and c.e['cls'] != 'OCTD')   # octave day has the Te Deum, p. 342 (pdf 420)
    if must: return rep, 'no Te Deum: the last responsory must be said again "usque ad Versum exclusive" (§ XVI.1, XXI.2, XXV.1; p. 293 for the Innocents)'
    if c.e['cls'] in ('FER', 'FERM', 'FERP', '3L') or (c.e['cls'] == 'VIG' and c.e['key'] not in ('Dec24', 'Jan5a', 'Pasc6s')):
        return not rep, 'feria / common vigil / three lessons: "nec ultimum R. resumitur" (p. 399), but it is said again'
    return None
@sp('psalm_count_mat')
def _(c, r, h, txt):
    if c.triduum() or c.defunct(): return None
    toks, _ = hour_psalms(c, h); want = 3 if c.e['season'] == 'pasch' else 9
    return len(toks) == want, '%d psalms at Matins, want %d' % (len(toks), want)
@sp('noct_versicles')
def _(c, r, h, txt):
    if c.triduum() or c.defunct(): return None
    n = sum(1 for x in c.R[h] if re.fullmatch(r'\s*℣\.[^\n]+\n\s*℟\.[^\n]+\s*', x['lx']) and not re.search(r'Dómine lábia|Deus in adjutórium', x['lx']))
    want = 1 if (c.e['season'] == 'pasch' or c.e['lessons'] == 3) else 3
    return n == want, '%d nocturn versicle(s), want %d' % (n, want)
@sp('matins_ants')
def _(c, r, h, txt):
    t = re.sub(r'\[Invitatorium\][\s\S]*?(?=\n\[)', '', c.text(h))
    ants = set(fold(a)[:30] for a in re.findall(r'(?m)^\s*Ant\. ([^\n]+)', t))
    return len(ants) == 9, '%d antiphons over the nine psalms, want 9' % len(ants)
@sp('noct_gloria')
def _(c, r, h, txt):
    bad = []
    for x in c.R[h]:
        m = re.match(r'\s*\[Responsorium ([ivxj]+)\]', x['la'])
        if not m: continue
        n = ROM[m.group(1).replace('j', 'i')]
        g = bool(re.search(r'℣\.\s*Gl[oó]ria(?: Patri[^\n]*)?\.?\s*(?:\n|$)|—\s*Gl[oó]ria\.?\s*—', x['lx']))
        if g != (n % 3 == 0 or n == c.e['lessons']): bad.append('R. %s %s Glória' % (m.group(1), 'with' if g else 'without'))
    return not bad, ' | '.join(bad)

# --- Lauds, Hours, Vespers, Compline --------------------------------------------------------------------------------------
@sp('ante_laudes')
def _(c, r, h, txt):
    if c.triduum() or c.defunct(): return None
    t = c.text(h); i = t.find('Deus in adjutórium')
    s = t[:i] if i >= 0 else ''
    return bool(re.search(r'℣\.[^\n]+\n\s*℟\.', s)), 'no versicle before V. Deus in adjutórium (p. 10, p. 394)'
@sp('psalms')
def _(c, r, h, txt):
    ex = expected_psalms(c, h)
    toks, _ = hour_psalms(c, h)
    if not toks: return None
    # a wrong weekday is always an error
    for dd in range(7):
        if dd == c.dow: continue
        for k in ([h] if h not in ('Laudes',) else ['LaudesI', 'LaudesII']):
            if k in PSALTER and dd != 0 and toks == PSALTER[k][dd]:
                return False, 'the psalms of %s (%s), today is %s' % (['Sunday', 'Feria II', 'Feria III', 'Feria IV', 'Feria V', 'Feria VI', 'Saturday'][dd], ' '.join(toks), ['Sunday', 'Feria II', 'Feria III', 'Feria IV', 'Feria V', 'Feria VI', 'Saturday'][c.dow])
    if ex is None: return None
    sets, certain = ex
    if any(toks == s for s in sets): return True, ''
    if not certain:
        # the feast may have its own antiphons and psalms (Common); only a ferial set of the wrong scheme is an error
        fer = [PSALTER[k][c.dow] for k in (['LaudesI', 'LaudesII'] if h == 'Laudes' else [h]) if k in PSALTER]
        if any(toks == f for f in fer): return False, 'psalms %s, want %s' % (' '.join(toks), ' / '.join(' '.join(s) for s in sets))
        return None
    return False, 'psalms %s, want %s' % (' '.join(toks), ' / '.join(' '.join(s) for s in sets))
@sp('wed_ps50')
def _(c, r, h, txt):
    m, _ = hour_psalms(c, 'Matutinum'); l, _ = hour_psalms(c, 'Laudes')
    if c.dow != 3 or '49.1' not in m: return None
    return ('50' in m) != ('50' in l), 'Psalm 50 at Matins %s and at Lauds %s: it is said once (pp. 115, 117)' % ('50' in m, '50' in l)
@sp('prime_cap')
def _(c, r, h, txt):
    e = c.e
    if e['key'] in TRIDUUM or e['key'].startswith('Pasc0') or c.defunct(): return None
    regi, pacem = has(txt, 'Regi sæculórum immortáli'), has(txt, 'Pacem et veritátem dilígite')
    if e['cls'] in ('FER', 'FERM', 'FERP'): return pacem and not regi, 'feria: Capitulum Pacem et veritátem (p. 30)'
    if e['cls'] == 'VIG': return None
    return regi and not pacem, 'Sunday / feast / octave / Our Lady on Saturday: Capitulum Regi sæculórum (p. 30)'
@sp('prime_oratio')
def _(c, r, h, txt):
    regi, pacem = has(txt, 'Regi sæculórum immortáli'), has(txt, 'Pacem et veritátem dilígite')
    inhac, domdeus = has(txt, 'In hac hora hujus diéi'), has(txt, 'qui ad princípium hujus diéi')
    if regi and not pacem: return inhac and not domdeus, 'after Regi sæculórum the prayer In hac hora (p. 31; p. 397)'
    if pacem and not regi: return domdeus and not inhac, 'after Pacem et veritátem the prayer Dómine Deus omnípotens (p. 31)'
    return None
@sp('pretiosa_reading')
def _(c, r, h, txt):
    e = c.e; cls, grade, key = e['cls'], e.get('grade') or '', e['key']
    gospel = (cls.startswith('SUN') or cls in ('TD', 'TD1', 'TD2', 'D', 'SD', 'S') or key in ('Dec24', 'Jan5a', '5aw', 'Quad6h', 'Quad6s', 'Pasc6s')
              or (cls in ('INOCT', 'OCTD') and grade in ('solemnis', 'solemnissima')) or (cls == 'OCTD' and grade == 'simplex') or cls == 'DEF')
    rule = (cls in ('FER', 'FERM', 'FERP', '3L', 'VIG') or (cls == 'INOCT' and grade == 'simplex')) and not gospel
    has_rule = has(txt, 'Séquitur in Régula beáti Augustíni') or has(txt, 'Reguláribus disciplínis ínstruat')
    has_gosp = bool(re.search(r'Divínum auxílium máneat|Secúndum Joánnem|L[eé]ctio sancti Evang|\[Evangelium\]|\[Lectio de Evangelio\]', txt))
    if gospel and not rule:
        return has_gosp and not has(txt, 'Séquitur in Régula'), 'Sunday / feast Simplex and above / solemn octave: the Gospel at Pretiosa, not the Rule (p. 395)'
    if rule and not gospel:
        if not has_rule: return False, 'feria / three lessons / within a simple octave: the Rule at Pretiosa (p. 395 "Ceteris vero diebus legendum est de Regula")'
        w = RULE_TEXT.get(c.dow)
        return (w is not None and has(txt, w)), 'the Rule of the weekday: "%s" (p. 400)' % w
    return None
@sp('pretiosa_gospel_fallback')
def _(c, r, h, txt):
    mat = c.text('Matutinum')
    if not re.search(r'L[eé]ctio sancti Evang[eé]lii', mat): return None
    if has(txt, 'si Evangelium proprium in promptu non habuerint') or (has(txt, 'In princípio erat Verbum') and not has(mat, 'In princípio erat Verbum')):
        return False, 'Matins reads a Gospel, but Pretiosa has the fallback "In princípio" for those "extra Chorum" (p. 21); p. 395: "semper legatur de Evangelio festi"'
    return True, ''
@sp('athanasian')
def _(c, r, h, txt):
    has_ = has(txt, 'Quicúmque vult salvus esse')
    return has_ == bool(c.e.get('athanasian')), 'Quicúmque %s, engine %s' % (has_, c.e.get('athanasian'))
@sp('rbr_alleluia')
def _(c, r, h, txt):
    w, why = rbr_alleluia_wanted(c)
    m = re.search(r'\[Responsorium breve\]\s*([^\n]*(?:\n(?!\[)[^\n]*){0,3})', c.text(h))
    if not m: return None
    n = len(re.findall(r'allel[uú][ij]a', m.group(1), re.I))
    if w: return n >= 2, 'the R. br. has %d Allelúia; %s: "Responsoria Horarum ... cum duplici Allelúia"' % (n, why)
    return None
@sp('bvm_sun')
def _(c, r, h, txt):
    part = 'vesperae' if h == 'Vespera' else 'laudes'
    if not any(m.get('kind') == 'bvmSun' for m in c.e[part]['memoriae']): return None
    w = 'Regáli ex progénie' if h == 'Vespera' else 'Sub tuum præsídium'
    return has(txt, w), 'Sunday Memoria of Our Lady: Ant. %s (p. %s)' % (w, '45' if h == 'Vespera' else '20')
@sp('vesp_td_i')
def _(c, r, h, txt):
    v = c.e['vesperae']
    if v['of'] != 'next' or v['how'] != 'integral' or c.en['cls'] not in ('TD', 'TD1', 'TD2'): return None
    s = seg(c.text(h), r'\[Psalmi\]', (r'\n\[Capitulum',))
    ants = set(fold(a)[:30] for a in re.findall(r'(?m)^\s*Ant\. ([^\n]+)', s))
    want = 5 if c.en['key'].startswith('Dec25') else 1
    return len(ants) == want, '%d antiphon(s) over the psalms of the I Vespers of a Totum Duplex, want %d (§ XIX.1)' % (len(ants), want)
@sp('vesp_resp')
def _(c, r, h, txt):
    v = c.e['vesperae']; t = c.text(h)
    resp = bool(re.search(r'\[Capitulum\][^\[]*\n\[Responsorium\]', t))
    if r.get('first'):
        if v['of'] != 'next' or c.en['cls'] not in ('SD', 'D', 'TD', 'TD1', 'TD2'): return None
        return resp, 'I Vespers of a Semiduplex or higher: Responsorium after the chapter (§ XVII, XVIII.1; p. 385)'
    if v['of'] == 'cur' and c.e['cls'] not in ('BVM',): return not resp, 'II Vespers / ferial Vespers with a responsory after the chapter (only "in primis Vesperis", § XVII)'
    return None
@sp('benedicamus')
def _(c, r, h, txt):
    o = c.office(h); season = c.alle_season(h)
    lines = re.findall(r'Benedicámus Dómino[^\n]*', c.text(h))
    if not lines: return None
    n = max(len(re.findall(r'allel[uú][ij]a', l, re.I)) for l in lines)
    if h not in ('Laudes', 'Vespera'): return n == 0, 'Benedicámus with %d Allelúia at %s: "Ad ceteras autem Horas Benedicámus Dómino nunquam dicitur cum Allelúia" (p. 595)' % (n, h)
    if season != 'pasch':
        if h == 'Vespera' and o is not c.e and o['season'] in SEPT and c.e['season'] not in SEPT: return n == 2, 'I Vespers of Septuagesima: "Benedicámus Dómino, allelúia, allelúia" (p. 431)'
        return n == 0, 'Benedicámus with %d Allelúia outside Paschaltide' % n
    cls, grade = o['cls'], o.get('grade') or ''
    if cls.startswith('SUN') or cls in ('S', 'SD', 'D', 'TD', 'TD1', 'TD2', 'BVM') or (cls in ('INOCT', 'OCTD') and grade in ('solemnis', 'solemnissima')) or (cls == 'OCTD' and grade == 'simplex'):
        return n == 2, 'Benedicámus with %d Allelúia; Paschaltide, Sundays and feasts Simplex and above: "cum duplici Allelúia" (p. 595)' % n
    if cls in ('FER', 'FERM', '3L') or (cls == 'INOCT' and grade in ('simplex', 'trium')):
        return n == 1, 'Benedicámus with %d Allelúia; Paschaltide, feria / three lessons / within a non-solemn octave: "cum uno Allelúia" (p. 595; § XV.2)' % n
    return None
@sp('compl_hymn')
def _(c, r, h, txt):
    o = c.office(h)
    if o['season'] not in ('adv', 'nat', 'epi', 'sept', 'pent') or o['key'] in TRIDUUM: return None
    return has(txt, 'Te lucis ante términum'), 'Compline hymn Te lucis (p. 388)'
@sp('same_collect_feast')
def _(c, r, h, txt):
    e = c.e
    if e['cls'] in ('FER', 'FERM', 'FERP', 'VIG') or c.ember or e['key'] in TRIDUUM: return None
    if h == 'Vespera' and e['vesperae']['of'] != 'cur': return None
    def coll(t):
        m = re.search(r'\[Oratio\]([\s\S]{0,120}?Or[eé]mus\.)?\s*([^\n]{12,60})', t)
        return re.sub(r'\s+', ' ', m.group(2)).strip()[:25] if m else None
    c0 = coll(c.text('Laudes')); c1 = coll(c.text(h))
    return c0 is not None and (c1 or '').lower() == c0.lower(), 'Lauds "%s" / here "%s"' % (c0, c1)

# ---------------------------------------------------------------------------------------------------------------------
def applies(r, c):
    w = r.get('when', {}); e = c.e
    if 'cls' in w and not re.search(w['cls'], e['cls']): return False
    if 'not_cls' in w and re.search(w['not_cls'], e['cls']): return False
    if 'season' in w and not re.search(w['season'], e.get('season') or ''): return False
    if 'not_season' in w and re.search(w['not_season'], e.get('season') or ''): return False
    if 'key' in w and not re.search(w['key'], e['key']): return False
    if 'not_key' in w and re.search(w['not_key'], e['key']): return False
    if 'md' in w and not (w['md'][0] <= c.md <= w['md'][1]): return False
    if 'dow' in w and c.dow not in w['dow']: return False
    if w.get('not_ember') and c.ember: return False
    if 'lessons' in w and e['lessons'] != w['lessons']: return False
    if 'title' in w and not re.search(w['title'], c.title): return False
    return True

PAGEHEAD = json.load(open(os.path.join(REPO, 'tools/check/data/pagehead1924.json')))['pages']
@sp('page_cite')
def _(c, r, h, txt):
    """every citation of the 1924 book names the page printed in the running head of the pdf page it gives"""
    bad = []
    for x in c.R[h]:
        src = c.day.get('k', {}).get(x['key'], '')
        for part in re.split(r';|\u2014|—', src):
            if re.search(r'1962|1909|1933|Antiphonar|Ordo|Martyrolog', part): continue          # citations of other books
            for m in re.finditer(r'\bpp?\. ?\[?(\d+\*?)\]?(?:-\[?\d+\*?\]?)? \(pdf (\d+)', part):
                want = PAGEHEAD.get(m.group(2))
                if want and want != m.group(1): bad.append('%s: p. %s (pdf %s), the page prints %s' % (x['key'], m.group(1), m.group(2), want))
    return not bad, ' | '.join(sorted(set(bad))[:4])
def check(date, path=None):
    path = path or os.path.join(REPO, 'data/office', date[:4], date[5:] + '.json')
    day = whole(path); day['b'] = {k: re.sub(r'(?m)^⟦\w*⟧<n>[^\n]*⟨\w+⟩</n>\n?', '', v) for k, v in day['b'].items()}   # (without the lines of bearing, tools/office/posture.py, which stand between a heading and its text)
    c = Ctx(date, day, engine(date))
    res = []
    for r in SPEC:
        if not applies(r, c): continue
        hs = [h for h in HOURS if h in c.H] if r['hour'] == '*' else [r['hour']]
        for h in hs:
            if h not in c.H: res.append((r, h, False, 'Hour missing')); continue
            txt = '\n'.join(c.H[h]); spn = r.get('special')
            if spn:
                out = SPECIAL[spn](c, r, h, txt)
                if out is None: continue
                ok, why = out
            elif 'require' in r:
                t = txt if r.get('text') != 'clean' else c.text(h)
                if r.get('unless') and re.search(r['unless'], c.text(h, notes=True)): continue
                ok = bool(re.search(r['require'], t)); why = 'missing /%s/' % r['require']
            elif 'forbid' in r:
                t = txt if r.get('text') != 'clean' else c.text(h)
                if r.get('seg'): t = seg(t, r['seg'][0], tuple(r['seg'][1:]))
                m = re.search(r['forbid'], t); ok = not m; why = 'found: ' + (t[max(0, m.start() - 60):m.end()].replace('\n', ' ') if m else '')
            else:
                continue
            res.append((r, h, ok, why))
    return res

if __name__ == '__main__':
    args = sys.argv[1:]; f = None; listing = '--list' in args
    if listing: args.remove('--list')
    if '--file' in args: i = args.index('--file'); f = args[i + 1]; del args[i:i + 2]
    err = 0; tot = {}
    for date in args:
        res = check(date, f)
        bad = [x for x in res if not x[2]]
        ne = sum(1 for x in bad if x[0]['severity'] == 'error')
        print('%s: %d checks, %d failed (%d error)' % (date, len(res), len(bad), ne))
        for r, h, ok, why in bad:
            print('  %-8s %-20s %-12s %s  [%s]' % (r['severity'].upper(), r['id'], h, why[:220], r['cite'][:90]))
            if r['severity'] == 'error': err += 1
            tot[r['id']] = tot.get(r['id'], 0) + 1
    if len(args) > 1:
        print('failures by rule:', ', '.join('%s %d' % kv for kv in sorted(tot.items(), key=lambda kv: -kv[1])))
    sys.exit(1 if err else 0)
