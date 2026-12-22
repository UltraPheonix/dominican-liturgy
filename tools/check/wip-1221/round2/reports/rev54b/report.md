# rev54b: independent review of delivery 2, part 1 of the 1954 corrections (r54/D2p1), 22 Dec 2026

Reviewed: /tmp/qc/out/r54/D2p1 (206 day files, psalter/66.json, tools_js.patch) against main. Main is now a7f4fa00; data/office, js/orank.js, tools/office and tools/check are the same there as at the
delivery's base f4e70f98, and the patch applies cleanly. Book: Breviarium S.O.P. 1924, page IMAGES unless noted; Ordo 1944 (its printed text); Antiphonarium 1933; Cæremoniale.

## Verdict: YES, AFTER TWO SMALL CORRECTIONS
Every one of the 50 lines of the table is right by the page. Nothing in the delivery makes a place worse. Before the push:

| no. | date, Hour | what stands | what the page has | page |
|---|---|---|---|---|
| 1 | 2027-05-11 Matins, hymn (new text) | "Vita dum præsens vegetávit ejus. / Córporis artus." (full stop after ejus) | "vegetávit ejus / Córporis artus.", no stop, in this second form of the hymn; the other 46 days with this form have none | p. 75* (pdf 1975); also Brev. 1909 I, p. 122* (scan 1428), from which the day's Common is taken |
| 2 | 2027-04-25, 05-03, 05-04, 05-05, end of Prime, Litany (new text) | The rubric that says WHO says it is marked "full rubrics only", the Litany itself has no mark. So with basic rubrics (the page's default), and in the "in choir" form, the whole Litany simply follows Prime, unexplained | "Hodie qui non intersunt Choro privatim dicant Litanias SS. cum Psalmo, VV. et Orationibus, pag. 169*, etiam si hoc Festum transferatur in aliam diem"; in Choir "ante Missam conventualem", with Ant. Exsúrge, V. and Oratio Parce before it. Correction: take the f from that first rubric so it always shows (or mark the piece "alone"). Its last words "etiam si hoc Festum transferatur in aliam diem" are left out on 25 April: add them | p. 1242 (pdf 1320); pp. 651, 169* (pdf 729, 2067) |

Not needed: on 3-5 May the site says "Hoc triduo", the book, printing it on the Sunday before, "Triduo sequenti". An adaptation, right in sense; the maker should know it is not the printed wording.

## Old errors, live already, found while reading (none touched or made worse by the delivery)
| no. | date, Hour | what stands | what the page has | page |
|---|---|---|---|---|
| 3 WRONG | 2027-05-24 Lauds, Ant. 1 (twice); the same at 25 Sept. (day of part 2) | "pro tuo cœtum páuperum" | "pro tuo cœtu páuperum": the feast's own page for after Trinity. (p. 1475, from which it was taken, has the misprint "cœtum") | p. 1305 (pdf 1383); also p. 1304 (pdf 1382) |
| 4 WRONG | 2027-05-03 Lauds Ant. 1 and Prime Ant. | "... Vita fuit, allelúia, allelúia." | "... Vita fuit, allelúia, Psalmus": one Allelúia (as the site has it at Vespers, p. 1261) | p. 1260 (pdf 1338) |
| 5 WRONG | 2027-05-13 Matins, R. ij and its repetition | "in ætérnum pérmanet, allelúia, allelúia." | "pérmanet, allelúia: V. A summo cælo": one Allelúia (as on 6 and 9 May) | p. 671 (pdf 749) |
| 6 order | 2027-03-25 Lauds; 03-26 every Hour from Lauds to Compline; 03-27 Lauds to None (13 places) | the rubric "Deinde, absque Dóminus vobíscum, et absque Orémus, dicatur" stands BEFORE Psalm 50 | it belongs after the psalm, before the Oratio Réspice | pp. 553, 574, 589, 590 (pdf 631, 652, 667, 668) |
| 7 form | 2027-03-27 Vespers | "Non subjungatur Fidélium, neque Pater noster, neque Salve Regína." shown as text, not as a rubric | it is a rubric | p. 591 (pdf 669) |
Cause of 4 and 5: the program that adds Allelúia in Paschaltide does not know a printed "allelúia" followed by a comma or colon. I looked for the same fault through 27 March - 31 May: only these two.

## Line by line
My own program (cmp.py, cmp.txt): Latin, English, rubrics, citations, headers, Hours, missing texts.
- Every difference belongs to a line of the table, every line of the table has its difference. laudámus 154 days, Luc. 1 166, Lucæ 1 166, as the table says. No header changed, no row without text.
- Only three citations (not text) changed without a line: 2027-01-14 Vespers (order of the slips), 2027-03-14 Matins ("printed by its cue"), 2027-03-24 Prime (now "5 April ... p. 481").
- psalter/66.json: one new part (Quia visitávit, for 24 June), used by no day of part 1; nothing old changed.

## Kinds, with the page seen
| kind | page seen | decision |
|---|---|---|
| laudámus; Luc. 1, Lucæ 1 | pp. 10, 72, 44 (86, 150, 122) | right |
| 4 Feb. English | Latin unchanged; English says what the Latin says | right |
| 10 Feb. Vespers | § XXXIII n. 2, p. [43] (63): "in Vesperis semper fit prima Memoria de Officio concomitanti, cujusvis ritus et dignitatis". Ordo 1944, 2 Dec. (Bibiana Simplex, then Francis Xavier, Totum Duplex impeded): "VF. Dom. seq., m. praec. et S. Francisci Xav."; 16 Sept. the same. § XXIX n. 5: on Ash Wednesday the impeded feast has its Memoria at both Vespers | right, endings of the prayers right |
| 1 March | p. 492 (570) "Lectio j Cap. 4" | right |
| 8 March | pp. 1141-1142 (1219-1220) "Super Psalmos dicatur prima Antiphona Laudum respectiva" | right |
| 13 March Vespers | p. 510 (588) "Non dicatur Glória Patri, sed repetatur R. Multiplicáti sunt, usque ad V." | right |
| In manus tuas, 13, 14, 15, 20-24 March | p. 53 (131) "Et omisso Glória Patri., reincipitur R. In manus. (In Festis tamen Sanctorum dicitur R. In manus cum Glória Patri)"; Ordo 1944, 29 March, 1-4 April | right; 16-19 March keep the Glória, rightly |
| 14, 21 March Invitatory | pp. 511, 524 (589, 602) "bis ex integro repetatur Invitatorium: Hódie ... Hódie..." | right |
| 17, 20 March R. ix | p. 513 (591) "dicuntur cum Glória Patri, post quod resumitur altera tantum pars"; whole R. again only "in Semiduplicibus et Simplicibus" | right (both Duplex) |
| 25, 26 March Lauds | pp. 552, 574 (630, 652): "Deinde duo Fratres in medio Chori stantes dicant: Dómine miserére ..." stands twice | right |
| 25, 27 March Prime | pp. 554, 589 (632, 667) | right |
| 28-30 March Vespers "R. Quia Dóminus"; Easter-week Compline | pp. 598-599 (676-677) | right, 28 March - 2 April; Spíritum nobis to 30 March, then Vísita |
| Annunciation | Cæremoniale n. 1633, p. 481 "tunc prædicta Lectio Martyrologii cum solemnitate pridie hujus diei erit transferenda"; § XXIX n. 4: the nearest day free of a Totum Duplex I or II class, so 6 April after S. Vincent | right, 5 April |
| Litany | pp. 169*-173* (2067-2071) read whole, Latin and English: every invocation, answer, Psalm 69, seven versicles, seven prayers, the ending | text right; see no. 2 |
| Litany on Sunday 25 April | § XXXIX n. 2 "die 25 Aprilis ... dicantur etiam extra Chorum"; moved only when Easter falls that day. S. Mark stands: § XXIX n. 7, in a minor Sunday "Totum Duplex I vel II classis ... fit de Festo cum Memoria Dominicæ, cujus Homilia infra hebdomadam transferenda est": Homily on 26 April, right | right |
| 25, 26 April V. Oráte pro nobis | p. 1243 (1321); Antiphonarium 1933, p. 777 (784) "In utrisque Vesperis et ante Laudes" | right |
| 11 May hymn | p. 1286 (1364) "Nonis Maii ... excéssit", p. 75* | right but for no. 1 |
| 12 May Vespers | § XXV n. 2, p. [29] (49) "quæ a Capitulo sine Responsorio incipiunt"; § XII n. 8 (43); p. 670 (748, text) "In I Vesperis Capitulum, Hymnus, V. et Antiphona"; p. 133 (211); Ordo 1944, 24 May and 22 June "a cap. (sine R.) seq." | right |
| 23 May Memoria; 24 May Little Hours | p. 1304 (1382) "Ad utrumque Completorium et ad Horas minores Psalmi cum suis Ant. de Feria currenti"; "Magne Pater ... pie réspice." | right |

## Days read whole, Hour by Hour
10 Feb., 14, 25, 27, 28 March, 25 April, 3, 12, 24 May: order, psalms, antiphons, lessons, responsories, Memoriæ, prayers. Nothing wrong but nos. 1-7. Every Latin line of 29 March - 31 May was also compared by program with the machine text of the book; what differed was a slip of that reading or a name put in for N.

## The Preces when a Duplex is commemorated: the evidence
Against: § XLII n. 5, p. [48] (pdf 68, image): "Item omnes Preces cessant in Feriis, in quibus fieri debet Memoria Totius Duplicis communis vel Duplicis. Quando vero facta fuerit Memoria Festi Semiduplicis, Simplicis vel trium Lectionum, dicuntur Preces ad Primam et Completorium tantum."
For:
- p. 457 (pdf 535, image), Ash Wednesday, Lauds: "Kyrie eléison. Christe eléison. Kyrie eléison. Pater noster. secreto. Et ne nos indúcas in tentatiónem. R. Sed líbera nos a malo."
- p. 458 (pdf 536, image): Prime "Capitulum Pacem, Preces et Oratio Dómine Deus omnípotens"; Terce, Sext, None "Kyrie eléison, et reliqua ut in Laudibus"; "Ab hac die usque ad Feriam iv ante Cenam Domini inclusive, quando fit Officium de Feria, non omittantur Preces (sc. Kyrie eléison ...) ad Nonam, etiam in Sabbato et in Vigilia festi novem Lectionum." (It speaks of Saturdays and vigils, not of a commemorated Duplex.)
- Ordo 1944, 23 Feb., Ash Wednesday: "De ea. — (Preces et Prostr. ad omnes Horas)", with "m. B. Petri Dam." at Lauds and Vespers, whom 22 Feb. calls "(Dupl. imped.)".
- Ordo 1944, 3 April, Monday of Holy Week: "(Preces et Prostr. ad omnes Horas.)", "VF., m. S. Isidori E. C. (Dupl. imped.)". 4 April, his own day: "(Preces et Prostr. ad omnes Horas)", "VF., m. S. Isidori". 5 April, Wednesday: "(Preces et Prostr. usque ad Nonam incl.)", "VF., nulla mem."
So the Order's own Ordo twice kept all the Preces on these privileged ferias with a Duplex commemorated. In 1944 feasts of Semiduplex and above were celebrated on the other ferias of Lent, so these are the only cases it could show.
In the delivery: 10 Feb. and 24 March none; 22, 23 March Prime and Compline only. Following the Ordo: every Hour on 10 Feb., 22, 23 March; to None inclusive on 24 March. The Ordo has no case of a Semiduplex (22, 23 March). For Joseph or the coordinator.

## Checks run (worktree /tmp/wt-rev54b, a7f4fa00 + delivery + patch)
- check54.py, 10 Feb. and 1 March - 31 May, live against delivery: no new error; gone: PAGE-CITE 9, one EN-LATIN. What is left is the same in both.
- orank_rules54.js: total failures 0. qc_office.py 1954, March-May: only Psalm 69 "without its antiphon" (the book has none, pdf 2070) and four "as above" in rubrics of the Triduum.
- js/orank.js, old against new, every day 17 Dec. 2026 - 31 Dec. 2027: different on 10 Feb. (order), 12 May, 2, 10 June (Vespers "capitulo" for "integral"), 3, 4 Nov. (resumed Sunday), as the maker says; no other day.
- Other pages: only office.html loads js/orank.js, and only for the 1954 rite; it reads class, rank, "of" and the Preces, none of which changes. Mass, Today and the 1909 Office cannot change. On 2, 10 June, 3, 4 Nov. nothing shown changes either, and check54 gives the same result.

## Not checked
- Browser: the lock was taken by others; no page opened. The builders as programs (only their result). The Martyrology texts and moon, posture directions.
- § XII nn. 3-4, § XXIX, § XXXI, § XXXIX: read in the checked transcript, not on the image. Second page numbers of the eight corrected citations.
- Days of March-May outside the nine: changed lines and the program comparison, not a full reading. R. ix three times on 14 and 21 March: still doubtful, as the maker says.
