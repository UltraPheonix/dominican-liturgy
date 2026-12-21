# xmas54: every change to the 1954 Office, with its rubric

Worktree /tmp/wt-f54 (v606 + these changes, uncommitted). Sources: Breviarium S.O.P. 1924 with its general rubrics, Antiphonarium 1933, Martyrologium 1925, Ordo 1944, Cæremoniale. Nothing here rests on the Breviary of 1909, the Completorium of 1911, the Ordos of 1913 or 1916 or tools/b09. "pdf" is the page of the scan. Every page of the Breviary, the Antiphonarium and the Martyrologium quoted here was read on its image; the Ordo 1944 and the Cæremoniale in their machine text.

## A. 21 December 2026 to 13 January 2027 (the first delivery)

### A3 (= rub54 item 25). Christmas Eve, Matins: no prostrations
- Dates: 2026-12-24 (and 2027-12-24), Matutinum.
- Before: "Prosternunt se super formas, detecto capite" and "ad Glória Patri prosternunt se".
- After: "Omnes profunde inclinant, detecto capite" and "ad Glória Patri profunde inclinant".
- Rubric, the day's own page: "AD MATUTINUM. Non fiant Prostrationes." Brev. 1924, p. 248 (pdf 326). Cæremoniale n. 1344: "Ad Matutinum nec prostrationes fiant". Lauds to None as before: "Hac die in Laudibus et deinceps usque ad Vesperas exclusive fiat Officium sicut in festo Duplici" (p. 250, pdf 328).
- Cause: tools/office/posture.py, prostrate(): the line that ordered them is now for 1909 only.

### B4. Christmas Lauds: no directions for a chapter that is not said
- Dates: 2026-12-25 (and 2027-12-25), Laudes.
- Before: under the heading of the chapter, "Capitulum legit Hebdomadarius ..." and "Stant versi ad invicem ...". After: both gone.
- Rubric, the day's own page: "Non dicatur Capitulum, neque Hymnus neque V. sed immediate post quintam Antiphonam dicatur: ad Benedictus Ant. Glória in excélsis Deo" Brev. 1924, p. 266 (pdf 344).
- Cause: tools/office/posture.py, day_().

### B1. S. John, Sext: the verse and the repeated Alleluia
- Dates: 2026-12-27 (and 2027-12-27), Sexta.
- Before: "V. Mémores erunt nóminis tui Dómine, Allelúia." with no answer.
- After: "V. Mémores erunt nóminis tui Dómine. R. Allelúia, allelúia."
- Page: "R. Constítues eos príncipes super omnem terram, * Allelúia, allelúia. Constítues eos. V. Mémores erunt nóminis tui Dómine, Allelúia. Glória. Constítues eos." p. 284 (pdf 362). The Alleluia after a verse is the repeated part, as at Terce of the same day: "R. In omnem terram exívit sonus eórum, * Allelúia, allelúia. In omnem terram. V. Et in fines orbis terræ verba eórum. Allelúia. Glória." p. 283 (pdf 361); the double Alleluia by § XIX n. 2 (below).
- Cause: tools/office/b24/finish24.py, responsory(): the comma before "Allelúia. Glória" is read as the stop it has everywhere else.

### A2. Holy Innocents, Matins, R. vij: the verse whole
- Dates: 2026-12-28 (and 2027-12-28), Matutinum.
- Before: "V. Sub throno Dei Sancti clamant: / R. Víndica Dómine sánguinem Sanctórum tuórum, * Qui effúsus est."
- After: "V. Sub throno Dei Sancti clamant: Víndica Dómine sánguinem nostrum. / R. Qui effúsus est."
- Page: "V. Sub throno Dei Sancti clamant: Víndica Dómine sánguinem nostrum. — Qui effúsus est." p. 293 (pdf 371).
- Cause: finish24.py, responsory(): words after a colon stay in the verse unless they are the very words of the responsory. All verses of the year that end in a colon were looked through: 2027-02-10, 02-21 and 03-07 are right as they are.

### 18 (rub54). 2 January 2027, Vespers: Memoria of B. Zdislava
- Date: 2027-01-02, Vesperæ (I Vespers of the Holy Name; her feast, 3 January, is impeded by it).
- Before: Ant. "Accínxit fortitúdine lumbos suos ..." (her II Vespers).
- After: Ant. "Veni elécta mea, et ponam in te thronum meum quia concupívit Rex spéciem tuam." (I Vespers). Versicle and prayer unchanged. The II Vespers of 3 January keep "Accínxit".
- Rubric: "Sanctorum Memoria fiat per Antiphonas proprias, aut ex Communi Sanctorum desumptas, quæ notantur in Vesperis, vel Laudibus." § XXXII n. 7, p. [42] (pdf 62). The antiphon: Commune unius nec Virginis nec Martyris, I Vespers, "Ad Magnificat Ant. Veni elécta mea ...", p. 120* (pdf 2020). The rule of § XXXII n. 7 for several Memoriae does not come in: the Office is the Holy Name's, not of a Common, and she is the only Saint named. Ordo 1944, 20 Oct., the eve of S. Ursula, impeded: "m. seq. et SS. Ursulae ac Soc. VV. Mm. (ant. Gaudent., V. Laetamini.)", the antiphon of the I Vespers.
- Cause: tools/office/b24/sancti24.py, auto_mem(): a feast whose day is the morrow takes its I Vespers. The rule serves every date of item 18; I built 3, 6 and 9 February to test it and got "Conféssor Dómini Andréa", "Conféssor Dómini Romuálde", "Ista est Virgo sápiens", as rub54 asks. **Only 2 January is changed in the data;** the other dates wait for the next fixer.

### B2. Vigil of the Epiphany: the Gospel of the Pretiosa
- Date: 2027-01-05, Prima.
- Before: "In princípio erat Verbum", with the note for those who have no proper Gospel at hand.
- After: "Secúndum Matthǽum. In illo témpore: Defúncto Heróde, ecce Angelus Dómini appáruit in somnis Joseph in Ægýpto, dicens. Surge, et áccipe púerum, et matrem ejus: et vade in terram Israël. Defúncti sunt enim: qui quærébant ánimam púeri. Tu autem."
- Rubric, the day's own page: "Legendum est Evangelium Vigiliæ." Brev. 1924, p. 346 (pdf 424). The rule at the Pretiosa: "in Vigilia Epiphaniæ Evangelium de Vigilia legatur", Martyrologium 1925, p. 338 (pdf 186); the text, "In Vigilia Epiphaniæ, nisi Dominica fuerit", p. 341 (pdf 187). "puérum" there is a misprint: "Púerum", the same Gospel, Brev. 1924, p. 345 (pdf 423).
- Cause: tools/office/b24/proper24.py, build_vig_epi(). (A first draft took the text from the Missal of 1933; replaced, because that book is not on the list.)

### C. Epiphany hymns: the last strophe
- Dates and Hours:
  - 2027-01-05: Completorium, Vesperæ
  - 2027-01-06: Completorium, Laudes, Nona, Prima, Sexta, Tertia, Vesperæ
  - 2027-01-07: Completorium, Laudes, Matutinum, Nona, Prima, Sexta, Tertia, Vesperæ
  - 2027-01-08: Completorium, Laudes, Matutinum, Nona, Prima, Sexta, Tertia, Vesperæ
  - 2027-01-09: Laudes, Matutinum, Nona, Prima, Sexta, Tertia
  - 2027-01-11: Completorium, Laudes, Matutinum, Nona, Prima, Sexta, Tertia, Vesperæ
  - 2027-01-12: Completorium, Laudes, Matutinum, Nona, Prima, Sexta, Tertia, Vesperæ
  - 2027-01-13: Completorium, Laudes, Matutinum, Nona, Prima, Sexta, Tertia, Vesperæ
  - 2027-08-05: Completorium, Vesperæ
  - 2027-08-06: Completorium, Laudes, Matutinum, Nona, Prima, Sexta, Tertia, Vesperæ
- Before: "Qui apparuísti hódie, Cum / Patre et Sancto Spíritu". After: "Qui apparuísti hódie, / Cum Patre et Sancto Spíritu".
- Page: "Glória tibi Dómine, / Qui apparuísti hódie, / Cum Patre et Sancto Spíritu, / In sempitérna sæcula." p. 347 (pdf 425) and p. 361 (pdf 439). That it is said at these Hours was not touched.
- Cause: tools/office/b24/hymn24.py, late(): a verse ends at the stop. Run over every hymn of the 1954 Office: only this strophe changes.

### C. "oríginem.." and the other double stops
- Dates and Hours:
  - 2026-11-02: Prima
  - 2026-11-29: Matutinum
  - 2026-12-06: Matutinum
  - 2026-12-13: Matutinum
  - 2026-12-20: Matutinum
  - 2027-01-06: Vesperæ
  - 2027-01-07: Matutinum, Vesperæ
  - 2027-01-08: Matutinum, Vesperæ
  - 2027-01-09: Matutinum
  - 2027-01-11: Matutinum, Vesperæ
  - 2027-01-12: Matutinum, Vesperæ
  - 2027-01-13: Vesperæ
  - 2027-01-17: Matutinum
  - 2027-02-28: Prima
  - 2027-03-14: Matutinum
  - 2027-03-16: Matutinum
  - 2027-08-24: Matutinum
  - 2027-11-02: Prima
  - 2027-11-28: Matutinum
  - 2027-12-05: Matutinum
  - 2027-12-12: Matutinum
  - 2027-12-19: Matutinum
- Before: two stops. After: one. The Epiphany hymn: "Mutávit unda oríginem." p. 347 (pdf 425); p. 361 (pdf 439) has a comma there, a slip of that page. 2 Nov., Prime: "Psalmos Deus in nómine tuo, etc. pag. 27. Post singulos autem Psalmos", p. 1749 (pdf 1825): the page number is left out on the site, one stop stays.
- Cause: tools/office/fix24.py, ends(); finish24.py, hour_().
- Note: fix24.py puts these stops where the page of 1924 has none or a comma, "as in the Breviary of 1909" (its older table ENDS, about 40 lines). I took away the second stop only. For "oríginem" the proof is now the book of 1924 itself. For the others the proof is still 1909: see Open.

### B3. Martyrology
The entries were run together, or began "IIn", or had lost words. Read on the pages of the Martyrologium S.O.P. 1925. Text of day N is read at Prime of the day before. Files: tools/office/mart25/mart1925.json, sub25.json.

| Entry | Page | Before | After |
|---|---|---|---|
| 01-01 | pp. 2-3 (pdf 18) | // Et álibi aliórum plurimórum sanctórum Mártyrum et Confessórum, atque sanctárum Vírginum. | (taken away: the ending printed once as a model, said already by the site) |
| 01-03 | pp. 4-5 (pdf 19) | in ejus die In Cilícia | in ejus die festo hábita. // In Cilícia |
| 01-16 | pp. 12-13 (pdf 23) | Confessóris Ordini Prædicatórum: qui plenus spíritu sancti Patris sui Domínici prædicatiónem | Confessóris Ordinis Prædicatórum; qui plenus spíritu sancti Patris sui Domínici, prædicatiónem |
| 01-16 | pp. 12-13 (pdf 23) | obsignávit. Romæ, via Salária | obsignávit. // Romæ, via Salária |
| 01-19 | pp. 16-17 (pdf 25) | cláruit. Romæ, via Cornélia | cláruit. // Romæ, via Cornélia |
| 01-30 | pp. 24-25 (pdf 29) | recólitur Edéssæ, in Sýria | recólitur. // Edéssæ, in Sýria |
| 02-12 | pp. 36-37 (pdf 35) | accénsuit In Africa | accénsuit. // In Africa |
| 02-14 | pp. 38-39 (pdf 36) | resplénduit. romæ, via | resplénduit. // Romæ, via |
| 03-04 | pp. 54-55 (pdf 44) | rétulit Romæ, via | rétulit. // Romæ, via |
| 04-10 | pp. 84-85 (pdf 59) | translátum Apud Babylónem | translátum. // Apud Babylónem |
| 04-22 | pp. 94-95 (pdf 64) | IIn Pedemóntio | In Pedemóntio |
| 05-10 | pp. 112-113 (pdf 73) | transláta sunt. Apud Leontínos | transláta sunt. // Apud Leontínos |
| 05-22 | pp. 122-123 (pdf 78) | Venústi In Africa | Venústi. // In Africa |
| 05-22 | pp. 122-123 (pdf 78) | in Dómino. Apud Aquínum | in Dómino. // Apud Aquínum |
| 06-17 | pp. 148-149 (pdf 91) | Confessóris. In Phrýgia | Confessóris. // In Phrýgia |
| 06-18 | pp. 148-149 (pdf 91) | declarátus Romæ, via | declarátus. // Romæ, via |
| 06-21 | pp. 150-151 (pdf 92) | claríssimi Item Romæ | claríssimi. // Item Romæ |
| 06-22 | pp. 152-153 (pdf 93) | cláruit Apud Nolam | cláruit. // Apud Nolam |
| 08-02 | pp. 190-191 (pdf 112) | diéi Romæ, in | diéi. // Romæ, in |
| 08-21 | pp. 208-209 (pdf 121) | Decémbris Romæ, in | Decémbris. // Romæ, in |
| 08-26 | pp. 214-215 (pdf 124) | recensétur Cardónæ | recensétur. // Cardónæ |
| 08-28 | pp. 216-217 (pdf 125) | Confessóris Item sancti Móysis | Confessóris // Item sancti Móysis |
| 09-01 | pp. 222-223 (pdf 128) | absólverat. Sentiáni | absólverat. // Sentiáni |
| 09-07 | pp. 228-229 (pdf 131) | consummávit Pompejópoli | consummávit. // Pompejópoli |
| 09-09 | pp. 230-231 (pdf 132) | Epíscopi. In monastério Cluanénsi | Epíscopi. // In monastério Cluanénsi |
| 09-11 | pp. 232-233 (pdf 133) | decolláti. Legióne | decolláti. // Legióne |
| 09-17 | pp. 238-239 (pdf 136) | Crescentiónis. Apud Leódium | Crescentiónis. // Apud Leódium |
| 09-19 | pp. 240-241 (pdf 137) | conspícitur In Palæstína | conspícitur. // In Palæstína |
| 09-22 | pp. 242-243 (pdf 138) | Epíscopi. In monte Glonna | Epíscopi. // In monte Glonna |
| 10-04 | pp. 254-255 (pdf 144) | Assísii, in Umbria, natális sancti Francísci, Levítæ et Confessóris; Assísii | Assísii |
| 10-06 | pp. 256-257 (pdf 145) | IIn monastério | In monastério |
| 10-12 | pp. 262-263 (pdf 148) | Mártyris. In Lýcia | Mártyris. // In Lýcia |
| 10-16 | pp. 266-267 (pdf 150) | Abbátis et In Africa sanctórum Mártyrum ducentórum septuagínta, páriter In Africa | Abbátis et Mártyris. // In Africa |
| 10-18 | pp. 268-269 (pdf 151) | IIn Bithýnia | In Bithýnia |
| 10-21 | pp. 270-271 (pdf 152) | Mónachi. In castro | Mónachi. // In castro |
| 10-26 | pp. 274-275 (pdf 154) | Imperatórum. Apud Salérnum | Imperatórum. // Apud Salérnum |
| 11-10 | pp. 288-289 (pdf 161) | in Dómino. In óppido Milledúno | in Dómino. // In óppido Milledúno |
| 11-11 | pp. 290-291 (pdf 162) | merúerit Cotyǽi | merúerit. // Cotyǽi |
| 11-15 | pp. 294-295 (pdf 164) | Várici. Apud Arcum | Várici. // Apud Arcum |
| 11-21 | pp. 300-301 (pdf 167) | in Templo Eódem die | in Templo. // Eódem die |
| 12-06 | pp. 312-313 (pdf 173) | et minis Eódem die | et minis. // Eódem die |
| 12-13 | pp. 320-321 (pdf 177) | Confessóris. In pago Pontívo | Confessóris. // In pago Pontívo |
| 12-28 | pp. 332-333 (pdf 183) | IIn Béthlehem | In Béthlehem |
| 02-14 | pp. 38-39 (pdf 36) | mirabíliter ) resplénduit | mirabíliter resplénduit |
| 08-21 | pp. 208-209 (pdf 121) | fuit Institútrix cujus | fuit Institútrix; cujus |
| 08-28 | pp. 218-219 (pdf 126) | insígnis Anachorétæ, multos | insígnis Anachoréta, multos |
| 11-21 | pp. 300-301 (pdf 167) | Vírginis Maríæ. in Templo | Vírginis Maríæ in Templo |

("//" is a new entry.) English was filed for each corrected line (77 lines, tools/office/b24/en24.json, batch xmas54-mart).
Changed Primes: 2026-11-09, 2026-11-14, 2026-11-20, 2026-12-05, 2026-12-12, 2026-12-27, 2026-12-31, 2027-01-02, 2027-01-15, 2027-01-18, 2027-01-29, 2027-02-11, 2027-02-13, 2027-03-03, 2027-04-09, 2027-04-21, 2027-05-09, 2027-05-21, 2027-06-16, 2027-06-17, 2027-06-20, 2027-06-21, 2027-08-01, 2027-08-20, 2027-08-25, 2027-08-27, 2027-08-31, 2027-09-06, 2027-09-08, 2027-09-10, 2027-09-16, 2027-09-18, 2027-09-21, 2027-10-03, 2027-10-05, 2027-10-11, 2027-10-15, 2027-10-17, 2027-10-20, 2027-10-25, 2027-11-09, 2027-11-10, 2027-11-14, 2027-11-20, 2027-12-05, 2027-12-12, 2027-12-27, 2027-12-31.

### C. A space before a stop
168 lines on 95 days, for example "tenére : ut" -> "tenére: ut". It is the wide setting of a justified line: p. 95* (pdf 1995) has it at the end of a full line beside "florébit: sicut" and "ádditur: Et". Cause: tools/office/fix24.py, SPACE. Words are not touched. In 21 Dec - 13 Jan:
  - 2026-12-29: Vesperæ
  - 2026-12-30: Vesperæ
  - 2026-12-31: Matutinum
  - 2027-01-04: Matutinum
  - outside: 2026-11-12, 2026-11-13, 2026-11-14, 2026-11-24, 2026-12-01, 2026-12-04, 2026-12-17, 2026-12-18, 2026-12-19, 2027-01-25, 2027-02-03, 2027-02-04, 2027-02-08, 2027-02-12, 2027-02-14, 2027-02-16, 2027-02-18, 2027-02-19, 2027-02-20, 2027-02-26, 2027-02-27, 2027-03-08, 2027-03-15, 2027-03-16, 2027-03-17, 2027-03-22, 2027-03-23, 2027-03-24, 2027-03-26, 2027-03-31, 2027-04-01, 2027-04-02, 2027-04-07, 2027-04-08, 2027-04-12, 2027-04-19, 2027-04-21, 2027-04-24, 2027-04-29, 2027-04-30, 2027-05-01, 2027-05-02, 2027-05-03, 2027-05-24, 2027-05-26, 2027-05-27, 2027-05-30, 2027-06-12, 2027-06-24, 2027-06-25, 2027-06-26, 2027-07-08, 2027-07-15, 2027-07-22, 2027-07-24, 2027-07-28, 2027-07-29, 2027-07-30, 2027-08-04, 2027-08-11, 2027-08-18, 2027-08-31, 2027-09-06, 2027-09-14, 2027-09-15, 2027-09-18, 2027-09-20, 2027-09-21, 2027-09-23, 2027-09-25, 2027-09-28, 2027-10-05, 2027-10-06, 2027-10-07, 2027-10-11, 2027-10-21, 2027-10-26, 2027-11-12, 2027-11-13, 2027-11-21, 2027-11-24, 2027-11-29, 2027-12-01, 2027-12-04, 2027-12-06, 2027-12-16, 2027-12-17, 2027-12-18, 2027-12-29, 2027-12-30, 2027-12-31

### 24 December, Compline: the citation only
The text was right already (R. In manus tuas with Alleluia). Added to its citation: "In manus tuas, cum Allelúia, quotidie dicatur usque ad Octavam diem Epiphaniæ inclusive, etiam in Festo et in Octava Sanctorum Innocentium Martyrum." Antiphonarium 1933, p. 98 (pdf 102), "In Nativitate Domini, Ad I Completorium Festi".

## B. A1: the hymn of a Virgin not a Martyr
- 25 hymns:
  - 2026-11-16: Matutinum, Vesperæ
  - 2027-01-02: Matutinum
  - 2027-04-12: Vesperæ
  - 2027-04-13: Matutinum
  - 2027-04-26: Vesperæ
  - 2027-04-27: Matutinum
  - 2027-05-11: Vesperæ
  - 2027-05-12: Matutinum
  - 2027-06-08: Vesperæ
  - 2027-06-09: Matutinum
  - 2027-07-21: Matutinum
  - 2027-07-23: Matutinum
  - 2027-07-29: Matutinum
  - 2027-08-12: Matutinum, Vesperæ
  - 2027-08-18: Vesperæ
  - 2027-08-19: Matutinum
  - 2027-09-04: Matutinum
  - 2027-10-12: Vesperæ
  - 2027-10-13: Matutinum
  - 2027-10-29: Vesperæ
  - 2027-10-30: Matutinum
  - 2027-11-16: Matutinum, Vesperæ
- Before: the hymn of the Virgin Martyrs: "festum cánimus trophæum", with the strophes "Hæc tua Virgo dúplici beáta sorte" and "Unde nec mortem".
- After: "Vírginis Proles, opiféxque matris, / Virgo quem gessit, peperítque Virgo, / Vírginis festum cánimus beátæ, / Accipe votum. // Hujus obténtu, Deus alme nostris ... // Glória Patri, genitæque Proli ..."
- Rubric: "Omnia fiant ut in Communi unius Virginis et Martyris, pag. 99* et sequentibus, præter hic posita." and under it "IN UTRISQUE VESPERIS ET AD MATUTINUM. Hymnus", printed whole, p. 112* (pdf 2012). In Paschaltide: "De Virginibus et non Virginibus fit tam Officium, quam Memoria sicut in alio Tempore cum Allelúia", p. 128* (pdf 2026).
- 2 January 2027, Matins, is the only one in the Christmas days.
- Cause: tools/office/b24/sancti24.py, CM(). Entries with a hymn of their own keep it.
- English: "By his pleading, O gracious God, our" was wrong ("hujus" is the Virgin) and is now "By her pleading, O gracious God," in all 35 places of this strophe.

## C. Item 15: Compline, R. In manus tuas with the double Alleluia
- Before: "R. In manus tuas Dómine * Comméndo spíritum meum."
- After: "R. In manus tuas Dómine comméndo spíritum meum, * Allelúia, Allelúia. V. Redemísti me Dómine, Deus veritátis. R. Allelúia, Allelúia. V. Glória Patri ..."
- Form: Brev. 1924, p. 54 (pdf 132); Antiphonarium 1933, p. 89 (pdf 93), "Idem Responsorium cum Allelúia".
- Rubrics:
  - Totum Duplex: "Responsoria Horarum, etiam extra tempus Paschale, dicuntur cum duplici Alleluia, præterquam a Septuagesima usque ad Pascha." § XIX n. 2, p. [27] (pdf 47).
  - Totum Duplex of the I and II class: "Responsoria Horarum semper dicuntur cum duplici Alleluia, præterquam a Septuagesima usque ad Pascha." § XX n. 1, p. [27] (pdf 47).
  - Solemn octaves: "Responsoria Horarum dicuntur quotidie (extra Septuagesimam) cum Alleluia; quod etiam servetur in Festis Duplicibus, et in Octavis aut Festis Simplicibus, infra Octavas Solemnes occurrentibus". § XXVI n. 2, p. [30] (pdf 50). The most solemn: "omnia fiant, sicut de Octavis Solemnibus dictum est", § XXVII, p. [31] (pdf 51).
  - Not the Sundays: "in festis Totis Duplicibus et infra Octavas Solemnes extra Septuagesimam et extra Dominicas", p. 38* (pdf 1938).
  - That this responsory is one of them: "Responsorium In manus tuas, addito vel omisso Allelúia, juxta Rubricas", Antiphonarium 1933, p. 88 (pdf 92).
- "Completorium de Dominica" on a feast's own page does not take the Alleluia away: All Saints has "Utrumque Completorium de Dominica" (p. 1732, pdf 1808) and the Ordo 1944 there "Compl. Dom.; R. In manus, cum Allel."
- Compline follows the Office to which that evening's Vespers belong.
- Tested against every note of the Ordo 1944: with, 1 Nov. ("cum Allel."), 2 Nov. ("cum Allel. per tot. oct."), 28 Dec. ("cum Allel."); without, on the evenings of 19 and 20 Aug., 7 Oct., 4 and 25 Nov., 9 and 10 Dec. ("sine Allel."). No disagreement.
- Prime, Terce, Sext and None follow the same rubrics on the same days already; nothing changed there.
- Cause: a new step, tools/office/allel24.py, run by tools/office/after.sh 1954.

- The 155 evenings (date: Office of that Compline):
  - 2026-11-01: II Vesp. of the day, Festivitas Omnium Sanctorum (TD1 in solemn octave)
  - 2026-11-02: I Vesp. of the next day, B. Simonis Ballacchii Conf. O. P. (SD in solemn octave)
  - 2026-11-03: I Vesp. of the next day, S. Caroli Ep. et Conf. (D in solemn octave)
  - 2026-11-04: I Vesp. of the next day, B. Martini de Porres Conf. O. P. (D in solemn octave)
  - 2026-11-05: I Vesp. of the next day, BB. Hieronymi, Valentini, Francisci, Hyacinthi et Sociorum MM. O. P. (D in solemn octave)
  - 2026-11-06: II Vesp. of the day, BB. Hieronymi, Valentini, Francisci, Hyacinthi et Sociorum MM. O. P. (D in solemn octave)
  - 2026-11-09: II Vesp. of the day, Dedicatio Basilicæ SS. Salvatoris (TD2)
  - 2026-11-11: I Vesp. of the next day, Festivitas Omnium Sanctorum O. P. (TD2)
  - 2026-11-12: I Vesp. of the next day, Patrocinium S. Thomæ Aq. in Scholas catholicas (TD1)
  - 2026-11-13: II Vesp. of the day, Patrocinium S. Thomæ Aq. in Scholas catholicas (TD1)
  - 2026-11-14: I Vesp. of the next day, S. Alberti Magni Ep., Conf. et Eccl. Doct. O. P. (TD1)
  - 2026-11-15: II Vesp. of the day, S. Alberti Magni Ep., Conf. et Eccl. Doct. O. P. (TD1)
  - 2026-11-17: I Vesp. of the next day, Dedicatio Basilicarum SS. Petri et Pauli Apostolorum (TD)
  - 2026-11-18: II Vesp. of the day, Dedicatio Basilicarum SS. Petri et Pauli Apostolorum (TD)
  - 2026-11-20: I Vesp. of the next day, Præsentatio B. Mariæ V. (TD)
  - 2026-11-24: I Vesp. of the next day, S. Catharinæ Virg. et Mart. (TD)
  - 2026-11-25: II Vesp. of the day, S. Catharinæ Virg. et Mart. (TD)
  - 2026-11-29: I Vesp. of the next day, S. Andreæ Apostoli (TD2)
  - 2026-11-30: II Vesp. of the day, S. Andreæ Apostoli (TD2)
  - 2026-12-02: I Vesp. of the next day, S. Francisci Xaverii Conf. (TD)
  - 2026-12-03: II Vesp. of the day, S. Francisci Xaverii Conf. (TD)
  - 2026-12-07: I Vesp. of the next day, Conceptio Immaculata B. Mariæ V. (TD1 in solemn octave)
  - 2026-12-08: II Vesp. of the day, Conceptio Immaculata B. Mariæ V. (TD1 in solemn octave)
  - 2026-12-09: II Vesp. of the day, Conceptio Immaculata B. Mariæ V. (INSO in solemn octave)
  - 2026-12-10: I Vesp. of the next day, S. Damasi I Papæ et Conf. (S in solemn octave)
  - 2026-12-11: II Vesp. of the day, S. Damasi I Papæ et Conf. (S in solemn octave)
  - 2026-12-14: I Vesp. of the next day, Octava Concept. Immaculatæ B. M. V. (OCTSO in solemn octave)
  - 2026-12-15: II Vesp. of the day, Octava Concept. Immaculatæ B. M. V. (OCTSO in solemn octave)
  - 2026-12-20: I Vesp. of the next day, S. Thomæ Apostoli (TD2)
  - 2026-12-21: II Vesp. of the day, S. Thomæ Apostoli (TD2)
  - 2026-12-22: II Vesp. of the day, Patrocinium B. Mariæ V. (TD)
  - 2027-01-18: I Vesp. of the next day, S. Margaritæ ab Hungaria Virg. O. P. (TD2)
  - 2027-01-19: II Vesp. of the day, S. Margaritæ ab Hungaria Virg. O. P. (TD2)
  - 2027-01-21: I Vesp. of the next day, S. Vincentii Mart. (TD)
  - 2027-01-22: I Vesp. of the next day, S. Raymundi Conf. O. P. (TD2)
  - 2027-05-22: I Vesp. of the next day, Festum SS. Trinitatis (TD1)
  - 2027-05-23: II Vesp. of the day, Festum SS. Trinitatis (TD1)
  - 2027-05-24: II Vesp. of the day, Translatio S. P. N. Dominici Conf. (TD)
  - 2027-05-26: I Vesp. of the next day, Festum SS. Corporis Christi (TD1 in solemn octave)
  - 2027-05-27: II Vesp. of the day, Festum SS. Corporis Christi (TD1 in solemn octave)
  - 2027-05-28: II Vesp. of the day, SS. Corpus Christi (INSS in solemn octave)
  - 2027-05-29: II Vesp. of the day, SS. Corpus Christi (INSS in solemn octave)
  - 2027-05-31: II Vesp. of the day, SS. Corpus Christi (INSS in solemn octave)
  - 2027-06-01: II Vesp. of the day, SS. Corpus Christi (INSS in solemn octave)
  - 2027-06-02: II Vesp. of the day, SS. Corpus Christi (INSS in solemn octave)
  - 2027-06-03: I Vesp. of the next day, Festum SS. Cordis Jesu (TD1 in solemn octave)
  - 2027-06-04: II Vesp. of the day, Festum SS. Cordis Jesu (TD1 in solemn octave)
  - 2027-06-05: II Vesp. of the day, Purissimi Cordis B. Mariae V. (TD in solemn octave)
  - 2027-06-07: II Vesp. of the day, SS. Cor Jesu (INPR in solemn octave)
  - 2027-06-08: I Vesp. of the next day, BB. Dianæ, Cæciliæ et Amatæ Virginum O. P. (SD in solemn octave)
  - 2027-06-09: I Vesp. of the next day, B. Joannis Dominici Ep. et Conf. O. P. (SD in solemn octave)
  - 2027-06-10: I Vesp. of the next day, Dies octava: SS. Cor Jesu (OCTPS in solemn octave)
  - 2027-06-11: II Vesp. of the day, Dies octava: SS. Cor Jesu (OCTPS in solemn octave)
  - 2027-06-23: I Vesp. of the next day, Nativitas S. Joannis Baptistæ (TD1)
  - 2027-06-24: II Vesp. of the day, Nativitas S. Joannis Baptistæ (TD1)
  - 2027-06-28: I Vesp. of the next day, SS. Petri et Pauli Apostolorum (TD1 in solemn octave)
  - 2027-06-29: II Vesp. of the day, SS. Petri et Pauli Apostolorum (TD1 in solemn octave)
  - 2027-06-30: I Vesp. of the next day, Pretiosissimi Sanguinis D. N. J. C. (TD1 in solemn octave)
  - 2027-07-01: II Vesp. of the day, Pretiosissimi Sanguinis D. N. J. C. (TD1 in solemn octave)
  - 2027-07-02: II Vesp. of the day, Visitatio B. Mariæ V. (TD2 in solemn octave)
  - 2027-07-05: I Vesp. of the next day, Octava SS. Petri et Pauli Apostolorum (OCTSO in solemn octave)
  - 2027-07-06: II Vesp. of the day, Octava SS. Petri et Pauli Apostolorum (OCTSO in solemn octave)
  - 2027-07-08: I Vesp. of the next day, SS. Joannis O. P. et Sociorum MM. (TD2)
  - 2027-07-09: II Vesp. of the day, SS. Joannis O. P. et Sociorum MM. (TD2)
  - 2027-07-15: I Vesp. of the next day, Commemoratio B. Mariæ V. de Monte Carmelo (TD)
  - 2027-07-16: II Vesp. of the day, Commemoratio B. Mariæ V. de Monte Carmelo (TD)
  - 2027-07-21: I Vesp. of the next day, S. Mariæ Magdalenæ (TD2)
  - 2027-07-22: II Vesp. of the day, S. Mariæ Magdalenæ (TD2)
  - 2027-07-24: I Vesp. of the next day, S. Jacobi Apostoli (TD2)
  - 2027-07-25: II Vesp. of the day, S. Jacobi Apostoli (TD2)
  - 2027-07-26: II Vesp. of the day, S. Annæ Matris B. Mariæ V. (TD2)
  - 2027-08-03: I Vesp. of the next day, S. P. N. Dominici Conf. (TD1 in solemn octave)
  - 2027-08-04: II Vesp. of the day, S. P. N. Dominici Conf. (TD1 in solemn octave)
  - 2027-08-05: I Vesp. of the next day, Transfiguratio Domini (TD2 in solemn octave)
  - 2027-08-06: II Vesp. of the day, Transfiguratio Domini (TD2 in solemn octave)
  - 2027-08-09: I Vesp. of the next day, S. Laurentii Mart. (TD2 in solemn octave)
  - 2027-08-10: II Vesp. of the day, S. Laurentii Mart. (TD2 in solemn octave)
  - 2027-08-11: II Vesp. of the day, Octava S. P. N. Dominici (OCTSO in solemn octave)
  - 2027-08-14: I Vesp. of the next day, Assumptio B. Mariæ Virg. (TD1 in solemn octave)
  - 2027-08-15: II Vesp. of the day, Assumptio B. Mariæ Virg. (TD1 in solemn octave)
  - 2027-08-16: I Vesp. of the next day, S. Hyacinthi Conf. O. P. (TD2 in solemn octave)
  - 2027-08-17: II Vesp. of the day, S. Hyacinthi Conf. O. P. (TD2 in solemn octave)
  - 2027-08-18: I Vesp. of the next day, B. Æmiliæ Bicchieri Virg. O. P. (SD in solemn octave)
  - 2027-08-19: I Vesp. of the next day, S. Bernardi Abbatis et Eccl. Doct. (D in solemn octave)
  - 2027-08-20: I Vesp. of the next day, S. Joannæ Franciscæ Fremiot de Chantal Vid. (D in solemn octave)
  - 2027-08-21: I Vesp. of the next day, Immaculati Cordis B. Mariæ V. (TD2 in solemn octave)
  - 2027-08-22: II Vesp. of the day, Immaculati Cordis B. Mariæ V. (TD2 in solemn octave)
  - 2027-08-23: I Vesp. of the next day, S. Bartholomæi Apostoli (TD2)
  - 2027-08-24: II Vesp. of the day, S. Bartholomæi Apostoli (TD2)
  - 2027-08-27: I Vesp. of the next day, S. Augustini Ep., Conf. et Eccl. Doct. (TD2)
  - 2027-08-28: II Vesp. of the day, S. Augustini Ep., Conf. et Eccl. Doct. (TD2)
  - 2027-08-29: I Vesp. of the next day, S. Rosæ a Lima Virg. O. P. (TD2)
  - 2027-08-30: II Vesp. of the day, S. Rosæ a Lima Virg. O. P. (TD2)
  - 2027-09-02: I Vesp. of the next day, S. Pii X Papæ et Conf. (TD2)
  - 2027-09-03: II Vesp. of the day, S. Pii X Papæ et Conf. (TD2)
  - 2027-09-07: I Vesp. of the next day, Nativitas B. Mariæ V. (TD2)
  - 2027-09-08: II Vesp. of the day, Nativitas B. Mariæ V. (TD2)
  - 2027-09-13: I Vesp. of the next day, Exaltatio S. Crucis (TD)
  - 2027-09-14: I Vesp. of the next day, Septem Dolorum B. Mariæ V. (TD2)
  - 2027-09-15: II Vesp. of the day, Septem Dolorum B. Mariæ V. (TD2)
  - 2027-09-20: I Vesp. of the next day, S. Matthæi Apost. et Evang. (TD2)
  - 2027-09-21: II Vesp. of the day, S. Matthæi Apost. et Evang. (TD2)
  - 2027-09-23: I Vesp. of the next day, B. Mariæ V. de Mercede (TD)
  - 2027-09-24: II Vesp. of the day, B. Mariæ V. de Mercede (TD)
  - 2027-09-28: I Vesp. of the next day, S. Michaelis Archangeli (TD1)
  - 2027-09-29: II Vesp. of the day, S. Michaelis Archangeli (TD1)
  - 2027-10-01: I Vesp. of the next day, SS. Angelorum Custodum (TD)
  - 2027-10-02: I Vesp. of the next day, SS. Rosarii B. Mariae V. (TD1 in solemn octave)
  - 2027-10-03: II Vesp. of the day, SS. Rosarii B. Mariae V. (TD1 in solemn octave)
  - 2027-10-04: II Vesp. of the day, S. P. N. Francisci Conf. (TD1 in solemn octave)
  - 2027-10-05: I Vesp. of the next day, S. Brunonis Conf. (D in solemn octave)
  - 2027-10-06: II Vesp. of the day, S. Brunonis Conf. (D in solemn octave)
  - 2027-10-07: I Vesp. of the next day, S. Birgittæ Viduæ (D in solemn octave)
  - 2027-10-08: I Vesp. of the next day, SS. Dionysii Ep. et Sociorum MM. (D in solemn octave)
  - 2027-10-09: I Vesp. of the next day, S. Ludovici Bertrandi Conf. O. P. (TD2 in solemn octave)
  - 2027-10-10: II Vesp. of the day, S. Ludovici Bertrandi Conf. O. P. (TD2 in solemn octave)
  - 2027-10-17: I Vesp. of the next day, S. Lucæ Evangelistæ (TD2)
  - 2027-10-18: II Vesp. of the day, S. Lucæ Evangelistæ (TD2)
  - 2027-10-21: I Vesp. of the next day, In Ecclesiis consecratis: Dedicatio propriæ Ecclesiæ (TD1)
  - 2027-10-22: II Vesp. of the day, In Ecclesiis consecratis: Dedicatio propriæ Ecclesiæ (TD1)
  - 2027-10-27: I Vesp. of the next day, SS. Simonis et Judæ Apostolorum (TD2)
  - 2027-10-28: II Vesp. of the day, SS. Simonis et Judæ Apostolorum (TD2)
  - 2027-10-30: I Vesp. of the next day, D. N. Jesu Christi Regis (TD1)
  - 2027-10-31: II Vesp. of the day, D. N. Jesu Christi Regis (TD1)
  - 2027-11-01: II Vesp. of the day, Festivitas Omnium Sanctorum (TD1 in solemn octave)
  - 2027-11-02: I Vesp. of the next day, B. Simonis Ballacchii Conf. O. P. (SD in solemn octave)
  - 2027-11-03: I Vesp. of the next day, S. Caroli Ep. et Conf. (D in solemn octave)
  - 2027-11-04: I Vesp. of the next day, B. Martini de Porres Conf. O. P. (D in solemn octave)
  - 2027-11-05: I Vesp. of the next day, BB. Hieronymi, Valentini, Francisci, Hyacinthi et Sociorum MM. O. P. (D in solemn octave)
  - 2027-11-08: I Vesp. of the next day, Dedicatio Basilicæ SS. Salvatoris (TD2)
  - 2027-11-09: II Vesp. of the day, Dedicatio Basilicæ SS. Salvatoris (TD2)
  - 2027-11-10: I Vesp. of the next day, S. Martini Ep. et Conf. (TD)
  - 2027-11-11: I Vesp. of the next day, Festivitas Omnium Sanctorum O. P. (TD2)
  - 2027-11-12: I Vesp. of the next day, Patrocinium S. Thomæ Aq. in Scholas catholicas (TD1)
  - 2027-11-13: II Vesp. of the day, Patrocinium S. Thomæ Aq. in Scholas catholicas (TD1)
  - 2027-11-14: I Vesp. of the next day, S. Alberti Magni Ep., Conf. et Eccl. Doct. O. P. (TD1)
  - 2027-11-15: II Vesp. of the day, S. Alberti Magni Ep., Conf. et Eccl. Doct. O. P. (TD1)
  - 2027-11-17: I Vesp. of the next day, Dedicatio Basilicarum SS. Petri et Pauli Apostolorum (TD)
  - 2027-11-18: II Vesp. of the day, Dedicatio Basilicarum SS. Petri et Pauli Apostolorum (TD)
  - 2027-11-24: I Vesp. of the next day, S. Catharinæ Virg. et Mart. (TD)
  - 2027-11-25: II Vesp. of the day, S. Catharinæ Virg. et Mart. (TD)
  - 2027-11-29: I Vesp. of the next day, S. Andreæ Apostoli (TD2)
  - 2027-11-30: II Vesp. of the day, S. Andreæ Apostoli (TD2)
  - 2027-12-02: I Vesp. of the next day, S. Francisci Xaverii Conf. (TD)
  - 2027-12-03: II Vesp. of the day, S. Francisci Xaverii Conf. (TD)
  - 2027-12-07: I Vesp. of the next day, Conceptio Immaculata B. Mariæ V. (TD1 in solemn octave)
  - 2027-12-08: II Vesp. of the day, Conceptio Immaculata B. Mariæ V. (TD1 in solemn octave)
  - 2027-12-09: II Vesp. of the day, Conceptio Immaculata B. Mariæ V. (INSO in solemn octave)
  - 2027-12-10: I Vesp. of the next day, S. Damasi I Papæ et Conf. (S in solemn octave)
  - 2027-12-13: II Vesp. of the day, S. Luciæ Virg. et Mart. (D in solemn octave)
  - 2027-12-14: I Vesp. of the next day, Octava Concept. Immaculatæ B. M. V. (OCTSO in solemn octave)
  - 2027-12-15: II Vesp. of the day, Octava Concept. Immaculatæ B. M. V. (OCTSO in solemn octave)
  - 2027-12-20: I Vesp. of the next day, S. Thomæ Apostoli (TD2)
  - 2027-12-21: II Vesp. of the day, S. Thomæ Apostoli (TD2)
  - 2027-12-22: II Vesp. of the day, Patrocinium B. Mariæ V. (TD)
- **Against the list of rub54 (160 evenings):** his less mine: 2026-11-08 and 2026-11-10 (days not yet built from the book of 1924), 2027-05-25, 05-30, 06-06 (suspected only, left as they were by the coordinator's word). Mine less his: none.
- The comparison corrected my own first list twice. 23 January 2027 was in it by mistake: S. Raymund is a Totum Duplex, but it is the evening before Septuagesima: "Nec deinceps dicatur Allelúia usque ad Sabbatum sanctum", p. 431 (pdf 509). It is as it was. 22 May 2027 was missing: the I Compline of the Trinity; "Nona dicta, explicit Tempus Paschale" (Ordo 1944, 3 June), then § XX n. 1.

## D. 1909 is not touched
posture.py, finish24.py and hymn24.py serve both Offices. What I changed there works for 1954 only (rite == '1909' keeps the old line; the flag Y54 is set only in finish24.main()). Proof: the output of tools/b09/build.py and psalter09.py was finished twice (finish09.py, after.sh 1909, en_in.py 1909), once with the tools of v606, once with mine: 447 files, byte for byte the same. The new English lines change no 1909 line either.

## E. Open (nothing changed)
1. The ending of the collect of the Holy Name (2 and 3 January): the Breviary of 1924 prints "Qui tecum vivit"; the Ordo of 1944, 2 Jan.: "Conclusio Orat. SS. Nominis in Brev. debet esse: Per eumdem. (S. R. C. D. 3244)". Question for Joseph: which ending should the 1954 Office have?
2. Compline, the blessing: p. 51: "Si sit alius, omisso super vos, dicat: super nos". The site shows this only in choir. Question for Joseph: should a person who prays alone see "super nos"?
3. Compline of 2027-05-25, 05-30 and 06-06. 25 May: eve of S. Philip Neri, Duplex, in the octave of the Trinity; § XXVI n. 2 speaks for the Alleluia, and the Ordo 1944, 7 June, has "RR. Horar. cum dupl. Allel." in that octave. 30 May and 6 June: Sundays in the octaves of Corpus Christi and the Sacred Heart; p. 38* says "extra Dominicas", but their Hours are those of the feast (Ordo 1944, 11 June "Compl. oct.", 18 June "Compl. Dom.").
4. The other dates of rub54 item 18: the rule is in the builder, the days are not rebuilt.
5. Older dependence on books outside the list, not mine and not changed: fix24.py, ENDS (about 40 final stops "as in the Breviary of 1909") and some entries of FIX (1909, 1962). In 21 Dec - 13 Jan they touch: 21 Dec Vespers (a comma), 25 and 30 Dec Matins (stop, pdf 333), 25 Dec None ("Natívitas"), 28 Dec Matins (stop, pdf 364), 7-12 Jan Lauds "Vídimus stellam ejus in Oriénte" (stop, pdf 439), 7 Jan Matins ("ordinátæ"), 10 Jan Matins (a line left out in 1924, from 1962). martyr54.py supplies the first entry of 1 and 5 January and the movable Holy Name from the Martyrology of 1890, where the copy of 1925 is blotted out, and takes the moon from tools/b09/luna1890.py.

## F. Second delivery: part54a, A1 and A2 (uncommitted, on top of "f54 delivery 1")

### A1. Lauds, the canticle Benedicite: no Glória Patri, no Amen
- 151 days, Laudes: 2026-11: 01, 09, 11, 12, 13, 15, 18, 21, 23, 25, 30; 2026-12: 08; 2027-01: 03, 17, 18, 19, 21, 22, 23, 25; 2027-02: 02, 04, 05, 11, 13, 22, 24; 2027-03: 08, 19, 28, 29, 30, 31; 2027-04: 01, 02, 03, 04, 05, 06, 11, 14, 18, 20, 24, 25, 29, 30; 2027-05: 01, 02, 03, 05, 06, 08, 09, 10, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 27, 28, 29, 30, 31; 2027-06: 01, 02, 03, 04, 05, 06, 07, 08, 11, 13, 20, 24, 26, 27, 29, 30; 2027-07: 01, 02, 04, 09, 11, 16, 18, 22, 25, 26; 2027-08: 01, 04, 05, 06, 08, 10, 15, 16, 17, 22, 24, 28, 29, 30; 2027-09: 03, 05, 08, 12, 14, 15, 19, 21, 24, 25, 26, 29; 2027-10: 02, 03, 04, 10, 15, 17, 18, 22, 24, 28, 31; 2027-11: 01, 07, 09, 11, 12, 13, 14, 15, 18, 21, 22, 23, 25, 30; 2027-12: 06, 08, 13.
- Up to 13 January 2027 from now: 3 January only.
- Before: after the last verse, "Hic non dicitur Glória Patri, neque Amen." and under it "Glória Patri, et Fílio, * et Spirítui Sancto. Sicut erat in princípio ... Amen."
- After: the rubric, then the antiphon (or the next psalm, where one antiphon serves all).
- Rubric: "¶ Hic non dicitur Glória Patri, neque Amen." Brev. 1924, p. 12 (pdf 88), read on the page image, under "Canticum trium Puerorum, Dan. 3, 57-88 et 56", after "Benedíctus es, Dómine, in firmaménto cæli". Every Lauds of the 185 that have this canticle now follows it; 34 did already.
- Not touched: the canticle Dan. 3, 52-57 (9 Lauds from Septuagesima to Palm Sunday), which keeps its Glória Patri (pp. 16-17, pdf 94-95, as part54a read them; I did not open those two pages).
- One cause: tools/office/b24/finish24.py put the rubric in and left the Glória the builders had set. Now no_gloria() takes it out.

### A2. Pretiosa on the days of the Rule: "Jube domne" and the blessing
- 58 days, Prima: 2026-12: 05, 17, 18, 19; 2027-01: 04, 07, 08, 09, 11, 12, 26; 2027-02: 03, 06, 18, 20, 26, 27; 2027-03: 03, 05, 11, 13, 15, 16, 22, 23, 24; 2027-04: 07, 08, 12; 2027-06: 15, 16, 17, 19, 21, 23, 25; 2027-07: 08, 21; 2027-08: 13, 14, 26; 2027-09: 01, 07, 09, 11, 13, 22; 2027-10: 01, 12, 16, 20, 25, 27; 2027-11: 10, 27, 29; 2027-12: 17, 18.
- Up to 13 January 2027 from now: 4, 7, 8, 9, 11, 12 January.
- Before: on 52 days the blessing stood only inside a rubric seen with full rubrics; on the six January days it was there without its sign; "Jube domne" on none.
- After: "V. Jube domne benedícere." (in choir; alone "V. Jube Dómine benedícere.", as at every other blessing of the site) "Benedictio. Reguláribus disciplínis ínstruat nos Magíster cæléstis. R. Amen.", at the head of the lesson of the Rule, as the Gospel days have it.
- Rubrics, both read on the page images: "Postea dicto Jube Domne benedícere, si de Evangelio legendum fuerit, detur Benedictio: Divínum auxílium máneat semper nobíscum. R. Amen. ¶ Si vero de Regula seu de Constitutionibus, detur Benedictio: Reguláribus disciplínis ínstruat nos Magíster cæléstis. R. Amen. Data Benedictione, sequitur Lectio de Evangelio, vel de Regula seu de Constitutionibus." Brev. 1924, p. 21 (pdf 99); "¶ Jube domne benedícere omnibus semper præmittitur Benedictionibus." p. 390 (pdf 468). Cæremoniale n. 295 (in the English of the site): "the Blessing is asked with Jube Domne ... if the Lesson is from the Constitutions, the Blessing Regularibus disciplinis, etc., is given, and Amen is always answered."
- In choir, new line before it: "Ad benedictionem inclinant usque ad genua." Cæremoniale n. 758: "at all the blessings before the lessons, whether in choir, in chapter or at table ... all the friars ... bow down to the knees". "Ad lectionem sedent" (n. 665) now stands at the lesson itself.
- One cause: finish24.py knew the blessing before the Gospel only. Now rule_blessing(). The line of bearing: tools/office/posture.py, for 1954 only.
- Good Friday (26 March 2027) has the "Jube domne" and the blessing in its own form (p. 575, pdf 653) and is unchanged.

### Checks
- The two lists are the same as those of part54a, day for day.
- Eleven of these days built again from the book and finished with the new code: the same cells, word for word, but for the English of one antiphon on 3 January (a rebuild brings back the older English; the data keeps the better one).
- 1909: both Offices share these two files; the proof of section D was run again from the raw 1909 build with all my tools and en24.json: 447 files, byte for byte the same.
