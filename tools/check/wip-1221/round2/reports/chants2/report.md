# chants2: chants from the Antiphonary of 1862 (22-23 Dec 2026)

## 1. Files on the site now: live_fix/
- live_fix.tsv: kind, file, what was wrong, page, pdf, note for the tie. doubts.tsv: what is not sure. gregobase_notes.tsv: 43 places where the older files have other notes than the page (notes left as they are). ask/: one file to decide.
- 1007 J files read again from the page (896 of 17-18 Dec, 111 of group 1). 602 need a change; 401 are right as they are. 3 texts had a stretch of ANOTHER chant: new files J1-134-0, J2-178-2, J2-296-0.
- 4 live files are a stretch out of a longer chant and have no chant of their own in the book (J1-422-6, J1-906-4, J2-305-4, J2-559-0), and one has a clef misprinted in the book (ask/J2-865-0): to decide.
- Faults found, files with each: syllable begun on another note 284 (689 syllables), word parted at a bar on the screen 214, bars 212 (strokes of the clef or of a natural sign read as a bar, double bars, bars put after the melisma), B sounding wrong 158 (672 notes, 666 of them now flat), syllables cut wrong 117 (68 of them only "allelúia"), notes 78 (136 missing, 85 too many of 102,793), words other than the book's 76, clef 22.
- A (words) 76 files, B (flat above the staff) 2 lines (1.224.4, 2.616.4), C (syllable inside a neume) in the 284.
- 31 older files (GregoBase): 125 B's were wrong in 24 files.
- Tests: exsurge's own pitch of all 85,778 notes of the changed files = the page; no open B (left.py: 0).
- 7187 (O sacrum convivium) is on the site already.

## 2. New chants: gabc/, sheets/, list.tsv, ties_ready_1..5.json
- 483 texts in 465 files, all from the Antiphonary of 1862 (117 / 117 / 110 / 114 / 25 texts). changed_since_v2.tsv: 139 files changed since the delivery of 14 h (35 of group 1: they are in live_fix/ too). Words, notes and syllables stay, but for one missing note (J2-453-11) in group 4.
- Taken back: J2-830-1 "Quando cæli movéndi" (a stretch of "Líbera me").
- Faults of the new pieces, all groups: A (words) 11 texts, B 0, C (syllable inside a neume) 17 pieces, D (flat at the line start on the wrong step) 13 files, double bars 115 lines, strokes of the clef read as bars 23 files, bars put too late 13 files, words parted at a bar 51 files.
- Tests: pitch of 48,040 notes = the page, no open B.
- doubtful.tsv: 17 doubtful, 5 where the book has no last allelúia, 17 hymns of several ranks read but not tied. not_in_book.tsv: 169 that stand in no page of 1862. site_text.tsv: 7 errors in the texts of the site.

## 3. The reader
- The network reads only heights from the space below the staff to the space above it, and loses notes at the ends of lines; a second reader by shape, the custos at the line end and the two scans of the Common find these.
- Its own figure on unseen lines of 1862: 99.86 % (from the training log, not measured again). In the live files 221 of 102,793 notes had been wrong (0.2 %). Other prints: not trained, not measured.
- Syllables: 98.1 % of the places right against GregoBase before the checks by eye.

## 4. Not done
- The shapes of the notes (tails, diamonds) for the switch: not begun.
- The sheets of groups 2-5 were looked at only where a test pointed.
- The syllables of the live files were looked at where the old and the new reading differ or the ink speaks against them, not note by note.
