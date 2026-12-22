#!/usr/bin/env python3
"""The psalter corrections of both Offices (22 Dec 2026, revps), put into a tree:   python3 /tmp/qc/out/revps/apply.py TREE
Safe to run again (a second run changes nothing), also after other work has rebuilt days in TREE. It
 1. writes the corrections into the sources: tools/b09/fix/psalter_words09.json (new; applied by psalter09.py and acc09.py), finish09.py, build.py, tools/office/after.sh;
    tools/office/b24/fix/psalter_words2.json (rows appended; applied by psalter_fix.py) and tools/office/fix24.py (FIX);
 2. runs those tools on the data of TREE: psalter09.py --words, acc09.py, psalter_fix.py, fix24.py.
Then: python3 /tmp/qc/out/revps/proof.py BASE_TREE TREE"""
import json, os, subprocess, sys
T = os.path.abspath(sys.argv[1]); SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src'); P = lambda *a: os.path.join(T, *a)
rd = lambda f: open(f, encoding='utf-8').read()
def wr(f, s):
    if not os.path.exists(f) or rd(f) != s: open(f, 'w', encoding='utf-8').write(s); print('written', os.path.relpath(f, T))
def patch(f, pairs):
    s = rd(P(f))
    for a, b in pairs:
        if b in s: continue
        if s.count(a) != 1: raise SystemExit('%s: the place to change is there %d times: %r' % (f, s.count(a), a[:90]))
        s = s.replace(a, b)
    wr(P(f), s)
# ---- 1909
wr(P('tools/b09/fix/psalter_words09.json'), rd(os.path.join(SRC, 'psalter_words09.json')))
patch('tools/b09/psalter09.py', [
 ("#   python3 tools/b09/psalter09.py READINGS [--write] [-v]        (READINGS: the folder with breviarium_1909_v1 and _v2)\n",
  "#   python3 tools/b09/psalter09.py READINGS [--write] [-v]        (READINGS: the folder with breviarium_1909_v1 and _v2)\n"
  "#   python3 tools/b09/psalter09.py --words                        (only the last step: the words settled on the page images, fix/psalter_words09.json)\n"),
 ("def main():\n    d = sys.argv[1]; write = '--write' in sys.argv",
  "def words():\n"
  "    \"\"\"the words, stops and flexes settled on the page images of both volumes, each with its pages: fix/psalter_words09.json, [text, line from 0, reading, what the page\n"
  "    prints, pages, (note)], as psalter_fix.py does for 1924; it changes nothing when the text is already right\"\"\"\n"
  "    S = {}; n = same = 0; D = R + '/data/office1909/psalter/%s.json'\n"
  "    for k, i, a, b, *_ in json.load(open(R + '/tools/b09/fix/psalter_words09.json', encoding='utf-8'))['psalter']:\n"
  "        s = k[:2]; J = S.setdefault(s, None) or json.load(open(D % s, encoding='utf-8')); S[s] = J; L = J[k].split('\\n'); v = L[i]\n"
  "        if a in v and not (b in v and a in b): L[i] = v.replace(a, b, 1); J[k] = '\\n'.join(L); n += 1\n"
  "        elif b in v: same += 1\n"
  "        else: raise SystemExit('%s line %d: %r not found in %r' % (k, i, a, v))\n"
  "    if n:\n"
  "        for s, J in S.items(): json.dump(J, open(D % s, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))\n"
  "    print('psalter09: %d words set right from the page, %d right already' % (n, same))\n"
  "def main():\n    if '--words' in sys.argv: return words()\n    d = sys.argv[1]; write = '--write' in sys.argv"),
 ("    print(dict(S))\n    if verb:\n", "    print(dict(S))\n    if write: words()\n    if verb:\n"),
])
patch('tools/b09/acc09.py', [
 ("reading often dropped them); it does not in headings and rubrics, nor in the Constitutions: a line is touched only when more of its long words bear an accent than do not.\"\"\"\n",
  "reading often dropped them); it does not in headings and rubrics, nor in the Constitutions: a line is touched only when more of its long words bear an accent than do not.\n"
  "The phrases of the texts said every day (Te Deum, Glória Patri, the Invitatory ...) are in 'texts' of fix/psalter_words09.json, with their pages.\n"
  "  python3 tools/b09/acc09.py     the exact phrases put into the finished days (tools/office/after.sh 1909; a second run changes nothing)\"\"\"\n"),
 ("import json, os, re\n", "import glob, hashlib, json, os, re\n"),
 ("WORDS = [(a, b) for a, b, *_ in _R.get('_words', []) if a];", "WORDS = [(a, b) for a, b, *_ in _R.get('_words', []) + json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fix', 'psalter_words09.json'), encoding='utf-8'))['texts'] if a];"),
 ("    return '\\n'.join(_line(x) for x in t.split('\\n')) if _RX else t\n",
  "    return '\\n'.join(_line(x) for x in t.split('\\n')) if _RX else t\n"
  "def main():\n"
  "    base = os.environ.get('D9') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'office1909'); cp = base + '/common.json'\n"
  "    C = json.load(open(cp, encoding='utf-8')); new = {}; use = set(); n = days = 0; done = {}      # new: {id that stood in common.json: the id now}\n"
  "    for f in sorted(glob.glob(base + '/20??/*.json')):\n"
  "        d = json.load(open(f, encoding='utf-8')); B = d.get('b') or {}; ch = {}\n"
  "        for rows in d['h'].values():\n"
  "            for r in rows:\n"
  "                a = B.get(r[0]) or C.get(r[0], ''); w = done.get(a)\n"
  "                if w is None:\n"
  "                    w = a\n"
  "                    for x, y in WORDS: w = w.replace(x, y) if x in w else w\n"
  "                    done[a] = w\n"
  "                if w != a:\n"
  "                    i = hashlib.sha1(w.encode('utf-8')).hexdigest()[:10]; ch[r[0]] = i; n += 1\n"
  "                    if r[0] not in B: new[r[0]] = i; C[i] = w\n"
  "                    else: B[i] = w\n"
  "                    if len(r) > 1 and r[1] == r[0]: r[1] = i\n"
  "                    r[0] = i\n"
  "        ids = {x for rows in d['h'].values() for r in rows for x in r if x}; use |= ids\n"
  "        if ch:\n"
  "            for k in ch:\n"
  "                if k in B and k not in ids: del B[k]\n"
  "            days += 1; json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))\n"
  "    if new:\n"
  "        for k in new:\n"
  "            if k not in use: C.pop(k, None)\n"
  "        json.dump(C, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))\n"
  "    print('acc09: %d pieces, %d days' % (n, days))\n"
  "if __name__ == '__main__': main()\n"),
])
patch('tools/b09/finish09.py', [
 ("        b = re.sub(r'(Spirítui) sancto\\b', r'\\1 Sancto', b)\n", "        b = re.sub(r'(Spirítui) Sancto\\b', r'\\1 sancto', b)      # so the book prints it everywhere (fix/psalter_words09.json)\n"),
 ("or re.match(r'^<r>℟\\.</r> ?Sicut erat[^*]* \\* ', b): b = re.sub(", "or re.match(r'^<r>℟\\.</r> ?Sicut erat[^*]* \\* ', b) or re.match(r'^<r>℣\\.</r> ?Glória Patri[^*]*\\. Sicut erat', b): b = re.sub("),      # the Glória Patri of the Invitatory, which has no asterisks
 ("F.from_cue = from_cue\n", "F.from_cue = from_cue\nF.GLORIA = (F.GLORIA[0].replace('Spirítui Sancto', 'Spirítui sancto'), F.GLORIA[1])      # a small s in the Breviary of 1909 (vol. 1 pp. 1, 2, 17, 148)\n"),
])
patch('tools/b09/build.py', [
 ("}.get(k_, 'Veníte, exsultémus Dómino, jubilémus Deo salutári nostro: præoccupémus", "}.get(k_, 'Veníte, exsultémus Dómino: jubilémus Deo salutári nostro: præoccupémus"),
 ("manus ejus: <n>(genuflectitur)</n> veníte, adorémus, et procidámus ante Deum: plorémus coram Dómino, qui fecit nos: quia ipse", "manus ejus: <n>(genuflectitur)</n> veníte adorémus, et procidámus ante Deum: plorémus coram Dómino, qui fecit nos: quia ipse"),
 ("GP = {'la': '<r>℣.</r> Glória Patri, et Fílio, * et Spirítui Sancto.\\n", "GP = {'la': '<r>℣.</r> Glória Patri, et Fílio, * et Spirítui sancto.\\n"),
 ("    else: out += [GP['la'].split('\\n')[0] + ' ' + GP['la'].split('\\n')[1].replace('<r>℟.</r> ', ''),", "    else: out += [GP['la'].split('\\n')[0].replace(' * ', ' ') + ' ' + GP['la'].split('\\n')[1].replace('<r>℟.</r> ', '').replace(' * ', ' '),      # no asterisks here (vol. 1 p. 2, pdf 88)\n                 "),
])
patch('tools/office/after.sh', [
 ("[ \"$1\" = 1909 ] && python3 tools/b09/en09.py\n", "[ \"$1\" = 1909 ] && python3 tools/b09/acc09.py && python3 tools/b09/en09.py      # acc09: the words of the texts said every day, as the page of 1909 has them\n"),
])
# ---- 1954 (Breviary of 1924)
f = P('tools/office/b24/fix/psalter_words2.json'); W = json.loads(rd(f)); have = {(x[0], x[1], x[2], x[3]) for x in W}
W += [x for x in json.loads(rd(os.path.join(SRC, 'words24.json'))) if (x[0], x[1], x[2], x[3]) not in have]; wr(f, json.dumps(W, ensure_ascii=False, indent=0))
FIX = rd(os.path.join(SRC, 'fix24_rows.txt')); a = "quæ in fine Horarum dici', \"the reader's slip corrected: a word divided at the line end (p. 1749)\"),\n"
patch('tools/office/fix24.py', [(a, a + FIX)])
def run(*c):
    e = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); r = subprocess.run(['nice', 'python3'] + list(c), cwd=T, env=e, capture_output=True, text=True)
    print('$', ' '.join(c)); print('\n'.join('   ' + l for l in (r.stdout + r.stderr).strip().split('\n')[-6:]))
    if r.returncode: raise SystemExit('failed: ' + ' '.join(c))
run('tools/b09/psalter09.py', '--words'); run('tools/b09/acc09.py'); run('tools/office/b24/psalter_fix.py'); run('tools/office/fix24.py')
