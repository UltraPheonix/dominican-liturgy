"""Build data/en_stress.js: the English words of the Mass readings (data/readings33.js, Douay-Rheims) with their
syllables and stress, for the English adaptation of the Dominican reading tone (js/entone.js, beta).
Stress: the CMU Pronouncing Dictionary (cmudict); syllables: pyphen (en_US) hyphenation forced to the CMU count,
else a vowel-group split; overrides below for Douay archaisms and names. Unknown words are logged to
tools/check/out/en_fallback.txt.  usage: python3 tools/enchant/build_stress.py"""
import json, re, sys, collections
import cmudict, pyphen

R = 'data/readings33.js'
s = open(R, encoding='utf-8').read()
D = json.loads(s[s.index('{'):s.rindex('}') + 1])
CMU = cmudict.dict()
HY = pyphen.Pyphen(lang='en_US', left=1, right=1)
HY2 = pyphen.Pyphen(lang='en_US')

# hand overrides: word -> (syllables, primary-stress index)   (Douay archaisms and names cmudict lacks or mis-stresses)
OV = {
    'saith': (['saith'], 0), 'hath': (['hath'], 0), 'doth': (['doth'], 0), 'hast': (['hast'], 0), 'dost': (['dost'], 0),
    'shalt': (['shalt'], 0), 'wilt': (['wilt'], 0), 'spake': (['spake'], 0), 'thee': (['thee'], 0), 'thou': (['thou'], 0),
    'thy': (['thy'], 0), 'thine': (['thine'], 0), 'ye': (['ye'], 0), 'art': (['art'], 0), 'wast': (['wast'], 0),
    'unto': (['un', 'to'], 0), 'into': (['in', 'to'], 0), 'upon': (['up', 'on'], 1), 'thereof': (['there', 'of'], 1),
    'whereof': (['where', 'of'], 1), 'therefore': (['there', 'fore'], 0), 'wherefore': (['where', 'fore'], 0),
    'amen': (['a', 'men'], 1), 'alleluia': (['al', 'le', 'lu', 'ia'], 2),
    'bethsaida': (['beth', 'sa', 'i', 'da'], 2), 'nazareth': (['naz', 'a', 'reth'], 0), 'jerusalem': (['je', 'ru', 'sa', 'lem'], 1),
    'israel': (['is', 'ra', 'el'], 0), 'emmanuel': (['em', 'man', 'u', 'el'], 1), 'pharisees': (['phar', 'i', 'sees'], 0),
    'pharisee': (['phar', 'i', 'see'], 0), 'galilee': (['gal', 'i', 'lee'], 0), 'capharnaum': (['ca', 'phar', 'na', 'um'], 1),
    'juda': (['ju', 'da'], 0), 'judea': (['ju', 'de', 'a'], 1), 'judaea': (['ju', 'dae', 'a'], 1), 'isaias': (['i', 'sa', 'i', 'as'], 2),
    'jeremias': (['jer', 'e', 'mi', 'as'], 2), 'elias': (['e', 'li', 'as'], 1), 'eliseus': (['el', 'i', 'se', 'us'], 2),
    'moses': (['mo', 'ses'], 0),
    # the psalter (data/en_stress_ps.js): words the dictionary lacks
    'favourable': (['fa', 'vour', 'a', 'ble'], 0), 'favourably': (['fa', 'vour', 'a', 'bly'], 0), 'housetop': (['house', 'top'], 0),
    'iniquitously': (['i', 'ni', 'qui', 'tous', 'ly'], 1), 'inmost': (['in', 'most'], 0), 'prevaricators': (['pre', 'va', 'ri', 'ca', 'tors'], 1),
    'putrified': (['pu', 'tri', 'fied'], 0), 'sepulchres': (['se', 'pul', 'chres'], 0), 'skilfulness': (['skil', 'ful', 'ness'], 0),
    'suppliants': (['sup', 'pli', 'ants'], 0), 'turtledove': (['tur', 'tle', 'dove'], 0), 'uncreated': (['un', 'cre', 'a', 'ted'], 2),
    'unmoveable': (['un', 'move', 'a', 'ble'], 1), 'unsatiable': (['un', 'sa', 'ti', 'a', 'ble'], 1), 'blaspheme': (['blas', 'pheme'], 1),
    'chastisements': (['chas', 'tise', 'ments'], 1), 'curdled': (['cur', 'dled'], 0), 'enkindled': (['en', 'kin', 'dled'], 1),
    'manacles': (['ma', 'na', 'cles'], 0), 'plenteous': (['plen', 'te', 'ous'], 0), 'withholden': (['with', 'hol', 'den'], 1),
    'gomorrha': (['go', 'mor', 'rha'], 1), 'ephrata': (['eph', 'ra', 'ta'], 0), 'philisthiim': (['phi', 'lis', 'thi', 'im'], 1), 'jesus': (['je', 'sus'], 0), 'christ': (['christ'], 0), 'god': (['god'], 0),
}
for w, sp in {'wherewith': 'where-with|1', 'whereunto': 'where-un-to|1', 'sepulchre': 'sep-ul-chre|0', 'soever': 'so-ev-er|1',
    'hireling': 'hire-ling|0', 'housetops': 'house-tops|0', 'kinsmen': 'kins-men|0', 'prophesy': 'proph-e-sy|0',
    'reprove': 're-prove|1', 'unleavened': 'un-leav-ened|1', 'undefiled': 'un-de-filed|2', 'uttermost': 'ut-ter-most|0',
    'hearkeneth': 'heark-en-eth|0', 'covetousness': 'cov-et-ous-ness|0', 'similitude': 'si-mil-i-tude|1', 'paraclete': 'par-a-clete|0',
    'longsuffering': 'long-suf-fer-ing|1', 'conformable': 'con-form-a-ble|1', 'unsearchable': 'un-search-a-ble|1', 'canticle': 'can-ti-cle|0',
    'victuals': 'vict-uals|0', 'tetrarch': 'te-trarch|0', 'transmigration': 'trans-mi-gra-tion|2', 'salutation': 'sal-u-ta-tion|2',
    'supplication': 'sup-pli-ca-tion|2', 'fornication': 'for-ni-ca-tion|2', 'deliveredst': 'de-liv-er-edst|1', 'blasphemed': 'blas-phemed|1',
    'beelzebub': 'be-el-ze-bub|1', 'thessalonians': 'thes-sa-lo-ni-ans|3', 'philippians': 'phi-lip-pi-ans|1', 'ephesians': 'e-phe-si-ans|1',
    'galatians': 'ga-la-ti-ans|1', 'zacheus': 'za-che-us|1', 'zebedee': 'ze-be-dee|0', 'libanus': 'li-ba-nus|0', 'bethania': 'be-tha-ni-a|2',
    'eleazar': 'e-le-a-zar|2', 'ezechiel': 'e-ze-chi-el|1', 'salathiel': 'sa-la-thi-el|1', 'machabees': 'ma-cha-bees|0',
    'chanaanite': 'cha-na-an-ite|0', 'chaldeans': 'chal-de-ans|1', 'caiphas': 'cai-phas|0', 'cleophas': 'cle-o-phas|0',
    'jechonias': 'je-cho-ni-as|2', 'ezechias': 'e-ze-chi-as|2', 'josaphat': 'jo-sa-phat|0', 'joatham': 'jo-a-tham|0', 'joakim': 'jo-a-kim|0',
    'naasson': 'na-as-son|0', 'roboam': 'ro-bo-am|0', 'ninive': 'ni-ni-ve|0', 'parasceve': 'pa-ra-sce-ve|2', 'firstfruits': 'first-fruits|0',
    'offscouring': 'off-scour-ing|0', 'hundredfold': 'hun-dred-fold|0', 'husbandman': 'hus-band-man|0', 'husbandmen': 'hus-band-men|0',
    'bondwoman': 'bond-wo-man|0', 'handmaid': 'hand-maid|0', 'giezi': 'gi-e-zi|1', 'achaz': 'a-chaz|0', 'achim': 'a-chim|0',
    'abiud': 'a-bi-ud|1', 'eliud': 'e-li-ud|1', 'aram': 'a-ram|0', 'azor': 'a-zor|0', 'obed': 'o-bed|0', 'sadoc': 'sa-doc|0',
    'aminadab': 'a-mi-na-dab|1', 'zorobabel': 'zo-ro-ba-bel|1', 'eliacim': 'e-li-a-cim|1', 'habacuc': 'ha-ba-cuc|0', 'naaman': 'na-a-man|0',
    'jona': 'jo-na|0', 'joram': 'jo-ram|0', 'esron': 'es-ron|0', 'esdras': 'es-dras|0', 'saviour': 'sa-viour|0', 'savour': 'sa-vour|0',
    'blessed': 'bless-ed|0', 'cursed': 'curs-ed|0', 'wherein': 'where-in|1', 'therein': 'there-in|1', 'herein': 'here-in|1', 'within': 'with-in|1', 'without': 'with-out|1',
    'whereupon': 'where-up-on|2', 'hereafter': 'here-af-ter|1', 'thereupon': 'there-up-on|2', 'candlestick': 'can-dle-stick|0',
    'candlesticks': 'can-dle-sticks|0', 'sion': 'si-on|0', 'whosoever': 'who-so-ev-er|2', 'whatsoever': 'what-so-ev-er|2', 'whomsoever': 'whom-so-ev-er|2',
    'howsoever': 'how-so-ev-er|2', 'whensoever': 'when-so-ev-er|2', 'wheresoever': 'where-so-ev-er|2', 'concupiscence': 'con-cu-pis-cence|1',
    'concupiscences': 'con-cu-pis-cen-ces|1', 'epistle': 'e-pis-tle|1', 'epistles': 'e-pis-tles|1', 'apostle': 'a-pos-tle|1', 'apostles': 'a-pos-tles|1', 'raiment': 'rai-ment|0', 'publican': 'pub-li-can|0', 'publicans': 'pub-li-cans|0'}.items():
    p_, a_ = sp.split('|'); OV[w] = (p_.split('-'), int(a_))
for w, (p_, a_) in OV.items(): assert ''.join(p_) == w, (w, p_)
FUNC = set('a an the of to in on at by for from with and or nor but if as than that so be is am are was were o oh unto into upon'.split())

def bare(w):
    return re.sub(r"[^a-z']", '', w.lower()).strip("'")

ONSETS = set('bl br cl cr dr fl fr gl gr pl pr sc sk sl sm sn sp st tr th ch sh ph wh qu tw sw dw str spr scr spl thr chr shr sch'.split())
def vgroups(w, names=False):
    """split a written word into vowel-group syllables (consonant before a vowel starts the syllable)"""
    w2 = w
    nuc = []
    for m in re.finditer(r"[aeiouy]+", w2):
        g, st = m.group(), m.start()
        # i/e before another vowel is its own syllable in the Latin names of the Douay (A-ra-bi-a, A-na-ni-as, Ju-de-a)
        cut = [] if not names else [k + 1 for k in range(len(g) - 1) if (g[k] == 'i' and g[k + 1] in 'aou' and not re.match(r'[tsc]i[ao]ns?$', w2[st + k - 1:])) or (g[k] == 'e' and g[k + 1] == 'a' and st + k + 2 == len(w2))]
        q = 0
        for c in cut + [len(g)]:
            nuc.append(type('M', (), {'start': (lambda a: lambda self=None: a)(st + q), 'end': (lambda b: lambda self=None: b)(st + c)})())
            q = c
    # silent final e (not -le), -es/-ed after most consonants
    if len(nuc) > 1 and re.search(r"[^aeiouy]e$", w2) and not re.search(r"[^aeiouy]le$", w2): nuc = nuc[:-1]
    if len(nuc) > 1 and re.search(r"[^aeiouytd]ed$", w2): nuc = nuc[:-1]
    if len(nuc) > 1 and re.search(r"[^aeiouyszxgc]es$|[^aeiouysc]hes$", w2) and not re.search(r"(s|z|x|ch|sh|ge|ce)es$", w2): nuc = nuc[:-1]
    if len(nuc) <= 1: return [w]
    cuts = []
    for a, b in zip(nuc, nuc[1:]):
        cons = w2[a.end():b.start()]
        if len(cons) <= 1: cuts.append(a.end()); continue
        # the longest valid onset goes with the next syllable (sack-cloth, Lys-tra, Es-dras, first-fruits)
        on = 1
        for k in (3, 2):
            if k <= len(cons) and cons[-k:] in ONSETS: on = k; break
        # a final -le takes its consonant (lit-tle, can-dle, tit-tle, ta-ble)
        if b.start() == len(w2) - 1 and w2.endswith('le') and cons.endswith('l') and len(cons) >= 2: on = 2
        cuts.append(b.start() - on)
    out, p = [], 0
    for c in cuts: out.append(w2[p:c]); p = c
    out.append(w2[p:])
    out = [x for x in out if x]
    # an ending that begins with a vowel keeps the stem whole (knock-eth, burn-ing, count-ed, seek-ing, com-mend-eth),
    # unless the consonant is doubled (sit-ting, run-ning)
    m = re.match(r'^([^aeiouy]+)(eth|est|ing|ed|edst)$', out[-1]) if len(out) > 1 else None
    stem = w2[:len(w2) - len(m.group(2))] if m else ''
    if m and not (out[-2] and out[-2][-1] == m.group(1)[0]) and (stem in CMU or stem + 'e' in CMU):   # a real stem (not fa-ther)
        out[-2] += m.group(1); out[-1] = m.group(2)
    return out

def fit(parts, n):
    """force a split to n syllables: merge the shortest neighbours, or split the longest at a vowel boundary"""
    parts = list(parts)
    while len(parts) > n:
        i = min(range(len(parts) - 1), key=lambda k: len(parts[k]) + len(parts[k + 1])); parts[i:i + 2] = [parts[i] + parts[i + 1]]
    guard = 0
    while len(parts) < n and guard < 10:
        guard += 1
        i = max(range(len(parts)), key=lambda k: len(parts[k])); p = parts[i]
        m = re.search(r"[aeiouy][^aeiouy]*?(?=[aeiouy])|[aeiouy](?=[aeiouy])", p)
        if not m or m.end() >= len(p): break
        parts[i:i + 1] = [p[:m.end()], p[m.end():]]
    return parts

LATIN_END = re.compile(r"(ias|ius|ia|ea|eus|ael|iel)$")
def guess_stress(n, w, parts=None):
    if n <= 1: return 0
    if parts and n >= 3 and LATIN_END.search(w): return n - 2         # A-na-ní-as, Ju-dé-a, Za-ché-us (Latin penult i/e)
    if parts and n >= 3 and len(re.sub(r"[aeiouy]", '', parts[-2])) >= 2: return n - 2   # closed penult: A-ret-as? keep Latin weight rule
    if re.search(r"(tion|sion|cian|tial|cial|ious|eous|ity|ic|ical)$", w): return max(0, n - 2) if not w.endswith(('ity', 'ical')) else max(0, n - 3)
    if re.search(r"(eth|est)$", w) and n >= 2: return n - 2 if n == 2 else n - 3
    # a verb with a Latin prefix stresses the root (be-sought, re-prove, en-treat, ad-jure, ap-per-tain)
    if parts and re.match(r"(be|re|de|en|em|ad|ap|ac|af|as|at|com|con|for|ex|im|in|ob|per|pro|sub|sup|a)$", parts[0]) and not w[0].isupper(): return 1 if n <= 3 else n - 2
    return 0 if n <= 2 else n - 3

SUF = [('ing', 1), ('eth', 1), ('est', 1), ('ers', 1), ('er', 1), ('ness', 1), ('ly', 1), ('ed', None), ('es', None), ('s', 0), ('d', 0)]
def stemmed(w):
    """a word cmudict lacks but whose stem it has (affrighted, adorers, anothers): the stem's stress"""
    for suf, add in SUF:
        if not w.endswith(suf) or len(w) - len(suf) < 2: continue
        stem = w[:-len(suf)]
        for cand in (stem, stem + 'e', stem[:-1] if len(stem) > 2 and stem[-1] == stem[-2] else None, stem[:-1] + 'y' if stem.endswith('i') else None):
            pr = cand and CMU.get(cand)
            if not pr: continue
            st = [int(p[-1]) for p in pr[0] if p[-1].isdigit()]
            if add is None: add = 1 if (suf == 'ed' and stem[-1] in 'td') or (suf == 'es' and re.search(r"(s|z|x|ch|sh)$", stem)) else 0
            n = len(st) + add; acc = st.index(1) if 1 in st else 0
            parts = vgroups(w)
            if len(parts) != n: parts = HY.inserted(w).split('-')
            if len(parts) != n: parts = fit(vgroups(w), n)
            return parts, acc
    return None, 0

words = collections.Counter()
for k, rs in D.items():
    for r in rs:
        for f in ('en', 'title_en'):
            for w in re.split(r"[\s\-—–]+", (r.get(f) or '')):
                b = bare(w)
                if b and re.search('[a-z]', b): words[b] += 1

def analyse_words(words):
    out, fall, mism = {}, [], []
    for w in sorted(words):
        if w in OV:
            parts, acc = OV[w]; sec = -1
        else:
            pr = CMU.get(w) or CMU.get(w.replace("'", '')) or CMU.get(re.sub(r'our(s|ed|er|ers|ing)?$', r'or\1', w)) or CMU.get(re.sub(r'is(e|ed|es|ing)$', r'iz\1', w))
            if not pr and re.search(r"(eth|est)$", w):
                # archaic verb endings: the stem's stress, + one unstressed syllable (believeth, comest)
                stem = w[:-3]
                for cand in (stem, stem + 'e', stem[:-1] if len(stem) > 2 and stem[-1] == stem[-2] else None):
                    if cand and CMU.get(cand):
                        ph = CMU[cand][0]; st = [int(p[-1]) for p in ph if p[-1].isdigit()]
                        pr = [ph + ['EH0', 'TH']]; break
            if pr:
                st = [int(p[-1]) for p in pr[0] if p[-1].isdigit()]
                n = len(st); acc = st.index(1) if 1 in st else 0
                sec = next((i for i, x in enumerate(st) if x == 2 and i < acc - 1), -1)
                if n == 1: parts = [w]
                else:
                    cand = [vgroups(w), HY2.inserted(w).split('-'), HY.inserted(w).split('-')]   # the onset rule first (ci-ty, pro-phets)
                    parts = next((c for c in cand if len(c) == n), None)
                    if not parts:
                        orth = vgroups(w)
                        if len(orth) == n - 1 and re.search(r"(sm|sms|ire|ires|ired|iring|our|ours|oured)$", w):
                            acc = min(acc, len(orth) - 1); parts = orth          # bap-tism, de-sire: the written syllables
                        else: parts = fit(orth, n); mism.append(w + ':' + '-'.join(parts))
            else:
                parts, acc = (None, 0) if re.search(r'(ias|ius|eus|iel|ael)$', w) else stemmed(w)
                if parts is None:
                    parts = vgroups(w, True); n = len(parts); acc = guess_stress(n, w, parts)
                    fall.append('%s\t%s\t%d\t%d' % (w, '-'.join(parts), acc, words[w]))
                sec = -1
        if len(parts) > 1 or w in OV:
            out[w] = '-'.join(parts) + '|' + str(acc) + ('|' + str(sec) if sec >= 0 else '')
        elif re.search(r"[aeiouy][^aeiouy]*[aeiouy]", w):
            out[w] = 1          # a monosyllable whose spelling looks like two (passed, whole, waves, moved)
    return out, fall, mism
out, fall, mism = analyse_words(words)

open('data/en_stress.js', 'w', encoding='utf-8').write(
    '/* English syllables and stress of the words of the Mass readings (Douay-Rheims), built by tools/enchant/build_stress.py\n'
    '   from the CMU Pronouncing Dictionary; word: "syl-la-bles|primary[|secondary]" (0-based), or 1 for a monosyllable spelt with two\n'
    '   vowel groups (passed, whole); other monosyllables are not listed. */\n'
    'window.EN_STRESS = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
import os
os.makedirs('tools/check/out', exist_ok=True)
open('tools/check/out/en_fallback.txt', 'w').write('word\tsplit\tstress\tcount\n' + '\n'.join(fall) + '\n')
print('words', len(words), 'listed', len(out), 'fallback', len(fall), 'forced splits', len(mism), 'bytes', os.path.getsize('data/en_stress.js'))
print('forced sample', mism[:25])

# the words of the English psalter (data/psalter_en.js, the psalm-tone tool) that the readings do not have: a second file,
# loaded only by psalms.html, so that data/en_stress.js stays as it is
P = 'data/psalter_en.js'
if os.path.exists(P):
    ps = open(P, encoding='utf-8').read()
    PS = json.loads(ps[ps.index('['):ps.rindex(']') + 1])
    pw = collections.Counter()
    for x in PS:
        for v in x[3]:
            for w in re.split(r"[\s\-—–]+", v[1]):
                b = bare(w)
                if b and re.search('[a-z]', b) and b not in words: pw[b] += 1
    for g in ('Glory be to the Father, and to the Son, and to the Holy Ghost. As it was in the beginning, is now, and ever shall be, world without end. Amen.').split():
        b = bare(g)
        if b and b not in words: pw[b] += 1
    o2, f2, m2 = analyse_words(pw)
    open('data/en_stress_ps.js', 'w', encoding='utf-8').write(
        '/* English syllables and stress of the words of the psalter not in data/en_stress.js (tools/enchant/build_stress.py) */\n'
        'window.EN_STRESS = Object.assign(window.EN_STRESS || {}, ' + json.dumps(o2, ensure_ascii=False, separators=(',', ':')) + ');\n')
    open('tools/check/out/en_fallback_psalter.txt', 'w').write('word\tsplit\tstress\tcount\n' + '\n'.join(f2) + '\n')
    print('psalter words', len(pw), 'listed', len(o2), 'fallback', len(f2), 'bytes', os.path.getsize('data/en_stress_ps.js'))

# the words of the Office in English (both rites) that the readings and the psalter do not have: a third file, loaded by the Office
# only when its psalms and readings are sung in English (js/entones.js; Joseph, 23 Dec 2026)
import glob
ow = collections.Counter()
for rite in ('data/office', 'data/office1909'):
    com = json.load(open(rite + '/common.json', encoding='utf-8')); com = com.get('b', com)
    for f in sorted(glob.glob(rite + '/20*/*.json')):
        D2 = json.load(open(f, encoding='utf-8')); B2 = D2.get('b', {})
        for h, rs in D2['h'].items():
            for r in rs:
                t = (B2.get(r[1]) or com.get(r[1]) or '') if len(r) > 1 else ''
                if not isinstance(t, str): continue
                t = re.sub(r'<(n|h)>.*?</\1>|⟦[^⟧]*⟧|⟨[^⟩]*⟩|§\S+', ' ', t); t = re.sub(r'<[^>]*>', ' ', t)
                for w in re.split(r"[\s\-—–]+", t):
                    b = bare(w)
                    if b and re.search('[a-z]', b) and b not in words and b not in pw: ow[b] += 1
# names and Church words of the Office: the Latin stress (Eu-se-bi-us, An-to-ni-nus, Ger-ma-nus), and overrides
OFF = """vouchsafe vouch-safe|1 vouchsafed vouch-safed|1 vouchsafest vouch-saf-est|1 breviary bre-vi-ar-y|0 allurements al-lure-ments|1 allurement al-lure-ment|1
defilements de-file-ments|1 defilement de-file-ment|1 eleison e-lei-son|1 kyrie ky-ri-e|0 christe chris-te|0 continence con-ti-nence|0 shamefaced shame-faced|0 forechosen fore-cho-sen|1
diocletian di-o-cle-tian|2 callistus cal-lis-tus|1 callixtus cal-lix-tus|1 impiety im-pi-e-ty|1 auxerre aux-erre|1 zacchaeus zac-chae-us|1 zachaeus za-chae-us|1 gallienus gal-li-e-nus|2
episcopate e-pis-co-pate|1 irenaeus i-re-nae-us|2 coeternal co-e-ter-nal|2 autun au-tun|1 handmaiden hand-maid-en|0 handmaidens hand-maid-ens|0 effectually ef-fec-tu-al-ly|1
consubstantial con-sub-stan-tial|2 almsgiving alms-giv-ing|0 unconquerable un-con-quer-a-ble|1 thessalonica thes-sa-lo-ni-ca|3 cyriacus cy-ri-a-cus|1 paralipomenon pa-ra-li-po-me-non|3
lamentations lam-en-ta-tions|2 isai i-sa-i|0 theodulus the-o-du-lus|1 apollinaris a-pol-li-na-ris|3 sebaste se-bas-te|1 unfading un-fad-ing|1 viterbo vi-ter-bo|1 jesu je-su|0 cordoba cor-do-ba|0
ecclesiasticus ec-cle-si-as-ti-cus|3 suppliant sup-pli-ant|0 incorrupt in-cor-rupt|2 unlearned un-learn-ed|1 unwonted un-wont-ed|1 damasus dam-a-sus|0 chrysostom chry-sos-tom|1
ceslaus ces-la-us|0 nicholas nich-o-las|0 rheims rheims|0 seraphic se-raph-ic|1 thessalonians thes-sa-lo-ni-ans|2 martyrology mar-tyr-ol-o-gy|2 antiphon an-ti-phon|0 responsory re-spon-so-ry|1
compline com-pline|0 consolest con-sol-est|1 paschal pas-chal|0 dominic dom-i-nic|0 dominican do-min-i-can|1 preachers preach-ers|0 magnificat mag-ni-fi-cat|1 benedictus ben-e-dic-tus|2"""
for w, sp in zip(OFF.split()[::2], OFF.split()[1::2]): OV[w] = (sp.split('|')[0].split('-'), int(sp.split('|')[1]))
_guess = guess_stress
def guess_stress(n, w, parts=None):
    if parts and n >= 3:
        if re.search(r"(tions|sions|tious|cious|gious)$", w): return n - 2
        if re.search(r"(ius|ium|ia|io|ii|ian|ians)$", w): return n - 3 if parts[-1][0] in 'aeiou' else n - 2      # Eu-se-bi-us, Cam-pa-ni-a, Au-re-li-an
        if re.search(r"(aeus|aea|eus)$", w): return n - 2
        if re.search(r"(an|in|en|on|at|it|ut|ar|or|er|os|iv|av|ens|ell|ill|ist|est|ust|ant|ent)(us|a|um|is|es|o)$", w): return n - 2      # Ger-ma-nus, An-to-ni-nus, For-tu-na-tus
    return _guess(n, w, parts)
o3, f3, m3 = analyse_words(ow)
open('data/en_stress_of.js', 'w', encoding='utf-8').write(
    '/* English syllables and stress of the words of the Office not in data/en_stress.js or data/en_stress_ps.js (tools/enchant/build_stress.py) */\n'
    'window.EN_STRESS = Object.assign(window.EN_STRESS || {}, ' + json.dumps(o3, ensure_ascii=False, separators=(',', ':')) + ');\n')
open('tools/check/out/en_fallback_office.txt', 'w').write('word\tsplit\tstress\tcount\n' + '\n'.join(f3) + '\n')
print('office words', len(ow), 'listed', len(o3), 'fallback', len(f3), 'bytes', os.path.getsize('data/en_stress_of.js'))
