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
