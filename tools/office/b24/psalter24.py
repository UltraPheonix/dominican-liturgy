#!/usr/bin/env python3
"""The Psalms and Canticles of the Breviarium S.O.P. 1924, for the assembler: every Psalm (or division "Psalmus 26, ij") as
printed in its Psalter (pdf 77-287), verse by verse, each with the pdf pages it is printed on.

Read from the raw page readings (stream24: the reader's blocks in reading order, the worse second scans pdf 89-90 left out),
not from the labels, whose part labels are often wrong (16 Dec 2026). A Psalm begins at its printed heading ("Psalmus 46",
"Psalmus 26, ij", "Canticum Ezechiæ") and runs over the blocks that carry a verse (the mediant asterisk) until an antiphon, a
rubric or the next heading; a verse broken over two blocks is joined. Psalm 94, the Invitatory psalm, has no asterisks: it is
read from its heading on pdf 134 (p. 56) to "Denique repetitur integrum Invitatorium", with its printed rubrics.

Which psalm and which verses a part holds is found by its verses, not by its heading (headings are sometimes misread:
"Psalmus o" is Psalm 10): the Divinum Officium Vulgate (data/office/psalter shards) is a WITNESS only, used to name the psalm
and the verse numbers and to list every difference for the eye check (xcheck_psalter.json). A drop capital the reader set
apart ("E xsultáte") is joined to its word when the joined word is the witness's word.

English (Joseph's rule): a verse keeps the site's existing English only where its Latin is the same as the 1924 Latin after
normalising accents, æ/ae, j/i, punctuation and case; otherwise "English in preparation".

python3 tools/office/b24/psalter24.py [-v]  ->  tools/office/b24/psalms24.json, tools/office/b24/xcheck_psalter.json
"""
import json, os, re, glob, sys, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
import src24, stream24 as S

ROM = {'j': 1, 'i': 1, 'ij': 2, 'ii': 2, 'iij': 3, 'iii': 3, 'iv': 4, 'v': 5, 'vj': 6, 'vi': 6, 'vij': 7, 'vii': 7, 'viij': 8,
       'viii': 8, 'ix': 9, 'x': 10, 'xj': 11, 'xi': 11, 'xij': 12}
PSALTER = (77, 287)
EN_PREP = 'English in preparation'

def norm(s):
    """for finding the witness verse: letters only, u for v"""
    s = re.sub(r'<n>[^<]*</n>', ' ', s); s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', src24.plain(s).replace('v', 'u'))).strip()

def same(a, b):
    """Joseph's test for keeping English: the same Latin after normalising accents, æ/ae, j/i, punctuation and case"""
    f = lambda s: re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', src24.plain(re.sub(r'<[^>]+>', ' ', s)))).strip()
    return f(a) == f(b)

def norm_en(s):
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', src24.plain(s))).strip()

# ------------------------------------------------------------------ the witness (Divinum Officium Vulgate) and its English
def do_index():
    """the witness's entries (one per psalm or division as Divinum Officium keeps them): [[(P, v, letter, text)]], and its
    English by normalised Latin line. Canticles are numbered by their chapter (Luc. 1:68 as "1:68"), so they are kept apart
    from the psalm of that number by entry (main())."""
    E = []; EN = {}
    for f in sorted(glob.glob(os.path.join(REPO, 'data/office/psalter/[0-4][0-9].json'))):
        g = {}
        for k, t in json.load(open(f, encoding='utf-8')).items():
            nums = tuple(re.findall(r'^<n>([\d:a-z]+)</n>', t, re.M))
            lat = len(re.findall(r'\b(the|and|of|thy|thee|shall|unto|is|he|his|my)\b', t)) < 3     # English, not Latin
            g.setdefault(nums, [[], []])[0 if lat else 1].append(t)
        for nums, (la, en) in g.items():
            for t in la:
                e = []
                for l in t.split('\n'):
                    m = re.match(r'^<n>(\d+):(\d+)([a-z]?)</n> (.*)$', l)
                    if m: e.append((int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)))
                if e: E.append(e)
            if len(en) == 1:
                for t in la:
                    ll, el = t.split('\n'), en[0].split('\n')
                    if len(ll) != len(el): continue
                    for a, b in zip(ll, el):
                        a = re.sub(r'^<n>[^<]*</n> ', '', a); b = re.sub(r'^<n>[^<]*</n> ', '', b)
                        EN.setdefault(norm_en(a), b)
    return E, EN

def lines_of(entries):
    """the lines of these entries in psalm and verse order, each once (a verse the witness halves, two lines "50:3", stays two)"""
    V = [(x[0], x[1], x[2], o, x[3]) for e in entries for o, x in enumerate(e)]
    seen = set(); out = []
    for x in sorted(V, key=lambda x: (x[0], x[1], x[2], x[3])):
        if (x[0], x[1], norm(x[4])) in seen: continue      # by verse too: a refrain (Ps 106: Confiteántur Dómino) stays at each verse
        seen.add((x[0], x[1], norm(x[4]))); out.append((x[0], x[1], x[4]))
    return out

def wseq(DO, P, v0):
    """the witness's lines of Psalm P from verse v0 on, in order"""
    return [x for x in DO if x[0] == P and x[1] >= v0]

def heading(t, cat='Text'):
    if cat == 'Section-header' and len(t) < 24 and re.search(r'alm', t) and not re.search(r'\d', t): return ('ps', None, None)   # "alm", "Psalmus" with its number unread
    t = re.sub(r'^P (?=almus)', 'P', t)
    t = re.sub(r'^(P\w{0,3}lm[nu]s)\b', 'Psalmus', t)      # "Palmus I" (p. 4), "Pralmus 56" (p. 128)      # "Palmus I" (p. 4)
    m = re.match(r'^Psalmus\s+([0-9IlOo]+(?: [0-9IlOo])?)\s*(?:[,.]?\s*([ijvxJ]+|\d)\b\.?)?\s*(.*)$', t)
    if m:
        n = m.group(1).replace(' ', '').replace('O', '0').replace('o', '0').replace('l', '1').replace('I', '1')
        part = m.group(2)
        pn = ROM.get(part.lower()) if part and not part.isdigit() else (int(part) if part else None)
        return ('ps', int(n) if n.isdigit() else None, pn)
    if re.match(r'^Canticum\b', t) and len(t) < 80: return ('cant', t, None)
    return None

STOP = re.compile(r'^(Ant\.|R\. |R |V\. |V |¶|Glória Patri|Sicut erat|In Adventu|In Quadrag|In Dominic|In [Ff]eri|In Festis|In Officio|In I+ Nocturno|Ad (Matutinum|Laudes|Primam|Tertiam|Sextam|Nonam|Vesperas|Completorium|Benedictus|Magnificat|Nunc)|Per Annum|Extra Tempus|Tempore |Psalm|Canticum|Repetitur|Omnia |Reliqua |Deinde |Hymnus|Capitulum|Orémus|Oratio\b|Dóminus vobíscum|Quo dicto|Post |Hic |Sequens|Si |Antiphona)')
HARD = re.compile(r'^([^*]{0,30}\bAnt\b|["“]|Ant\.|R\. |R |V\. |V |¶|Glória Patri|Sicut erat|(Per Annum|In Adventu|Extra Tempus Paschale|Tempore Pa\w+|In Quadragesima)\W*(Ant|V)\b|Invitatorium|Hymnus|Capitulum|Psalm|Canticum|Ps\. )')
REF = re.compile(r'^(I{1,3} )?[A-Z][a-z]*\.? ?\d+[,.] ?-?\d')

def parse():
    parts = []; cur = None
    BL = S.blocks(*PSALTER)
    for bi, b in enumerate(BL):
        t = b['t']
        h = heading(t, b['cat'])
        if h:
            cur = {'kind': h[0], 'num': h[1], 'part': h[2], 'head': t, 'v': [], 'pg': [], 'ref': None, 'at': b['pg']}
            parts.append(cur); continue
        if cur is None: continue
        if cur['num'] == 94 and cur['kind'] == 'ps' and b['pg'] == 134:          # the Invitatory psalm (p. 56)
            cur.setdefault('lines', []).append(('r' if re.match(r'^(Repetitur|Denique)', t) else 'v', t)); cur['pg'].append(b['pg'])
            cur['v'] = ['x']
            if t.startswith('Denique'): cur = None
            continue
        if REF.match(t) and not cur['v'] and len(t) < 40: cur['ref'] = t; continue
        if not cur['v'] and '*' in t and re.match(r'^[A-Z] [a-zá-úæœ]', t):      # a drop capital set apart: "V erúmtamen" (p. 149)
            t = t[0] + t[2:]; cur.setdefault('dc', []).append(t.split()[0])
        if cur['v'] and cur['v'][-1].endswith('\x00') and t[:1].islower() and not STOP.match(t):    # the rest of a verse
            cur['v'][-1] = src24.L24.join_texts([cur['v'][-1][:-2], t]); cur['pg'].append(b['pg']); continue
        open_v = bool(cur['v']) and not cur['v'][-1].endswith('\x00') and ('*' not in cur['v'][-1] or cur['v'][-1].endswith('-'))
        # a verse broken over a column or page: its first part has no asterisk yet, the next block goes on in small letters
        nxt = BL[bi + 1]['t'] if bi + 1 < len(BL) else ''
        starts = cur['v'] and not open_v and '*' not in t and not STOP.match(t) and '*' in nxt and nxt[:1].islower() and not HARD.match(nxt)
        if starts: cur['v'].append(t); cur['pg'].append(b['pg']); continue
        if HARD.match(t) or ('*' not in t and STOP.match(t)) or b['cat'] != 'Text':
            if cur['v']: cur = None
            continue
        elif '*' not in t and not open_v and t[:1].islower() and cur['v']:
            # the rest of a verse that ran over a column or page after its asterisk
            cur['v'][-1] = src24.L24.join_texts([cur['v'][-1].rstrip('\x00').rstrip(), t]); cur['pg'].append(b['pg']); continue
        elif '*' not in t and not open_v:
            # no asterisk read: a verse all the same (its asterisk misread); kept, and the witness decides at the end
            cur['v'].append(t + ' \x00'); cur['pg'].append(b['pg']); continue
        if False:
            if cur['v']: cur = None
            continue
        if open_v: cur['v'][-1] = src24.L24.join_texts([cur['v'][-1], t])
        else: cur['v'].append(t)
        cur['pg'].append(b['pg'])
    for p in parts:
        if p.get('lines'):      # Ps 94: a verse that runs over a column comes as two blocks: one verse
            L = []
            for k, l in p['lines']:
                if L and k == 'v' and L[-1][0] == 'v': L[-1] = ('v', src24.L24.join_texts([L[-1][1] + ('-' if l[:1].islower() else ''), l]))
                else: L.append((k, l))
            p['lines'] = L; p['v'] = [l for k, l in L if k == 'v']
    return [p for p in parts if p['v']]

def main():
    E, EN = do_index()
    parts = parse()
    # the canticles first: the witness entry that holds each canticle's first verse is a canticle, not a psalm
    cant = set()
    for p in parts:
        if p['kind'] != 'cant': continue
        a = norm(p['v'][0])
        sc = max(((difflib.SequenceMatcher(None, a, norm(e[0][3])).ratio(), i) for i, e in enumerate(E)), default=(0, None))
        if sc[0] >= 0.7: cant.add(sc[1])
    PSW = lines_of([e for i, e in enumerate(E) if i not in cant])
    CAW = lines_of([e for i, e in enumerate(E) if i in cant])
    byinc = {}
    X = []; out = {}
    for p in parts:
        p['probs'] = ['drop capital joined: %s' % w for w in p.get('dc', [])]
        V = []
        W = []
        for v in p['v']:        # two verses read as one block (two asterisks): parted where a sentence ends before the second
            while v.count('*') >= 2 and not p.get('lines'):
                i2 = v.index('*', v.index('*') + 1)
                m = list(re.finditer(r'[.!?:;] (?=[A-ZÆŒÁÉÍÓÚ])', v[:i2]))
                m = [x for x in m if x.start() > v.index('*')]
                if not m: break
                W.append(v[:m[-1].start() + 1]); v = v[m[-1].end():]
                p['probs'].append('two verses read as one, parted: %s' % W[-1][:30])
            W.append(v)
        for v in W:
            if v.endswith('\x00'):
                v = v[:-2]
                if '*' not in v and v.count(' ¶ ') == 1: v = v.replace(' ¶ ', ' * '); p['probs'].append('asterisk read as ¶: %s' % v[:30])
                elif '*' not in v: v += '\x00'
            V.append(v)
        p['v'] = V
    for p in parts:
        DO = CAW if p['kind'] == 'cant' else PSW
        byinc = {}
        for i, (P, v, t) in enumerate(DO):
            byinc.setdefault(' '.join(norm(t).split()[:4]), []).append(i)
        probs = p['probs']
        # a drop capital set apart by the reader: "E xsultáte" -> "Exsultáte" where the witness has that word
        m = re.match(r'^([A-Z]) ([a-zá-úæœ]\w*)(.*)$', p['v'][0])
        if m:
            w = m.group(1) + m.group(2)
            if any(norm(t).split()[:1] == [norm(w)] for (P, v, t) in DO):
                p['v'][0] = w + m.group(3); probs.append('drop capital joined: %s' % w)
        w0 = ' '.join(norm(p['v'][0]).split()[:4])
        hits = byinc.get(w0, [])
        if not hits:
            a = norm(p['v'][0])[:60]
            sc = max(((difflib.SequenceMatcher(None, a, norm(t)[:60]).ratio(), i) for i, (P, v, t) in enumerate(DO)), default=None)
            if sc and sc[0] >= 0.75: hits = [sc[1]]
        P = v0 = None
        if hits:
            cand = [i for i in hits if p['kind'] == 'ps' and DO[i][0] == p['num']] or hits
            def score(i):      # several psalms begin alike: the one whose following verses agree best
                PP, vv = DO[i][0], DO[i][1]
                wit = wseq(DO, PP, vv)[:len(p['v'])]
                return difflib.SequenceMatcher(None, norm(' '.join(p['v'])).split(), norm(' '.join(x[2] for x in wit)).split(), autojunk=False).ratio()
            best = max(cand, key=score)
            P, v0 = DO[best][0], DO[best][1]
            if p['kind'] == 'ps' and p['num'] != P: probs.append('heading reads %r, the verses are of Psalm %d (witness)' % (p['head'], P))
        else:
            probs.append('first verse not found in the Vulgate witness')
        nums = []; en = []
        if P is not None:
            wit = wseq(DO, P, v0)
            R = lambda a, b: difflib.SequenceMatcher(None, norm(a).split(), norm(b).split(), autojunk=False).ratio()
            V = [p['v'][0]]; j = 0
            for v in p['v'][1:]:
                if v.endswith('\x00') and j < len(wit):
                    jj = max(range(j, min(j + 2, len(wit))), key=lambda q: R(V[-1], wit[q][2]))
                    if R(V[-1].rstrip('\x00 ') + ' ' + v[:-1], wit[jj][2]) > R(V[-1], wit[jj][2]) + 0.1 and R(v, wit[min(jj + 1, len(wit) - 1)][2]) < 0.5:
                        V[-1] = V[-1].rstrip('\x00 ') + ' ' + v[:-1].rstrip() + '\x00'; probs.append('verse broken over a column joined: %s' % v[:25]); continue
                jj = max(range(j, min(j + 3, len(wit))), key=lambda q: R(v, wit[q][2])) if j < len(wit) else j
                V.append(v); j = jj
            p['v'] = V
            j = 0
            for k, v in enumerate(p['v']):
                best = None
                for jj in range(j, min(j + 3, len(wit))):
                    r = difflib.SequenceMatcher(None, norm(v).split(), norm(wit[jj][2]).split(), autojunk=False).ratio()
                    if best is None or r > best[0]: best = (r, jj)
                if best is None or best[0] < 0.5:
                    probs.append('verse %d not found in the witness: %s' % (k + 1, v[:50])); nums.append(None); en.append(EN_PREP); continue
                r, jj = best
                if jj != j: probs.append('witness verse(s) %s not printed here' % ', '.join('%d:%d' % (P, wit[q][1]) for q in range(j, jj)))
                nums.append(wit[jj][1]); j = jj + 1
                aw, bw = norm(v).split(), norm(wit[jj][2]).split()
                if aw != bw:
                    sm = difflib.SequenceMatcher(None, aw, bw, autojunk=False)
                    for op, i1, i2, j1, j2 in sm.get_opcodes():
                        if op == 'equal': continue
                        X.append({'date': '', 'hour': 'Psalterium', 'slot': '%s, Ps %d:%d' % (p['head'][:40], P, wit[jj][1]),
                                  '1924': ' '.join(aw[max(0, i1 - 3):i2 + 3]), 'current': ' '.join(bw[max(0, j1 - 3):j2 + 3]),
                                  'diff': [' '.join(aw[i1:i2]), ' '.join(bw[j1:j2])], 'page': S.cite(p['pg'])})
                e = EN.get(norm_en(wit[jj][2])) if same(v, wit[jj][2]) else None
                en.append(e or EN_PREP)
 
        else:
            en = [EN_PREP] * len(p['v'])
        while p['v'] and p['v'][-1].endswith('\x00') and nums and nums[-1] is None:
            probs.append('left out after the psalm (no asterisk, not in the witness): %s' % p['v'][-1][:40])
            p['v'].pop(); nums.pop(); en.pop()
        for k, v in enumerate(p['v']):
            if v.endswith('\x00'): p['v'][k] = v[:-1]; probs.append('no asterisk read in: %s' % v[:30])
        key = '%d:%d' % (P, v0) if (p['kind'] == 'ps' and P is not None) else 'C:' + re.sub(r'\W+', '_', src24.plain(p['head']))[:40]
        rec = {'head': p['head'], 'psalm': P, 'from': v0, 'to': max([n for n in nums if n] or [0]) or None, 'nums': nums,
               'verses': p['v'], 'en': en, 'ref': p['ref'], 'pages': sorted(set(p['pg'])), 'cite': S.cite(p['pg']), 'problems': probs}
        if p.get('lines'): rec['lines'] = p['lines']
        n = 0; k2 = key
        while k2 in out: n += 1; k2 = '%s#%d' % (key, n)
        out[k2] = rec
    have = {}
    for r in out.values():
        if r['psalm'] and not r['head'].startswith('Canticum'):
            for n in r['nums']:
                if n: have.setdefault(r['psalm'], set()).add(n)
    gaps = {}
    for P in range(1, 151):
        w = sorted({x[1] for x in PSW if x[0] == P})
        miss = [v for v in w if v not in have.get(P, set())]
        if miss: gaps[P] = miss
    # Psalm 148 has two verses numbered 14, and the second fell out until 26 Dec 2026 (pdf 91, 94: "Hymnus ómnibus sanctis ejus")
    for r in out.values():
        if r['psalm'] == 148 and r['to'] == 14 and not r['verses'][-1].startswith('Hymnus'):
            r['verses'].append('Hymnus ómnibus sanctis ejus: * fíliis Israël, pópulo appropinquánti sibi.'); r['en'].append('A hymn to all his saints: * to the children of Israel, a people approaching him.'); r['nums'].append(14)
    json.dump(out, open(os.path.join(HERE, 'psalms24.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(X, open(os.path.join(HERE, 'xcheck_psalter.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    nprob = sum(1 for r in out.values() if r['problems'])
    print('%d psalm parts / canticles read; %d with a remark; %d verse differences with the witness' % (len(out), nprob, len(X)))
    print('psalms with verses printed nowhere:', {P: (m if len(m) < 6 else '%d verses' % len(m)) for P, m in gaps.items()})
    if '-v' in sys.argv:
        for k, r in out.items():
            if r['problems']: print('  %-10s %-24s %s  %s' % (k, r['head'][:24], r['cite'][18:40], '; '.join(r['problems'])[:200]))

# ------------------------------------------------------------------ the site's psalm shards (office.js: "§SS.key" lines, SS two digits)
import hashlib
def shard_of(r):
    """50-65 by tens of the psalm (as the Divinum Officium shards 00-15), 66 the canticles"""
    return 66 if (r['head'].startswith('Canticum') or r['psalm'] is None) else 50 + r['psalm'] // 10

def quia_visitavit(P):
    """the canticle of Zachary as it begins on 24 June: "Ultima verba hujus Antiphonæ, scilicet Benedíctus Dóminus Deus Israël, hodie omittuntur in
    Cantico Zachariæ, quod, præmissa dicta Antiphona, sic debet incipere: Quia visitávit et fecit redemptiónem plebis suæ" (p. 1354, pdf 1430, seen
    on the page image 22 Dec 2026)"""
    k, r = next((k, r) for k, r in P.items() if r['head'].startswith('Canticum Zachari'))
    v, e = r['verses'][0], r['en'][0]
    if not v.startswith('Benedíctus Dóminus Deus Israël, * quia ') or '* because ' not in e: raise SystemExit('24 June: ' + v)
    n = dict(r, verses=['Q' + v.split('* q', 1)[1]] + r['verses'][1:], en=['B' + e.split('* b', 1)[1]] + r['en'][1:], pages=[1430])
    h = hashlib.blake2b('\n'.join(n['verses']).encode('utf-8'), digest_size=8).hexdigest()[:9]
    n['la'], n['en_id'] = '66.%s0' % h, '66.%se' % h; P['C:canticum_zachariae_24_junii'] = n
    return {n['la']: '\n'.join(n['verses']), n['en_id']: '\n'.join(n['en'])}

def add_quia():
    """--quia: that one part added to psalms24.json and to the shard 66 of the site, every other id left as it is"""
    f, g = os.path.join(HERE, 'psalms24.json'), os.path.join(REPO, 'data', 'office', 'psalter', '66.json')
    P = json.load(open(f, encoding='utf-8')); m = json.load(open(g, encoding='utf-8')); m.update(quia_visitavit(P))
    json.dump(m, open(g, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); json.dump(P, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

def write_shards():
    """data/office/psalter/50.json ... 66.json: each 1924 part, Latin and English, verse by verse "<n>P:v</n> text"
    (Ps 94 with its printed rubrics as <n> lines); the ids go back into psalms24.json (la, en)"""
    P = json.load(open(os.path.join(HERE, 'psalms24.json'), encoding='utf-8'))
    out = {}
    for k, r in P.items():
        sh = shard_of(r)
        if r.get('lines'):
            la = [('<n>%s</n>' % l) if kind == 'r' else l for kind, l in r['lines']]
            en = [('<n>%s</n>' % l) if kind == 'r' else EN_PREP for kind, l in r['lines']]
        else:
            lab = lambda n: ('<n>%d:%d</n> ' % (r['psalm'], n)) if (n and r['psalm'] and not r['head'].startswith('Canticum')) else ''
            la = [lab(n) + v for n, v in zip(r['nums'], r['verses'])]
            en = [lab(n) + e for n, e in zip(r['nums'], r['en'])]
        h = hashlib.blake2b(('b24|' + k + '|' + '\n'.join(la)).encode('utf-8'), digest_size=8).hexdigest()[:10]
        r['la'] = '%02d.%s' % (sh, h); r['en_id'] = '%02d.%se' % (sh, h if h[9] == 'e' else h[:9])      # (never the Latin's own id)
        out.setdefault('%02d' % sh, {})[r['la']] = '\n'.join(la)
        out['%02d' % sh][r['en_id']] = '\n'.join(en)
    d = os.path.join(REPO, 'data', 'office', 'psalter')
    for sh, m in out.items():
        json.dump(m, open(os.path.join(d, sh + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    idx = json.load(open(os.path.join(d, 'index.json')))
    idx = sorted(set(idx) | set(out))
    json.dump(idx, open(os.path.join(d, 'index.json'), 'w'))
    json.dump(P, open(os.path.join(HERE, 'psalms24.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('shards', sorted(out), sum(len(m) for m in out.values()) // 2, 'parts')

if __name__ == '__main__':
    if '--quia' in sys.argv: add_quia(); sys.exit()
    main()
    if '--shards' in sys.argv: write_shards()
