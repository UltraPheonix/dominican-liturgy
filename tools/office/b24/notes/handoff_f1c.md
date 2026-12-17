# HANDOFF F1c (17 Dec 2026), worktree /tmp/wt-h1 (on F1b checkpoint 2 c64106b9). Nothing pushed.
sancti24 used: copy of /tmp/wt-h2/tools/office/b24/sancti24.py at /tmp/f1c/s24/sancti24.py, sha256 8521ef655b747d3d724ab485419a338107a045b9a267ee5c79183edfa14b370d
Run (dry): `B24_SANCTI=/tmp/f1c/s24/sancti24.py python3 tools/office/b24/tempora24.py build DATES [--data] [--out DIR]`
  (--out DIR: dry/ files + questions.json + xcheck.json go there; default the b24 dir). Check: check54 DATE --file DIR/dry/YYYY/MM-DD.json
Baseline hashes of every built file: /tmp/f1c/base.sha (script /tmp/f1c/snap.sh OUT).

## Done
1. Sunday adapter (tempora24.py, BUILDER section): sundays after the Octave of Trinity = sancti24.sunday_office('Epi2') with lessons,
   RR (Historia, R. ix replaced), Bened./Magn./Oratio from the located units; Vespers of the Sunday = vo_sun('Epi2') with this Sunday's
   Magn./Oratio, else sancti24.vesp_of (next feast). Athanasian Creed at Prime (pp. 28-30, pdf 106-108, read on the image; 7 reader
   slips corrected: flexes, divinitátis/humanitátis, ínferos, omnipoténtes). Pretiosa: p. 21 fallback with a note restated for Sundays.
2. stream24.book(): printed page numbers fixed for pdf 768-1035 from the running heads (pdf 768-769 = second scans of pp. 688-689;
   offsets 80 / 78 / 76 / 74 around the missing pages). pdf >= 1036 left as before (NOT verified; see Findings).
## Results so far: see the end of this file

## CHECKPOINTS (local, in /tmp/wt-h1, not pushed)
- 1a8fe9f8 F1c checkpoint 1: Sunday builder, Athanasian Creed, stream24 page numbers pdf 768-1035
- ea43a5a3 F1c checkpoint 2: feria per annum builder (Lauds I, own Vespers), Sext heading by the image
- ac09dc96 F1c checkpoint 3: sunday_v1 (Saturday I Vespers of the Sundays after Trinity)
Built days unchanged: full pass.sh after the stream24 change = byte-identical to the baseline (/tmp/f1c/base.sha = /tmp/f1c/now2.sha).
tempora24 determinism: two builds of the 17 new days (one shuffled: PYTHONPATH=/tmp/h1/shuf B24_GLOB_SEED=7, dates shuffled) byte-identical.
orank_rules54.js: 0 failures.

## RESULT (2027, dry in /tmp/f1c/final/dry/2027; log /tmp/f1c/final.log, checks /tmp/f1c/final_check.log)
Sundays after the Octave of Trinity of the Sunday (19): built 16, check54 0 errors on all 16.
  Clean except WARN PSALM-LABEL/PRETIOSA-GOSPEL (old open items): 06-13, 07-18, 09-05, 09-19, 09-26.
  Also NOT-READY Memoriae (H2d's mem_list has no entry): 06-06, 06-20, 06-27, 07-04, 07-11, 08-01, 08-08, 08-29 (incl. "Memoria
  Dominica" at the next feast's I Vespers), 09-12, 10-24, 11-21.
  Not built: 10-17, 11-14 (I Vespers of the next feast: sancti24 has no builder for S. Luke / S. Albert); 11-07 (lesson iij on
  p. 868, missing from the scan; no code pulls the 1909 text).
Ferias per annum after Trinity (10): built 1 (06-16, 0 errors; NOT-READY Memoria SS. Quirici et Julittæ).
  Not built: 06-17, 06-21, 07-08, 08-26, 09-07, 09-13, 10-12, 10-20 (their Vespers are I Vespers of the next feast, not built by
  sancti24); 11-10 (week III of November on pp. 868-869, missing from the scan).
Saturday I Vespers (sunday_v1): 22 of 25 Saturdays 06-05..11-20 give (psal, VO); 11-06, 11-13, 11-20 not settled (November of four
  Sundays: which Saturday antiphon goes with the moved lessons is not stated by R nov_four).
After Epiphany 2027: only 2027-01-17 occurs (Jan 18-23 are feasts): H2d's sancti24 (sha above) builds it on wt-h1's shared code,
  check54 0 errors (WARN PSALM-LABEL only). Nothing else needed for 2027.

## Not done (scope left)
- Advent before 17 Dec 2027 (Nov 28-Dec 16): not started.
- 21 Sundays rule (p. 917, pdf 995): not read; no 2027 case (locate() returns unsettled).
- September Ember days (pdf 829/903 own Oratio at Lauds), common Vigils on ferias (Lauds II; pdf 830 Oratio rule): not handled.

## Interfaces for H2d (sancti24)
- tempora24.sunday_v1(saturday) -> (psal, VO) for sancti24.vespers(day, e, 'sab', psal, VO, mems): Saturdays whose Vespers are
  I Vespers of a Sunday after Trinity.
- tempora24.sunday_units(sunday) -> dict with 'oratio', 'magn', 'bened' (pieces): for the Sunday's commemoration at a feast's
  Vespers ("Memoria Dominica", 08-29) and the Oratio of the week.
- tempora24.DAY(date, e) builds Sundays/ferias after Trinity; days whose next-day I Vespers sancti24 cannot give raise.

## Findings
1. stream24.book() was 2 pages off for pdf 768-947 (cites read "p. 751 (pdf 829)", running head 749) and off after each missing
   pair; fixed for 768-1035. pdf >= 1036 still pdf-78 (NOT verified): the held-back 2027-01-10 cites "p. 1824 (pdf 1902)" (= p. 2*).
   Fixing >= 1036 changes that day's citations: coordinator to decide.
2. pdf 768-769 are second scans of pp. 688-689 (Pentecost; pdf 767's machine text looks garbled): stream24.DUP does not skip them
   (S3's season24 pages).
3. Reader drops "s" in "-tátis" ("divinitáti", "humanitáti" seen on the image; also "iniquitáti" pdf 829, 960, "virginitáti"
   pdf 84 ...): word checks should look for it.
4. pdf 982 prints "Cap. -" (number not printed): kept, question added on 08-29. pdf 839 "te debona" is a reader slip (image: "te bona").
5. pdf 158 heading at Sext: the machine text drops "ET AB OCTAVA TRINITATIS AD ADVENTUM" (image has it); p. 87 (pdf 165) "2. Thes· 3"
   damaged type: given as "2 Thess. 3" from p. 42 (pdf 120) with a note.
