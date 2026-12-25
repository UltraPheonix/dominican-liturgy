#!/usr/bin/env python3
"""build.py: the Office of the Dead for any day (Joseph, 25 Dec 2026: "Have you added office for the dead"), for the Office page.   python3 tools/office/dead/build.py

Two books, never mixed:
  data/officedead/    Breviarium S.O.P. 1924, "Officium Defunctorum", pp. 146*-165* (pdf 2044-2063)
  data/officedead09/  Breviarium S.O.P. 1909, "Officium Defunctorum", vol. 1 pp. 174*-193* (pdf 1480-1499)
The text is the one that stands on the four Anniversaries of the Order (h['Defunctorum'] of 4 Feb. 2027; read from the pages and checked by a second reader, v636, v644, v704),
cut into its three Hours. What the book prints one after another for the different dead (1924 pp. 149*-150*; 1909 pp. 177*-178*, 192*-193*; seen on the page images 25 Dec 2026)
is one choice on the page ("For whom", js/office.js deadDay): only the prayers of that case then stand in the Hour, with the line of the book that names it.

  dead.json: {"b": {id: text}, "rows": {Hour: [[la, en], ...]}, "pray": {who: {Hour: [la, en]}}}; the row ["@pray"] is the place of the prayers
  who: o the brethren, sisters, familiars and benefactors; m a man; f a woman; s a priest; e a bishop; a an anniversary; m+ f+ s+ e+ the same when an anniversary falls on that day"""
import hashlib, json, os, re
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
hid = lambda s: hashlib.sha1(s.encode('utf-8')).hexdigest()[:10]
CUT = {'<h>Ad Vesperas</h>': 'Vespera', '<h>Ad Matutinum</h>': 'Matutinum', '<h>Ad Laudes</h>': 'Laudes'}
bare = lambda l: re.sub(r'^⟦f⟧', '', l)

def one(base, out, book):
    D = json.load(open(R + '/data/%s/2027/02-04.json' % base, encoding='utf-8')); C = json.load(open(R + '/data/%s/common.json' % base, encoding='utf-8')); C = C.get('b', C)
    g = lambda i: D['b'].get(i) or C.get(i) or ''; rows = [[g(r[0]).split('\n'), g(r[1]).split('\n')] for r in D['h']['Defunctorum']]
    for a, b in rows: assert len(a) == len(b), a[:2]
    b, H, cur, head = {}, {'Vespera': [], 'Matutinum': [], 'Laudes': []}, None, rows[0]; put = lambda L: b.setdefault(hid('\n'.join(L)), '\n'.join(L)) and hid('\n'.join(L)); src = {}
    for la, en in rows[1:]:
        k = next((v for h, v in CUT.items() if la[0].startswith(h)), None)
        if k: cur = k; la, en = la[1:], en[1:]          # (the name of the Hour is the page's own title)
        i = next((n for n, l in enumerate(la) if l == '<n>Orationes vero hoc ordine dicantur:</n>' or l == '<n>Orationes dicantur ut in Vesperis.</n>'), None)
        if i is not None:
            src.setdefault('text', (la, en)); pre = (la[:i], en[:i])
            if [l for l in pre[0] if l != '<h>Orationes</h>']: H[cur].append([put(pre[0]), put(pre[1])]); src[cur] = 1      # (1909: the versicles and Orémus. stand in the same piece)
            H[cur].append(['@pray']); continue
        # "Quando Officium in choro dicitur, Nocturnis continuentur semper Laudes ... Quod si non vacaverit, finito ultimo R. Libera me": it is wanted at the end of Matins
        q = next((n for n, l in enumerate(la) if 'Quando Officium' in l and 'Nocturnis continuentur' in l), None)
        if q is not None: H['Matutinum'].append([put(la[q:]), put(en[q:])]); la, en = la[:q], en[:q]
        if la: H[cur].append([put(la), put(en)])
    H['Vespera'].insert(0, [put(head[0]), put(head[1])])      # (when it is said: the rubric under the title)
    # the prayers, taken out of the printed piece by their first words
    la, en = src['text']; F = lambda s: next(n for n, l in enumerate(la) if bare(l).startswith(s)); P = lambda n: (bare(la[n]), bare(en[n]))
    p = {'s': P(F('Deus, qui inter apostólicos')), 'm': P(F('Inclína Dómine aurem')), 'f': P(F('Quæsumus Dómine, pro tua')), 'a': P(F('Deus indulgentiárum')), 'v': P(F('Deus, véniæ largítor')), 'p': P(F('Deus, qui nos patrem')), 't': P(F('Fidélium Deus ómnium'))}
    o = [P(F('<r>Oratio prima')), P(F('<r>Oratio secunda')), P(F('<r>Oratio tertia'))]; amen = P(F('<r>℟.</r> Amen.')); order = P(F('<n>Orationes vero hoc'))
    l1 = P(F('<r>Pro præsenti sive')); lab = {'s': P(F('<n>Si Episcopus')), 'm': P(F('<n>Si alius quicumque')), 'f': P(F('<n>Si vero Femina')), 'a': P(F('<n>In omni Anniversario')), 'o': P(next(n for n, l in enumerate(la) if 'Fratribus, Sororibus, Familiaribus' in l and l.startswith(('⟦f⟧<r>', '<r>'))))}
    both = P(F('<n>Si simul eveniant')); orem = ('Orémus.', 'Let us pray.')
    def rank(x, w):
        a, c = x; a2 = a.replace('Pontificáli (vel Sacerdotáli)', 'Pontificáli' if w == 'e' else 'Sacerdotáli'); c2 = c.replace('of a Bishop (or: of a Priest)', 'of a Bishop' if w == 'e' else 'of a Priest'); assert a2 != a and c2 != c, (a, c); return a2, c2
    who = {}
    for w in 'omfsea':
        x = rank(p['s'], w) if w in 'se' else p.get(w); one_ = [l1, lab['s' if w == 'e' else w]] if w in 'mfse' else [lab[w]]
        for plus in ([0, 1] if w in 'mfse' else [0]):
            three = [p['v'], p['p'], p['t']] if w == 'o' else [x, p['a'], p['t']] if plus else [x, p['v'], p['t']]
            who[w + '+' * plus] = one_ + ([both] if plus else []) + [y for k in (0, 1, 2) for y in (o[k], three[k])] + [amen]
    pray = {}
    for w, L in who.items():
        pray[w] = {}
        for h in ('Vespera', 'Laudes'):
            M = ([] if src.get(h) and book == '1909' else [('<h>Orationes</h>', '<h>Prayers</h>'), orem]) + L
            pray[w][h] = [put([a for a, c in M]), put([c for a, c in M])]
    J = {'b': b, 'rows': H, 'pray': pray}; d = R + '/data/%s/' % out; os.makedirs(d, exist_ok=True)
    json.dump(J, open(d + 'dead.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':')); json.dump({'from': '1900-01-01', 'to': '2199-12-31'}, open(d + 'range.json', 'w'))
    print(book, {h: len(v) for h, v in H.items()}, 'cases', list(pray), os.path.getsize(d + 'dead.json') // 1024, 'KB', 'without English', [t for r in sum(H.values(), []) if len(r) > 1 and not b[r[1]].strip() for t in [b[r[0]][:60]]])
one('office', 'officedead', '1924'); one('office1909', 'officedead09', '1909')
