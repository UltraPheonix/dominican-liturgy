#!/usr/bin/env python3
"""art.py: the picture of each day (js/art.js), from tools/theme/art_list.txt (the pictures) and art_rules.py (which day has which).
  node tools/theme/days.js http://127.0.0.1:8791 2026-11-01 2030-12-31 /tmp/days.json     (the site's own calendar, both years' rules)
  python3 tools/theme/art.py /tmp/days.json [FOLDER_OF_ORIGINALS]
With a folder (ID.jpg, the museum's large files; not kept in the repository) the site's copies are made too: art/pd/w/ID.webp (900 px) and
art/pd/thumb/ID.webp (400 px). Every picture is in the public domain (CC0) by the museum's own word: art/pd/CREDITS.md."""
import sys, os, json, re, colorsys, datetime, collections
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); sys.path.insert(0, os.path.join(W, 'tools/theme'))
import art_rules as R
from PIL import Image
DAYS = json.load(open(sys.argv[1])); SRC = sys.argv[2] if len(sys.argv) > 2 else None
P = collections.OrderedDict()
for l in open(W + '/tools/theme/art_list.txt', encoding='utf-8'):
    if l.strip() and l[0] != '#':
        a = [x.strip() for x in l.rstrip('\n').split('|')]; P[a[0]] = a[1:] + [''] * (4 - len(a[1:]))      # id | title | artist | crop | position
def tone(im):
    """the picture's own colour: the strongest hue of its coloured parts (a print has the hue of its paper)"""
    im = im.convert('RGB').resize((90, 90)); H = [0.0] * 36; S = [[0, 0, 0, 0.0] for _ in range(36)]
    for r, g, b in im.getdata():
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255); w = s * s * min(v, .85)
        if v < .12: continue
        i = int(h * 36) % 36; H[i] += w
        for q, c in enumerate((r, g, b)): S[i][q] += c * w
        S[i][3] += w
    sm = [H[i] + .6 * (H[i - 1] + H[(i + 1) % 36]) for i in range(36)]; i = max(range(36), key=lambda k: sm[k]); n = S[i][3] or 1
    c = [S[i][q] / n for q in range(3)]
    if sum(H) < 90 * 90 * .02: c = [190, 178, 160]
    return '#%02x%02x%02x' % tuple(int(x) for x in c)
if SRC:
    for k, (t, a, crop, pos) in P.items():
        f = os.path.join(SRC, k + '.jpg')
        if not os.path.exists(f): continue
        im = Image.open(f).convert('RGB')
        if crop: x0, y0, x1, y1 = [float(v) / 100 for v in crop.split()]; im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
        w = im.width if im.width < 900 else 900 if im.width <= im.height * 1.1 else min(im.width, 1200)
        big = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS)
        for q in (50, 42, 36, 30, 26):   # 150 KB at the most where it can be: an engraving's lines weigh three times a painting
            big.save('%s/art/pd/w/%s.webp' % (W, k), 'WEBP', quality=q, method=6)
            if os.path.getsize('%s/art/pd/w/%s.webp' % (W, k)) <= 150000: break
        tw = 400 if im.width <= im.height * 1.1 else 560
        im.resize((tw, round(tw * im.height / im.width)), Image.LANCZOS).save('%s/art/pd/thumb/%s.webp' % (W, k), 'WEBP', quality=56, method=6)
title = {m[0]: m[1] for m in DAYS['masses']}
rules, ix = [], {}
def no(r):
    assert r[0] in P, r
    if r not in ix: ix[r] = len(rules); rules.append(r)
    return ix[r]
K = {k: no(R.pick(k, la, en)) for k, la, en in DAYS['masses']}
D = lambda n: '0123456789abcdefghijklmnopqrstuvwxyz'[n // 36] + '0123456789abcdefghijklmnopqrstuvwxyz'[n % 36]
start = datetime.date(*map(int, DAYS['from'].split('-'))); line = {}; use = collections.Counter()
for cal in ('1960', '1939'):
    s = ''
    for i, (k, la, en) in enumerate(DAYS[cal]):
        d = start + datetime.timedelta(i); r = R.pick(k, title.get(k, la), en, d); s += D(no(r))
        if cal == '1960' and d.year == 2027: use[r[0]] += 1
    line[cal] = s
used = {r[0] for r in rules}
used |= {x for f in ('js/rites.js', 'tools/proc/page.js') for x in re.findall(r"'((?:aic|met|cma|nga)\d+)'", open(W + '/' + f, encoding='utf-8').read()) if x in P}      # (and those the pages of the rites, the blessings and the processions name)
FACE = json.load(open(W + '/tools/theme/faces.json'))      # how far down each picture its faces are, in hundredths of its height (read off a ruler, 25 Dec 2026)
out = {'P': {k: [v[0], v[1], tone(Image.open('%s/art/pd/thumb/%s.webp' % (W, k)))] + ([v[3]] if v[3] else []) for k, v in P.items() if k in used},
       'F': {k: [FACE[k], (lambda im: round(100 * im.height / im.width))(Image.open('%s/art/pd/w/%s.webp' % (W, k)))] for k in P if k in used and k in FACE},
       'R': [list(r) for r in rules], 'K': K, 'from': DAYS['from'], 'c1960': line['1960'], 'c1939': line['1939']}
open(W + '/js/art.js', 'w', encoding='utf-8').write('/* The picture of each day and of each Mass, and why (made by tools/theme/art.py from art_list.txt and art_rules.py; do not edit by hand).\n   P: picture: title, artist, colour, place kept in sight; F: how far down the face is and how high the picture is, in hundredths; R: rule: picture, reason; K: Mass: rule; c1960, c1939: two letters a day from "from". */\nwindow.OPArt = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
print(len(P), 'pictures,', len(used), 'used,', len(rules), 'rules; not used:', [k for k in P if k not in used])
print('2027 (1960):', use.most_common(12), 'different pictures in the year:', len(use))
