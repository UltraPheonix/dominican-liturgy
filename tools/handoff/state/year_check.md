# year_check (final Mass check, 2027, both calendars) — helper state
Task: tools/check/year_check.py over 2027-01-01..2027-12-31, cal 1939 and 1960; report tools/check/year2027_report.md.
Raw output (resumable, one JSON line per day): tools/check/out/year2027_<cal>.jsonl. Rerun skips days already done.

## Progress
- 2 Dec: read README/RULINGS/checkers; writing the script.
- 3 Dec 00:05: script done (tools/check/year_check.py: mass / book / spot / report; analyser tools/check/year_report.py).
  Full run started in background: 1939 then 1960 (logs /tmp/yc/run1939.log, run1960.log). ~3-7 s/day.
- FIX applied: data/addiv.js, 16 English 2nd/3rd prayers (d3 or/se/pc, d7 pc, d16 or, d19 se, d34 se, d36 se, d38 or/se,
  bvmAdv se, bvmNat se, defPM or, defFr se/pc, defMis se) ended "…: through our Lord Jesus Christ, Your Son" AND got ec
  appended by moreText() -> "Your Son; through our Lord Jesus Christ, Your Son, who lives…". Partial dropped (mark kept);
  tools/audit/fixes/E1.json "new" updated to match (apply_fixes --dry: E1 all done). Backups /tmp/yc/*.bak.
- FIX applied: data/readings33.js Pasc0h[0].en (Acts 8:26-40: the labelled AI part was appended 20 times, 20416 chars ->
  2024) and Pent0h[0].en (Acts 8:5-8: "There was therefore great joy in that city." 23 times -> once).
  tools/audit/fixes/A2.json entries #192 and #166 "new" set to the same (their "new" held the repeats). apply_fixes --dry:
  all done except the old C3 C63pp add-conflict.
- 3 Dec ~00:45: 1939 Mass run DONE (365 days, out/year2027_1939.jsonl). 1960 run in progress (resumable).
- FIX applied: S0722 (St Mary Magdalene) Lesson Cant 3:2-5; 8:6-7 had NO English: Douay from bible/en added through a new
  fixes file tools/audit/fixes/Y1.json (1 entry) + apply_fixes.py (wrote only readings33.js). apply_fixes now shows 2
  add-conflicts, both C3.json masses.js (C63pp, C61ang): another helper's votive work, not mine.
- 3 Dec ~01:20: 1960 Mass run DONE. Re-running the days hit by the fixed data (doubled English, Pasc0h, Pent0h, S0722).
- FIX applied (js/app.js rubrics60, the "else if (isOffice)" branch, 1 line + 2 comment lines; node --check OK): 1960 feasts in
  Advent and Septuagesima-Lent had NO Gloria (g = !violet, violet = the season), e.g. Immaculate Conception, St Joseph,
  Purification, St Thomas, Apostles: now g is false only for a violet Mass of the day (vigil, Ember, Litaniis, Dec24).
  M65 R. 393 a / 394 b. ~29 days of 2027 re-run.
- 3 Dec: coordinator asked for no browsers for ~20 min (push sweep). Pending browser work: booklets (year_check.py book 1939/1960), spot (Kyriale mixing). Mass runs complete for both calendars.
- FIX applied: S0205 St Agatha named Introit: m39text with her name (M39 p. 376, read on the scan) via tools/audit/fixes/Y1.json
  (op add) + apply_fixes (masses.js diff = that one field only).
- Analysis done; report being written. STILL TO DO when the coordinator frees the machine: `year_check.py book 1939`,
  `book 1960`, `spot`, then add their results to the report (sections "Booklets" and "Kyriale mixing").
- browser free again (coordinator): running book 1939, book 1960, spot.
- 3 Dec ~01:10: booklets 1939+1960 (24) clean; spot (mixing) correct. Restarted the :8765 server (it was down after the
  push; :8768 left alone). REPORT DONE: tools/check/year2027_report.md. Task complete; summary sent to main.
