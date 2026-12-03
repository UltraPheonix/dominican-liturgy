# Stray mark under the staff at `<sp>V/</sp>.(z0::cN)` (helper "Mass helper", 3 Dec 2026)
Status: DONE (local, not pushed). Screenshots in /tmp/mark/ (before-*, after-*, new720b-*, new350b-*).

## Cause
48 gabc files print a custos before a clef change at the verse: `<sp>V/</sp>.(z0::c3)` (45), `(z0::c4)` (2: 6359, 6844),
`(z0:c2)` (1: 6609). `z0` is exsurge's auto custos (class Custos, auto=true). Its pitch was worked out with the clef still
active at the custos (the OLD clef, e.g. f3), for a note that was parsed under the NEW clef (c3/c4). So it landed several
steps too low and was drawn as a long descending custos below the staff: the "dagger" (e.g. 6359 "Ego autem", Quad6t).
Second, smaller fault of the same pattern: the ℣ was the custos' lyric, so when the clef change fell at a line end the ℣
hung, clipped, at the end of that line and the verse line began without it.
The gabc agrees with the books' practice (custos before a change of clef); nothing to change in the 48 files.

## Fix (one file: js/exsurge.min.js, used by every page that draws chant)
1. Custos.performLayout (auto): the pitch is taken with the last clef found between the custos and the next neume
   (`c=t.activeClef; for k in currNotationIndex+1 .. next neume: if isClef c=that`), else the active clef as before.
2. Gabc.readSource: `V/.(z0…)` + space is read as `(z0…) V/. ` so the ℣ goes with the first syllable of the verse
   (the form gabc op-g50-confiteor-tibi-gr already uses, which drew correctly).
Original kept at /tmp/mark/exsurge.orig.js. sw.js VERSION not bumped (sw.js already has another helper's edit): main should
bump it when pushing.

## Checks
- node --check js/exsurge.min.js OK.
- All 129 gabc with a change of clef, at 670 and 350 px, old vs new exsurge (/tmp/mark/cmp.py): only the 48 +
  op-g50-confiteor-tibi-gr change (the latter has the same z0-before-clef, its custos now right too); op-passio-mc-06 differed
  once by frame height only (custos identical; re-runs identical: font-load timing).
- 40 random chants without a change of clef: identical (one, 4841, differed once by frame height 80.66/87.66: the old
  exsurge against itself flickers the same way, run twice; font-load timing, not this change).
- Chromium 1300x900 and 390x844: holyweek.html#Quad6t (6359), index.html#Epi3 (4967), index.html#Quad3w (6609): mark gone,
  custos on the next note's line, ℣ at the verse; no console errors. Duplicate ids on those pages are exsurge's glyph <defs>
  repeated in each line's svg: the same with the old exsurge (not from this change).
