"""lot_1224b.py [--write]: chants of the Antiphonary of 1862 read by eye on the enlarged page, 24 Dec 2026 (after pieces.py).
Each: id (volume - page of the PDF - staff on it), mode as printed, first letters of the site's key, the notes, a note for the reader.
The letters under the notes must be the letters of the site's text; where the book differs the note says so."""
import sys, re, json, os
W = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')) + '/'
P = [
 ('J1-32-0', '3', 'hypangelinguagloriosiproelium', '(c4) Pan(e)ge(e) lin(f)gua(d) glo(g)ri(g)ó(hj)si(j) (::) Prœ(jk)li(j)um(j) cer(i)tá(h)mi(j)nis,(iHG) (:) et(g) su(h)per(j) Cru(i)cis(h) tro(g)phæ(h)um(g) (;) Dic(h) tri(i)úm(g)phum(f) nó(e)bi(h)lem,(hd) (:) Quá(g)li(g)ter(g) Re(e)démp(g)tor(h) or(h)bis(g) (;) Im(h)mo(i)lá(g)tus(hg) ví(fe)ce(d)rit.(e) (::)', 0),
 ('J1-674-3', '8', 'foderuntmanusmeasetpedesmeosdin', '(c4) Fo(g)dé(gj)runt(h) (::) ma(gf)nus(ghg) me(fg)as,(g) (;) et(ij) pe(k)des(j) me(hj)os:(i) (:) di(k)nu(k)me(j)ra(j)vé(klk)runt(jijkj) (;) óm(h)ni(g)a(h) os(j)sa(ih) me(g)a.(g) (::)', 0),
 ('J1-687-4', '4', 'verelanguoresnostrosipsetulitetdoloresnostrosipseportavitetnos', '(c4) Ve(g)re(hj) (::) lan(jijk)guó(ji)res(hg) (;) no(i)stros(hj) i(h)pse(gf) tu(gFE)lit,(e) (;) et(e) do(f)ló(g)res(g) no(ij)stros(h) (;) i(gf)pse(ghg) por(fe)tá(de)vit:(e) (:) et(fe) nos(fg) pu(g)tá(gh)vi(h)mus(hg) e(fg)um(g) (;) qua(gij)si(h) le(j)pró(iHG)sum,(f) (;) et(hih) per(g)cús(fg)sum(g) (;) a(g) De(hj)o,(h) (;) et(g) hu(gf)mi(gh)li(gf)á(e)tum.(e) (::)', 0),
 ('J1-686-5', '6', 'rbfoderuntmanusmeas', '(c4) Fo(f)dé(f)runt(f) ma(g)nus(f) me(gh)as(hg) *(::) Et(fgh) pe(gFD)des(fg) me(g)os.(f) (::)', 0),
 ('J1-705-6', '6', 'rbverelanguores', '(c4) Ve(f)re(f) lan(f)guó(g)res(f) nos(gh)tros(hg) *(::) I(fd)pse(fg) tu(g)lit.(f) (::)', 0),
 ('J1-676-3', '6', 'rbpropriofilio', '(c4) Pró(f)pri(f)o(f) Fí(g)li(f)o(f) su(gh)o(hg) *(::) Non(f) pe(gh)pér(gFD)cit(fg) De(g)us.(f) (::)', 0),
 ('J1-709-0', '3', 'hyiraiusta', '(c4) I(e)ra(e) ju(f)sta(d) Con(g)di(g)tó(hj)ris(j) (::) Im(jk)br<i>e</i> a(j)quá(j)rum(i) vín(h)di(j)ce(iHG) (:) Cri(g)mi(h)nó(j)sum(i) mer(h)sit(g) or(h)bem,(g) (;) No<i>e</i>(h) in(i) ar(g)ca(f) só(e)spi(h)te:(hd) (:) Mi(g)ra(g) tan(g)dem(e) vis(g) a(h)mó(h)ris(g) (;) La(h)vit(i) or(g)bem(hg) sán(fe)gui(d)ne.(e) (::)', 0),
 ('J1-678-1', '3', 'hyquaenamlingua', '(c4) Quæ(d)nam(e) lin(f)gua(g) ti(h)bi,(gh) (::) <i>o</i> Lán(j)ce(j)a,(k) dé(j)bi(i)tas(h) (:) Gra(j)tes(j) pro(g) mé(hg)ri(f)t<i>o</i> est(e) (;) a(h)pta(h) re(ixi)pén(g)de(f)re?(gh) (:) Chri(gf)sti(g) vi(h)ví(j)fi(i)cum(h) (;) nam(j)qu<i>e</i> á(h)pe(g)ris(hg) la(f)tus,(ed) (;) Un(hj)d<i>e</i> Ec(g)clé(fED)si(fh)a(g) ná(fe)sci(d)tur.(e) (::)', 0),
 ('J1-413-0', '3', 'hypangelinguagloriosaevirginis', '(c2) Pan(d)ge(d) lin(exe)gua(c) glo(f)ri(f)ó(gi)sæ(i) (::) Vír(ij)gi(i)nis(i) mar(h)ty(g)ri(i)um:(hGF) (:) Gem(f)mæ(g) ju(i)bar(h) pre(g)ti(f)ó(g)sæ(f) (;) De(g)scén(h)dat(f) in(exe) mé(d)di(g)um,(gc) (:) Ut(f) il(f)lú(f)stret(d) te(f)ne(g)bró(g)sæ(f) (;) Men(g)tis(h) do(f)mi(gf)cí(exed)li(c)um.(d) (::)', 0),
 ('J2-329-0', '2', 'hylumeninterris', '(f3) Lu(f)men(e) in(fh) ter(hg)ris(fg) (;) pó(f)pu(f)li(e) fi(f)dé(h)lis,(h) (::) Ci(ih)vis(i) et(j) cæ(ih)li(hi) (;) mo(h)do(g) fa(f)ctus(g) al(f)ti,(e) (:) A(fghg)cta(f) Vin(e)cén(h)ti(h) (;) tu(i)a(j) con(i)ci(h)nén(iHG)tes(f) (;) Dí(h)ri(g)ge(h) vo(gFE)ces.(f) (::)', 0),
 ('J2-353-8', '1', 'hyadesttriumphus', '(c4) A(d)dest(ixhiHG) tri(f)úm(ed)phus(c) nó(f)bi(g)lis,(h) (::) Fes(h)túm(j)que(k) cæ(jIH)li(g) cú(jIH)ri(i)æ,(h) (:) Quo(j) ro(k)sa(j) de(hgh)lec(f)tá(gf)bi(g)lis(h) (;) Of(d)fér(fgh)tur(g) Re(fED)gi(c) gló(fED)ri(e)æ.(d) (::)', 0),
 ('J2-409-0', '4', 'hysummiparentis', '(c4) Sum(f)mi(efgh) Pa(g)rén(fED)tis(f) Fí(efgf)li(e)o,(e) (::) Pa(g)tri(hj) fu(h)tú(gf)ri(g) sæ(g)cu(f)li,(ed) (:) Pa(cd)cis(d) be(d)á(d)tæ(fe) Prín(de)ci(e)pi,(e) (;) Pro(g)má(gh)mus(g) o(fED)re(f) cán(efgf)ti(e)cum.(e) (::)', 0),
 ('J1-499-8', '6', 'omnesgentesquascumquefecistivenientetadorabuntcoramtedomineetglorifica', '(c4) Om(f)nes(fe) gen(df)tes,(d) (::) quas(dc)cúm(fg)que(h) fe(ghg)cís(f)ti,(f) (;) vé(ixfgi)ni(i)ent,(ih) (;) et(g) ad(h)o(g)rá(h)bunt(f) co(ixhij)ram(ih) te,(gh) (;) Dó(hg)mi(f)ne:(f) (:) et(f) glo(gh)ri(hh)fi(g)cá(fe)bunt(dc) (;) no(g)men(ghg) tu(f)um.(f) (::)', 0),
 ('J1-610-2', '4', 'ivadoremusregemarchangelorum', '(f3) A(e)do(ef)ré(fghg)mus(fgf) (::) Re(ef)gem(f) (;) Ar(h)chan(h)ge(h)ló(ixhjkJI)rum:(ji) *(::) Qui(g) pri(ij)vi(i)lé(hg)gi(f)o(g) (;) An(e)nun(e)ti(e)a(ef)ti(f)ó(fhfg)nis(fe) (;) Ga(i)bri(i)é(i)lem(h) il(h)lu(ij)strá(i)vit(hg) (;) Ar(fh)chán(hg)ge(f)lum.(g) (::)', 0),
 ('J1-610-5', '4', 'gabrielfacmeintelligere', '(c4) Gá(d)bri(e)el,(f) (::) fac(g) me(g) in(g)tel(g)lí(gFDef)ge(f)re(f) (;) vi(e)si(f)ó(g)nem:(g) (:) et(g) di(g)xit(f) mi(g)hi(h) An(gh)ge(e)lus:(e) (:) E(dh)go(h) os(ixhi)tén(hg)dam(g) (;) quæ(g) fu(g)tú(gf)ra(f) sunt(ef) (;) ma(h)le(h)di(h)cti(gf)ó(g)nis(fe) tém(d)po(d)re,(d) (;) quó(e)ni(f)am(g) tem(h)pus(g) (;) fi(g)nem(f) ha(g)bet.(e) (::)', 0),
 ('J1-610-9', '1', 'eccevirgabrielcito', '(c4) Ec(d)ce(ef) vir(ge) (::) Gá(ghFE)bri(d)el(dfd/dc) (;) ci(f)to(g) vo(h)lans(g) té(f)ti(g)git(fgFD) me,(d) (:) et(gh) dó(f)cu(f)it(fe) me(ce) vi(g)si(fe)ó(d)nem.(d) (::)', 0),
 ('J1-610-12', '8', 'ioannesvocabiturnomeneiusinquit', '(c4) Jo(d)án(dc)nes(f) (::) vo(g)cá(fgh)bi(h)tur(h) (;) no(ixih)men(g) e(fh)jus,(g) (:) in(g)quit(g) Ar(g)chán(g)ge(g)lus(e) Gá(gh)bri(g)el(f) (;) ad(f) Za(g)cha(fe)rí(df)am:(fc) (:) et(g) in(g) na(g)ti(g)vi(g)tá(e)te(g) e(hg)jus(fg) (;) mul(ec)ti(eg) gau(fe)dé(d)bunt.(d) (::)', 0),
 ('J1-612-7', '4', 'gabrielarchangelusnuntius', '(c4) Gá(defe)bri(d)el(d) (::) Ar(de)chán(ed)ge(c)lus(c) (;) nún(ixfgh)ti(h)us(hih) (;) est(fe) e(d)léc(fg)tus(e) a(fe) Dó(d)mi(c)no,(d) (:) at(ixhih)que(g) in(h)ter(iyji) An(jkJI)ge(h)los(h) (;) ma(hhg)gis(fe) di(fgFE)léc(d)tus.(d) (::)', 0),
 ('J1-612-10', '2', 'supraceterosdomini', '(f3) Su(ff)pra(ef) (::) cé(h)te(g)ros(f) (;) Dó(gf)mi(e)ni(f) An(ghg)ge(f)los(f) (:) il(g)lu(h)mi(i)ná(hg)tus,(fe) (;) nos(ef)træ(e) Re(e)pa(f)ra(hg)ti(f)ó(gh)nis(i) (;) le(h)ga(hg)ti(fg)ó(fe)nem(e) (;) ad(fe) Ma(g)rí(hg)am(f) dé(ef)tu(f)lit.(f) (::)', 0),
 ('J1-613-3', '7', 'quasiunusdeparadisifluminibusarchangelus', '(c4) Qua(g)si(h) u(ghij)nus(j) (::) de(j) Pa(i)ra(j)dí(k)si(j) (;) flu(ji)mí(hih)ni(g)bus,(g) (;) Ar(g)chán(h)ge(g)lus(g) Gá(hj)bri(j)el(ij) (;) in(j)car(j)na(ji)ti(h)ó(ji)nis(jk) grá(kj)ti(i)am(i) (;) ad(ijk) Ma(ji)rí(hi)am(hg) (;) Vír(hgg)gi(f)nem(gh) ad(gf)dú(e)xit.(e) (::)', 0),
 ('J1-757-0', '1', 'estotefortesinbelloetpugnatecumantiquoserpenteetaccipietisregnumaeternumdicit', '(c4) E(f)stó(h)te(g) (::) for(h)tes(g) in(f) bel(g)lo,(d) (;) et(ixhih) pu(gh)gná(jk)te(jkj) (;) cum(j) an(ji)tí(g)quo(ij) ser(i)pén(hi)te:(h) (:) et(h) ac(ghg)ci(e)pi(f)é(gh)tis(g) (;) re(hf)gnum(g) æ(f)tér(fe)num,(dc) (;) di(d)cit(efe) Dó(d)mi(d)nus.(d) (::)', 0),
 ('J2-336-2', '1', 'adsitnobispropitius', '(c4) Ad(dc)sit(df) (::) no(efd)bis(d) (;) pro(f)pí(ixfghi)ti(h)us(h) (;) in(h) hu(h)jus(gf) vi(gh)tæ(h) (;) vés(ixhjkJHi)pe(h)re(h) (:) ad(hk) Chris(kjj)tum(hg) (;) nos(f) Vin(gh)cén(ixhi)ti(h)us(h) (;) tu(dc)to(f) fe(gh)rens(h) (;) i(hGE)tí(fgFED)ne(c)re,(d) (:) al(ce)le(edfED)lú(cd)ia.(d) (::)', 0),
 ('J2-343-0', '6', 'agnessorornostra', '(c4) A(f/fEDC)gnes,(ff) (::) So(g)ror(hGF) nos(ef)tra,(f) (;) De(h)um(ixji) pro(hg) no(fED)bis(e) ín(fe)vo(d)ca:(c) (:) A(f)gnes(g) A(h)gni(f) Spon(ixiHG)sa,(h) (;) sa(ixi)lú(j)tem(iHG) (;) no(f)bis(ghg) ím(fED)pe(e)tra,(f) (;) al(f)le(gf)lú(ghG)ia.(f) (::)', 0),
 ('J2-380-8', '8', 'exsultatpiispiritus', '(c4) Ex(g)súl(gj)tat(h) (::) Pi(hg)i(f) spí(ghg)ri(f)tus(g) (;) in(g) De(ijk)o(k) (;) sa(ji)lu(hg)tá(h)ri,(g) (:) qui(d) jus(fgh)sit(g) (;) pi(g)is(gh) rí(hg)ti(f)bus(f) (;) Pi(fhj)um(i) ma(j)gni(k)fi(h)cá(g)ri,(gFD) (;) al(fE)le(fg)lú(g)ia.(g) (::)', 0),
 ('J2-453-7', '6', 'quoniammultumdilexeras', '(c2) Quó(fgh)ni(g)am(gf) (::) mul(g)tum(f) (;) di(f)lé(fghih)xe(g)ras,(g) (;) di(g)mís(h)sa(i) sci(hg)to(f) (;) ti(g)bi(f) pec(f)cá(fghih)mi(g)na:(g) (:) et(hj) fi(ih)de,(g) qua(gh) pol(g)les,(f) (;) sa(de)cra(dc) (;) in(fgh) pa(hGF)ce(g) re(ghg)mít(f)to.(f) (::)', 0),
 ('J2-523-9', '1', 'tuumdominefacsentiamus', '(f3) Tu(e)um,(f) Dó(h)mi(h)ne,(hg) (::) fac(h) sen(i)ti(g)á(ij)mus(hg) (;) au(h)xí(fghGF)li(e)um,(e) (:) qui(h) be(h)á(kxjki)ti(ji) Hy(h)a(h)cín(ij)thi(i) (;) de(h)pós(i)ci(h)mus(gh) (;) pa(i)tro(hg)cí(f)ni(f)um.(f) (::)', 0),
 ('J2-655-6', '1', 'admirabileestnomentuumdominequiagloria', '(c4) Ad(c)mi(d)rá(ixdhi)bi(h)le(h) est(h) (::) no(h)men(g) tu(fgh)um(h) (;) Dó(d)mi(c)ne:(cd) (:) qui(dh)a(h) gló(hj)ri(h)a(hg) et(h) ho(gf)nó(gh)re(h) (;) co(h)ro(gf)ná(e)sti(f) Sanc(g)tos(fe) tu(d)os,(d) (:) et(d) con(f)sti(g)tu(g)í(h)sti(fe) e(df)os(fc) (;) su(c)per(d) ó(ffg)pe(f)ra(f) (;) má(h)nu(g)um(fe) tu(fgFE)á(d)rum.(d) (::)', 0),
 ('J2-859-0', '6', 'eccemariaeratspesnostra', '(c4) Ec(gj)ce(h) (::) Ma(gf)rí(gh)a(g) (;) e(h)rat(gf) spes(gh) no(f)stra;(f) (:) ad(f) quam(h) con(j)fú(k)gi(j)mus(ji) (;) in(g) au(h)xí(j)li(i)um,(i) (:) ut(k) li(k)be(h)rá(kl)ret(k) nos,(j) (:) et(j) ve(hj)nit(i) in(h) ad(g)ju(h)tó(h)ri(j)um(i) no(g)bis.(g) (::)', 0),
 # found by the book's own index (t. I pp. 905-935 of the PDF)
 ('J1-704-3', '3', 'verelanguoresnostrosipsetulitetdoloresnostrosipseportavit$', '(c4) Ve(g)re(hj) (:) lan(jijk)guó(ji)res(hg) (;) no(i)stros(hj) i(h)pse(gf) tu(gFE)lit,(e) (:) et(e) do(f)ló(g)res(g) no(ij)stros(h) (;) i(gf)pse(g) por(gf)tá(e)vit.(e) (::)', 0),
 ('J1-697-2', '6', 'rbtuamsindonem', '(c4) Tu(g)am(f) Sín(gh)do(h)nem(hg) *(::) Ve(fgh)ne(g)rá(fd)mur,(fg) Dó(g)mi(f)ne.(f) (::)', 0),
 ('J1-697-8a', '6', 'rbomnisterraadoretteetpsallattibi$', '(c4) O(f)mnis(f) ter(g)ra(f) a(f)dó(g)ret(gh) te,(hg) *(::) Et(fgh) psal(gFD)lat(fg) ti(g)bi.(f) (::)', 0),
 ('J1-855-5', '6', 'rbpanemcaelidediteis$', '(c4) Pa(g)nem(f) cæ(gh)li(hg) *(::) De(fd)dit(fg) e(g)is.(f) (::)', 0),
 ('J1-855-7', '6', 'rbcibaviteosexadipefrumenti$', '(c4) Ci(f)bá(g)vit(f) e(gh)os(hg) *(::) Ex(g) á(fgh)di(g)pe(fd) fru(fg)mén(g)ti.(f) (::)', 0),
 ('J1-855-9', '6', 'rbeducaspanemdeterra$', '(c4) E(f)dú(gh)cas(hg) *(::) Pa(fgh)nem(gFD) de(fg) ter(g)ra.(f) (::)', 'In the Antiphonary the star stands after “Edúcas”.'),
 ('J1-662-0', '6', 'rbtristisestanimamea$', '(c4) Tri(f)stis(gh) est(hg) *(::) A(fd)ni(f)ma(g) me(g)a.(f) (::)', 0),
 ('J1-133-0', '6', 'benedictusdominusdeusmeus$', '(c4) Be(f)ne(g)dí(gh)ctus(gf) (::) Dó(gf)mi(e)nus(dc) (;) De(f)us(g) me(g)us.(f) (::)', 0),
 ('J1-335-0', '4', 'ivhodiesivocemdominiaudieritis', '(f3) Hó(efhgh)di(h)e(h) (::) si(h) vo(h)cem(h) e(h)jus(h) au(fhg)di(hi)é(ihijij)ri(j)tis,(ji) *(::) No(gh)lí(i)te(h) ob(hg)du(fe)rá(f)re(hfghif/fe) (;) cor(hh)da(h) ve(hi)stra.(g) (::)', 'The chant has the words of the Antiphonary: “ejus” for “Dómini”.'),
 ('J1-681-9a', '8', 'hisplagatussumindomoeorumquidiligebantme$', '(c4) His(gj) (::) pla(hGF)gá(gh)tus(h) sum(g) (;) in(ij) do(k)mo(j) e(hj)ó(j)rum,(j) (;) qui(ji) di(h)li(jh)gé(i)bant(h) me.(g) (::)', 0),
 ('J1-736-5', '7', 'virgomarianonestullasimilem', '(c3) Vir(e)go(g) Ma(h)rí(ij)a,(i) (::) non(j) est(k) ul(j)la(i) sí(j)mi(i)lem(g) (;) pas(h)sa(ij) do(j)ló(i)rem(i) (;) in(i)ter(iHGF) mu(g)lí(f)e(e)res:(e) (:) dum(h) Cru(g)ci(h)fí(ij)xum(i) (;) cer(j)nis(k) mo(j)ri(i) Fí(ji)li(h)um.(g) (:) O(h)ra(ij) pro(j) no(i)bis,(i) (;) pi(i)a(iHGF) De(g)i(f) Gé(e)ni(e)trix.(e) (::)', 0),
 ('J1-706-0', '1', 'egosumvestraredemptio', '(c4) E(c)go(cd) sum(d) (::) ve(de)stra(ed) re(c)dém(dfgFE)pti(d)o:(d) (:) ma(d)nus(ef) me(gh)æ,(hf) (;) quæ(gFE) vos(c) fe(dfgFE)cé(d)runt,(d) (;) cla(de)vis(dc) con(df/fe)fí(d)xæ(cd) sunt:(d) (:) pro(d)pter(d) vos(fe) fla(fg)gél(gfg)lis(d) (;) cæ(dg)sus(gFE) sum,(d) (;) spi(f)nis(ef) co(d)ro(c)ná(ef)tus(ed) sum:(d) (:) a(dh)quam(gf) pé(g)ti(h)i(h) pen(hj)dens,(g) (;) et(f) a(gh)cé(hg)tum(fe) por(f)re(fgFE)xé(d)runt:(d) (:) in(d) es(ef)cam(f) me(ed)am(d) (;) fel(de) de(e)dé(dc)runt,(c) (;) et(c) in(d) la(fe)tus(fg) lán(cd)ce(d)am:(d) (:) mór(dh)tu(h)us(gFE) (;) et(d) se(e)púl(f)tus(g) (;) re(gh)sur(g)ré(gFE)xi:(d) (:) vo(fe)bís(cd)cum(ffg) sum,(f) (;) et(fh/hg) vi(fED)vo(c) (;) in(egFE) æ(d)tér(d)num.(d) (::)', 0),
 ('J1-706-7', '7', 'quisestquivenitdeedomtinctisvestibusdebosra$', '(c3) Quis(i) est(i) i(i)ste(i) (::) qui(i) ve(g)nit(i) de(j) E(i)dom,(i) (;) tin(ij)ctis(i) vé(g)sti(h)bus(ih) de(f) Bos(e)ra?(e) (:) I(h)ste(h) for(h)mó(fh)sus(gf) (;) in(ef) sto(g)la(f) su(e)a.(e) (::)', 'The chant has the words of the Antiphonary: “Quis est iste qui venit”, and at the end “Iste formósus in stola sua”.'),
 ('J2-368-0', '1', 'detcatharinafruinos', '(c4) Det(dc) Ca(f)tha(g)rí(fgh)na(h) (::) fru(h)i(gh) nos(h) ve(ixih)ro(g) (;) lú(h)mi(j)ne(k) Chri(jIH)sti,(h) (:) ac(h) só(g)ci(h)et(gf) sú(ghf)pe(e)ris(d) (;) Vir(ef)go(d) be(c)á(eg)ta(fe) cho(d)ris,(dc) (;) al(d)le(efe)lú(d)ia.(d) (::)', 'The chant has the words of the Antiphonary: “ac” for “et”.'),
]
# the hymn of a tune by the rank of the day (tools/office/hymntones09.py): only the score, no tie
TUNES = [('J1-847-5', '4', '(c4) Pi(h)a(hg) Ma(fED)ter(g) et(h) hú(hijIH)mi(g)lis,(h) (::) Na(d)tú(h)ræ(g) me(fe)mor(d) frá(efgf)gi(e)lis,(e) (:) In(e) hu(f)jus(eDC) vi(g)tæ(h) flúc(hijIH)ti(g)bus(h) (;) Nos(d) re(h)ge(g) tu(fef)is(d) pré(efgf)ci(e)bus.(e) (::)'),
 ('J1-776-0', '7', '(c3) De(e)us(g) tu(h)ó(i)rum(iji) mí(hg)li(h)tum(i) (::) Co(g)ró(i)na,(h) sors(gf) et(g) præ(fe)mi(f)um,(e) (:) Lau(i)des(i) ca(j)nén(l)tes(k) Már(ji)ty(h)ris(gfg) (;) Ab(e)sól(fg)ve(h) ne(gf)xu(g) crí(fe)mi(f)nis.(e) (::)'),
 ('J1-776-2', '8', '(c4) De(g)us(g) tu(h)ó(g)rum(f) mí(g)li(h)tum(gh) (::) Co(j)ró(j)na,(j) sors(jk) et(ji) præ(h)mi(i)um,(ji) (:) Lau(h)des(i) ca(j)nén(h)tes(g) Már(h)ty(g)ris(fef) (;) Ab(d)sól(e)ve(f) ne(g)xu(f) crí(h)mi(g)nis.(g) (::)')]
# scores the site has already: the texts that the books send to them, or that differ by the end of Paschaltide or the Saint's name
TIES = [('hypraeclaracustosvirginumintacta', '', ['Ta1-644', '1', 0, 1, '']),      # (the score has every strophe, with the older words: js/office.js sets the page's own)
 ('rborapronobissanctadeigenetrix', '', ['5839', '6', 0, 1, '', 0, 0, 'utdignieficiamurpromisionibuscristi', 'br6']),
 ('factumestcumdanielvisionem', 'apparuit', ['J2-317-10', '4', 0, 0, '', 0, 'The chant has the words of the Antiphonary: “autem cum” for “cum”.']),
 ('confessordomininicolaeastantem', '', ['7239~Nicoláe', '1', 0, 1, '']), ('confessordominiaimoastantem', '', ['7239~Aimo', '1', 0, 1, '']),
 # t. I p. 607: "Cantus ut infra, pag. 621, addendo nomen Gabriel, post dictionem Angelus"
 ('requomodofietistudrespondensaitmariaquiavirumnoncognoscoangelusgabriel', '', ['5258', '1', 0, 1, '', 0, 'The Antiphonary gives the chant of 25 March, the name Gábriel added after Angelus.']),
 # t. II p. 411: "Cant., p. *26. cum nomine Præcursóris loco Evangelistárum"
 ('ivregempraecursorisdominum', '', ['Nc40b', '4', 0, 1, '', 0, 'The Antiphonary gives this chant, with Præcursóris in the place of Evangelistárum.'])]
def main():
    sys.path.insert(0, W + 'tools/chant'); import match_offices as MO
    O = json.load(open(W + 'data/chant/office.json', encoding='utf-8')); keys = list(MO.pieces()); w = '--write' in sys.argv; bad = 0
    for i, mode, key, g, note in P:
        c = [k for k in keys if (k == key[:-1] if key.endswith('$') else k.startswith(key))]
        if len(c) != 1: print('KEY', i, key, [x[:70] for x in c]); bad += 1; continue
        k = c[0]; resp = k.startswith('re') and '*(:' in g; L = MO.lyrics(g, True); a = MO.K(k[2:] if k[:2] in ('hy', 'rb', 'iv') and not k.startswith('ipse') or resp else k)      # (an antiphon may begin with Re-: Récipe me)
        for x in re.findall(r'\(([^)]*)\)', g): assert re.match(r'^(?:[cf][b]?[1-4]|::|:|;|(?:[a-mA-M]~?|[g-m][xy]|exe|exed|/)+)$', x), (i, x)
        assert g.count('(') == g.count(')')
        q = MO.lyrics(re.split(r'\*\(:+\)', g)[0], True) if resp else L
        if not (a == q or a.startswith(q) and resp) and not note: print('WORDS', i, '\n  ', a, '\n  ', q); bad += 1
        if k in O: print('HAS', i, k[:50], O[k][:3])
        e = [i, mode, 0, 1, '', 0, note or 0] + ([MO.verse_of(g)] if resp else ['', 'br6'] if k.startswith('rb') and mode == '6' else []) if resp or note or k.startswith('rb') else [i, mode, 0] if k.startswith('hy') else [i, mode, 0, 1, '']
        if k.endswith('alleluia') and 'T. P.' in g: e[2] = 1
        print(i, mode, k[:46], e[2:])
        if w and not bad: open(W + 'data/chant/op/%s.gabc' % i, 'w', encoding='utf-8').write(g + '\n'); O[k] = e
    for i, mode, g in TUNES:
        if w and not bad: open(W + 'data/chant/op/%s.gabc' % i, 'w', encoding='utf-8').write(g + '\n')
    for key, end, e in TIES:
        c = [k for k in keys if k.startswith(key) and k.endswith(end)]
        if not c: print('TIE', key); bad += 1
        for k in c:
            if k.startswith('re'): e = e + [MO.verse_of(open(W + 'data/chant/op/%s.gabc' % e[0].split('~')[0], encoding='utf-8').read())]
            if k.endswith('alleluia'): e = e[:2] + [1] + e[3:]
            print('tie', k[:70], k[-20:], e); O[k] = e
    if w and not bad: json.dump(O, open(W + 'data/chant/office.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(len(P), 'pieces,', bad, 'to look at')
if __name__ == '__main__': main()
