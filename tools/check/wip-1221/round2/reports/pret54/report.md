# pret54: the Gospel of the Pretiosa, 1954 Office (worktree /tmp/wt-pret, base v615 = 73c0446e, uncommitted)
## P1 (22 Dec 2026 - 13 Jan 2027): READY, 22 Dec 2026
Changed days (12): 2026-12-22, 23, 26, 27, 28, 29, 31; 2027-01-01, 02, 03, 06, 10. Kept (the Breviary's own page): 24, 25, 30 Dec, 5, 13 Jan. Kept (Rule): 4, 7, 8, 9, 11, 12 Jan.
New: tools/office/mart25/evangelia1925.json (11 Gospels, 12 entries, from the page images), tools/office/pretiosa54.py (DAYS limits it to P1), one line in tools/office/after.sh.
Two misprints of the Martyrology corrected with a note: p. 340 "circumcirerétur" -> circumciderétur (Brev. 1924 p. 319); p. 395 "et quidem prudéntes" -> quinque (struck by hand in the copy; Missale 1933 p. 669).
Left as printed: "nomen eius Jesus" (p. 340), "dixit illi. Beátus" and the like.
English: Douay-Rheims from data/r33 (Missal 1933) or the III Nocturn of the day, cut like the Latin; en_from in the json.
Checks: line diff against v615: 24 cells (12 Latin, 12 English), all the Pretiosa lesson; second run of pretiosa54.py and of after.sh 1954: nothing changes; en_in 1954: nothing; qc_office 1954 on the 23 days: the same 2 old faults as v615, none new;
check54's PRETIOSA rules: pass on all; office_page.py (1954, both widths) on the 12 days: 0 problems; the text of 22 Dec Prime read as the page shows it (the screenshot itself was half covered by the "What's new" window: the look not judged by eye); words compared with a second machine reading of the pages.
Not done: orank_rules54 (no engine change), 1909 pages in the browser (not touched).
Note: the bearing rubric "ad Evangelium stant" (665c) is missing on 31 Dec, 2, 3 Jan (heading "Evangelium", caerA's finding; posture.py, not mine).

## P2 (1 Nov 2026 - 31 Dec 2027): READY, 22 Dec 2026, tested on v619, then put on v620 (origin/main 9e05376e): the same Pretiosa rows letter for letter; uncommitted in /tmp/wt-pret
Files: tools/office/pretiosa54.py, tools/office/mart25/evangelia1925.json, 313 days of data/office. after.sh is unchanged (pretiosa54 already stands there, before posture.py).
Lists for the independent reader: list.tsv (361 days with a Gospel: date, feast, Gospel, first words, book and page, the day's entry, what stood there before, how checked, note), list_rule.tsv (59 days with the Rule).
Not finished in the old data, so not touched (all past): 8, 10, 22, 27, 28 Nov and 16 Dec 2026.

### What was wrong (against v619)
- 268 days carried "In princípio", the text for one who has not the day's Gospel at hand (Brev. p. 21, pdf 99): 36 in Nov-Dec 2026, 232 from 14 Jan 2027.
- 37 days began "Léctio sancti Evangélii ... Cap. n", many with "Et réliqua": the form of the Homily, not of the Pretiosa (Mart. p. 338): 4 in Dec 2026, 33 in 2027.
- 2 days had the feast's Gospel although Matins read another Homily: 26 Apr, 4 May 2027.
- 6 days: the figure 1 of the chapter read as "I", 11 as "II" (11 May: the English said "chapter 2"), and "In íllo témpore" (13 Jan), a misprint of p. 381.

### Days whose Gospel is not the feast's own, with the rule
Brev. p. 395 (pdf 473): "nisi aliquando occurrat legi Hom. alterius Evangelii quam festi ... tunc enim in Pretiósa legatur illud Evangelium quod lectum est in Matutinis"; Mart. p. 360 (pdf 197 L).
- 2027-02-12 SS. Septem Fundatorum Ordinis Servorum B. M. V.: Matthew 5, 43-44. the Homily of the feria; its own would be at Martyrologium p. 366 (pdf 200 L).
- 2027-02-15 B. Jordani Saxonis Conf. O. P.: Matthew 25, 31. the Homily of the feria; its own would be at Martyrologium p. 366 (pdf 200 L).
- 2027-02-16 B. Bernardi Scammacca Conf. O. P.: Matthew 21, 10. the Homily of the feria; its own would be at Martyrologium p. 366 (pdf 200 L).
- 2027-02-17 B. Reginaldi Conf. O. P.: Matthew 12, 38. the Homily of the feria; its own would be at Martyrologium p. 366 (pdf 200 L).
- 2027-02-19 B. Alvari Cordubensis Conf. O. P.: John 5, 1-2. the Homily of the feria; its own would be at Martyrologium p. 366 (pdf 200 L).
- 2027-02-23 S. Petri Damiani Ep., Conf. et Eccl. Doct.: Matthew 23, 1-3. the Homily of the feria; its own would be at Martyrologium p. 367 (pdf 200 R).
- 2027-02-25 B. Constantii a Fabriano Conf. O. P.: Luke 16, 19. the Homily of the feria; its own would be at Martyrologium p. 367 (pdf 200 R).
- 2027-03-01 B. Christophori a Mediolano Conf. O. P.: Luke 4, 23. the Homily of the feria; its own would be at Martyrologium p. 367 (pdf 200 R).
- 2027-03-02 B. Henrici Susonis Conf. O. P.: Matthew 18, 15. the Homily of the feria; its own would be at Martyrologium p. 367 (pdf 200 R).
- 2027-03-04 S. Casimiri Conf.: Luke 4, 38. the Homily of the feria; its own would be at Martyrologium p. 367 (pdf 200 R).
- 2027-03-06 B. Jordani a Pisis Conf. O. P.: John 8, 1-2. the Homily of the feria; its own would be at Martyrologium p. 367 (pdf 200 R).
- 2027-03-09 S. Franciscæ Romanæ Vid.: John 7, 14-15. the Homily of the feria; its own would be at Martyrologium p. 368 (pdf 201 L).
- 2027-03-10 B. Petri de Jeremia Conf. O. P.: John 9, 1-2. the Homily of the feria; its own would be at Martyrologium p. 368 (pdf 201 L).
- 2027-03-17 S. Patricii Ep. et Conf.: John 10, 22-23. the Homily of the feria; its own would be at Martyrologium p. 368 (pdf 201 L).
- 2027-03-20 B. Ambrosii Sansedonii Conf. O. P.: John 12, 10-11. the Homily of the feria; its own would be at Martyrologium p. 368 (pdf 201 L).
- 2027-04-26 BB. Dominici et Gregorii CC. O. P.: John 16, 5-6. the Homily of the Sunday; its own would be at Martyrologium p. 371 (pdf 202 R).
- 2027-05-04 S. Monicæ Vid.: Luke 11, 5-7. the Homily of the Rogations; its own would be at Martyrologium p. 372 (pdf 203 L).
- 2027-09-18 B. Joannis Massias Conf. O. P.: Luke 13, 6. the Homily of the feria; its own would be at Martyrologium p. 385 (pdf 209 R).
Witness: Ordo 1944, 24 Jan., 2 May (S. Athanasius, whose own Gospel the Breviary prints, p. 1256, pdf 1334, yields to the Sunday's), 17 May, 3 and 15 July, 9 Aug., 20 and 23 Sept., 30 Oct., 14 Nov., 20 Dec.

### Decisions to be looked at
1. 22 Nov, S. Cæcilia: I did NOT take "thesáuro", as the order suggested. Her own page (Brev. p. 1803, pdf 1879, image) names for Matins "Homilia in Evangelium Símile erit regnum cælórum decem virgínibus ... pag. 114*", and the Martyrologium p. 391 the same Gospel. So "quod lectum est in Matutinis" is "decem virgínibus", and the site's Matins are wrong (lessons vii-ix now from p. 107*, must be p. 114*). For the 1954 fixer; until then Matins and Pretiosa differ on that day.
2. 3 Sept, S. Pius X, and 19 Jan, S. Margaret of Hungary: the Gospel their page in the Breviary of 1962 prints under "Ad Pretiosa" (pars altera p. 736, pdf 403; pars prior p. 871, pdf 479), by Joseph's ruling for feasts added after 1924. Matins there have the Homily of the Common, 1962 having none.
3. Sacred Heart (4, 7, 8, 11 June): the Gospel of the Office the site has (1962, p. 62, pdf 66), not that of the Martyrologium of 1925 (p. 359 "Sicut diléxit me Pater", the older Office). Most Pure Heart of Mary (5 June): text of 1909 (vol. 2 p. 392, pdf 474), as the whole Office of that day, whose 1924 supplement we do not have. Christ the King: Brev. 1924, supplement p. 12 (pdf 2142). In these four the Nocturn's words are used: no book we have prints a Pretiosa Gospel for them.
4. 27 Apr, B. Hosanna: not in the Martyrologium of 1925; the Gospel of the Common of a Virgin (Brev. p. 114*, pdf 2014).
5. 24 Nov, S. John of the Cross: in the copy "Sint lumbi" is struck out by hand and "Vos estis sal terræ" written above (Doctor since 1926). The site's Matins read "Sint lumbi" (Brev. p. 1809, pdf 1885), so the Pretiosa follows. If the Office of a Doctor is due in 1954, both change.

### Waiting for Matins (the place is marked in list.tsv)
20 Jan, 28 July, 18 Aug, 7 Oct, 3 Nov 2027: § VII (p. [20]) orders the Homily of a displaced Sunday on these days (rub54 no. 7; the fixer has it). The site does not read it yet, so the Pretiosa has the feast's own. The pass reads Matins afresh at every run and changes the Gospel by itself (tried on 3 Nov in a copy). 26 Aug and 12 Oct are ferias: the Rule stays even then (Ordo 1944, 25 Oct.: "Hom. Dom. ... In Pret. de Regula"). For 3 Nov I count the resumed Sunday as III after the octave of the Epiphany (7 Nov is IV on the site); rub54 writes IV: to be settled. 3 and 16 Nov 2026 (past): not worked out.
18 Sept (rub54 no. 8): the Ember Gospel is right already, whichever Nocturn it stands in.

### For Joseph
7-9, 11, 12 Jan: the Breviary says "Legendum est de Regula" (p. 362, pdf 440), and counts the octave of the Epiphany among the simple ones (general rubrics, De Octavis, n. 4). The Ordo of 1944 calls it solemnissima and has "In Pret. Ev. festi". The Breviary is kept.

### Misprints of the Martyrologium corrected, each with a note and the page of the right form (evangelia1925.json, note)
26 places in 24 Gospels, 4 of them headings that name the wrong Evangelist (pp. 339, 371, 372, 383). Kept as printed: "decem minas" (p. 395; the Missal has "mnas"), "Cáipha", "Sálome", "eius".

### How the 187 Gospels and 398 entries were checked
First reading from the page images; then every word against a separate machine reading of the same pages, every difference seen again enlarged; beginning and end of each against heading and "Tu autem"; every word and accent against the Vulgate, which found five misprints more (puérum, fuérat, constituérat, potius, Infirmos). All cross-references of the book lead to the Gospel and page they name. The 25 texts kept from the Breviary, and the 7 it prints that were added, compared with their images.
The English is the Douay-Rheims from the project's own bible/ folder, cut as the Latin; only the openings the Latin adds ("At that time: Jesus said to his disciples") are worded by me, as the III Nocturns of the site have them.

### Gate (22 Dec 2026, on the final files)
- Line diff against v619: 313 days, 313 Latin and 308 English cells, all the one row of the Pretiosa lesson; its directions (Cær. n. 665) are the same.
- Second run of the pass and of the whole after.sh 1954 with the new posture.py, and en_in: nothing changes. Shuffled file order with another hash seed: byte-identical.
- check54, PRETIOSA rules, 420 days: pass on all 414 days in question; the only failures are the six old unfinished past days named above. orank_rules54.js: 0 failures. qc_office 1954: the same two old kinds of fault as v619, none new.
- Browser: Prime of all 313 changed days at 390 and 1300 px: heading and whole text in Latin and English there, "In princípio" and its rubric gone, no page error, no sideways scroll: 0 problems. office_page.py (1954) on 16 of the days, all Hours, both widths: 0 problems.
- Not done: a second person's reading against the pages; the 6 unfinished past days; the Matins faults named above (not mine).
