"""Test of the words: the GregoBase pieces from the 1862 Antiphonarium, read with omr_words.py, compared syllable by
syllable (same syllable, same notes on it). Writes omr_wcmp.json and prints the totals and the first differences."""
import json, re, difflib, unicodedata, sys, os
import pymupdf
import omr_words as OW

GB = json.load(open('jandel_gb.json'))


def norm(t):
    t = unicodedata.normalize('NFD', t.lower())
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    t = t.replace('æ', 'ae').replace('œ', 'oe').replace('j', 'i').replace('v', 'u')
    return re.sub(r'[^a-z]', '', t)


def gb_pairs(g):
    g = re.sub(r'\s[EeÆ]\([^)]*\)\s*u\([^)]*\)\s*o\([^)]*\)\s*u\([^)]*\)\s*a\([^)]*\)\s*e\.?\([^)]*\).*$', '', g)
    g = re.sub(r'<[^>]*>', '', g)
    out = []
    for syl, notes in re.findall(r'([^()]*)\(([^)]*)\)', g):
        if re.fullmatch(r'[cf]b?[1-4]', notes.strip()): continue
        n = re.sub(r'[a-mA-M][xy#]', '', notes); n = re.sub(r'\[[^\]]*\]', '', n)
        n = ''.join(c.lower() for c in n if c.lower() in 'abcdefghijklm')
        t = norm(syl)
        if t or n: out.append((t, n))
    return out


def our_pairs(res):
    out = []
    for st in res:
        for syl, notes in re.findall(r'([^()]*)\(([^)]*)\)', st['gabc']):
            if re.fullmatch(r'[cf]b?[1-4]|[,;:?]+', notes.strip()): continue
            t = norm(syl); n = re.sub(r'[a-m]x', '', notes.lower())
            if t or n: out.append((t, n))
    return out


docs = {'t1': pymupdf.open('../pdfs/antiphonarium_1862_t1.pdf')}
parts = {}
pieces = []
for x in GB:
    if x['source'] != 35 or not x['page'].isdigit(): continue
    want = gb_pairs(x['gabc'] or '')
    if len(want) < 4: continue
    i = int(x['page']) + 4
    for k in (i - 1, i, i + 1):
        if k not in parts: parts[k] = OW.page_parts('t1', k, docs['t1'])
    pieces.append((x, want, i))
configs = [('start', 0.0, d) for d in (None, (0.0, 1.0, 1.1), (0.15, 1.0, 1.1), (-0.15, 1.0, 1.1), (0.0, 3.0, 1.1), (0.0, 1.0, 0.8), (0.0, 0.3, 1.1))] if len(sys.argv) > 1 else [(OW.ANCHOR, OW.OFF, OW.DP)]
best = None
for (anc, off, gp) in configs:
    OW.ANCHOR, OW.OFF, OW.DP = anc, off, gp
    res = {k: (OW.join(P) if P else []) for k, P in parts.items()}
    rows = []; tot = [0, 0, 0]
    for x, want, i in pieces:
        have = []
        for k in (i - 1, i, i + 1): have += our_pairs(res[k])
        a = [t for t, n in have]; b = [t for t, n in want]
        m = difflib.SequenceMatcher(None, a, b, autojunk=False)
        same_t = same_n = 0; diffs = []
        for blk in m.get_matching_blocks():
            for q in range(blk.size):
                same_t += 1
                if have[blk.a + q][1] == want[blk.b + q][1]: same_n += 1
                else: diffs.append((want[blk.b + q][0], 'read', have[blk.a + q][1], 'book', want[blk.b + q][1]))
        rows.append({'page': x['page'], 'inc': x['incipit'], 'syl': len(want), 'found': same_t, 'notes_ok': same_n, 'diffs': diffs[:8]})
        tot[0] += len(want); tot[1] += same_t; tot[2] += same_n
    print(anc, off, gp, 'syllables', tot[0], 'found', tot[1], '(%.1f%%)' % (100.0 * tot[1] / tot[0]), 'right notes', tot[2], '(%.1f%% of found)' % (100.0 * tot[2] / max(1, tot[1])), flush=True)
    if not best or tot[2] > best[0]: best = (tot[2], anc, (off, gp), rows)
json.dump(best[3], open('omr_wcmp.json', 'w'), ensure_ascii=False)
print('best', best[1], best[2])
