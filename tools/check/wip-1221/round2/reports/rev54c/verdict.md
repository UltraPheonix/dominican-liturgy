# Second reading of D2p2b (124 days) and D2p2c (38 days), 1954 Office, 22 Dec. 2026 (rev54c)
Compared with main 452ca17f (office data as 788e8e0a). Every correction with its page: fixes.tsv (A = before it goes live; B = English or small, better with it; C = cosmetic; OUTSIDE = same fault on days not in this delivery).

## Verdict
- **D2p2b: YES, after the A rows of fixes.tsv.** The other days as they are.
- **D2p2c: YES, after one row:** 24 March, Vespers, the first rubric of p. 536 "Non fiant Prostrationes." is still missing (the two others of that page were added; it is not in rubrics_not_given.tsv either).
- The Office of the Dead does not show until js/office.js has its line, and posture.py must pass over 'Defunctorum' before the next after.sh, or its general choir notes come back. Neither is on main. Somebody must open it in a browser after that.

## What I found wrong (A)
1. Iste Conféssor, day not the natalis: two Saints missed by his own measure, because their lessons give the date in ordinal words: **B. Mark of Modena, 23 Sept.** (died 21 Sept., p. 1625) and **B. James de Benefactis, 26 Nov.** (died 19 Nov., p. 1815). Vespers of 22 Sept., Matins of 23 Sept., Matins and Vespers of 26 Nov.
2. **3 Nov., lesson iv: a step back.** Live has "Episcopátu"; the delivery puts the misprint "Epicopátu" (p. 1751) back, without a note, and it is not in the table.
3. **16 Sept., lesson iv** (old): the source of lesson v "(Ex S. Gregorio Naz. et S. Hieronymo)" stands also at the end of lesson iv, before "Tu autem".
4. **Titles left out** (old): "De Isaía Prophéta" on 5 and 12 Dec. (pp. 220, 228); "Incípiunt Cántica Canticórum" on 8, 24 Sept., 22 Dec. (pp. 1573, 4*). Outside this delivery: 22 Dec. 2026, 16 July, 1, 5, 22 Aug.
5. **Office of the Dead**: "quæsumus" for "Quæsumus" (p. 150*); three English lines that do not say what the Latin says: Placébo ("I will walk before" = I will please), ne despícias ("forsake not" = despise not), calamitátis et misériæ ("wasteness and desolation").

## 1. The points of the first reader
Peccávi, cujúsvis, 3 Dec. lesson iij, 18 Sept. and 5 Nov. (hymn), 6 Aug. Assúmpsit (already live), "Iste V. dicatur ...", "Immediate sequitur": all done and right, seen on the pages. Of his English remarks on the Dead the five he named are done; others of the same kind remain (B rows).

## 2. The tables, row by row
- Every difference between main and the two folders belongs to a row, but no. 2 above. All ids and psalm references resolve. 73 new Latin lines compared with the machine text, the doubtful ones seen on the image: nothing but no. 2.
- Read on the image: pp. 126, 210, 218, 220, 223, 228, 234-235, 240, 247, 414-415, 457-459, 532, 536, 651, 836, 858, 877-878, 913-915, 975, 980, 991-992, 995, 1126, 1134, 1142, 1242, 1399, 1424, 1447, 1454, 1573, 1597, 1599, 1609-1611, 1616, 1625, 1627, 1731, 1748, 1751, 1755, 1790, 1803-1804, 1807, 1815, 4*, 75*, 92*, 123*, 146*-164*, 169*, Mutanda (pdf 2129). The changes are what these pages order, on the right days.
- The dates of the eight Confessors in D2p2c (25 Feb., 6 March, 3, 13, 24, 28 July) and of 18 Sept., 5 Nov. are right. 13 July: the hymn is right, but the citation quotes the Martyrology's words about S. Bonaventure. 25 Feb.: page 1126, not 1124.
- S. Francis Xavier, Totum Duplex, with the psalms and the I Nocturn of the feria: right (§ XII nn. 4-5).
- Citations 57, 58, 64: form only.
- New places "English in preparation": 23 Nov. (2 lessons and a title), 3 Dec. (3 lessons), 13 Dec. (2 lessons): Habacuc 1, Isaias 6 and 33. To be filled from the Douay.

## 3. The Office of the Dead, line by line (pp. 146*-164*, every page image)
The four days are the same, 64 pieces. Latin right but for "Quæsumus". Psalms, canticles, antiphons, versicles, nine lessons, nine responsories with their repetitions, the prayers, all rubrics of the pages: nothing left out. The Canticle of Ezechias has "et in tálibus" (right, p. 102 and 587; p. 163* misprints "et tálibus"): add a note.
Two English texts for one Latin (Deus, véniæ) stand in the same section; take the exact one. In the Pretiosa of 6 Sept. and 10 Nov. the English prayer was changed for a weaker one ("Lord of mercies", "Your"): keep the live text.
Owner's decision, still open: antiphons whole before and after each psalm, though the page prints them after it and names no rite.

## 4. Thirteen whole days
16 Sept. (Simplex), 2 Oct. (Totum Duplex), 8 Oct., 4 Nov., 29 Dec. (Duplex), 12 Oct., 10 Nov. (feria), 27 Oct., 10 Dec. (within octaves), 14 Nov. (Sunday), 5 Dec. (Advent Sunday), 17 Dec. (Ember Friday), 26 Dec. (S. Stephen). Rank, psalms, lessons, responsories, chapter, hymns, Memoriae and their order against §§ VII, VIII, XII, XXXII, the II Tabella and the Ordo of 1944; by program, every text begins on the page it cites. Right, but for nos. 3 and 4.
Besides: titles and Memoriae of all 122 days (Lauds and both Vespers) looked through against § XXXII and the Table: nothing wrong.
10 Nov.: lessons Daniel 8 are from the book of 1909, because pp. 868-869 are missing in the scan of 1924; the citation says so.

## 5. Open
- B. Reginald, 17 Feb.: his lesson says he died "circa inítium mensis Februárii" (p. 1112, machine text). By the same measure the short hymn on 16 Feb. (Vespers) and 17 Feb. Not in this delivery.
- pp. 459, 532: "Ordo hujus Feriæ servetur ...", "Prædicta vero tria Capitula ..." stand on no day; they are in his list of about 900.

## 6. Not checked
No page opened in a browser. check54, orank_rules54 and the rebuilds not run again; tools_js.patch not read (it applies cleanly to main). Lesson texts that did not change: not read word by word on the image. English: only the changed lines and the Office of the Dead. Martyrology texts, and the feasts from books after 1924 (3 Sept., 31 Oct.), not read against their sources.
