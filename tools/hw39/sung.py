"""Holy Week on the page (Joseph, 25 Dec 2026: "Clean up all of Holy Week"): nothing is said twice.
mark(blocks, gabc_dir): words that stand under the notes are not printed again beside them, and a chant is not named by the
words it begins with, or by the name printed just above it. Only marks are set (js/app.js reads them); no text is taken out:
  s=1  a line whose Latin is all in the score before it (its English stays); s=2, 3 ... in the one, two ... scores that follow it: the page puts the English under them
  q=1  a chant whose label says what the line above it, or its own first words, say already"""
import difflib, os, re, unicodedata
def fold(t):
    t = t.lower().replace('ǽ', 'ae').replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i')
    return re.sub('[^a-z]', '', unicodedata.normalize('NFD', t))
_c = {}
def sung(d, i):
    if i not in _c:
        p = os.path.join(d, i + '.gabc')
        if not os.path.exists(p): _c[i] = ''
        else:
            b = open(p, encoding='utf-8').read().partition('%%')[2]
            b = re.sub(r"<sp>'?(ae|oe)</sp>", r'\1', b); b = re.sub(r'<v>.*?</v>|<sp>.*?</sp>', '', b, flags=re.S)
            _c[i] = fold(re.sub(r'<[^>]+>', '', re.sub(r'\([^)]*\)', '', b)))
    return _c[i]
INI = re.compile(r'\{(?:✠\s*)?([A-Z])\}(?=[a-zæœáéíóúǽ])')
def chunks(la):                   # the words of a line; what is printed in red (titles, ℣., chapters) is not sung
    t = INI.sub(r'\1', la).replace('^', '')
    return [x for x in re.sub(r'\{[^}]*\}', '\0', re.sub(r'[℣℟]\.?|✠', ' ', t)).split('\0') if fold(x)]
def near(c, S):                   # the words of a line in a score, but for a letter here and there; what differs is given back
    if c in S: return []
    if len(c) < 40: return None
    k = S.find(c[:12]); a = max(0, k) if k >= 0 else 0
    sm = difflib.SequenceMatcher(None, c, S[a:a + len(c) + 60] if k >= 0 else S, autojunk=False)
    m = sum(x.size for x in sm.get_matching_blocks() if x.size > 3)
    if len(c) - m > max(3, .02 * len(c)): return None
    return [(c[max(0, i1 - 6):i2 + 6], sm.b[max(0, j1 - 6):j2 + 6]) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != 'equal' and not (op == 'insert' and (i1 == 0 or i1 == len(c)))]
def body(d, i): return open(os.path.join(d, i + '.gabc'), encoding='utf-8').read()
def heads(B, d):                 # "Oratio" printed between the chant that begins with Orémus and the words of the prayer: the title goes above the chant
    for i in range(1, len(B) - 1):
        if B[i]['t'] != 'L' or not re.match(r'(Orat|Postc|Secret)', B[i]['la']) or B[i + 1]['t'] != 'T': continue
        j = i - 1
        while j >= 0 and B[j]['t'] == 'T' and len(fold(B[j]['la'])) < 40: j -= 1
        c = ''.join(fold(x) for x in chunks(B[i + 1]['la']))
        if j >= 0 and j < i and B[j]['t'] == 'G' and near(c, sung(d, B[j]['id'])) is not None: B.insert(j, B.pop(i))
def mark(B, d, parts=None, log=None):
    n = 0; heads(B, d)
    at = lambda b: b.get('id') if b['t'] == 'G' else (((parts or {}).get(b['p']) or [])[b['i']:b['i'] + 1] or [None])[0] if b['t'] == 'C' else None
    for i, b in enumerate(B):
        if b.get('blocks'): n += mark(b['blocks'], d, parts, log)
    for i, b in enumerate(B):
        if b['t'] != 'T' or b.get('pp'): continue
        # the scores that stand next to this line, with nothing but other lines between
        ids = []
        for st in (1, -1):
            j, met = i + st, False
            while 0 <= j < len(B) and B[j]['t'] in ('TGC' if st == 1 or met else 'TGCRL'):      # (back over a rubric or a title: the prayer that the chant above went on with)
                g = at(B[j])
                if g: ids.append((g, B[j]['t'])); met = True
                elif met and B[j]['t'] == 'T': break
                j += st
        if not ids: continue
        c = chunks(b['la']); got = {}
        ok = bool(c)
        names = [fold(B[k]['la']) for k in range(i + 1, min(i + 4, len(B))) if B[k]['t'] == 'F']      # (an antiphon and its psalm, by its first words: the psalm follows under its name)
        def find(x):              # whole, or sentence by sentence (a line may stand over two scores, or end with the words it began with)
            if any(n.startswith(('psalm', 'cantic')) and fold(x) in n for n in names): return []
            for g, t in ids:
                r = near(fold(x), sung(d, g))
                if r is not None: return [(g, t, r)]
            P = [y for y in re.split(r'(?<=[.:;?!])\s', x) if fold(y) not in ('', 'n')]
            if len(P) < 2: return None
            H = [find(y) for y in P]
            return None if any(h is None for h in H) else [z for h in H for z in h]
        for x in c:
            hit = find(x)
            if hit is None: ok = False; break
            for g, t, r in hit:
                got[g] = t
                if r and log is not None: log.append((g, r))
        if ok and '✠' in b['la'] and not b['la'].startswith('{✠ S}') and not any(re.search('✠|<v>.gr', body(d, g)) for g in got): ok = False
        if ok:
            b['s'] = 1; n += 1
            nx = []                    # the chants that follow at once and give these words: the English then stands under the last of them (s = 1 + how many)
            for k in range(i + 1, len(B)):
                if B[k]['t'] not in 'GC': break
                nx.append(at(B[k]))
            if got and all(g in nx for g in got): b['s'] = 2 + max(nx.index(g) for g in got)
            cs = [g for g, t in got.items() if t == 'C']
            if cs: b['cid'] = cs[0]
    for i, b in enumerate(B):
        if b['t'] != 'G' or not b.get('n') or not b.get('id'): continue
        S = sung(d, b['id']); j = i - 1
        while j >= 0 and B[j].get('s') and not re.search(r'\{[^}]*[a-z]{2}', INI.sub(r'\1', B[j]['la'])): j -= 1
        up = B[j] if j >= 0 else None          # what stands above the chant once those lines are gone
        core = re.sub(r'\s*\((?:Processionarium|Proc\.|Missale|Graduale|Triduum)[^)]*\)\s*$', '', b['n'])
        core = re.split(r' · in (?:the|tono) ', core)[0]
        w = fold(re.sub(r'…|\.\.\.', '', core.split(' … ')[0]))
        ps = [fold(p) for p in re.split(r' · | … |[℣℟]\.', core) if fold(p)]
        if (up and (up['t'] == 'L' or up.get('s'))) or (w and w in S) or (ps and all(p in S or p in ('oratio', 'praefatio', 'preces') for p in ps)): b['q'] = 1; n += 1
    for i, b in enumerate(B[:-1]):          # "Secunda et tertia Oratio, pag. 63" over the prayers themselves
        if b['t'] == 'R' and B[i + 1]['t'] == 'F' and re.match(r'^[^*]{0,60}, pag\. \d+$', b['la']) and fold(b['la'].split(', pag')[0]) == fold(B[i + 1]['la']): b['q'] = 1; n += 1
    return n
