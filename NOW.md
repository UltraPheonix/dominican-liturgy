# NOW: read this first in every chat; update it and push it before ending

Last updated: 16 Dec 2026, 20:50 Rome, after v495 (all helpers stopped and saved) (live = v494). Older handoff (Nov): tools/HANDOFF.md (history only).
Rules: RULES.md (all standing rules; read it). Master list: TODO.md (§ 5 eye check, § 6 the 1954 Office); read only the sections you need.

## 0. Setup in a fresh chat (tested 16 Dec: restores the work byte for byte)
1. Repo: add it with push access; clone to /home/claude/dominican-liturgy (some tools expect that path).
2. Stage from the laptop with device_stage_files, in one call:
   ~/Desktop/overnight/wip/env_1924.tgz, ~/Desktop/overnight/wip/wip_1216_final.tgz (newest wip_*.tgz),
   ~/Desktop/overnight/results/eyecheck_breviarium_1924.jsonl
   (word recheck only: ~/Desktop/overnight/results/recheck.tar; page images only when needed:
   ~/Desktop/overnight/b1924/b1924_partNN.pdf, view one page with pdftoppm -f N -l N -r 110 -png).
3. `cd /home/claude/dominican-liturgy && bash tools/setup_session.sh` -> book text and labels in /home/claude, worktrees
   /tmp/wt-h1 and /tmp/wt-h2 with the unpushed work, helper tools in /tmp/h1, recheck files in /root/.rc and /tmp/recheck,
   browser check ready. Every line must say "ok".
4. Go to § 4.

## 1. Where things stand
- 1954 Office (from the Breviarium S.O.P. 1924): 27 days live built from the book (src "b24a"): 17-30 Dec 2026; 1, 6, 7, 8,
  11, 14, 15, 16, 20, 27, 28, 29, 30 Jan 2027. 50 days partly 1924 (src "b24"), 349 still old text.
- The live days still have bugs found by the independent checker (TODO § 6 "LIVE BUGS"). They are FIXED IN CODE but not
  rebuilt or pushed (section 2). Do this first; 17-23 Dec are urgent.
- Independent checker in the repo: tools/check/check54.py + rubric_spec54.json (110 rules, § / page / quote each) +
  rubric_spec54_coverage.md. Written without seeing the builder code: a builder-fixer never edits it; a rule changes only
  after looking at the page.
- 1909 Office: TODO § 1-4 (unchanged since v481).

## 2. Unpushed work: laptop ~/Desktop/overnight/wip/wip_1216_final.tgz
Holds: wt-h1.patch and wt-h2.patch (git diffs on base 0896e81b = v492), wt-h1_untracked.tar, wt-h2_untracked.tar,
handoff_f1.md, handoff_h2.md, h1/ (pass.sh = full build, shuf/ = shuffle-test sitecustomize, wdiff.py, crop.py), h3/,
mt/ (model test), rc/ (word-recheck key + prompt), recheck/ answers.
Restore: done by tools/setup_session.sh (§ 0). By hand: stage the tgz, `tar -xzf` into /tmp/restore, then
  `git -C CLONE worktree add --detach /tmp/wt-h1 0896e81b && cd /tmp/wt-h1 && git apply /tmp/restore/wt-h1.patch && tar -xf /tmp/restore/wt-h1_untracked.tar`
  (same for wt-h2), and copy /tmp/restore/h1 to /tmp/h1 (pass.sh expects it there).
- wt-h1 = H1 + F1. Owns assemble24.py, advent24.py, proper24.py, merge_eve.py, js/orank.js.
  Done: deterministic english() (proved order-independent); "English in preparation" where no English; 12 Latin slips fixed;
  new days 01-04, 01-05, 01-09, 01-10 (Holy Family), 01-12, 01-13; Compline 25 Dec-4 Jan Sunday psalms (p. 271).
  F1 code fixes, dry-tested on 12-17..12-23 (check54 clean except EN-LATIN): blessings of three-lesson Offices by p. 390
  (assemble24.benedictions_three); Nunc dimittis once (pp. 51, 388); Compline psalm antiphon "Miserére mihi" (p. 50);
  Prime R. with Allelúia on Totum Duplex days in Advent (pp. 267, 343, 294, 214); no second "Orémus" at Prime (p. 31);
  Pretiosa prayer split from its rubric (p. 20).
  Left (details in handoff_f1.md): full rebuild (`bash /tmp/h1/pass.sh`); EN-LATIN headings; en_corpus.json to restore 235
  English lines; Prime-R. ruling into questions.json; Holy Family strophe (pp. 347, 368) vs checker DOXOLOGY; 01-04 Te Deum
  and ninth responsory (p. 343); "ut u pra" -> "ut supra" (p. 51); Compline incipit after Septuagesima comes from
  assemble24.compline (p. 49: "omisso Allelúia, dicitur Laus tibi Dómine").
- wt-h2 = January 14-31, ALL BUILT (sancti24.py; build_year54.py unchanged). Owns sancti24.py, build_year54.py. Details:
  handoff_h2.md. Sundays 17/24/31, Totum Duplex 18/22/23/25, Agnes 21 (Duplex), feria 26, St Margaret 19 (1962 pp. 868-873,
  by eye, rest from the 1924 Common pp. 99*-115*). Checker bugs fixed: LESSON-HOMILY, BLESS-ORDER (p. 390), Compline
  Allelúia after Septuagesima (locally: compline_sept; the shared cause is assemble24.compline's "Convérte nos" row),
  Prime R. with Allelúia on Totum Duplex (p. 343). Two passes byte-identical. Browser check must be rerun.
  H2 thinks these checker findings are wrong (Claude to decide by the page): 01-21 MAT-PSALMS (p. 1027); 01-23 Compline
  INCIPIT (p. 431); 01-24/31 INVIT-VENITE ("Venite" printed without accent, p. 431); 01-26 SAME-COLLECT (next feast's prayer).
  Open: Sunday Prime antiphon begun only (p. 22) vs the 16 Dec "in full" ruling; Margaret's one Nocturn over nine lessons;
  "Benedicámus Dómino, allelúia, allelúia" at Saturday Vespers before Septuagesima when of a feast (23 Jan).
  2027 trial (build_year54 dry): built 31, clean 29, flagged 1, failed 11, not handled 324 (breakdown in handoff_h2.md).
  Push list: sancti24.py, data/office/2027/01-14..01-31, orig/2027/01-{17,18,19,21,22,23,24,25,26,31}, dry/2027/01-14..31,
  questions.json, xcheck.json (merge with wt-h1's), NOT tools/check/*.
- Integration: fresh worktree from origin/main; take wt-h1's files and wt-h2's sancti24.py/build_year54.py; merge
  questions.json and xcheck.json rows; rebuild every built day; check54 clean; `node tools/check/orank_rules54.js` = 0;
  two byte-identical rebuilds (one with `PYTHONPATH=/tmp/h1/shuf B24_GLOB_SEED=7`); browser check
  (`SITE=http://127.0.0.1:PORT RITES=1954 flock /tmp/browser.lock python3 tools/check/office_page.py DATES`); push.

## 3. Word checks (TODO § 5)
- Model test (285 words): real errors Sonnet 4, Haiku 10, the old Opus eye check 7. Method: Sonnet and Haiku read every word
  independently; Opus looks only where they disagree; a word found nowhere else in the book is never accepted on agreement.
- Recheck of the old eye check (1,107 words on 99 sheets; laptop results/recheck/; key rc/key.json): Sonnet done
  (answers_sonnet_001.json, answers_sonnet_051.json); Haiku done r001-r004 only (answers_haiku_001.json). Next: Haiku
  r005-r099 (prompt rc/prompt.txt; one sheet at a time), Opus on disagreements, then APPEND corrections to laptop
  results/eyecheck_breviarium_1924.jsonl (never overwrite) and rebuild the affected days. 7 known corrections: mt/key_fixed.json.
  Then the 13,469 unchecked words on results/eyesheets/*.

## 4. Next steps, in order (16 Dec 23:12 plan; RESUME HERE: step 1b-1d, helpers F1b/H2d/C running)
Joseph 16 Dec 23:09-23:12: get the whole 1954 Office live tonight, zero accuracy sacrificed; skip English restoration
("English in preparation", never Latin); days go live after the gate, marked, then a weekly Wednesday-night scheduled task
does the full five-step check (RULES.md § 2, TODO § 6). Tonight's plan: (1) Dec-Jan fixed and pushed [F1b in /tmp/wt-h1,
H2d phase 1 in /tmp/wt-h2]; (2) sancti24 for the whole year [H2d phase 2, test Feb 2027]; (3) tools/build_all.sh +
compare_ordo44 widened [C in /tmp/wt-c, Sonnet], then the whole-year build and checks on the laptop; (4) Sundays and ferias
per annum. Notes: /tmp/handoff_f1b.md, /tmp/handoff_h2d.md, /tmp/handoff_c.md; quotes /tmp/pagequotes.md.
v503 (16 Dec 23:40): 17 Dec-13 Jan pushed from F1b checkpoint 86fd5367 (4, 9, 10 Jan held back). Scope now: F1b = tempora24.py locator
(Sundays/ferias per annum, Advent before 17 Dec) reusing H2 sunday_office(); H2d = sancti24 whole year; S3 = season24.py
(Septuagesima-Pentecost octave) in /tmp/wt-s3. Notes /tmp/handoff_{f1b,h2d,s3}.md. Builds run on the laptop once written.
Step 1a DONE 16 Dec 23:04: pass.sh exit 0; check54 17 Dec-13 Jan: 17-23 Dec only EN-LATIN errors; 01-04 TEDEUM-RANK +
RESP-REPEAT; 01-09/10 DOXOLOGY (Holy Family strophe). "in in pace" settled by RULES § 2 (misprint, p. 388), F1b applying.
Older detail below:
Put these steps in your task list at the start; tick TODO.md (date + version) as items finish; rewrite this section at every save.
1. Fix the live 1954 days and push (17-23 Dec first).
   a. `cd /tmp/wt-h1 && bash /tmp/h1/pass.sh` (full rebuild with F1's fixes; its sancti24 days use the OLD sancti24, ignore them),
      then `python3 tools/check/check54.py 2026-12-17 2026-12-18 ... 2027-01-13` on the Dec/early-Jan dates: only EN-LATIN may fail.
   b. F1's left items (handoff_f1.md "Not done"): en_corpus.json (restore the 235 English lines); EN-LATIN headings (ask Joseph
      whether "Cap. 2" / "Eccli. 45" count as Latin; meanwhile "English in preparation"); Prime-R. ruling into questions.json;
      Holy Family strophe (pp. 347, 368, pdf 425, 446) vs checker DOXOLOGY; 01-04 Te Deum + ninth responsory (p. 343, pdf 421);
      "ut u pra" -> "ut supra" (p. 51); Compline after Septuagesima: fix the shared row in assemble24.compline (p. 49) and drop
      H2's local compline_sept workaround if it becomes redundant (output must not change otherwise).
   c. Decide H2's 4 disputed checker findings by the page (§ 2): fix the builder, or show the page to justify the checker
      being wrong and record it (the checker is changed only with the page quoted).
   d. Integrate in a fresh worktree from origin/main: wt-h1's files + wt-h2's sancti24.py; merge questions.json/xcheck.json rows;
      rebuild: assemble24 12-17..12-23 --data; proper24 2026-12-24v; merge_eve; assemble24 12-24 --data; proper24 12-25..12-30,
      2026-12-31v, 01-01, 01-04..01-13 (and 01-05v) --data; sancti24 2027-01-14..2027-01-31 --data. Then all § 7 checks; push.
2. Haiku r005-r099; Opus on disagreements; apply corrections; rebuild.
3. 2027 trial run again on the laptop after step 1 (last: built 31, clean 29, flagged 1, failed 11, not handled 324),
   then the whole-year saints run there.
4. Sort the 79 day-by-day disagreements with the Ordo 1944 (tools/check/out/office54_days.json) by page.
5. 12-31 (St Silvester), 01-02 (Bl. Stephana), 01-03 (Holy Name + Zdislava; 1962 Breviary on the laptop pdfs/).
6. Next kinds of day: Sundays/ferias per annum, Septuagesima-Lent, Holy Week, Paschaltide, Pentecost, Our Lady's Saturdays,
   Advent before 17 Dec.

## 5. Open questions for Joseph
- p. 51 prints "requiescámus in in pace" (printer's error; p. 388 has "in pace"): correct or keep?
- Blesseds in a Common: "sanctæ N." -> "beátæ"?
- Pretiosa "In princípio" fallback (p. 21) vs the feast's Gospel (p. 395).
- Do Scripture references ("Cap. 2", "Eccli. 45") count as Latin in the English column?
- Antiphon doubling on lesser days (§ XIX), when H2's research is in.

## 6. Places
- Laptop (Mac M4 Max), ~/Desktop/overnight: pdfs/ (all books: breviarium_1924, breviarium_1962 pars prior/altera,
  martyrologium_1925, ordo_1944 ...); b1924/b1924_part01..07.pdf (pdf 1-380, 381-701, 702-1030, 1031-1351, 1352-1665,
  1666-1978, 1979-2192); b1924_read.tgz (raw page text); results/ (eyecheck, eyesheets, labels_all.tgz, b24pages.tgz);
  jobs/ (task queue); control centre on port 8765 (monitor_web.py, control_centre.html); wip/ (backups).
- Laptop jobs: Desktop Commander start_process (zsh); long jobs detached with os.setsid (see TODO § 11).
- 1924 page offsets: book p. ≈ pdf − 78 near pdf 468; ≈ pdf − 74 near pdf 1077; starred p* = pdf − 1898 (pdf 2027-2060).
- Pages missing from the 1924 scan: 868-869, 928-929, 936-937, 1328-1329, 126*-127*, 132*-133*, last part 32-33
  (use the 1909 text, marked "1924 page missing from the scan").

## 7. Rules, credits, limits (always; the full set is in RULES.md)
- Zero mistakes. Dominican books only; never invent text or chant. Every decision cites § and page, checked on the page image.
  Settle from the book; ask Joseph only what the book does not settle. Machine text stays marked; AI English marked "AI";
  never Latin in the English column. TODO.md: tick with date and version, never delete.
- Nothing goes live until check54, `node tools/check/orank_rules54.js` (0), two byte-identical rebuilds and office_page.py pass.
  Builder work never edits the checker. Work in /tmp worktrees; push only with `flock /tmp/push.lock tools/push_files.sh MSG files`.
- Credits: compute on the laptop; Opus only for rulings, builder/engine changes, second review; Sonnet for routine code and
  checks; Haiku for searches/lists; word checks = Sonnet + Haiku, Opus on disagreements; max 3 helpers; crop single lines,
  not whole pages; short replies. Start a new chat per chunk of work.
- "Save": helpers finish their edit and write a handoff; back up unpushed work (patches) to the laptop's wip/; update this file; push.
- Never: scans or page images on GitHub; pip install on the laptop; bypass Screen Time; delete on the Mac (move to
  _to_delete/); stop processes you did not start (pkill bracket trick); git reset --hard in the main clone; delete remote
  branches; downloads without Joseph's OK; .tgz files sent to Joseph.
