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
