#!/usr/bin/env python3
"""pieces.json (noct.py) -> nocturnale.json, in the form of tools/gregobase/gb_op.json, for match_offices.py.
  python3 build.py DIR           (--add: the file is kept, and only what is new in DIR is added to it)
The short intonations before the psalms are left out (the whole antiphon stands after the psalm); the cue "Veníte" after an
invitatory too; the mode of an antiphon is that printed with its intonation. * = where the responsory is repeated from (the
book's dagger); the book's own * (end of the intonation) is kept only in the invitatory, where it divides the two halves."""
import json, sys, re, os, collections
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..')); import match_offices as mo
ROM = {'I': '1', 'II': '2', 'III': '3', 'IV': '4', 'V': '5', 'VI': '6', 'VII': '7', 'VIII': '8'}
A = json.load(open(sys.argv[1] + '/pieces.json')); out = []; last = ''; seen = collections.Counter(); drop = []
# The leaflet "Invitatoria in Dominicis" (2003), p. 7: the antiphon goes on "et benedíctus fructus ventris tui"; the Breviary of 1924 (psalter, Sunday at
# Matins, in Advent) ends it at "muliéres", where the melody stands on its final: the notes are the leaflet's own, up to that word.
CUT = {('inv', 7): ('res,(e)(,) et(f) be(e)ne(d)díc(ef)tus(f) fruc(i)tus(ef) ven(hf)tris(g) tu(e)i.(e)', 'res.(e)')}
# the place of the Saint's name (pp. 105, 152, 156 of the Commons: "N. * * *", a star for each further syllable), set by hand
FIX = {('comm', 105): ('o(g/f/ghf/ef/f)', 'o(g) <i>N.</i>(f/ghf/ef/f)'), ('comm', 156): ('tæ.(f/ghf/gh/gf/f)', 'tæ(f) <i>N.</i>(ghf/gh/gf/f)'), ('comm', 152): ('tæ(gfghg/fED/efd) <i>T. P.</i> (cd/d) (::)', 'tæ(gfghg) <i>N.</i>(fED/efd/cd/d) (::) <i>T. P.</i>')}
for a in A:
    l = a['label']; m = re.search(r'\b(VIII|VII|VI|IV|V|III|II|I)\b\.?\s*([a-g])?\s*$', l); md = ROM[m.group(1)] if m else ''
    if not m and re.search(r'Modo ', l): md = ROM.get(re.search(r'Modo\s+([IV]+)', l).group(1), '') if re.search(r'Modo\s+([IV]+)', l) else ''
    g = re.sub(r'([Cc])œ(?=l|\([^)]*\)l)', r'\1æ', a['gabc']); bare = re.sub(r'\([^)]*\)', '', g)
    euo = re.search(r' E\([^)]*\) ?U\(', g)
    if re.search(r'Ant\b|Ant\.', l) and md: last = md
    op = 'hy' if 'Hymn' in l else 're' if 'Resp' in l else 'in' if re.search('Invit', l) else 'an'
    if euo:
        g = g[:euo.start()].strip()
        if op != 'an': drop.append((a['page'], l)); continue
        if not re.search(r'Anti', l): op = 'ain'                               # the intonation only, unless the piece is whole (checked below)
    if re.search(r'Anti-? ?phona', l) and not md: md = last
    g = re.sub(r'\s*<i>(?!T\. P)[^<]*</i>\s*', ' ', g).strip()
    if (a['book'], a['page']) in CUT: g = g.replace(*CUT[a['book'], a['page']])
    if op == 'in':
        g = re.sub(r'\(::\)\s*(?:\([a-m]x\)\s*)?Ve\([^)]*\)ní\([^)]*\)te\.\([^)]*\)\s*\(::\).*$', '(::)', g); g = re.sub(r'\(::\)\(ix\).*$', '(::)', g)
    if op == 'in': g = re.sub(r'(?:\s*\([a-m]x\))?\s*Ve\([^)]*\)ní\([^)]*\)te\.?\([^)]*\)(?:\([^)]*\))*\s*$', '', g)
    if op in ('an', 'ain'): g = re.sub(r'\s*[*†‡¶]\s*', ' ', g)
    if op == 'hy': g = re.sub(r'\s*[*†‡¶]\s*', ' ', g)
    if op == 're': g = re.sub(r'\s*\*\s*', ' ', g); g = re.sub(r'[†‡¶]', '*', g)
    if op != 'hy': g = re.sub(r'\((::|:|;|,)\)\s*\*', r'*(\1)', g); g = re.sub(r'\)\s*\*\s(?!\()', ') *() ', g); g = re.sub(r'\*\((::|:|;|,)\)(?=\S)', r'*(\1) ', g)
    if op == 'in' and (a['book'], a['page']) in FIX:
        f = FIX[a['book'], a['page']]; g = re.sub(r'(?:\s*[*†]\s*(?:\(\))?){2,}', ' ', g); g = re.sub(r'\)\(::\)', ') (::)', re.sub(r'  +', ' ', g)); n = g.count(f[0]); g = g.replace(f[0], f[1])
        g = re.sub(r'\s*\*?\s*\(::\)\s*[*†]*(?:\(\))?\s*N\.,?\s*$', ' (::)', g); g = g.replace('<i>T. P.</i> N., Al(', '<i>T. P.</i> Al(').replace('<i>T. P.</i> <i>T. P.</i>', '<i>T. P.</i>')
        if n != 1: raise SystemExit('FIX %s %d: %s' % (a['book'], a['page'], g))
    g = re.sub(r'<sp>V/</sp>\.\s*', ' <sp>V/</sp>. ', g); g = re.sub(r'  +', ' ', g)
    g = re.sub(r'(?:[*†]\s*(?:\(\))?\s*){2,}', ' ', g); g = re.sub(r'\bN\.,?\(', '<i>N.</i>(', g)
    g = re.sub(r'\)\((?=(?:::|:|;|,)\))', ') (', g)                     # a bar is a word of its own
    seen[(a['book'], a['page'])] += 1
    inc = re.sub(r'<[^>]*>|[*{}]', '', re.sub(r'\([^)]*\)', '', g)); inc = re.sub(r'\s+', ' ', inc).strip()[:40]
    out.append({'id': 'N%s%d%s' % (a['book'][0], a['page'], 'abcdefgh'[seen[(a['book'], a['page'])] - 1]), 'inc': inc, 'op': {'in': 'an', 'ain': 'ain'}.get(op, op), 'mode': md, 'src': 'NOP', 'book': 'Invitatoria in Dominicis O.P. (Sandhofe 2003)' if a['book'] == 'inv' else 'Nocturnale O.P. (Sandhofe 2004)', 'page': '%s %d' % (a['book'], a['page']), 'gabc': g, **({'inv': 1} if op == 'in' else {}), **({'doubt': a['doubt']} if a['doubt'] else {})})
full = {mo.Y(mo.noTP(x['gabc'])) for x in out if x['op'] == 'an'}
for x in out:
    if x['op'] == 'ain':
        k = mo.Y(mo.noTP(x['gabc'])); x['op'] = 'cue' if any(q.startswith(k) and q != k for q in full) or len(k) < 14 else 'an'
out = [x for x in out if x['op'] != 'cue']
if '--add' in sys.argv:
    old = json.load(open(H + '/nocturnale.json')); ids = {x['id'] for x in old}; out = old + [x for x in out if x['id'] not in ids]
json.dump(out, open(H + '/nocturnale.json', 'w'), ensure_ascii=False, indent=0); print(len(out), collections.Counter((x['op'], bool(x['mode'])) for x in out), drop[:5])
