# reveng: second reading of the new English of both Offices (22 Dec 2026)

**State: finished.** All 1,522 rows are in `en_final.json` {part, i, la, la_book, en, kind, changed, why}; 46 corrections to English already on the site are in `site_en_fixes.json` {la, old, new, why, where, edit}.

## What was read
- Every AI line (1,199 in the final count) once in full beside its Latin (the corrected Latin where there is one); the hymns a second time. The rest of the prose was NOT read twice. The dates (Kalends, Nones, Ides) and years were compared by program.
- Published lines: all compared by program. 242 are word for word in the Douay-Rheims of the repository (bible/en) and stand at the right verse (Latin compared with bible/la); the other published ones are on the site, in the Missal's orations, or were compared with the Douay by hand. Read by eye: all that are not word for word in the Douay, the short ones that are, and 1 in 5 of the long ones.
- One reader, one reading of the prose: faults may remain. I missed 1/401 (Verus Dei Filius) on my own first reading and found it only on the second pass through the hymns; the prose had no such second pass.

## What was changed: 135 rows (en1 21, en2 20, en3 94)
In 129 the English is different. In 6 (3/1, 18, 83, 128, 176, 360) the words are the same and only the kind changed, from "AI" to "published".

| kind | rows |
|---|---|
| the Latin misunderstood or a word missed: 1/401 (Verus Dei Filius), 1/578 (ictum), 1/605, 1/472, 1/367 (atavus), 1/542 (sine causa), 2/46, 2/205, 2/255 (oratione), 2/245 | 10 |
| places and names: 1/125, 1/129 (Tagilde, Vizela, Amarante, Tamega), 1/244 (Bodon), 2/134, 2/185, 2/227, 2/266 (Ireland), 3/220 | 8 |
| Latin (or Greek) left in the English: 1/80 metrum, 1/516 Eulogia, 3/133 cornicularius, 3/184 mansionary | 4 |
| English not clear, not grammatical, or two forms for the same Latin | 23 |
| Scripture given from memory by en3: now compared, 3/22 and 3/24 mended by a word, all eight now "published"; 2/118 has the published English | 9 |
| side notes in brackets that the corrected Latin does not have taken out (3/56, 67, 132, 258, 335, 347); printed stars and one cross put back (2/43, 2/187, 3/26, 69, 196, 245, 314) | 13 |
| 1909 Martyrology of en3: colons and semicolons of the Latin pointing cut the subject from its verb ("Who, seized by ...; were first tormented"): commas now, words unchanged. For 68 rows this (or the spelling "baptized") is the only change | 83 |
(some rows are in two groups; the groups and the number 23 are my own sorting)

`la_book` is new for 12 rows of en1 (0, 80-82, 100, 166, 276, 468, 469, 532, 554, 649), made from en1/latin_doubts.tsv; the English follows it. **Rows with la_book must go in together with that Latin.**

## The hard places, settled
- **1/231 Ambrose, 26 Jan.**: the page (vol. 1, pdf 674) prints "resolúta": the English follows it and stays. (Other editions may have "resolutæ", with "naturæ": not looked up.)
- **1/516 "Eulogia mystica", 5 March**: S. Cyril's name for the Eucharist: "the mystical Eucharist".
- **1/644 encæniáre, 17 March**: stays, "he is said to keep its encænia": Augustine speaks of the word itself.
- **Eight Scripture lines of en3**: the Douay IS in the repository (bible/en). Six were right to the letter, two by a word.
- **Seven Tobias antiphons**: compared with Tobias 5-6: rightly adapted; they stay AI. Nothing open.

## The complaints about the site: all five are right
1. "the Lord's day" for Dominicum: the Lord's Supper.
2. "his niece" (Tharsilla): "his descendant"; and "great-great-grandfather" is not "atavus": "forefather".
3. "Beze" for Bobacensi: Bodon (La Val-Benois), diocese of Sisteron. The 1925 text itself has "Bodacensi" once; Butler (27 January) says S. Marius of Bodon is called "by mistake" S. Maurus. Seen on two web pages, not in a printed book.
4. The two antiphons of 6 November (Secus decursus; Sanctis qui in terra): new English.
5. B. Jane of Aza, 1909: Penafiel, and "at Caleruega" put in.

**Found besides:** the English of Iste Confessor (strophes 1, 3, 4, 5), Te Joseph celebrent (1, 5), Caelitum Joseph, Sit Patri Nato (S. Vincent) and Jesu tuis obediens is a splice of two translations and partly makes no sense ("above the stars to reign", "wast joined to the glorious / Wherewith we all thy glory greet"); it is live on many days. New English is in the file. "Scotia" for SS. Brigid, Fintan, Kieran is Ireland. The rest are twins of lines changed here.

## Open
- The printed side notes of the 1890 Martyrology ("whose ninth Master General he was", "otherwise Riez" ...) are nowhere on the site; the stars point to nothing. For the lead. The seven notes are kept in `why`.
- Misprints of the 1924 book in the Latin (3/78 "ir cubiculum", 3/167 "in et", 3/292 "Epicopatu") and 1/465: the English gives the right sense; the Latin is not mine.
- 1890 "Wintoniae in Gallia" (3/48) is left as printed. "Noviodunum" (2/269, 3/168) is "Noyon" as on the site; it may be Nyon or another place.
- "And the rest" (en1, en3) and "And so on" (en2) for "Et reliqua": the site has both, about half and half. The same for "writes/writeth" in the Martyrology and "Cordova/Cordoba". Not made uniform.
- 1/0 and 1/533 (Gregory, "published") have two stops and two words supplied; the same fault is on the site.

## Checks at the end (src/build.py)
1,522 rows in the order of the three work.json, `la` unchanged; no empty English; no line where the count of <br> <n> <h> <r> <c>, flags, V./R., *, +, cross differs from the Latin followed; no English equal to its Latin; the dates (Kalends, Nones, Ides) and the years compared by program: no difference left.

These are checks of form; they do not show that a translation is right.

## Not done
- Page images: only 1909 vol. 1 pdf 674 and 740 were looked at. The Latin of work.json and la_book was otherwise taken as given.
- The internet was used once, for the monastery "Bobacense" (two searches, two pages read); nothing else was looked up there.
- The 46 site corrections were written to the file only; nothing on the site was changed, and I did not read the rest of the site's English for other faults of the same kind.
