"""The head of each climacus (a note followed by rhombi) in a gabc, matched with the page: does the Processionarium print it
as a virga (a stem down from its right side)? usage: virga.py PAGE:STAFF,... GABC [apply]  -> report; with 'apply' the
gabc is rewritten with 'v' on every head the page prints as a virga (Joseph, RULINGS.md 3 Dec 17:45). Mass helper C."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heads as H
BARS = (',', ';', ':', '::')
spec, path = sys.argv[1], sys.argv[2]
got = []
for ps in spec.split(','):
    pp, si = map(int, ps.split(':')); hs, s = H.letters_v(pp, si)
    notes = [h for h in hs if h[1] not in BARS]
    x0 = notes[0][0] if notes else 0
    got += [(l, v, '%d:%d@%d' % (pp, si, x)) for x, l, v in notes if x > x0 + s * 0.7]
a = [l for l, v, w in got]
src = open(path, encoding='utf8').read(); head, body = src.split('%%', 1)
# every note letter in the body with its position; climacus heads: lowercase not followed by a modifier, followed by uppercase
pos = []
for m in re.finditer(r'\(([^)]*)\)', body):
    g = m.group(1)
    if re.match(r'^[cf]b?[1-4]$', g): continue
    for k in re.finditer(r'[a-mA-M]', g):
        i = m.start(1) + k.start()
        if body[i + 1:i + 2] in ('x', 'y', '#'): continue   # an accidental, not a note
        pos.append(i)
want = [body[i].lower() for i in pos]
ops = H.align(a, want)
mp = {}
for op, i1, i2, j1, j2 in ops:
    if op in ('equal', 'replace'):
        for d in range(min(i2 - i1, j2 - j1)): mp[j1 + d] = i1 + d
heads_ = []
for j, i in enumerate(pos):
    c = body[i]
    if c.islower() and body[i + 1:i + 2].isupper() and body[i + 1:i + 2] not in ('V',):
        prev = body[i - 1]
        if prev in '(/,;!: ' or not prev.isalpha() or prev.isupper():
            heads_.append((j, i))
add = []
for j, i in heads_:
    pg = mp.get(j); flag = got[pg][1] if pg is not None else None
    ctx = body[max(0, i - 12):i + 6].replace('\n', ' ')
    print('%-5s %s  page %s  ...%s' % ({True: 'VIRGA', False: 'plain', None: '?'}[flag], body[i], got[pg][2] if pg is not None else '-', ctx))
    if flag: add.append(i)
if len(sys.argv) > 3 and sys.argv[3] == 'apply':
    for i in sorted(add, reverse=True): body = body[:i + 1] + 'v' + body[i + 1:]
    open(path, 'w', encoding='utf8').write(head + '%%' + body); print('applied', len(add))
