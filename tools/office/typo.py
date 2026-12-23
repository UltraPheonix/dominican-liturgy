#!/usr/bin/env python3
"""typo.py 1909|1954: one typography for the whole Office (TODO "Machine texts: same typography as the texts read by eye"). The last step of after.sh; a second run changes nothing.
 - no space before : ; ? !  (the books of 1890 and 1909 print a thin space there; the texts read by eye never had it)
 - ae, oe -> æ, œ in the Latin (the slips of the Martyrology and the Constitutions were typed without the ligature), but not in the names and Greek words of KEEP
No letter, accent or word is changed otherwise."""
import glob, hashlib, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
KEEP = re.compile(r'(?i)^(?:isra[eëé]|m[ií]cha[eë]|r[aá]pha[eë]|noe$|noes?$|g[eé]lboe|jo[eë]l|ch[oó]sroe|nath[aá]na[eë]|mav[ií]a[eë]|math[uú]sa[eë]|isma[eë]|chloe|zoe|[aá]loe|aes$|a[eé]r(?!arii)|s[ií]roe|vaoz|co[eé](?!met|p[eéit])[gmrtpquxvdúu]|coel[eé]ct|coen[aá]c|intro[eéií]|incho[eé]|po[eé][mts]|bo[eé]t)')
def word(m):
    w = m.group(0)
    if KEEP.match(w): return w
    n = w
    for a, b in (('ae', 'æ'), ('oe', 'œ'), ('Ae', 'Æ'), ('Oe', 'Œ'), ('AE', 'Æ'), ('OE', 'Œ')): n = n.replace(a, b)
    if n != w: SEEN[w] = SEEN.get(w, 0) + 1
    return n
SEEN = {}
def spaces(l): return re.sub(r'(?<=[^\W\d_]|[.)»”’>]) ([:;?!])(?=\s|$|<|”|»)', r'\1', l)
def la(t):
    out = []
    for l in t.split('\n'):
        if l.startswith('§') or re.search(r'\b(?:the|and|which|with)\b', l): out.append(l); continue          # a cue of the psalter, or an English note
        l = spaces(l); out.append(''.join(p if re.match(r'<|⟦|⟨', p) else re.sub(r'\b\w*(?:ae|oe|Ae|Oe|AE|OE)\w*\b', word, p) for p in re.split(r'(<[^>]*>|⟦[^⟧]*⟧|⟨[^⟩]*⟩)', l)))
    return '\n'.join(out)
def en(t): return '\n'.join(l if l.startswith('§') else spaces(l) for l in t.split('\n'))
def main():
    base = R + '/data/' + {'1909': 'office1909', '1954': 'office'}[sys.argv[1]]; C = json.load(open(base + '/common.json', encoding='utf-8')); n = days = 0
    for f in sorted(glob.glob(base + '/20??/*.json')):
        d = json.load(open(f, encoding='utf-8')); B = d.setdefault('b', {}); K = d.get('k') or {}; ch = False
        for rs in d['h'].values():
            for r in rs:
                for i, fn in ((0, la), (1, en)):
                    if len(r) <= i or not r[i]: continue
                    t = B.get(r[i]); t = C.get(r[i]) if t is None else t
                    if not isinstance(t, str): continue
                    u = fn(t)
                    if u != t:
                        k = hid(('en' if i else '') + u); B[k] = u; n += 1; ch = True
                        if r[i] in K: K[k] = K[r[i]]
                        r[i] = k
        if ch:
            use = {x for rs in d['h'].values() for r in rs for x in r if x}; d['b'] = {k: v for k, v in B.items() if k in use}
            if 'k' in d: d['k'] = {k: v for k, v in K.items() if k in use}
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); days += 1
    print('typo %s: %d pieces, %d days' % (sys.argv[1], n, days))
    if '-v' in sys.argv: print(sorted(SEEN.items(), key=lambda x: -x[1]))
if __name__ == '__main__': main()
