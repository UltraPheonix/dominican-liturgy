#!/usr/bin/env python3
"""proof.py WORKTREE : after posture.py, the data of both Offices against the HEAD of that worktree. Allowed to differ, and nothing else:
 (1) direction lines: <n>...</n> ending with a paragraph number of the Cæremoniale ⟨n⟩, and the old English note "In choir (Cæremoniale ...";
 (2) at the end of Compline, the flags and the order (not the words) of the Benedictio super vos / super nos and of its two rubrics;
 (3) the lines that posture.py has always supplied from the book, when a builder left them out, exactly in its own words (PN, CR, ENE, SOLUS, "A Septuagesima").
Exit 0 only if every day, every Hour, Latin and English, passes."""
import collections, difflib, glob, importlib.util, json, os, re, subprocess, sys
W = os.path.abspath(sys.argv[1]); sp = importlib.util.spec_from_file_location('po', W + '/tools/office/posture.py'); po = importlib.util.module_from_spec(sp); sys.dont_write_bytecode = True; sp.loader.exec_module(po)
OWN = re.compile(r'^⟦[acfn]+⟧<n>.*⟨\w+⟩</n>$'); OLD = re.compile(r'^⟦\w*⟧<n>In choir \(Cæremoniale'); BARE = re.compile(r'^⟦c⟧<n>(?:Prælatus|Chorus):</n>$')
GIVEN = {po.PN, po.CR, *po.ENE, *[tuple(x % y for x, y in zip(po.SOLUS, z)) for z in (('Completorium', 'Compline'), ('Primam, vel Completorium', 'Prime, or Compline'))]}
src = open(W + '/tools/office/posture.py', encoding='utf-8').read(); m = re.search(r"\('(⟦f⟧<n>A Septuagesima vero usque[^']*)', '([^']*)'\)", src); GIVEN.add((m.group(1), m.group(2)))
BL = re.compile(r'^(?:Benedictio\. Benedíctio Dei|Deinde detur Benedictio hoc modo|Si sit alius, omisso super vos)')
git = lambda *a: subprocess.run(['git', '-C', W, *a], check=True, capture_output=True).stdout
def head(paths):
    p = subprocess.run(['git', '-C', W, 'cat-file', '--batch'], input=''.join('HEAD:%s\n' % x for x in paths).encode(), check=True, capture_output=True).stdout; i = 0
    for x in paths:
        j = p.index(b'\n', i); n = int(p[i:j].split()[2]); yield x, p[j + 1:j + 1 + n]; i = j + 2 + n
def cells(d, C, miss=None):          # a piece named in a row but not in the data is '' (as posture.py and the page take it), and counted
    b = d.get('b') or {}
    def g(x):
        if x in b or x in C: return b[x] if x in b else C[x]
        if miss is not None: miss.append(x)
        return ''
    return {h: [(r[0], g(r[0]).split('\n'), (g(r[1]) if len(r) > 1 and r[1] else g(r[0])).split('\n')) for r in rows] for h, rows in d['h'].items()}
def core(X, given):
    """(the lines that must be the same, the lines of the blessing without flags, counts of the lines left out)"""
    out, bl, n, bad = [], collections.Counter(), collections.Counter(), []
    for _, a, e in X:
        if len(a) != len(e): bad.append('Latin %d lines, English %d: %s' % (len(a), len(e), a[0][:60])); e = (e + [''] * len(a))[:len(a)]
        for x, y in zip(a, e):
            if OWN.match(x): n['directions'] += 1; bad += [] if OWN.match(y) else ['no number in the English: ' + x[:80]]; continue
            if OLD.match(x): n['old English notes'] += 1; continue
            if BARE.match(x): continue
            if (x, y) in GIVEN: given[po.plain(x)[:45]] += 1; continue
            if BL.match(po.plain(x)): bl[(re.sub(r'^⟦\w*⟧', '', x), re.sub(r'^⟦\w*⟧', '', y))] += 1; continue
            out.append((x, y))
    return out, bl, n, bad
fail = 0
for rite, base in (('1954', 'data/office'), ('1909', 'data/office1909')):
    F = sorted(x for x in git('ls-tree', '-r', '--name-only', 'HEAD', base).decode().split('\n') if re.search(r'/20\d\d/[\d-]+\.json$', x)); now = sorted(os.path.relpath(x, W) for x in glob.glob(W + '/' + base + '/20??/*.json'))
    C0 = json.loads(git('show', 'HEAD:%s/common.json' % base)) if rite == '1909' else {}; C1 = json.load(open('%s/%s/common.json' % (W, base), encoding='utf-8')) if rite == '1909' else {}
    ms0, ms1 = [], []; T = collections.Counter(); T0 = collections.Counter(); g0, g1 = collections.Counter(), collections.Counter(); wrong = []
    if F != now: wrong.append('the list of day files is not the same')
    for x, raw in head(F):
        o = json.loads(raw); w = json.load(open(W + '/' + x, encoding='utf-8')); day = x[-15:-5]
        if {k: v for k, v in o.items() if k not in ('h', 'b', 'k')} != {k: v for k, v in w.items() if k not in ('h', 'b', 'k')} or list(o['h']) != list(w['h']): wrong.append(day + ': something beside the Hours changed'); continue
        m0, m1 = [], []; X0, X1 = cells(o, C0, m0), cells(w, C1, m1); ms0 += m0; ms1 += m1; wrong += [day + ': a piece is missing that HEAD has'] if len(m1) > len(m0) else []
        for h in X0:
            a, b0, n0, q0 = core(X0[h], g0); b, b1, n1, q1 = core(X1[h], g1); T0 += n0; T += n1
            if a != b: wrong.append('%s %s: ' % (day, h) + ' // '.join(l[:110] for l in list(difflib.unified_diff(['%s | %s' % z for z in a], ['%s | %s' % z for z in b], lineterm='', n=0))[3:7]))
            if b0 != b1: wrong.append('%s %s: the words of the blessing' % (day, h))
            wrong += ['%s %s: %s' % (day, h, z) for z in q1 if z not in q0]
            if rite == '1954' and len(X0[h]) == len(X1[h]):          # the sources under the pieces go with them
                wrong += ['%s %s: source of a piece lost' % (day, h) for r0, r1 in zip(X0[h], X1[h]) if (o.get('k') or {}).get(r0[0]) != (w.get('k') or {}).get(r1[0]) and o.get('fin')]
    print('%s: %d days; direction lines %d -> %d; old English notes %d -> %d; lines given from the book: %s' % (rite, len(F), T0['directions'], T['directions'], T0['old English notes'], T['old English notes'], ', '.join('%s %+d' % (k, g1[k] - g0[k]) for k in sorted(g1 | g0) if g1[k] != g0[k]) or 'none new'))
    if ms0 or ms1: print('   pieces named but not in the data (empty on the page): HEAD %d, now %d' % (len(ms0), len(ms1)))
    print('   other lines changed: %d' % len(wrong)); [print('     ', z[:400]) for z in wrong[:15]]; fail += len(wrong)
sys.exit(1 if fail else 0)
