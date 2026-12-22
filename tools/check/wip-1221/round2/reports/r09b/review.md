# rev09b: review of r09b (22 Dec 2026)
## 1. Gaps
Seen on the image: pdf 895, 1393, 937, 931, 936, 1384, 1382, 996, 997, 992, 667.
All 23 texts read whole on the image: right text, right page, right day (26 Jan ij Vesp.: psalms 109-112, 115 and the pointer "Antiphona, Capitulum, Hymnus ut in j. Vesperis" seen, pdf 677-678). No fault.
## 2. Words
38 changed words of the machine-read Offices seen on crops: all right.
## 3. Accents (ten Offices): so far NOT on the page: citations "Joannis, ante medium.)" (pdf 687, Commem. Passionis), "Joannem.)" (758 Compassio; 743 Pret. Sanguinis; 707 Lanceæ), "Domini.)" (v2 465 S. Cordis)
431 accent places seen on crops (86 more are first words in capitals: house rule). Not printed: the 6 citations above; "procul dubio" (v1 pdf 695, printed without accent; he put "dúbio"). Marks of i too small to decide by image alone at about 10 places (regular words).
## 4. Martyrology (all 137 single-word changes looked at, IA copy; doubtful ones also in uploads/.../martyrologium_1890.pdf)
Accent added but NOT printed: 01-25 martyrum Juventini (IA 33), 03-18 Synodus (IA 72), 07-29 Episcopi (IA 173), 08-17 martyrum Liberati (IA 189), 08-23 martyrum Claudii (IA 195), 10-20 suspensus (IA 239). 05-11 marginal note "* Natalis est ..." seen beside the text: see below.
05-11 (Prime of 10 May): the note of the margin "* Natalis est Octavo Idus Maii." (IA 111) stands inside the text: "Natális est" (he only gave it an accent) before "Festum Duplex" and "Idus Maii." after "insígnia,": both must go. Same kind left: 05-05 end "Alias Leocátæ", 07-16 end "VII Idus Augusti", 11-16 "Festum uplex".
(10-20 suspénsus: accent IS printed on the IA copy: right.)
Whole elogia read word by word on the image, right: 02-17, 05-17, 05-23, 05-27 (first), 06-09, 06-22, 06-23, 07-05, 07-06, 07-11, 10-05, 10-06, 12-02. Wrong: 07-12 "Vallis umbrósæ. Duplex." -> printed "Vallis umbrósæ. Festum Duplex." (IA 158).
11-06, 12-03, 06-20 whole: right (11-06 on the slip in the uploads copy pdf 97; 12-03 end pdf 109). Debris left in his file, seen on the image: 05-05 end "Alias Leocátæ" (IA 107 margin), 07-16 end "VII Idus Augusti" (IA 162, the entry ends "Simplex."), 11-16 "Festum uplex" -> "Festum Duplex" (IA 261).

# PART A. COMPLETE VERDICT: every pair that touches 11 January - 31 March 2027 (written 22 Dec, about 09:45)
Pair number = position in line_pairs.json "la", counted from 0 (file of 22 Dec 04:23, md5 142bb1c1...). A pair counts here if its old line stands on one of these days in the live data or in wt-r09a: 311 pairs, 496 changed words. Each changed word was looked at on the page image (450 crops; words of the same place shown once), doubtful ones again in both layers of the scan.
## APPROVED: 305 pairs
25, 32, 35, 38, 54-55, 97-103, 105-151, 153-255, 257-281, 283-305, 307-390, 392-400, 750
## REFUSED: 6 pairs
| pair | day, Hour | his text | printed | page seen |
|---|---|---|---|---|
| 104 | 24 Jan Prime (Martyrology 25 Jan) | sanctorum martyrum Juventini: "mártyrum" | "martyrum", no accent: keep the old line | Mart. 1890, IA pdf 33 |
| 152 | 4 Feb Matins | procul "dúbio" | "dubio", no accent: keep the old line | v1 pdf 695 |
| 256 | 25 Feb Prime (Martyrology 26 Feb) | "Arium Presbyterum" (old: "Árium") | "Aríum": both are wrong | Mart. 1890, IA pdf 57 |
| 282 | 26 Feb Lauds, Terce, Sext, None | reference "Isaíæ 63." | "Isaiæ 63." (references have no accent): keep the old line | v1 pdf 721, three times |
| 306 | 5 March Lauds, Terce | "Isaíæ 53." | "Isaiæ 53.": keep the old line | v1 pdf 732 |
| 391 | 20 March Lauds, Terce | "Isaíæ 21." | "Isaiæ 21.": keep the old line | v1 pdf 759 |
## What the approval does not prove
- First words of pieces printed in capitals (about 45 pairs: Flébilem, Oráte, Deínde, Omnípotens ...): the page shows the word but no accent; the accent is the house rule he names, and is right Latin.
- On the letter i the scan often cannot tell a dot from an accent. Not decided by the image, accepted because the word has three syllables or more and nothing on the page speaks against it: Altíssime (99), Consideráte (102), virgínibus (148), Antonínus (153), fíeri (155, pdf 697), Vírgini (159), and single i-words like them.
- 295 "destrúxit": the page prints "dextrúxit" (v1 pdf 729, seen); a misprint corrected with its note, as RULES.md allows.
- 288 "Póntifex": the page prints "Póntifem" (pdf 947, seen); the errata correct it.
## The 23 gaps (section 4 of his report): all approved, read whole on the image (part 1 above).
## SECOND DELIVERY, PART 1 (his section 15): all 24 lines looked at, all APPROVED
v1 pdf 672, 674, 678, 679, 684, 687, 689, 695 (twice), 696, 697, 699 ("da-bat"), 700, 707, 712, 717, 719, 729, 743, 758. Invitatory of 26 Feb after apply_pairs: whole and half in turn, the same form as 5 March (tried on a copy of wt-r09a's data; a second run changes nothing).
## The same faults in his SOURCES (a rebuild would bring them back)
- fix/s_machine09.json: "Isaíæ" 63 (3x), 53, 21; "dúbio". And the reverse: lesson_heads 7 of SS. Quinque Vulnerum, Pretiosissimi Sanguinis, Compassio still "Lectio sancti"; printed "Léctio sancti" (v1 pdf 731, 743, 758, seen): the pairs put it right in the data, the source not.
- fix/mart1890*.json: 25 Jan "mártyrum Juventíni"; 26 Feb "Árium"; 18 March "Sýnodus" (printed "Synodus", IA pdf 72; the live data are right).

# PART B. The rest (days before 11 January and from 1 April 2027)
## Constitutions 1890 (item 7): read on the image, Mart. IA pdf 349-351, 356, 357, 363, 365, 369, 385
Nothing guessed: every completed word is on the page. Pairs 57, 83, 89, 90, 91, 94, 434, 737, 738 approved (read whole). In the source: portions 0, 2, 3, 4, 15, 16, 24, 25, 28, 33, 34, 56 approved. Portion 57 (2 words joined, "Nullus", "communitati"): not looked for.
## Correction to part A, pair 152 ("dúbio", 4 Feb)
The same sentence stands in two other Offices of S. Catherine and is printed there "dúbio" (v1 pdf 1133, v2 pdf 507; both seen); on its own page (v1 pdf 695) "dubio". So: either keep the old line (as printed), or take "dúbio" WITH a note that names these pages (RULES.md: a misprint is corrected only with a note and the page that shows the right form). Without the note: refused.
## Refused so far in part B (more below)
78, 79 (16 Dec 2026, 15 and 18 Dec, 5 Apr), 417 (5 Apr), 424 (7 Apr): "Gábriel ángelus"; only the first week of Advent prints it so (v1 pdf 247, 248). On the pages of these days: "Angelus" (v1 pdf 269, 824, 827, 828, 1087, 1094, 1108, 1109, 1111, 1112, seen).
80 (18 Dec, 5 and 7 Apr): "Quomódo fiet"; so only v1 pdf 249. On the pages of these days "Quómodo" (v1 pdf 824, 1088, 1095, 1116, 1122, 1126, 1127, seen).
459 (7 May): "pérditos"; its own page, the Octave of S. Catherine (v1 p. 1142, pdf 1228), prints "perdítos". (Other pages of the same text: "pérditos", 698, 1206, 1210, v2 509.) Old line, or the new one with a note.
552 (30 June): "Antióchiæ"; its own page (v2 p. 557, pdf 639, the page he names as proof) prints "Antiochíæ". ("Antióchiæ" on v2 pdf 278.) Same rule.
499 (4 June Matins): "(Serm. 13. in Cena Dómini.)"; printed "Domini" (v2 pdf 465). "Homilía" in the same line is right.
## The nine hymns (item 2, fix/tempora_hymni.json): read whole on v1 pdf 88, 89, 107, 108, 213, 214, 215, 239, 240
Every word and accent right. Only stops differ from the page: "David fidéli cármine" has NO comma (pdf 214; pair 733 adds one: refused); "Cum Patre et sancto Spíritu," with the comma after Spíritu and none after Patre, in Sermóne blando (108), Ad cenam Agni (215) and Jesu nostra redémptio (240): his form "Cum Patre, et sancto Spíritu" is that of Auróra lucis (89) only (pair 734: refused so); "Quæsumus Auctor" without comma in Jesu nostra (240); "a mórtuis" without comma in Ad cenam (215). Pairs 722-734 stand on no day of today's data.
Pairs 39-43 (Cónditor alme) approved (the page has "súpplicum," with a comma; the full stop is old).
## Errata (item 5): the list read on both images (15 entries, the same in both volumes); each looked for in a copy of wt-r09a's data after apply_pairs
No wrong form left anywhere; every right form is there. 15 of 15.
## "allelúia" (item 6): always with i
Seen at about 40 places in both volumes (v1 pdf 236-240, 296, 574, 620, 622, 764, 1123, 1161, 1187, 1219, 1263, 1451; v2 pdf 235, 236, 266, 284, 752, 1259): approved. Once without accent, v2 pdf 284 (℣. Comédi favum); the same verse on v2 pdf 266 has it, so pair 487 may stand.

# PART B. COMPLETE VERDICT for the other 440 pairs (written 22 Dec)
Every changed word looked at on the page (392 crops of the Breviary, 77 strips of the Martyrology, the long elogia and the Constitutions read whole). Where the book prints the same text in several places the other places were looked at too (about 400 more crops), but only for accents on a, e, o, u: on i the scan does not tell them from dots.
## APPROVED: 422 pairs
0-24, 26-31, 33-34, 36-37, 39-53, 56-77, 81-96, 401-416, 418-423, 426-458, 460, 462-498, 500-551, 553-567, 569-571, 573-587, 589-608, 610-612, 614-714, 716-732, 735-749
## REFUSED, keep the old line: 11 pairs
| pair | day | his text | printed on the page of that day |
|---|---|---|---|
| 78, 79, 417, 424 | 15, 16, 18 Dec; 5, 7 Apr | "Gábriel ángelus" | "Angelus" (see above) |
| 80 | 18 Dec; 5, 7 Apr | "Quomódo fiet" | "Quómodo" (see above) |
| 568 | 10 July Matins (S. John before the Latin Gate, moved out of Paschal time) | "in qua fúerat" | "in quam fúerat", v2 p. 451, pdf 533; "in qua" is vol. 1, Paschal time (pdf 1227) |
| 715 | 10 Nov Matins (B. Mary Bartholomea, moved) | "zelótes Vírginum Sponsus" | "zelótes Vírginis Sponsus", v2 p. 501, pdf 583; "Vírginum" is vol. 1 (pdf 1275) |
| 588 | 28 July Prime | "sancti Lupi Epíscopi" | "Episcopi", Mart. IA pdf 173 and the other copy pdf 54 |
| 613 | 22 Aug Prime | "mártyrum Cláudii" | "martyrum", IA pdf 195, other copy pdf 65 |
| 733, 734 | on no day now | "fidéli cármine,"; "Cum Patre, et sancto Spíritu" | no comma after cármine (v1 pdf 214); "Cum Patre et sancto Spíritu," (pdf 108, 215, 240) |
## RIGHT BUT FOR ONE WORD: put the line in with this change: 4 pairs
| pair | day | change |
|---|---|---|
| 499 | 4 June Matins | "in Cena Domini.)", v2 pdf 465 |
| 609 | 16 Aug Prime | "sanctórum martyrum Liberáti" (no accent), IA pdf 189, other copy pdf 62; "Abbátis" right |
| 461 | 10 May Prime | take out "Natális est" before "Festum Duplex" and "Idus Maii." after "insígnia,": a note of the margin ("* Natalis est Octavo Idus Maii."), IA pdf 111 |
| 572 | 11 July Prime | "Ordinis Vallis umbrósæ. Festum Duplex.", IA pdf 158 |
## ONLY WITH A NOTE (the page of the day prints the old form; the same text elsewhere in the book has his): 3 pairs, and 152 of part A
425 (7 Apr): "etiam" v1 pdf 1095, "étiam" pdf 1085. 459 (7 May): "perdítos" pdf 1228. 552 (30 June): "Antiochíæ" v2 pdf 639, "Antióchiæ" pdf 278. RULES.md allows it with a note; without one keep the old line.
Lighter cases left approved: 487 (v2 pdf 284), 546 (v2 pdf 624 alone without accent among about 30 places).
## Faults seen beside his pairs (not his; still in the data)
4 May Prime: ends "Alias Leocátæ" (note of the margin, IA pdf 107): out. 15 July Prime: ends "VII Idus Augusti": out (IA pdf 162). 15 Nov Prime: "Festum uplex" -> "Festum Duplex" (IA pdf 261). Lauds and Matins of Advent: "Deo Patri et Fílio" without comma (v1 pdf 88, 107).
## NOT SEEN
Source only: Constitutions portion 57 (two joined words). 520 "beáta Angela" and 26 "beáta Lucía" fill the N. of the Common: no page of their own. Of the 18 English lines only the beginnings were read; not reviewed. Martyrology: the first letter of 27 April ("Ooctava" -> "Octava", pair 450), the "B" of 10 June ("Budæ", 523) and the second half of "Galli Ab-bátis" (690) were not found on a clear crop; plain slips of the machine, left approved. The pages in the browser were not looked at.
