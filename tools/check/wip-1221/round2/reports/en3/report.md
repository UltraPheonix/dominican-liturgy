# en3: the English still missing in both Offices, 5 June to 25 December 2027

**State: finished.** All 366 lines of work.json (264 of the 1909 Office, 102 of the 1954 Office, 23,779 Latin words) have their English. Nothing outside /tmp/qc/out/en3/ was changed.

## Files

- `en.json`: 366 entries {la, en, kind, src}, in the order of work.json, `la` letter for letter as there. Two keys more, where needed:
  - `la_book` (119 entries): the same line with the Latin corrected to the book. The English always follows this text, not the damaged one.
  - `split_before` (5 entries: 187, 281, 327, 353, 356): the site has run two entries of the 1925 Martyrology into one line; the value is the words with which the second begins. The English is in the same order and cut easily at the same place.
- `latin_doubts.tsv`: 152 rows on 144 lines (line number in work.json, office, day, hour, what the site has, what the book has, where, note).

## Counts

| | lines |
|---|---|
| translated by me (AI) | 237 |
| English already on the site for the same Latin, taken over (44 published, 63 AI) | 107 |
| Tobias antiphons, the Douay-Rheims adapted to the words of the Breviary, from memory (AI) | 7 |
| Scripture, Douay-Rheims, the same words stand on the site already (published) | 7 |
| Scripture, Douay-Rheims, given from memory (marked AI until compared) | 8 |
| **total: published 51, AI 315** | **366** |

## How it was checked

1. Machine: `la` equal to work.json and in its order; the same number of <r>, <n>, <h>, <c>, <br> and flags in Latin and English in every line (one exception, line 21, below); no Latin words left in the English; length of the English against the Latin.
2. Second pass: every translation of mine read once more against its Latin, sentence by sentence. Two corrections came of it (66: "nobilíssimi" belongs to both martyrs; 75: tone of the 1954 Office).
3. The headings read a second time as a list. The 89 lines taken over from the site unchanged were compared by machine with the Latin they stand under on the site: no difference but spelling, misreadings (all in latin_doubts.tsv or "C" of a drop capital) and where a lesson ends (one more place to look at: the 1954 Office, Matins of 2027-10-02, has "Ad præséntem esse dúbitas" where the 1909, line 203, has "An"; not looked at on the page); their English itself was not judged again.

## Damaged entries of the 1909 Martyrology (for whoever repairs the Latin)

The site's Latin is broken or mixed with the slips pasted into the copy; the English is that of the whole right entry in the book of 1890. **The English must go in together with the corrected Latin**, else the two do not agree.

| read at Prime of | entry | line |
|---|---|---|
| 2027-06-19 | 20 June | 32 |
| 2027-07-05 | 6 July | 54 |
| 2027-07-11 | 12 July | 65 |
| 2027-10-05 | 6 October | 233 |
| 2027-11-05 (and 2026-11-05) | 6 November | 295 |
| 2027-12-01 (and 2026-12-01) | 2 December | 345 |
| 2027-12-02 | 3 December | 347 |

The right Latin is in `la_book`. It comes from /tmp/qc/out/lat09/mart_fixes.json with these small errors of that file put right after the page: 06-20 noluísset, Híspali; 07-06 veneratióne; 10-06 "cujus exémplo" (not "témplo"); 11-06 "clavo cápite confósso" (not "conféssus") and three accents; 12-02 "Tróade in Phrygia" (two words left out); the closing cross of 20 June, 6 July and 12 July.

Line 21 (10 June): letters of the moon table stand in front of the entry; they are not in the English.

## Misprints of the books themselves

- 1924, to be corrected only with a note: 78 "et ir cubículum" (in), 128 "sortem" (fortem), 167 "in et triumphávit" (in te), 292 "Epicopátu" (Episcopátu). The English gives the right sense.
- 1909: 365 "Ex Patri Patris" (the book's own Errata: Ex Patre Patris).
- 1890 Martyrology, left as printed in Latin and English, for Joseph to decide: 48 Winchester "in Gállia", 92 "Constantíno" (for Constántio), 238 "beáti Antoníni Abbátis" (for Antónii), 35 "Trúcius" (1925: Túrcius).
- Typewritten slips in the copy of the 1925 Martyrology (mostly without accents): 76, 77, 86, 131, 152, 194, 209, 240, 316, 326, 355. 131 (S. Pius X) is of 1954 or later and has "integritáte" where the sense asks for "integritátis"; 76 and 77 speak of what was done in 1959.

## Margin notes and crosses

In the 1890 Martyrology a star refers to a note in the margin. Where the reader ran the note into the text, the English has it in brackets at its place, or leaves the star out when there is no note to give (26, 54, 56, 67, 69, 132, 196, 245, 258, 314, 335, 345, 347). A closing cross which the book has and the site has lost is in the English and in `la_book` (26, 32, 54, 65, 95, 112, 115, 116, 155, 182, 236, 318, 344, 347).

## English already on the site that is wrong

- 1909, 6 November, Matins, antiphon "Secus decúrsus aquárum" ("in His Law do they meditate day and night") and antiphon "Sanctis, qui in terra sunt ejus" ("Thou hast made all my counsels admirable"): neither says what the Latin says. New English in lines 171 and 176.
- 1909, Prime of 2027-08-01 (2 August, B. Jane of Aza): "At Caleruega in Spain" stands for Rupefidéli (Peñafiel), and Calarógæ, "at Caleruega", is left out. Right in line 114.
- The published English of the collects says "You" and "Your"; I left it so.

## Open, not checked

- Eight Scripture lines are the Douay-Rheims from memory; there is no Douay on the machine: 1 (1 Kings 3:9), 18 (1 Kings 1:20-22), 22 (1 Kings 3:14-16), 24 (1 Kings 4:1-2), 83 (Ps 44:5), 128 (Wisdom 10:5-7), 176 (Ps 15:3), 360 (Isaias 16:1). To be compared with a printed text; until then they are marked AI. The seven Tobias antiphons (264-268, 272, 273) are adapted from the Douay, also from memory, and marked AI.
- Doubts not compared with the page say so in the row ("not looked at"): mostly a missing full stop or accent.
- A few place names of the Martyrology are given in the usual modern form (for instance Nimociénsis: Nimosia, 262; Ursoniánum left in Latin, 262).
- No second reader has gone over the English.
