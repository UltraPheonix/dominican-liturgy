# English checker report (21 Dec 2026)
Details with exact places: /tmp/qc/out/english/errors.json (scripts in the same folder: load.py, collect.py, chk*.py, cases.py ...).
Line pairing in js/office.js: cell() -> roles() -> equal-length lines go side by side (pairRow); unequal go in two columns. Checked in all 16 role states.

## Passed
- 0 pairs of unequal line count in 1909; 12 in 1954, all on the known past days (11-08, 11-10, 11-22, 11-27, 11-28, 12-16).
- Flags (c a s l n f), line kinds, psalm verse numbers, Ant./℣/℟ signs: same in both columns everywhere (only drop-cap <c> markup differs, cosmetic).
- Martyrology date line (Roman date + moon): Latin date = next day on all 426 days, English = Latin on all, moon numbers equal (only the 6 known old days differ in form).
- No empty English cell; no English cell with its own Latin accented text apart from place names; no "same Latin, different English" or "same English, different Latin" at cell level except 12-16 (known).
- No unfilled "N." in 1954.
## Findings: see final message and errors.json
## Not done
- Full read of every pair of 21 Dec-13 Jan (about 1M characters); done by script (length ratio, lexicon overlap, Alleluia, numbers) plus reading of all flagged lines.
- Long lessons/homilies: beginning/end/length only (ratio 0.9-1.2 in all window lessons); not read word by word.
- Psalter English wording against the Latin was not read; only verse numbers, line counts, asterisks and length ratios.
- Page images of the books not consulted (this checks Latin against English, not against the book).

# SECOND PASS ADDITIONS

## Corrections to the first report (rite-specific)
- Wrong in 1909 only: Cecilia antiphons (22 Nov 2027 Lauds), Qui de terra (31 Dec Vespers), Ambulans (29 Nov 2027 Vespers); Natívitas tua (1909, 2 of 3 places); Et vitam (truncated, 1909 only).
- 1954 only: Cujus non sum truncated at one place (2027-01-02 Matutinum); Víndica truncated (2026-12-28 Matutinum).
- Both rites: Stella, Et osténde fáciem, Quid molésti / Mittens hæc (1954 1 place at 18 Mar 2027 Lauds; 1909 5 places). Veníte: 1954 19+19 places (two Latin variants), 1909 20.

## Step 1 (full reading of 21 Dec 2026 - 13 Jan 2027): NOT DONE as reading
Stopped before starting word-by-word reading. Only the scripted checks (length ratio, lexicon overlap, Alleluia, numbers, asterisks) and reading of every flagged line were done. Window lessons/homilies all have ratio 1.0-1.12 and their endings match; nothing was found, but this is not a reading.

## Step 2: partial
Only Ant./R/V lines flagged by lexicon (87) and ratio (1,153) were triaged. Long lessons of the rest of the year were not read.

## Step 3: /tmp/qc/out/english/fixes.json (25 entries)
Source of the wrong 1954 English: tools/office/b24/orig/<year>/<MM-DD>.json (old DO build; English kept when the Latin was replaced). en24.json has no entry for those lines (only 't|cuius non sum dignus' => "Whose I am not worthy." causes the Cujus non sum truncation). Source of 1909: data/office1909/common.json via tools/b09/build.py en() (positional zip of DO sections plus 0.93 fuzzy match); DO files are not on this machine so the DO section was not opened. en_right is given only where it exists on file; else null.

## Step 4: asterisks
- Responsories (star.pkl): which side is wrong is decided by the page. Checked "Euge serve bone" against the 1924 book (q.py find, pdf 1978/1989/1992): the Latin "…te constítuam: * Intra in gaudium Dómini tui" is as in the book; the English divides after "servant;" (the Roman/DO division). So the ENGLISH is the wrong side for that responsory (used on ~25 days in 1954, ~60 in 1909). The same cause (English from DO, Roman division) applies to the other pairs in star.pkl; only Euge was checked against the page, the remainder are SUSPECTED the same.
- Psalm verses with different asterisk counts (1954 30 places, 1909 385): English comes from the DO psalter, which has fewer or different mediants; the Latin carries the Dominican mediant. Not checked against the page; SUSPECTED English wrong (e.g. 148:14 English lacks the mediant).
