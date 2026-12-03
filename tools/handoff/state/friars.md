# "For friars" helper state (3 Dec 2026)
Task (coordinator): Joseph: "add a rubric selection 'for friars' which will enable friars only rubrics such as prostration
on the forms during the canon and such". Collect every Mass rubric addressed to the friars in choir (M39 Rubr. gen. +
Ritus servandus, M65, any Caeremoniale O.P.) -> tools/friars/rubrics.md; then an Options setting "For friars" (hash
persisted) that shows them in red in the Order of Mass, both calendars. Files: tools/friars/*, small edits in js/app.js,
index.html, booklet.html if needed. No push.

## Progress
- 3 Dec: read README, RULINGS, state files. Collecting.
- 3 Dec ~00:20: coordinator: primary source Caeremoniale O.P. 1869 (Jandel) /home/claude/dl/caer/caer1869.pdf (no text
  layer; pdf = printed + 16 around pp. 195-385; my OCR in /tmp/caer/hi/p-NNN.txt, 300 dpi). Cite "Caer. O.P. 1869, n. X,
  p. Y". 1939: where Caer. and M39 differ, follow M39 and note it. English 1877 ceremonial (/home/claude/dl/caer/
  ceremonial-1877.pdf) for cross-check / English wording only.
- Coordinator: another helper puts the Caer. into rubrics.html with anchors rubrics.html#caer-<chapter>-<n>; id scheme
  in tools/caer/ids.md (not yet there). Link once it exists; until then page number only. TODO list of citations below.
- Caer. map: P. II? Art. II "De ordine et habitu servando in Choro in celebratione Missae Conventualis" pp. 195-201
  (pdf 211-217); Art. IV inclinations etc. "a Fratribus qui Altari non deserviunt" pp. 209-228 (pdf 225-244; §VI
  prostratio super formas, §VII venia); Art. VI De sacra Communione pp. 379-388 (pdf 395-404). M65: Ritus pdf 20-27.
- 3 Dec ~00:45: sources READ. M39 pp. 40-47 (De officio ministrorum in Missa majori; De sacra Communione), Caer. 1869
  nn. 683-707 (pp. 195-202), 736-806 (pp. 209-228), 1308-1315 (pp. 379-382); M65 pp. xlvi-l (OCR /tmp/fr/x2[4-6]*_[LR].txt,
  pdf 24-26 split halves). M65's Ritus is the 1965 form (Ecce Agnus Dei directly, "Corpus Christi. Amen", oratio
  fidelium): no Confiteor/venia, no "super formas" for non-communicants. Next: write tools/friars/rubrics.md, then code.
- 3 Dec ~01:20: tools/friars/rubrics.md WRITTEN (F01-F47, day classes A/B/C from Caer. nn. 787-789, differences table,
  questions Q1-Q6). Next: data/friars.js (lines by section, keyed to F ids) + small app.js hooks:
  (1) drawSection: inject friars lines before the showLine filter (covers drawOrdo, rAs strip, and the priest's booklet
  via ordoLinesOf); (2) holds(): on.fr; COND_LABEL.fr = 'Friars'; (3) writeHash fr=1; init reads opts.fr before HWP/BOOKP/main;
  (4) markBar sets #chkFr; listener. index.html: checkbox in #rubopts + script data/friars.js; booklet.html: script + checkbox.
- 3 Dec ~02:00: BUILT (local, not tested yet): data/friars.js (60 lines, F01-F47); js/app.js: friarsOn/friarsProstr/friarsX/
  friarsLines block before drawSection, drawSection hook, rubLine tag 'Friars', writeHash fr=1, readHash whitelist 'fr',
  init state.fr before HWP, markBar #chkFr, listener; index.html checkbox #chkFr in #rubopts + script; booklet.html,
  holyweek.html script; sw.js precache; style.css 3 rules at the end. Next: browser tests.
- 3 Dec ~02:40: TESTED in Chrome (playwright, /tmp/fr/pw*.py, cases /tmp/fr/c*.json, shots /tmp/fr/shots/): 1939 + 1960;
  Low/Sung/Solemn/Conventual; on/off; desktop 1280 + phone 390; Lent feria (A), Duplex (C), Sunday + Asperges, Requiem (A,
  no Pax), BVM votive with Salve sancta parens (B), Paschaltide, Christmas (Pax by subdeacon), 1960 Ember Wed and Pent4
  feria (A, no Pax); toggle click on/off rewrites the hash; priest's booklet 30 lines with fr=1, 0 without; holyweek.html
  Quad6m 19 lines. 0 console errors. Fixed: dayRank has no .sd (pax used sun||dup); F38 wording; F46 !req.
  Next: mass_sweep, report.
- TODO (link once tools/caer/ids.md exists; anchors rubrics.html#caer-<chapter>-<n>): the Caer. citations in data/friars.js
  'cite' fields (printed after each line by js/app.js friarsLines as text). Plan: give friarsLines a link per n. (or set
  'ref' to the caer ids so rubLine's ⓘ opens them, if the other helper adds them to data/rubtext.js). Citations:
  - Caer. O.P. 1869, nn. 683-684, pp. 195-196  [F01]
  - Caer. O.P. 1869, nn. 686, 752, pp. 196, 214  [F02]
  - Caer. O.P. 1869, n. 758, p. 215  [F03]
  - Caer. O.P. 1869, n. 687, p. 197  [F04]
  - Caer. O.P. 1869, n. 689, p. 197  [F05]
  - Caer. O.P. 1869, n. 707, p. 202  [F09 F26]
  - Caer. O.P. 1869, nn. 689, 691, pp. 197-198  [F06]
  - Caer. O.P. 1869, n. 775, p. 220  [F08 F15 F21]
  - Caer. O.P. 1869, nn. 690-691, pp. 197-198  [F10]
  - Caer. O.P. 1869, nn. 691, 741, pp. 198, 211  [F11]
  - Caer. O.P. 1869, n. 759, p. 216  [F12 F46]
  - Caer. O.P. 1869, n. 691, p. 198  [F13]
  - Caer. O.P. 1869, n. 767, p. 218  [F14 F43]
  - Caer. O.P. 1869, n. 787, p. 223  [F14 F43]
  - Caer. O.P. 1869, nn. 691, 775, pp. 198, 220  [F16]
  - Caer. O.P. 1869, n. 692, p. 198  [F18]
  - Caer. O.P. 1869, nn. 695-697, p. 199  [F19]
  - Caer. O.P. 1869, n. 699, p. 200  [F20]
  - Caer. O.P. 1869, n. 775, pp. 220-221  [F22]
  - Caer. O.P. 1869, n. 700, p. 200  [F23]
  - Caer. O.P. 1869, n. 701, p. 200  [F24]
  - Caer. O.P. 1869, n. 701, pp. 200-201  [F25]
  - Caer. O.P. 1869, nn. 702, 749, 777, pp. 201, 213, 221  [F27]
  - Caer. O.P. 1869, nn. 702, 749, pp. 201, 213  [F27]
  - Caer. O.P. 1869, n. 703, p. 201  [F28]
  - Caer. O.P. 1869, n. 686, p. 196  [F29 F37]
  - Caer. O.P. 1869, nn. 704, 759, pp. 201, 216  [F30]
  - Caer. O.P. 1869, n. 704, p. 201  [F31]
  - Caer. O.P. 1869, nn. 705, 787-788, pp. 201, 223-224  [F32]
  - Caer. O.P. 1869, nn. 705, 741, 778, pp. 201, 211, 221  [F33]
  - Caer. O.P. 1869, nn. 705, 789, pp. 201, 224  [F34]
  - Caer. O.P. 1869, n. 705, p. 201  [F35]
  - Caer. O.P. 1869, nn. 705, 707, pp. 201-202  [F35]
  - Caer. O.P. 1869, nn. 690-691, 705, pp. 197-201  [F36]
  - Caer. O.P. 1869, nn. 686, 705, pp. 196, 201  [F37]
  - Caer. O.P. 1869, nn. 791, 796, pp. 224-225  [F39]
  - Caer. O.P. 1869, n. 1314, p. 381  [F40]
  - Caer. O.P. 1869, n. 806, p. 228  [F41]
  - Caer. O.P. 1869, n. 705, p. 202  [F38]
  - Caer. O.P. 1869, nn. 691, 706, pp. 198, 202  [F43]
  - Caer. O.P. 1869, n. 749, p. 213  [F44]
  - Caer. O.P. 1869, n. 706, p. 202  [F45]
  - Caer. O.P. 1869, n. 776, p. 221  [F47]
- 3 Dec ~02:50: mass_sweep (port 8768) cases 224 flagged 0 (after all edits). Coordinator asked for no browser for 20 min
  from ~02:50: none launched since. DONE apart from the linking TODO and Joseph's answers to Q1-Q6 (tools/friars/rubrics.md).
- 3 Dec (caer helper 3): Holy Week lines FH1-FH17 in data/friars.js (1939 holyweek.html; js/app.js friarsHw), listed in
  tools/friars/rubrics.md "Holy Week, 1939"; each cites Caer. and links rubrics.html#caer-<n>. Chrome (under lock): Quad6 2,
  Quad6t 1, Quad6w 1, Quad6h 4, Quad6f 7, Quad6s 5 lines with fr=1, none with fr=0; no console errors.
