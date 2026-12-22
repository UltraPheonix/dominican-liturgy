#!/usr/bin/env python3
"""1954: a rebuilt and finished year taken into the live day files without touching what did not change (22 Dec 2026):
    python3 tools/office/b24/merge54.py LIVE NEW OUT [DATE ...]        (each a data/office directory; all days, or only the dates given)
A row whose Latin is the same keeps the live row (its English has been corrected in the day files since the last build). A changed row takes the new Latin and citation; its
English is, line by line, the live English of the same Latin line of that row, else the English the live days show most often for that Latin line, else the new build's.
A heading that stands in Latin in the live English column gets its English. HELD: rows whose question is still open, kept as live. The same input gives the same output."""
import collections, difflib, glob, hashlib, json, os, re, sys, unicodedata
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]; PREP = 'English in preparation'
HELD = {('2027-09-03', 'Prima'): 'Secúndum Ioánnem'}          # (date, Hour): words that mark the row.  S. Pius X, the Gospel of the Pretiosa: the live form (pretiosa54.py) is kept
OLDNOTE = r'-None \(pdf|Antiphonarium S\.O\.P\. 1933, p\. 98 \(pdf 102\)'          # notes written better since: the second page number missing; a page of the Antiphonary in the form of a page of the Breviary
ENNEW = [('If the Anniversary has been recited, there is said the psalm De profundis with the verse Eternal rest, ℣. From the gate of hell, The Lord be with you, Let us pray, then follows the prayer:',
          'If the Anniversary has been recited: after the psalm De profundis, ℣. From the gates of hell, The Lord be with you, Let us pray, there follows the Prayer:'),
         ('O God, the Lord of all pardon, grant to the souls of thy servants and handmaids, the anniversary of whose burial we keep, a place of refreshment, the blessedness of rest, and the brightness of light.',
          'O God, the Lord of mercies, grant to the souls of Your servants and handmaidens, the anniversary of whose burial we commemorate, a place of refreshment, the happiness of rest and the brightness of Your light.')]
ENL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'en54_lines.json'), encoding='utf-8'))
def pl(s): return re.sub(r'[^a-z0-9]', '', ''.join(c for c in unicodedata.normalize('NFD', re.sub(r'<[^>]+>|⟦\w*⟧|⟨\w+⟩', '', s).lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')) if not unicodedata.combining(c)))
def kind(s): return re.match(r'^(?:⟦\w*⟧)*(<\w>)?', s).group(0)
def signs(old, new, en):          # the ℣. or ℟. of the Latin corrected ("℟. Quia Dóminus regnávit", p. 598, pdf 676): the kept English takes the same sign
    f = lambda x: re.findall('[℣℟]', x)
    if f(old) == f(new) or len(f(new)) != len(f(en)): return en
    q = iter(f(new)); return re.sub('[℣℟]', lambda m: next(q), en)
def load(p): return json.load(open(p, encoding='utf-8'))
def main(a):
    live, new, out = a[:3]; only = set(a[3:]); C = load(live + '/common.json') if os.path.exists(live + '/common.json') else {}
    days = sorted(os.path.relpath(f, live)[:-5] for f in glob.glob(live + '/20??/??-??.json')); L = {d: load('%s/%s.json' % (live, d)) for d in days}
    # the English the live days show for each Latin line
    ix = collections.defaultdict(collections.Counter)
    for d in days:
        D = L[d]
        if not D.get('fin'): continue
        g = lambda i: D['b'].get(i) or C.get(i, '')
        for rs in D['h'].values():
            for r in rs:
                if len(r) < 2: continue
                x, y = g(r[0]).split('\n'), g(r[1]).split('\n')
                if len(x) == len(y):
                    for p, q in zip(x, y):
                        if p.strip() and PREP not in q and p != q or p == q and len(p) < 40: ix[p][q] += 1
    best = lambda p: min(ix[p].items(), key=lambda z: (-z[1], z[0]))[0] if p in ix else None
    st = collections.Counter(); changed = []
    for d in days:
        date = d.replace('/', '-')
        if only and date not in only or not os.path.exists('%s/%s.json' % (new, d)): continue
        O, N = L[d], load('%s/%s.json' % (new, d))
        if not O.get('fin') or not N.get('fin'): continue
        go = lambda i: O['b'].get(i) or C.get(i, ''); gn = lambda i: N['b'].get(i) or C.get(i, ''); R = json.loads(json.dumps(O)); ch = False
        if O.get('t') != N.get('t'): R['t'] = N['t']; ch = True; st['title'] += 1
        for h in list(O['h']) + [x for x in N['h'] if x not in O['h']]:
            A, B = O['h'].get(h, []), N['h'].get(h, []); ta, tb = [go(r[0]) for r in A], [gn(r[0]) for r in B]
            if ta == tb: continue
            rows = []
            for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
                if op == 'equal': rows += A[i1:i2]; continue
                held = HELD.get((date, h))
                if held and i2 - i1 == j2 - j1 and all(held in x for x in ta[i1:i2]): rows += A[i1:i2]; st['held'] += 1; continue
                for j in range(j1, j2):
                    la = tb[j]; ll = la.split('\n'); en = gn(B[j][1]).split('\n') if len(B[j]) > 1 and B[j][1] else ['']
                    cand = max(range(i1, i2), key=lambda i: (difflib.SequenceMatcher(None, ta[i].split('\n'), ll, autojunk=False).ratio(), difflib.SequenceMatcher(None, pl(ta[i])[:600], pl(la)[:600], autojunk=False).ratio(), -i), default=None)
                    ol, oe = (ta[cand].split('\n'), go(A[cand][1]).split('\n')) if cand is not None and len(A[cand]) > 1 else ([], [])
                    if len(ol) != len(oe): ol = oe = []
                    if len(en) != len(ll): st['lines differ'] += 1; print('! %s %s row %d: %d Latin lines, %d English' % (date, h, j, len(ll), len(en))); rows.append(place(R, N, B[j], la, '\n'.join(en))); continue
                    E = []; used = set()
                    for k, l in enumerate(ll):
                        s = next((m for m in range(len(ol)) if m not in used and ol[m] == l), None)
                        if s is None: s = next((m for m in range(len(ol)) if m not in used and pl(l) and pl(ol[m]) == pl(l) and kind(ol[m]) == kind(l)), None)
                        if s is not None and PREP not in oe[s]: used.add(s); E.append(signs(ol[s], l, oe[s])); st['line kept'] += 1; continue
                        b = best(l); E.append(b if b else en[k]); st['line from the live days' if b else 'line new'] += 1
                    rows.append(place(R, N, B[j], la, '\n'.join(E))); st['row'] += 1
            if [go(r[0]) if r in A else 0 for r in rows] != ta or len(rows) != len(A): R['h'][h] = rows; ch = True
        # a note whose page number was not found ("pp. 1088-None") takes the new build's; the English lines settled anew since the last build (their Latin is unchanged)
        for i, k in list((R.get('k') or {}).items()):
            if re.search(OLDNOTE, str(k)) and i in N.get('k', {}) and not re.search(OLDNOTE, N['k'][i]): R['k'][i] = N['k'][i]; ch = True; st['note'] += 1
        for rs in R['h'].values():
            for r in rs:
                e = R['b'].get(r[1], '') if len(r) > 1 else ''; e2 = e
                for x, y in ENNEW: e2 = e2.replace(x, y)
                if e2 != e: r[1] = hid('en' + e2); R['b'][r[1]] = e2; ch = True; st['English corrected'] += 1
        for rs in R['h'].values():          # the English that did not say what its Latin says (en54_lines.json)
            for r in rs:
                if len(r) < 2: continue
                x, y = (R['b'].get(r[0]) or C.get(r[0], '')).split('\n'), (R['b'].get(r[1]) or C.get(r[1], '')).split('\n')
                if len(x) != len(y): continue
                z = [ENL['line'].get(p_, q_) for p_, q_ in zip(x, y)]
                for w_, o_, n_ in ENL['sub']: z = [q_.replace(o_, n_) if w_ in p_ else q_ for p_, q_ in zip(x, z)]
                if z != y: e2 = '\n'.join(z); r[1] = hid('en' + e2); R['b'][r[1]] = e2; ch = True; st['English corrected'] += 1
        # a heading whose live English is the Latin itself takes the English of the new build ("never Latin in the English column", RULES.md)
        hd = {}
        for rs in N['h'].values():
            for r in rs:
                x, y = gn(r[0]).split('\n'), gn(r[1]).split('\n') if len(r) > 1 else []
                if len(x) == len(y): hd.update({p: q for p, q in zip(x, y) if p.startswith('<h>') and p != q and PREP not in q})
        gr = lambda i: R['b'].get(i) or C.get(i, '')
        for rs in R['h'].values():
            for r in rs:
                x, y = gr(r[0]).split('\n'), gr(r[1]).split('\n') if len(r) > 1 else []
                if len(x) != len(y) or not any(p == q and p in hd for p, q in zip(x, y)): continue
                e = '\n'.join(hd[p] if p == q and p in hd else q for p, q in zip(x, y)); r[1] = hid('en' + e); R['b'][r[1]] = e; ch = True; st['heading in Latin'] += 1
        if not ch: continue
        use = {x for rs in R['h'].values() for r in rs for x in r if isinstance(x, str)}
        for f in ('b', 'k'):
            if f in R: R[f] = {k: v for k, v in R[f].items() if k in use}
        os.makedirs(os.path.dirname('%s/%s.json' % (out, d)), exist_ok=True); json.dump(R, open('%s/%s.json' % (out, d), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); changed.append(date)
    print('merge54: %d days changed; %s' % (len(changed), dict(st))); print(' '.join(changed)); return changed
def place(R, N, r, la, en):
    j = hid('en' + en); R['b'][r[0]] = la; R['b'][j] = en
    if r[0] in N.get('k', {}): R.setdefault('k', {})[r[0]] = N['k'][r[0]]
    return [r[0], j] + list(r[2:])
if __name__ == '__main__': main(sys.argv[1:])
