#!/usr/bin/env python3
"""1954 Office: the Vigil of Pentecost, the Sunday and its octave (Breviarium S.O.P. 1924, pp. 674-702, pdf 752-782).

Called by paschal24.DAY (python3 tools/office/b24/paschal24.py 2027-05-15 ...); it sets out the pieces these days print and leaves the Hours to
paschal24's functions. Page 689 (pdf 767) is covered in the scan by a pasted leaf: its pieces (the versicle of Terce, Sext, None, the beginning of
the II Vespers) come from the Breviary of 1909 (Joseph's ruling), fix/t1909.json "766.5"; what can be read beside the leaf agrees with them."""
import re
import assemble24 as A, sancti24 as Z, stream24 as S, season24 as SE, paschal24 as PA, proper24 as PR
from sancti24 import P, noted
cite = S.cite
FER = {50: (771, 773, r'^FERIA SECUNDA', r'^FERIA TERTIA'), 51: (773, 775, r'^FERIA TERTIA', r'^FERIA QUARTA'), 52: (775, 777, r'^FERIA QUARTA', r'^FERIA QUINTA'),
       53: (777, 779, r'^FERIA QUINTA', r'^FERIA SEXTA'), 54: (779, 780, r'^FERIA SEXTA', r'^SABBATO'), 55: (780, 782, r'^SABBATO', r'^IN FESTO SS\. TRINITATIS')}
def blocks(a, b): return [dict(x, t=re.sub(r'\s+', ' ', x['t']).strip()) for x in S.blocks(a, b)]
def unit(a, b, s, e_):
    bl = blocks(a, b); i = Z.find(bl, s); j = Z.find(bl, e_, i) if e_ else len(bl)
    if i is None or j is None: raise SystemExit('pent24: %s not found' % s)
    return bl[i:j]
VIG = lambda: unit(752, 757, r'^SABBATO IN VIGILIA', None)
FEST = lambda: unit(758, 771, r'^DOMINICA PENTECOSTES', r'^FERIA SECUNDA')
def part(bl, s, e_=None):
    i = Z.find(bl, s)
    if i is None: raise SystemExit('pent24: %s not found' % s)
    j = Z.find(bl, e_, i) if e_ else None
    return bl[i:j if j is not None else len(bl)]
def one(bl, rx, strip=None):
    """a piece with the blocks that only finish it"""
    i = Z.find(bl, rx)
    if i is None: raise SystemExit('pent24: %s not found' % rx)
    xs = [bl[i]]
    for x in bl[i + 1:i + 3]:
        if x['t'][:1].islower(): xs.append(x)
        else: break
    t = SE.join_blocks(xs)
    return P([re.sub(strip, '', t) if strip else t], [x['pg'] for x in xs])
def ant(bl, rx):
    p = one(bl, rx); t = p['l'][0]; t = t[re.search(r'\bAnt\b\.? ?', t).end():]
    return dict(p, l=[re.sub(r'\s*(Psalm\w* (Dóminus regnávit|Legem pone|ut in).*|Cap\. Regi,.*|¶ Et dicatur.*)$', '', t)])
def cap(bl, title='Act. 2', start=None):
    i = Z.find(bl, r'^Capitulum') if start is None else start
    xs = []; k = i + 1
    while k < len(bl) and not re.match(r'^(R\.|Hymnus|V\.|Ad |Oratio|AD )', bl[k]['t']): xs.append(bl[k]); k += 1
    xs = [x for x in xs if not re.match(r'^Act\. \S+$', x['t'])]
    m = re.search(r'Act\. ?(\S+)', ' '.join(b['t'] for b in bl[i:i + 2])); n = {'I': '1', 'l': '1'}.get(m.group(1), m.group(1))
    return P(['<r>Act. %s</r>' % n, SE.join_blocks(xs)], [x['pg'] for x in xs])
def hymn(bl, start=0):
    i = Z.find(bl[start:], r'^Hymnus$') + start; xs = []
    for x in bl[i + 1:]:
        xs.append(x)
        if re.search(r'(^|\s)Amen\.?$', x['t']) or x['t'].startswith('Dudum. Sit laus, etc.'): break
    ls = [x['t'] for x in xs]; pg = [x['pg'] for x in xs]; out = []
    for l in ls:          # a strophe the reader cut in two ("Scandens tribúnal déxteræ" | "Patris: potéstas ...", pdf 752)
        if out and not re.search(r'[.:;?!,]$', out[-1]): out[-1] += ' ' + l
        else: out.append(l)
    return P([('<n>%s</n>' % l) if l.startswith('Hic genuflectitur') else re.sub(r'(?<=, )\. ', '', l) for l in out], pg)
TWO = r'^Dudum sacráta péctora'
def strophes():
    bl = FEST(); i = Z.find(bl, TWO); r = Z.find(bl, r'^¶ Istæ duæ ultimæ Strophæ dicantur')
    return bl[i], bl[i + 1], bl[r], bl[r + 1]
def psalms_printed(bl, i0, i1):
    out = []; i = i0
    while i < i1:
        if re.match(r'^Psalmus (\d+|[IVX]+)$', bl[i]['t']):
            ks, h, vs, j, ratio = SE.psalm_unit(bl, i)
            if ratio < 0.85 and not (h == 'Psalmus 14'): raise SystemExit('pent24: %s as printed differs from the Psalter (%.2f)' % (h, ratio))
            out.append(tuple(ks)); i = j
        else: i += 1
    return out
def hours(bl):
    """{hk: {'ant','cap','rbr','V','hymn'?}} from AD TERTIAM, AD SEXTAM, AD NONAM"""
    H = {}
    for hk, s, e_ in (('tert', r'^AD TERTIAM', r'^AD SEXTAM'), ('sext', r'^AD SEXTAM', r'^AD NONAM'), ('non', r'^AD NONAM', r'^AD (II )?VESPERAS|^¶ Idem modus|^DOMINICA')):
        q = part(bl, s, e_); r = Z.find(q, r'^R\. ')
        H[hk] = {'ant': ant(q, r'^Ant\. '), 'cap': cap(q), 'rbr': one(q, r'^R\. '), 'V': one(q[r + 1:], r'^V\. ')}
        if Z.find(q, r'^Hymnus$') is not None: H[hk]['hymn'] = hymn(q)
    return H
def lessons(bl):
    L = Z.nlessons(bl, 1); R = Z.nresps(bl, 1)
    if len(L) != 3 or sorted(R) != [1, 2, 3]: raise SystemExit('pent24: %d lessons, RR %s' % (len(L), sorted(R)))
    return dict(enumerate(L, 1)), R
def vigil(date, e):
    bl = VIG(); M = part(bl, r'^AD MATUTINUM', r'^AD LAUDES'); L = part(bl, r'^AD LAUDES', r'^Post Orationem, dicto Dóminus'); L3, R3 = lessons(M)
    k = Z.find(M, r'^IN NOCTURNO'); a = Z.find(M, r'^Ant\. Dóminus in cælo'); v = M[a + 1]
    if not v['t'].startswith('ascéndens Christus in altum'): raise SystemExit('Vigil of Pentecost: the versicle of Matins not read as expected')
    vt = re.sub(r'^ascéndens (.*?allelúia\.) (.*)$', r'V. Ascéndens \1 R. \2', v['t'])          # "V. Ascéndens ... R. Captívam": the signs not read (p. 676, pdf 754)
    al = one(bl, r'^Ante Laudes V\. '); hs = hours(bl); b1 = ant(L, r'^Super Psalmos sola Ant')
    pv = next(x for x in bl if x['t'].startswith('Ant. Viri Galilæi') and 'Cap. Regi' in x['t'])
    O = {'names': None, 'oratio': Z.piece_oratio(L), 'inv': one(M, r'^Invitatorium'), 'hymn_mat': hymn(M), 'noct': (psalms_printed(M, k, a), P([A.ant_text(M[a]['t'])], [M[a]['pg']]), P([vt], [v['pg']])),
         'L': L3, 'R': R3, 'ante': al, 'ps': 'own', 'laud_sola': b1, 'laud_note': '"Super Psalmos sola Ant. ... Psalmus Dóminus regnávit, cum ceteris, pag. 11" (p. 677, pdf 755)', 'laud_cap': cap(L), 'laud_hymn': hymn(L), 'laud_V': one(L, r'^V\. A summo'),
         'bened': one(L, r'^Ad Benedictus'), 'hours': hs, 'laud_ants': [ant([pv], r'^Ant\.'), hs['tert']['ant'], hs['sext']['ant'], None, hs['non']['ant']], 'questions': []}
    g = part(bl, r'^Secúndum Joánnem C\. 14'); O['pretiosa'] = PA.noct_gospel(L3[1], 'the Gospel printed "AD PRETIOSA" (p. 678, pdf 756), the one of the lessons')
    return O
def fest(date, e):
    bl = FEST(); M = part(bl, r'^AD MATUTINUM', r'^AD LAUDES'); L = part(bl, r'^AD LAUDES', r'^AD PRIMAM'); L3, R3 = lessons(M)
    k = Z.find(M, r'^IN NOCTURNO'); v = Z.find(M, r'^V\. Repléti sunt', k); s1, s2, rb, rb2 = strophes()
    hm = hymn(M); l = hm['l']; cue = l.pop()
    if not cue.startswith('Dudum. Sit laus'): raise SystemExit('Pentecost, Matins: the hymn not read as expected')
    hm = dict(hm, l=l + [s1['t'], s2['t'], 'Amen.'], pg=hm['pg'] + [s1['pg']], note='"%s" (p. 682, pdf 760)' % cue)
    ants = [P([A.ant_text(re.sub(r'^Ant (?=[A-Z])', 'Ant. ', x['t']))], [x['pg']]) for x in M[k:v] if re.match(r'^Ant\.? ', x['t'])]; ps = psalms_printed(M, k, v)
    if len(ants) != 3 or len(ps) != 3: raise SystemExit('Pentecost, Matins: %d antiphons, %d psalms' % (len(ants), len(ps)))
    q = [dict(b, t=re.sub(r'^([1-5I])\.? (?=[A-ZÁÉ])', r'\1. ', b['t'])) for b in L]; a5 = Z.lauds_ants5(q)
    if not a5: raise SystemExit('Pentecost: the five antiphons of Lauds not read')
    return {'names': None, 'oratio': Z.piece_oratio(L), 'inv': one(M, r'^Invitatorium'), 'hymn_mat': hm, 'noct': (ps, ants, P([M[v]['t']], [M[v]['pg']])), 'L': L3, 'R': R3, 'ante': one(bl, r'^Ante Laudes V\. '),
            'ps': 'own', 'laud_ants': a5, 'laud_note': '"Psalmus Dóminus regnávit, cum ceteris, pag. 11" (p. 687, pdf 765)', 'laud_cap': cap(L), 'laud_hymn': hymn(L), 'laud_V': one(L, r'^V\. Spíritus Paráclitus'),
            'bened': one(L, r'^Ad Benedictus'), 'hours': hours(bl), 'questions': [], 'pretiosa': PA.noct_gospel(L3[1], PA.PRN)}
def octave(date, e):
    n = PA.days(date); bl = unit(*FER[n]); F = fest(date, e); pn = S.cite([FER[n][0]], False)
    M = part(bl, r'AD MATUTINUM$', r'^AD LAUDES'); L = part(bl, r'^AD LAUDES', r'^IN VESPERIS' if n < 55 else None); L3, R3 = lessons(M)
    a = ant(M, r'^Super Psalmos sola Ant'); v = one(M, r'^V\. (Repléti|Loquebántur|Spíritus Dómini)')
    b1 = ant(L, r'^Super Psalmos sola Ant'); cu = next(x for x in L if x['t'].startswith('Capitulum, Hymnus et V. ut in Festo')); hc = next(x for x in M if x['t'].startswith('Hymnus Jam Christus astra'))
    ct = '"%s" (%s)' % (cu['t'], cite([cu['pg']], False))
    O = dict(F, oratio=Z.piece_oratio(L), inv=one(M, r'^Invitatorium'), hymn_mat=noted(F['hymn_mat'], '"%s" (%s)' % (hc['t'], cite([hc['pg']], False))), noct=(F['noct'][0], a, v), noct_note='"Super Psalmos sola Ant. ... Psalmi ut in Nocturno Festi"',
             L=L3, R=R3, ante=one(bl, r'^Ante (I\. )?[Ll]audes V\. '), laud_sola=b1, laud_note='"Super Psalmos sola Ant. ... Psalmus Dóminus regnávit, cum ceteris, pag. 11"', laud_cap=noted(F['laud_cap'], ct), laud_hymn=noted(F['laud_hymn'], ct), laud_V=noted(F['laud_V'], ct),
             bened=one(L, r'^Ad Benedictus'), pretiosa=PA.noct_gospel(L3[1], PA.PRN))
    O['ante'] = dict(O['ante'], l=[re.sub(r'^Ante I\. laudes', 'Ante Laudes', O['ante']['l'][0])])
    r9 = next(x for x in FEST() if x['t'].startswith('¶ Idem modus servetur ad Horas'))
    O['hours'] = {k: dict(h, rbr=noted(h['rbr'], '"%s" (the Breviary of 1909, p. 569; p. 689 of 1924, pdf 767, has the ends of these lines)' % r9['t'].lstrip('¶ '))) for k, h in F['hours'].items()}
    return O
def vespers1():
    """the I Vespers of Pentecost (pp. 680-682, pdf 758-760)"""
    bl = part(FEST(), r'^AD I VESPERAS', r'^AD MATUTINUM'); rb = next(x for x in bl if x['t'].startswith('Omissis Psalmis Laudáte púeri'))
    a = Z.find(bl, r'^Ant\. Veni Sancte'); ps = psalms_printed(bl, 0, a)
    if len(ps) != 3: raise SystemExit('Pentecost, I Vespers: %d psalms' % len(ps))
    an = ant(bl, r'^Ant\. Veni Sancte')
    return {'names': None, 'ps': ([k for p in ps for k in p], an, '"%s" (p. 680, pdf 758)' % rb['t'].rstrip(':')), 'cap': cap(bl), 'resp': one(bl, r'^R\. Repléti sunt omnes'), 'hymn': hymn(bl), 'V': one(bl, r'^V\. Repléti'),
            'magn': one(bl, r'^Ad Magnificat'), 'oratio': Z.piece_oratio(bl), 'two': True}
def vespers2(n):
    """the Vespers of the Sunday, said so to the Friday (p. 691, pdf 771)"""
    F = FEST(); bl = part(F, r'^AD II VESPERAS'); a = Z.find(bl, r'^Ant\. Dum compleréntur'); ps = psalms_printed(bl, 0, a)
    if len(ps) != 3: raise SystemExit('Pentecost, II Vespers: %d psalms' % len(ps))
    rb = next(x for x in bl if x['t'].startswith('Dicantur tres tantum Psalmi')); rd = next(x for x in bl if x['t'].startswith('¶ Idem modus servetur in Vesperis'))
    V = {'names': None, 'ps': ([k for p in ps for k in p], ant(bl, r'^Ant\. Dum compleréntur'), '"%s"' % rb['t'].rstrip(':') + ('; "%s" (p. 691, pdf 771)' % rd['t'].lstrip('¶ ') if n > 49 else '')), 'cap': cap(bl), 'hymn': hymn(bl), 'V': one(bl, r'^V\. Repléti'),
         'magn': one(bl, r'^Ad Magnificat'), 'oratio': Z.piece_oratio(bl), 'two': True}
    if n > 49: f = part(unit(*FER[n]), r'^IN VESPERIS'); V['magn'] = one(f, r'^Ad Magnificat'); V['oratio'] = Z.piece_oratio(part(unit(*FER[n]), r'^AD LAUDES', r'^IN VESPERIS'))
    return V
def day(date, e):
    A._used.clear(); n = PA.days(date)
    O = vigil(date, e) if n == 48 else fest(date, e) if n == 49 else octave(date, e)
    d = A.Day(date, e)
    PA.matins(d, O, dict(e, teDeum=True)); PA.lauds(d, O, e); PA.prime(d, O, e); PA.minor(d, O, e)
    if n == 55:          # the I Vespers and Compline of the Holy Trinity
        f = Z.wd(date); Z.vespers_any(d, e, f, Z.vesp_of(date, e)); Z.compline24(d, e, 'dom' if e['completorium']['psalms'] == 'dom' else f); Z.compl_of_vespers(d, date, e)
    else:
        VO = vespers1() if n == 48 else vespers2(n)
        PA.vespers(d, VO, e, PA.memoriae(e['vesperae']['memoriae'], date, 'vesp', VO)); PA.compline(d, e)
    for q in O.get('questions', []): d.question(*q[:4], **(q[4] if len(q) > 4 else {}))
    Z.en_final(d)
    return d
TITLES = {48: 'Sabbatum in Vigilia Pentecostes', 50: 'Feria II infra Octavam Pentecostes', 51: 'Feria III infra Octavam Pentecostes', 52: 'Feria IV Quatuor Temporum Pentecostes', 53: 'Feria V infra Octavam Pentecostes',
          54: 'Feria VI Quatuor Temporum Pentecostes', 55: 'Sabbatum Quatuor Temporum Pentecostes'}
