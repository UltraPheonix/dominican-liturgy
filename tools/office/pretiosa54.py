#!/usr/bin/env python3
"""1954: the Gospel read at the Pretiosa: python3 tools/office/pretiosa54.py [FROM TO] [-l]   (run by after.sh 1954 after martyr54.py, before en_fix.py and posture.py;
on the finished days only; a second run changes nothing; -l lists the days whose Gospel is not the feast's own)
The rules, all read on the page images (22 Dec 2026):
  1. Brev. S.O.P. 1924, p. 395 (pdf 473): "De Evangelio occurrente legendum est omnibus diebus Dominicis, et festis Simplicibus et supra ... Et in omni prædicto tempore semper legatur de Evangelio
     festi, nisi aliquando occurrat legi Hom. alterius Evangelii quam festi, de quo agitur: tunc enim in Pretiósa legatur illud Evangelium quod lectum est in Matutinis. Ceteris vero diebus legendum
     est de Regula."  The same in the Martyrologium S.O.P. 1925, p. 338 (pdf 186 L).  So: the Gospel whose opening was read at Matins (it is the feast's own, or that of the Homily that took its place).
     Matins are read afresh at every run: when their Homily is corrected, the Pretiosa follows.
  2. Martyrologium 1925, p. 360 (pdf 197 L): "In Totis Duplicibus communibus et infra, in diebus Octavis Solemnibus et Simplicibus, et infra Octavas Solemnes, quæ incidunt in Ferias propriam Homiliam
     habentes, legendum est Evangelium Feriæ currentis, nisi præfata Festa propriam Homiliam aut propria Responsoria habeant. Similiter, quando in Matutino lecta fuerit Homilia Dominicalis, ejus
     Evangelium legatur etiam in Pretiósa": the same thing again; where Matins read two Homilies, that of the season.  (Ordo S.O.P. 1944, 20 and 23 Sept.: "Hom. fer. ... In Pret. Ev. fer."; 3 July,
     30 Oct.: "Hom. Dom. ... In Pret. Ev. Dom.")
  3. No Homily at Matins (the feasts of Paschaltide with three lessons, All Saints, and others): "semper legatur de Evangelio festi" (p. 395); "In Pretiósa Evangelium Festi" (p. 1216, pdf 1294).
  4. The words.  Where the Breviary prints the day's Gospel under "Ad Pretiosa", its page is kept (the builder has it already, or mart25/evangelia1925.json, propria); else the Martyrologium 1925,
     pp. 338-395, prints every one (gospels, entries: the feast's own entry first, for the same Gospel stands there in longer and shorter cuts); else the words of the Nocturn, as the Breviary itself
     sends to them: "Evangelium Cum jejunátis, ut in Nocturno" (p. 457, pdf 535), "In Pretiósa Evangelium III Nocturni" (p. 1201, pdf 1279).
  5. "Secúndum N." only, and no "Et réliqua", which belongs to the Homily: "Cum de Evangelio legitur, simpliciter dicatur: Secúndum Matthǽum, vel Marcum, etc." (Martyrologium 1925, p. 338).
  6. "In princípio" with "¶ Fratres qui extra Chorum aut Capitulum sunt, si Evangelium proprium in promptu non habuerint, dicant" (Brev. 1924, p. 21, pdf 99) is for one who has not the day's Gospel at
     hand: here he has it, so both go.
  7. A feast added after 1924 whose page in the Breviary of 1962 prints its own Gospel under "Ad Pretiosa" (S. Margaret of Hungary, S. Pius X) keeps it: the Homily the site reads there at Matins is that
     of the Common, 1962 having none (propria, own).  S. Cæcilia: her own page (Brev. 1924, p. 1803, pdf 1879) and the Martyrologium (p. 391, pdf 212 R) both name "decem virgínibus" (propria, own).
  8. The chapter "C. I", "Cap. I", "C. II" of four pages is the old-style figure 1 read as a letter: C. 1, C. 11 (pdf 329, 345, 459, 1364, images).  "In íllo témpore" (p. 381, pdf 459, image) is a
     misprint of the book: "In illo témpore", as everywhere else (p. 395, pdf 473).
A day whose Gospel is not found is left as it was and named at the end; the days that read the Rule are not touched."""
import datetime, glob, hashlib, json, os, re, sys, unicodedata
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
DAYS = ('2026-11-01', '2027-12-31')          # the days this pass has been read and checked for
EV = json.load(open(R + '/tools/office/mart25/evangelia1925.json', encoding='utf-8')); G, ENT, PR = EV['gospels'], EV['entries'], EV['propria']
P21 = '¶? ?Fratres qui extra Chorum aut Capitulum sunt, si Evangelium proprium in promptu non habuerint, dicant:'
TU = (' Tu autem Dómine miserére nostri.', ' But thou, O Lord, have mercy upon us.')          # as printed p. 21 (pdf 99)
AFTER = {'Matth': 'Matthew', 'Marc': 'Mark', 'Luc': 'Luke', 'Joánn': 'John', 'Ioánn': 'John'}
RULE = 'Brev. S.O.P. 1924, p. 21 (pdf 99): the blessing; p. 395 (pdf 473): "semper legatur de Evangelio festi, nisi aliquando occurrat legi Hom. alterius Evangelii quam festi, ' \
       'de quo agitur: tunc enim in Pretiósa legatur illud Evangelium quod lectum est in Matutinis"; '
def key(x):
    x = re.sub(r'<[^>]+>|⟦\w*⟧', '', x).lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', x) if not unicodedata.combining(c)))).strip()
def bare(l): return re.sub(r'^⟦\w*⟧', '', l)
def names(k):
    """the Gospels of our lists that these words open (the same Gospel can stand there in several cuts)"""
    return [g for g, x in G.items() if x['mat'] in k] + [x['g'] for x in PR if x.get('mat') and x['mat'] in k]
def matins(d):
    """the openings of the Gospels read at Matins: the line that ends "Et réliqua." """
    return [key(l) for r in d['h'].get('Matutinum', []) for l in d['b'].get(r[0], '').split('\n') if re.search(r'Et réliqua[.:]?$', l)]
def paschal(day):
    y, m, dd = map(int, day.split('-')); a = y % 19; b, c = divmod(y, 100); h = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30; l = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7
    n = h + l - 7 * ((a + 11 * h + 22 * l) // 451) + 114; e = datetime.date(y, n // 31, n % 31 + 1); return 0 <= (datetime.date(y, m, dd) - e).days < 56
def choose(d, day):
    """(the Gospel, the feast's entry in the Martyrologium, does Matins read another than the feast's own?): rules 1-4 and 7"""
    title = d['t'][0]; p = next((x for x in PR if x.get('t') and re.search(x['t'], title)), None); e = next((x for x in ENT if x.get('t') and re.search(x['t'], title)), None)
    M = []
    for m in matins(d):
        if names(m) not in M: M.append(names(m))
    if p and p.get('own') and not p.get('use'): return p, None, False
    if p and p.get('own'): return dict(G[p['use']], ref=p['ref']), e, False
    own = e['tp'] if e and e.get('tp') and paschal(day) and not M else e['g'] if e else None
    if not M:
        if p: return (dict(G[p['use']], ref=p['ref']) if p.get('use') else p), e, False
        return (G[own], e, False) if e else (None, None, False)
    if len(M) > 1: M = [s for s in M if own not in s]                     # two Homilies: that of the season (rule 2)
    if len(M) != 1 or not M[0]: return None, None, False
    if p and p.get('g') in M[0]: return p, e, False
    if own in M[0]: return G[own], e, False
    return next((x for x in PR if x.get('g') == M[0][0] and x.get('mat')), None) or G[M[0][0]], e, bool(e)
def english(h):
    m = re.match(r'Secúndum (Matth|Marc|Luc|Joánn|Ioánn)[^ .\n]*\.?(?: C\. (\d+))?$', h)
    return 'According to %s%s' % (AFTER[m.group(1)], ', chapter ' + m.group(2) if m.group(2) else '')
def main(a):
    show = '-l' in a; a = [x for x in a if x != '-l']; lo, hi = a[:2] if len(a) > 1 else DAYS; n = 0; left = []
    for f in sorted(glob.glob(R + '/data/office/20??/*.json')):
        day = f[-15:-5].replace('/', '-')
        if not lo <= day <= hi: continue
        s0 = open(f, encoding='utf-8').read(); d = json.loads(s0); B = d['b']
        if not d.get('fin') or d.get('src') != 'b24a': continue
        for r in d['h'].get('Prima', []):
            la, en = B.get(r[0], ''), B.get(r[1], ''); A, E = la.split('\n'), en.split('\n')
            i = next((q for q, l in enumerate(A) if '<r>Benedictio.</r> Divínum auxílium' in l), None)
            if i is None: continue                                        # the Rule, or another row of the Hour
            t = next((q for q in range(i + 2, len(A)) if re.match(r'<r>(Léctio sancti Evangélii s|S)ecúndum ', bare(A[q]))), None)
            if len(A) != len(E) or t is None or 'Deo grátias' not in A[-1] or 'Tu autem' not in A[-2]: raise SystemExit('pretiosa54: %s: another shape' % day)
            x, e, other = choose(d, day); k = d.setdefault('k', {}); q = next((z for z in range(i + 2, t) if re.match('<n>%s</n>$' % P21, bare(A[z]))), None)
            printed = q is None and not A[t].startswith('<r>Léctio') and 'Et réliqua' not in A[-2]
            if printed and (not matins(d) or (x and x.get('g', '') in names(key(A[-2]))) or (x and any(G[g] is x for g in names(key(A[-2])) if g in G)) or day[5:] == '12-25'):
                m = re.search(r'(?<= )(C|Cap)\. (II?)</r>$', A[t]); slip = 'In íllo témpore' in A[-2]            # the Breviary's own page is kept; rule 8
                if not m and not slip: continue
                why = k.get(r[0], '')
                if m:
                    c = m.group(2).replace('I', '1'); A[t] = A[t][:m.start(2)] + c + '</r>'; E[t] = re.sub(r'(?i)(chapter )\d+</r>$', r'\g<1>%s</r>' % c, E[t])
                    why += ' (the reader\'s slip corrected: the old-style figure %s read as %s)' % (c, m.group(2))
                if slip: A[-2] = A[-2].replace('In íllo témpore', 'In illo témpore'); why += ' (the book\'s misprint corrected: "In íllo témpore" → "In illo témpore": as p. 395, pdf 473, and everywhere else)'
            else:
                if x is None: left.append(day); continue
                z = q if q is not None else t; H = x['h'].split('\n')
                A[z:-1] = ['<r>%s</r>' % H[0]] + ['<r>%s</r>' % y for y in H[1:]] + [x['la'] + TU[0]]
                E[z:-1] = ['<r>%s</r>' % english(H[0])] + ['<r>%s</r>' % y.replace('Cap.', 'Chapter') for y in H[1:]] + [x['en'] + TU[1]]
                why = RULE + 'the Gospel from the %s, p. %s (pdf %s), read on the page image' % (x.get('book', 'Martyrologium S.O.P. 1925'), x['p'], x['pdf'])
                if x.get('ref'): why += '; ' + x['ref']
                if e and (other or not x.get('book')):
                    why += '; %sentry, Martyrologium p. %s (pdf %s), "%s"%s' % ('Matins read another Homily than that of its own ' if other else 'its ', e['p'], e['pdf'], e['at'], ': "%s"' % e['ref'] if e.get('ref') else '')
                if x.get('note'): why += '; ' + x['note']
            if show and other: print(day, d['t'][0].split(' ~ ')[0], '|', x['la'][:70], '| its own:', G[e['g']]['la'][:70])
            la, en = '\n'.join(A), '\n'.join(E); j = hid(la); B[j], B[hid('en' + en)] = la, en; k[j] = why; r[0], r[1] = j, hid('en' + en)
        use = {y for rs in d['h'].values() for r in rs for y in r if y}; d['b'] = {k: v for k, v in d['b'].items() if k in use}; d['k'] = {k: v for k, v in d.get('k', {}).items() if k in use}
        s = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
        if s != s0: open(f, 'w', encoding='utf-8').write(s); n += 1
    print('pretiosa54: %d days changed; no Gospel found %s' % (n, left)); return n
if __name__ == '__main__': main(sys.argv[1:])
