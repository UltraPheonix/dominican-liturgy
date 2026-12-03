"""Propose the page's bars for a gabc whose notes already agree with the page (heads.py cmp): every bar of the page is
put between the same two notes; bars of the gabc that the page has not are dropped only if PAGEWINS=1, else listed.
usage: barfix.py PAGE:STAFF,... GABC > new.gabc   (report on stderr: each change with its syllables; a page bar falling
inside a syllable's notes is not applied but listed, for an eye check). Mass helper C, 3 Dec 2026."""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heads as H
BARS = (',', ';', ':', '::')
spec, path = sys.argv[1], sys.argv[2]
got = []
for ps in spec.split(','):
    pp, si = map(int, ps.split(':')); hs, s = H.letters(pp, si)
    notes = [(x, l) for x, l in hs if l not in BARS]
    x0 = notes[0][0] if notes else 0; xl = notes[-1][0] if notes else 0
    hs = [(x, l) for x, l in hs if x > x0 + s * 0.7]
    hs = [(x, l) for x, l in hs if not (l in BARS and x > xl and l != '::' and x > 2100)]
    got += [(l, '%d:%d@%d' % (pp, si, x)) for x, l in hs]
a = [l for l, w in got]
src = open(path, encoding='utf8').read(); head, body = src.split('%%', 1)
# gabc tokens: syllable groups and their notes
toks = []   # (start, end, text, notes list, isbar)
for m in re.finditer(r'([^()]*?)\(([^)]*)\)', body):
    g = m.group(2); g2 = re.sub(r'\[[^\]]*\]', '', g)
    if re.match(r'^[cf]b?[1-4]$', g): toks.append(('clef', m)); continue
    if g2.strip() in (';', ':', '::', ',') or re.match(r'^;[1-6]$', g2.strip()): toks.append(('bar', m)); continue
    toks.append(('syl', m))
want = []; owner = []   # owner[k] = (tok index, note index within it, n notes)
for ti, (k, m) in enumerate(toks):
    if k == 'syl':
        ns = re.findall(r'[a-mA-M]', re.sub(r'\[[^\]]*\]', '', m.group(2)))
        for i, n in enumerate(ns): want.append(n.lower()); owner.append((ti, i, len(ns)))
    elif k == 'bar':
        g = m.group(2).strip(); want.append('::' if g == '::' else g[0]); owner.append((ti, -1, 0))
ops = H.align(a, want)
ins = {}; drop = set(); chg = {}; rep = []
for op, i1, i2, j1, j2 in ops:
    if op == 'equal': continue
    pa = a[i1:i2]; wa = want[j1:j2]
    pb = [x for x in pa if x in BARS]; wb = [(j, want[j]) for j in range(j1, j2) if want[j] in BARS]
    if op == 'replace' and len(pa) == 1 and len(wa) == 1 and pa[0] in BARS and wa[0] in BARS:
        chg[j1] = pa[0]; rep.append('change %s -> %s at %s  [%s]' % (wa[0], pa[0], got[i1][1], toks[owner[j1][0]][1].group(0).strip())); continue
    if pb and not wb:
        # page bar(s) before gabc note j1: is j1 the first note of a syllable?
        for x in pb:
            if j1 < len(owner) and owner[j1][1] in (0, -1) or j1 == len(owner):
                ins.setdefault(j1, x); rep.append('insert %s before %s at %s' % (x, toks[owner[j1][0]][1].group(0).strip() if j1 < len(owner) else 'end', got[i1][1]))
            else:
                rep.append('NOT APPLIED: page %s inside %s at %s' % (x, toks[owner[j1][0]][1].group(0).strip(), got[i1][1]))
    elif wb and not pb:
        for j, b in wb: rep.append('gabc bar %s not on the page (kept) before %s' % (b, toks[owner[j + 1][0]][1].group(0).strip() if j + 1 < len(owner) else 'end'))
    elif pb and wb:
        rep.append('CHECK: page %s | gabc %s near %s' % (' '.join(pa), ' '.join(wa), got[i1][1]))
# rebuild body
out = []; last = 0; insert_at_tok = {}
for j, x in ins.items():
    ti = owner[j][0] if j < len(owner) else len(toks)
    insert_at_tok[ti] = x
bar_of = {owner[j][0]: v for j, v in chg.items()}
for ti, (k, m) in enumerate(toks):
    out.append(body[last:m.start()]); last = m.end()
    if ti in insert_at_tok and toks[ti - 1][0] != 'bar': out.append(' (%s) ' % insert_at_tok[ti])
    if ti in bar_of: out.append('%s(%s)' % (m.group(1), bar_of[ti]))
    else: out.append(m.group(0))
out.append(body[last:])
nb = re.sub(r' {2,}', ' ', ''.join(out))
sys.stdout.write(head + '%%' + nb)
sys.stderr.write('\n'.join(rep) + '\n')
