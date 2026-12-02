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
