"""burial_chant.py: the music of the burial of the friars, as the Processionaria of 1913 and 1930 print it.

Read note by note from the enlarged staves of 1913 (24 Dec 2026), then every note laid on its place on the page by the reader of the staves (tools/chant/abl/second), and the same notes laid on the pages of 1930:
the two books have the same notes, flats and liquescents everywhere; they differ in the small strokes between the words, of which 1930 leaves out most. The bars are those of each book:
; the long stroke through the middle of the staff, ;1 ;2 ;3 ;4 ;6 the short ones at the height where they stand (see chant.py).
Misprints and worn type of 1913, settled by 1930: "formásti" has the liquescent whose small note is broken off; the second "eléison" (p. 194) has lost the tail that p. 288 and 1930 have."""
import re
KY = 'Ky(g)ri(g)e(g) e(g)léi(g<)son.(h) (::) Chri(g)ste(g) e(g)léi(g<)son.(h) (%s) Ky(h)ri(g)e(fh) e(ixiHG)léi(hg~)son.(gFE) (::)'
S = {   # name: mode, pages of 1913, pages of 1930, the notes and bars of 1913
 'libera': ('2', '285-286', '283', 'f3', "Lí(f)be(fe)ra(f) me(h) (::) Dó(ghf)mi(ef)ne(f) (;) de(fghi) mor(ih~)te(gf) (;4) æ(h)tér(gFE)na(f) (;) in(fg) di(f)e(fi) il(i)la(ih/hg) (;4) tre(fe)mén(fghf/gf/fe~)da:(fe) *(::) {Q} **(::) {D} (::)"),
 'dies': ('2', '286', '283', 'f3', "Di(h)es(g) il(h>)la,(f) (;4) di(gf)es(ef) i(fgf)ræ,(f) (;) ca(f)la(g)mi(h)tá(i)tis(ij) (;6) et(ih~) mi(fe)sé(h)ri(ih)æ,(h) (:) di(g)es(h) ma(i)gna(h) (;3) et(hg) a(fe)má(fg)ra(h) val(gFE)de.(f) *(::) {Q} (::)"),
 'tremens': ('2', '286', '284', 'f3', "Tre(h)mens(g) fa(h)ctus(g) sum(f) e(g)go,(f) (;4) et(fe~) tí(fghg)me(fe)o,(e) (:) dum(ehg) di(h)scús(i)si(ih)o(g) vé(h)ne(hGF)rit,(gf) (;) at(fgf/f)que(e) (;1) ven(gh)tú(ig)ra(hg) i(eg/hf)ra.(f) **(::) {D} (::)"),
 'quid': ('2', '286-287', '284', 'f3', "Quid(h) e(g)go(hg) mi(f)sér(gf)ri(ef)mus?(f) (;) quid(fe) di(fg)cam,(f) (;1) vel(g) quid(hg) fá(fg)ci(fe)am,(e) (;) dum(c) nil(ef) bo(fe)ni(fh) pér(h/hi)fe(h)ram(h) (;) an(h)te(ij) (;6) tan(jIH)tum(gf) Jú(ghf)di(e)cem?(f) *(::) {Q} (::)"),
 'nunc': ('2', '287', '284', 'f3', "Nunc(ff) Chri(e)ste,(f) (;4) te(hg) pé(hi)ti(hGF)mus,(f) (;) mi(f)se(fe)ré(f)re,(h) quæ(g)su(f)mus:(e) (;) qui(h) ve(ij)ní(kxjk)sti(j) (;6) red(j)í(j)me(i)re(hg) (;4) pér(i)di(ij)tos(kxjkj) (;) no(j)li(i) dam(h)ná(hg)re(hi) red(hg)ém(f)ptos.(f) **(::) {D} (::)"),
 'creator': ('2', '287-288', '284-285', 'f3', "Cre(f)á(fe)tor(f) (;4) ó(h)mni(h)um(hg) re(hi)rum(hg) De(ef)us,(f) (;) qui(fe) me(h) (;4) de(ij) li(ji)mo(h) ter(ih)ræ(f) for(hg)má(f)sti,(e) (:) et(fe) mi(h)ra(ij)bí(j)li(i)ter(h) (;6) pró(kxjk)pri(i)o(h) sán(hg)gui(fe)ne(e) (;1) red(g)e(ef)mí(f)sti,(f) (:) "
   "cor(c)pús(ef)que(f) me(fe)um(f) (;4) li(h)cet(hg) mo(fe)do(fg) pu(hg)tré(f)scat(e) (;) de(h) se(ij)púl(kxj/kj~)cro(j) (;) fá(j)ci(ih)es(h) (;4) in(h) di(kxjk)e(i) ju(h)dí(i)ci(hGF)i(fh) (;) re(ie)sus(f)ci(h)tá(gFE)ri:(e) (:) ex(c)áu(ef)di,(fe) (;4) ex(fh)áu(hg)di(fe) me,(e) (;) "
   "ut(h) á(ij)ni(j)mam(j) me(ih)am(h) (;) in(h) si(kxjk)nu(i) A(hi)bra(hGF)hæ(fh) (;3) Pa(i)tri(e)ár(f)chæ(h) tu(gFE)i(e) (;) jú(h)be(ij)as(kxjki/jIH) (;) (kxij/ki/jIHGF) (;) (kxhikJI) (;4) col(hg)lo(ef)cá(f)ri.(f) (::)"),
 'requiem': ('2', '288', '285-286', 'f3', "Ré(h)qui(g)em(h) æ(f)tér(g)nam(f) (;) do(f)na(ghi) e(h)is,(g) Dó(fg)mi(f)ne:(fe) (:) et(h) lux(ij) per(i)pé(h)tu(gf)a(f) (;) lú(fe)ce(f)at(ghg) e(f)is.(f) **(::) {D} (::)"),
 'kyrieb': ('', '288', '286', 'c4', KY % ':'),
 'kyrie': ('', '194', '192', 'c4', KY % ';'),
 'subvenite': ('4', '194', '191-192', 'c4', "Sub(d)ve(fd)ní(ef)te,(f) (::) San(f)cti(f) De(fe)i,(egFE/fED/ed) (;) oc(dg)cúr(ixhg/hi)ri(h)te,(h) (;) An(h)ge(gf)li(ixfg/highg) Dó(f)mi(egf/f)ni:(fe) (:) sus(f)ci(df)pi(f)én(f)tes(f) á(f)ni(f)mam(f) e(efED)jus,(ed) (;) of(c)fe(df)rén(f>)tes(c) e(d)am(cded) *(::) {A} (::)"),
 'chorus': ('4', '194', '192', 'c4', "Cho(h)rus(gf) (;4) (g/hghGE/fe) (;) An(g)ge(g)ló(gh)rum(g) (;) e(gf)am(gh) sus(gf)cí(f)pi(efgf)at,(fe) (:) et(f) in(df) si(f)num(f) A(ef)bra(f)hæ(f) (;) e(efgFE)am(g) (;4) cól(hghGF)lo(ef/gef)cet.(ed) *(::) {A} (::)"),
 'antequam': ('4', '195', '193', 'c4', "An(f)te(f)quam(f) ná(ef)sce(f)rer,(f) (::) no(fd)ví(f)sti(g) me;(ef) (:) ad(d) i(g)má(ixhi)gi(h)nem(h) tu(h)am(hg) (;3) Dó(ixhi)mi(h)ne(h) for(g>)má(gh)sti(gf) me:(ef) *(::) {M} (::)"),
 'commissa': ('4', '195-196', '193-194', 'c4', "Com(h)mís(h)sa(h) me(gh)a(gf) (;4) (g/hghGE/fe) (;4) pa(g)vé(gh)sco,(g) (;) et(g) an(g)te(g) te(gf) e(gh)ru(gf)bé(efgf)sco:(fe) (:) dum(f) vé(df)ne(f)ris(f) ju(f)di(f)cá(ef)re,(f) (;) no(f)li(f) me(efgFE) (;1) con(g)dem(hghGF)ná(ef/gef)re.(ed) *(::) {M} (::)"),
 'clem': ('3', '207-208', '205-206', 'c4', "Cle(g)men(hj)tís(j)si(ji)me(hg) (::) Dó(hiji)mi(hg)ne,(g) (;) qui(g) pro(hj) no(j)stra(ji) (;6) mi(h)sé(h)ri(g)a(ixhiHG) (;) ab(f) im(f)pi(d)ó(e)rum(f) má(g)ni(h)bus(g) (;) mor(iyihj)tis(ji) (;4) sup(hg)plí(h)ci(g)um(f) per(gh)tu(gf)lí(e)sti:(e) (:) "
   "lí(g)be(hj)ra(j) (;6) á(jIH)ni(i)mam(jk) e(kJI)jus(i) (;) ab(g) in(hj)fér(j)ni(ji) (;4) vo(hg)rá(hiji)gi(hg)ne,(g) (:) et(ed) de(g) mi(hj)ní(j)stris(ji) (;4) tar(h)tá(h)re(g)is(ixhg/hiHG) (;) mi(fe)se(d)rá(ef)tor(gh) (;4) ab(fgf)sól(e)ve:(e) (:) et(ed) cun(g)cta(hj) (;6) e(j)jus(iyji) pec(hg)cá(hiji)ta(hg) (;) "
   "o(gd)bli(g)vi(hj)ó(j)ne(ji) (;4) per(h)pé(hg)tu(h)a(hih) de(g)le:(g) (:) e(j)ám(jIH)que(h) (;3) ad(h) lu(ji)cem(jk) tu(kj)am(ji) An(k>)ge(kl)li(jkj) tra(i)hant,(i) (;) Pa(g)ra(hj)di(j)sí(ji)que(hg) (;4) já(hiji)nu(hg)am(gh) (;3) in(i)tro(hih)dú(g)cant:(g) (:)"),
 'clemb': ('', '208', '206', 'c4', "Ut(ed) dum(g) cor(hj)pú(j)scu(jIH)lum(h) (;3) púl(h>)ve(hiHG)ri(hg) (;4) trá(fe)di(d)tur,(e) (:)"),
 'clemc': ('', '208', '206', 'c4', "Ad(fe) æ(d)tér(e)ni(f)tá(gf)tem(gh) (;4) per(gf)dú(e)cant.(e) (:)"),
 'domine': ('', '208-209', '206', 'c4', "Dó(j)mi(jIH)ne(h) (;) mi(g)se(g)ré(hi)re(hg) (;4) su(e)per(f) pec(gh)ca(gf){tó|trí|tó|trí}(e){re|ce|re|ce}.(e) (::)"),
 'omnis': ('7', '224', '222', 'c3', "O(e)mnis(gh) (::) spí(i)ri(j)tus(i) (;) lau(hf)det(gf) Dó(e)mi(e)num.(e) (::)"),
 'sit': ('7', '226', '224', 'c3', "Sit(i/i>) no(g)men(h) (::) Dó(ij)mi(ji)ni(i) (;) be(hg)ne(f)dí(gh)ctum(ih) in(f) sæ(e)cu(e)la.(e) (::)"),
 'sitps': ('7', '225', '224', 'c3', "Sit(i/i>) no(g)men.(h) (::) <i>Ps. 112.</i>() Lau(h)dá(hi)te.(i) (::) E(i) u(i) o(j) u(i) a(h) e.(gi) (::)"),
 'insp': ('5', '227', '225', 'c3', "In(f) con(f)spé(f)ctu(ed) (::) An(h)ge(hi)ló(hGF)rum(f) (;) psal(f)lam(e) ti(f)bi,(ed) De(ef)us(e) me(d)us.(d) (::)"),
 'inspps': ('5', '227', '225', 'c3', "In(f) con(f)spé(f)ctu.(ed) (::) <i>Ps. 137.</i>() Con(d)fi(f)té(h)bor.(h) (::) E(h) u(h) o(i) u(g) a(h) e.(f) (::)"),
 # the tones
 'pater': ('', '196', '194', 'f3', "Pa(h)ter(h) no(h)ster.(f) (::)"), 'paterb': ('', '289', '286', 'f3', "Pa(h)ter(h) no(h)ster.(f) (::)"),
 'ne': ('', '196', '194', 'f3', "Et(h) ne(h) nos(h) in(h)dú(h)cas(h) in(h) ten(h)ta(h)ti(h)ó(h)nem.(f) (::)"), 'neb': ('', '289', '286', 'f3', "Et(h) ne(h) nos(h) in(h)dú(h)cas(h) in(h) ten(h)ta(h)ti(h)ó(h)nem.(f) (::)"),
 'sed': ('', '289', '286', 'f3', "Sed(h) lí(h)be(h)ra(h) nos(h) a(h) ma(h)lo.(f) (::)"),
 'porta': ('', '196', '194', 'f3', "A(h) por(h)ta(h) ín(h)fe(f)ri.(f) (::)"), 'portab': ('', '289', '286', 'f3', "A(h) por(h)ta(h) ín(h)fe(f)ri.(f) (::)"),
 'erue': ('', '289', '286', 'f3', "E(h)ru(h)e(h) Dó(h)mi(h)ne(h) á(h)ni(h)mas(h) e(h)ó(h)rum.(f) (::)"),
 'pace': ('', '290', '287', 'f3', "Re(h)qui(h)é(h)scant(h) in(h) pa(h)ce.(f) (::)"), 'amen': ('', '290', '287', 'f3', "A(g)men.(h) (::)"),
 'ps117': ('', '198', '196', 'f3', "Con(h)fi(h)té(h)mi(h)ni(h) Dó(h)mi(h)no(h) quó(h)ni(h)am(h) bo(h)nus(f) *(::) quó(h)ni(h)am(h) in(h) sæ(h)cu(h)lum(h) mi(h)se(h)ri(h)cór(h)di(h)a(h) e(h)jus.(f) (::)"),
 'ps50': ('', '209', '207', 'f3', "Mi(h)se(h)ré(h)re(h) me(h)i(h) De(h)us,(f) *(::) se(h)cún(h)dum(h) ma(h)gnam(h) mi(h)se(h)ri(h)cór(h)di(h)am(h) tu(h)am.(f) (::)"),
 'ps129': ('', '292', '289', 'f3', "De(h) pro(h)fún(h)dis(h) cla(h)má(h)vi(h) ad(h) te(h) Dó(h)mi(f)ne:(f) *(:) Dó(h)mi(h)ne,(h) ex(h)áu(h)di(h) vo(h)cem(h) me(h)am.(f) (::)"),
}
REP = {   # the repeats, with the notes that they have in the responsory (the book prints their first word with its notes)
 'Q': "Quan(e)do(f) cæ(ghi)li(iHG) (;) mo(gi/kxjki)vén(h)di(hg) sunt(f) et(e) ter(gh)ra.(gf)",
 'D': "Dum(hj) vé(jijf)(;3)(hjIG/hf)ne(ef)ris(f) (;) ju(j)di(ji)cá(kyjlKI)(;6)(jIH/ij)re(jIHGF) (;) sæ(fhiGF/hf)cu(ef)lum(f) (;) per(efh/ghi) i(ie)(;4)gnem.(fgh/gf)",
 'A': "In(c) con(df)spé(efED)ctu(fg) (;4) Al(ixgf/gh/ighg)tís(f)si(egf/f)mi.(fe)",
 'M': "Mo(dg/hj)do(h) (;) red(hGF)do(gh) ti(ghGFEf)bi(fe) (;1) Cre(c)a(df)tó(ef)ri(f) (;) á(fED)ni(fg)mam(g/ixfg/highg) me(egf/fv)am.(fe)"}
NO30 = {   # the strokes of 1913 that 1930 does not have, by the syllable before them
 'libera': ['te(gf) (;4)'], 'Q': [], 'D': ['cá(kyjlKI)(;6)', 'i(ie)(;4)'], 'tremens': ['que(e) (;1)'], 'quid': ['te(ij) (;6)'], 'nunc': ['re(hg) (;4)'], 'creator': ['tor(f) (;4)', 'me(h) (;4)', 'ne(e) (;1)', 'es(h) (;4)', '(kxhikJI) (;4)'],
 'chorus': ['am(g) (;4)'], 'commissa': ['me(efgFE) (;1)'], 'clem': ['stra(ji) (;6)', 'tis(ji) (;4)', 'ra(j) (;6)', 'ni(ji) (;4)', 'stris(ji) (;4)', 'tor(gh) (;4)', 'cta(hj) (;6)', 'ne(ji) (;4)', 'que(hg) (;4)'], 'clemb': ['ri(hg) (;4)'], 'clemc': ['tem(gh) (;4)']}
OTHER30 = {'clem': [('cant:(g) (:)', 'cant:(g) (::)')], 'clemb': [('tur,(e) (:)', 'tur,(e) (::)')]}   # (1930 has a double bar where the cantors, and then the community, take over)
def strip30(k, t):
    for a in NO30.get(k, []):
        assert t.count(a) == 1, (k, a, t.count(a)); t = t.replace(a, re.sub(r' ?\(;\d\)$', '', a))
    for a, b in OTHER30.get(k, []): assert t.count(a) == 1; t = t.replace(a, b)
    return t
def score(k, ed, cue=False):
    """the score of one piece; cue: the repeats only as the book prints them, by their first word"""
    m, p13, p30, clef, t = S[k]
    if ed == '1930': t = strip30(k, t)
    for q, r in REP.items():
        r = strip30(q, r) if ed == '1930' else r
        if cue and not (k, q) in (('libera', 'Q'), ('libera', 'D'), ('subvenite', 'A'), ('antequam', 'M')): r = {'Q': 'Quan(e)do.(f)', 'D': 'Dum.(hj)', 'A': 'In(c) con(df)spé(efED)ctu.(fg)', 'M': 'Mo(dg/hj)do.(h)'}[q]
        if k == 'libera' and q == 'Q': r = r.replace('ra.(gf)', 'ra:(gf)')
        t = t.replace('{%s}' % q, r)
    return '(%s) %s' % (clef, t)
S['omnisps'] = ('7', '269', '268', 'c3', "O(e)mnis.(gh) (::) <i>Ps. 148.</i>() Lau(h)dá(hi)te.(i) (::) E(i) u(i) o(j) u(i) a(h) e.(gf) (::)")
CH = {}
flat = lambda t: re.sub('[^a-zæœ]', '', __import__('unicodedata').normalize('NFD', t.lower()).replace('ae', 'æ').replace('oe', 'œ').replace('j', 'i'))
def forms(t, i): return re.sub(r'\{([^{}]*)\}', lambda m: m.group(1).split('|')[i], t)
def dress(v, la):
    """the syllables of a score take the letters, accents, capitals and stops of the line as the book of that edition prints it"""
    v, tail = (v[:v.index(' <i>Ps.')], v[v.index(' <i>Ps.'):]) if ' <i>Ps.' in v else (v, '')
    W = re.sub(r'\[\+|\]|†|⁎', '', la).split(); T = [list(x) for x in re.findall(r'([^()]*)(\([^()]*\))', v)]; words = []
    for i, (t, n) in enumerate(T):
        if not re.search('[^\\W\\d_]', t): continue
        if t[0] == ' ' or not words: words.append([])
        words[-1].append(i)
    assert len(words) == len(W), (len(words), len(W), la, v)
    for ii, w in zip(words, W):
        core = re.sub(r'[,;:.!?]+$', '', w); stop = w[len(core):]; syl = [T[i][0] for i in ii]; let = [re.sub(r'[,;:.!?]+$', '', s.strip()) for s in syl]
        assert flat(''.join(let)) == flat(core) and sum(map(len, let)) == len(core), (let, w)
        k = 0
        for i, s, l in zip(ii, syl, let): T[i][0] = (' ' if s[0] == ' ' else '') + core[k:k + len(l)] + (stop if i == ii[-1] else ''); k += len(l)
    return ''.join(a + b for a, b in T) + tail
START = [('Líbera me', 'libera'), ('Dies illa', 'dies'), ('Tremens factus', 'tremens'), ('Quid ego', 'quid'), ('Nunc Christe', 'nunc'), ('Creátor ómnium', 'creator'), ('Subveníte, Sancti', 'subvenite'), ('Chorus Angelórum', 'chorus'), ('Antequam náscerer', 'antequam'), ('Commíssa mea', 'commissa'),
         ('Clementíssime Dómine', 'clem'), ('Ut dum corpúsculum', 'clemb'), ('Ad æternitátem', 'clemc'), ('Dómine miserére super', 'domine'), ('Dómine, miserére super', 'domine'), ('Omnis spíritus laudet', 'omnis'), ('Sit nomen Dómini benedíctum in', 'sit'), ('In conspéctu Angelórum psallam tibi, Deus meus.', 'insp')]
def tie(rite):
    """the lines of the burial that have notes in the book get their score (g); the tones for the Our Father, the versicles and the first verses of the psalms only where the book prints their notes"""
    for ed, e in rite['editions'].items():
        y = ed[2:]; at = lambda l, a, b: re.search(r'%s, pp?\. %s\b' % (ed, a if y == '13' else b), l['src'])
        for p in e['parts']:
            old = None
            for l in p['lines']:
                la = l.get('la') or ''; k = None
                if l['k'] == 'T' and not l.get('ve'):
                    k = next((k for a, k in START if la.startswith(a)), None)
                    if re.match('K[yý]rie', la): k = 'kyrie' if at(l, 194, 192) else 'kyrieb'
                    if la == 'Sit nomen.': k = 'sitps'
                    if la == 'In conspéctu.': k = 'inspps'
                    if la == 'Omnis.': k = 'omnisps' + ('b' if y == '30' and p['id'] == 'exa' else '')
                    if la.startswith('Réquiem ætérnam dona eis, Dómine: et'): k = 'requiem'
                elif l.get('ve'):
                    if la.startswith('Confitémini Dómino quóniam bonus') and at(l, 198, 196): k = 'ps117'
                    if la.startswith('Miserére mei Deus') and at(l, 209, 207): k = 'ps50'
                    if la.startswith('De profúndis') and p['id'] in ('exs', 'ppm'): k = 'ps129'
                elif l['k'] in 'VA':
                    b = at(l, 289, 286)
                    if la == 'Pater noster.': k = 'paterb' if b or at(l, 288, 286) else 'pater'
                    if la.startswith('Et ne nos') and (b or at(l, 196, 194)): k = 'neb' if b else 'ne'
                    if la == 'Sed líbera nos a malo.' and b: k = 'sed'
                    if la.startswith('A porta') and (b or at(l, 196, 194)): k = 'portab' if b else 'porta'
                    if la.startswith('Erue') and 'ánimas' in la and b: k = 'erue'
                    if la.startswith('Requiéscant') and at(l, 290, 287): k = 'pace'
                    if la == 'Amen.' and old == 'pace': k = 'amen'
                old = k
                if not k: continue
                q, v = 'bur%s%s' % (y, k), score('omnisps' if k == 'omnisps' or k == 'omnispsb' else k, ed)
                if k.startswith('omnisps') and y == '30' and p['id'] == 'par': v = v.replace('Ps. 148', 'Ps. 150')
                m, p13, p30 = S['omnisps' if k.startswith('omnisps') else k][:3]
                if '{' in la and len({forms(la, i) for i in range(4)}) > 1:   # (peccatóre, peccatríce: one score with both words)
                    V = [re.findall(r'([^()]*)(\([^()]*\))', dress(forms(v, i), forms(la, i))) for i in range(4)]
                    v = ''.join((a[0][0] if len({x[0] for x in a}) == 1 else '{%s}' % '|'.join(x[0] for x in a)) + a[0][1] for a in zip(*V))
                else: v = dress(forms(v, 0), forms(la, 0))
                if l['k'] in 'VA' and not l.get('nomark'): v = re.sub(r'^(\(\w\d\) )', r'\1<sp>%s/</sp>. ' % ('V' if l['k'] == 'V' else 'R'), v)
                pg = (p13 if y == '13' else p30).replace('-', '–')
                x = dict(mode=m, src='Processionarium %s, %s %s' % (ed, 'pp.' if '–' in pg else 'p.', pg), v=[v])
                if not m: x['plain'] = 1
                elif l.get('lab'): x['lab'] = {'℟.': 'R.', '℣.': 'V.'}.get(l['lab'], l['lab'])   # (as the Office writes them)
                while CH.setdefault(q, x) != x: q += 'x'      # (the same notes with the stops of another page)
                l['g'] = q + '.0'
LIB = [   # the four that stand in no other book of the site: file, name, kind, mode, the pieces, pages of 1930, pages of 1913
 ('op30-subvenite', 'Subveníte, Sancti Dei', 'Responsorium', '4', ['subvenite', 'chorus'], '191-192', '194', 'At the burial, the first absolution'),
 ('op30-antequam', 'Antequam náscerer, novísti me', 'Responsorium', '4', ['antequam', 'commissa'], '193-194', '195-196', 'At the burial, the second absolution'),
 ('op30-clementissime', 'Clementíssime Dómine', 'Antiphona', '3', ['clem', 'clemb', 'clemc', 'domine'], '205-206', '207-209', 'At the grave. The cantors sing Ut dum corpúsculum, and the community answers; all kneel at Dómine, miserére'),
 ('op30-libera', 'Líbera me, Dómine, de morte ætérna', 'Responsorium', '2', ['libera', 'dies', 'tremens', 'quid', 'nunc', 'creator'], '283-285', '285-288', 'At the burial, and at the procession after the Mass for the dead. The verses Quid ego and Nunc Christe are added on All Souls’ Day')]
def files(W):
    for f, name, part, mode, K, p30, p13, note in LIB:
        t = ''
        for k in K:
            x = CH['bur30' + k]; v = forms(x['v'][0], 0); v = re.sub(r'^\(\w\d\) ', '', v) if t else v
            t += (' ' if t else '') + ('<sp>V/</sp>. ' if x.get('lab') == 'V.' else '') + v
        open('%s/gabc/%s.gabc' % (W, f), 'w', encoding='utf-8').write('name:%s;\noffice-part:%s;\nmode:%s;\nbook:Processionarium O.P. 1930, pp. %s;\ntranscriber:Read from the pages for dominicanrite.com, 24 December 2026;\ncommentary:%s. The Processionarium of 1913 (%s) has the same notes, and more small strokes between the words;\n%%%%\n%s\n' % (name, part, mode, p30, note, ('pp. ' if '-' in p13 else 'p. ') + p13, t))
