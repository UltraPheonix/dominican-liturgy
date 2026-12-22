# en2: the English still missing, part 2 of 3 (20 March to 5 June 2027)

**Done: 454 of 454 lines** (429 of the 1909 Office, 25 of the 1954), about 24,000 Latin words. Written by one helper, 22 Dec 2026, in the order of the dates.

## Files
- `en.json`: list of {la, en, kind, src}, `la` exactly as in work.json and in the same order. The English carries the flags and labels of the Latin (⟦c⟧, `<r>℟.</r>`, `<r>Ant.</r>`, `<br>`, ` * `), as the site's own English column does. To file it in en24.json, take the label and flags off (en_in.dress() puts them on again).
- `latin_doubts.tsv`: 68 rows; line = place in work.json, from 0. "seen on the picture" says whether I looked at the page.
- `la_corrected.json`: for 44 lines, the site's Latin, the Latin as in the book, the English (key for whoever mends the Latin; "seen": false = not proved on the picture).

## Where the English comes from
| lines | |
|---|---|
| 65 | published: Scripture in the exact words of the Douay-Rheims (Challoner), one collect of the 1959 Missal, lines already filed as published |
| 136 | the site's own English for the same Latin, with other punctuation, spelling, Alleluia, "Tu autem", or divided differently (kind AI) |
| 70 | Douay-Rheims adapted where the Breviary changes the verse (kind AI; the verse is in src) |
| 45 | Martyrology of 1890: the English of the 1925 entries sentence by sentence, changed only where the Latin differs; new for the entries that 1925 has not |
| 138 | translated now: 1909 lessons of the Compassion, S. Gabriel, S. Joseph (Augustine), S. Vincent, S. Agnes, the Sacred Heart (Bernard); two hymns of the Sacred Heart, two of S. Gabriel; Constitutions, chapters 7-10; 1925 Martyrology; versicles and headings |

## How it was checked
1. A script compares every pair: number of `<br>`, star, Alleluia, "Tu autem", tags, length, Latin words left in the English. No difference left open.
2. Second pass: my own translations read again against the Latin (5 places changed). It is the same reader twice, not a second person.
3. The 65 published lines compared by script with the Douay-Rheims in bible/en.
4. Doubtful Latin looked at on the picture: 1890 pdf 1-3, 5, 7-9, 12, 13, 15, 17, 18, 22, 25-29; 1925 pdf 51, 52, 58, 66, 76, 82, 84; Breviary 1909 vol. 1 pdf 658, 662, 663, 760, 1095, 1234, vol. 2 pdf 463, 465.

## What matters most for the Latin (all in latin_doubts.tsv)
- **1909, 26 May, Prime**: the slip pasted in the Martyrology is read as text ("tissimum Dominum Nostrum ... CAI. CARD."). The clean page is 1890 p. 110-111 (pdf 25).
- **1909, 10 May, Prime**: S. Mamertus, a line is missing ("instítuit : quem ritum póstea universális Ecclésia recípiens").
- **1954, 30 May, Prime**: S. Angela Merici, a line is missing ("quæ fuit Institútrix Societátis Vírginum sanctæ Ursulæ, et ad").
  In these three the English gives the book's full text: put it in together with the Latin.
- **1909, 14 April, Prime**: the rank after S. Hermenegild is lost ("Festum Romæ"); printed Duplex, by hand Semiduplex. The English has no rank there. A note written by hand is in the text at the end.
- **1909, 8 May, Pretiosa**: "dicétes: Quis, puta," is "dicéntes: Quis, putas," in the book.
- Notes of the margin, golden numbers and signature lines stand in the text on 24, 30 March, 2, 12, 14, 15, 17 April, 4, 10, 28, 30 May, 1, 3 June; they are left out of the English.
- The 1909 Martyrology follows corrections written by hand in this one copy (Semiduplex on 9 April, Memoria on 27 April, "totum" struck out on 25 May and 3 June). I kept what the site has. Whether they belong to 1909 is a question for the lead.

## Not checked, open
- The 1890 pages for 23-27 March (the pdf begins at 28 March) and pdf 4, 6, 10, 14, 24, 30; "firmát sunt" on 23 May (Nones) not found in the book; rows marked "no" or "machine text only".
- I did not compare the rest of the Latin of these lines with the books.
- The site's own English that I took over (136 lines) I read only in part; it had its second pass before.
- `stemúsque` (4 June, lesson vj) is so on the page, where 1924 has "oremúsque": translated as printed, "and let us stand".
- "Scótia" (15 May, S. Brendan) is given as Scotland; the old Martyrology may mean Ireland.
- No one has read this English beside me; it stays marked AI.
