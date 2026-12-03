# Mass helper D: Roman strays in the people's / servers' / choir's parts (3 Dec 2026, ~15:30-18:00)

Task: line-by-line audit of data/ordo.js, js/app.js (the text it adds), data/ashes.js, data/holyweek_text.js (Mass parts) and
js/booklet.js (all four booklets) against the Ordo Missae and Ritus servandus of the Missale O.P. 1939 (M39), for Roman-rite
strays. Joseph 17:00/17:07: one standard for both calendars, the 1939 Order of Mass (1960 takes only the calendar and missing
texts). The 1960 departures are B's (B is reverting them). B owns the Communion Confiteor: anything about it went to B.

## Sources read
- M39 = /home/claude/dl/missal/M39.pdf (Temporale: pdf page = printed/2 + 34). Ordo Missae pp. 191-193 (pdf 129-130),
  Canon pp. 205-210 (pdf 141-144; p. 210 seen on the scan), Rubricae generales pp. 47-56, Ritus servandus pp. 33-47
  (De modo, De officio ministrorum, De sacra Communione), English in data/rubtext.js; the Asperges p. 33.
- Caeremoniale O.P. 1869 nn. 683-707 (pp. 195-202), 752, 775-779 (via data/rubtext.js caer-*).
- St Dominic Missal 1959 (dl/caer/dm.pdf, text layer): Ordinary pp. 614-645.

## Findings (line | what was wrong | book + page | fix)
| # | Where | What was wrong | Book + page | Fix |
|---|---|---|---|---|
| 1 | data/ordo.js end (lines + adv), tools/rubrics/ordo_directions.py A['end'] | The Last Gospel's "R. Deo gratias" had been removed (14:59) as a stray, but it is the Missal's own | M39 p. 210 (Canon Missae, end of the Last Gospel: "℟. Deo grátias", read on the scan); Ritus De modo XV.3 ("Minister respondet Deo gratias") | RESTORED on Joseph's order (17:05); RULINGS.md note under 14:59; generator anchor X(E, 'Deo grátias') back, with its citation |
| 2 | booklets, after the Epistle | "R. Deo gratias" (removed 14:59) | Rubr. gen. XIII.1, M39 p. 55: "Post ultimam Orationem dicitur Epistola, qua finita, nihil respondetur a ministris" | Removal confirmed (no change) |
| 3 | booklets, after the Gospel | "R. Laus tibi, Christe" (removed 14:59) | Ordo p. 193: after the Gospel straight to "Per Evangelica dicta" (no response); Rubr. gen. XIII.10 p. 55 gives only Gloria tibi Domine | Removal confirmed (no change) |
| 4 | everywhere, before both Gospels | checked "Glória tibi, Dómine" | Ordo p. 193 "Ministri autem respondeant Gloria tibi Domine"; p. 210; Rubr. gen. XIII.10 | Dominican: kept |
| 5 | Orate fratres | checked for a Suscipiat | Ordo p. 193: "Orate fratres, solum haec duo verba, alia secreto prosequens. Junctis manibus subjungat: Domine exaudi..."; Ritus De modo VII.5 | None on the site: OK |
| 6 | Confiteor, Misereatur, absolution, foot of the altar | checked against the Roman ones (Introibo/Judica, Indulgentiam, mea culpa x3, St Michael...) | Ordo pp. 191-192 | Dominican form everywhere: OK |
| 7 | priest's Communion | checked for Domine non sum dignus / breast-striking | Canon p. 209 (Domine Jesu Christe, then Corpus et Sanguis...); Ritus De modo XIII.2 ("nec pectus percutit"); De officio ministrorum n. 26 p. 45 | None on the site: OK |
| 8 | Communion of the faithful (ORDO.commSimple): Confiteor, absolution, Ecce Agnus Dei, Domine non sum dignus x3 by the priest | the Missal gives the formula only for the friars ("nihil aliud praemittendo: Corpus Domini...", M39 p. 46, De sacra Communione n. 9); was it a Roman import? | St Dominic Missal 1959 pp. 640-641: "the server recites the Confiteor ... The priest gives the Absolution ... Ecce Agnus Dei ... Then he says three times: Domine non sum dignus ... Corpus Domini nostri ..." | Dominican (DM 1959): kept; its rubric lines now cite "St Dominic Missal (1959), pp. 640-641" (ordo_directions.py, after the BASIC loop) |
| 9 | js/booklet.js ordoLines (people's and choir booklets) | did NOT apply the Communion form: the people's booklet printed the placeholder (P Ecce Agnus Dei, P Domine non sum dignus ONCE, P Corpus Domini), with no Confiteor/absolution and no "three times", and at a Conventual Mass not the friars' rite | as 8; M39 p. 46 nn. 5-9 for the friars | app.js: the substitution moved into commRep(lines, ordo) (used by drawOrdo; exposed as ProprOP.commRep); booklet.js ordoLines calls A.commRep(lines, S.ordo). Agreed with B (B adds its 1960 change inside commRep) |
| 10 | js/booklet.js people's booklet, postures | Roman (US) lay postures; no Dominican book gives postures for the laity (the Caer. 1869 nn. 691-707 has only the friars in choir) | — | I first moved them to the friars' choir postures. Joseph, 17:28: go back to the customary (Roman) lay postures, labelled as customary. DONE: the same postures as at HEAD, plus one note at the start of the booklet: "The postures given (All stand, All kneel …) are the customary ones: the Dominican books give none for the people." |
| 11 | js/booklet.js people's booklet, foot of the altar rubric | "While the choir sings the Introit ..." printed at a Low Mass too | (no choir at a Low Mass) | Low Mass: "The priest and the server say the preparatory prayers ..." (kept: not a posture) |
| 12 | js/booklet.js people's booklet, Flectamus genua at a Low Mass | (my n. 707 change) | — | reverted with the postures: it was right only by the friars' Caer. n. 707, not wrong under the customary postures |
| 13 | js/booklet.js people's booklet, Conventual Mass | heading "Communion of the Faithful" over the friars' Communion | M39 p. 45-46 | "Communion · Communio" at a Conventual Mass |
| 14 | js/app.js sung Pater noster English | "following the divine instruction" vs ordo.js "divine institution" (Latin "divina institutione") | Canon p. 208 | "institution" (one English everywhere) |
| 15 | data/ordo.js + ordo_texts.json, Last Gospel English | "(Here all kneel.)" for "(Hic genuflectitur.)" | St Dominic Missal p. 645: "(Here all genuflect)"; Caer. n. 776 | "(Here all genuflect.)" (the Credo's "(Here all kneel.)" stays: DM p. 621 "here all kneel") |
| 16 | js/booklet.js people's booklet, Ember days 1939 (Quad1w) | the booklet stopped with "Cannot read properties of undefined (reading '0')": the Collects between the lessons (it.inter) have no it.x (pre-existing bug, found printing Quad1w) | — | it.inter handled: its Dóminus vobíscum / Orémus / Flectámus with English, the prayer, ℟. Amen |
| 17 | Asperges versicles (app.js drawAspergesPrayers, booklet) | checked | M39 p. 33 (Ostende nobis ... T.P. Alleluia; Domine exaudi; Dominus vobiscum; Exaudi nos) | OK |
| 18 | Kyrie, Gloria, Credo, Sanctus, Agnus Dei (Requiem forms), Pax, Pater noster responses, Ite/Benedicamus/Requiescant, blessing "Benedictio Dei omnipotentis" before the Last Gospel, no Leonine prayers | checked | Ordo pp. 191-193, Canon pp. 208-210; Rubr. gen. XVI.1; De modo XV.1-3 | OK |
| 19 | data/holyweek_text.js, data/holyweek.js, data/ashes.js | checked for Laus tibi / Deo gratias / non sum dignus / Suscipiat | their responses are the books' own text (OHS 1927, Hebdomada sancta 1959, Processionarium) | OK |
| 20 | "Sed libera nos a malo" at a Solemn / Conventual Mass | only one form was printed (the choir's chant; the Mass page had a dangling rubric "The ministers answer in a low voice:" with no line under it) | M39 p. 44, De officio ministrorum n. 24 (the ministers, submissa voce); Graduale O.P. 1928 p. 139* (the choir; also the Missal's Appendix chant) | Joseph 17:28: print both. Mass page and priest's booklet (app.js sung Pater): rubric "The choir sings ℟. Sed líbera nos a malo (Graduale O.P. 1928, p. 139*); the deacon and the other ministers answer it in a low voice (Missale O.P. 1939, p. 44, n. 24):" + the ministers' line (the old Ritus rubric is not repeated). Choir booklet: the same under "Ad Pater noster". People's booklet: the same at Solemn / Conventual Masses, "the choir sings" only at a Sung Mass. A Low Mass is unchanged (the server answers, Ordo p. 209) |

## Questions for Joseph
None open. Both questions were answered at 17:28: (1) customary postures, labelled; (2) both forms of Sed libera nos.

## FILES FOR THE BIG PUSH (D's edits; all node --check clean)
- data/ordo.js: regenerated by tools/rubrics/ordo_directions.py. Last Gospel ℟. Deo grátias (end.lines and end.adv);
  commSimple rubrics with cite; Last Gospel English "(Here all genuflect.)".
- tools/rubrics/ordo_directions.py: line ~528 X(E, 'Deo grátias') with its citation; lines ~136-140 the commSimple cite.
- tools/rubrics/ordo_texts.json: Last Gospel English "(Here all genuflect.)".
- js/app.js: commRep() (~2214-2226; B added a comment in it), drawOrdo calls it (~2234), ProprOP.commRep, "divine
  institution" (sung Pater), and in the sung Pater noster (~2278-2290) the both-forms Sed libera rubric and line at a Solemn or
  Conventual Mass, with the Ritus rubric "The ministers answer in a low voice" skipped there.
- js/booklet.js: ordoLines A.commRep (~585); the choir booklet's Ad Pater noster rubric (Solemn/Conv); the people's booklet:
  POSTURE comment (customary) and the note at the start of buildCong; Low-Mass foot rubric; Pater noster Sed libera rubric;
  Conventual Communion heading; the it.inter Collect (Ember days 1939, a bug fix). The postures themselves are as at HEAD.
- RULINGS.md: the 17:05 "Restored" line under the 14:59 section.
- tools/handoff/scratch/massD_check.py (the browser check: mass | book).

## Tests (all under flock /tmp/browser.lock; after the 17:28 changes)
- tools/handoff/scratch/massD_check.py mass: Pent3 at 390x844 and 1300x900, 1939 and 1960, priest/choir/pews/friar,
  low/(sung)/solemn/conv: 0 bad. It checks for console errors, no Laus tibi, the Last Gospel Deo gratias (priest role), and
  both Sed libera forms at a Solemn or Conventual Mass.
- massD_check.py book: the people's booklet for Pent3 low/sung/conv in both calendars: 0 bad (Confiteor and "three times" in
  the Communion, the customary note).
- mass_sweep: cases 224 flagged 0.
- PDFs in /tmp/massD: pent3_cong_sol (18 pp.; page 2 checked by eye: the note above the Asperges), pent3_choir_sol 1939 (11),
  s0804_priest (14), quad1w_cong_low 1939 (19), plus the earlier pent3_cong, s0804_cong, pent3_priest and s0804_choir. All
  with no errors.

## RESUME HERE
Done. Nothing is left from the task. B confirmed that commRep works and that it has no 1960 branch (17:07 ruling).
ORDO.commConv60 is no longer used.
