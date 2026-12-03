# rubric_audit (rubric-by-rubric audit, 1939 + 1960) — helper state
Task (3 Dec 2026): every numbered paragraph of the M39 rubrics (rubrics.html ids) and of the M65 1960 rubrics:
affects the site? -> implementation (function) -> test date(s) under `flock /tmp/browser.lock` -> verdict
OK / WRONG / NOT IMPLEMENTED / N.A. Report: tools/check/rubric_audit.md. DO NOT FIX (another helper fixes).
Report to main after: Rubricae generales; Ritus servandus (Modus/Varia/Ministri/Communio/Praeparatio); De defectibus.

## Tools (mine)
- tools/handoff/scratch/rubric_audit/extract.py -> paras.tsv (id, printed page, Latin, English of every rubrics.html para)
- tools/handoff/scratch/rubric_audit/ordorefs.js -> which data/ordo.js lines cite each rubric id
- tools/handoff/scratch/rubric_audit/probe.py CAL FORM DATE... [-- JS]: ONE Chrome page, summary per date (run under flock)
- tools/handoff/scratch/rubric_audit/yr.py 1939|1960: one line per day from tools/check/out/year2027_<cal>.jsonl
- Ordo 1944 parsed: tools/ordo44/ordo1944.json (text per date)
- M65 text: tools/cal60/m65_rubricae_ocr.txt (nn. 1-125 general, 241-~530 Missal; Breviary part absent)

## Progress
- 3 Dec: read README, RULINGS, year2027_report, BROWSER_LOCK. Tools written. Started Rubricae generales.

## Progress (second helper, took over 3 Dec 2026 after section 1)
- Section 2 Ritus servandus DONE (171 rows; OK 125, WRONG 17 = 7 bugs, NOT IMPL. 6, N.A. 23), written into
  tools/check/rubric_audit.md before "Questions for Joseph"; Q5, Q6 added. Builder: scratch/rubric_audit/ritus_verdicts.py.
- Probes: /tmp/ra/probe2.py (CAL 'FORM' SECS DATE...: ordoLinesOf with rub=full), /tmp/ra/probe3.py (DATE@KEY shows KEY);
  /tmp/ra/dump.js REGEX (paragraph Latin + ordo.js lines citing it). /tmp is not kept: copies in scratch/rubric_audit/.
- Next: section 3 De defectibus (defectus-*), then section 4 M65 (tools/cal60/m65_rubricae_ocr.txt).
- Section 3 De defectibus DONE (79 rows: N.A. 78, NOT IMPL. 1 = IX.4 Christmas ablutions, M39 pp. 19-20). Q7 added.
  Builder: scratch/rubric_audit/defectus_verdicts.py. Next: section 4 M65.
- Section 4 M65 DONE (371 rows: OK 252, WRONG 7 = 6 bugs, NOT IMPL. 16, N.A. 96). Q8 added. Builder: scratch/rubric_audit/m65_verdicts.py
  (+ m65paras.py, which splits the OCR). AUDIT COMPLETE (sections 1-4); nothing fixed, nothing pushed.
