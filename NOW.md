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

## 4. Next steps (17 Dec 2026, RESUME HERE)
17 Dec: **Paschaltide saints done** (paschal24.py, 5 Apr-14 May 2027; 27 Apr held, § 5). **Lent done**: Ash Wednesday to the Wednesday of Holy Week
(10 Feb-24 Mar 2027) live except 11 Feb (Our Lady's Common). Live 1954: 155 days.
**How Lent is built:** saints of every rank in sancti24.py (`_auto`: F from the Common, BIG with parts of its own; `lent_homily`,
`n1_cue` "Post Cineres Lectiones ...", `compline_quad`; `fps` = own hymns but the feria's psalms, § XII.6); Ash Wednesday = feria_sept(ash=);
ferias and Sundays, Passion and Palm Sunday, Monday to Wednesday of Holy Week in season24.py. Page quotes: notes/pagequotes_lent.md.
**The reader's slips (all days):** corrections in tools/office/b24/fix/reading.json (words, ctx) and slips24.py (PHRASES, TAILS), applied to every row by
assemble24.Day.add and named in its citation. For every new day: look for slips (tools/check/word_diff24.py `days FILES`, `scan PAGES`), read
the doubtful words on the page, add them.
**NEW CHECK: `python3 tools/check/rubric_in_text.py FILES`** (must give 0): rubrics the book prints after a prayer had been read into the
prayed text on live days ("Utrumque Completorium de Dominica.", "Duplex Deus, qui ..."), hymns lacked their last strophes (S. Pius V, S. Antoninus,
Crown of Thorns, S. Peter Martyr, S. Francis), and SS. Peter and Paul and S. Laurence had the prayer of I Vespers all day: all corrected.
**NEXT: (3) Our Lady's feasts** (in work: sancti24 fam 'BVM', pp. 1*-12*), then the Lord, the Angels, the Cross, the Dedication.
Set up first (re-create on a new container): worktree from origin/main; /home/claude labels+b24pages+b1924 (tools/setup_session.sh);
engine dump for 2027: `node tools/office/orank_dump.js 2027 > /tmp/h2d/engine2027.json` (rerun.py reads it; check the format).
Order: (1) Paschaltide and (2) Lent done;
(3) feasts of the Lord/Angels/Cross (14), Our Lady's Common p. 1* (6) and her Saturday Memoria by season (Officium B.M.V. in
Sabbato pdf 2027-2028; 6), Advent saints (11); (4) the Memoriae still "in præparatione": Dominica (tempora24.sunday_units),
octaves, Dedication, BVM feasts, plural Confessors (no Common set up: never use the single Confessor's); (5) Holy Week/Easter checks;
(6) 1962 feasts, missing pages (1909 text), 31 Dec, 2, 3 Jan. Then the nightly laptop run (tools/build_all.sh, built_days.txt).
Helper notes and all page quotes read on the images: tools/office/b24/notes/ (handoff_h2d, _f1b, _f1c, _s3, pagequotes.md).

## 5. Open questions for Joseph
- p. 51 prints "requiescámus in in pace" (printer's error; p. 388 has "in pace"): correct or keep?
- Blesseds in a Common: "sanctæ N." -> "beátæ"?
- Pretiosa "In princípio" fallback (p. 21) vs the feast's Gospel (p. 395).
- Do Scripture references ("Cap. 2", "Eccli. 45") count as Latin in the English column?
- Antiphon doubling on lesser days (§ XIX), when H2's research is in.
- B. Hosanna de Catharo (27 Apr): the Ordo 1944 has "Lect. 2-a et 3-a propr."; she is not in the 1924 nor the 1962 Breviary. Does Joseph have the
  lessons (a supplement after 1934)? Her prayer is from the Missal of 1939, p. 420.
- St Joseph's octave day prints "R. iij Festi" after lessons ij and iij: kept as printed.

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

## 8. English for the 1954 days (en24 thread; only this thread edits this section)
- 17 Dec (v524): tools/office/b24/en24.json, keys t|/n|/h|/r| + normalised Latin (<c> marks out); each line: en, src,
  kind "published" or "AI" (and "AI (from Douay-Rheims)" where the Breviary changes Scripture), n, first day, pass2 date.
  english() in assemble24.py: day's own former file, then en24.json, then orig/. Live days filled by script line by line
  (only lines with no English); Latin checked unchanged.
- Joseph's answers (17 Dec): published/human English as printed (the Missal's "You" stays); AI uses thee/thy; Scripture
  references put into English; adapted Douay-Rheims marked "AI (from Douay-Rheims)". From 17 Dec 07:54 ("From now on put
  the English in a PR") the English goes in pull requests, not to main.
- Done: the daily lines (v524); December (v526). On v527 (the reader's slips corrected): the English of 89 lines refiled
  under the corrected Latin (entries carry "refiled_from"); 111 lines held for slips now corrected, 79 of them translated
  (batch fix1); December to March complete. The earlier pull requests 10, 11, 13 were built before v527 and are replaced.
  116 live days, 3,800 places filled; check54 EN-LATIN 9 -> 1; orank 0; builds identical x3.
  Paschaltide (5 Apr-14 May, pull request on top of the above): 992 more lines (batches pas0-pas13; Douay-Rheims,
  1959 Missal, AI marked), 3,582 places; check54 nothing new; orank 0; builds identical x3. December to 14 May complete
  except held lines.
  June-August (pull request on top of Paschaltide): 286 more lines (batches jja1-jja4), 537 places; check54 nothing
  new; orank 0; builds identical x3.
  September-October (pull request on top of June-August): 293 more lines (batches so1-so5), 405 places; check54 nothing
  new; orank 0; builds identical x3.
  Second pass (pull request on top of September-October): every AI line checked by script for Latin left in the
  English, missing or extra "But thou, O Lord", asterisks, numbers and Roman dates; 3 wordings made consistent
  ("Here beginneth" x2, "Tractate"), marked pass2 in en24.json, refiled in 3 places. apply.py --old refiles changed
  English. Stack rebuilt on main 6f7a466 (v531-v535). Open: the long-tail eye check of AI lessons and hymns.
- Left in preparation because the Latin looks wrong: 145 lines (65 Dec-Mar, 49 Paschaltide, 17 June-August, 14 Sept-Oct), each with its day and the
  slip in en24.json "wrong" (e.g. 14 Jan "Prote" for "Pro te", 20 Jan "Mitatóres", 22 and 24 Jan rubrics run into the
  prayer). 6 unsure (en24.json "unsure"). The Missal's S1228 collect reads "vite" (for vitiórum), kept as printed.
- 17 Dec, rebuilt on main v536 (Lent 10 Feb-24 Mar added; rubrics cut from texts; 289 Psalter slips corrected): en24
  refiled under the corrected Latin (refile.py now also applies slips24.rubrics; 51 held lines now read correctly and
  leave the held list, 94 held). All earlier English (Dec-Oct, second pass) applied to the 155 live days: 10,182 lines.
  check54 nothing new, EN-LATIN 35 -> 7; orank 0; builds identical x3. Replaces pull requests 14, 15, 16, 18, 19.
  Left: 1,032 different lines (about 900 of them February and March, mostly Lent), next pull requests.
- 17 Dec, outside Lent: the 53 lines the corrections changed. 46 translated (19 collects from the 1959 Missal, 15
  Scripture lessons from Douay-Rheims, the rest AI), 45 day files, 145 lines; 4 more held (5 Apr 'te duc', 25 Apr
  'h - bébant', 29 Jun 'O lívæ', 10 Aug 'existinguere'), 98 held. check54 nothing new; orank 0; builds identical x3.
  Left: Lent, 891 lines.
- 17 Dec, Lent 10–28 Feb: 424 of 436 lines translated (28 collects from the 1959 Missal, 15 Scripture lessons from
  Douay-Rheims, the rest AI), 33 day files, 901 lines; 12 held for suspect Latin (110 held in all, 7 unsure). Three
  rubrics at Prime and None put fully into English, so EN-LATIN went from 7 to 4. orank 0; builds identical x3.
  Left: Lent in March, 455 lines.
- 17 Dec, Lent 1-24 Mar: 432 of 455 lines translated (37 collects from the 1959 Missal, 38 Scripture lessons from
  Douay-Rheims, 29 of them adapted and marked AI, the rest AI), 29 day files, 714 lines; 23 held for suspect Latin
  (133 held in all, 7 unsure). check54 unchanged (EN-LATIN 4); orank 0; builds identical x3.
  Left: nothing on the live b24a days; new days get English as they go live.
