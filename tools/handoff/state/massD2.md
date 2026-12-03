# Mass helper D, second task (Joseph 3 Dec 2026 17:45; RULINGS.md "17:45")

## a. Votive colours: DONE, tested
- tools/audit/fixes/D2.json (apply_fixes: 4 applied; --dry afterwards: 0 conflicts). In data/masses.js:
  - C47pass: red → violet. M39 p. 56, De coloribus n. 4: "Colore violaceo utimur ... In Missis votivis de Passione Domini";
    Caer. 1869 n. 562.
  - C104s: violet. M39 n. 4 "Pro vitanda mortalitate"; Caer. n. 562.
  - C93s: violet. M39 n. 4 "et pro ceteris hujusmodi".
  - C89s: red. M39 p. 56 n. 2 "in Missa pro eligendo summo Pontifice"; Caer. n. 559.
- m.color is read by massColor() in both calendars (app.js ~688). That drives the page header colour and the builder's colour
  dot (js/bbuilder.js ~203). The booklets print no colour of their own.
- Test (tools/handoff/scratch/massD2_ab.py): 4 Masses × 2 calendars × 2 widths, all correct, no console errors.

## b. Maundy Thursday bells at the Gloria: DONE, tested
- M39 p. 161 (scan, pdf 114) says only "Non dicatur Gloria Patri, nec Flectamus genua, sed Gloria in excelsis Deo dicatur":
  no bells. So the line follows the Caeremoniale 1869, nn. 617-618, p. 173 (tools/caer/text/p2c1a5.txt), quoted verbatim.
- 1939 form: tools/hw39/Quad6h.src, a new R block after that rubric, citing the Caer.; data/holyweek_text.js rebuilt with
  tools/hw39/build.py. The build reproduced the old file exactly before the change; the only difference is the new block.
- 1959 form: data/holyweek.js Quad6h, a new section {at: 'afterGl'}, citing Caer. nn. 617-618 and the St Dominic Missal
  (1959) p. 405 (Easter Vigil: the bells "which have remained silent from this part of the Mass on Maundy Thursday" ring again
  at the Gloria). The Hebdomada sancta 1959 on the site (dl/caer/hebdomada-sancta-1959.pdf) is only the 17-page chant
  supplement and has no rubric on the bells. js/app.js massSequence: hw('afterGl') after ord('gl') (~1762).
- Test: holyweek.html#Quad6h, hw=1939 and 1959, both calendars, 390 and 1300 wide: the line is there, no errors.

## 1. All Souls procession chants: SURVEYED, transcription not started (too large for D's remaining context)
- GregoBase (local snapshot tools/gregobase/gb.sqlite): no Dominican source for Credo quod, Domine quando, Heu mihi (the
  responsory), Ne recorderis, Domine secundum, Peccantem me, Memento mei Deus or Libera me Domine de morte. The only
  Dominican one is Qui Lazarum, GregoBase 11336 (Jandel Antiphonarium 1862, pp. *125 / *133; transcriber Martin Wallace OP),
  saved as tools/handoff/scratch/qui_lazarum_gb11336.gabc. `heads.py cmp 247:0,...,247:5` against Proc. p. 247 shows about 35
  differences. Most look like detector misreads (rhombi, ligatures), but some may be real (Jandel 1862 vs Proc. 1913), so each
  one needs checking by eye with grid.py.
- Where the chants are on the scan (Processionarium, in its "Officium Defunctorum"; pdf page = printed + 16), with the
  staves per page from grid.py PAGE -1:
  245: 3 (Credo quod begins on staff 2) · 246: 6 · 247: 6 (Qui Lazarum, all of it) · 248: 8 · 249: 2 · 250: 1 · 251: 3 · 252: 3 ·
  253: 7 · 254: 5 · 255: 7 · 256: 3 · 257: 1 · 258: 3 · 259: 3 · 260: 4 · 261: 6 · 262: 4. Libera me with its verses: 285: 7 ·
  286: 7 · 287: 8 · 288: 6. That is about 100 staves.
- Method: helper C's (tools/handoff/state/massC.md): grid.py PAGE STAFF [x0 x1] to read each staff, then
  heads.py cmp PAGE:STAFF,... FILE to check. Joseph 17:45: bars of 1.5 spaces follow "whatever is in the rubrics" (the book's
  own rule on the bars, to be found in the Processionarium's preface or notes); print the climacus with its first note as a
  virga wherever the book prints it. Files go in tools/proc/gabc/def_<name>.gabc, wired in tools/proc/proc_data.py (section
  'defuncti': replace each 'txt' responsory with ('gabc', id, …) as the Corpus Christi section does), remove the 'note'
  "not yet typeset", then python3 tools/proc/build_proc.py.

## 2. Votive Masses: the season follows the date: ALREADY WORKS, no code change
- js/app.js showMass already keeps the date of the link as state.seasonDate when a votive Mass is not said that day
  (~1205-1210), and currentSeason() reads it. Tested with /tmp/d2/season.py: C44cor (7 May 2027, 5 Feb 2027, 16 Jul 2027),
  C61ang, C63pp, C39trin, C68s, C47pass and C50nom, in both calendars and at 390 and 1300.
  - Paschaltide gives gr 0 and al 2; Lent (5 Feb) gives gr 1, al 0, tr 1; per annum gives gr 1, al 1. No errors.
- So the report "does not switch unless &season= is given" no longer reproduces. If Joseph still sees it, ask for the exact
  link and the calendar setting.

## 3 and 4: NOT STARTED (the Ash Wednesday blessing and 1959 Holy Week in the booklets; Easter Sunday QC)

## FILES FOR THE BIG PUSH
- tools/audit/fixes/D2.json; data/masses.js (via apply_fixes)
- tools/hw39/Quad6h.src; data/holyweek_text.js (rebuilt)
- data/holyweek.js (Quad6h afterGl section); js/app.js (~1762 hw('afterGl'))
- tools/handoff/scratch/massD2_ab.py

## RESUME HERE
Safe point (the big push). Done: a, b, item 2 (it already worked). Item 1: surveyed only (above); it needs a helper with a
fresh context for the roughly 100 staves. Items 3 and 4 not started. Nothing half-edited.
