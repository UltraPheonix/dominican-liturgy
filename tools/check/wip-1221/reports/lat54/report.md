# lat54: Latin of the 1954 Office (b24a days), report of 21 Dec 2026

Done: collected every distinct Latin line of the 420 b24a days (17,226 lines, 322,943 places; 3,727 lines have no cited page: Martyrology and the like).
Aligned 13,499 lines with the pages they cite in both readings (raw + Vision), word by word. Vision drops accents, so it was used for letters, and for
accents only where it shows them. Used the Mac's earlier eye pass (zoomcheck/zoomsettled/eyecheck_breviarium_1924: 14,348 doubts, 3,507 still unsettled):
kept the 1,575 on pages the site cites, kept those whose word is still on the site in the unsettled form, sorted by what Vision and Tesseract say,
and looked at the eye-sheet crops (about 270 words). Then a scan of every line-end hyphen in the Vision reading against the site (37 candidates, 20 viewed).
Result: 28 findings in errors.json (27 CONFIRMED on the page image, 1 SUSPECTED). Pattern: words split at a line end in the book lose an accent
or are split/joined wrongly on the site ("Non-/dum" > "Non dum", "dicán-/tur" > "dicantur", "Bene-/díctus" > "Benedictus", "in-/númera" > "in número").
Other findings are accents lost where the reading gave "pietáti"-type slips.

Not done: psalms and canticles by reference (data/office/psalter) not compared with the 1924 psalter; Martyrology (3,727 lines) not compared with /tmp/m25 except one stray stop;
texts from 1909/1962 not compared; of the 3,507 doubts only those on cited pages (1,575) were sorted, about 270 seen on the crops, the rest are noise
(Vision cut capitals) by the filter but were not all looked at; the 17 remaining line-end hyphen candidates were not viewed (list in w/hy_items.json);
no check of "lessons missing beginning or end", wrong saint's name in Commons, numerals (none found), doubled words (only "Deus Deus meus", legitimate), glued words (none), ae/oe (the "quae" of Esther lessons, pdf 911-926, is printed so).
Files: w/ (scripts, lines.json, res2.pkl, rows, composites).

## Addendum (follow-up round)
- gratiárum and adolescéntia reclassified C: misprints of the book, not site errors.
- Psalter: 293 refs / 3,435 verses aligned; 466 raw-reading diffs, nearly all misreads of the printed dagger or slips already corrected on the site. Image dagger detector too noisy (47 of 263 blocks agree), so dagger and asterisk positions were NOT confirmed on the page images.
- Not done: Martyrology 1925 read-through, rest of the 1,575 doubts, 17 hyphen candidates, lessons ends, Commons N., 1909/1962 pieces.

## Addendum 2 (Martyrology, hyphens, doubts, names)
- Martyrology of 1925 at Prima: 426 days, 84,875 words compared with the second reading (days.json): site agrees except known items; closing formula and added-feast lines are site additions. Entries with no accents (14 Dec 2026 etc.) are typed paste-ins in the book (checked pdf 177).
- New faults: IIn (drop-cap doubled) on 2027-04-21 (pdf 64, seen), 2027-10-05 (pdf 145), 2027-10-17 (pdf 150, seen). Known: 2026-12-27, 2027-12-27.
- Hyphen candidates: all 37 now viewed or settled; new: triúmphatóri (C, double accent in book). Others (léctio, vénditē, Benedíctus es) fine or already listed.
- Doubts: 1,575 triaged: 1,085 agree (dots form in site, Vision same), 366 drop-cap noise, 123 read by hand-list; flúvius (pdf 1989) confirmed on image. Not viewed one by one: the other ~120.
- Commons names: 5,687 orations checked; every saint's name matches the day or the next day's commemoration. No N. left anywhere. No long line lacks a start or an end.
