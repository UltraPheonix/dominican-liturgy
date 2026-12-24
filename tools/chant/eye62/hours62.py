"""hours62.py [--write]: the tunes of the hymns of the Hours which the Antiphonary of 1862 (Jandel) prints in its own way, read by eye on the
enlarged page and compared with the machine's reading of the same staves, 24 Dec 2026. Used by tools/office/hymntones09.py; the tunes of the
Order's later books (1900, 1911, 1933) which agree note for note with 1862 are not written a second time. The first strophe alone, as printed."""
import os, re, sys
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..')) + '/'
T = [
 # t. I p. 74, t. II p. 59: the Sundays, at Prime and Terce
 ('J1-79-0', '8', '(c4) Jam(c) lu(fe)cis(fg) or(g)to(gh) sí(hg)de(f)re,(g) (::) De(f)um(hg) pre(gj)cé(jk)mur(ji) súp(gh)pli(h)ces:(hGF) (:) Ut(fgh) in(h) di(gf)úr(g)nis(fe) á(dcde)cti(e)bus,(eDC) (;) Nos(g) ser(g)vet(hj) a(ji) no(hg)cén(e)ti(f)bus.(fg) (::)'),
 # t. I p. 89, t. II p. 70: the Sundays, at Sext and None
 ('J1-94-2', '2', '(f3) Re(f)ctor(e) po(fh)tens,(hg) ve(fg)rax(f) De(f)us,(e) (::) Qui(f) tém(e)pe(f)ras(hg) re(f)rum(eh) vi(h)ces,(h) (:) Splen(hi)dó(j)re(i) ma(j)ne(ih) ín(ih)stru(g)is,(fe) (;) Et(ef) í(h)gni(g)bus(hi) me(hg)rí(f)di(e)em.(f) (::)'),
 # t. I p. 75, t. II p. 60: within the simple Octaves
 ('J1-80-3', '3', '(c4) Jam(e) lu(e)cis(ed) or(g)to(gh) sí(j)de(j)re,(ih) (::) De(i)um(j) pre(i)cé(h)mur(g) súp(hijIH)pli(g)ces:(g) (:) Ut(gh) in(j) di(i)úr(h)nis(g) á(i)cti(g)bus,(hg) (;) Nos(hi) ser(g)vet(h) a(fED) no(ef)cén(gf)ti(e)bus.(e) (::)'),
 # t. I p. 58: the Sundays of Lent
 ('J1-63-0', '8', '(c4) Jam(g) Chri(g)ste,(f) sol(ed) ju(f)stí(hg)ti(f)æ,(g) (::) Men(hiji)tis(h) di(f)é(h)scant(ixig) té(h)ne(g)bræ,(f) (:) Vir(f)tú(g)tum(f) ut(g) lux(h) ré(j)de(g)at,(ixhih) (;) Ter(h)ris(h) di(g)em(fED) cum(f) ré(hg)pa(f)ras.(g) (::)'),
 # t. I pp. 26, 57: the weekdays, at Matins and Lauds ("Tonus ferialis")
 ('J1-31-3', '6', '(f3) Noc(h)te(h) sur(g)gén(f)tes(g) (;) vi(f)gi(f)lé(e)mus(f) ó(g)mnes,(g) (::) Sem(g)per(e) in(g) psal(ij)mis(i) (;) me(i)di(h)té(g)mur,(h) at(i)que(i) (;) Ví(j)ri(kxk)bus(j) to(ih)tis(g) (;) Dó(g)mi(h)no(i) ca(f)ná(f)mus(e) (;) Dúl(h)ci(g)ter(g) hym(f)nos.(h) (::)'),
 # t. I p. 711: the Precious Blood; t. II p. 604: the Guardian Angels; the melody of the Sundays, with its own small differences
 ('J1-716-4', '8', '(c4) Sal(c)vé(fe)te,(fg) Chri(g)sti(gh) vúl(hg)ne(f)ra,(g) (::) Im(f)mén(hg)s<i>i</i> a(hj)mó(jk)ris(ji) pí(gh)gno(h)ra,(hGF) (:) Qui(fgh)bus(h) per(gf)én(g)nes(fe) rí(dcde)vu(e)li(eDC) (;) Ma(g)nant(g) ru(hj)bén(ji)tis(hg) sán(e)gui(f)nis.(fg) (::)'),
 ('J2-606-12', '8', '(c4) Or(c)bis(fe) pa(fg)trá(g)tor(gh) ó(hg)pti(f)me,(g) (::) Qui(f) quid(hg)quid(gj) est(j) po(ji)tén(gh)ti(h)a(hGF) (:) Ma(fgh)gna(h) cre(gf)á(g)sti,(fe) nec(dcde) re(e)gis(eDC) (;) Mi(g)nó(g)re(hj) pro(ji)vi(hg)dén(e)ti(f)a.(fg) (::)'),
 # t. II p. 357 (the same at first Vespers, p. 351): S. Peter Martyr
 ('J2-358-6', '1', '(c4) Ex(d)súl(ixhiHG)tet(f) cla(ed)ro(c) sí(f)de(g)re(h) (::) Ful(h)gens(j) ma(k)ter(iyjIH) Ec(g)clé(jIH)si(i)a:(h) (:) Pe(j)trus(k) Mar(j)tyr(hgh) in(f) ǽ(gf)the(g)re(h) (;) No(d)va(fgh) pro(g)fú(fED)dit(c) gáu(fED)di(e)a.(d) (::)'),
 # t. I p. 626: S. Catherine of Siena, at Matins
 ('J1-631-4', '1', '(c4) Láu(dh)di(h)bus,(f) Vir(gf)go,(ed) (;) ni(c)mis(d) ef(f)fe(g)rén(fgh)da,(h) (::) Ju(k)re(j) cen(k)sé(jIHG)ris,(h) (;) quó(h)ni(f)am(g) tri(g)úm(fe)phos,(d) (:) I(f)psa(d) cæ(c)ló(fg)rum,(f) (;) pro(h)bi(j)tá(k)te(k) mi(ji)ra,(h) (;) Na(hf)cta(g) re(hd)fúl(e)ges.(d) (::)'),
 # t. II p. 175: Pentecost, at Terce
 ('J2-176-2', '8', '(c3) Ve(e)ni,(f) Cre(ed)á(e)tor(fe) Spí(hi)ri(h)tus,(h) (::) Men(h)tes(e) tu(f)ó(h)rum(ih) ví(i)si(j)ta,(i) (:) Im(h)ple(ij) su(hg)pér(fe)na(hi) grá(e)ti(f)a,(h) (;) Quæ(gh) tu(f) cre(ed)á(f)sti(fgf) pé(e)cto(d)ra.(e) (::)'),
 # t. II p. 644: All Saints
 ('J2-646-4', '1', '(c4) Je(c)su,(d) Sal(eg)vá(gf)tor(ede) sǽ(f)cu(e)li,(d) (::) Re(ce)démp(g)tis(gh) o(h)pe(g) súb(hijIH)ve(g)ni:(h) (:) Et,(ixhi) pi(g)a(ge) De(f)i(eDC) Gé(de)ni(e)trix,(efe) (;) Sa(c)lú(d)tem(eg) po(gf)sce(ede) mí(f)se(e)ris.(d) (::)'),
 # t. II p. 594: the Rosary; t. I p. 569: S. Catherine de Ricci
 ('J2-596-0', '6', '(c4) Jam(f) mor(cf)te(f) vi(gh)ctor(ixiHG) ób(hg)ru(f)ta,(gf) (::) Ab(f) ín(h)fe(ixi)ris(j) Chri(j)stus(kj) ré(iyi)dit,(j) (:) Fra(j)ctís(j)que(k) cul(j)pæ(h) vín(ixih)cu(g)lis,(h) (;) Cæ(f)li(g) re(gf)clú(ixgi)dit(iHG) lí(hg)mi(f)na.(gf) (::)'),
 ('J1-574-6', '6', '(c4) So(f)lé(cf)mne(f) lau(gh)dis(ixiHG) cán(hg)ti(f)cum(gf) (::) Pan(f)gá(h)mus(ixi) al(j)mæ(j) Vír(kj)gi(iyi)ni,(j) (:) Quam(j) Spon(j)sus(k) A(j)gnus(h) é(ixih)vo(g)cat(h) (;) Ad(f) sem(g)pi(gf)tér(ixgi)nas(iHG) núp(hg)ti(f)as.(gf) (::)'),
 # t. I p. *24: the Apostles
 ('J1-757-4', '7', '(c3) Ex(e)súl(i)tet(ij) cæ(h)lum(ij) láu(kJIj)di(i)bus,(i) (::) Re(g)súl(i)tet(ijk) ter(jh)ra(i) gáu(g)di(e)is,(fe) (:) A(d)po(e)sto(f)ló(h)rum(i) gló(hGFg)ri(h)am(i) (;) Sa(k)cra(kJI) ca(ji)nunt(hg) so(fe)lé(fgf)mni(e)a.(e) (::)'),
 # t. I p. 714: the Compassion of Our Lady
 ('J1-719-4', '2', '(f3) Men(f)tes(g) ju(h)vet(gh) fi(i)dé(hg)li(f)um(f) (::) Plan(h)ctum(i) Ma(j)rí(h)æ(ij) plán(kxk)ge(j)re,(j) (:) Mo(j)ri(g) vi(h)dit(i) dum(kxk) Fí(ji)li(h)um,(h) (;) To(g)to(h) cru(e)én(f)tum(i) cór(hg)po(f)re.(f) (::)'),
 # t. II p. 188: the Trinity
 ('J2-189-0', '1', '(f3) A(fe)dé(ehih)sto(gf) san(fj)cta(j) Trí(i)ni(h)tas,(gijf) (::) Par(h) splen(gf)dor,(fg) u(i)na(i) Dé(i)i(h)tas,(gFEf) (:) Quæ(f) ex(f)stas(fj) re(j)rum(j) ó(j)mni(i)um(jIHijIHGF) (;) Si(e)ne(f) fi(fi)ne(ijIHGF) prin(ghg)cí(f)pi(e)um.(ef) (::)'),
 # t. I, Supplement, p. 2: the Immaculate Conception, at Matins
 ('J1-875-6', '8', '(c3) Præ(e)clá(ef)ra(g) cu(gf)stos(e) vír(fghGF)gi(e)num,(e) (::) In(e)tá(g)cta(h) ma(i)ter(iji) Nú(g)mi(h)nis,(i) (:) Cæ(g)lé(i)stis(j) au(i)læ(g) já(hf)nu(e)a,(efghg) (;) Spes(e) no(efh)stra,(h) cæ(hg)li(fe) gáu(fgf)di(e)um.(e) (::)'),
 # t. I pp. 491, 499: the Holy Name, the one tune of its three hymns (that of Matins)
 ('J1-496-5', '4', '(c4) Je(f)su,(efgh) Rex(g) ad(fED)mi(f)rá(efgf)bi(e)lis,(e) (::) Et(g) tri(hj)um(h)phá(gf)tor(g) nó(g)bi(f)lis,(ed) (:) Dul(cd)cé(d)do(d) in(d)ef(fe)fá(de)bi(e)lis,(e) (;) To(g)tus(gh) de(g)si(fED)de(f)rá(efgf)bi(e)lis.(e) (::)')]
if __name__ == '__main__':
    for i, mode, g in T:
        L = [x for x in re.split(r'\((?:::|:|;)\)', g.split(')', 1)[1]) if x.strip()]; n = [len(re.findall(r'\([^)]*\)', x)) for x in L]; assert sum(n) in (32, 38), (i, n)
        print(i, mode, n)
        if '--write' in sys.argv: open(W + 'data/chant/op/%s.gabc' % i, 'w', encoding='utf-8').write(g + '\n')
