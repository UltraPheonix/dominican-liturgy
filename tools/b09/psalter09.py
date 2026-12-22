# The psalms of the 1909 Office from the book itself (Joseph: "Dominican books only"). They stood in the spelling and the stops of
# Divinum Officium; here every verse is given as the Breviarium of 1909 prints it: the laptop's reading of both volumes (the Psalter is
# printed in each), the letters checked beside the Psalter of 1924. Where the two volumes differ, the reading that agrees with
# 1924 is kept; a word that stands alone against the others is taken for a slip of the reader.
#   python3 tools/b09/psalter09.py READINGS [--write] [-v]        (READINGS: the folder with breviarium_1909_v1 and _v2)
#   python3 tools/b09/psalter09.py --words                        (only the last step: the words settled on the page images, fix/psalter_words09.json)
import difflib, glob, json, os, re, sys, unicodedata, collections
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PAGES = {1: (86, 235), 2: (80, 232)}
def na(w):
    w = w.lower().replace('æ', 'e').replace('ǽ', 'e').replace('œ', 'e').replace('j', 'i').replace('y', 'i')
    w = ''.join(c for c in unicodedata.normalize('NFD', w) if not unicodedata.combining(c)); return re.sub(r'[^a-z]', '', w)
VARI = lambda w: re.sub(r'iic', 'ic', re.sub(r'intellig', 'intelleg', re.sub(r'bracch', 'brach', re.sub(r'^exs', 'ex', re.sub(r'^quotid', 'cotid', re.sub(r'^unquam', 'umquam', w))))))
def key(w): return VARI(na(w))
def load(d, v, n):
    s = open('%s/breviarium_1909_v%d/p%04d.json' % (d, v, n), encoding='utf-8').read()
    try: return json.loads(s, strict=False)
    except ValueError: return [dict(category=m.group(1), text=m.group(2).replace('\\n', '\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"', s)]
def clean(t):
    t = re.sub(r'-\s*\n\s*(?=[a-zæœáéíóúý])', '', t); t = re.sub(r'\s*\n\s*', ' ', t)
    t = re.sub(r'\s+([:;,.?!])', r'\1', t); t = re.sub(r'\s*[&✠†]\s+(?=[a-zA-ZÀ-ÿ])', ' † ', t); t = re.sub(r'\s*\*\s*', ' * ', t)
    return re.sub(r'\s+', ' ', t).strip()
def psalms(d, v):
    """{psalm: [[verse text, page], …] for every place the volume prints the psalm, part after part}"""
    out = []; cur = None
    a, b = PAGES[v]
    for n in range(a, b + 1):
        try: B = load(d, v, n)
        except FileNotFoundError: continue
        for x in B:
            t = (x.get('text') or '').strip()
            if not t or x.get('category') in ('Page-header', 'Page-footer'): continue
            m = re.match(r'^#* ?\**Psalmus\s+(\d+)\W*(.*)$', t.split('\n')[0])
            if m: cur = (int(m.group(1)), []); out.append(cur); continue
            if cur is None: continue
            if re.match(r'^(?:#|Super |Ad |Aña|A DOMIN|PER |IN |℣|V\.|Cant|AB |TEMP|Hym|Ant)', t): cur = None if re.match(r'^(?:#* ?(?:Cant|Hym)|AD )', t) else cur; continue
            cur[1].append((clean(t), n))
    return out
def tokens(t): return [w for w in t.split(' ') if w]
def stream(d, v):
    """the whole Psalter of a volume as tokens: (word, page), '\u00b6' between the blocks"""
    T = []
    for n in range(PAGES[v][0], PAGES[v][1] + 1):
        try: B = load(d, v, n)
        except FileNotFoundError: continue
        for x in B:
            t = (x.get('text') or '').strip()
            if t and x.get('category') not in ('Page-header', 'Page-footer'): T += [(w, n) for w in tokens(clean(re.sub(r'[#*]{2,}', '', t)))] + [('\u00b6', n)]
    return T
def find(site, K, pos, G):
    """the place of a verse (its keys) in the stream K: [index for every word], or None"""
    votes = collections.Counter()
    for i in range(len(site) - 2):
        for q in G.get(tuple(site[i:i + 3]), ()): votes[(q - i) // 4] += 1
    best = None
    for c, _ in votes.most_common(4):
        a = max(0, c * 4 - 6); seg = K[a:a + len(site) + 18]
        sm = difflib.SequenceMatcher(None, site, seg, autojunk=False); mp = {}
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
                for z in range(i2 - i1): mp[i1 + z] = a + j1 + z
        if all(z in mp for z in range(len(site))):
            J = [mp[z] for z in range(len(site))]; ok = sum(K[q] == k for q, k in zip(J, site)) / len(site)
            if J == sorted(J) and J[-1] - J[0] <= len(J) + 1 and ok > .7 and (best is None or ok > best[0]): best = (ok, J)
    return best and [pos[q] for q in best[1]]
def form(letters, model):
    """the word with the book's letters and the accents of its model (the same word in 1924 or in the verse before)"""
    if key(letters) != key(model): return letters
    if na(letters) == na(model): return model
    for a, b in (('heredit', 'h\u00e6redit'), ('herédit', 'h\u00e6rédit')):
        if a in letters.lower() and b in model.lower(): return re.sub(b, a, model, flags=re.I)
        if b in letters.lower() and a in model.lower(): return re.sub(a, b, model, flags=re.I)
    return None
def words():
    """the words, stops and flexes settled on the page images of both volumes, each with its pages: fix/psalter_words09.json, [text, line from 0, reading, what the page
    prints, pages, (note)], as psalter_fix.py does for 1924; it changes nothing when the text is already right"""
    S = {}; n = same = 0; D = R + '/data/office1909/psalter/%s.json'
    for k, i, a, b, *_ in json.load(open(R + '/tools/b09/fix/psalter_words09.json', encoding='utf-8'))['psalter']:
        s = k[:2]; J = S.setdefault(s, None) or json.load(open(D % s, encoding='utf-8')); S[s] = J; L = J[k].split('\n'); v = L[i]
        if a in v and not (b in v and a in b): L[i] = v.replace(a, b, 1); J[k] = '\n'.join(L); n += 1
        elif b in v: same += 1
        else: raise SystemExit('%s line %d: %r not found in %r' % (k, i, a, v))
    if n:
        for s, J in S.items(): json.dump(J, open(D % s, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('psalter09: %d words set right from the page, %d right already' % (n, same))
def main():
    if '--words' in sys.argv: return words()
    d = sys.argv[1]; write = '--write' in sys.argv; verb = '-v' in sys.argv
    V = {}
    for v in (1, 2):
        T = stream(d, v); pos = [i for i, (w, _) in enumerate(T) if key(w)]; K = [key(T[i][0]) for i in pos]; G = collections.defaultdict(list)
        for i in range(len(K) - 2): G[tuple(K[i:i + 3])].append(i)
        V[v] = (T, K, pos, G)
    P24 = json.load(open(R + '/tools/office/b24/psalms24.json', encoding='utf-8')); F24 = collections.defaultdict(collections.Counter)
    for r in P24.values():
        for x in r.get('verses') or []:
            for i, w in enumerate(tokens(x)):
                c = w.strip('.,:;?!')
                if key(c): F24[key(c)][c if i and not tokens(x)[i - 1].endswith('*') else c] += 1
    V24 = {}
    for r in P24.values():
        for x in r.get('verses') or []: V24.setdefault(' '.join(key(w) for w in tokens(x) if key(w)), x)
    S = collections.Counter(); rep = []; PC = re.compile(r'[.,:;?!]+$')
    for f in sorted(glob.glob(R + '/data/office1909/psalter/*.json')):
        J = json.load(open(f, encoding='utf-8')); ch = False
        for k in [k for k in J if '.L' in k]:
            L = J[k].split('\n')
            for i, x in enumerate(L):
                m = re.match(r'^(<n>[^<]*</n> )', x)
                if not m or '*' not in x: continue
                old = re.sub(r'</?c>', '', re.sub(r'\([A-Za-z ,]+\) ?', '', x[m.end():])); S['verses'] += 1
                W = [w for w in tokens(old) if key(w)]; site = [key(w) for w in W]; got = []
                if len(site) < 3: S['too short'] += 1; L[i] = house(x); continue
                for v in (1, 2):
                    T, K, pos, G = V[v]; q = find(site, K, pos, G)
                    if q: got.append((v, q))
                def other():                                    # no reading of the verse: as the Breviary of 1924 prints the same words
                    y = V24.get(' '.join(site)); S['as in 1924' if y else 'left as it was'] += 1
                    if not y: rep.append(('LEFT', k, x[:110]))
                    L[i] = m.group(1) + house(y or old)
                if not got: other(); ch = True; continue
                S['in both' if len(got) == 2 else 'in one'] += 1
                # the stops: those of the volume that has one star and prints the verse as one
                def stops(v, q):
                    T = V[v][0]; seg = T[q[0]:q[-1] + 1]; sg = []
                    for n in range(len(q)):
                        w = T[q[n]][0]; p = PC.search(w); z = p.group(0)[0] if p else ''
                        nx = [T[y][0] for y in range(q[n] + 1, q[n + 1])] if n + 1 < len(q) else []
                        sg.append((z, '*' if '*' in nx else '\u2020' if '\u2020' in nx else ''))
                    return sg, sum(b == '*' for _, b in sg), any(w == '\u00b6' for w, _ in seg)
                O = [stops(v, q) for v, q in got]; O.sort(key=lambda o: (o[1] != 1, o[2], ('\u2020' in old) != any(b == '\u2020' for _, b in o[0]), sum(a == ':' for a, _ in o[0]))); sg = O[0][0]
                if O[0][1] != 1:
                    other(); ch = True; continue
                if len(O) == 2 and O[0][0] != O[1][0]: S['stops differ between the volumes'] += 1; rep.append(('STOPS', k, ' '.join(w.strip('.,:;?!') + a + (' ' + b if b else '') for w, (a, b) in zip(W, O[0][0]))[:130], ' '.join(w.strip('.,:;?!') + a + (' ' + b if b else '') for w, (a, b) in zip(W, O[1][0]))[:130]))
                out = []
                for n, w0 in enumerate(W):
                    c0 = w0.strip('.,:;?!'); rd = [V[v][0][q[n]][0].strip('.,:;?!') for v, q in got]
                    good = [r for r in rd if key(r) == site[n]]
                    c = c0
                    if not good: S['word misread: kept'] += 1; rep.append(('WORD', k, c0, rd))
                    else:
                        nz = collections.Counter(na(r) for r in good); let = nz.most_common(1)[0][0]
                        if len(nz) > 1: rep.append(('SPELL', k, c0, rd)); S['spelling differs between the volumes'] += 1
                        if let != na(c0):                        # another spelling than the one that stood there: the book's, with its accents from 1924
                            y = [z for z in F24[site[n]] if na(z) == let]
                            c = y[0] if y else next(r for r in good if na(r) == let); S['spelling of the book'] += 1
                            if not y: rep.append(('OWN', k, c0, rd))
                        else:                                     # \u01fd and \u01ff are not printed
                            c = c0.replace('\u01fd', '\u00e6').replace('\u01ff', '\u0153').replace('\u00fd', 'y') if True else c0
                        big = any(r[:1].isupper() for r in good) if n else True
                        c = cap(c) if big and (n == 0 or sum(r[:1].isupper() and not r.isupper() for r in good) == len(good)) else c if c0[:1].islower() else (c[:1].lower() + c[1:] if all(r[:1].islower() for r in good) and n else c)
                    z, st = sg[n]; out.append(c + z + (' ' + st if st else ''))
                t = house(' '.join(out)); new = m.group(1) + ('<c>%s</c>%s' % (t[0], t[1:]) if '<c>' in x else t)
                if new != x: S['changed'] += 1; ch = True; rep.append(('NEW', x[:150], t[:150])); L[i] = new
            J[k] = '\n'.join(L)
        for k in [k for k in J if '.E' in k]:                   # "(bow head)", "(Aleph)": not in the book
            t = re.sub(r'(?m)\((?:bow head|fit reverentia|[A-Z][a-zé]+)\) ?', '', J[k])
            if t != J[k]: S['English parts cleaned'] += 1; ch = True; J[k] = t
        if write and ch: json.dump(J, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(dict(S))
    if write: words()
    if verb:
        C = collections.Counter(r[0] for r in rep); print(C)
        for kd in C:
            for r in [r for r in rep if r[0] == kd][::max(1, C[kd] // int(os.environ.get('N', 12)))][:int(os.environ.get('N', 12))]: print('  ', *r)
def house(t):
    """the book prints no accent on a capital, and none on æ, œ and y"""
    t = t.replace('\u01fd', '\u00e6').replace('\u01fc', '\u00c6').replace('\u00fd', 'y').replace('\u00dd', 'Y')
    return re.sub(r'(?<![A-Za-z\u00c0-\u00ff])[\u00c1\u00c9\u00cd\u00d3\u00da](?=[a-z\u00e0-\u00ff\u0153]|\\b)', lambda m: {'\u00c1': 'A', '\u00c9': 'E', '\u00cd': 'I', '\u00d3': 'O', '\u00da': 'U'}[m.group(0)], t)
def cap(s): return s[:1].upper() + s[1:]
if __name__ == '__main__': main()
