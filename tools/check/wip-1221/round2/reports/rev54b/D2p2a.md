# Review of D2p2a (100 day files, June-August 2027 with 10, 26 Feb., 15, 22-24 March, 17, 18 April)
Independent review, from the page images of the Breviarium S.O.P. 1924. Base: main d8be0e71 (data/office and js/orank.js unchanged on main since).

## Verdict
YES for every day group. No correction must be made before it goes live. One optional note (4 July, Prime), two cosmetic remarks.

| Group | Verdict |
|---|---|
| 10 Feb.; 22, 23, 24 March (Preces, one "Oremus") | yes |
| 26 Feb., 15 March (rubric in one piece) | yes |
| 17, 18 April; 4 July (Mutanda, pdf 2129) | yes |
| June | yes |
| July | yes |
| August | yes |
| tools_js.patch (js/orank.js) | yes; it is ahead of the data on 7 Nov. 2027 only (second portion) |

## 1. Line by line, live against delivery
- Every difference belongs to a line of the table. Every line of the table that concerns these days has its difference, but one: 12 July, "Defunctorum", is in the table and NOT in this delivery. The maker says so (it comes with the second portion).
- Counts: "laudamus" 82 days; "Luc. 1" 92 days (the table says 91; on 24 June the reference of the canticle changes too). No header changed, no id missing.
- check54.py on the 100 days: no new error or warning. orank_rules54.js: 0 failures. Engine old/new, 17 Dec. 2026 - 31 Dec. 2027: different on 10 Feb., 22, 23, 24 March, 17, 18 April, 4 July, 7 Nov. only. It is loaded by office.html alone, for the 1954 Office alone. The day files of the 1924 text print their rows as they stand, so the Preces cannot come twice at Prime.

## 2. The kinds of change, on the image
- Preces: p. 457-458 (pdf 535-536); p. 531 (pdf 609) "Deinde dicantur Preces... Preces quae Feria II in Psalterio"; p. 536 (pdf 614) Wednesday Vespers "Non dicantur Preces... Non fiat aliqua Memoria", Compline "absque Prostrationibus et absque Precibus... Non dicatur Salve Regina": right.
- "Oremus" once: p. 534 (pdf 612) "Et ne nos. Dominus vobiscum. / Oremus - Oratio / Tua nos misericordia Deus"; p. 536: right.
- Rubric in one piece: p. 90 (pdf 168): right.
- Mutanda, pdf 2129: Our Lady and the Cross on Sundays within solemn octaves ("deleas verba: exceptis Dominicis infra Octavas Solemnes"); the Creed ("diei Octavae Solemnis pro Octavae Solemnis"): right on 17, 18 April and 4 July. Every Sunday of June-August looked at: the Creed stands on 20, 27 June, 4 July; on the others a Totum Duplex or Duplex is commemorated or celebrated. The Ordo of 1944 has no case that proves it, so it rests on the Mutanda alone.
- The Creed, 4 July: read against pp. 28-29 (pdf 106-107): the same, word for word.
- 9 June (1 Reg. 3), 26 June (1 Reg. 20): p. 961 (pdf 1035) lessons of the current Scripture; p. 751 (pdf 831) "Puer autem Samuel...": right.
- 8, 10 June, 24 July Vespers; 13 June R. ix (p. 749, pdf 829); 24 June Benedictus (p. 1354, pdf 1430): right.
- Homilies of the impeded Sundays, 28 July, 18, 26 Aug. (pp. 894-895, 900-902, pdf 980 seen): right.
- 6 Aug. lesson vij (p. 1488, pdf 1564) "In illo tempore: Assumpsit Jesus Petrum": right.
- 7, 9 Aug. versicle (p. 1477, pdf 1553); 18 Aug. (p. 1517, pdf 1593): right.
- 16 Aug. Vespers of S. Joachim, Memoria of S. Hyacinth: § XXVIII n. 1 b (pdf 51) "Major solemnitas, scilicet si Festum celebretur cum feriatione"; the list of Festa feriata (pdf 55) has "Festum S. Joachim, Patris B. Mariae Virg."; S. Hyacinth is not in it: right. The Ordo of 1944 has it otherwise ("Vesp. seq.") only because it is of the Polish Province, where S. Hyacinth is "1. cl. cum oct. solemni".

## 3. The days as a whole
Titles, lessons, responsories, antiphons, psalms of Vespers, Memoriae of every day 1 June - 31 Aug. looked through, and all Latin lines compared by program with the machine text of the book: no wrong word found.

## 4. Remarks (none stops the delivery)
1. 4 July, Prime, full rubrics: above the Creed stands the rubric of the Psalter, p. 28, "nec Memoria Totius Duplicis, vel Duplicis, vel Octavae Solemnis occurrit". It is as printed, but on this day it seems to forbid what follows. Suggest a short note: Mutanda, § XXXIX: "diei Octavae Solemnis". The same for 7 Nov.
2. 28 June, Lauds (old): heading "Memoria S. Joannis"; the other days "Memoria Nativitatis S. Joannis Baptistae".
3. 16 Aug. and others (old), English: "Lord, Thou deliverest unto me five talents behold, ..." wants a stop after "talents".

## 5. Not checked
- No page opened in a browser. The maker did not open 70 of these days either (only "laudamus", "Luc. 1", citations changed there).
- The offices taken from books after 1924 (Sacred Heart 4 June, Pure Heart 5 June, Immaculate Heart 22 Aug.): not read against their sources; they do not change here except in the common points.
- Pages 763, 790-791 (responsories) not opened on the image; compared with the machine text only.
- English: only the changed lines.

## 6. Two slips of mine
A scratch file outside my folder (removed), and `git fetch` run in /tmp/wt-push2 (remote refs only; no file changed).
