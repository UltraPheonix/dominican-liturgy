#!/usr/bin/env python3
"""1954 Office: the Commemoration of All the Faithful Departed, 2 November (Breviarium S.O.P. 1924, pp. 1744-1749, pdf 1820-1825), with the
psalms, antiphons and versicles of the Officium Defunctorum (pp. 146*-162*, pdf 2044-2062); and the Vespers of the Dead said on 1 November
after the II Vespers of All Saints (p. 1744, pdf 1820). Called by sancti24.build_day."""
import re
import assemble24 as A, sancti24 as Z, season24 as SE, proper24 as PR
from sancti24 import P
cite = Z.cite
AN = 'the antiphon in full before and after the psalm: the ruling of 16 Dec 2026'
def blocks(a, b): return [dict(x, t=re.sub(r'\s+', ' ', x['t']).strip()) for x in Z.blocks(a, b)]
def requiem():
    """"Réquiem ætérnam ... ¶ Iste V. dicatur in fine singulorum Psalmorum et Canticorum" (p. 147*, pdf 2045): in place of Glória Patri"""
    b = next(x for x in blocks(2045, 2045) if x['t'].startswith('Réquiem ætérnam dona eis'))
    return (re.sub(r'\s*¶.*$', '', b['t']), b['pg'], True)
def fix(bl):
    """slips of the reader that hide a piece's beginning; the headings of the canticles set as season24.walk reads them"""
    out = []
    for x in bl:
        t = x['t']
        if re.match(r'^Immediate sequitur Canticum (B\. Mariæ|Zachariæ)', t): x = dict(x, t='Canticum B. Mariæ V.' if 'Mariæ' in t else 'Canticum Zachariæ')
        elif re.match(r'^(Isaiæ 38|Lucæ (I|1)|Luc\. 1)$', t): continue
        elif t == 'Canticum Ezechiæ Regis': pass
        elif t.startswith('Réquiem ætérnam'): continue
        elif t == 'AD LAUDES Immediate inchoëtur Psalmus 50': out += [dict(x, t='Immediate inchoëtur:'), dict(x, t='Psalmus 50')]; continue
        out.append(x)
    return out
def seg(bl, s, e_=None):
    i = next(k for k, x in enumerate(bl) if re.match(s, x['t'])); j = next((k for k in range(i + 1, len(bl)) if e_ and re.match(e_, bl[k]['t'])), len(bl))
    return bl[i + 1:j]
def fidelium():
    """the one prayer "sola Oratione Fidélium Deus ómnium, pag. 150*" """
    B = blocks(2048, 2048); i = next(k for k, x in enumerate(B) if x['t'].startswith('Fidélium Deus ómnium')); return SE.cont_word(B, i)
def tail(day, H, D, psalm_rub):
    """the end of Vespers and Lauds: Pater noster, the psalm, V. A porta ínferi, the prayer Fidélium, Requiéscant in pace"""
    f = fidelium(); why = psalm_rub
    SE.add(day, H, '<h>Oratio</h>\nOrémus.\n' + re.sub(r'\s*R\. Amen\.$', '\n<r>℟.</r> Amen.', SE.join_blocks(f)), [x['pg'] for x in f], note=why)
    q = next(x for x in blocks(2049, 2049) if x['t'].startswith('Finita ultima Oratione'))
    SE.add(day, H, '<n>%s</n>\nRequiéscant in pace.\n<r>℟.</r> Amen.' % re.sub(r'\s*Requiéscant in pace\. R\. Amen\.$', '', q['t']), [q['pg']])
def vespers_dead(day):
    """the Vespers of the Dead, after those of All Saints on 1 November"""
    H = 'Vespera'; nogl = requiem(); B = blocks(1820, 1820); i = next(k for k, x in enumerate(B) if x['t'].startswith('Et statim (nisi Sabbatum fuerit)'))
    SE.add(day, H, '<h>Vesperæ Defunctorum</h>\n<n>%s</n>' % SE.join_blocks(B[i:i + 2]), [1820])
    D = fix(blocks(2045, 2047)); v = seg(D, r'^AD VESPERAS$', r'^Orationes vero hoc ordine')
    SE.walk(day, H, v, day.e, nogl, ant_note=AN); tail(day, H, D, '"cum sola Oratione Fidélium Deus ómnium, pag. 150*" (p. 1744, pdf 1820)')
def day(date, e):
    d = A.Day(date, e); nogl = requiem(); N = blocks(1820, 1825); D = fix(blocks(2049, 2062)); A._used.clear()
    M = seg(N, r'^AD MATUTINUM$', r'^AD LAUDES$')
    i1 = next(k for k, x in enumerate(M) if x['t'] == 'IN I NOCTURNO'); SE.walk(d, 'Matutinum', M[:i1], e, nogl)
    for k, (a, b) in enumerate(((r'^IN I NOCTURNO$', r'^IN II NOCTURNO$'), (r'^IN II NOCTURNO$', r'^IN III NOCTURNO$'), (r'^IN III NOCTURNO$', r'^AD LAUDES')), 0):
        p = seg(D, a, r'^Pater noster\. Et ne nos'); n0 = len(d.h['Matutinum'])
        SE.walk(d, 'Matutinum', p, e, nogl, ant_note=AN + '; "In tribus Nocturnis Psalmi, Antiphonæ et Versiculi ut in Officio Defunctorum, pag. 151*, et sequentibus" (p. 1744, pdf 1820)')
        r = d.h['Matutinum'][n0]; t = d.b[r[0]]; SE.swap(d, 'Matutinum', r, '<h>Nocturnus %s</h>\n' % ('I', 'II', 'III')[k] + t, d.k[r[0]], en='<h>Nocturn %s</h>\n' % ('I', 'II', 'III')[k] + d.b[r[1]])
        pn = next(x for x in D if x['t'].startswith('Pater noster. Et ne nos'))
        SE.add(d, 'Matutinum', '<n>Pater noster.</n>\n<r>℣.</r> Et ne nos indúcas in tentatiónem.\n<r>℟.</r> Sed líbera nos a malo.', [pn['pg']])
        L = [dict(x, t='Sine benedictione, et sine titulo. ' + x['t']) if False else x for x in seg(M, a, b)]
        L = [x for x in L if not x['t'].startswith('¶ Novem Lectiones')]
        if k == 0: nv = next(x for x in N if x['t'].startswith('¶ Novem Lectiones')); SE.add(d, 'Matutinum', '<n>%s</n>' % re.sub(r' Sed dicto Pater noster.*$', '', nv['t'].lstrip('¶ ')), [nv['pg']])
        SE.walk(d, 'Matutinum', rlast(L) if k == 2 else L, e, nogl, first=(1, 4, 7)[k])
        if k == 2: libera(d, L)
    H = 'Laudes'; lr = next(x for x in N if x['t'].startswith('Omnia desumantur ex Of')); SE.add(d, H, '<h>Incipit</h>\n<n>%s</n>' % lr['t'].replace('Oficio', 'Officio'), [lr['pg']])
    v = seg(D, r'^IN III NOCTURNO$'); i = next(k for k, x in enumerate(v) if x['t'].startswith('Immediate inchoëtur')); j = next(k for k in range(i, len(v)) if v[k]['t'].startswith('¶ Quando Officium in choro'))
    L = v[i + 1:j]; L = [dict(x, t=re.sub(r'\s*Orémus\.$', '', x['t'])) for x in L if not x['t'].startswith('Orationes dicantur ut in Vesperis')]
    SE.walk(d, H, L, e, nogl, ant_note=AN); tail(d, H, D, '"Oratio tamen Fidélium, sola dicatur" (p. 1748, pdf 1824)')
    # Prime and the little Hours: psalms without Glória Patri and without Réquiem, one antiphon after the last
    pr = seg(N, r'^AD PRIMAM$', r'^AD TERTIAM'); SE_hour(d, 'Prima', pr, list(Z.FESTAL_PRIME), e)
    g = seg(N, r'^AD PRETIOSA$', r'^AD PRIMAM$'); gi = next(k for k, x in enumerate(g) if x['t'].startswith('In illo témpore'))
    Z.pretiosa(d, {'pretiosa': P(['<r>%s</r>' % g[gi - 1]['t'], SE.join_blocks(g[gi:])], [x['pg'] for x in g], note='"%s" (p. 1748, pdf 1824)' % g[0]['t'])}, e)
    hb = seg(N, r'^AD TERTIAM SEXTAM ET NONAM$', r'^PER OCTAVAM'); fin = next(k for k, x in enumerate(hb) if x['t'].startswith('Finita Nona'))
    for H, hk in (('Tertia', 'tert'), ('Sexta', 'sext'), ('Nona', 'non')):
        A._used.clear(); SE_hour(d, H, hb[:fin], Z.sunday_hour_keys(hk), e)
        if H == 'Nona': SE.add(d, H, '<n>%s</n>' % SE.join_blocks(hb[fin:]), [x['pg'] for x in hb[fin:]])
    f = Z.wd(date); Z.vespers_any(d, e, f, Z.vesp_of(date, e)); Z.compline24(d, e, 'dom' if e['completorium']['psalms'] == 'dom' else f); Z.compl_of_vespers(d, date, e)
    Z.en_final(d)
    return d
def rlast(L):
    i = next(k for k, x in enumerate(L) if x['t'].startswith('R. ix.')); return L[:i]
def libera(d, L):
    """R. ix. Líbera me with its five verses, as printed (p. 1748, pdf 1824)"""
    i = next(k for k, x in enumerate(L) if x['t'].startswith('R. ix.')); R = L[i:]; R = [x for x in R if not x['t'].startswith('Quo dicto')]
    ls = ['<h>Responsorium ix</h>', '<r>℟.</r> ' + re.sub(r'^R\. ix\.\s*', '', R[0]['t'])]
    xs = []
    for x in R[1:]:
        if re.match(r'^V\. [ijv]+\. ', x['t']): xs.append([x])
        else: xs[-1].append(x)
    for g in xs:
        t = re.sub(r'^V\. [ijv]+\. ', '', SE.join_blocks(g)); a, _, b = t.partition(' — ')
        ls += ['<r>℣.</r> ' + a] + (['<r>℟.</r> ' + b] if b else [])
    if len(xs) != 5: raise SystemExit('2 Nov.: R. ix with %d verses' % len(xs))
    q = next(x for x in L if x['t'].startswith('Quo dicto'))
    SE.add(d, 'Matutinum', '\n'.join(ls) + '\n<n>%s</n>' % q['t'], [x['pg'] for x in R])
def SE_hour(d, H, bl, keys, e):
    """"Post singulos autem Psalmos neque Versus Glória Patri, neque Versus Réquiem, dicatur, sed in fine tantum tertii Psalmi dicatur Ant. Réquiem" """
    k = next(i for i, x in enumerate(bl) if 'in fine tantum tertii Psalmi dicatur Ant.' in SE.join_blocks(bl[:i + 1])); t = SE.join_blocks(bl[:k + 1]); pg = [x['pg'] for x in bl[:k + 1]]
    m = re.match(r'^(.*dicatur) Ant\. (Réquiem .*?lúceat eis\.)(.*)$', t)
    if not m: raise SystemExit('2 Nov. %s: the antiphon not read: %r' % (H, t[-120:]))
    SE.add(d, H, '<h>Incipit</h>\n<n>%s</n>' % m.group(1).rstrip(), pg)
    for n, x in enumerate(keys):
        ks = x if isinstance(x, (list, tuple)) else [x]
        la, en, pgs = PR.prow(ks, None, None, head=A.psalm_head(ks[0]), nogloria=('', pg[0], True)); la = la.rstrip(); en = en.rstrip()
        if n == 0: la = '<h>Psalmi</h>\n' + la; en = '<h>Psalms</h>\n' + en
        if n == len(keys) - 1: la += '\n<r>Ant.</r> ' + m.group(2); en += '\n' + A.english('<r>Ant.</r> ' + m.group(2))[0]
        SE.add(d, H, la, pgs + pg[-1:], en=en)
    rest = bl[k + 1:]
    for i, x in enumerate(rest):
        if x['t'] == 'Oratio Fidélium, ut supra.':
            o = blocks(1825, 1825); j = next(n for n, y in enumerate(o) if y['t'].startswith('Fidélium Deus')); rest = rest[:i] + [dict(x, t='Oratio'), dict(o[j])] + rest[i + 1:]; break
    if H == 'Prima':
        i = next(n for n, x in enumerate(rest) if x['t'].startswith('Deinde Confíteor')); SE.walk(d, H, rest[:i], e, None)
        DP = A.SEC[('dom', 'prim')] if hasattr(A, 'SEC') else SE.SEC[('dom', 'prim')]
        cb = A.blocks_between(DP, r'^Deinde, nisi Preces dicendæ fuerint', r'^¶ Quando autem Frater solus'); L = ['<n>%s</n>' % rest[i]['t']]
        for b in cb[1:]:
            t = b['t']
            if re.match(r'^(Deinde|Chorus|Respondeat|Postea|Quo finito)', t): L.append('<n>%s</n>' % t)
            else: L += [t] if 'R. Amen' not in t else [re.sub(r'\s*R\. Amen\.$', '', t), '<r>℟.</r> Amen.']
        SE.add(d, H, '<h>Confiteor</h>\n' + '\n'.join(L), [rest[i]['pg']] + [b['pg'] for b in cb[1:]]); rest = rest[i + 1:]
    rest = [dict(x, t=re.sub(r'^Deinde (?=V\. A porta)', '', x['t'])) for x in rest]
    SE.walk(d, H, rest, e, None)

# ------------------------------------------------------------------ the Office of the Dead on the four Anniversaries of the Order
def pieces(bl, rx, n=1):
    i = next(k for k, x in enumerate(bl) if re.match(rx, x['t'])); return SE.join_blocks(bl[i:i + n]), [x['pg'] for x in bl[i:i + n]]
def tail3(d, H, D, lauds=False):
    """"IN OMNI ANNIVERSARIO: Oratio prima Deus indulgentiárum ... Oratio secunda Deus véniæ, tertia Fidélium, ut supra" (p. 150*, pdf 2048): three prayers, one ending; and what follows them"""
    B = blocks(2048, 2048); i = next(k for k, x in enumerate(B) if x['t'].startswith('IN OMNI ANNIVERSARIO')); o1 = next(x for x in B[i:] if x['t'].startswith('Deus indulgentiárum'))
    if not B[i + 3]['t'].startswith('Oratio secunda Deus véniæ, tertia Fidélium'): raise SystemExit('p. 150*: ' + B[i + 3]['t'])
    o2 = next(x for x in B if x['t'].startswith('Deus, véniæ largítor')); f = fidelium()
    fi = re.sub(r'\s*R\. Amen\.$', '\n<r>℟.</r> Amen.', SE.join_blocks(f)); an = '<n>In omni Anniversario:</n>\n<r>Oratio prima</r>\nOrémus.\n%s\n<r>Oratio secunda</r>\n%s\n<r>Oratio tertia</r>\n%s' % (o1['t'], o2['t'], fi)
    if lauds: SE.add(d, H, '<h>Orationes</h>\n<n>Orationes dicantur ut in Vesperis.</n>\n' + an, [2062, 2048], note='p. 164* (pdf 2062); the prayers of p. 150* (pdf 2048), read on the page images 22 Dec 2026')
    else:          # the whole list of the page, in its order (Joseph, 22 Dec 2026: nothing is left out): what is for another day or another person with the Full rubrics, the Anniversary always
        G = lambda n, rx: next(re.sub(r'(?<=[a-zéó])-(?=[a-z])', '', x['t']) for x in blocks(n, n) if re.match(rx, x['t'])); ff = lambda t: '\n'.join('⟦f⟧' + l for l in t.split('\n')); us = '<n>Oratio secunda Deus, véniæ, tertia Fidélium, ut supra.</n>'
        ps = SE.join_blocks([x for x in blocks(2048, 2049) if x['t'].startswith(('tuis, ad perpétuæ', 'Deus, véniæ largítor'))][1:])
        import difflib
        if difflib.SequenceMatcher(None, ps, o2['t'], autojunk=False).ratio() < .97: raise SystemExit('p. 150*-151*: ' + ps)
        ps = o2['t']          # the same prayer printed twice, two letters read otherwise the second time; both seen on the page images
        SE.add(d, H, '<h>Orationes</h>\n<n>Orationes vero hoc ordine dicantur:</n>\n' + ff('<r>Pro præsenti sive pro uno Defuncto</r>\n<n>Si Episcopus fuerit aut Sacerdos,</n>\n<r>Oratio prima</r>\n' + G(2047, 'Deus, qui inter apost') +
               '\n<r>Oratio secunda</r>\n' + o2['t'] + '\n<r>Oratio tertia</r>\n' + fi + '\n<n>Si alius quicumque Vir fuerit,</n>\n<r>Oratio prima</r>\n' + G(2048, 'Inclína Dómine') + '\n' + us + '\n<n>Si vero Femina fuerit</n>\n<r>Oratio prima</r>\n' +
               G(2048, 'Quæsumus Dómine') + '\n' + us) + '\n' + an + '\n<n>%s</n>\n' % G(2048, '¶ Si simul eveniant').lstrip('¶ ') + ff('<r>Pro Defunctis Fratribus, Sororibus, Familiaribus et Benefactoribus</r>\n<r>Oratio</r>\n' + ps +
               '\n<r>Oratio secunda</r>\n' + G(2049, 'Deus, qui nos patrem') + '\n<r>Oratio tertia</r>\n' + fi), [2047, 2048, 2049], note='the prayers in the order of the page, pp. 149*-151* (pdf 2047-2049), read on the page images 22 Dec 2026')
    Q = blocks(2049, 2049); q = next(x for x in Q if x['t'].startswith('Finita ultima Oratione')); z, zp = pieces(Q, r'^Postea dicatur Pater')
    SE.add(d, H, '<n>%s</n>\nRequiéscant in pace.\n<r>℟.</r> Amen.\n<n>%s</n>' % (re.sub(r'\s*Requiéscant in pace\. R\. Amen\.$', '', q['t']).rstrip('.') + ':', z), [q['pg']] + zp)
def anniversary_office(d):
    """the Office of the Dead said on the Anniversary beside the Office of the day (Vespers, Matins of nine lessons, Lauds; pp. 146*-164*, pdf 2044-2062, every page read on its image 22 Dec
    2026), as a section of its own, day.h['Defunctorum']: "dicendum est choraliter in quatuor Anniversariis Ordinis, pro quibus a choro absentes illud infra hebdomadam respectivam privatim,
    licet in partes divisum, recitare tenentur ... Officium debet esse persolutum ante Missam pro Defunctis" (p. 146*); § XLIII (p. [48], pdf 68). The page gives it no rite ("ritu Duplici" is
    printed only for All Souls, p. 1744): the antiphons are given as in every other Office of the site"""
    H = 'Defunctorum'
    if H in d.h: return
    nogl = requiem(); D = fix(blocks(2044, 2062)); A._used.clear()
    a, ap = pieces(D, r'^Dici solet in choro'); b, bp = pieces(D, r'^¶ Si in Hora canonica', 2); c, cp = pieces(D, r'^¶ Si autem Prostrationes non')
    SE.add(d, H, '<h>Officium Defunctorum</h>\n<n>%s</n>\n⟦c⟧<n>%s</n>\n⟦c⟧<n>%s</n>' % (a, b.lstrip('¶ '), c.lstrip('¶ ')), ap + bp + cp, note='said beside the Office of the day; the day: p. 146* (pdf 2044), as in the rubric')
    v = seg(D, r'^AD VESPERAS$', r'^Orationes vero hoc ordine'); SE.add(d, H, '<h>Ad Vesperas</h>\n<n>%s</n>' % v[0]['t'], [v[0]['pg']])
    v = [dict(x, t=re.sub(r'\s*Orémus\.$', '', x['t'])) for x in v[1:]]
    SE.walk(d, H, v, d.e, nogl, ant_note=AN); tail3(d, H, D)
    m = seg(D, r'^AD MATUTINUM$', r'^IN I NOCTURNO'); SE.add(d, H, '<h>Ad Matutinum</h>\n<n>%s</n>' % SE.join_blocks(m), [x['pg'] for x in m])
    for k, (x0, x1) in enumerate(((r'^IN I NOCTURNO$', r'^IN II NOCTURNO$'), (r'^IN II NOCTURNO$', r'^IN III NOCTURNO$'), (r'^IN III NOCTURNO$', r'^Immediate inchoëtur'))):
        S = seg(D, x0, x1); S = [x for x in S if x['t'] != 'AD LAUDES']; i = next(n for n, x in enumerate(S) if x['t'].startswith('Pater noster. Et ne nos')); n0 = len(d.h[H])
        SE.walk(d, H, S[:i], d.e, nogl, ant_note=AN)
        r = d.h[H][n0]; t = d.b[r[0]]; SE.swap(d, H, r, '<h>Nocturnus %s</h>\n' % ('I', 'II', 'III')[k] + t, d.k[r[0]], en='<h>Nocturn %s</h>\n' % ('I', 'II', 'III')[k] + d.b[r[1]])
        SE.add(d, H, '<n>Pater noster.</n>\n<r>℣.</r> Et ne nos indúcas in tentatiónem.\n<r>℟.</r> Sed líbera nos a malo.', [S[i]['pg']])
        L = []
        for x in S[i + 1:]:          # "Lectio iij | Job 10", the two ends of one line read apart (p. 154*, pdf 2052)
            if L and re.match(r'^Lectio [ijvx]+$', L[-1]['t']) and re.match(r'^Job \d+$', x['t']): L[-1] = dict(L[-1], t=L[-1]['t'] + ' ' + x['t'])
            else: L.append(x)
        if k == 2:
            j = next(n for n, x in enumerate(L) if x['t'].startswith('R. ix.')); SE.walk(d, H, L[:j], d.e, nogl, first=7); R = L[j:]
            ls = ['<h>Responsorium ix</h>', '<r>℟.</r> ' + re.sub(r'^R\. ix\.\s*', '', R[0]['t'])]
            for x in R[1:]:
                t = re.sub(r'^V\. ', '', x['t']); y, _, z = t.partition(' — ')
                y, _, z2 = y.partition(' R. ') if not z else (y, '', ''); ls += ['<r>℣.</r> ' + y] + (['<r>℟.</r> ' + (z or z2)] if z or z2 else [])
            if len([x for x in ls if x.startswith('<r>℣')]) != 3: raise SystemExit('Officium Defunctorum: R. ix')
            SE.add(d, H, '\n'.join(ls), [x['pg'] for x in R])
        else: SE.walk(d, H, L, d.e, nogl, first=(1, 4)[k])
    i = next(n for n, x in enumerate(D) if x['t'].startswith('Immediate inchoëtur')); j = next(n for n in range(i, len(D)) if D[n]['t'].startswith('¶ Quando Officium in choro')); D[i]
    SE.add(d, H, '<h>Ad Laudes</h>\n<n>%s</n>' % D[i]['t'], [D[i]['pg']])
    L = [dict(x, t=re.sub(r'\s*Orémus\.$', '', x['t'])) for x in D[i + 1:j] if not x['t'].startswith('Orationes dicantur ut in Vesperis')]
    SE.walk(d, H, L, d.e, nogl, ant_note=AN); tail3(d, H, D, True)
    e = next(n for n in range(j, len(D)) if D[n]['t'].startswith('R. Amen. Deinde Pater noster')); SE.add(d, H, '⟦c⟧<n>%s</n>' % re.sub(r'\b([RV])\. (?=[A-ZÁÉÍÓÚ])', lambda m: {'R': '℟. ', 'V': '℣. '}[m.group(1)], SE.join_blocks(D[j:e + 1]).lstrip('¶ ')), [x['pg'] for x in D[j:e + 1]])
    for r in list(d.h[H]):          # the small rubrics and the titles as this place prints them: p. 147* (pdf 2045), after the first psalm; p. 148* (2046), p. 163* (2061), p. 162* (2060), page images 22 Dec 2026
        la, en = d.b[r[0]], d.b[r[1]]; rq = '\nRéquiem ætérnam dona eis Dómine: * et lux perpétua lúceat eis.'
        if '<r>Psalmus 114</r>' in la:
            L, E = la.split('\n'), en.split('\n'); k = next(n for n, x in enumerate(L) if x == rq[1:]); L.insert(k + 1, '<n>Iste ℣. dicatur in fine singulorum Psalmorum et Canticorum, nisi aliter notatum fuerit.</n>'); E.insert(k + 1, '<n>%s</n>' % A.EN_PREP); la, en = '\n'.join(L), '\n'.join(E)
        elif la.startswith(('<h>Canticum: Magnificat</h>', '<h>Canticum: Benedictus</h>')):
            la = la.replace('</h>\n', '</h>\n<n>Immediate sequitur</n>\n', 1).replace('Canticum B. Mariæ V. Lucæ I<', 'Canticum B. Mariæ V. Luc. 1<').replace('Canticum Zachariæ. Luc. I<', 'Canticum Zachariæ. Lucæ 1<'); en = en.replace('</h>\n', '</h>\n<n>%s</n>\n' % A.EN_PREP, 1)
        elif '<r>Canticum Ezechiæ</r>\n<r>Is. 38, 10-20</r>' in la: la = la.replace('<r>Canticum Ezechiæ</r>\n<r>Is. 38, 10-20</r>', '<r>Canticum Ezechiæ Regis</r>\n<r>Isaiæ 38</r>')
        if la != d.b[r[0]]: SE.swap(d, H, r, la, d.k[r[0]], en=en)
    for r in list(d.h[H]):
        if d.b[r[0]].startswith('<n>¶ '): SE.swap(d, H, r, d.b[r[0]].replace('<n>¶ ', '<n>', 1), d.k[r[0]])
    Z.en_final(d)
