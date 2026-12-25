"""take_fit.py [show]: what of fit.json goes into tools/office/o62/fit62.json {our line: the line as the book has it}.
Our line is the start; the book gives (1) the words that differ, where fit.py had no doubt and REJ does not name them (each has been looked at), (2) its stops, by the pairs in OK. Capitals, stars, brackets and the stop at the end of a line stay ours."""
import json, re, sys, os, difflib
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); TK = re.compile(r"[^\W\d_]+|<[^>]*>|⟦\w*⟧|\d+|[^\w\s]"); WD = re.compile(r'^[^\W\d_]+$')
OK = {(',', ''), ('', ','), (',', ':'), (':', ','), (';', ':'), (':', ';'), (';', ','), (',', ';'), (':', '!'), ('.', '!'), ('?', '!'), ('.', '?'), ('?', ','), ('?', ':'), ('.', ':'), ('', ':')}
REJ = re.compile(r'^(sólaque|Ioíadæ|misit|Hódie totum|Israelít\w+|diffúgit)$')   # the reader was wrong: seen on the page
REJ_DEL = re.compile(r'^(Dóminus|per|Pauli|péperit|misericórdiæ|Hevæ)$')   # (left out by the reader, but on the page)
def toks(t):
    """[(token, blank before it?)]"""
    return [(m[0], m.start() > 0 and t[m.start() - 1] in ' \n') for m in TK.finditer(t)]
def merge(l, z, words):
    A, B = toks(l), toks(z); a = [x[0].lower() if WD.match(x[0]) else x[0] for x in A]; b = [x[0].lower() if WD.match(x[0]) else x[0] for x in B]; out = []; log = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        p, q = A[i1:i2], B[j1:j2]
        if op == 'equal': out += p; continue
        wp, wq = [x[0] for x in p if WD.match(x[0])], [x[0] for x in q if WD.match(x[0])]
        if wp or wq:
            if [w.lower() for w in wp] == [w.lower() for w in wq] or not words or REJ.match(' '.join(wq)) or (not wq and REJ_DEL.match(' '.join(wp))) or any(x[0][0] in '<⟦*†()' for x in p + q): out += p; continue
            log.append((' '.join(wp), ' '.join(wq))); q2 = list(q)
            if q2 and WD.match(q2[0][0]) and p and WD.match(p[0][0]) and p[0][0][0].isupper(): q2[0] = (q2[0][0][0].upper() + q2[0][0][1:], q2[0][1])
            out += q2; continue
        sp, sq = ''.join(x[0] for x in p), ''.join(x[0] for x in q); end = i2 == len(A) or A[i2][0].startswith('<br')
        nx = next((x[0] for x in A[i2:] if WD.match(x[0])), ''); first = i1 <= 1
        if (sp, sq) == ('', ':') and not (i2 < len(A) and A[i2][0] == '*'): out += p; continue   # (a stop out of nowhere: only before the star)
        if (sp, sq) in OK and not (i2 == len(A)) and not (sq in ('?', '!') and (first or nx[:1].islower() and sp not in ('?', ':'))) and not (sq in ('.',) and nx[:1].islower()) and not (sp == '.' and sq == ':' and not end): out += q; continue
        out += p
    s = ''
    for t, blank in out: s += (' ' if blank and s and not (re.match(r'^[,.;:!?]$', t)) else '') + t
    return s, log
def main():
    J = json.load(open('/tmp/w62/fit.json')); p = R + '/fit62.json'; D = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}; n = 0; L = []
    for l, (z, pg, note) in J.items():
        if '|' in l and 0: continue
        m, log = merge(l, z, not note)
        if m != l: D[l] = m; n += 1
        for x in log: L.append((pg, l[:40], x))
    json.dump(D, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True); print(n, 'lines taken,', len(D), 'in all;', len(L), 'words')
    if 'show' in sys.argv: [print('  ', *x) for x in L]
if __name__ == '__main__': main()
