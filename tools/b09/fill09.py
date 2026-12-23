#!/usr/bin/env python3
"""The gaps of the 1909 Office ("in præparatione") filled in the day files, after build.py (Joseph, 17 Dec 2026: "can we quickly finish
the 1909"). Sources: the 1909 Breviary itself, read by the laptop's reader (tools/b09/read09/), and what the day already has.
    python3 tools/b09/fill09.py            fill data/office1909 and print what was filled, by kind
Each filler gives the page it rests on; a text that its source does not settle stays "in præparatione"."""
import datetime, json, re, os, glob, hashlib, collections, sys, unicodedata, difflib
import acc09
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..'); D9 = os.environ.get('D9') or os.path.join(R, 'data', 'office1909')
PRET = json.load(open(os.path.join(HERE, 'read09', 'pretiosa1909.json'), encoding='utf-8'))
pl = lambda s: re.sub(r'<[^>]*>|⟦[^⟧]*⟧', '', s)
def K(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z ]', '', s.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i'))
hid = lambda s: hashlib.blake2b(s.encode('utf-8'), digest_size=8).hexdigest()[:10]
EV = re.compile(r'(?i)(?:L[eé]ctio sancti Evang[eé]lii )?sec[uú]ndum (Matth[æǽ]um|Marcum|Lucam|Jo[aá]nnem)[.,]?(?:</r>)?\s*(?:<r>)?\s*Cap\. ?(\d+)\.?(?:</r>)?\s*\n(.*?)\s*Et r[eé]liqua', re.S)
NAME = {'matthaeum': 'Matthæum', 'marcum': 'Marcum', 'lucam': 'Lucam', 'ioannem': 'Joánnem'}
def titles(day): return [t.split(' ~ ')[0] for t in day.get('t') or []]
def same(a, b):
    a, b = (re.sub(r'\b(s|ss|b|bb|ord|praed|op|conf\w*|virg\w*|mart\w*|ep|episc?\w*|et|eccl|doct|papae|pp|abb\w*|vid\w*|totum|dup\w*|simplex|oratio|soc\w*)\b', ' ', K(x)).split() for x in (a, b))
    return bool(a and b) and sum(1 for w in a if difflib.get_close_matches(w, b, 1, 0.8)) >= max(1, len(a) * 0.6)
GOS = json.load(open(os.path.join(HERE, 'read09', 'gospels1909.json'), encoding='utf-8'))          # the Gospels as the 1909 book heads them: their first words -> [[Evangelist, chapter, vol., scan]]
def heading(t):
    """the Evangelist and chapter of a Gospel begun "In illo témpore: ...", by the book's own heading over the same words"""
    y = K(t); i = y.find('n illo tempore')
    if i < 0: return None
    k = re.sub(r'[^a-z]', '', y[i + 14:].split('et reliqua')[0])
    if len(k) < 20: return None
    c = collections.Counter(); w = {}
    for q, L in GOS.items():
        n = min(len(q), len(k), 90)
        if n >= 20 and q[:n] == k[:n] and (n >= 45 or len(k) < 45 or len(q) < 45):
            for e, cap, v, p in L: c[(e, cap)] += 1; w.setdefault((e, cap), (v, p))
    if not c: return None
    b = c.most_common(2)
    if len(b) > 1 and b[0][1] == b[1][1]: return None
    return b[0][0] + w[b[0][0]]
def pretiosa(date, day, G):
    """the Gospel at the Pretiosa: "semper legatur de Evangelio festi, nisi aliquando occurrat legi Hom. alterius Evangelii quam festi,
    de quo agitur: tunc enim in Pretiósa legetur illud Evangelium quod lectum est in Matutinis" (vol. 1, p. 300, pdf 386); the feasts
    whose Matins has no Homily print it under AD PRETIOSA"""
    m = EV.search('\n'.join(G(r[0]) for r in day['h'].get('Matutinum', [])))
    if m: return NAME[K(m.group(1)).strip()], m.group(2), m.group(3).strip(), 'the Gospel of the day\'s Matins, as vol. 1, p. 300 directs'
    for r in day['h'].get('Matutinum', []):          # the heading lost in the lesson: found again by the words of the Gospel
        t = G(r[0]); m = re.search(r'<c>I</c>n illo témpore: (.*?)\s*Et r[eé]liqua', t, re.S)
        if m:
            q = heading(m.group(0))
            if q: return q[0], q[1], '<c>I</c>n illo témpore: ' + m.group(1).strip(), 'the Gospel of the day\'s Matins, as vol. 1, p. 300 directs'
            break
    md = [int(date[5:7]), int(date[8:10])]
    for x in PRET:
        if x['g'] and titles(day) and same(titles(day)[0], x['title']) and (x['date'] == md or True):
            t = x['g'][2]; t = re.sub(r'\s*Tu autem D[oó]mine\.$', '', t); n = K(x['g'][0]).split()[-1]
            if n not in NAME or not x['g'][1].isdigit(): continue
            t = re.sub(r'^([A-ZÆŒ])([A-ZÆŒ]+)', lambda q: '<c>%s</c>%s' % (q.group(1), q.group(2).lower()), t); t = re.sub(r' (?=[:;?!])', '', t)
            return NAME[n], x['g'][1], t, 'Breviarium 1909, vol. %d, pdf %d, "Ad Pretiosa"' % tuple(x['pg'])
PREPG = '⟦c⟧<n>Lectio de Evangelio (in præparatione).</n>'
OCT = json.load(open(os.path.join(HERE, 'read09', 'octfill.json'), encoding='utf-8'))          # the Memoriae "per Octavam" as the feasts print them: antiphon and V. at Lauds and Vespers
APH, VPH, OPH = '<n>Antiphona (in præparatione).</n>', '<n>Versus (in præparatione).</n>', '<n>Oratio (in præparatione).</n>'
OCTN = re.compile(r'^(?:⟦f⟧)?<n>(?:Dies infra Octavam|Infra Octavam|Octava|In Octava) (.*?)(?: \(translatum\))?</n>$')
def put(day, r, G, new, st):
    """the cell's lines replaced: new = [(Latin line, the index of the old line it keeps the English of, or None)]; a new line has its Latin
    in the English cell too, which finish09.py then looks up or marks (English in preparation)"""
    la, en = G(r[0]).split('\n'), G(r[1]).split('\n'); same = r[0] == r[1] or len(la) != len(en)
    new = [(acc09.acc(a), k) for a, k in new]; y = '\n'.join(a for a, _ in new); z = y if same else '\n'.join(en[k] if k is not None else a for a, k in new)
    for j, t in ((0, y), (1, z)): i = hid(t); day['b'][i] = t; r[j] = i
    if len(la) != len(en) and r[0] != r[1]: st['English of another length'] += 1
FE = {}
def feasts(files):
    """the feasts' own Offices in the day files: title -> [(date, the day)]"""
    if not FE:
        for f in files:
            d = json.load(open(f, encoding='utf-8')); m = re.search(r'(\d{4})/(\d\d-\d\d)', f); t = titles(d)
            if t and not re.match(r'(Dies )?infra Oct|Octava|Dominica|Feria|Sabbat', t[0], re.I): FE.setdefault(re.sub(r' \(translatum\)', '', t[0]), []).append((m.group(1) + '-' + m.group(2), d))
    return FE
GENR = re.compile(r'\b(s|ss|b|bb|op|o|p|n|ord|praed|conf|confessoris|virg|virginis|v|m|mm|mart|martyris|martyrum|ep|et|in|de|a|eccl|doct|ap|archangeli|apostoli|apostolorum|apost|papae|abb|mariae|festivitas|festum)\b')
def core(t): return [w for w in GENR.sub(' ', K(t)).split()]
def octave(name, hour, date, files, G):
    """antiphon, V., prayer of a Memoria of an octave: as the feast prints it for the octave (octfill.json), else the feast's own Ant. ad
    Benedictus / ad Magnificat (II Vespers) with the V. of that Hour ("reliqua ut in Festo")"""
    for k, x in OCT.items():
        if k != 'ASC' and K(name).startswith(K(k)) and x.get(hour) and x[hour].get('v') and x[hour].get('ant'): return x[hour]['ant'], x[hour]['v'], None, 'printed for the octave, 1909, vol. %d, scan %d' % tuple(x['pg'])
    c = core({'S. Vincéntii O.P.': 'S. Vincéntii Ferrérii Conf. O.P.', 'S. Agnétis Virg. O.P.': 'S. Agnétis de Monte Politiáno Virg. O.P.'}.get(name.strip(), name))
    for t, L in feasts(files).items():
        u = core(t)
        if not c or [w[:6] for w in c] != [w[:6] for w in u] or ('mariae' in K(t)) != ('mariae' in K(name)) or bool(re.search(r'\bmart', K(name))) != bool(re.search(r'\bmart', K(t))): continue
        for dt, d in L:
            g = lambda i: d.get('b', {}).get(i) or G(i)
            rows = [g(r[0]) for r in d['h'].get(hour, [])]; hd = '<h>Canticum: ' + ('Benedictus' if hour == 'Laudes' else 'Magnificat')
            j = next((n for n, x in enumerate(rows) if x.startswith(hd)), None)
            if j is None: continue
            a = re.search(r'<r>Ant\.</r> (.*)', rows[j]); v = re.findall(r'<r>℣\.</r> (.*)\n<r>℟\.</r> (.*)', rows[j - 1])
            o = next((re.search(r'<c>O</c>rémus\.\n(.*)', x) for x in rows[j + 1:] if x.startswith('<h>Oratio')), None)
            if a and v and 'præparatione' not in rows[j] + rows[j - 1]: return a.group(1), list(v[-1]), o.group(1) if o and 'præparatione' not in o.group(1) else None, 'of the feast (%s), "reliqua ut in Festo"' % dt
    return None
# "Sanctorum Memoria fiat per Antiphonas proprias, aut ex Communi Sanctorum desumptas, quæ notantur in Vesperis, vel Laudibus" (1909, vol. 1, § XXXII.6, scan 67);
# the Common of a Virgin, In I Vesperis, Ad Magnificat (vol. 2, scan 1201)
ISTA = '<r>Ant.</r> Ista est Virgo sápiens, quam Dóminus vigilántem invénit: quæ accépta lámpade sumpsit secum óleum, et veniénte Dómino introívit cum eo ad núptias.'
# "In omni Officio usque ad festum Trinitatis exclusive (præterquam in Officio quotidiano B. Mariæ V. et in Officio Defunctorum) addatur Allelúia. in fine
# Invitatoriorum, Antiphonarum, Responsoriorum et Versiculorum" (1909, vol. 1, scan 594)
# the great antiphons, 1909, vol. 1, scans 272-273 ("pag. 186")
GREAT = {'12-20': 'O Clavis David, et sceptrum domus Israel, qui áperis et nemo claudit, claudis et nemo áperit: veni, et educ vinctum de domo cárceris sedéntem in ténebris, et umbra mortis.',
         '12-21': 'O Oriens, splendor lucis ætérnæ, et Sol justítiæ: veni, et illúmina sedéntes in ténebris, et umbra mortis.',
         '12-22': 'O Rex géntium, et desiderátus eárum, lapísque anguláris, qui facis útraque unum: veni et salva hóminem, quem de limo formásti.',
         '12-19': 'O Radix Jesse, qui stas in signum populórum, super quem continébunt reges os suum, quem gentes deprecabúntur: veni ad liberándum nos, jam noli tardáre.',
         '12-18': 'O Adónai, et dux domus Israel, qui Móysi in igne flammæ rubi apparuísti, et ei in Sina Legem dedísti: veni ad rediméndum nos in bráchio exténto.',
         '12-17': 'O Sapiéntia, quæ ex ore Altíssimi prodiísti, attíngens a fine usque ad finem fórtiter, suavitérque dispónens ómnia: veni ad docéndum nos viam prudéntiæ.',
         '12-23': 'O Emmánuel, Rex et légifer noster, exspectátio géntium et Salvátor eárum: veni ad salvándum nos, Dómine Deus noster.'}
def great(date, day, G, st):
    ch = False
    for r in day['h'].get('Vespera', []):
        t = G(r[0])
        if '(antiphon of the day' in t and date[5:] in GREAT:
            put(day, r, G, [('<r>Ant.</r> ' + GREAT[date[5:]], None) if '(antiphon of the day' in x else (x, k) for k, x in enumerate(t.split('\n'))], st); ch = True; st['O antiphons'] += 1
    return ch
ORDV = re.compile(r'Dóminus vob|Et cum sp|Deus,? in adj|Dómine,? ad adj|exáudi or|clamor meus|Glória Patri|Sicut erat|Benedicámus Dó|Deo grát|Fidélium án|Requiésc|Fiat pax|Et abund|Adjutórium|Qui fecit|Amen|Pretiósa|Mors Sanct|Dómine,? lábia|Et os meum|Et ne nos|Sed líbera|Osténde|Et salut|Convért|Et avért|Dignáre|Da mihi')
def easter(y):
    a = y % 19; b = y // 100; c = y % 100; d = b // 4; e = b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3; h = (19 * a + b - d - g + 15) % 30; i = c // 4; k = c % 4; l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451; n = h + l - 7 * m + 114; return datetime.date(y, n // 31, n % 31 + 1)
def paschal(date, day, G, st, seen):
    D = datetime.date.fromisoformat(date); n = (D - easter(D.year)).days
    if not 0 <= n < 56 or 'Trinit' in (titles(day) or [''])[0]: return False
    ch = False
    for hour in ('Laudes', 'Tertia', 'Sexta', 'Nona', 'Vespera', 'Matutinum'):
        if n == 55 and hour == 'Vespera': continue          # the I Vespers of Trinity
        for r in day['h'].get(hour, []):
            t = G(r[0])
            if not re.match(r'^<h>(Capitulum|Canticum: (Bene|Magn)|Commemoratio|Versus|Memoria)', t) or 'llel' in t and 'Beata Maria' in t: continue
            L = t.split('\n')
            if len(L) > 1 and re.search(r'Beata Maria|Beáta María', L[0] + L[1]): continue
            N = []
            for k, x in enumerate(L):
                if x.startswith('<r>℣') and 'Glória Patri' not in x and any('Glória Patri' in y for y in L[k + 1:k + 4]) and any(y.startswith('<r>℟') and '*' in y for y in L[:k]): N.append((x, k)); continue      # the Verse of a responsory, long or short, has no Allelúia: only the Responsories, Antiphons and Versicles 'in fine' (vol. 1 p. 508, pdf 594; p. 1037, pdf 1123: 'V. Ideóque quod nascétur ex te Sanctum vocábitur Fílius Dei. — Spíritus sanctus.')
                if x.startswith('<r>℣') and not (k + 1 < len(L) and L[k + 1].startswith('<r>℟') and len(x) < 110) or x.startswith('<r>℟') and not (k and L[k - 1].startswith('<r>℣') and len(L[k - 1]) < 110 and len(x) < 110): N.append((x, k)); continue          # the verse of a responsory
                if re.match(r'^<r>(Ant|℣|℟)\.</r> ', x) and not re.search('allel[uú]', x, re.I) and not ORDV.search(x) and '*' not in x and 'præparatione' not in x:
                    y = re.sub(r'\s*[.:;,]?\s*$', '', x) + ', allelúia.'; seen[y[:70]] += 1; N.append((y, None))
                else: N.append((x, k))
            if [x for x, _ in N] != L: put(day, r, G, N, st); ch = True; st['allelúia'] += 1
    return ch
def memoriae(date, day, G, files, st, left):
    ch = False; AL = ', allelúia' 
    for hour in ('Laudes', 'Vespera'):
        for r in day['h'].get(hour, []):
            t = G(r[0])
            if 'in præparatione' not in t or not re.match(r'^<h>(Commemoratio|Memoria)', t): continue
            L = t.split('\n'); m = OCTN.match(L[1]) if len(L) > 1 else None
            if not m and hour == 'Vespera' and APH in t and '<r>℣.</r> Diffúsa est grátia in lábiis tuis' in t and re.search(r'Virg', L[1]):          # a Virgin at her I Vespers
                put(day, r, G, [(ISTA, None) if x == APH else (x, k) for k, x in enumerate(L)], st); ch = True; st['Ista est Virgo'] += 1; continue
            if not m: left['mem'].append(date[5:] + ' ' + hour[:1] + ' ' + pl(L[1] if len(L) > 1 else '')); continue
            q = octave(m.group(1), hour, date, files, G)
            if not q: left['oct'].append(date[5:] + ' ' + hour[:1] + ' ' + m.group(1)); continue
            a, v, o, why = q; N = []
            for k, x in enumerate(L):
                if x == APH: N.append(('<r>Ant.</r> ' + a, None)); st['oct ant'] += 1
                elif x == VPH: N += [('<r>℣.</r> ' + v[0], None), ('<r>℟.</r> ' + v[1], None)]; st['oct V'] += 1
                elif x == OPH and o: N += [('<c>O</c>rémus.', None), (o, None), ('<r>℟.</r> Amen.', None)]; st['oct Or'] += 1
                else: N.append((x, k))
            if [x for x, _ in N] == L: continue
            put(day, r, G, N, st); ch = True
    return ch
def titles7(day, G, st):
    ch = False
    for r in day['h'].get('Matutinum', []):
        t = G(r[0])
        if not t.startswith('<h>Lectio') or not re.search(r'\n<c>I</c>n illo témpore: .*Et r[eé]liqua', t, re.S) or re.search(r'sec[uú]ndum (Matth|Marc|Luc|Jo)', t): continue
        q = heading(t[t.index('<c>I</c>n illo')-0:])
        if not q: st['no Gospel heading'] += 1; continue
        N = []
        for k, x in enumerate(t.split('\n')):
            if x.startswith('<c>I</c>n illo témpore:'): N += [('<r>Léctio sancti Evangélii secúndum %s.</r>' % q[0], None), ('<r>Cap. %s</r>' % q[1], None)]
            N.append((x, k))
        put(day, r, G, N, st); ch = True; st['Gospel heading'] += 1
    return ch
SEEN = collections.Counter()
def main():
    co = json.load(open(os.path.join(D9, 'common.json'), encoding='utf-8')); cb = co.get('b', co); st = collections.Counter(); left = collections.defaultdict(list)
    files = sorted(glob.glob(os.path.join(D9, '20??', '*.json')))
    for f in files:
        d = json.load(open(f, encoding='utf-8')); d.setdefault('b', {}); date = f[-15:-11] + '-' + f[-10:-5]; G = lambda i: d['b'].get(i) or cb.get(i) or ''; ch = False
        for r in d['h'].get('Prima', []):
            t = G(r[0])
            if PREPG not in t: continue
            p = pretiosa(date, d, G)
            if not p: left['pretiosa'].append(date[5:] + ' ' + (titles(d) or ['?'])[0][:40]); continue
            n, c, x, why = p
            x = re.sub(r'^<c>(\w)</c>', r'\1', x)      # no large initial: as finish09.py leaves the other days
            y = t.replace(PREPG, '⟦c⟧<r>Secúndum %s. Cap. %s.</r>\n⟦c⟧%s Tu autem Dómine miserére nostri.\n⟦c⟧<r>℟.</r> Deo grátias.' % (n, c, x.replace('\n', ' ')))
            K_ = t.split('\n'); j = next(k for k, x_ in enumerate(K_) if PREPG in x_); Y = y.split('\n')          # the lines of the cell; the Gospel in place of the gap
            put(d, r, G, [(x_, k) for k, x_ in enumerate(K_[:j])] + [(x_, None) for x_ in Y[j:len(Y) - (len(K_) - j - 1)]] + [(x_, j + 1 + k) for k, x_ in enumerate(K_[j + 1:])], st)
            st['pretiosa: ' + ('Matins' if 'Matins' in why else 'printed')] += 1; ch = True
        ch = titles7(d, G, st) or ch
        ch = great(date, d, G, st) or ch
        ch = memoriae(date, d, G, files, st, left) or ch
        ch = paschal(date, d, G, st, SEEN) or ch
        if ch and '--dry' not in sys.argv: open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
    print(dict(st)); print([k for k in SEEN if '-v' in sys.argv][:80]); [print(k, len(v), v[:12]) for k, v in left.items()]
if __name__ == '__main__': main()
