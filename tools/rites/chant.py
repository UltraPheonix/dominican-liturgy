#!/usr/bin/env python3
"""chant.py: the chant of the rites (Joseph, 22 Dec 2026: "Make sure that the rites that need chant have chant", "Make sure that all the chant also makes it on the library").
Writes data/rites/chant.json (for js/rites.js), data/chant/op/Ta1-5.gabc and gabc/op13-tedeum.gabc (the Te Deum), gabc/op-hyf-o7240.gabc (Veni Creator whole).

What the books say is sung: at the clothing the hymn Veni Creator (Processionarium 1913 p. 148, 1930 p. 153) and the Te Deum (1913 p. 147, 1930 p. 154 "cantetur"), and nothing else in the rites that stand
on the site so far. The Anointing is said (the Our Father "sine nota"), the Professions and the blessings are spoken ("dicat"). For the antiphons of the blessings that have a melody in the Order's own books
the chant is offered folded, with its book. "O lumen Hespériæ" (Formularium p. 14) has no melody in any book here.

The Te Deum was read note by note from three books, 22 Dec 2026, by a reader of the staves and by eye: Processionarium 1913 pp. 120-123, Processionarium 1930 pp. 120-124, Antiphonarium 1933 pp. 140*-143*.
The notes are the same in all three. The bars of 1930 and 1933 are the same; 1913 has the small strokes between the words as well. (The file the site had before, from GregoBase, had "ventúrus" the wrong way
round, two liquescents upside down, and a quilisma in "ergo" that no book prints.)"""
import json, os, re
W = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TD33 = """(c4) Te(e) De(gh)um(h) (::) lau(hg~)dá(hj)mus:(ih) (:) te(e) Dó(gh)mi(h)num(h) con(g)fi(hi)té(iHG)mur.(g) (::)
Te(gi) æ(h)tér(j)num(i) Pa(hi)trem,(h) (:) o(e)mnis(g) ter(h)ra(h) ve(g)ne(hi)rá(iHG)tur.(g) (::)
Ti(gi)bi(h) o(j)mnes(i) An(hi)ge(hg)li,(h) (:) ti(e)bi(g) cæ(h)li(h) et(h) u(h)ni(h)vér(h)sæ(h) Po(g)te(hi)stá(iHG)tes,(g) (::)
Ti(gi)bi(h) Ché(j)ru(i)bim(h) et(h) Sé(hi)ra(hg)phim(h) (:) in(e)ces(g)sá(h)bi(h)li(h) vo(h)ce(g) pro(hi)clá(iHG)mant:(g) (::)
San(ghj)ctus,(ih) (::) San(eghj)ctus,(ih) (::) San(eghj)ctus,(ih) (:) Dó(h)mi(h)nus(h) De(g)us(hi) Sá(i)ba(hg)oth.(g) (::)
Ple(gi)ni(h) sunt(h) cæ(j)li(i) et(h) ter(hi)ra(h) (:) ma(e)je(g)stá(h)tis(h) gló(h)ri(g)æ(hi) tu(iHG)æ.(g) (::)
Te(gih) glo(j)ri(i)ó(hi)sus(h) (:) A(h)po(h)sto(h)ló(g)rum(hi) Cho(iHG)rus,(g) (::)
Te(gih) Pro(j)phe(i)tá(hi)rum(h) (:) lau(h)dá(h)bi(g)lis(hi) nú(i)me(hg)rus,(g) (::)
Te(gih) Már(j)ty(i)rum(h) can(h)di(h)dá(hi)tus(h) (:) lau(h)dat(g) ex(hi)ér(i)ci(hg)tus.(g) (::)
Te(gi) per(h) or(j)bem(i) ter(h)rá(hi)rum(h) (:) san(e)cta(gh) con(h)fi(h)té(h)tur(g) Ec(hi)clé(i)si(hg)a:(g) (::)
Pa(ghj)trem(ih) (:) im(h)mén(h)sæ(h) ma(g)je(hi)stá(iHG)tis,(g) (::)
Ve(gi)ne(h)rán(j)dum(i) tu(h)um(h) ve(hi)rum(h) (:) et(h) ú(h)ni(g)cum(hi) Fí(i)li(hg)um,(g) (::)
San(ghj)ctum(ih) quo(hi)que(h) (:) Pa(h)rá(hg)cli(h)tum(hi) Spí(i)ri(hg)tum.(g) (::)
Tu(gh) Rex(h) gló(hg)ri(h)æ,(hi) (;) Chri(g)ste.(e) (::)
Tu(e) Pa(gh)tris(h) (;) sem(h)pi(h)tér(hg)nus(h) es(hi) Fí(g)li(e)us.(e) (::)
Tu,(e) ad(g) li(h)be(h)rán(h)dum(h) su(h)sce(h)ptú(g)rus(hi) hó(i)mi(hg)nem,(h) (::) non(e) hor(g)ru(h)í(h)sti(h) Vír(hg~)gi(h)nis(hi) ú(g)te(e)rum.(e) (::)
Tu(e) de(g)ví(h)cto(h) mor(h)tis(g) a(hi)cú(i)le(hg)o,(h) (:) a(e)pe(g)ru(h)í(h)sti(h) cre(h)dén(i)ti(h)bus(h) (;) re(hg~)gna(h) cæ(hi)ló(g)rum.(e) (::)
Tu(e) ad(g) déx(h)te(h)ram(h) De(g)i(hi) se(hg)des(h) (:) in(h) gló(hg)ri(h)a(hi) Pa(g)tris.(e) (::)
Ju(gh)dex(h) cré(i)de(h)ris(h) (;) es(hg)se(h) ven(hi)tú(g)rus.(e) (::)
Te(e) er(gh~)go(h) quǽ(h)su(h)mus,(h) (;) tu(h)is(h) fá(h)mu(g)lis(hi) súb(i)ve(hg)ni,(h) (:) quos(e) pre(g)ti(h)ó(h)so(h) sán(i)gui(h)ne(hg) re(h)de(hi)mí(g)sti.(e) (::)
Æ(f)tér(fe)na(df) fac(eDC) (;) cum(c) San(e)ctis(f) tu(g)is(g) (;) in(g) gló(g)ri(g)a(g) nu(h)me(f)rá(gFE)ri.(e) (::)
Sal(c)vum(df) fac(f) pó(f)pu(f)lum(f) tu(f)um,(f) Dó(d)mi(f)ne,(eDC) (:) et(c) bé(df)ne(f)dic(f) (;) he(f)re(fe)di(d)tá(f)ti(gh) tu(gFE)æ.(e) (::)
Et(f) re(fe)ge(d) e(f)os,(eDC) (;) et(c) ex(df)tól(f)le(d) il(g)los(g) (;) us(g)que(g) in(h) æ(f)tér(gFE)num.(e) (::)
Per(e) sín(g)gu(h)los(hg) di(hj)es(ih) (:) be(h)ne(hg)dí(hi)ci(g)mus(g) te.(e) (::)
Et(e) lau(g)dá(h)mus(h) no(h)men(h) tu(h)um(g) in(hi) sǽ(i)cu(hg)lum,(h) (:) et(h) in(h) sǽ(hg)cu(h)lum(hi) sǽ(g)cu(e)li.(e) (::)
Di(e)gná(g)re,(h) Dó(h)mi(h)ne,(g) (;) di(hi)e(i) i(hg)sto(h) (:) si(e)ne(g) pec(h)cá(h)to(h) nos(hg) cu(h)sto(hi)dí(g)re.(e) (::)
Mi(e)se(g)ré(h)re(h) no(g)stri,(hi) Dó(i)mi(hg)ne:(h) (:) mi(h)se(hg)ré(h)re(hi) no(g)stri.(e) (::)
Fi(e)at(g) mi(h)se(h)ri(h)cór(h)di(h)a(h) tu(h)a,(h) Dó(h)mi(g)ne,(hi) su(i)per(hg) nos,(h) (:) quem(e)ád(g)mo(h)dum(h) spe(h)rá(hg)vi(h)mus(hi) in(g) te.(e) (::)
In(c) te,(df) Dó(fe)mi(d)ne,(f) spe(gh)rá(gfgf)vi:(ed) (:) non(c) con(df)fún(fe)dar(dc) (;) in(f) æ(gh)tér(gfgf/fe~)num.(e) (::)"""
# the bars of 1913 after each word that has one there and not in 1930, or another: [verse from 1, word from 1, bar]; '' = the bar of 1930 is not in 1913
B13 = {1: {5: ';4'}, 2: {1: ';6', 3: ':', 5: ';4'}, 3: {1: ';6', 5: ';4', 7: ';4'}, 4: {1: ';6', 2: ';4', 6: ';4'}, 5: {4: ';4'}, 6: {2: ';6', 6: ';4'}, 7: {1: ';6', 3: ';6'}, 8: {1: ';6', 3: ';6'},
       9: {1: ';6', 2: ';4'}, 10: {1: ';6', 5: ';4', 6: ';4'}, 11: {2: ';4'}, 12: {1: ';6', 5: ';6'}, 13: {3: ';6'}, 14: {2: ';4', 3: ''}, 15: {2: ';4', 3: ';4'}, 16: {3: ';4', 4: ';6', 5: ':', 7: ';4'}, 17: {2: ';4', 5: ';4', 6: ';3', 7: ';4'},
       18: {3: ';4'}, 19: {1: ';6', 2: '', 3: ';4'}, 20: {2: ';4', 3: ';3', 5: ';6', 8: ';4', 9: ';4'}, 21: {5: ';3', 7: ';4'}, 22: {2: ';2', 4: ';2', 7: ';1', 8: ';4'}, 23: {2: ';2', 6: ';3'}, 24: {2: ';4'}, 25: {2: ';4', 4: ';4', 9: ';6'},
       26: {1: ';4', 2: ';3', 6: ';4'}, 27: {1: ';4', 4: ';4'}, 28: {1: ';4', 3: ';4', 4: ';6', 7: ';4', 8: ';4'}, 29: {2: ';2', 3: ';2'}}
TOK = re.compile(r'([^()\n]*)\(([^)]*)\)')
def words(v):
    """[[syllables], bar] of a verse"""
    out = []
    for t, n in TOK.findall(v):
        if re.fullmatch(r'[cf]b?\d', n): continue
        if re.match(r'[:;,]', n): out[-1][1] = n; continue
        if t[:1] in (' ', '') and t.strip() or not out: out.append([[], ''])
        out[-1][0].append((t.strip(), n))
    return out
def write(ws): return ' '.join(''.join('%s(%s)' % s for s in w) + (' (%s)' % b if b else '') for w, b in ws)
V33 = TD33.split('\n')
def td13():
    out = []
    for i, v in enumerate(V33, 1):
        ws = words(v)
        for k, b in B13.get(i, {}).items(): ws[k - 1][1] = b
        out.append(('(c4) ' if i == 1 else '') + write(ws).replace('ǽ', 'æ'))   # (the type of 1913 has no accented æ)
    return out
V13 = td13()
# ---- Veni Creator: the first strophe as the books print it, the others to the same notes (their words from the same pages)
NOTES = ['e f ed e fe h ih h', 'h e f h ih i j i', 'h ij hg fe hi e ef h', 'gh f ed f fgf e d e']
BARS = ['::', ':', ';', '::']
VC = ['''Ve-ni Cre-á-tor Spí-ri-tus, | Men-tes tu-ó-rum ví-si-ta, | Im-ple su-pér-na grá-ti-a | Quæ tu cre-á-sti pé-cto-ra.''',
 '''Qui Pa-rá-cli-tus dí-ce-ris, | Do-num De-i al-tís-si-mi, | Fons vi-vus, i-gnis, cá-ri-tas, | Et spi-ri-tá-lis ún-cti-o.''',
 '''Tu se-pti-fór-mis mú-ne-re, | Dex-træ De-i tu dí-gi-tus, | Tu ri-te pro-mís-sum Pa-tris, | Ser-mó-ne di-tans gút-tu-ra.''',
 '''Ac-cén-de lu-men sén-si-bus, | In-fún-de_a-mó-rem cór-di-bus, | In-fír-ma no-stri cór-po-ris, | Vir-tú-te fir-mans pér-pe-ti.''',
 '''Ho-stem re-pél-las lón-gi-us, | Pa-cém-que do-nes pró-ti-nus: | Du-ctó-re sic te præ-vi-o, | Vi-té-mus o-mne nó-xi-um.''',
 '''Per te sci-á-mus da Pa-trem, | No-scá-mus at-que Fí-li-um, | Te u-tri-ús-que Spí-ri-tum, | Cre-dá-mus o-mni tém-po-re.''',
 '''Sit laus Pa-tri cum Fí-li-o, | San-cto si-mul Pa-rá-cli-to: | No-bís-que mit-tat Fí-li-us | Cha-rís-ma san-cti Spí-ri-tus.''']
def strophe(s, ed):
    if ed != '1913': s = s.replace('præ-vi-o', 'prǽ-vi-o').replace('Cha-rís-ma san-cti', 'Cha-rís-ma San-cti')
    if ed == '1930': s = s.replace('Ve-ni Cre', 'Ve-ni, Cre')
    out = '(c3)'
    for li, (l, n, b) in enumerate(zip(s.split('|'), NOTES, BARS)):
        n = n.split(); sy = [[x.replace('_', '‿') for x in w.split('-')] for w in l.split()]; k = 0
        for w in sy:
            out += ' '
            for x in w: out += '%s(%s)' % (x, n[k]); k += 1
        assert k == len(n), (l, k, len(n))
        out += ' (%s)' % b
    return out
AMEN = ' A(efe)men.(de) (::)'   # Antiphonarium 1933, p. 13: Modus cantandi Amen post Hymnos, VII et VIII
def veni(ed): v = [strophe(s, ed) for s in VC]; v[-1] += AMEN; return v
def op(f): return open(os.path.join(W, f), encoding='utf-8').read().split('%%')[-1].strip().replace('\n', ' ')
def first(g, end):   # as far as the words the blessing prints
    i = g.index(end) + len(end); return g[:i] + ' (::)'
AS = op('gabc/7347.gabc'); VI = op('gabc/7348.gabc'); SU = op('data/chant/op/4578.gabc').replace('con(h)fu(ij)', 'con(h)fú(ij)').replace('trix :(e)', 'trix:(e)')
CH = {
 'veni13': dict(mode='8', src='Processionarium 1913, p. 148; the Amen as in the Antiphonarium of 1933, p. 13', v=veni('1913')),
 'veni30': dict(mode='8', src='Processionarium 1930, p. 153; the Amen as in the Antiphonarium of 1933, p. 13', v=veni('1930')),
 'td13': dict(mode='4', src='Processionarium 1913, pp. 120-123', v=V13), 'td30': dict(mode='4', src='Processionarium 1930, pp. 120-124', v=V33),
 'adsit': dict(mode='1', src='Ecclesiasticum Officium O.P. Triduo ante Pascha, 1927, p. 93', v=[op('gabc/op-abl-a18.gabc')]),
 'asper': dict(mode='7', src='Graduale O.P. 1950, p. V', v=[AS[:AS.index('<sp>V/</sp>')].strip()]),
 'vidi': dict(mode='8', src='Graduale O.P. 1950, p. VI', v=[VI[:VI.index('<sp>V/</sp>')].replace('*(::)', '(::)').strip()]),
 'sub': dict(mode='7', src='Completorium O.P. 1949, p. 94', v=[SU[:SU.index('<c>')].strip()]),
 'viam': dict(mode='', src='', v=[op('data/chant/op/J1-75-1.gabc')])}
CH['sub']['v'] = [CH['sub']['v'][0].replace('  ', ' ')]
CH['viam']['src'] = 'Antiphonarium O.P. 1862, vol. 1 (pdf 75)'
CH['vidi']['v'] = [CH['vidi']['v'][0].replace('  ', ' ').replace('(::Z)', '(::)')]
# ---- the giving of the veil, Processionarium 1913 pp. 152-162: read note by note from the page, 22 Dec 2026, and compared with the same pieces from other books of the Order (Antiphonary, GregoBase 6318, 6765, 6853;
# the Antiphonary of 1862, vol. 1, pdf 511-512). The bars are those of this page: ;4 the stroke through the two middle lines, ;6 the one at the top, ;1 and ;3 those between, ;2 the short one below. A second reader read all seven from the page without seeing these, and every note, syllable and liquescent agreed.
P13 = 'Processionarium 1913, '
CH.update({
 'velveni': dict(mode='8', src=P13 + 'pp. 152-153', v=['(c3) Ve(eh)ni,(f) spon(fe)sa(d) Chri(ef)sti,(e) (::) ác(g)ci(h)pe(i) co(f)ró(h)nam(g) (:) quam(i) ti(g)bi(h) Dó(ij)mi(i)nus(hg/hih) (;4) præ(f)pa(e)rá(f)vit(f) in(h) æ(gf)tér(e)num.(e) (::)']),
 'velposuit': dict(mode='7', src=P13 + 'p. 157', v=['(c3) Pó(i)su(h)it(g) (::) si(i)gnum(h) (;4) in(g) fá(i)ci(ji)em(hi) me(i)am,(e) (:) ut(d) nul(f)lum,(h) præ(g)ter(f) e(hi)um,(i) (;4) a(i)ma(i)tó(gh)rem(ih) ad(f)mít(e)tam.(e) (::)']),
 'velamo': dict(mode='7', src=P13 + 'pp. 158-159', v=['(c2) A(cd)mo(c) (::) Chri(cdfEDe)stum,(dc) (;4) in(g) cu(fe)jus(fg) thá(hg)la(fg)mum(g) (;4) in(c)tro(efghGFE)í(f)bo,(g) (:) cu(g/gf~)jus(eDC) (;2) Ma(def)ter(ed) (;1) Vir(eDC/c>)go(de) est,(dc) (;4) '
   'cu(f)jus(fED) Pa(eg)ter(g) (;4) fé(fEDC)mi(d)nam(ded) ne(c)scit,(c) (:) cu(ghg)jus(fgh) (;4) mi(j/jgh)hi(g) (;3) ór(g>)ga(ed/eghig)na(g) (;4) mo(g)du(f)lá(gh)tis(g) (;4) vó(g)ci(f)bus(ed) can(cde)tant:(dc) *(::) '
   'Quem(gh) cum(g) a(g)má(hij)ve(i)ro(hg) (;4) ca(fED)sta(cded) sum:(dc) (;4) cum(f) te(ed)tí(eg)ge(hg)ro(g) (;3) mun(hj)da(iHGF) sum:(g) (;4) cum(g) ac(f)cé(ede)pe(f)ro(eDC) (;4) vir(f/fd/ec)(;2)(eg/hg)(;4)(f/fEDC)go(de) sum.(dc) (::)',
   '(c2) <sp>V/</sp>. A(g)nu(gf)lo(ed) (;2) su(efg)o(g) (;4) sub(fe)ar(d)rhá(c)vit(ded/d) me,(c) (:) et(g) im(h)mén(i)sis(h) (;4) mo(g)ní(hg)li(fg)bus(g) (;4) or(c)ná(d)vit(efED) me.(dc) *(::) Quem.(gh) (::)']),
 'velista': dict(mode='8', src=P13 + 'p. 160', v=['(c3) I(efe)sta(de) est(e) (::) vir(hg~)go(f) sá(hg)pi(fe)ens,(e) (;4) quam(df) Dó(h)mi(hi)nus(i) (;6) vi(iji)gi(h)lán(hg)tem(fe) in(de)vé(e)nit:(e) (:) quæ(h) ac(i)cép(j)ta(i) lám(j)pa(hg)de(f) (;4) sump(i)sit(e) se(fg)cum(f) ó(e)le(de)um,(e) (:) '
   'et(e) ve(fgf)ni(e)én(fe~)te(d) (;4) Dó(gxf!gh)mi(gvFE)no(ef) (;4) in(e)tro(b)í(de)vit(ed) (;1) cum(df) e(hig/hvFED)o(f) (;4) ad(fgf) núp(e)ti(de)as.(e) (::)']),
 'velipsi': dict(mode='7', src=P13 + 'p. 161', v=['(c3) Ip(i)si(i) sum(ig) (::) de(i)spon(j)sá(i)ta,(i) (:) cu(j)i(i) An(gh)ge(ih)li(f) sér(e)vi(e)unt,(e) (:) cu(h)jus(h) pul(h)chri(h)tú(f)di(h)nem(g) (;4) sol(f) et(e) lu(f)na(h) mi(g)rán(e)tur.(e) (::)']),
 'velanulo': dict(mode='7', src=P13 + 'p. 161', v=['(c3) A(i)nu(i)lo(i) su(i)o(g) (::) sub(i)ar(j)rhá(i)vit(hi) me(i) (;4) Dó(ij)mi(i)nus(i) me(i)us(gh) (;4) Je(ih)sus(f) Chri(e)stus,(e) (:) et(h) tan(h)quam(h) spon(fh)sam(g) (;4) de(f)co(e)rá(f)vit(f) me(h) co(gf)ró(e)na.(e) (::)']),
 'velinduit': dict(mode='7', src=P13 + 'pp. 161-162', v=['(c3) In(i)du(g)it(i) (::) me(j) Dó(i)mi(hi)nus(i) (;4) cy(i)cla(i)de(g) au(hi)ro(hg) tex(e)ta,(e) (:) et(h) im(h)mén(h)sis(h) mo(h)ní(f)li(h)bus(gf) (;4) or(ef)ná(g)vit(f) me.(e) (::)'])})
def say(v):   # the words of a score, for comparing with the words of the rite
    t = re.sub(r'\([^)]*\)', '', re.sub(r'<[^>]*>', '', re.sub(r'<sp>[VR]/</sp>\.', '', v))).replace('‿', ' ')
    return norm(t)
def norm(t): return re.sub(r'[^a-zà-ÿœǽ]', '', re.sub(r'\*[^*]*\*(?= [A-Z])', '', t).lower().replace('ae', 'æ').replace('oe', 'œ').replace('j', 'i'))
SING = {   # the antiphons of the blessings that have a melody: how they begin, and the score
 'Adsit nobis propítius': 'adsit', 'Aspérges me, Dómine, hyssópo': 'asper', 'Vidi aquam egrediéntem': 'vidi', 'Sub tuum præsídium': 'sub', 'In viam pacis dírige': 'viam'}
def dress(v, line):
    """the words of a score take the capitals, commas and stops of the page (as the rite prints that verse)"""
    m = re.match(r'\([cf]b?\d\) ?', v); head = m.group(0) if m else ''; ws = words(v); W1 = line.replace(' / ', ' ').split(); k = 0
    amen = W1[-1] == 'Amen.'
    for w, b in ws:
        t = ''.join(x for x, n in w); q = W1[k].replace(' ', ''); k += 1
        while '‿' in t and norm(q) != norm(t): q += '‿' + W1[k]; k += 1
        assert norm(q.replace('‿', '')) == norm(t.replace('‿', '')), (t, q, line)
        x0, n0 = w[0]; w[0] = (q[0] + x0[1:], n0); x1, n1 = w[-1]; w[-1] = (re.sub(r'[,;:.!?]+$', '', x1) + (re.search(r'[,;:.!?]*$', q).group(0)), n1)
    assert k == len(W1), (k, W1)
    return head + write(ws)
# the Third Order and the Confraternities: the Formularium (1913) and the Cæremoniale (1869) print the hymn and the Te Deum, or their first words, without notes; the notes are those of the Processionary of 1913, with the words and stops of the Formularium
FORM = ('third', 'rosary', 'confrat')
CH['veniF'] = dict(CH['veni13'], v=list(CH['veni13']['v'])); CH['tdF'] = dict(CH['td13'], v=list(CH['td13']['v']))
def tie(rite):
    """the lines of a rite get their notes: g = the notes stand for the Latin; s = the notes are offered below it"""
    n = 0
    if rite['id'] == 'burial': burial_chant.tie(rite); CH.update(burial_chant.CH)   # (it puts the letters and stops of the line into the score itself, and stops if a word differs)
    for ed, e in rite['editions'].items():
        for p in e['parts']:
            hy = td = 0; seen = {}
            for l in p['lines']:
                if l.get('ch'): q = 'vel' + l.pop('ch'); l['g'] = '%s.%d' % (q, seen.get(q, 0) % len(CH[q]['v'])); seen[q] = seen.get(q, 0) + 1
                if rite['id'] == 'habit' and l.get('hy'): l['g'] = 'veni%s.%d' % (ed[2:], hy); hy += 1
                elif rite['id'] == 'habit' and l.get('fold') == 'Te Deum' and l.get('ve'): l['g'] = 'td%s.%d' % (ed[2:], td); td += 1
                elif rite['id'] in FORM and l.get('hy'): l['g'] = 'veniF.%d' % hy; hy += 1
                elif rite['id'] in FORM and l.get('fold') == 'Te Deum' and l.get('ve'): l['g'] = 'tdF.%d' % td; td += 1
                elif rite['id'] == 'blessings':
                    for a, k in SING.items():
                        if re.sub(r'^\*[^*]*\* ', '', l['la']).startswith(a): l['s'] = k
                k = l.get('g') or l.get('s')
                if not k: continue
                n += 1; k, i = (k.split('.') + ['0'])[:2]
                if k.startswith('bur'): assert k in CH; continue
                if l.get('g') and not k.startswith(('vel', 'cap', 'rec', 'ben', 'lo')): CH[k]['v'][int(i)] = dress(CH[k]['v'][int(i)], l['la'].replace(' ⁎', ''))
                a, b = say(CH[k]['v'][int(i)].replace('*(', '(')), norm(l['la'].replace(' / ', ' ').replace('⁎', ''))
                assert a == b, (rite['id'], p['id'], k, i, a, b)
            assert hy in (0, 7) and td in (0, 29), (hy, td)
    return n
import burial_chant, caer
CH.update(caer.build_chant()); import penitential, officiola, daily; CH.update(penitential.CH); CH.update(officiola.CH); CH.update(daily.CH)   # the tones and antiphons of the rites of the Cæremoniale
def files():
    burial_chant.files(W)
    json.dump(CH, open(os.path.join(W, 'data/rites/chant.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    head = lambda name, part, mode, book, note: 'name:%s;\noffice-part:%s;\nmode:%s;\nbook:%s;\ntranscriber:Read from the pages for dominicanrite.com, 22 December 2026;\ncommentary:%s;\n%%%%\n' % (name, part, mode, book, note)
    w = lambda f, t: open(os.path.join(W, f), 'w', encoding='utf-8').write(t + '\n')
    w('data/chant/op/Ta1-5.gabc', head('Te Deum laudámus', 'Hymnus', 4, 'Antiphonarium O.P. 1933, pp. 140*-143*; Processionarium O.P. 1930, pp. 120-124', 'All kneel at the verse Te ergo quæsumus') + '\n'.join(CH['td30']['v']))
    w('gabc/op13-tedeum.gabc', head('Te Deum laudámus', 'Hymnus', 4, 'Processionarium O.P. 1913, pp. 120-123', 'The same notes as in the books of 1930 and 1933; the small strokes between the words are those of 1913. All kneel at the verse Te ergo quæsumus') + '\n'.join(CH['td13']['v']))
    v = [x.replace('Veni, Cre', 'Veni Cre').replace('Ve(e)ni,(f)', 'Ve(e)ni(f)') for x in CH['veni30']['v']]; w('gabc/op-hyf-o7240.gabc', head('Veni Creátor Spíritus', 'Hymnus', 8, 'Antiphonarium O.P. 1933, pp. 520-521; Processionarium O.P. 1930, pp. 153-154, and 1913, pp. 148-149', 'The books print the notes with the first strophe; the others are sung to the same notes. The Amen: Antiphonarium 1933, p. 13')
      + v[0] + ' ' + ' '.join('%d. %s' % (i, x.replace('(c3) ', '', 1)) for i, x in enumerate(v[1:], 2)))
    for f, a, b in (('data/chant/op/4578.gabc', 'con(h)fu(ij)gi(ji)mus', 'con(h)fú(ij)gi(ji)mus'), ('data/chant/op/4578.gabc', 'trix :(e)', 'trix:(e)')):   # an accent and a space
        t = open(os.path.join(W, f), encoding='utf-8').read()
        if a in t: w(f, t.replace(a, b).rstrip('\n'))
