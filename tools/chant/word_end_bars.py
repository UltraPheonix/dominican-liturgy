#!/usr/bin/env python3
"""A word whose melisma goes on after a bar: in GABC the bar must stand between spaces, else a hyphen is drawn after the finished word
("mysterium,-"). um,(gh)(;)(jIH) -> um,(gh) (;) (jIH). A word still to be finished (Dó(..)(;)(..)mi) stays as it is. usage: --write"""
import re, glob, os, sys
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + '/'
n = k = 0
for f in sorted(glob.glob(W + 'data/chant/op/*.gabc')):
    raw = open(f, encoding='utf-8').read(); h, sep, b = raw.rpartition('%%\n'); body = b if sep else raw
    out = []
    for t in re.split(r'(\s+)', body):
        if re.search(r'\)\([;:,]\d?\)\(', t):
            g = re.findall(r'[^()]*\([^()]*\)|[^()]+$', t); last = max([i for i, x in enumerate(g) if re.sub(r'<[^>]*>', '', x.split('(')[0]).strip()] or [-1])
            if last >= 0 and ''.join(g) == t:
                r = ''
                for i, x in enumerate(g):
                    bar = re.fullmatch(r'\([;:,]\d?\)', x)
                    r += (' ' + x + ' ') if bar and i > last else x
                if r.strip() != t: n += 1; t = r.strip()
        out.append(t)
    new = ''.join(out)
    if new != body:
        assert re.sub(r'\s', '', new) == re.sub(r'\s', '', body), f
        k += 1
        if '--write' in sys.argv: open(f, 'w', encoding='utf-8').write((h + sep if sep else '') + new)
print('words', n, 'files', k)
