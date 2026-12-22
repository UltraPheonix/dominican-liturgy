# Second round, 22 Dec 2026 (from 01:25). Read this first, then BRIEF.md (data format, toolbox), FIXBRIEF.md (pipelines; for fixers) and RESOURCES.md (laptop, Drive).
Joseph's words: "everything has to be accurate and perfect"; "just keep going and don't pause"; "The rubrics, both in the general instruction and the daily particular rubrics, need to be
followed for each perfectly"; "Make sure that the 1909 rubrics are used for 1909 and 1924 for 1924, do not mix them up at all."

ACCURACY BEFORE SPEED
- Every correction is seen on the PAGE IMAGE of its own book, and carries § and page (and pdf number) in the comment of the rule or file. Machine text only finds the place.
- Never guess, never invent, never fill from memory. What cannot be read or proved stays as it is, or marked; say so.
- 1909 Office: Breviary 1909 (2 vols, with its errata v1 pdf 1559 / v2 1367 and "Mutanda et addenda" v1 1560 / v2 1368), Completorium 1911, Ordos 1913 and 1916, Cæremoniale 1869, Martyrology 1890.
  1954 Office: Breviary 1924 (with "Mutanda et corrigenda" pdf 2129), Antiphonarium 1933, Matutinum 1936, Martyrology 1925, Ordo 1944, Cæremoniale. Neither ever borrows a rubric from the other.
- Fix the CAUSE (a rule, or the source file), so that a rebuild gives the same. Never edit the checker to make it pass. Never work around a blocked action.
- Joseph's rulings (RULINGS.md, questions.json, rulings24.json) win, unless he later changed them; the 21 Dec entries of /tmp/qc/LEDGER.md are the newest.
- Report only what you really checked. Say plainly what you did not.

KEEP GOING: no questions to anyone. What only Joseph can decide: write it in your report under "For Joseph", leave that place alone, go on. If a step fails, note it and go on.
LEFT ALONE (they wait for Joseph): the Office of the Dead on the four Anniversaries; Psalm 44 on 5 Jan 1909 (p. 233 missing in the scan); the Circumcision's lessons (1909); borrowed texts he allowed on 16-17 Dec.

THE MACHINE: 2 CPUs, 8 GB, six helpers. One heavy process at a time each, with `nice`; a whole-year build of the 1909 takes 3 minutes; stream files; crop images to what you need (never whole
pages at high resolution); do not print big files into your context. The browser only under `flock /tmp/browser.lock`. The live version is v615; /tmp/wt-live is the read-only copy of it, and
q.py now reads that copy. Heavy comparisons can run on the laptop (RESOURCES.md; its rules hold).
Nobody pushes, nobody touches GitHub, nobody works in another's worktree, nobody starts agents. Save as you go: every finished group of corrections is written down in your report the moment it is
done (/tmp/qc/out/<name>/report.md), so that nothing is lost if the usage limit stops us. Work in deliveries: soonest dates first; hand back a delivery as soon as it is complete and clean.
Hand-back message: at most 350 words. The coordinator checks it on the page and publishes it; then you may be sent on to the next delivery.
