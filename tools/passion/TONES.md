# Dominican Passion tones: Processionarium O.P. 1913, pp. 435-440 (pdf 451-456), "VII. Modus cantandi Passiones"

Read note by note from 400 dpi renders (`pdftoppm -r 400 -f 451 -l 456`), with the note reader
tools/handoff/scratch/omr/notes.py (gabc staff letters: d = bottom line, f, h, j = top line), then each staff
checked by eye at 2-4x zoom. Text-to-note assignment was measured: the x-extent of each printed syllable
(script below) compared with the x of the notes. In this book a syllable's text starts 0-90 px (at 400 dpi)
left of its first note.

Notation used below: gabc staff letters; UPPER case = rhombus (punctum inclinatum) in a descending group;
`,` = the short vertical stroke the book prints inside long melismas (render as divisio minima);
`|` = bar; `||` = double bar. Pitches in brackets are for the clef shown.

STATUS: pp. 435-440 read and checked by eye (p. 440 finished 2 Dec 2026).

## Clefs
- Chronista, Christus (pp. 435-438 first half): **c3** (C on the 3rd line = h). Pitches: d=F e=G f=A g=B h=c i=d j=e k=f.
- Christus "Vel: Eli..." (p. 438 from "Vel"), "Consummatum est", "Pater, in manus" (p. 439 top): **c2** (C on line f).
  Pitches: c=G d=A e=B f=c g=d h=e i=f j=g k=a. The flat is printed on e (= B flat).
- Turba (p. 439): **c2**. Tenor i = f, the octave above the Chronista's final F (rule text "incipit in octava
  ultimae notae vocis textus").
- Flats: Christus has the flat at the clef (p. 437 "Tradétur", "Opus"; flat before each incipit): treat every B
  in the Christus voice as B flat (c3: g; c2: e). Chronista: the flat is printed on g in the final cadence
  "Secúndum Matthǽum" and before "discípulis" (before Christ); NOT printed in the mediation ("Jesu" g) nor in the
  second final example "Discípulis suis". Fr Smith's English model puts B flat in every Chronista final cadence.

## 1. Vox textus C. (Chronista), c3, tenor h (= c)
Rule (p. 435): "Fit mediatio in mediis sententiis (nisi in brevioribus) elevando accentum ultimum et reliquas
syllabas, si adsint, flexis prius duabus syllabis ante ipsum, ut in Lectionibus".
- p.435-436 `Pas(h) si(h) o(h) Dó(h) mi(h) ni(h) nos(h) tri(h) Je(g) su(f) Chrí(h) sti(h). ||`
- `In(h) il(g) lo(f) tém(h) po(h) re(h). ||`
  => MEDIATION: the 2 syllables before the last accent: g, f; accent and following: h.

Rule (p. 436) "Finales Versuum fiunt, quando non sequitur vox turbae aut Christi, flectendo duabus syllabis ante accentum ultimum":
- `Se(h) cún(h) dum(e) [flat on g] Mat(f) thǽ(gf) um(ed). ||`  (gf and ed are clivis)
- `Dis(h) cí(h) pu(e) lis(f) sú(gf) is(ed). ||` (no flat printed here)
  => FINAL: 2 syllables before the last accent: e, f; accent: gf (B flat-A); last syllable: ed.
  ANSWERED (Joseph, 27 Nov, Q1): a dactyl (e.g. "Dóminum"), not printed, is sung Dó(g) mi(f) num(ed)
  (like the turba, where the post-tonic note moves to the middle syllable, and like Fr Smith's "ó-ver to them"
  g f e d). Ask Joseph before generating.

Rule (p. 436) "Quando sequitur vox Christi, fit terminatio incipiendo ad penultimum accentum":
- `Di(h) xit(h) Je(h) sus(h) [flat on g] dis(h) cí(gi) pu(h) lis(h) sú(gFE gFE) is(ef). ||`
  (cí = pes g-i; sú = two climaci g-F-E; is = pes e-f; text measured: both climaci are on "su")
  => BEFORE CHRIST: penultimate accent: pes gi; then h up to the last accent; last accent: gFE gFE; last syllable: ef.
- p. 438 short form `Hoc(hg iHGFE , gFE) est(ef). ||` ("C Hoc est: ✠ Deus meus"; flat at the clef).

Rule (p. 436) "Quando sequitur vox turbae, terminatio fit elevando syllabam quae praecedit ultimum accentum et reliquas post accentum, flectendo ad quintam":
- `Di(h) cé(h) bant(i) áu(h) tem(d). || Di(i) cén(h) tes(d). ||`
  => BEFORE TURBA: syllable before the last accent: i; accent: h; all after: d (F).

Rule (p. 436) "Quando sequuntur verba turbae clamantis: Crucifige, Crucifigatur, Tolle, sic dicitur":
- `At(h) il(h) li(h) ma(h) gis(h) cla(h) má(h) bant(i) di(j) cén(i) tes(h). ||`
  => before a clamor of the crowd: 2nd syllable before the last accent: i; syllable before: j; accent: i; after: h.

Rule (p. 436-437) "Quando exprimitur clamor vel mors Christi, vel finitur Passio, sic terminatur":
- `Vo(h) ce(h) má(hi jk , kJIH) gna(gh) dí(ih) cens(h). |`
- `Trá(hi jk , kJIH) di(g) dit(h) spí(i) ri(h) tum(h). |`
- p.437 `Cón(hi jk , kJIH) tra(g) se(h) púl(ih) crum(h). ||`
  (hi jk = two pes; then the stroke; then virga k + 3 rhombs j i h)
  => CLAMOR/DEATH/END: the penultimate accent: hi jk , kJIH; the syllables up to the last accent: g, h
  (one syllable: pes gh); last accent: i, then h (one post-tonic: accent = clivis ih); all after: h.

## 2. Vox Christi ✠ (p. 437), c3, tenor e (= G), every B flat
"sic incipit":
- `Sci(de fh giHGFE) tis(e) , qui(e) a(e) post(e) bí(e) du(e) um(e). ||`
  (S = drop cap; de, fh = pes; gi = pes followed by 4 rhombs h g f e; the stroke is after "Scitis")
  => INCIPIT (first sentence): first syllable de fh giHGFE, then tenor e.
"Sic mediatur, flectendo duabus syllabis ante accentum ultimum":
- `Pas(d) cha(e) [flat] fí(fg) et(f), | et(e) Fí(e) li(e) us(e) hó(e) mi(e) nis(e). ||`
  => MEDIATION: 2 syllables before the last accent: d, e; accent: pes fg; after: f. Bar after.
"Sic finitur, incipiendo duabus syllabis regulariter ante ultimum accentum":
- `[flat at clef] Tra(e) dé(e) tur(e) ut(e) cru(e) ci(f) fi(g) gá(fEDC e) tur(d). ||`
  (climacus f-e-d-c = virga + 3 rhombs, c below the staff; then punctum e; measured: the e is on "gá")
  => FINAL: 2 syllables before the last accent: f, g; accent: fEDC e; all after: d.
"Posteriores sententiae, quando plures immediate sibi succedunt, sic incipere possunt" (three options):
- `O(gFE) pus(e) e(d) nim(e) bó(fg) num(f). |`  (incipit + a mediation)
- `Jam(hg iHGFE) sem(e) per(e). |`
- `Mit(hFD gFE) tens(e). ||`  (measured: both climaci on "Mit")
"Interrogationes incipiunt ut aliae sententiae, et finiuntur flectendo syllabam ante accentum ultimum":
- `Quid(de fh giHGFE) mo(e) lés(e) ti(e) es(e) tis(e) hu(e) ic(e) mu(b) lí(d) e(d) ri(ef)? || Si(de fh giHGFE)` [p.438] `mon(b), dór(d) mis(ef)? ||`
- `Quem(de fh giHGFE b) quǽ(d) ri(d) tis(ef)? ||`  (b = ledger line below the staff = D; on Quem as a 5th rhomb)
  => INTERROGATION: syllable before the last accent: b; accent: d; after: d; last syllable: pes ef.
"Sententiae variae" (p. 438), c3:
- `E(de) go(fg fEDC e) sum(d). ||`
- `Tu(de fg) di(g) xí(fEDC e) sti(d). ||`
- `Sí(de fg fEDC e) ti(d) o(d). ||`   (measured: ti centred on d)
- `E(i jk , kJIHGF h) li(i), | E(i jk , kJIHGF h) li(i) | lam(e) ma(f) sa(g) bac(h) tá(gf) ni(hi)? ||`
- Chronista `Hoc(hg iHGFE , gFE) est(ef): ||` ✠ `De(i) us(i) mé(i jk , kJIHGF h) us(i), | De(i) us(i) mé(i jk , [flat] kJIHGF h) us(i) | ut(e) quid(f) de(g) re(h) li(g) quí(f) sti(e) me(hi)? ||`
- "Vel:" (new clef **c2**, flat on e): `E(g gFD fg) li(g), | E(jki iHGFE f) li(g) | lam(c) ma(d) sa(e) bac(f) tá(ed) ni(fg)? || De(g) us(g gFD) me(fg) us(g) | De(g) us(g) me(jki iHGFE) us(g), | ut(c) quid(d) de(e) re(f) li(e) quí(d) sti(c) me(fg)? ||`
  (the c2 "Vel" form of "lamma sabactani" and "ut quid dereliquisti me" gives the same pitches as the c3 form)
- c2: `Con(g gFD) sum(fg) má(g , jki iHGF) tum(hi) est(g). ||`
- p. 439, c2: `Pa(g gFD fg) ter(g), | in(g) ma(h) nus(i) tu(j) as(j) | com(j) mén(k) do(j) spí(g) ri(g) tum(f) mé(hi) um(g). ||`

## 3. Vox turbae S. (p. 439), c2, tenor i (= f)
Rule: "incipit in octava ultimae notae vocis textus; mediatur ut ipsa vox textus; finitur autem sententia elevando ad penultimum accentum, et iterum ad ultimum":
- `Non(i) in(i) di(h) e(g) fés(i) to(i), | ne(i) for(i) te(i) tu(i) múl(i) tus(i) fí(j) e(h) ret(h) in(h) pó(i) pu(h) lo(gf). ||`
  => MEDIATION: 2 syllables before the last accent: h, g; accent and after: i.
  => FINAL: penultimate accent: j; syllables between: h; last accent: i; post-tonic: h; last syllable: clivis gf.
"Interrogationes fiunt flectendo duas syllabas ante ultimum accentum; et si in medio sententiae fuerit virgula, ad ipsam fit flexio":
- `Ut(i) quid(i) per(i) dí(i) ti(h) o(f) haec(gji)? ||`  (pes g-j + i)
- `Quid(i) vul(i) tis(i) mi(i) hi(i) dá(i) re(g), | et(i) e(i) go(i) vo(i) bis(i) e(h) um(f) trá(g) dam(ji)? ||`
- `Num(i) quid(i) e(i) go(h) sum(f), Dó(g) mi(g) ne(ji)? || Quid(h) ad(f) nos(gji)? ||`
  => INTERROGATION: 2 syllables before the last accent: h, f; accent: g; middle post-tonic: g; last: clivis ji;
     accent on the last syllable: gji. FLEXIO at a comma: post-tonic syllables to g ("dá(i) re(g)").
"Sententiae variae":
- `Tu(j) ví(hi) de(h) ris(gf). || Non(jh ih) sum(gf). || Ba(j) ráb(hih) bam(gf). ||`
  => the final formula compresses: no syllable between P and L: L = pes hi; one post-tonic only: L = hih;
     monosyllable at the end: the previous syllable carries j h i h.
- `Tol(i) le(i), tol(i) le(i), |` then p. 440 `cru(i) ci(i) fí([flat on l] l) ge(kJIH) e(j) um(i). ||` (see p. 440 below).

## p. 440 (pdf 456), read 2 Dec 2026 at 400 dpi, each staff checked by eye at 3-4x
### Turba clamor, end (continues "Tol(i) le(i), tol(i) le(i), |" of p. 439)
- Clef **c2** (confirmed: the two blocks of the C clef straddle the 2nd line, staff lines at y 126/170/214/258 of
  the crop, clef blocks read g and e = centred on f). Tenor i (= f), as p. 439.
- `cru(i) ci(i) fí([flat on l] l) ge(kJIH) e(j) um(i). || Cru(i) ci([flat on l] l) fi(kJIH) gá(j) tur(i). ||`
  - the flat and the punctum after it stand on the ledger line above the staff (l = B: B flat); ge / fi = virga k
    + 3 rhombs j i h; e / gá = virga j; um / tur = punctum i. Double bars after "eum." and "Crucifigátur.".
  - 6 note groups for 6 syllables (cru ci fi ge e um) and 5 for 5 (Cru ci fi gá tur): one group per syllable in
    order. The printed text is squeezed to the left of the notes ("e- um" stands under the virga+rhombs), so the
    order, not the x position, ties text to notes here; the parallel of the two settings confirms it
    (... l | kJIH | j | i on the last four syllables of each).
  - The book prints "cru-ci-fi-ge" without an accent mark; the Missal has "crucifíge".

### "4° Finitur Passio cum tono Lamentationis, hoc modo:" (Lamentation tone), clef **c4** (C on the top line:
h = A, i = B, g = G, f = F, e = E); `;` = half bar (middle two lines), `:` = full single bar, `::` = double bar,
read as printed:
- staff 1: `Al(f) te(g) ra(h) au(h) tem(h) di(h) e(h) quae(h) est(h) post(h) Pa(h) ra([flat on i] i) sce(g) vén(h), (;)`
  (drop cap A; 14 puncta for 14 syllables; the book accents "Parascevén", the Missal "Parascéven")
- staff 2: `con(f) ve(g) né(h) runt(h) Prín(h) ci(h) pes(h) sa(h) cer(h) dó(h) tum(h) (;) et(h) Pha(h) ri(h) sæ(h) i(h)`
  (re-intonation f g after the half bar; no inflexion at "sacerdótum")
- staff 3: `ad(h) Pi(h) lá([flat on i] hi) tum(g) di(fe) cén(g) tes(f) :... (:)`
  (lá = pes h-i with the flat printed before it; di = clivis f-e, stem on the left; "dicéntes:..." then a full bar:
  the book omits the rest of the text here)
- staff 3-4: `Il(f) li(g) au(h) tem(h) a(h) be(h) ún(h) tes(h) mu(h) | ni([flat on i] h) é(i) runt(h) se(h) púl(g) crum(h), (:)`
  (the flat stands right after the clef at the head of staff 4, before the punctum h of "ni"; é = i = B flat)
- staff 4-5: `sig(f) nán(g) tes(h) lá(h) pi(h) dem(hi) cum(g) cus(fe) tó(g) di(g) | bus(ghFED fg gf). (::)`
  (dem = pes h-i, NO flat printed before it on this staff after the full bar, see the question below; cus = clivis
  f-e; bus = pes g-h + 3 rhombs f e d, pes f-g, clivis g-f (virga g with stem, punctum f); double bar.)
- Cadence shapes visible in the two printed endings (read, not generalised): "Pi-lá-tum, di-cén-tes" and
  "dem cum cus-tó-di-bus" both put the pes h-i 3 syllables before the last accent, then g, clivis fe, g (accent),
  and the end (f, or for the last word of the Passion g + the melisma gh FED fg gf).
- The Missal 1939 text (tools/hw39/passio_parts.txt, last paragraph) has the full Mt 27:62-66, including the
  middle the book replaces with "...": "Dómine, recordáti sumus ... sicut scitis." The book gives no notes for it.

### Questions raised by p. 440 (for Joseph)
- Q6 "lápidem": the flat on staff 4 stands right after the clef ("ni-érunt"); "dem" (pes h-i) after the next full bar
  has no flat. B flat (as the parallel "Pilátum", staff 3, printed flat) or B natural (as printed)?
- Q7 Mt 27:63-65 (Dómine, recordáti sumus ... sicut scitis): the book prints "dicéntes:..." and resumes at
  "Illi autem". Sing the middle in the Lamentation tone (how? the book gives no mediation or flex rule for it), read
  it, or leave it out?

## The crowd's "Crucifige" cries: Fr Innocent Smith OP, The Passion ... according to Mark (v2, English; uploaded by
Joseph 2 Dec 2026, "Look here for the crucify him"), p. 17 of the pdf, read at 400 dpi. Nothing of his English or
melody is copied; only the formula he applies is taken.
- Smith sets S: "Crucify him" (Mk 15:13 and 15:14, both alike) in c2 with a flat at the B above the staff:
  `Cru(i l l kJI) ci(h) fy(j) him(i)` (pes i-B flat, B flat, virga a + rhombs g f, then e, virga g, f).
- That is the pitch sequence of the Processionarium's own clamor of p. 440 (c2, tenor i = F, flat on l = B):
  `... (i) fí([flat] l) ge(kJIH) e(j) um(i).` / `... ci([flat] l) fi(kJIH) gá(j) tur(i).` = rise to B flat, the descent
  a g f e, then g, then F. Smith moves the descent onto the English accent ("CRU-") and repeats the B flat; for the
  Latin, nothing needs to move: the book's own settings put B flat, the descent, g and F on the last four syllables
  (fí-ge e-um; ci-fi-gá-tur). So no new melody: the Latin takes the printed p. 440 settings.
- Applied in tones.js:
  - "Crucifíge eum." (Mk 15:13, 15:14) = the printed part after the bar of "Tolle, tolle, crucifige eum" (p. 440):
    `Cru(i) ci(i) fí(lxl) ge(kJIH) e(j) um(i)`; Smith's Mark confirms that this cry stands alone with that formula.
  - "Crucifíge, crucifíge eum." (Lk 23:21, Jn 19:6) = the printed "Tolle, tolle, crucifige eum" (pp. 439-440) with
    "Crucifíge," where the book has "Tolle, tolle,": the first cry on the tenor i, the bar, then the p. 440 notes:
    `Cru(i) ci(i) fí(i) ge(i), (:) cru(i) ci(i) fí(lxl) ge(kJIH) e(j) um(i).` (to be confirmed by Joseph: the book prints
    the bar after "tolle,", and the first "Crucifige" is here treated as the book treats "Tolle, tolle,").
- Still with no printed or Smith model (refused by the engine): "Tolle hunc, et dimítte nobis Barábbam." (Lk 23:18),
  "Non hunc, sed Barábbam." (Jn 18:40). Smith's Mark has neither.

## Joseph's answers of 2 Dec 2026 (RULINGS.md "2 Dec Passion") and what was read in Fr Smith's Mark for them
Fr Innocent Smith OP, The Passion ... according to Mark (v2, uploaded), read at 300 dpi. Only the way he places the
printed formulas on the text is taken; no note of his that is not in the Processionarium is used.
- Q9 final monosyllable. Smith: after a stressed word the monosyllable is the last, unaccented syllable: p. 15
  "deny him three times" (three gf, times ed), "You say so" (say fEDC e, so d), "Pilate questioned him" (him d), p. 8
  "for one hour?" (one d, hour ef), p. 13 "What do you think?" (you g, think ji); after an unstressed word it is the
  accent and the cadence's last notes are sung on it: p. 15 "and wept" (wept gFED), p. 8 "he said:" (said gFE gFE ef),
  p. 13 "garments and said: S" (said hd), p. 21 "his last" (last ih). The book agrees: "Hoc est", "Non sum", "Ego sum"
  (the monosyllable is the last syllable), "Quid ad nos?" (after a preposition the monosyllable is the accent, gji).
  Applied (tones.js lastAcc): a final monosyllable after a polysyllable, or after a monosyllable that is not a
  preposition or conjunction, is the last syllable; after a preposition or conjunction it is the accent, compressed:
  Chronista final gFED, before Christ gFE gFE ef, before the turba hd, before a clamor ih, end ih; Christus mediation
  fgf, final fEDC ed (Smith p. 8 "keep watch"), question def; turba final (h)igf, flexio ig. Turba questions keep the
  book's own rule (p. 439: "perdítio haec?" haec gji) except after a stressed monosyllable (Smith "you think?").
- Q10 dactyls (Dóminus): the extra syllables on the lower note. Before Christ: Smith p. 8 "said to them:" =
  said(gFE gFE) to(e) them(ef); before a clamor: accent i, the rest h; Christus mediation: accent fg, the rest f;
  (Chronista final: Q1, Dó g mi f num ed; Christus final: all d, as "Sítio"; turba final: h, as "pópulo").
- Q11 no earlier accent. Smith p. 8 "Then he said to them": the pes gi on "he", the syllable before the accent (as the
  book's "Tu víderis", "Barábbam"); a secondary accent of the last word counts (Latin "ex-spi-rá-vit", like Smith p. 21
  "breathed his last": breathed hi jk kJIH, his gh, last ih; "in-ter-pre-tá-tum"); Smith p. 15 "You say so" = Christus
  final with one syllable before the accent: You(de) say(fEDC e) so(d) -> "Tu(de) dí(fEDC e) cis(d)".
- Q12 Eloi (Mk 15:34): both printed forms (first c3, "Vel" c2), "lo" and "i" on the reciting note; T.forms() returns both.
  Smith p. 20 sings "E-loi" (two syllables) on the c3 Eli figure.
- Q6 "lápidem" natural (as printed); Q7 Mt 27:63-65 in the normal Passion tones; Q8 the end cadence takes the B flat
  (written before its first g: gna(gxgh), di(gxg)); Q13 "Crucifíge, crucifíge eum" as proposed; the other Barabbas
  cries are refused by the engine.

## The last refused phrases, after Fr Smith's English Passion gabc (Joseph, 2 Dec: "where there is no model use the
## English passion chant in the GitHub ... and apply them"); github.com/innocentop/GradualeOP, graduale-tex/graduale-chants/
Smith writes Christus and Chronista in c3 as the book; his crowd ("Cr:", "S:") in c3 an octave pitch-equal to the book's c2
turba (his k = F = the book's c2 i). Only the place of the book's formulas is taken from him, never his own notes.
- "Súfficit:" (Mk 14:41) and "Satis est." (Lk 22:38): passion_according_to_mark_op.gabc l. 100 "It is enough. (:) The hour
  has come. (:)" and passion_according_to_luke_op.gabc l. 66 "It is enough!": each short member at the head of a sentence
  is sung as a sentence with the final cadence (the second with the full incipit). Latin: the book's own final with the
  accent on the first syllable, "Sí(de fg fEDC e) ti(d) o(d)" (p. 438): Súf(de fg fEDC e) fi(d) cit(d); Sá(...) tis(d) est(d).
  Engine: a Christus mediation whose incipit would fall on the cadence becomes the final ("Venit hora:" at a sentence head
  = the book's "Tu dixísti" shape; after a mediation it is a normal mediation: ve(d) nit(e) hó(fg) ra(f)).
- "quia scriptum est:" (Mk 14:27): not a sentence head (it follows the mediation of "in nocte ista:"); Smith l. 67 "for it is
  written:" = a plain mediation; Latin qui(d) a(e) scríp(fg) tum(f) est(f) (Q9, Q10).
- "Nihil." (Lk 22:35): passion_according_to_luke_op.gabc l. 49 'S: "No, nothing,"' = (c2) No(jh) noth(iHG) ing(f): the whole
  turba final on two words, as the book's "Non(jh ih) sum(gf)" (p. 439). Latin: Ní(jh ih) hil(gf).
- "Non hunc, sed Barábbam." (Jn 18:40): passion_according_to_john_op.gabc l. 138 "Not this one but Barabbas!" = (c2) i j h i
  h g f: the turba final, its raised note on the stressed demonstrative. Latin: Non(i) hunc(j) sed(h) Ba(h) ráb(ih) bam(gf).
- "Tolle hunc, et dimítte nobis Barábbam." (Lk 23:18): passion_according_to_luke_op.gabc l. 203 "Away with this man! (:)
  Release Barabbas to us." = two members with a bar, the second the turba final (j h i h g f). Latin: the first member as the
  book's "Tol(i) le(i), tol(i) le(i), |" (p. 439), then the turba final: Tol(i) le(i) hunc(i), (:) et(i) di(i) mít(i) te(i)
  no(j) bis(h) Ba(h) ráb(ih) bam(gf).
- "Quem quǽritis?" (Jn 18:4, 18:7) is the book's printed question (p. 438); the survey's refusal came from the "{✠}" written
  before the second one in tools/hw39/joannes_parts.txt (the splitter read it as Chronista).

## How the generator applies the tones (2 Dec 2026, second pass; tools/passion/gen_passion.js, tones.js)
Each rule with its evidence. "Book" = Processionarium O.P. 1913; "Smith" = Fr Innocent Smith OP, English Passions
(github.com/innocentop/GradualeOP, graduale-tex/graduale-chants/passion_according_to_*_op.gabc, and his Mark pdf v2),
used only to see where the book's formulas are placed, never for notes.

1. Paragraphs of the Missal (item 3). The Passion is set as one stream; a paragraph break that falls inside a sentence
   gets no cadence and no bar: the member is cut at the word between the two gabc files (Lk 22:10-11 "in quam intrat, |
   et dicétis": the mediation there now comes from rule 3, not from the paragraph end).
2. Turn ends (item 2), checked against p. 436 and Smith's Luke:
   - before Christ "incipiendo ad penultimum accentum" (p. 436): the pes g-i on the penultimate accent even across a
     comma ("Jo-án(gi)-nem,(h) di(gFE gFE)-cens(ef)", "re-spón(gi)-dens,(h) á(gFE gFE)-it(ef)"); Smith crosses the comma
     too ("he prayed,(gxgih) say(gvFEgvFE)ing", Lk; Mt "to them,(gxgih) say(...)ing"), once compresses ("to them,(h)
     say(gxgih/gvFEgvFE)ing", Lk). With no syllable between the two accents the h of "cí(gi) pu(h) lis(h)" stays on the
     penultimate accent: "Qui(gxgih) á(gFE gFE)-it(ef)" (Smith in every such case: "said(gih) to(gFE gFE) them(ef)"; the
     book's own two-syllable compression "Hoc(hg iHGFE , gFE) est(ef)", p. 438, also keeps it). Two syllables with the
     accent on the first ("Dixit:") take the printed "Hoc est" notes.
   - before the turba (p. 436 "Di(i)cén(h)tes(d)", "Dicé(h)bant(i) áu(h)tem(d)"): the syllable before the last accent on
     i, even across a comma ("e(h)-um,(i) di(h)-cens(d)"; Smith "questioned him,(i) say(h)ing(d)").
   - before a clamor (p. 436): only when the crowd's next words begin "Crucifige / Crucifigatur / Tolle", as the rule
     names them (the old engine also took "Barábbam.", "Non sum." and other fixed turba settings for clamors).
   - the end cadence (pp. 436-437 "Quando exprimitur clamor vel mors Christi, vel finitur Passio"): the death
     (exspirávit, emísit / trádidit spíritum), a loud cry of Christ ("voce magna", printed "Voce magna dicens" = Mt 27:46;
     Smith Lk 23:46 "cried out in a loud(hi jk kJIH gh) voice(ih)"), and the last sentence before the Lamentation-tone
     ending ("finitur Passio": the printed "Contra sepúlcrum" is Mt 27:61, the verse just before "Altera autem die"; so
     Lk 23:49 "hæc vidéntes", Mk 15:41 "Jerosólymam", Jn 19:37 "transfixérunt"). Where no polysyllabic accent lies 1-2
     syllables back (the book prints only those), a stressed monosyllable counts (p. 410 counts "cor", "non" as accented):
     "a Galilǽa, hæc(hi jk , kJIH) vi(gxgh)-dén(ih)-tes(h)".
3. Long members (item 1). Book: p. 435 "Fit mediatio in mediis sententiis (nisi in brevioribus) ... ut in Lectionibus";
   p. 409 (Lessons): "Si sententia fuerit brevis omittitur flexio, si brevior omittitur etiam mediatio. Si autem longior
   fuerit ... iterari possunt flexio et mediatio alternatim, juxta sensum verborum". The book's printed mediations of
   sentences without a colon all fall at a comma, the comma nearest the middle of the sentence:
   Christus "Scitis quia post bíduum Pascha fiet, | et Fílius hóminis tradétur ut crucifigátur" (p. 437: 11 | 15
   syllables); turba "Non in die festo, | ne forte tumúltus fíeret in pópulo" (p. 439: 6 | 11); Lamentation "Altera
   autem die, quæ est post Parascéven, | convenérunt ... dicéntes" (p. 440: 14 | 23; "die," and "sacerdótum," passed
   over) and "Illi autem abeúntes, muniérunt sepúlcrum, | signántes lápidem, cum custódibus" (p. 440: 15 | 11). The
   p. 440 remainder of 23 syllables is not divided again (only a plain bar at "sacerdótum"). Short sentences with a comma
   are not divided: "Numquid ego sum, Dómine?" (p. 439, 8 syllables). The book prints no flexio for the Chronista or
   Christus; the turba's flexio is for questions only (p. 439).
   Smith (all four Passions, 455 sentences of Chronista and Christus counted): sentences under 12 syllables almost never
   get a mediation (12 of 246), 16-19 mostly do (48 of 76), 32 and more always (all 58); he gives repeated mediations,
   never a flexio, in long sentences.
   APPLIED: a member (to the Missal's ":" or the sentence end) of 16 syllables or more takes a mediation at the comma
   nearest its middle, each side at least 6 syllables (Q4); a part of 32 or more is divided again the same way. A comma
   followed by et / aut / vel / nec / ac counts 4 syllables farther from the middle ("juxta sensum verborum": a list such
   as "sine sácculo, et pera, et calceaméntis," is divided after the list; p. 440 also passes over "sacerdótum, et").
   Turba questions: the flexio of p. 439 at the comma nearest the middle when both sides have 6 syllables or more ("Quid
   vultis mihi dare, | et ego vobis eum tradam?" yes; "Numquid ego sum, Dómine?" no). The same division is used in the
   adapted Lamentation ending. The thresholds (16 / 32 / 6) rest on Smith and Q4, not on a printed rule: APPROVED by
   Joseph (RULINGS.md, 2 Dec evening), with the "et" penalty.
4. The red asterisk (item 6). Missale O.P. 1939 prints a red "*" at Mt 27:1 "* Mane autem facto" (p. 143), Mk 15:1
   "* Et conféstim" (p. 151), Lk 23:1 "* C Et surgens omnis multitúdo" (p. 158, scan checked 2 Dec), Jn 19:1 "* Tunc
   ergo apprehéndit Pilátus" (p. 169): each at the first verse of the chapter of the trial before Pilate, always between
   two sentences. Neither the Missal (text layer searched: general rubrics, Holy Week rubrics, "Ad Passionem non
   petatur benedictio ...") nor the Processionarium pp. 435-440 explains it. In the chant it changes nothing (it never
   stands inside a sentence); it is not sung and stays in the printed text (Joseph, 2 Dec evening: shown in the text, not
   sung; build.py already prints it as {*}).
5. Flats (item 8), checked in the output: Chronista final "e gxf gf ed" (the flat before the syllable before the accent,
   as printed before "Mat-", p. 436, Q3); before Christ the flat before the syllable before the penultimate accent (as
   printed before "dis-", p. 436); end cadence flat before its first g (Q8); mediation natural (Q3); Christus every B flat
   (cb3 / cb2 clef); turba no B except the printed clamor "l" flat (p. 440); Lamentation: B flat in the half-bar and full
   cadences (p. 440 "Parascevén", "é-runt", "Pi-lá-tum"), natural in the last ("lápidem", Q6).

## The Lamentation tone, adapted (item 7; St Mark, St Luke, St John)
"4° Finitur Passio cum tono Lamentationis, hoc modo" (p. 440) prints only Matthew's ending. For the others the Missal's
large initial marks where the ending begins (Mk 15:42 "ET cum jam sero", Lk 23:50 "ET ecce vir", Jn 19:38 "POST hæc"),
and the printed shapes of p. 440 are laid on those words (tones.js lamTone; every such gabc says "ADAPTED"). Where the
two printed half-bar cadences seemed to disagree, the Lamentations of the Dominican Triduum book (Ecclesiasticum Officium
O.P. Triduo ante Pascha 1927, pp. 7-13, already on the site as gabc/op-ten-h-l01..l03, i.e. the "tonus Lamentationis"
the book names) decide which printed shape is the rule. No note comes from the Triduum that p. 440 does not print.
- Intonation f g on the first two syllables of each member that follows a cadence or begins a sentence ("Al-te-ra",
  "con-ve-né-runt", "Il-li", "sig-nán-tes"); not after a plain bar ("sacerdótum | et Pharisǽi" stays on h).
- Half bar (the member divided by rule 3 above): B flat on the penultimate accent, h on the syllables between, g on the
  last accent, h on all after: p. 440 "mu-ni-é(i)-runt(h) se(h)-púl(g)-crum(h)". The other printed half bar
  "est post Pa(h)-ra(i)-sce(g)-vén(h)" is NOT a second rule: the book accents the word on its last syllable
  ("Parascevén"), and a member ending on an accented syllable puts i, g, h on its last three syllables. Evidence: 22 of
  the 24 half-bar cadences of the Triduum Lamentations follow the sepúlcrum rule (one of them, "in cá(g)-pi(f)-te(f)",
  puts its two post-tonic syllables on f) (i on the penultimate accent:
  "plo-rá(i)-vit in noc(g)-te(h)", "con-so-lé(i)-tur e(g)-am(h)", "e(i)-jus de-strúc(g)-tæ(h)", "ser(i)-vi-tú(g)-tis(h)"),
  and the other two are the Hebrew "Je-rú(i)-sa(g)-lem(h)" of the refrain, which is sung on its last three syllables
  exactly as "Pa-ra-sce-vén" (and the Lessons tone treats Hebrew and accented final syllables by moving the cadence onto
  the last syllables, p. 410). So the book's two shapes agree once the book's own accent is read. (With the Missal's
  accent "Parascéven" the rule would give "Pa(i)-ra-scé(g)-ven(h)"; Matthew keeps the printed notes as they are.)
- Full bar (the Missal's ":" and a sentence end): the pes h-B flat, g, the clivis f-e on the three syllables before the
  last accent, g on the accent, f after: p. 440 "Pi-lá(hi)-tum(g) di(fe)-cén(g)-tes(f)" (Triduum, every full cadence:
  "est(hi) sub(g) tri(fe)-bú(g)-to(f)", "in(hi)-vé(g)-nit(fe) ré(g)-qui(f)-em(f)").
- Last sentence: the same with B natural (Q6), g on the syllables after the accent and the closing melisma on the last:
  "lá-pi-dem(hi) cum(g) cus(fe)-tó(g)-di(g)-bus(ghFED fg gf)" (Triduum, last verse: "Dó-mi-num(hi) De(g)-um(fe) tu(g)-um(gh
  FED fg gf)").
- Joseph, 2 Dec evening: a Hebrew name at a half bar (Lk "vir nómine Joseph,", "corpus Jesu:") keeps the Missal's
  accent (Jó-seph, Jé-su). The Missal's parentheses (Lk 23:51, Mk 15:42, Mk 14:40, Jn 19:5, 19:23, 19:31, 19:38) are
  sung with a pause: a divisio minima before and after (gen_passion.js writes "|" for each parenthesis; none where a
  bar already stands).
- Eli / Eloi (Q12): where the book prints a "Vel" form (p. 438), the paragraph is also written with it as
  gabc/op-passio-<code>-NN-vel.gabc (Mk 15:34 = mc-22, Mt 27:46 = mt-15); build.py adds "alt" to that G block.

## Measuring helpers (used above)
- notes: `python3 tools/handoff/scratch/omr/notes.py PAGE.png x0,y0,x1,y1` (prints staff line y's and x:letter)
- text extents: tools/passion/words.py PAGE.png x0,y0,x1,y1 GAP OFFSET (x-extent of each printed word/syllable)

After gen_passion: `python3 tools/chant/flats_cadence.py --write` (the flat holds over the words of a cadence; tools/chant/FLATS.md).
