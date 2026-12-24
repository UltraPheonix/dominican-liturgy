"""lot_1224d.py [--write]: ten more chants, read by eye on the enlarged page, 24 Dec 2026: seven of the Antiphonary of 1862,
two of the Matutinum of 1936 and one of the appendix of 1948 in the Antiphonary of 1933. Same form as lot_1224b.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lot_1224b as L
V = ' <sp>V/</sp>.(::) '
L.P = [
 # t. II p. 464 (3 Aug., Ant. ad Magn.)
 ('J2-466-3', '8', 'hodieioannespontifex', '(c4) Hó(fgh)di(g)e(g) (::) Jo(g)án(gh)nes(hGF) (;) Pón(hih)ti(g)fex,(g) (;) cum(fh) má(jjk)xi(j)mo(j) (;) clé(ji)ri(h) ple(j)bís(kj)que(iHG) (;) tri(hGF)pú(hih)di(g)o,(g) (:) pre(f)ti(h)ó(jk)sas(k) (;) Pro(k)to(j)már(klk)ty(j)ris(j) (;) Sté(jIH)pha(g)ni(ghGF) (;) Re(hg)lí(hijIH)qui(g)as(g) (;) in(gf/fE) sanc(fg)tam(g) (;) trans(hg)tu(f)lit(f) (;) Ec(hj)clé(jIH)si(g)am(hih) Si(g)on,(g) (:) u(gji)bi(jk) quon(kl)dam(k) (;) Ar(j)chi(ji)di(h)á(jIH)co(g)ni(ghGF) (;) func(f)tus(hj) est(jk) (;) of(g)fí(hg)ci(f)o:(g) (:) cu(dfgh)jus(g) pi(gh)a(g) (;) a(h)pud(ghg) De(f)um(f) (;) sit(f) pro(hj) no(ji)bis,(h) (;) quǽ(jkj)su(i)mus,(hGF) (;) in(h)ter(hih)cés(g)si(g)o.(g) (::)', 0),
 # t. II p. 227 (S. Elisæus, R.)
 ('J2-228-10', '1', 'refactumestdumtolleret', '(c4) Fa(f)ctum(fe) est(ed) (;) (efgd/dc) (::) dum(d) tól(ixfghi)le(h)ret(h) (;) Dó(h)mi(h)nus(ixhghiHG) (;) E(f)lí(ixgiHGhi)am(h) (;) per(fgf/fe) túr(d)bi(d)nem(d) (;) in(fdefe) cæ(defEDe)lum,(ed) (:) E(h)li(h)sǽ(jkl)us(k) (;) cla(j)má(k)bat(l) di(kjklkl)cens:(lk) *(::) Pa(ixhi)ter(hG) mi,(hghf) (;) Pa(ixhi)ter(hG) mi,(hghf) (;) (ixghiHG/hg) (;) cur(g)rus(fefED/ed) (;) Is(fefg)ra(g)ël,(ixghih/hg) (;) et(fgf/fe) au(d)rí(fgh)ga(fe) (;) e(dc/def)jus.(ed)' + V + 'O(h)ro,(hghg/gf) Dó(gh)mi(g)ne,(g) (;) ut(g) fi(g)at(g) spí(gh)ri(g)tus(g) (;) tu(g)us(hf) du(gh)plex(gh) in(ixhih) me:(h) (:) at(gf) il(ixgi)le(i) ín(ixhij)quit:(h) (;) Si(g) ví(gh)de(g)ris,(g) quan(g)do(hf) tol(gh)lar(gh) a(ixhih) te,(h) (:) é(h)rit(hghg) quod(gf) pe(fgh)tí(hGFEgh)sti.(gf) *(::) Pa(ixhi)ter.(hG) (::)', 0),
 # t. II p. 113 (Easter, Invitatory)
 ('J2-114-0', '7', 'ivalleluiaalleluiaalleluia', '(c3) Al(ehg)le(h)lú(ihij)ia,(i) (::) al(ijkj/jI)le(ji)lú(hi) (;) (jh/hg)ia,(fe) *(::) Al(dfhi)le(hi) (;) (kJI/ig) (;) (hif/fe)lú(efhfg)ia.(fe) (::)', 0),
 # t. I p. 509 (S. Agnes, Ant. ix)
 ('J1-514-1', '1', 'ipsisoliservofidem', '(c4) I(f)psi(fg) so(gff)li(defEC) (::) ser(f)vo(f) fi(ixfhiHG)dem:(hg) (:) i(f)psi(fe) me(d) to(fg)ta(g) (;) de(f)vo(f)ti(f)ó(ef)ne(g) com(fe)mít(d)to.(d) (::)', 0),
 # t. II Suppl. p. 6 (Purissimi Cordis B.M.V., Ant. viij)
 ('J2-842-2', '7', 'misericordiaeiusaprogenie', '(c3) Mi(e)se(g)ri(h)cór(ihj)di(i)a(i) (::) e(ij)jus(ih) (;) a(f) pro(h)gé(gf)ni(e)e(ef) (;) in(d) pro(f)gé(hi)ni(i)es(i) (;) ti(g)mén(h)ti(f)bus(f) e(e)um.(e) (::)', 0),
 # t. I p. 601 (19 March, R. viij; t. II p. 308 has it with Allelúia). The B natural of "hómines" is printed
 ('J1-606-2', '8', 'redescenditiesuscumeisetvenitnazareth', '(c4) De(g)scén(gf/fdefED)dit(cd) (::) Je(fg)sus,(fgh/gjh/hg) (;) et(f) ve(h)nit(ji) Ná(ggh)za(g)reth:(g) *(::) Et(f) e(h)rat(fg) (;) súb(ghGFgh)di(g)tus(ghjIH/ijIH) (;) il(ghiHGh)lis.(hg)' + V + 'Pro(gj)fi(j)ci(j)é(ji)bat(jkJI/jIHG/hg) (;) sa(hj)pi(j)én(j)ti(j)a(ih) et(ij) æ(hi)tá(ghih)te,(hg) (:) et(g) grá(fg)ti(g)a,(g) (;) a(g)pud(g) De(ixhjHGhih)um(gf) (;) et(gh) hó(iyhjijkJI)mi(h)nes.(hiHG/hg) *(::) Et(f) e(h)rat.(fg) (::)',
  'The chant has the shorter words of the Antiphonary: “Descéndit Jesus, et venit”.'),
 # Matutinum 1936 pp. 71-72 (Ascension, R. j); the Antiphonary of 1862, t. II p. 150, has the same melody, with a blot on "Passiónem"
 ('M36-re-postpassionem', '3', 'repostpassionemsuam', '(c4) Post(f) pas(ff)si(fd)ó(ef)nem(g) (::) su(ixhg/hi)am(h) (;) per(hg~) di(hj)es(g) qua(g)dra(eg)gín(f)ta(e) ap(g)pá(f)rens(f) e(ef/gfgh)is,(g) (;) et(c) lo(df)quens(f) de(f) re(f)gno(fe) De(dgf/ghgh)i,(hg) (;) al(gh)le(hg)lú(ge/fe/ed~)ia:(ed) (:) et(d) vi(e)dén(gh)ti(h)bus(iyhiHG) il(ghihij)lis(i) (;) e(j)le(ij/klk)vá(kj/jIHk)tus(k) est,(kJI/jIH/ih) (;) al(ih~)le(hk)lú(kj/jij)ia:(ji) *(:) Et(g) nu(hg/hijIHi)bes(ih) (;) su(h)scé(h)pit(g) e(ghiHGh)um(hg) (;) ab(g) ó(gh)cu(g)lis(g) e(gFDf)ó(egff)rum,(fe) (;) al(gh)le(gd/fde)(;)(gd/fde)(;)(ghGF/ghg)lú(egff)ia.(fe)' + V + 'Et(j) con(j)vé(ikjj)scens(h/ijIH/hg) præ(j)cé(j)pit(j) e(ij)is(h) (;) ab(h) Je(h)ro(h)só(hi)ly(h)mis(hg) ne(h) di(j)scé(j)de(ikjj)rent,(ji) (;) sed(hg) ex(hj)spe(j)ctá(ij)rent(j) (;) pro(j)mis(j)si(kj/jh/iji)ó(hg)nem(ghj) Pa(ji/ih/iHGh)tris.(hg) *(::) Et(g) nu(hg/hijIHi)bes.(ih) (::)', 0),
 # Matutinum 1936 pp. 105-106 (Solemnity of S. Joseph, Ant. iij)
 ('M36-ant-consurgens', '7', 'consurgensiosephaccepitpuerumetmatremeiusetvenit', '(c3) Con(e)súr(ghi)gens(i) (::) Jo(hi)seph,(i) (;) ac(i)cé(h)pit(i) Pú(j)e(k)rum(j) et(ih) Ma(ij)trem(j) e(i)jus,(i) (;) et(g) ve(ij)nit(i) in(hi) ter(hg)ram(f) Is(h)ra(h)ël,(g) (;) et(ef) ha(d)bi(f)tá(h)vit(h) in(h) ci(g)vi(f)tá(hi)te(i) (;) quæ(ij) vo(hf)cá(g)tur(f) Ná(e)za(e)reth,(ef) al(g)le(f)lú(e)ia.(e) (::)', 0),
 # t. I p. 685 (Holy Shroud, R. ij): "Quid sunt plagæ istæ ... * Et dicet: His plagátus ... (Cantus, ut sup. p. 676)"; the verse has its own notes
 ('J1-690-2', '4', 'requidsuntplagaeistaeinmediomanuumtuarum', '(c4) Quid(fe) sunt(dc) pla(d)gæ(f) i(egff)stæ(fe) (;) in(d) mé(ixfghi)di(h)o(h) (;) má(hgg)nu(f)um(f) tu(gh)á(gh/GFEf)rum?(fe) *(::) Et(f) di(efgh)cet:(g) (:) His(g) pla(g)gá(iyhjij)tus(hGF) (;) (ghgh) sum(ixghih) (;) in(c) do(df)mo(f/fe) e(dg)ó(gfghgh)rum,(hg) (;) qui(gh) di(h/GF)li(f)(;)(ixghig/hg)gé(f)bant(egf/f) me.(fe)' + V + 'Frá(h)me(h)a(gf/ghghGEfe) (;) su(dg)sci(g)tá(ixhi)re(h) (;) su(h)per(h) pa(gf)stó(gh)rem(gf) me(efgf)um,(fe) (:) et(f) su(df)per(f) vi(ef)rum(f) (;) co(f)hæ(efgFE)rén(g)tem(hghGF) (;) mi(efgef)hi.(ed) *(::) Et.(f) (::)',
  'The Antiphonary sends to the chant of “Dicétur ei: Quid sunt plagæ”, p. 676, and gives the verse its own notes.'),
 # Antiphonarium 1933, appendix p. 14** (approved 5 and 6 May 1948): Immaculati Cordis B.M.V., ad Bened.
 ('A33-ant-obeatavirgo', '1', 'obeatavirgomariatugratiaemater', '(c4) O(df/fe) be(f)á(g)ta(ed) (::) Vir(f)go(e) Ma(c)rí(ef)a:(d) (;) tu(fg) grá(gh)ti(g)æ(fg) Ma(gf)ter,(f) (;) tu(hg) spes(hj) mun(iHG)di,(h) (:) ex(j)áu(ghg)di(ed) nos(f) fí(f)li(e)os(de) tu(dc)os(c) (;) cla(ef)mán(gh)tes(ed) ad(fe~) te.(d) (::)', 0),
]
HEAD = {
 'M36-re-postpassionem': ('Post Passiónem suam', 'Responsorium', '3', 'Matutinum O.P. 1936, pp. 71-72'),
 'M36-ant-consurgens': ('Consúrgens Joseph', 'Antiphona', '7', 'Matutinum O.P. 1936, pp. 105-106'),
 'A33-ant-obeatavirgo': ('O beáta Virgo María', 'Antiphona', '1', 'Antiphonarium O.P. 1933, appendix of 1948, p. 14**'),
}
L.TUNES = []
L.TIES = [
 # t. I p. 564 (S. Agatha, Ant. viij): the notes were on the site already, under the words of the 1862 book
 ('vidistidomineetspectastiagonemmeum', '', ['J1-569-2', '7', 0, 1, '', 0, 'The chant has the shorter words of the Antiphonary: “Vidísti, Dómine, agónem meum”.']),
]
def heads():
    for i, (n, o, m, b) in HEAD.items():
        p = L.W + 'data/chant/op/%s.gabc' % i; g = open(p, encoding='utf-8').read().split('%%\n')[-1]
        open(p, 'w', encoding='utf-8').write('name:%s,;\noffice-part:%s;\nmode:%s;\nbook:%s (read on the page);\n%%%%\n%s' % (n, o, m, b, g))
if __name__ == '__main__':
    L.main()
    if '--write' in sys.argv: heads()
