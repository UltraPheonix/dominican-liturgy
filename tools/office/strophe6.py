#!/usr/bin/env python3
"""The hymns in strophes of six verses (Pange lingua, Lustris sex, Tibi Christe, Catharínæ, Ira justa ...): python3 tools/office/strophe6.py 1954|1909
The metre 8787 fits them as well as 878787, so hymn24.py had cut them after every fourth verse, in the middle of a sentence. The book
sets six verses to the strophe (Brev. 1924, p. 716, Corpus Christi). Regrouped only where every strophe of six then ends at a stop and the
strophes of four do not; words and stops untouched; the English follows its Latin. A second run changes nothing."""
import glob, hashlib, json, os, re, sys
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
PREP = 'English in preparation'; stop = lambda G: sum(bool(re.search(r'[.!?:;]$', g[-1])) for g in G) / len(G)
def cut(e):
    """an English strophe whose Latin is divided in the middle: at the end of a sentence, the one nearest the middle"""
    if PREP in e: return e, e
    c = [m.end() for m in re.finditer(r'[.!?:;]["”’]? ', e)]
    if not c: return e, ''
    k = min(c, key=lambda x: abs(x - len(e) / 2)); return e[:k].strip(), e[k:].strip()
def regroup(L, E):
    out, oe, i, ch = [], [], 0, False
    while i < len(L):
        if '<br>' not in L[i]: out.append(L[i]); oe.append(E[i]); i += 1; continue
        j = i; idx = []
        while j < len(L) and ('<br>' in L[j] or not L[j].strip()):
            if '<br>' in L[j]: idx.append(j)
            j += 1
        end = idx[-1] + 1; S = [re.split(r'<br> ?', L[k]) for k in idx]; V = [v.strip() for s in S for v in s]; G = [V[a:a + 6] for a in range(0, len(V), 6)]
        if all(len(s) == 4 for s in S) and len(V) % 12 == 0 and stop(G) == 1 and stop(S) < .95:
            ch = True; en = []
            for a in range(0, len(idx), 3):
                x, y, z = (E[k] for k in idx[a:a + 3]); p, q = cut(y)
                for t in ((x, p), (q, z)): en.append(PREP if any(PREP in w for w in t) else ' '.join((w[0].lower() + w[1:] if n_ and not re.search(r'[.!?]$', t[0]) and re.match(r'(?:How|And|That|When|Who|Which|The|In|With|For|By|Of|To|On|From|As|But|So)\\b', w) else w) for n_, w in enumerate(t) if w))
            for n, (g, e) in enumerate(zip(G, en)):
                if n: out.append(''); oe.append('')
                out.append('<br> '.join(g)); oe.append(e)
        else: out += L[i:end]; oe += E[i:end]
        i = end
    return out, oe, ch
def main():
    rite = '1909' if '1909' in sys.argv else '1954'; base = R + '/data/office' + ('1909' if rite == '1909' else ''); cp = base + '/common.json'
    C = json.load(open(cp, encoding='utf-8')) if rite == '1909' else {}; new = dict(C); files = sorted(glob.glob(base + '/20??/*.json')); n = 0
    for f in files:
        d = json.load(open(f, encoding='utf-8')); B = d.get('b') or {}; T = new if rite == '1909' else B; ch = False
        if rite == '1954' and not d.get('fin'): continue
        for rows in d['h'].values():
            for r in rows:
                la = B.get(r[0]) or C.get(r[0], '')
                if la.count('<br>') < 9: continue
                en = (B.get(r[1]) or C.get(r[1], '')) if len(r) > 1 else la; A, E = la.split('\n'), en.split('\n')
                if len(A) != len(E): continue
                a, e, c = regroup(A, E)
                if not c: continue
                a, e = '\n'.join(a), '\n'.join(e); i, j = hid(a), hid('en' + e); T[i] = a; T[j] = e; k = (d.get('k') or {}).get(r[0])
                if k: d['k'][i] = k
                r[0], r[1] = i, j; ch = True; n += 1
        if ch:
            if rite == '1954': use = {x for rows in d['h'].values() for r in rows for x in r if x}; d['b'] = {k: v for k, v in B.items() if k in use}; d['k'] = {k: v for k, v in d['k'].items() if k in use}
            json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    if rite == '1909' and n:
        use = {'_fin'}
        for f in files:
            for rows in json.load(open(f, encoding='utf-8'))['h'].values(): use |= {x for r in rows for x in r if x}
        json.dump({k: v for k, v in new.items() if k in use}, open(cp, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('strophe6 %s: %d hymns regrouped' % (rite, n))
if __name__ == '__main__': main()
