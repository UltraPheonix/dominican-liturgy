# rq report (22 Dec 2026, on v615; worktree /tmp/wt-rq, uncommitted)

Sources seen on the image: Missale O.P. 1965 (M65; Joseph's Drive, 1965_Missale_OP.pdf, copied to the laptop, qc1221/rq, by the way tools/WORKING.md gives; the pdf pages are
given below). The Missal of 1939 (M39) from its text on file, tools/sources/m39pages and rubrics.html (no image of it here). Ordo 1944 (q.py), Ordo 2026 (tools/sources/ordo_op_2026.txt).

## JOB 1: the Mass
### 1. The 14 dates without a Mass (1960)
Cause: js/mrank60.js names the Masses EpiDom1 and PentDom1 rightly (R. 17; Ordo 2026), but data/masses.js had neither: the 1939 Missal has not these Masses (its Sundays are the
Holy Family and the Trinity), and on 2 Dec Joseph left them "not available yet" because no Dominican book has their chant (tools/handoff/RULINGS.md l. 193). His later rulings
(3 Dec 17:07: the 1960 books give the texts the 1939 Missal lacks; "texts only until a Dominican source is found", St Pius X, St Joseph the Worker) cover the case.
Done: tools/cal60/m65_masses.py (new) writes both from M65: pp. 27-28 (pdf 46-47) and 199-200 (pdf 134-135), every word read on the image and compared with the Vulgate word by word.
Text without notes, except the Offertories and the Communion that the Graduale 1950 has with the same words (6611, 5467, 6592). English: Douay; the Secret and Postcommunion of EpiDom1
from the St Dominic Missal; the other four prayers "AI translation". No Alleluia, Gloria, Credo on these ferias (rubrics printed there). 1096 days x 2 calendars: 0 without a Mass.
### 2. The points of mass/report.md
- A1 and A2 were already right in v615.
- A1 bis (found now, A): 29, 30, 31 Dec in 1960 and 30 Dec 2028 in 1939 had the whole third Mass of Christmas (Isaias 52, Hebrews 1, John 1, Sequence). M39 p. 28 "Die infra Octavam
  Nativitatis" = M65 pp. 20-21 (pdf 43), Ordo 1944 30 Dec "Missa de die infra oct. Nat. Puer natus": Titus 3, Luke 2 "Pastores loquebantur", no Sequence. Corrected.
- B1: 28 Dec 1960: violet, no Gloria, no Alleluia, as M39 (De coloribus n. 4 "extra Dominicam"; XIII.6), by Joseph's rule of 3 Dec (1960 = the calendar only); Ordo 2026 also prints violet.
- B2: the Vigil of Pentecost 1960 has the Gloria (M39 p. 241 and 242; M65 p. 185 "Dicitur Gloria in excelsis"). Corrected.
- B3: 28 April 1960, St Paul of the Cross: his proper Mass Christo confixus, M65 pp. 420-422 (pdf 257-258), new key S0428_2, with his own three prayers as M39 pp. 420-421 prints them (they were on the site).
  Still "N.": the Common offered as an alternative for Bl. Fra Angelico, 18 Feb 2028 (no Dominican book on file has prayers of his).
- B4: Sunday II after Pentecost 1960 and its ferias: "Dominica II post Pentecosten", green, no Sequence (M65 p. 203, pdf 136). 1939 unchanged (M39 p. 262 prints the Sequence).
- B5: both right: 1939, Rubr. 1924 XXIX.4 (first day free of Totum Duplex I-II cl.: 5 April is St Vincent, so 6 April, as the 1954 Office); 1960, M65 R. 89 a (Monday after Low Sunday).
### 3. Found while checking against the Ordo 2026 (365 days, colour, Gloria, Alleluia, Preface) and the Missals, corrected
- 1960, 7-12 Jan before the Sunday: Alleluia, Sequence and proper Communicantes taken out (M65 p. 25, pdf 45). 1939, within the octave of the Epiphany: the Sequence taken out (M39 p. 36 "excepta Sequentia").
- 1960, 2-5 Jan: no Alleluia, and the prayers of those ferias (M65 p. 21-22, pdf 43-44: Deus qui salutis, Muneribus nostris, Haec nos).
- 1960, ferias after the Ascension: one Alleluia verse, no proper Communicantes (M65 p. 184, pdf 127); 13 Jan 1960 no proper Communicantes (M65 p. 28-29). The procession of Ascension Day no longer offered on the days after it.
- Both calendars: ferias after a resumed Sunday after the Epiphany (Epi3r-Epi6r): the Alleluia taken out (M39 XIII.6, XVII).
- 1939, 30 Dec (the Sunday's Office transferred): its Alleluia restored (it has Te Deum and Gloria; XIII.6 speaks of ferias).
- 1960, 24 April (Crown of Thorns): Preface of the Holy Cross (M65 R. 449 a; p. 419, pdf 256).
- gabc/4933.gabc (Offertory of the Sunday after Christmas): "firavit" -> "firmávit" (M39 p. 27; M65 p. 20), notes unchanged. orations.js S1228 "hodierna" -> "hodiérna" (M65 p. 362, pdf 227).
- St Pius X and the source line: "Missale O.P. (1960)" -> "(1965)", the date of the book.
### For Joseph
- EpiDom1/PentDom1 now show the Missal's text without notes. On 2 Dec 2026 he left them "not available yet" for want of a Dominican chant; his rule of 3 Dec (1960 books for what the 1939 Missal lacks,
  texts only, as for St Pius X) was followed. If he wants the old state, take the two keys out of data/masses.js.
- 28 April 1960: M65's own Mass (Christo confixus) is given; the Ordos 2025-2027 cite the Common Iustus ut palma (M39 p. 22*) with his prayers. The Missal was followed, as for St Pius X.
- 1960, Preface of Corpus Christi (site: Nativity, as M39) and of the Transfiguration (site: Trinity, as M39): M65 (pp. 202, 498-499) prints none and the Ordo 2026 gives the Common Preface. Left as it is.
- 28 Dec 1960: M65 p. 362 prints the Alleluia, and the Ordo 2026 has "Gloria"; the site follows his ruling (1939 rules: none). 
- 18 Feb 2028, optional Mass of Bl. Fra Angelico from the Common: the prayer still has "N.", as the Missal prints a Common.
### Not done / seen, not changed
- 1960: the commemoration on 28 April is headed "B. Ludovici" (the 1939 title); in 1960 he is "S. Ludovici".
- M39 was checked on its machine text on file (m39pages), not on an image: there is no copy of the book here or on the laptop.
- Four booklets were opened after the change (priest, readings, choir on 29 Dec; people on 4 Jan), not every date.
### Also corrected
- js/mrank60.js: Memoriae the Ordo marks "in SFAS" (United States) are no longer listed for the whole Order (21 days in 2026-2028).
- data/search.js: the three new Masses added to the search.
- A3: not a fault. The priest's booklet of Holy Thursday 2027 is ready after 175 s when run alone (483 pages).
### Checks
- Engine sweep, 1,096 days x 2 calendars, old against new: only the days named above change; 0 days without a Mass, 0 errors (/tmp/qc/out/rq/t/diff.py).
- The 70 corrected days from today to 2028, all five forms: 350 pages, 0 errors, 0 empty chants (rf0-4.json).
- tools/check/mass_sweep.py: 224 cases, 0 flagged. tools/cal60/test60.js: same result as v615. ask_test 80/80.
- Files: js/app.js, js/mrank60.js, data/{masses,orations,readings33,kalendar60,search}.js, data/r33/{adv,pent,s04,s09}.js, gabc/4933.gabc, tools/cal60/{m65_masses.py (new),kal60.json,keys60.py}.

# JOB 2: the words under the chant (worktree on v617)

Words and syllables only. A script compared the notes of every edited score with the version of v617: 39 of 39 have the same notes in the same order; 38 also have the same bars (Ta3-526 has one more double bar).

## 2.1 Corrected: 38 scores of the list, each looked at on the page image

- **5633** (Ant. 1933 p. 194 (pdf 198))
  - `nmus(f)` -> `mnus(f)`
- **5698** (Ant. 1933 p. 393 (pdf 399))
  - `psis:(i)` -> `pis:(i)`
- **9977** (Ant. 1933 p. 293 (pdf 297))
  - `ex(g)` -> `et(g)`
- **6084** (Ant. 1933 p. 301 (pdf 305) misprints "audem"; Ant. 1862 I (pdf 161) and the Breviary: "laudem")
  - `au(d)` -> `lau(d)`
- **6030** (Ant. 1933 p. 305 (pdf 309))
  - `dár(ig/hvGFg)` -> `dá(ig/hvGFg)`
- **6657** (Ant. 1933 p. 324 (pdf 329))
  - `fér(h)` -> `fé(h)`
- **9991** (Ant. 1933 p. 701 (pdf 706))
  - `tu(gh)sti(h)` -> `sti(gh)tu(h)`
- **9986** (Ant. 1933 p. 409 (pdf 415))
  - `li(g)` -> `lu(g)`
- **6164** (Ant. 1933 p. 706 (pdf 711))
  - `et(i)` -> `ex(i)`
- **5289** (Ant. 1933 p. 445 (pdf 451))
  - `num(fe)` -> `nim(fe)`
- **7161** (Ant. 1933 p. 454 (pdf 460))
  - `runt(gh)` -> `rent(gh)`
- **6646** (Ant. 1933 p. 493 (pdf 499))
  - `di(h)` -> `si(h)`
- **16729** (Matutinum 1936 p. 31 (pdf 18))
  - `(gy) sti(hg ijh)` -> `(gy)sti(hg ijh)`
- **4573** (Ant. 1933 (pdf 110): "For-tis"; stray space in the file)
  - `for (egFE)` -> `for(egFE)`
- **6947** (Ant. 1933 p. 371 (pdf 377))
  - `co(g)ní(fe)` -> `con(g)ví(fe)`
- **4769** (Ant. 1933 (pdf 834))
  - `us,(e)` -> `jus,(e)`
- **7129** (Ant. 1933 (pdf 597))
  - `set(h)` -> `et(h)`
- **6273** (Ant. 1933 (pdf 889) misprints "prómines"; Ant. 1862 II (pdf 476) and the Breviary: "próminens")
  - `ni(hg)mes(g)` -> `mi(hg)nens(g)`
- **6567** (Ant. 1933 (pdf 903))
  - `gi(gf)` -> `di(gf)`
- **7166** (Ant. 1933 (pdf 936) misprints "frúeis"; Ant. 1862 II (pdf 552) and the Breviary: "frúeris")
  - `is(e)` -> `ris(e)`
- **5987** (Ant. 1933 (pdf 614))
  - `ó(hg)` -> `ró(hg)`
- **6345** (Ant. 1933 (pdf 989))
  - `no(f)` -> `num(f)`
- **J1-147-0** (Ant. 1862 I p. 142 (pdf 147))
  - `gua(gf)` -> `guæ(gf)`
- **Ta4-1080** (Ant. 1862 II p. 656 (pdf 658))
  - `nos(e)tri.(e)` -> `Ja(e)cob.(e)`
- **Ta2a-735** (Ant. 1862 I p. 561 (pdf 566): syllables of "agónem" and "précibus" only)
  - `agó(h/hg)` -> `a(h)gó(hg)`
  - `préci(i)bus(h/gh)` -> `pré(i)ci(h)bus(gh)`
- **Ta3-278** (Ant. 1862 II (pdf 820))
  - old: `(c4) Ne(h)quán(fg)do(g) (::) rá(h)pi(g)at(g) ut(g/h) leo(g) (;) á(h/g)ni(f)mam(gh) me(h)(:) am,dum(h) non(j) est(ji) qui(hg) rédi(hi/hg)mat,(g) (;) ne(g)que(g) qui(g/g) sal(f)vum(gh) fá(hg)ci(g) (::)`
  - new: `(c4) Ne(h)quán(fg)do(g) (::) rá(h)pi(g)at(g) ut(g) le(h)o(g) (;) á(h)ni(g)mam(f) me(gh)am,(h) (:) dum(h) non(j) est(ji) qui(hg) ré(hi)di(hg)mat,(g) (;) ne(g)que(g) qui(g) sal(g)vum(f) fá(gh)ci(hg)at.(g) (::)`
- **Ta4-1079** (Ant. 1862 II p. 655 (pdf 657), same melody)
  - old: `(c4) Dó(fgh)mi(h)nus(h) (::) san(h)ctis(g) su(h)is(ghg) (;) is(e) no(f)tam(g) fe(e)cit(gh) vi(fe)am(d) vitæ,(d) (:) et(g) ad(g)im(e)plé(gh)vit(fe) e(df)os(fd) (;) os(dc) læ(fgh)tí(h)ti(ghg)(;) a(ef) cum(g) vul(fe)tu(d) suo.(d) (::)`
  - new: `(c4) Dó(fgh)mi(h)nus(h) (::) San(h)ctis(g) su(h)is(ghg) (;) no(e)tam(f) fe(g)cit(e) vi(gh)am(fe) vi(d)tæ,(d) (:) et(g) ad(g)im(e)plé(gh)vit(fe) e(df)os(fd) (;) læ(dc)tí(fgh)ti(h)a(ghg) (;) cum(ef) vul(g)tu(fe) su(d)o.(d) (::)`
- **Ta3-952** (Ant. 1862 II p. 441 (pdf 442), same melody)
  - old: `(c4) Tu(h) es(hf) vas(gh) (::) e(g)le(h)cti(g)ó(h)nis,(g) (;) nis,(g) sancte(hj/j) Pau(ji)le(hg) a(hg)pós(fg)tole,(g) (;) præ(j)di(j)cá(ji)tor(h) ve(ji)ri(hg)tá(h)tis(g) (;) in(g/e) u(f)ni(gh)vér(h)so(g) mun(g)(::)`
  - new: `(c4) Tu(h) es(hf) vas(gh) (::) e(g)le(h)cti(g)ó(h)nis,(g) (;) san(g)cte(hj) Pau(j)le(ji) A(hg)pó(hg)sto(fg)le,(g) (;) præ(j)di(j)cá(ji)tor(h) ve(ji)ri(hg)tá(h)tis(g) (;) in(g) u(e)ni(f)vér(gh)so(h) mun(g)do.(g) (::)`
- **Ta3-487** (Ant. 1862 I p. 386 (pdf 391), same melody)
  - old: `(c4) Ab(d) in(d)sur(dc~)gén(f)ti(g)bus(f) in(gh) me,(h) (::) lí(ixi)be(h)ra(g) me,(g) Dómi(h/fe)ne,(d) (;) qui(g)a(e) occu(g/h)pa(g)vé(fg)runt(f/fg) á(e)ni(fe)mam(d) me(d)(::)`
  - new: `(c4) Ab(d) in(d)sur(dc~)gén(f)ti(g)bus(f) in(gh) me,(h) (::) lí(ixi)be(h)ra(g) me,(g) Dó(h)mi(fe)ne:(d) (;) qui(g)a(e) oc(g)cu(h)pa(g)vé(fg)runt(f) á(fg)ni(e)mam(fe) me(d)am.(d) (::)`
- **Ta3-935** (Ant. 1862 II (pdf 417))
  - old: `(c3) Pó(i)su(i)it(i) (::) os(g) me(i)um(j/i) Dó(hi)minus(i) (;) qua(i/i)si(i) glá(g)di(hi)um(hg) acú(e)tum,(e) (:) sub(h) um(h)bra(h) ma(h)nus(f/h) su(gf)(;) æ(ef) proté(g/f)xit(e) (::)`
  - new: `(c3) Pó(i)su(i)it(i) (::) os(g) me(i)um(j) Dó(i)mi(hi)nus(i) (;) qua(i)si(i) glá(i)di(g)um(hi) a(hg)cú(e)tum:(e) (:) sub(h) um(h)bra(h) ma(h)nus(f) su(h)æ(gf) (;) pro(ef)té(g)xit(f) me.(e) (::)`
- **Ta4-919** (Ant. 1933 p. 940 (pdf 947), same melody)
  - old: `(f3) Op(f)prés(e)sit(f) me(h) (::) do(f)lor(fhffe) (;) lor(f) et(g) fá(e)ci(f)es(h) me(h)a(h) intú(g)mu(h)it(i) a(j) fle(ih)tu,(h) (;) et(f/h) pál(g)pe(hi)bræ(i) me(f)æ(fe) ca(f)liga(h)vé(f/f)(::)`
  - new: `(f3) Op(f)prés(e)sit(f) me(h) (::) do(f)lor,(fhffe) (;) et(f) fá(g)ci(e)es(f) me(h)a(h) in(h)tú(g)mu(h)it(i) a(j) fle(ih)tu,(h) (;) et(f) pál(h)pe(g)bræ(hi) me(i)æ(f) ca(fe)li(f)ga(h)vé(f)runt.(f) (::)`
- **Ta3-947** (Ant. 1862 II (pdf 415), same melody)
  - old: `(c3) Ec(igij)ce(i) (::) de(ij)di(i) ver(h)ba(h/hih) mea(h/gh) (;) mea(f) in(ghi) o(hg)re(e) tu(e)(:) o:(h) ecce(h) con(h)sti(h)tu(f)i(h) te(g) (;) super(f/e) gentes(f/h) et(gf) regna.(e/e) (::)`
  - new: `(c3) Ec(igij)ce(i) (::) de(ij)di(i) ver(h)ba(h) me(hih)a(h/gh) (;) in(f) o(ghi)re(hg) tu(e)o:(e) (:) ec(h)ce(h) con(h)sti(h)tu(f)i(h) te(g) (;) su(f)per(e) gen(f)tes(h) et(gf) re(e)gna.(e) (::)`
- **Ta3-226** (Ant. 1933 suppl. p. 6** (pdf 1215))
  - old: `(c3) Stans(igij) Ie(i)sus(ijji) (::) cla(g)má(hi)bat(h/f) dicens:(f) (;) Si(e) quis(g/ef) sitit,(f) (;) vé(g)ni(hi)at(i) ad(hhf~) me(ghi) et(g/e) bi(e)(::)`
  - new: `(c3) Stans(igij) Ie(i)sus(ijji) (::) cla(g)má(hi)bat(h) di(f)cens:(f) (;) Si(e) quis(g) si(ef)tit,(f) (;) vé(g)ni(hi)at(i) ad(hhf~) me(ghi) et(g) bi(e)bat.(e) (::)`
- **Ta4-803** (Ant. 1862 II (pdf 497))
  - old: `(c3) Be(e)á(eh)tus(f) (::) Lau(e)rénti(f/ed)us(f/e) di(e)(:) xit:(e) Me(ghi)a(i) nox(h) ob(ij)scúrum(i) non(h) ha(h/fge)bet,(e) (;) sed(e) ó(g/ef)mni(f)a(gh) in(ih) lu(f)ce(f) cla(e)ré(e)(::)`
  - new: `(c3) Be(e)á(eh)tus(f) (::) Lau(e)rén(f)ti(ed)us(f) di(e)xit:(e) (:) Me(e/ghi)a(i) nox(h) ob(ij)scú(i)rum(h) non(h) ha(fge)bet,(e) (;) sed(e) ó(g)mni(ef)a(f) in(gh) lu(ih)ce(f) cla(f)ré(e)scunt.(e) (::)`
- **Ta4-942** (Ant. 1862 II (pdf 579))
  - old: `(c3) Con(e)cús(eh)sum(f) est(ed) (::) ma(ef)re(e) (;) et(g/h) con(i)trému(h)it(fh/h) ter(g)(:) ra,(i) ubi(h) ar(h)chán(ij)ge(i)lus(hghih) Mícha(f/e)ël(f) (;) de(f/f)scen(f)dé(h)bat(gf) de(e) cæ(e)(::)`
  - new: `(c3) Con(e)cús(eh)sum(f) est(ed) (::) ma(ef)re,(e) (;) et(g) con(h)tré(i)mu(h)it(fh) ter(h)ra,(g) (:) u(i)bi(h) Ar(h)chán(ij)ge(i)lus(hghih) Mí(f)cha(e)ël(f) (;) de(f)scen(f)dé(f)bat(h) de(gf) cæ(e)lo.(e) (::)`
- **Ta3-526** (Ant. 1862 I p. 293 (pdf 298) and Ant. 1933 p. 416 (pdf 422). Neither prints an Alleluia: its notes are kept, now under the label "T. P." with a double bar before it, so that the page does not show it at Quinquagesima)
  - old: `(f3) O(h) Dó(h)mine(hGF/f) (::) sal(fh)vum(f) me(e) fac:(fh) (:) fac:(hf) O(h) Dó(j)mi(iji)(;) ne,(g) bene(h) pro(i)spe(ef)rá(f)re,(f) al(e)le(ef)lu(f)ia.(f) (::)`
  - new: `(f3) O(h) Dó(h)mi(hGF)ne(f) (::) sal(fh)vum(f) me(e) fac:(fh) (:) o(hf) Dó(h)mi(j)ne,(iji) (;) be(g)ne(h) pro(i)spe(ef)rá(f)re.(f) <i>T. P.</i>(::) Al(e)le(ef)lú(f)ia.(f) (::)`
- **Ta3-235** (Ant. 1933 suppl. p. 11** (pdf 1220))
  - old: `(c4) U(d)nus(ef) mí(g)li(g)tum(g) (::) lánce(gh/g)a(g/g) latus(g) Ie(e/gh)su(fe) a(d)pé(cd)ruit,(d) (;) et(f) con(f)tí(fg)nu(f)o(c) e(d/ffg)xí(ff)vit(ef) sanguis(g/fe) et(d) aqua.(d) (::) aqua.(h) (::)`
  - new: `(c4) U(d)nus(ef) mí(g)li(g)tum(g) (::) lán(gh)ce(g)a(g) la(g)tus(g) e(e)jus(gh) a(fe)pé(d)ru(cd)it,(d) (;) et(f) con(f)tí(fg)nu(f)o(c) ex(d)í(ffg)vit(ff) san(ef)guis(g) et(fe) a(d)qua.(d) (::) (h) (::)`
- **Ta4-109** (Ant. 1862 II p. 439 (pdf 440))
  - old: `(c4) Sci(h)o(hg) (::) cu(h)i(hf) cré(ghf)di(e)di,(d) (:) et(ef) cer(g)tus(fe) sum,(d) (;) qui(f/g)a(h) potens(g) est(f) (;) de(f)pó(fg)si(f)tum(f) me(fg)um(f) (;) ser(f)vá(fe)re(c) (;) in(ef) il(g)lum(f/fe) diem,(dc) (;) iustus(d/efe) (d/d) (::) (f/gh/h/h) (::) (h/h/h/g/f/g/g/h) (::)`
  - new: `(c4) Sci(h)o(hg) (::) cu(h)i(hf) cré(ghf)di(e)di,(d) (:) et(ef) cer(g)tus(fe) sum,(d) (;) qui(f)a(g) po(h)tens(g) est(f) (;) de(f)pó(fg)si(f)tum(f) me(fg)um(f) (;) ser(f)vá(fe)re(c) (;) in(ef) il(g)lum(f) di(fe)em,(dc) (;) iu(d)stus(efe) iu(d)dex.(d) (::) (f/gh/h/h) (::) (h/h/h/g/f/g/g/h) (::)`

Printed page numbers are given where I know them; "pdf" is the page of the PDF on file.
The 22 GregoBase slips are also in tools/chant/score_text.json, so a rebuild from GregoBase gives the same (checked: every one).

## 2.2 NOT corrected: no printed page with notes on file (put back to v617 after a first edit)
- **Ta1-305** "In advéntu summi Regis": the score has "tradábit", the Office (Brev. 1924, pdf 85, machine text) "tardábit". Proposed: `tra(de)dá(e)bit` -> `tar(de)dá(e)bit`.
- **Ta3-697** "Longe fecísti": syllables shifted ("tráditussum"). Its source is the Officium Hebdomadae Sanctae 1965 p. 137, not on file; Ant. 1862 I p. 386 prints the incipit only.
  Proposed (one note group to one syllable, notes unchanged): `(c4) Lon(g)ge(h) fe(h)cí(g)sti(g) (::) no(j)tos(h) me(j)os(i) a(h) me:(h) (;) trá(jk)di(ij)tus(hg) sum,(h) et(g) non(e) e(f)gre(gh)di(h)é(g)bar.(g) (::)`

## 2.3 Another wording than the Office: the score follows its own book, not forced (book / Office)
- 5316, 7191 (1933): intélligam, intélligat / intéllegam, intéllegat (spelling)
- 5053 (1933 p. 176): benedícat nos / nobis
- 5383 (1933 pdf 855): resolutiónis meæ / meæ resolutiónis
- 5243 (1933 pdf 860): ex magna tribulatióne / de tribulatióne magna
- 16729 (Matutinum p. 31): ad regna cæléstia / ad cæléstia regna (only its stray space was corrected)
- 10011 (1933 p. 8*): "(Solemnitátem)" is the place for the feast's name / Visitatiónem
- 5106 (1933 p. 45*): "N." is the place for the Saint's name / Irenæus, Callístus
- Ta1-482 (1862 I p. 64): benedícite Dómino / Dómino Deo
- 11333 (1862 I pdf 422): suscípiat / recípiat
- 18500 (1862 I pdf 186): in terris / in terras
- 18545 (1862 II pdf 183): nec consúmens / non consúmens
- 17077 (1862): Quis ascéndet in montem Dómini ... sancto ejus / Quis ascéndet, aut quis stabit in loco sancto Dei
- 6546 (1933): cum paréntibus ... Et Mater ejus / cum eis ... Et erat súbditus illis (another responsory)
- Ta2a-735: "et quasi ... , agónem"; Ant. 1862 I p. 561 prints the Office's words, "quasi ... : et agónem", with one note otherwise placed (its joined syllables were corrected)
- Ta1-163: no "in Ægypto", and a longer ending; not compared with a printed page
- 6717: "qui ínvocant eum" / "invocántibus eum"; the source of this score is not recorded, no page seen
- 18493 (1862 II p. 239): same words; only a hyphen in the file, which the site does not draw. Nothing to correct.
The site has a way to say this under a chant (variants.json: "The chant has the words of the Antiphonary: x for y"). I did not add it to these; say if you want it.

## 2.4 Ties (data/chant/office.json)
- **Wrong tie corrected**: "Benedícam te in vita mea, Dómine ... allelúia" (Sunday Lauds, 42 places) had 6838, another antiphon in mode IV (1933 suppl.); now **5011**, mode VII a, the antiphon of that place (1933 pp. 19-20, pdf 23-24, seen). The melody shown there changes.
- The 11 lost ties:
  1. Puer Jesus proficiébat (1909): Ta1-152, with a note (1862 I p. 248 prints "ætáte et sapiéntia").
  2. Ecce nunc dies salútis (1954; Brev. 1924 p. 462 seen): 6148, with a note (1933, pdf 420, begins "Ecce nunc tempus acceptábile").
  3. Cum accepísset Jesus acétum (1909): NOT tied. It has its own melody, 1862 I p. 669 (pdf 674, seen), not on the site; 5294 is another antiphon.
  4. Verbo Dómini cæli "firmát" sunt (1909): the Breviary's own ERRATA (1909 II, pdf 1367, seen) corrects p. 170 to "firmáti". The Office text must be corrected; the tie then works again.
  5, 7. Cum jucunditáte Desponsatiónem (1909): 10011, with a note, as Nativitátem and Præsentatiónem already had.
  6. Natívitas est hódie: Ta4-886, whose syllables were shifted too: corrected from 1933 p. 7* (pdf 1070, seen).
  8. Speciósa facta est (1909, Rosary, 2 Oct): the page has "virginitáti sancta"; the book prints "virginitátis" (1909 II p. 827, pdf 909, seen). The Office text must be corrected; the tie then works again.
  9. Angelus Gábriel nuntiávit (Rosary Matins): NOT tied. Its own melody, 1862 II p. 587 (pdf 589, seen), is not on the site; 9983 differs from it.
  10, 11. Christum in Pio, Fidem zelans (5 May): NOT tied. The page now ends with "allelúia"; the book prints its notes (1862 II p. 374, pdf 375, seen), the scores J2-375-0 and J2-375-5 lack them. They would have to be added.

## 2.5 Would need a note removed: for the coordinator
- **Ta3-235**: a lone last note `(h) (::)` is drawn after "aqua." It is the first note of the E u o u a e (raw decode: `aqua.(h) E(h) u(g) o(f) u(gh) ae.(g)`). Proposed: end the score at `a(d)qua.(d) (::)`.
- **Ta4-109**: after "judex." stand two groups without words, `(f/gh/h/h) (::) (h/h/h/g/f/g/g/h) (::)`: by their shape the intonation of the Magnificat and the E u o u a e. Proposed: end the score at `iu(d)dex.(d) (::)`.

## 2.6 Found beside the task, not touched
- 22 more Thompson scores (451 places) have syllables joined over several notes, as "Deus,(d/f)": list, and for 14 of them a proposed text, in j2/shift22.json (computed; no page seen).
- Same kind of slip in the report's other lists: 5088 "calcábi" (page: calcávi), Ta4-912 "te, te", Ta4-998 "eius: eius:", Ta1-280, Ta2b-70.
- tools/chant/match_offices.py without `--ties` stops with an error (IndexError, line 212: ties with 3 fields), and before that takes 55 J1/J2 responsories as "not a responsory, untied". DO NOT run it with --write until that is settled. With a stopgap in memory it finds some 65 ties for texts that have no chant now.
- The other ERRATA of the 1909 Breviary (II, pdf 1367) should be compared with the 1909 Office.

## 2.7 Checks
- Notes: 39 of 39 edited scores have the notes of v617, by script.
- Rendered with the site's own js/chant.js: all 39 and 5011, no error. Letters against the page: 33 the same (32 edited and 5011); the responsories and 4573 begin the same (they go on with verse or repetition); 16729 and Ta2a-735 differ by the words in 2.3.
- On the Office page itself, read back with chant on: 5011, 6148, Ta1-152, 10011, Ta4-886, Ta3-526 (no Alleluia), Ta3-235, Ta4-109, Ta3-278, 5633. The others only as single scores.
- tie.py (copy): exact ties 3655 -> 3693. No changed file is among those the Mass page loads (mass_deps.txt), so the Mass sweep was not run.
- Two stray files that a check wrote into my worktree (P.pkl, tie.json) were removed.
