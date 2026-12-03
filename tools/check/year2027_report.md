# Final Mass check, year 2027, calendars 1939 and 1960 (3 Dec 2026)

Script: `tools/check/year_check.py` (Playwright, one Chrome, two reused pages: Low Mass form for all texts, Sung Mass form
for every chant). Analyser: `tools/check/year_report.py` -> raw list `tools/check/out/year2027_findings.md`.
Raw data: `tools/check/out/year2027_1939.jsonl`, `year2027_1960.jsonl` (one line per day; rerun skips done days).
To rerun: serve the repo on :8765, `python3 tools/check/year_check.py mass 1939` / `mass 1960` / `book 1939` / `book 1960` /
`spot`, then `python3 tools/check/year_report.py`.

Coverage: 365 + 365 days; each day's Mass key, title, rubric line, rank, every section, 20,878 chant boxes, the
English of every Latin line, the conclusions, the Kyriale chosen (computed and drawn), the last Gospel (computed for
Low, Sung and Conventual forms, and the line shown on the Low Mass page).

Marks: **known gap** = already listed as not available (README/RULINGS); **bug**; **question** = needs Joseph or the
coordinator; **FIXED** = fixed in this pass (local, with source), listed so the coordinator can review before the push.

## Counts by type (after the fixes)

| Type | 1939 | 1960 | Mark |
|---|---|---|---|
| Page errors / console errors / HTTP 4xx-5xx | 0 | 0 | - |
| Chants that fail to draw (empty .chant after scrolling) | 0 | 0 | - |
| Empty sections, "not yet typeset" | 0 | 0 | - |
| Mass "not available yet" (lack card) | 0 | 4 days | known gap |
| Missing English | 0 (3 fixed) | 0 | FIXED |
| Doubled English conclusion | 0 (16 prayers, ~150 day-hits fixed) | 0 | FIXED |
| Stray "Per Dóminum", "Deus:,", other doubled pointing | 0 | 0 | - |
| Name placeholder "beátæ N..." in the Introit | 12 Masses / 12 days | 0 (1 fixed) | bug (1 FIXED) |
| Gloria missing on feasts | 0 | 0 (24 days fixed) | FIXED |
| Kyriale against the rules | 3 days | 0 | bug |
| Kyriale open points | 25 Sundays + 1 | - | question |
| Last Gospel against RULINGS.md | 1 day (25 Apr) | 0 | question |
| Holy Week days (Mass page shows the "Open in Holy Week" card) | 7 | 7 | by design, not counted |

## FIXED in this pass (please review; nothing pushed)

1. **Doubled English conclusion, 2nd/3rd prayers (1939, ~55 days, e.g. 2 Jan S0102b, 15 Mar Quad5m, 26 Jan C114s).**
   `data/addiv.js`: 16 English bodies (d3 or/se/pc, d7 pc, d16 or, d19 se, d34 se, d36 se, d38 or/se, bvmAdv se,
   bvmNat se, defPM or, defFr se/pc, defMis se) ended "…: through our Lord Jesus Christ, Your Son" and moreText() then
   appended `ec`, giving "…Your Son; through our Lord Jesus Christ, Your Son, who lives…" (and a half conclusion on a
   prayer that is not last). Dropped the partial words, kept the 1959 mark ":" (RULINGS E1: "the 1959 body and its own
   mark before the conclusion verbatim, the conclusion in the 1959's own words"). `tools/audit/fixes/E1.json` "new" of
   the same 16 entries updated so apply_fixes stays "done".
2. **Pasc0h Lesson Acts 8:26-40, English 10x too long (both calendars, same data).** `data/readings33.js`: the
   labelled AI part "(AI translation from “And the eunuch answering”)" was appended 20 times (20,416 chars); kept once
   (2,024). A2.json #192 "new" held the 20 copies: set to the single text.
3. **Pent0h Lesson Acts 8:5-8:** "There was therefore great joy in that city." 23 times -> once (Douay Acts 8:8).
   A2.json #166 likewise. (Both A2 entries look like an auditor script appended to its own entry on each run: do not
   rerun tools/audit/scripts/A2 without checking.)
4. **S0722 (St Mary Magdalene, 22 Jul) Lesson Cant 3:2-5; 8:6-7 had no English at all.** Added Douay-Rheims
   (bible/en/Canticum Canticorum.txt 3:2-5, 8:6-7; the Missal's Latin is the Vulgate word for word) via a new fixes file
   `tools/audit/fixes/Y1.json` + apply_fixes.
5. **S0205 St Agatha (5 Feb, both calendars): Introit showed "beátæ N..., Vírginis".** M39 p. 376 (read on the scan)
   prints "sub honóre beátæ Agathæ Vírginis et Mártyris, de cujus passióne": added `m39text` (Y1.json, op add), as for
   S0420/S0504/S1008 (Joseph 27 Nov: print the Missal's text with the name).
6. **1960: no Gloria on feasts in Advent and Septuagesima-Lent (24 days of 2027).** e.g. 8 Dec Immaculate Conception,
   19 Mar St Joseph, 7 Mar St Thomas, 2 Feb Purification, 22/24 Feb Cathedra/St Matthias, 30 Nov St Andrew, 21 Dec
   St Thomas, 25 Jan and every III-class feast from Septuagesima. js/app.js rubrics60(), "else if (isOffice)" branch:
   `g = !violet` used the season; now the Gloria is omitted only for a violet Mass of the day (vigil, Ember day,
   Litaniis, 24 Dec.). M65 R. 393 a (Gloria where the Te Deum was said at Matins: every feast) and 394 b (omitted only
   with violet vestments). `node --check` OK; the 24 days re-run: Gloria and Kyriale now I/III/V/VI by class.

## Bugs left (not fixed: not local, or another helper's area)

1. **1939 Kyriale: a feast or Our Lady's Saturday without Gloria gets the ferial Mass VIII** (3 days):
   30 Jan S0130b (Bl. Maria Mancini, Semiduplex, in Septuagesima: Kyrie VIII, but Benedicamus "Ite VI");
   6 Feb C79s (Our Lady's Saturday in Septuagesima: Kyrie VIII, Benedicamus "Ite V");
   28 Dec S1228 (Holy Innocents on a weekday, Totum Duplex II cl.: Kyrie VIII, Benedicamus "Ite II").
   Cause: kyriale39(), `if (!R.gloria && d.getDay() !== 0) return null;` runs before the rank tests, so the day falls to
   VIII "Profestis diebus". G28 headings go by rank (VI "In Semiduplicibus", V "Sabbatis … B. M. V.", I by the ruling), and
   ordinaryIds() itself cites M39 App. pp. 33-34 for the Benedicamus of exactly these days in the tone of VI / V / II.
   Suggested: apply that line only to ferias, vigils and Ember days (o.kind not feast/octday/bvmSat). Kyriale wiring is
   another helper's area.
2. **Named Introit "Gaudeamus … beátæ N..., Vírginis" shown with the placeholder (1939; sung chant and said text)** in
   12 Blesseds' Masses: S0102b (2 Jan), S0130b (30 Jan), S0413b (13 Apr), S0417b (17 Apr), S0427b (27 Apr), S0512b
   (12 May), S0723b (23 Jul), S0503b (19 Aug), S0904b (4 Sep), S1013b (13 Oct), S1116b (16 Nov), S1127b (23 Dec).
   Same remedy as S1008/S0812 (m39text with the name, from each Missal page). Note: S0130b, S0417b and S1127b are
   widows ("Vid."): "Vírginis" is surely wrong there; check what the Missal prints for each.
3. **1960, Masses not of the Office (else-branch of rubrics60):** still `g = !violet` by season. A "festive" Mass of a
   commemorated saint in Lent/Advent (R. 393 b, "in Missis festivis de quibus n. 269") would lose its Gloria. Not seen
   on the days' default Masses (the alternative chips were not opened); mark as bug/question for the 1960 owner.
4. Minor: showLacking() writes `#KEY&d=…` without `cal=`/`prov=` (js/app.js ~3300); harmless now (the lacking Masses are
   1960-only and 1960 is the default), but a shared link loses a non-default province.

## Questions

1. **25 April 2027 (Sunday, St Mark) last Gospel.** RULINGS.md (2 Dec night) says: "Sunday 25 April (2027): the Sunday's
   Gospel, not the Rogations' (the Sunday ranks first)". The code now (lastGospelOf39, comment citing Joseph "what does
   the missal say", p. 418) gives the Rogations' Gospel (Luke 11:5-13) at Low Mass, and the Sunday's only at the
   sung/conventual Mass when the Rogation Mass is also sung. One of the two must be updated.
2. **Dominicae minores (1939 Kyriale).** 25 Sundays per annum (after Epiphany, Pent2-Pent24, resumed Epi5r/Epi6r, and the
   Paschal Sundays Pasc2-Pasc6 for Sanctus/Agnus) get Mass II. G28 p. 123* gives II "Dominicis majoribus (… Dom. in quibus
   mem. Totius Duplicis vel Oct. sol. facta fuerit)" and p. 126* III "in … Dominicis minoribus". ordo44_diff.md M already
   asked "majores = Advent, Septuagesima to Low Sunday?"; not answered in RULINGS.
3. **Mass XII "Credo III" (G28 p. 153*).** Kyrie XII is now the default on the Advent and Lent Sundays (ruling); the
   page keeps Credo I. Should Credo III follow on those Sundays, or only the Kyrie (p. 123* names only the Kyrie)?

## Known gaps (as listed in README/RULINGS)
- 1960: EpiDom1 (11, 12 Jan) and PentDom1 (25, 28 May) show "Propers not available yet"; also offered as "Or: the Mass
  of the feria" on 16 Jan and 29 May (RULINGS 2 Dec night: they stay not available).
- Holy Week (21-27 Mar): the Mass page shows the card "Open in Holy Week"; checked by the Holy Week QC, not here.

## Checked and correct
- **Kyrie XII** on all 10 Sundays of Advent and Lent (Adv1-4, Quad1-6), both calendars; Sanctus/Agnus/Benedicamus of II
  (p. 153*).
- **Mass IV in Paschaltide:** Kyrie IV on every Sunday and Double and above (1939) / I-III class (1960), not on
  semidoubles, Marian or votive Masses; Gloria, Sanctus, Agnus from the Mass the rank gives ("juxta solemnitatem diei",
  p. 130*; ruling); Ite IV only from Holy Saturday to Low Saturday (p. 130*).
- 1939 ranks -> Masses: I (Tot. Dupl. I/II cl.), II (Tot. Dupl., octave days of solemn octaves), III (Duplex, within solemn
  octaves), V (Our Lady: Assumption on Sunday 15 Aug, 22 Aug, Rosary 3 Oct), VI (Semiduplex), VII (III lect.: Sanctus
  and Agnus VIII), VIII (ferias). Drawn Kyrie = computed Kyrie on all 730 days; rubric line = computed Mass.
- 1960 classes -> Masses (after fix 6): I class I (Marian V), Sundays II, II class III, III class VI, ferias VIII.
- **Last Gospel 1939** (16 proper ones in 2027), each against Rubr. gen. XVI.2 (M39 pp. 54-55) as in RULINGS:
  Lent feasts 13 Feb, 24 Feb, 8 Mar, 19 Mar: the feria's Gospel at Low and Sung, none at the Conventual Mass;
  Sundays with a feast (25 Jul, 15 Aug, 22 Aug, 3 Oct, 10 Oct, 31 Oct Christ the King -> Epi4r, 26 Dec -> Nat1): the
  Sunday's Gospel at every form; Ember Wednesday 15 Sep (S0915): the Ember Gospel at every form; Rogations 3 and 5 May:
  Luke 11 at Low Mass, none at the sung/conventual Mass on these days of two conventual Masses (St Mark p. 418 / IV.4);
  25 Dec (Sat) Dec25_3: Matthew 2 (p. 25). Every other day: In principio, and the Low Mass page shows exactly what was
  computed. 1960: In principio on all 365 days.

## Booklets (one per month and calendar): clean
24 booklets (`book2027_<cal>.jsonl`): the first Sunday of each month, choir / priest / congregation in turn, sung form,
1939 and 1960. All reached "ready to print" (10-19 pages); 0 page errors, 0 console errors, 0 HTTP errors, 0 empty
pages, 0 chants that did not draw (1,600+ chant blocks in the choir and priest books), no "not available yet",
"undefined", "NaN" or "[object" in the text.

## Kyriale mixing (p. 160*, "Feriis tamen exceptis"): correct
`spot2027.json`: with `kyp=ky.XIII,sa.IX` the Kyrie and Sanctus change on feasts (1939: S0118_2 Mass II, Purification V,
St Dominic I; 1960: S0118 VI, Purification V, St Dominic I) and do not change on ferias (Mass VIII: Quad4w, Litaniis).
A Requiem keeps its own Ordinary.
