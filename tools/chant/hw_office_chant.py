"""Holy Week Office chant: give the Office (and so every Holy Week booklet, which draws its Hours from the Office) the
Dominican melodies the site already has for the Holy Week pieces that data/chant/office.json lacks.

Joseph, 5 Dec 2026: "Make sure the priests have all the chant they need" / "the booklets pull directly from office files".

How: every chantable piece of the Office from Palm Sunday to Easter Sunday (both Offices, data/office and data/office1909,
every year in their range) whose key is not yet in office.json is matched, by its words, against Dominican sources only:
  1. the site's own transcriptions in gabc/op*.gabc whose header names a Dominican book (Ecclesiasticum Officium O.P.
     Triduo ante Pascha 1927, Cantus Gregoriani ad Ordinem Hebdomadae Sanctae O.P. 1959, Processionarium O.P. 1913);
  2. GregoBase (tools/gregobase/gb.sqlite) chants from the Dominican Office books: Antiphonarium O.P. 1933 (11),
     Matutinum O.P. 1936 (12), Completorium O.P. 1949 (13), Officium Hebdomadae Sanctae O.P. 1965 (21), Jandel 1862 (35, 36).
Roman books (Liber Usualis) are never used (tools/chant/office_audit.py). A piece with no Dominican source keeps its tone.
The melody is copied (notes only, header dropped) to data/chant/op/<id>.gabc, as tools/gregobase/build_chant.py does, and
the key added to office.json. Run again after any change to the Office or to those sources: it only adds missing keys.

Kinds (as js/office.js chantSegs): an (Ant.), re (℟. followed by a * line, or one line with its * and a ℣. after it), rb (℟.br.), ln (a single sung line: the
Kyrie litany after the Benedictus of the Triduum, and the ℟. Hæc dies said in place of the Chapter in Easter week).

Run: python3 tools/chant/hw_office_chant.py [--dry]"""
import json, re, os, sys, glob, sqlite3, unicodedata, datetime, difflib
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
MAP = os.path.join(R, 'data/chant/office.json'); OP = os.path.join(R, 'data/chant/op')
DRY = '--dry' in sys.argv


def key(s):   # as js/chant.js OPChant.key
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z]', '', s.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i'))


def norm(g):  # the words of a gabc, for matching (as tools/chant/office_audit.py)
    t = g.split('%%')[-1]
    t = re.sub(r'<i>.*?</i>', '', t); t = re.sub(r'<[^>]*>', '', t); t = re.sub(r'\([^)]*\)', '', t)
    t = ''.join(ch for ch in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(ch) != 'Mn')
    t = t.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i').replace('y', 'i')
    t = re.sub(r'e\s*u\s*o\s*u\s*a\s*e\.?\s*$', '', t.strip())
    return re.sub(r'[^a-z]', '', t)


def plain(l): return re.sub(r'<[^>]+>', '', l)


# ---------------------------------------------------------------- the Office's pieces in Holy Week
def easter(y):
    a = y % 19; b = y // 100; c = y % 100; d = b // 4; e = b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i = c // 4; k = c % 4; l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451; mo = (h + l - 7 * m + 114) // 31; dy = (h + l - 7 * m + 114) % 31 + 1
    return datetime.date(y, mo, dy)


def cells():
    for base in ('data/office/', 'data/office1909/'):
        B = os.path.join(R, base); common = json.load(open(B + 'common.json')); shards = {}

        def expand(t):
            out = []
            for l in (t or '').split('\n'):
                if l.startswith('§'):
                    k = l[1:]; s = k[:2]
                    if s not in shards: shards[s] = json.load(open(B + 'psalter/' + s + '.json'))
                    out.append(shards[s].get(k, ''))
                else: out.append(l)
            return '\n'.join(out).split('\n')
        for yd in sorted(glob.glob(B + '20??')):
            y = int(os.path.basename(yd)); E = easter(y)
            for n in range(-7, 1):
                d = E + datetime.timedelta(days=n); f = os.path.join(yd, d.strftime('%m-%d') + '.json')
                if not os.path.exists(f): continue
                day = json.load(open(f))
                for h, rows in day['h'].items():
                    for r in rows:
                        yield expand(day['b'].get(r[0]) or common.get(r[0], ''))


LIT = re.compile(r'Mortem autem crucis')


def pieces(lines):
    """(kind, key, words) of each chantable piece of a cell, as js/office.js chantSegs finds them"""
    out = []; lit = any(LIT.search(plain(l)) for l in lines); alone = len([l for l in lines if l.strip() and not re.match(r'^<[hn]>', l)]) == 1
    for i, l in enumerate(lines):
        t = plain(l).strip()
        if l.startswith('<r>Ant.</r>'): out.append(('an', key(t[4:]), t[4:]))
        elif l.startswith('<r>℟.br.</r>'): out.append(('rb', 'rb' + key(t[5:]), t[5:]))
        elif l.startswith('<r>℟.</r>') and (lines[i + 1] if i + 1 < len(lines) else '').startswith('* '):
            out.append(('re', 're' + key(t[2:]), t[2:]))
        elif l.startswith('<r>℟.</r>') and ' * ' in l and (lines[i + 1] if i + 1 < len(lines) else '').startswith('<r>℣.</r>'):
            w = t[2:].split('*')[0]; out.append(('re', 're' + key(w), w))   # a responsory on one line (Ecce vídimus)
        elif (lit and t and not l.startswith('<n>') and not l.startswith('<h>') and not l.startswith('<c>')) or \
                (alone and re.match(r'^<r>℟\.</r>', l)):
            w = re.sub(r'^[℣℟]\.\s*', '', t); out.append(('ln', 'ln' + key(w), w))
    return out


# ---------------------------------------------------------------- the Dominican sources
DOM_BOOK = re.compile(r'Ecclesiasticum Officium O\.P\.|Ordinem Hebdomadae Sanctae O\.P\.|Processionarium O\.P\.')
PART = {'an': {'an', 'antiphona'}, 're': {'re', 'responsorium'}, 'rb': {'rb', 're', 'responsorium breve'},
        'ln': {'an', 'antiphona', 'versus', 'kyrie', 'v', ''}}
srcs = []   # (id, words, part, mode, gabc body)
for f in sorted(glob.glob(os.path.join(R, 'gabc/op*.gabc'))):
    g = open(f, encoding='utf8').read()
    if '%%' not in g: continue
    head, body = g.split('%%', 1)
    b = re.search(r'book:([^;]*)', head)
    if not b or not DOM_BOOK.search(b.group(1)): continue
    p = re.search(r'office-part:([^;]*)', head); m = re.search(r'mode:([^;]*)', head)
    srcs.append((os.path.basename(f)[:-5], norm(body), (p.group(1).strip().lower() if p else ''), (m.group(1).strip() if m else ''), body.strip()))
c = sqlite3.connect('file:%s?mode=ro' % os.path.join(R, 'tools/gregobase/gb.sqlite'), uri=True)
src = {}
for cid, s in c.execute('select chant_id, source from gregobase_chant_sources'): src.setdefault(cid, set()).add(s)
OFFICE_BOOKS = {11, 12, 13, 21, 35, 36}
for gid, g, part, mode in c.execute('select id, gabc, "office-part", mode from gregobase_chants'):
    if not (src.get(gid, set()) & OFFICE_BOOKS): continue
    try: g = json.loads(g)
    except Exception: continue
    g = re.sub(r'<i>\s*Ant\.\s*</i>\(\)\s*', '', g).replace('(c3) () ', '(c3) ').replace('(c4) () ', '(c4) ').strip()
    srcs.append((str(gid), norm(g), (part or '').lower(), str(mode or ''), g))


def find(kind, k):
    w = re.sub(r'^(re|rb|ln)', '', k).replace('y', 'i').replace('quotid', 'cotid')
    if len(w) < 8: return None
    best = None
    for s in srcs:
        if s[2] not in PART[kind]: continue
        t = s[1].replace('quotid', 'cotid')
        if kind == 'ln': ok = t == w or (t.startswith(w) and len(t) - len(w) < 6)   # the same line, not a longer chant
        elif kind == 'an': ok = (t.startswith(w[:40]) and len(t) - len(w) < 30) or (len(t) >= 25 and w.startswith(t))
        else: ok = t.startswith(w[:40])
        if not ok and kind in ('an', 're') and t[:6] == w[:6]:   # a variant reading of the same piece (Terra trémuit ... dum resúrgeret)
            n = min(len(w), len(t)) if kind == 're' else max(len(w), len(t))
            ok = difflib.SequenceMatcher(None, w[:n], t[:n]).ratio() >= 0.9
        if ok and (not best or (s[0].startswith('op-') and not best[0].startswith('op-'))): best = s   # the site's own reading first
    return best


def refresh(gid):   # a melody added earlier from gabc/: copied again when its source changed
    f = os.path.join(R, 'gabc', gid + '.gabc'); out = os.path.join(OP, gid + '.gabc')
    if not os.path.exists(f): return
    body = open(f, encoding='utf8').read().split('%%', 1)[-1].strip()
    if not os.path.exists(out) or open(out, encoding='utf8').read() != body + '\n': open(out, 'w', encoding='utf8').write(body + '\n')


M = json.load(open(MAP)); added = []; seen = set(); none = []
for lines in cells():
    for kind, k, words in pieces(lines):
        if k in seen: continue
        if k in M:
            if M[k][0].startswith('op') and not DRY: refresh(M[k][0])
            continue
        seen.add(k)
        s = find(kind, k)
        if not s: none.append((kind, words[:70])); continue
        gid, _, part, mode, body = s
        mode = re.sub(r'[^1-8]', '', mode)[:1]
        added.append((k, gid, kind, words[:60]))
        if DRY: continue
        out = os.path.join(OP, gid + '.gabc')
        if gid.startswith('op') or not os.path.exists(out):   # the site's own transcriptions follow their source; a GregoBase melody already here is kept
            if not os.path.exists(out) or open(out, encoding='utf8').read() != body + '\n': open(out, 'w', encoding='utf8').write(body + '\n')
        M[k] = [gid, mode, 0, 1, '']
if not DRY and added: json.dump(M, open(MAP, 'w'), ensure_ascii=False, separators=(',', ':'))
for a in added: print('add  %-4s %-28s %s' % (a[2], a[1], a[3]))
print('%d added; %d pieces with no Dominican melody here (they keep their tone):' % (len(added), len(none)))
for n in none: print('     %-4s %s' % n)
