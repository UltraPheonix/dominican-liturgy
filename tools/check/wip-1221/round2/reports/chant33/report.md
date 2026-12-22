# chant33: chants of the two Offices from the Antiphonarium O.P. 1933 (22 Dec 2026)

(state: being finished; sheets/ still to be drawn, the browser is busy)

## Findings that come first
1. **The tie tool has been stopping with an error.** `tools/chant/match_offices.py` ends with `IndexError: b[4]`, because some entries of office.json have three
   fields only. So nothing has been tied since: 50 of the 455 missing chants are already on the site or in tools/gregobase/gb_op.json (GregoBase, from this same book).
   One line mends it: match_offices.patch. CAUTION: a run with `--write` also takes about 40 ties of Matins responsories away ("not a responsory, untied"): look at that list first,
   or put in only `ties_ready.json` and the files of `gabc/`.
2. The list missing.json counts 1,020 rows; without the Matins responsories 596, that is 455 different texts.
   Most of what remains (319) is not in this book: Matins antiphons, invitatories and Matins hymns, and the feasts of 1909 the later books no longer have.
