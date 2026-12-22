#!/usr/bin/env python3
"""1954: the Gospel read at the Pretiosa: python3 tools/office/pretiosa54.py [FROM TO]   (run by after.sh 1954 after martyr54.py, before en_fix.py and posture.py;
on the finished days only; a second run changes nothing)
The rules, all read on the page images (22 Dec 2026):
  1. Brev. S.O.P. 1924, p. 395 (pdf 473): "De Evangelio occurrente legendum est omnibus diebus Dominicis, et festis Simplicibus et supra ... Et in omni prædicto tempore semper legatur de Evangelio
     festi, nisi aliquando occurrat legi Hom. alterius Evangelii quam festi, de quo agitur: tunc enim in Pretiósa legatur illud Evangelium quod lectum est in Matutinis. Ceteris vero diebus legendum
     est de Regula."  The same in the Martyrologium S.O.P. 1925, p. 338 (pdf 186 L).  So: the Gospel whose opening was read at Matins (it is the feast's own, or that of the Homily that took its place).
  2. Martyrologium 1925, p. 360 (pdf 197 L): on a feria with a Homily of its own its Gospel is read, "nisi præfata Festa propriam Homiliam aut propria Responsoria habeant. Similiter, quando in
     Matutino lecta fuerit Homilia Dominicalis, ejus Evangelium legatur etiam in Pretiósa": the same thing again.
  3. The words: the Martyrologium 1925 prints every one, pp. 338-395 (mart25/evangelia1925.json).  Where the Breviary itself prints the day's Gospel under "Ad Pretiosa", its page is kept.
  4. "Secúndum N." only: "Cum de Evangelio legitur, simpliciter dicatur: Secúndum Matthǽum, vel Marcum, etc." (Martyrologium 1925, p. 338).
  5. "In princípio" with "¶ Fratres qui extra Chorum aut Capitulum sunt, si Evangelium proprium in promptu non habuerint, dicant" (Brev. 1924, p. 21, pdf 99) is for one who has not the day's Gospel at
     hand: here he has it, so both go.
A day whose Gospel is not found is left as it was and named at the end."""
import glob, hashlib, json, os, re, sys, unicodedata
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
DAYS = ('2026-12-22', '2027-01-13')          # the days this pass has been read and checked for (P1); the rest of the year follows
EV = json.load(open(R + '/tools/office/mart25/evangelia1925.json', encoding='utf-8')); G, ENT = EV['gospels'], EV['entries']
P21 = '¶? ?Fratres qui extra Chorum aut Capitulum sunt, si Evangelium proprium in promptu non habuerint, dicant:'
TU = (' Tu autem Dómine miserére nostri.', ' But thou, O Lord, have mercy upon us.')          # as printed p. 21 (pdf 99)
AFTER = {'Matth': 'Matthew', 'Marc': 'Mark', 'Luc': 'Luke', 'Joánn': 'John'}
def key(x):
    x = re.sub(r'<[^>]+>|⟦\w*⟧', '', x).lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', x) if not unicodedata.combining(c)))).strip()
def bare(l): return re.sub(r'^⟦\w*⟧', '', l)
def matins(d):
    """the openings of the Gospels read at Matins: the line that ends "Et réliqua." """
    return [key(l) for r in d['h'].get('Matutinum', []) for l in d['b'].get(r[0], '').split('\n') if re.search(r'Et réliqua\.?$', l)]
def choose(d, title):
    """(the Gospel, why): rules 1 and 2, then the feast's own entry"""
    M = [g for m in matins(d) for g, x in G.items() if x['mat'] in m]; e = next((x for x in ENT if re.search(x['t'], title)), None)
    if len(set(M)) == 1: return M[0], (e if e and e['g'] == M[0] else None)
    if not matins(d) and e: return e['g'], e
    return None, None
def main(a):
    lo, hi = a[:2] if len(a) > 1 else DAYS; n = 0; left = []
    for f in sorted(glob.glob(R + '/data/office/20??/*.json')):
        day = f[-15:-5].replace('/', '-')
        if not lo <= day <= hi: continue
        s0 = open(f, encoding='utf-8').read(); d = json.loads(s0); B = d['b']
        if not d.get('fin') or d.get('src') != 'b24a': continue
        for r in d['h'].get('Prima', []):
            la, en = B.get(r[0], ''), B.get(r[1], ''); A, E = la.split('\n'), en.split('\n')
            q = next((i for i, l in enumerate(A) if re.match('<n>%s</n>$' % P21, bare(l))), None)
            if q is None: continue                                        # the Rule, or a Gospel the Breviary prints for the day (rule 3)
            if len(A) != len(E) or not A[q + 1].startswith('<r>Secúndum Joánnem') or not A[q + 2].startswith('In princípio erat Verbum'): raise SystemExit('pretiosa54: %s: another shape' % day)
            g, e = choose(d, d['t'][0])
            if g is None: left.append(day); continue
            x = G[g]; m = re.match(r'Secúndum (Matth|Marc|Luc|Joánn)', x['h'])
            A[q:q + 3] = ['<r>%s</r>' % x['h'], x['la'] + TU[0]]; E[q:q + 3] = ['<r>According to %s</r>' % AFTER[m.group(1)], x['en'] + TU[1]]
            la, en = '\n'.join(A), '\n'.join(E); i, j = hid(la), hid('en' + en)
            why = 'the Gospel from the Martyrologium S.O.P. 1925, p. %s (pdf %s), read on the page image' % (x['p'], x['pdf'])
            if e: why += '; its entry, Martyrologium p. %s (pdf %s), "%s"%s' % (e['p'], e['pdf'], e['at'], ': "%s"' % e['ref'] if e.get('ref') else '')
            if x.get('note'): why += '; ' + x['note']
            B[i], B[j] = la, en; k = d.setdefault('k', {}); k[i] = 'Brev. S.O.P. 1924, p. 21 (pdf 99): the blessing; p. 395 (pdf 473): "semper legatur de Evangelio festi, nisi aliquando occurrat legi Hom. alterius Evangelii quam festi, ' \
                'de quo agitur: tunc enim in Pretiósa legatur illud Evangelium quod lectum est in Matutinis"; ' + why
            r[0], r[1] = i, j
        use = {y for rs in d['h'].values() for r in rs for y in r if y}; d['b'] = {k: v for k, v in d['b'].items() if k in use}; d['k'] = {k: v for k, v in d.get('k', {}).items() if k in use}
        s = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        if s != s0: open(f, 'w', encoding='utf-8').write(s); n += 1
    print('pretiosa54: %d days changed; no Gospel found %s' % (n, left)); return n
if __name__ == '__main__': main(sys.argv[1:])
