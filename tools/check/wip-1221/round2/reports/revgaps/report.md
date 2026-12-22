# revgaps: second reading of gaps09 (1909 Office), 22 Dec 2026
Read against the page images of Breviarium O.P. 1909, vol. 1 and 2; rules: its general rubrics (§ VI, X, XVII, XXI, XXII, XXIV n. 9, 10, 13, 17, XXV) and Mutanda et addenda (looked at in both volumes: touches none of these pieces). Ordos 1884, 1890, 1913, 1916 only to see a rule applied. Nothing of 1924.

## Files
- `verdict.tsv`: 91 rows, in the order of the dates: 82 yes, 9 no.
- `corrections.json`: 12 pieces in the form of fills_r3.json (plus a field `en` = whose English): 2 for the octave day of the Annunciation, 10 for S. Joachim.
- `dead_corrections.json`: 22 rows of defunctorum09.json to replace (16 for the English alone); `defunctorum09_corrected.json`: the whole Office with them put in.
- `live_errors.md`: the faults of the live site, with page and quotation. `live_pieces.json`: 17 pieces for them, ready.

## 1. The pieces
**Not one Latin word of the 91 is misread.** Each was compared with the image, and by program with the machine text of the page; every difference was a slip of the machine. The nine "no" are right texts on a wrong day:
- 22 August (7 pieces): the day is S. Joachim, § XXIV n. 9. The maker did not see this rule; r09a has it in his code.
- 12 April (2 pieces): the octave day of the Annunciation, § XXIV n. 10; its page (1041) prints the same homily with "Pastor". r09a has it right.
Day changed by r09a's calendar: S. Scholastica (now 8 April), B. Nicholas, B. Alvarus: the pieces go by feast and follow; piece 10 (lesson j of 16 April) falls away; piece 25 (27 April) finds no place.
One piece needs a note on the page: p. 343 "enin" corrected to "enim" (22 August; not used in 2027).
English: faithful; the prayers of S. Vincent and S. Catherine (pieces 6, 34-38) are older English of the site with "You/Your" among thee/thou, left as filed.

## 2. Office of the Dead
Texts, order and rubrics right: pp. 174*-193* (pdf 1480-1499) read whole, all 25 psalms and canticles too (these also by program). Corrected: two small slips of Latin ("magníficas", a comma), the rubric "Hic non dicitur Réquiem." left out three times, and the English of 18 rows, some plainly wrong (row 31 gave another verse, row 42 a rhyme).
- Prayers, the same three for all four days: Deus indulgentiárum; Deus véniæ; Fidélium ("IN OMNI ANNIVERSARIO", pp. 178*, 192*; Ordo 1916, 4 Feb.). One conclusion, at the last.
- No antiphon is doubled: each is printed once, after its psalm.
- Left out: Pater and Credo before, Deus in adjutórium, Veníte, hymn, blessings, titles, Tu autem, Glória Patri (Réquiem instead, but not after Ps. 62, 148, 149), Benedicámus, Fidélium. **Dóminus vobíscum is said before the prayers** and left out only after them.
- Days in 2027: 4 February, 12 July, **6 September**, 10 November.
- Prime of these days lacks the announcement and De profúndis (pp. xxxiv, 27): live_errors.md no. 6.

## 3. The maker's claims
4 July, 11 August, 2 November, 6 December: all right. 22 August: the blessings and the choice of the xij. Sunday are right for that Office, but it is not the Office of the day. r09a's build (state of 12:59) has none of the five in its days yet; for 22 August the rule is already in his code.

## Open, doubtful, not checked
- Where lesson v is divided (S. Scholastica, BB. Nicholas, Alvarus) the book does not say; taken as the maker has it.
- "compegisti" (Job 10, lesson iij of the Dead): the scan shows a dot, not an accent; left as printed.
- Dóminus vobíscum / Dómine exáudi for a priest or not, in the Office of the Dead: put as at the other Hours (p. 291); 2 November has it plain. For the lead to decide.
- S. Joachim: the book prints no Gospel "Ad Pretiosa"; I gave that of Matins by p. 300. I did not build his other parts (Common, Memoriæ).
- The choir directions with ⟨numbers⟩ of the Cæremoniale in the Office of the Dead: not compared with the Cæremoniale.
- The English of the psalms; the pages in a browser; the 10 gaps of 2026; the rest of the days named, beyond the places listed.
