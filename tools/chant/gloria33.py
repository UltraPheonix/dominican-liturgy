#!/usr/bin/env python3
"""The verse "Gloria Patri" of the responsories (Antiphonarium O.P. 1933, pp. 2-4; the same tones, note for note, in the Processionarium
O.P. of 1913, pp. 390-392 and 397-398: so they serve both Offices).

1. writes the three tones of the short responsories (A33-gloria-br4, -br6a "cum Alleluia", -br6 "sine Alleluia"); the eight of the
   great ones (A33-gloria-1..8) are files of their own, read on the page;
2. gives every responsory of data/chant/office.json whose score prints only the first word "Gloria" its tone (field 8), chosen by the notes
   the book prints over that word; where it prints none, by the mode the book names. No tone where neither says it.
usage: gloria33.py [--write]"""
import json, re, os, sys, collections, unicodedata
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'; OP = W + 'data/chant/op/'; write = '--write' in sys.argv
BR = {'br4': ('4', 'in Responsoriis brevibus IV', '(f3) Gló(g)ri(i)a(i) Pa(ij)tri,(j) et(j) Fí(i)li(j)o,(g) (;) et(h) Spi(h)rí(h)tu(hg)i(f) San(gh)cto.(i) (::)'),
      'br6a': ('6', 'in Responsoriis brevibus VI cum Alleluia', '(f3) Gló(h)ri(h)a(g) Pa(i)tri,(j) et(j) Fí(kxjk)li(j)o,(j) (;) et(j) Spi(j)rí(j)tu(i)i(j) San(i)cto.(h) (::)'),
      'br6': ('6', 'in Responsoriis brevibus VI sine Alleluia', '(c4) Gló(ixhi)ri(h)a(h) Pa(h)tri,(h) et(h) Fí(gh)li(g)o,(g) (;) et(g) Spi(g)rí(gh)tu(g)i(f) San(g>)cto.(gh) (::)')}
for k, (m, what, g) in BR.items():
    if write: open(OP + 'A33-gloria-%s.gabc' % k, 'w', encoding='utf-8').write('name:Gloria Patri %s;\noffice-part:Responsorium breve;\nmode:%s;\nbook:Antiphonarium O.P. 1933, p. 4 (read on the page);\n%%%%\n%s\n' % (what, m, g))
def notes(clef, x):
    line = int(clef[-1]); do = 3 + 2 * (line - 1) - (3 if clef[0] == 'f' else 0)
    return ['abcdefghijklm'.index(c.lower()) - do for c, ac in re.findall(r'([a-mA-M])([xy#]?)', re.sub(r'[<>~vVosOwWqQ]', '', x)) if not ac]
def gl(s):
    """the notes over Glo-ri-a in a score, or None"""
    v = re.search(r'<sp>V/?</sp>|℣|<i>=</i>', s); at = v.end() if v else 0
    m = re.search(r'Gl[óo]\(([^)]*)\)\s*ri\(([^)]*)\)\s*a[.,…]*\(([^)]*)\)', s[at:])
    if not m: return None
    c = re.findall(r'\(([cf]b?\d)\)', s[:at + m.start()])[-1]
    return [notes(c, x) for x in m.groups()]
TONE = {}
for k in list('12345678') + list(BR):
    g = BR[k][2] if k in BR else open(OP + 'A33-gloria-%s.gabc' % k, encoding='utf-8').read().split('%%')[-1]
    TONE[k] = gl(g)
def K(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c)); return re.sub('[^a-z]', '', t)
M = json.load(open(W + 'data/chant/office.json', encoding='utf-8')); cnt = collections.Counter(); odd = []; seen = set()
for key, v in M.items():
    if key[:2] not in ('re', 'rb') or len(v) < 8 or '|G' in str(v[7]) or str(v[0]).startswith('op-') : continue
    p = OP + v[0].split('~')[0].split('!')[0] + '.gabc'
    if not os.path.exists(p): continue
    s = open(p, encoding='utf-8').read().split('%%')[-1]; r = re.split(r'<sp>V/?</sp>|℣|<i>=</i>', s)[0]
    syl = [(w, x) for w, x in re.findall(r'([^()]*)\(([^()]*)\)', r) if re.search('[a-zæœáéíóúǽý]', re.sub('<[^>]*>', '', w).lower())]
    if not syl: continue
    dens = sum(len(re.findall(r'[a-mA-M](?![xy#])', x)) for w, x in syl) / len(syl)
    short = dens < 1.75 and len(syl) < 45; al = 'alleluia' in K(re.sub('<[^>]*>', '', re.sub(r'\([^)]*\)', '', r)))
    n = gl(s); t = None
    flat = sum(n, []) if n else []
    if n:
        def fits(k):
            """'all' / 'begins' : the printed notes are the tone's, at the same height or in another clef (one step for all)"""
            a = sum(TONE[k], [])
            if len(flat) < 3 or len(set(x - y for x, y in zip(flat, a))) > 1: return ''
            sh = flat[0] - a[0]
            if len(flat) == len(a) or (short and len(flat) == 3): return 'all' if sh in (0, 7, -7) or k[-1] == v[1] or k[2:3] == v[1] else ''
            return 'begins' if len(flat) < len(a) and len(flat) >= 4 and (k == v[1]) else ''
        same = [k for k in (('br4', 'br6a', 'br6') if short else '12345678') if fits(k)]
        full = [k for k in same if fits(k) == 'all']
        t = (full or same or [None])[0] if len(full or same) == 1 else None
        if short and not t: t = 'br4' if v[1] == '4' else ('br6a' if al else 'br6') if v[1] == '6' else None
        how = 'by the printed Gloria' if t else 'its own Gloria'
        if not t and (v[0], v[1]) not in seen: odd.append((v[0], v[1], round(dens, 1), key[:36], n))
        if short and t and not same and (v[0], v[1]) not in seen: print('short, by the mode against the printed notes:', v[0], v[1], t, key[:40], n)
    elif short: t = 'br4' if v[1] == '4' else ('br6a' if al else 'br6') if v[1] == '6' else None; how = 'by the mode' if t else 'no mode'
    else: t = v[1] if v[1] in list('12345678') else None; how = 'by the mode' if t else 'no mode'
    if t and n and v[1].isdigit() and t[-1] != v[1] and t[:2] != 'br' and (v[0], v[1]) not in seen: print('mode', v[1], 'but the Gloria of', t, v[0], key[:40])
    seen.add((v[0], v[1])); cnt['short' if short else 'great', how] += 1
    del v[8:]
    if t: v.append(t)
print(cnt); print(len(odd), 'whose printed Gloria is not of the common tones:')
for o in odd: print('  ', *o)
if write: json.dump(M, open(W + 'data/chant/office.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
