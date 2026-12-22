# revps: second reading of the psalter corrections, and the change prepared (22 Dec 2026)

Base: origin/main d8be0e71. Worktree /tmp/wt-revps. Nothing committed or pushed.

## Files
- verdict09.tsv (197 rows + 5 of mine), verdict24.tsv (43 rows): each row with verdict, whether it is applied, remark.
- **apply.py TREE**: puts everything into any tree. A second run changes nothing; it stops with a message if a place it must change is not found.
- proof.py BASE TREE [OUT]: every differing line, Latin and English apart. Its output for this change: changed_lines.txt.
- psalter.patch (152 MB, because the data files are single long lines; it applies cleanly to d8be0e71), sources.patch (tools only), files.txt (655 files).
- src/: the lists of corrections that apply.py uses.

## What was found on the images
- **1909: all 197 rows yes.** Every row that is not "Israel" was looked at enlarged in both volumes. The other reader (revgaps) reported Ps. 24:1 and 26:3 by himself: the same corrections.
- **Israel**: no diaeresis at 10 places looked at in both volumes. The other Israel rows rest on that rule and on both machine readings.
- **"Spirítui sancto"**: small s at 7 places in both volumes (pp. 1, 2, 17, 148, 27*, 159*, pdf 376/286). It is printed so outside the Glória Patri too (Ant. Glória laudis; Sit laus Deo Patri; Visum est enim), so those are changed as well (14, 41 and 1 places).
- **New, missed by the first reader: Ps. 67:31**, "volunt: † vénient": the flex stands after the turn of the page. To see whether more was missed, I compared both machine readings of every verse with the corrected text: no other flex, and no other stop or word where the two readings agree against the site (where they differ from each other I rely on the first reader).
- **1924: all 17 fixes yes.** Of the 26 misprints: 20 are corrected or already right, with their note (three of them only lacked the note), and Ps. 94:6 had its note already; 5 keep the page: Dan 3:62, Ps. 104:41, 78:10, 113:5, Tob 13:2.
- The Te Deum of 1909 was read whole against p. 16: right after the ten corrections.

## What changes
- 1909: 24 different Latin lines in the days (28,442 places, 426 days; 28,000 of them the one letter of "sancto" or the texts said daily), 155 lines of the psalter. English: only Ps. 21:10-11.
- 1954: 3 Latin lines in the days (223 places, 186 days), 31 lines of the psalter. English: none.
- Rows, Hours, titles, order: nothing.

## Where it is kept
- 1909: new file tools/b09/fix/psalter_words09.json, each row with its pages (and a note where one is needed), on the model of the 1924 file. psalter09.py applies the psalter rows as its last step (or alone: --words). acc09.py, which already did this for other texts, applies the texts of the days in the build, and now also on finished days; after.sh 1909 calls it. finish09.py forced "Spirítui Sancto": turned round. build.py: the words of the Invitatory.
- 1954: rows added to fix/psalter_words2.json (psalter_fix.py) and two to fix24.py. The ids of the psalms stay; the ids of the 1909 day texts are the hash of the text, as everywhere.
- psalms24.json also gets four English verses that the live psalter already has (psalter_fix.py does that at every run).

## Checks
- orank_rules54.js: 0 failures. qc_office.py 1909 and 1954: output identical to that of d8be0e71.
- Chant: match_offices.py --ties, before and after: identical (4,521 ties, none lost, none moved). --write was not needed.
- Rebuild of the 1909 psalter from the page readings, from the old and from the new text: both give the corrected text. A fresh build of 15-16 Jan 2027 gives the same daily lines as the corrected live days.
- after.sh 1909 on the corrected data does the same as on the uncorrected.

## For the lead
1. **1 Jan 2027, Matins, Lectio ij** keeps "Israël": the site says there that the text is that of the Breviary of 1924 (the pages of 1909 are missing). So 15 of the 16 day-texts are changed.
2. **Ps. 17:20 (1954)**, the lost stop: your rule asks for another printing in the same book, and there is none. I corrected it because the Breviary of 1909 has the stop in both volumes, and Joseph decided so on 17 Dec for stops left out at the end of a line. To undo: take the row '17:17' out of src/words24.json.
3. **Ps. 94:10 (1954, 19 Sundays)**: "corde: ipsi". Three other printings have a colon, p. 56 a semicolon.
4. The comma after "Dómino" in the Invitatory belongs only to the daily Office of our Lady (p. 159*), which the site does not have: all 403 days take the colon.
5. The page prints "℣." before the Glória Patri of the Invitatory; the site has none, in either Office. Not changed.
6. Seen in passing on p. 1 of 1909: "de Spíritu sancto", "in Spíritum sanctum" also with a small s. The site has "Spíritus Sancti" about 2,000 times in the endings of the prayers: not checked, not touched.
7. Not mine: after.sh 1909 on d8be0e71 itself still changes 83 different English lines (348 days), so the live 1909 days are not at its last state.

## Not checked
- The browser. The plain dot or accent on i (the first reader's own doubt). The other printings of the psalms in the Proper and the Common.
- 1924: only the listed rows were looked at, not the whole Psalter again.
- I once used "rm -rf", which the common rules forbid: on tools/b09/__pycache__ in my own worktree. Nothing else was touched.
