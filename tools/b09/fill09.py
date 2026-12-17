#!/usr/bin/env python3
"""The gaps of the 1909 Office ("in præparatione") filled in the day files, after build.py (Joseph, 17 Dec 2026: "can we quickly finish
the 1909"). Sources: the 1909 Breviary itself, read by the laptop's reader (tools/b09/read09/), and what the day already has.
    python3 tools/b09/fill09.py            fill data/office1909 and print what was filled, by kind
Each filler gives the page it rests on; a text that its source does not settle stays "in præparatione"."""
import json, re, os, glob, hashlib, collections, sys, unicodedata, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..'); D9 = os.path.join(R, 'data', 'office1909')
PRET = json.load(open(os.path.join(HERE, 'read09', 'pretiosa1909.json'), encoding='utf-8'))
pl = lambda s: re.sub(r'<[^>]*>|⟦[^⟧]*⟧', '', s)
def K(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z ]', '', s.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i'))
hid = lambda s: hashlib.blake2b(s.encode('utf-8'), digest_size=8).hexdigest()[:10]
EV = re.compile(r'(?i)(?:L[eé]ctio sancti Evang[eé]lii )?sec[uú]ndum (Matth[æǽ]um|Marcum|Lucam|Jo[aá]nnem)[.,]?(?:</r>)?\s*(?:<r>)?\s*Cap\. ?(\d+)\.?(?:</r>)?\s*\n(.*?)\s*Et r[eé]liqua', re.S)
NAME = {'matthaeum': 'Matthǽum', 'marcum': 'Marcum', 'lucam': 'Lucam', 'ioannem': 'Joánnem'}
def titles(day): return [t.split(' ~ ')[0] for t in day.get('t') or []]
def same(a, b):
    a, b = (re.sub(r'\b(s|ss|b|bb|ord|praed|op|conf\w*|virg\w*|mart\w*|episc?\w*|et|totum|duplex|simplex|oratio|soc\w*)\b', ' ', K(x)).split() for x in (a, b))
    return bool(a and b) and sum(1 for w in a if difflib.get_close_matches(w, b, 1, 0.8)) >= max(1, len(a) * 0.6)
def pretiosa(date, day, G):
    """the Gospel at the Pretiosa: "semper legatur de Evangelio festi, nisi aliquando occurrat legi Hom. alterius Evangelii quam festi,
    de quo agitur: tunc enim in Pretiósa legetur illud Evangelium quod lectum est in Matutinis" (vol. 1, p. 300, pdf 386); the feasts
    whose Matins has no Homily print it under AD PRETIOSA"""
    m = EV.search('\n'.join(G(r[0]) for r in day['h'].get('Matutinum', [])))
    if m: return NAME[K(m.group(1)).strip()], m.group(2), m.group(3).strip(), 'the Gospel of the day\'s Matins, as vol. 1, p. 300 directs'
    md = [int(date[5:7]), int(date[8:10])]
    for x in PRET:
        if x['g'] and titles(day) and same(titles(day)[0], x['title']) and (x['date'] == md or True):
            t = x['g'][2]; t = re.sub(r'\s*Tu autem D[oó]mine\.$', '', t); n = K(x['g'][0]).split()[-1]
            if n not in NAME or not x['g'][1].isdigit(): continue
            t = re.sub(r'^([A-ZÆŒ])([A-ZÆŒ]+)', lambda q: '<c>%s</c>%s' % (q.group(1), q.group(2).lower()), t); t = re.sub(r' (?=[:;?!])', '', t)
            return NAME[n], x['g'][1], t, 'Breviarium 1909, vol. %d, pdf %d, "Ad Pretiosa"' % tuple(x['pg'])
PREPG = '⟦c⟧<n>Lectio de Evangelio (in præparatione).</n>'
def main():
    co = json.load(open(os.path.join(D9, 'common.json'), encoding='utf-8')); cb = co.get('b', co); st = collections.Counter(); left = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(D9, '20??', '*.json'))):
        d = json.load(open(f, encoding='utf-8')); date = f[-15:-11] + '-' + f[-10:-5]; G = lambda i: d['b'].get(i) or cb.get(i) or ''; ch = False
        for r in d['h'].get('Prima', []):
            t = G(r[0])
            if PREPG not in t: continue
            p = pretiosa(date, d, G)
            if not p: left['pretiosa'].append(date[5:] + ' ' + (titles(d) or ['?'])[0][:40]); continue
            n, c, x, why = p
            x = x if '<c>' in x[:6] else re.sub(r'^(\w)', r'<c>\1</c>', x)
            y = t.replace(PREPG, '⟦c⟧<r>Secúndum %s. Cap. %s.</r>\n⟦c⟧%s Tu autem Dómine miserére nostri.\n⟦c⟧<r>℟.</r> Deo grátias.' % (n, c, x.replace('\n', ' ')))
            i = hid(y); d['b'][i] = y; st['pretiosa: ' + ('Matins' if 'Matins' in why else 'printed')] += 1
            if r[1] == r[0]: r[1] = i
            r[0] = i; ch = True
        if ch and '--dry' not in sys.argv: open(f, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
    print(dict(st)); [print(k, len(v), v[:60]) for k, v in left.items()]
if __name__ == '__main__': main()
