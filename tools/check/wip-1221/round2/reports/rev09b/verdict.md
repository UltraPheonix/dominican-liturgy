# rev09b: second reading of D2p1, the 1909 Office of 28 March to 30 June 2027 (22 Dec 2026)

[img] = seen on the page image; pages without it were read in the machine text only. pdf = page of the pdf (vol. 1 = page + 86, vol. 2 = page + 82). Every correction, Latin and English, stands in `fixes.tsv` (nr, weight, date, Hour, old, new, page); where "old" is a literal line it was tested by machine against the day file; the others describe the place.

## Conclusion
**The portion may NOT go live as it stands. It may go live after the fixes of weight A and B in fixes.tsv.**
- A (24 rows): seven faults that this delivery itself brings in; on 24 April and 25 June (hymn, versicle) the page is plain against it.
- B: faults that stand live today too and were not mended. They touch whole Hours or every day, so they should go with this push.
- C: may wait.
- The July delivery must be live before 30 June 2027 (30 June Vespers now begins S. John before the Latin Gate; live 1 July still keeps the octave day of S. John Baptist).

## 1. The Invitatory whole before the first verse: YES, on every day it is made
- v1 p. 1, pdf 87 [img]: "Invitatorium. Veníte, exsultémus Dómino : * Jubilémus Deo salutári nostro. Quo dicto sequitur V. Præoccupémus fáciem ejus". Cæremoniale 1869 n. 225, p. 59 [img]: "primo semel dicitur Invitatorium integrum, deinde primus Versus Psalmi, et iterum totum Invitatorium; postea secundus Versus Psalmi, et resumitur posterior pars Invitatorii".
- No rubric makes a difference by rank; feasts of three lessons have it too (§ XIII n. 2). In Passiontide without Glória Patri.
- 95 days of the delivery and 144 days of data_live (1 Nov to 24 March) tested line by line: no exception. Rightly untouched: All Souls (v1 pdf 1485 "neque Veníte exsultémus"), Epiphany (pdf 333 "Non dicatur Invitatorium"), 25-27 March.
- NO for the English of the half Invitatory: on 33 days "Allelúia." is given as "And when He is come, He will guide you into all truth"; 20 and 27 June "He is our Creator"; 3 May "Hail, alleluia". Live too (B). I tested only 28 March to 30 June; `inven.py` finds the same elsewhere.
- For Advent 2027 (live, past): on the Advent Sundays the first verse began "Præoccupémus"; where the Invitatory is another than "Veníte, exsultémus" it must be "Veníte, exsultémus Dómino, jubilémus Deo salutári nostro: præoccupémus fáciem ejus in confessióne, et in psalmis jubilémus ei." (pdf 247 "Psalmus Veníte exsultémus., pag. 1"; Cæremoniale n. 226).

## 2. The 648 changes by kind
| kind in table.tsv | right? | rubric or page |
|---|---|---|
| Invitatory | yes | above |
| Allelúia on antiphons | yes | § II; v1 p. 508, pdf 594 [img]: "addatur Allelúia. in fine Invitatoriorum, Antiphonarum, Responsoriorum et Versiculorum" |
| ℣℣. after the Hours with Allelúia | yes | § II |
| short responsories with double Allelúia | yes (Prime, Terce, Compline by rank and season) | v1 p. 153 |
| Compline antiphon of Ascension and Pentecost | yes | v1 p. 154, pdf 240 [img] |
| Compline words (12, 13, 19 June) | yes | |
| Compline of Our Lady, 4-12 April | **no**: the strophe "Quæsumus, Auctor ómnium" stands twice | v1 p. 1034, pdf 1120 [img] |
| strophe of the season or feast | yes at Prime to None; **no** at Matins 9, 10 April, Lauds 7-11 April, Vespers 9 April | v1 p. 1037, pdf 1123 [img] |
| pieces of the feast | yes but **24 April Matins and 25 June II Vespers** | pdf 1188, 1136, 1137 [img] |
| accent, stop or spelling (176) | yes but rows 191-192 (they hide the wrong change of 24 April); rows 201, 229-231, 297 are right Psalm changes, misfiled | |
| Memoria | yes but **11, 12, 15 May**; 5 May still lacks S. Pius | § XXXII, XXXIII; Ordos |
| other feast (14) | yes | § XXIV; Ordos 1884, 1890, 1913, 1916 |
| lessons of the feria (44) | yes | all Latin found in the book |
| Gospel at the Pretiosa | yes, all 95 | v1 p. 300, pdf 386 |
| Martyrology announcements of movable feasts | days right; wording not tested (the pages are not in our copy) | |
| blank line between strophes | yes | |

## 3. The days read whole
| day | right? | what is wrong |
|---|---|---|
| 28 March, Easter | no | Prime: "Dóminus vobíscum. Benedicámus Dómino" missing (also 29, 30 March), v1 p. 483, pdf 569 [img] |
| 5 April | no | Compline: strophe twice |
| 11 April | no | Lauds and Compline: strophe twice |
| 12 April | no | Compline: strophe twice |
| 18 April | yes | (English of the hymns of S. Joseph, C) |
| 25 April | no | Lesson iij: "tantæ sessiónis **prorsus** indígnum", v1 p. 1107, pdf 1193 [img] |
| 6 May, Ascension | no | Compline: "Quæsumus" must go, v1 p. 154, pdf 240 [img]; the eve lacks the Memoria of S. Pius |
| 16 May, Pentecost | no | Compline: "Quæsumus" must go; the Vigil has a Memoria too many |
| 23 May, Trinity | yes | |
| 27 May, Corpus Christi | yes | (Compline: "Deo grátias" twice, C); but 26 May Compline is still that of Paschal time, v2 p. 176, pdf 258 [img] |
| 4 June, Sacred Heart | **no** | II Vespers has the hymn of a Martyr; the page has "Quicúmque certum quæritis", v2 p. 388, pdf 470 [img]. Some small slips (C). All else, read on the images pdf 456-470 (457, 458, 461, 464 hold only Psalms 21-85), is right; after the fixes the note "Ex lectióne machinæ" may go. Much English in preparation |
| 13 June | yes | |
| 24 June | yes | piece by piece by machine, Psalms and II Vespers by eye |
| 29 June | yes | the same |

Found on other days, by tests over all 95: 17 June Vespers fifth Psalm 137, not 116 (v1 p. 1005, pdf 1091 [img]); 9 and 10 April Lauds without "María Mater grátiæ" and with the wrong doxology; 15 evenings with "allelúia" at the end of the Verse of the Responsory; Compline of 5-21 May.
Right on all days: calendar and transfers, psalms (but 24 April, 17 June), Preces, Quicúmque, Pretiosa, II Vespers of all feasts with an Office of their own (but 4, 17, 25 June). All 3474 different Latin lines were compared with the machine text of the two volumes: only "prorsus" was lost.

## 3a. English that says something else (live too)
- "Quæsumus, Auctor ómnium" = "Only sin can this destroy" and "Qui surrexísti a mórtuis" = "Father, unto thee we raise": scraps of a rhymed hymn, now at every Hour of Paschal time (the first in 41 lines of these days until now, in 241 lines with this delivery).
- "Gavísi sunt discípuli. Viso Dómino" = "Stay with us, O Lord. Because it is towards evening" (8 Lauds, 1 None).
- 3 April Vespers, "Ad cenam Agni", strophes 2-6 mixed from a rhymed version.
- Weight C: "Te Joseph", "Cælitum Joseph", "Te summa Déitas", the antiphon "Accínxit" (half its English missing).
My translations in fixes.tsv are my own (AI); an English of the site for the same Latin goes before them.

## 3b. The Martyrology at Prime (live too)
**26 May** has half a printed decree in the middle of the entry of S. John the Pope ("... tissimum Dominum Nostrum nec non Elogium ... CAI. CARD. A Pro"): a slip pasted on p. 110 of our copy, pdf 26 [img]. Take it out and mark the gap; what the slip hides may not be filled from memory. 9 June begins with the alphabet. Other margin notes and torn capitals are C.

## 4. The gap texts of gaps09 / revgaps: YES
45 keys compared line by line: the corrected Latin is in (12 April has the text of its own page 1041; 8 April lesson ij its title "Ex libro secúndo Dialogórum sancti Gregórii Papæ. Cap. 33."). The moved feasts carry them rightly (8, 16, 19 April). Three fall away rightly (16 April lesson j; S. Scholastica, 15 April; S. Agnes, 27 April). In about 16 pieces the English is the maker's own.

## Doubtful
- Order of 11 May Vespers: Ordo 1913 has the octave day before the Ascension; Ordo 1916 (5 June) has "Asc." first. I follow § XXXIII n. 1 and 1913.
- 30 June Lauds: the Memoria of S. Peter has the long ending though another follows.
- 307 English lines are still "in preparation" (the maker counts 285).

## Not checked
The English of lessons, chapters and prayers beyond tests for length and key words and spot reading; the wording of the movable feasts in the Martyrology and its pages for 2 April, 1 and 6 June; page images where no [img] stands; the pages in a browser; chant; tools.patch and the build; choir directions; days outside the list only by machine.
Working notes with all quotations: notes.txt.
