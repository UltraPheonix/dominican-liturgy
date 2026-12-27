#!/usr/bin/env python3
"""How far each antiphon of the Office is begun before its psalm (Joseph, 27 Dec 2026: "Do whatever the rubrics say please, even if it
contradicts me, make sure the chant is in line with it"; RULINGS.md).

The rule: "De principio autem Antiphonæ (aut Responsorii, aut similium) inchoari tantum debet usque ad duas primas virgulas simul junctas"
(Cæremoniale O.P. 1869, n. 895, p. 261): the beginning goes to the first two strokes that stand together, the first double bar of the chant.
So the place is READ from the score that the page ties to the antiphon (data/chant/office.json), never guessed. An antiphon whose score has no
double bar inside it, or that has no score, gets no entry and stays whole; `--list` names them.

    python3 tools/office/inton.py           writes data/chant/inton.json  {fnv1a(key) in base 36: letters of the page's text, or [those, letters of the score]}
    python3 tools/office/inton.py --check   the file is what this script writes (exit 1 if not)
    python3 tools/office/inton.py --list    the antiphons before a psalm or canticle, in the Offices of 1909 and 1924, that have no place marked
Run it again whenever data/chant/office.json or a score changes. js/office.js begin() reads the file."""
import collections, glob, json, os, re, sys, unicodedata

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(R, 'data', 'chant', 'inton.json')


def key(s):      # js/chant.js key()
    s = re.sub('[\u0300-\u036f]', '', unicodedata.normalize('NFD', s.lower()))
    return re.sub('[^a-z]', '', s.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i'))


def fnv(k):      # js/office.js fnv()
    h = 0x811c9dc5
    for c in k: h = ((h ^ ord(c)) * 0x01000193) & 0xffffffff
    o = ''
    while True:
        h, r = divmod(h, 36); o = '0123456789abcdefghijklmnopqrstuvwxyz'[r] + o
        if not h: return o


def words(t):
    t = re.sub(r"<sp>'?([aoAO]e)'?</sp>", r'\1', t)
    return re.sub(r'<(i|v|sp|alt)>.*?</\1>|<[^>]*>', '', t)


def score(f):
    p = str(f).split('!')[0].split('~')
    path = os.path.join(R, 'gabc' if p[0].startswith('op') else 'data/chant/op', p[0] + '.gabc')
    if not os.path.exists(path): return None
    g = open(path, encoding='utf-8').read()
    return re.sub(r'<i>\s*N\.?\s*</i>\.?', p[1], g) if len(p) > 1 else g


def begun(g):
    """(the words before the first double bar, the words after it, letters before it as js/chant.js part('k') counts them) or None"""
    c = re.search(r'\([cf]b?[1-4]\)', g)
    if not c: return None
    a = b = ''; raw = 0; hit = False
    for m in re.finditer(r'([^()]*)\(([^()]*)\)', g[c.end():]):
        if hit: b += words(m.group(1)); continue
        a += words(m.group(1)); raw += len(key(m.group(1)))
        if '::' in m.group(2) and key(a):
            hit = True
            if not key(words(m.group(1))): raw -= len(key(m.group(1)))      # a star written as <v>…</v> at the bar is no word
    return (a, b, raw) if hit else None


def build():
    M = json.load(open(os.path.join(R, 'data', 'chant', 'office.json'), encoding='utf-8')); T = {}; seen = {}; memo = {}; odd = []
    for k, v in M.items():
        if re.match(r'(hy|re|rb|ln|iv|ve)', k) and len(v) != 5: continue
        f = str(v[0])
        if f not in memo: g = score(f); memo[f] = g and begun(g)
        x = memo[f]
        if not x: continue
        a, b, raw = x; n = len(key(a))
        if n >= len(k) - 2: continue                       # the double bar of the end: none inside
        if not k.startswith(key(a)):                        # the page has another word or spelling there: up to the word that follows the bar
            w = next((key(q) for q in b.split() if len(key(q)) > 3), ''); at = k.find(w) if w else -1
            if at < 1 or abs(at - n) > 6: odd.append((k[:50], a.strip())); continue
            n = at
        h = fnv(k)
        if h in seen and seen[h] != k: raise SystemExit('two antiphons with one number: %s / %s' % (k, seen[h]))
        seen[h] = k; T[h] = n if n == raw else [n, raw]
    return T, odd


def main():
    T, odd = build(); s = json.dumps(dict(sorted(T.items())), separators=(',', ':'))
    if '--check' in sys.argv:
        ok = os.path.exists(OUT) and open(OUT).read() == s; print('inton.json', 'right' if ok else 'OLD: run tools/office/inton.py'); return 0 if ok else 1
    if '--list' in sys.argv:
        miss = collections.OrderedDict(); n = 0; tot = 0
        for rite in ('office', 'office1909'):
            com = json.load(open(os.path.join(R, 'data', rite, 'common.json'), encoding='utf-8'))
            for f in sorted(glob.glob(os.path.join(R, 'data', rite, '20*', '*.json'))):
                j = json.load(open(f, encoding='utf-8'))
                for hour, rows in j['h'].items():
                    for r in rows:
                        L = [re.sub(r'^⟦\w*⟧', '', x) for x in (j.get('b', {}).get(r[0]) or com.get(r[0]) or '').split('\n')]
                        if L[0].startswith('<h>Invit'): continue
                        for i, l in enumerate(L):
                            if not l.startswith('<r>Ant.</r>'): continue
                            nx = next((x for x in L[i + 1:] if x.strip() and not re.match(r'<n>(?!\d)', x)), '')
                            if not re.match(r'<r>(Psalm|Cantic)', nx): continue
                            t = re.sub('<[^>]+>', '', l)[4:].strip(); tot += 1
                            if fnv(key(t)) not in T: n += 1; miss.setdefault(t, [rite, f[-10:-5], hour, 0])[3] += 1
        for t, v in miss.items(): print(v[3], v[0], v[1], v[2], t, sep='\t')
        print('%d antiphons (%d of %d places) have no double bar in our scores' % (len(miss), n, tot)); return 0
    open(OUT, 'w').write(s); print('inton.json: %d antiphons, %d KB; %d left whole, whose words differ from the score:' % (len(T), len(s) // 1024, len(odd)))
    for x in odd[:12]: print('  ', *x, sep=' | ')
    return 0


if __name__ == '__main__': sys.exit(main())
