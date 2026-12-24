"""Chant for both Offices, tied to the words: every antiphon, hymn and responsory of the 1954 and the 1909 Office that has no chant
yet is given the Dominican melody the site already has for the same words (Joseph, 17 Dec 2026: "the chant is tied to the Antiphon
so if we find a problem ... we don't have to redo the entire chant thing").

The tie: data/chant/office.json has one entry for each text: its key is the letters of the text (js/chant.js key(): no accents,
capitals or points), its value the score (data/chant/op/ID.gabc), mode, and so on. One score serves every place and both Offices.
  python3 tools/chant/match_offices.py            what would be added
  python3 tools/chant/match_offices.py --write    add it
  python3 tools/chant/match_offices.py --ties     the check after a correction of the texts: ties whose text is no longer in the
                                                  Offices, each with the text that took its place (--write moves the tie)
Scores: those the site has (data/chant/op), then GregoBase's Dominican Office books (tools/gregobase/gb_op.json: Antiphonarium O.P. 1933,
Matutinum 1936, Completorium 1949, Officium Hebdomadae Sanctae 1965, Antiphonarium 1862, Processionarium 1913), whose score is then written to data/chant/op.
Only exact words: the letters of the score and of the text must be the same; the one freedom is the Allelúia that closes an antiphon
in Paschaltide. No new melody is made here. Entry: [ID, mode, closing Allelúia, 1 = the whole hymn is notated, differentia, letters of
the notated strophe (hymns of which only the first strophe is notated)]."""
import json, re, os, sys, glob, unicodedata, collections, difflib
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); MAP = os.path.join(R, 'data/chant/office.json')
def K(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z]', '', s.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i'))
Y = lambda k: k.replace('y', 'i').replace('ph', 'f').replace('michi', 'mihi').replace('nichil', 'nihil')
SP = {"'æ": 'æ', "'ae": 'æ', 'ae': 'æ', "'oe": 'œ', "'œ": 'œ', 'oe': 'œ'}
def lyrics(g, elided=False):
    """the letters under the notes; elided: with the vowels printed small because they are not sung ("turb<i>a</i> et")"""
    g = g.split('%%', 1)[-1]
    if elided: g = re.sub(r'<i>([aeiouæœ]m?)</i>', r'\1', g)
    g = re.sub(r'%[^\n]*', '', g); g = re.sub(r'<sp>(.*?)</sp>', lambda m: SP.get(m.group(1), ''), g)
    g = re.sub(r'<(alt|v)>.*?</\1>|<i>.*?</i>', '', g, flags=re.S); g = re.sub(r'\([^)]*\)', '', g); g = re.sub(r'<[^>]*>|[{}\[\]]', '', g)
    return re.sub(r'(euouae|seculorumamen)+$', '', K(g))
NAME = re.compile(r'<i>\s*N\.?\s*</i>\.?')                  # the place of the Saint's name in a score of the Common
def noTP(g): return lyrics(re.split(r'<i>\s*(?:T\.\s*P|P\.\s*Tr|Ps)\.\s*</i>', g)[0], True)      # without the ending of Paschaltide ("T. P."), which js/chant.js shows only then
def SPELL(k):
    """one spelling for the pairs in which the books differ and the word is the same (pœna, pæna; nunquam, numquam; exsilium, exilium; littore, litore)"""
    k = k.replace('ae', 'e').replace('oe', 'e').replace('h', '').replace('xs', 'x').replace('xc', 'xs').replace('nqu', 'mqu').replace('np', 'mp').replace('mpt', 'nt').replace('commist', 'commixt')
    return re.sub(r'(.)\1', r'\1', k)
HERE = os.path.dirname(os.path.abspath(__file__)); _j = lambda f: {k: v for k, v in json.load(open(os.path.join(HERE, f), encoding='utf-8')).items() if k != '_about'} if os.path.exists(os.path.join(HERE, f)) else {}
TEXT = _j('score_text.json')          # slips of GregoBase's letters
VARIANT = _j('variants.json')         # {key of the text: [score, what the Antiphonary reads there]}: the same antiphon, a word different in the two books
def mended(i, g):
    for a, b in TEXT.get(i, []): g = g if b in g else g.replace(a, b)
    return g
plain = lambda l: re.sub(r'<[^>]+>|⟦[^⟧]*⟧', '', l).strip()
VR = collections.defaultdict(collections.Counter)      # the verses a responsory is printed with: {key: {letters of the verse: places}}
VSIGN = re.compile(r'<sp>V/?</sp>\.?|<v>\\\\?Vbar</v>\.?|℣\.?|<i>=</i>')
def verse_of(g):
    """the letters of the (first) verse of a score, as SPELL writes them, and whether it has the Gloria Patri ("letters|G")"""
    x = VSIGN.split(g.split('%%', 1)[-1])
    if len(x) < 2: return ''
    v = SPELL(Y(lyrics('%%' + re.split(r'\*|†', re.sub(r'<i>\*</i>|<sp>\*</sp>', '*', x[1]))[0], True)))
    if v.startswith('gloriapatri'): v = ''
    return v[:60] + ('|G' if 'gloriapatri' in SPELL(Y(lyrics(g))) else '')
def same_verse(a, b):
    """a: the verse of the score; b: that of the book"""
    a = a.split('|')[0]; b = SPELL(Y(b)); n = min(len(a), len(b), 60)
    return n > 5 and difflib.SequenceMatcher(None, a[:n], b[:n], False).ratio() > 0.88
def pieces():
    """{key: (kind, letters of the piece, first text, Hours, places, file)} of both Offices, keyed as js/office.js chantSegs()"""
    out = {}
    def put(k, kind, letters, t, h, f):
        x = out.setdefault(k, [kind, letters, t, set(), 0, f]); x[3].add(h); x[4] += 1
    def vr(k, L, i):
        v = next((L[j] for j in range(i + 1, min(i + 4, len(L))) if L[j].startswith('<r>℣.</r>')), None)
        if v and not (i and 'Glória Patri' in L[i - 1]) and 'Glória Patri' not in v and (i + 1 == len(L) or not L[i + 1].strip() == ''): VR[k][K(plain(v)[2:])] += 1
    for base in ('data/office', 'data/office1909'):
        c = os.path.join(R, base, 'common.json'); co = json.load(open(c, encoding='utf-8')) if os.path.exists(c) else {}; co = co.get('b', co)
        for f in sorted(glob.glob(os.path.join(R, base, '20??', '*.json'))):
            d = json.load(open(f, encoding='utf-8')); fl = os.path.relpath(f, R)
            for h in d['h']:
                for r in d['h'][h]:
                    L = (d['b'].get(r[0]) or co.get(r[0]) or '').split('\n')
                    for i, l in enumerate(L):
                        p = plain(l)
                        if re.match(r'(?:⟦\w*⟧)?<h>Invitatorium', L[0]):
                            if l.startswith('<r>Ant.</r>') and not any(q.startswith('<r>Ant.</r>') for q in L[:i]): put('iv' + K(p[4:]), 'iv', K(p[4:]), p[5:], h, fl)
                        elif l.startswith('<r>Ant.</r>'): put(K(p[4:]), 'an', K(p[4:]), p[5:], h, fl)
                        elif re.match(r'^<[rh]>Hymnus</[rh]>$', l.strip()):
                            j = i + 1
                            while j < len(L) and (not L[j].strip() or re.match(r'^(?:⟦\w*⟧)?<n>.*</n>$', L[j].strip())): j += 1
                            if j < len(L): e = next((n for n in range(j, len(L)) if re.match(r'^Amen\.?$', plain(L[n])) or L[n].startswith('<r>℣')), len(L)); put('hy' + K(plain(L[j])), 'hy', K(' '.join(plain(x) for x in L[j:e] if not x.startswith('<n>'))), p and plain(L[j]), h, fl)
                        elif l.startswith('<r>℟.br.</r>'): vr('rb' + K(p[5:]), L, i); put('rb' + K(p[5:]), 'rb', K(p[5:]), p[6:], h, fl)
                        elif re.match(r'^<r>℟\.</r>.* \* ', l) and i + 1 < len(L) and re.match(r'<r>[℣℟]\.</r>', L[i + 1]): vr('re' + K(p[2:].split('*')[0]), L, i); put('re' + K(p[2:].split('*')[0]), 're', K(p[2:]), p[3:], h, fl)
    return out
def name(t, a, b):
    """the words of t whose letters stand from a to b (the Saint's name), as printed"""
    n = 0; out = []
    for w in re.findall(r'\S+', t):
        m = len(Y(K(w)))
        if n >= a and n + m <= b and m: out.append(w)
        n += m
    x = ' '.join(out).rstrip(',.:;'); return x if len(Y(K(x))) == b - a else None
def adapted(P, M, add, SRC, st, ex, LY):
    """the pieces of the Nocturnale whose words differ from ours by a slip, a spelling or a word of as many syllables (nocturnale/fit.py):
    our words under its notes; each difference is kept in nocturnale/adapted.json"""
    N = [x for x in SRC.values() if x.get('src') == 'NOP']
    if not N: return
    sys.path.insert(0, os.path.join(HERE, 'nocturnale')); import fit
    pre = collections.defaultdict(list); log = {}; num = collections.Counter(); byt = {}
    for x in N:
        main = re.split(r'<i>\s*T\. ?P|<sp>V/', x['gabc'])[0]; x['main'] = main; x['S'] = fit.S(re.sub(r'\([^)]*\)|<[^>]*>', '', main)); pre['iv' if x.get('inv') else x['op'], x['S'][:3]].append(x)
    for k, (kind, w, t, hs, n, f) in P.items():
        if k in M or k in add or kind not in ('an', 're', 'iv'): continue
        y = fit.S(t); best = sorted(((difflib.SequenceMatcher(None, x['S'], y, False).ratio(), x['id']) for x in pre[kind, y[:3]]), reverse=True)[:3]
        for r, i in best:
            if r < .9: break
            z = fit.fit(SRC[i]['main'], t)
            if not z: continue
            g = fit.write(z[0]); full = g + ' ' + SRC[i]['gabc'][len(SRC[i]['main']):]
            if (i, full) not in byt: num[i] += 1; byt[i, full] = '%s_%d' % (i, num[i])
            j = byt[i, full]; m = re.match(r'(\d)', str(SRC[i].get('mode') or '')); SRC[j] = dict(SRC[i], id=j, gabc=full); LY[j] = Y(lyrics(full))
            add[k] = [j, m.group(1) if m else '', 0, 1, '']; ex[k] = t; st[(kind, 'Matins' if hs == {'Matutinum'} else 'day', 'new')] += 1
            if z[1]: log[j] = {'ours': z[1], 'score': re.sub(r'\s+', ' ', re.sub(r'\([^)]*\)|<[^>]*>', '', SRC[i]['main'])).strip(), 'text': t}
            break
    if '--write' in sys.argv: json.dump(log, open(os.path.join(HERE, 'nocturnale/adapted.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
def verses(P, M, add, SRC, st):
    """a responsory is drawn with its verse: so the verse of the score must be that of the book. Entry[7] = the verse of the score
    (verse_of); a responsory printed also with another verse gets its own entry, key + '_' + the first 24 letters of the verse, if a score has it"""
    def sc(v):
        i, _, nm = v[0].partition('~'); f = os.path.join(R, 'data/chant/op', i + '.gabc')
        g = SRC[i]['gabc'] if i in SRC else mended(i, open(f, encoding='utf-8').read()) if os.path.exists(f) else ''
        return NAME.sub(nm, g) if nm else g
    ALL = None
    for k, (kind, w, t, hs, n, f) in P.items():
        if kind not in ('re', 'rb') or not (k in M or k in add): continue
        e = list(add.get(k) or M[k]); v = verse_of(sc(e)); e += [1, '', 0, 0][len(e) - 3:] if len(e) < 7 else []; e = e[:7] + [v] + (e[8:] if len(e) > 8 and e[7] == v else [])       # (field 8: the tone of the Gloria, gloria33.py)
        if e != M.get(k): add[k] = e
        for b in VR.get(k, {}):
            if same_verse(v, b): st[(kind, 'verse', 'had')] += 1; continue
            if ALL is None:
                ALL = collections.defaultdict(list)
                for i in set(SRC) | {q[:-5] for q in os.listdir(os.path.join(R, 'data/chant/op'))}:
                    g = sc([i]); z = verse_of(g)
                    if z.split('|')[0]: ALL[SPELL(Y(lyrics(g, True)))[:8]].append((i, SPELL(Y(lyrics('%%' + VSIGN.split(g.split('%%', 1)[-1])[0], True))), z))
            y = SPELL(Y(w)); c = [(abs(len(l) - len(y)), i, z) for i, l, z in ALL[y[:8]] if (l.startswith(y) and y.startswith(l[len(y):]) or y.startswith(l)) and same_verse(z, b)]
            st[(kind, 'verse', 'texts')] += 1
            if c: c = min(c); add[k + '_' + b[:24]] = [c[1], (SRC.get(c[1]) or {}).get('mode') or e[1], e[2], 1, '', 0, 0, c[2]]; st[(kind, 'verse', 'new')] += 1
def main(a):
    M = json.load(open(MAP, encoding='utf-8')); P = pieces(); write = '--write' in a
    byid = {}
    for v in M.values(): byid.setdefault(v[0], list(v) + [0, 1, ''][len(v) - 2:] if len(v) < 5 else v)       # (the entries of 1862 are short)
    LY = {}; NT = {}; EL = {}; NM = {}         # the letters of each score; without its ending of Paschaltide; before and after "N."
    def named(i, g):
        x = NAME.split(g.split('%%', 1)[-1])
        if len(x) == 2: NM[i] = (Y(lyrics('%%' + x[0])), Y(lyrics('%%' + x[1])), Y(noTP('%%' + x[1])))
    for i in byid:
        f = os.path.join(R, 'data/chant/op', i + '.gabc')
        if os.path.exists(f): g = mended(i, open(f, encoding='utf-8').read()); LY[i] = Y(lyrics(g)); NT[i] = Y(noTP(g)); EL[i] = Y(lyrics(g, True)); named(i, g)
    PRI = ['Gillet) ', 'Antiphonarium O.P. (Gillet)', 'Matutinum', 'Completorium', 'Hebdomad', 'Processionarium', 'Jandel', 'Nocturnale']; SRC = {}; rank = {i: 0 for i in LY}
    gf = os.path.join(R, 'tools/gregobase/gb_op.json')
    nf = os.path.join(HERE, 'nocturnale/nocturnale.json')     # the Nocturnale O.P. (Sandhofe 2004), read from its PDF by nocturnale/noct.py: after the older books
    for x in (json.load(open(gf, encoding='utf-8')) if os.path.exists(gf) else []) + ([x for x in json.load(open(nf, encoding='utf-8')) if not x.get('doubt')] if os.path.exists(nf) else []):
        i = str(x['id'])
        if i in LY: continue
        x['gabc'] = mended(i, x['gabc']); LY[i] = Y(lyrics(x['gabc'])); NT[i] = Y(noTP(x['gabc'])); EL[i] = Y(lyrics(x['gabc'], True)); named(i, x['gabc']); m = re.match(r'(\d)\s*([a-zA-Z*]*)', str(x.get('mode') or '')); byid[i] = [i, m.group(1) if m else str(x.get('mode') or ''), 0, 1, '']
        SRC[i] = x; rank[i] = next((n for n, q in enumerate(PRI) if q in x['book']), 9) + 1
    # a responsory is never drawn with an antiphon of the same words: the score must be a responsory (GregoBase's kind) or have a verse
    op = {str(x['id']): x['op'] for x in (json.load(open(gf, encoding='utf-8')) if os.path.exists(gf) else [])}
    # the responsories of the Antiphonary of 1862 were read with the book's own sign ("℟.") beside the staff: a tie made there stands, verse or no verse
    JR = {v[0].split('~')[0] for k, v in M.items() if k[:2] in ('re', 'rb') and v[0][0] == 'J'}; STAR = {k.split('*')[0] for k in M if '*' in k}
    resp = lambda i: i.split('~')[0] in JR or op.get(i.split('~')[0], SRC.get(i, {}).get('op')) in ('re', 'rb') or bool(verse_of(open(os.path.join(R, 'data/chant/op', i.split('~')[0] + '.gabc'), encoding='utf-8').read()) if os.path.exists(os.path.join(R, 'data/chant/op', i.split('~')[0] + '.gabc')) else '')
    for k in [k for k, v in M.items() if k[:2] in ('re', 'rb') and not k.startswith(('regn', 'rex')) and (k in P and P[k][0] in ('re', 'rb') or '_' in k) and not resp(v[0])]: print('not a responsory, untied:', k[:50], M.pop(k)[0])
    # an invitatory and an antiphon of the same words have each its own melody: the invitatories of the books end with the cue "Ps. Veníte"
    isinv = {i: bool(re.search(r'Ven[ií]te\.?$', re.sub(r'\([^)]*\)|<[^>]*>', '', g.split('%%')[-1]).strip())) for i, g in [(str(x['id']), x['gabc']) for x in (json.load(open(gf, encoding='utf-8')) if os.path.exists(gf) else [])]}
    isinv.update({i: True for i, x in SRC.items() if x.get('inv')})
    for k in [k for k, v in M.items() if k in P and P[k][0] == 'an' and isinv.get(v[0])]: M.pop(k)
    if '--ties' in a:
        gone = [k for k in M if re.split('[_*]', k)[0] not in P]; left = {k: x for k, x in P.items() if k not in M}; moved = 0
        for k in gone:
            c = difflib.get_close_matches(k, [q for q in left if q[:2] == k[:2]], 1, 0.9)
            if write and c and c[0][2:] and difflib.SequenceMatcher(None, k, c[0]).ratio() > 0.95 and c[0] not in M: M[c[0]] = M.pop(k); moved += 1
            else: print('%s [%s]%s' % (k[:70], (M.get(k) or [''])[0], '  -> now: ' + c[0][:70] if c else '  (text not in the Offices)'))
        if moved: json.dump(M, open(MAP, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print('%d ties, %d texts not in the Offices, %d ties moved' % (len(M), len(gone), moved)); return
    idx = collections.defaultdict(list)
    for i, k in LY.items(): idx[k[:6]].append(i); (idx[SPELL(k)[:6]].append(i) if SPELL(k)[:6] != k[:6] else 0)
    def whole_resp(i, y):
        """the score's responsory must end where the text's ends: "Tristis est * Anima mea" (a short responsory) is not "Tristis est anima mea usque ad mortem";
        and "Panem cæli * Dedit eis" is not "Panem cæli dedit eis * Allelúia, allelúia" (the book divides and sings them otherwise)"""
        f = os.path.join(R, 'data/chant/op', i.split('~')[0] + '.gabc'); g = SRC[i]['gabc'] if i in SRC else mended(i, open(f, encoding='utf-8').read())
        r = SPELL(Y(lyrics('%%' + VSIGN.split(re.split(r'<i>\s*T\.\s*P\.\s*</i>', g.split('%%', 1)[-1])[0])[0], True)))
        return len(r) - len(SPELL(y)) < 5
    tp = lambda k: re.sub(r'(alleluia)+$', '', k); add = {}; used = {}; st = collections.Counter(); ex = {}
    for k, (kind, w, t, hs, n, f) in P.items():
        q = 'Matins' if hs == {'Matutinum'} else 'day'; st[(kind, q, 'texts')] += 1
        if k in STAR: st[(kind, q, 'had')] += 1; continue           # two endings, each with its own tie ("key*first letters after the star")
        if k in M:
            st[(kind, q, 'had')] += 1
            if kind == 'hy' and len(M[k]) > 3 and not M[k][3] and len(M[k]) < 6 and M[k][0].split('~')[0] in LY: add[k] = M[k][:5] + [len(EL[M[k][0]])]
            continue
        y = Y(w); c = []
        if kind in ('re', 'rb'):        # the responsory begun again at the end of the line ("... miserére nobis. Jesu Christe.")
            z = next((z for z in range(len(y) // 2, 3, -1) if y.endswith(y[:z])), 0); y = y[:len(y) - z] if z else y
        if k in VARIANT and VARIANT[k][0] in byid:
            i, note = VARIANT[k]; b = byid[i]; st[(kind, q, 'new')] += 1; ex[k] = t
            w1 = 1 if kind != 'hy' or len(LY[i]) >= 0.8 * len(y) else 0
            add[k] = [i, b[1], 1 if y.endswith('alleluia') else 0, w1, b[4], 0 if w1 else len(EL[i])] + ([note] if note else []); continue
        for i in {q: 1 for z in (y[:6], SPELL(y)[:6]) for q in idx.get(z, [])}:
            g = LY[i]; sp = False
            if kind in ('an', 'iv') and bool(isinv.get(i)) != (kind == 'iv'): continue
            if kind == 'iv': g = re.sub('(ps)?venite$', '', g); ok = g == y or NT[i] == y or re.sub('(ps)?venite$', '', NT[i]) == y or tp(y) == tp(g)
            elif kind == 'an': ok = g == y or NT[i] == y or len(tp(y)) > 14 and tp(y) in (tp(g), tp(NT[i]))
            elif kind == 'hy': ok = len(g) > 40 and (y.startswith(g) or g.startswith(y) or g.startswith(y[:len(g) - 4]) )
            else: ok = len(y) > 12 and g.startswith(y) and whole_resp(i, y)
            if not ok:                  # the same words, spelled as the Antiphonary spells them
                ys, gs, ge, gt = SPELL(y), SPELL(g), SPELL(EL[i]), SPELL(NT[i])
                if kind == 'iv': gs, ge, gt = (re.sub('(ps)?venite$', '', q) for q in (gs, ge, gt)); ok = tp(ys) in (tp(gs), tp(gt), tp(ge))
                elif kind == 'an': ok = len(tp(ys)) > 14 and tp(ys) in (tp(gs), tp(gt), tp(ge))
                elif kind == 'hy': ok = len(gs) > 40 and any(ys.startswith(q) or q.startswith(ys) or q.startswith(ys[:len(q) - 4]) for q in (gs, ge))
                else: ok = len(ys) > 12 and (gs.startswith(ys) or ge.startswith(ys)) and whole_resp(i, y)
                sp = ok
            if ok and kind == 'an' and NT[i].endswith('alleluia') and not y.endswith('alleluia'): ok = False      # an Allelúia the text has not (a score of Eastertide)
            if ok and (i not in SRC or SRC[i]['op'] == kind or kind == 'iv' or {SRC[i]['op'], kind} == {'re', 'rb'}) and (kind not in ('re', 'rb') or resp(i)): c.append((y not in (g, NT[i]) and kind == 'an' or sp, rank[i], len(g), i))
        if not c and kind != 'hy':      # a score with "N.": the name of this text under it ("7239~Vincénti")
            for i, (p, z, zt) in NM.items():
                e = z if y.endswith(z) else zt
                if kind in ('an', 'iv') and bool(isinv.get(i)) == (kind == 'iv') and y.startswith(p) and y.endswith(e) and 2 < len(y) - len(p) - len(e) < 30 or kind not in ('an', 'iv') and y.startswith(p) and len(y) > len(p) + 8 and any(z.startswith(y[len(p) + n:]) for n in range(3, 25)):
                    nm = name(t, len(p), len(p) + (len(y) - len(p) - len(e) if kind in ('an', 'iv') else next(n for n in range(3, 25) if z.startswith(y[len(p) + n:]))))
                    if nm: b = byid[i]; add[k] = [i + '~' + nm, b[1], 1 if y.endswith('alleluia') else 0, 1, b[4]]; st[(kind, q, 'new')] += 1; ex[k] = t; used[i] = 1
                    break
        if not c: continue
        i = min(c)[3]; b = byid[i]; st[(kind, q, 'new')] += 1
        whole = 1 if kind != 'hy' or len(LY[i]) >= 0.8 * len(y) else 0
        add[k] = [i, b[1], 1 if y.endswith('alleluia') else 0, whole, b[4]] + ([] if whole else [len(EL[i])]); ex[k] = t
    adapted(P, M, add, SRC, st, ex, LY)
    verses(P, M, add, SRC, st)
    for s in sorted(set(x[:2] for x in st)): print('%-3s %-6s texts %5d  had %5d  new %5d' % (s + (st[s + ('texts',)], st[s + ('had',)], st[s + ('new',)])))
    if '-n' in a: print(len([1 for v in add.values() if '~' in v[0]]), [(v[0], ex[k][:40]) for k, v in add.items() if '~' in v[0]][:60])
    if '-v' in a:
        for k in list(ex)[:40]: print(add[k], ex[k][:80])
    if write:
        for i in sorted({v[0].split('~')[0] for v in add.values()} & set(SRC)):
            open(os.path.join(R, 'data/chant/op', i + '.gabc'), 'w', encoding='utf-8').write(SRC[i]['gabc'].split('%%')[-1].strip() + '\n')
        for i in TEXT:
            f = os.path.join(R, 'data/chant/op', i + '.gabc')
            if os.path.exists(f): a = open(f, encoding='utf-8').read(); b = mended(i, a); open(f, 'w', encoding='utf-8').write(b) if a != b else 0
        M.update(add); json.dump(M, open(MAP, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); print('written: %d entries' % len(M))
if __name__ == '__main__': main(sys.argv[1:])
