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

## 4. Next steps (17 Dec 07:30; RESUME HERE in a FRESH chat: this one is too long to be cheap)
17 Dec morning (v511-v512): live 80 days. Added in sancti24: Our Lady's Saturday Memoria after the Purification (Officium
parvum, p. 143*); Saturday I Vespers of the Sundays after Pentecost (tempora24.sunday_v1); § XXVI.2 Alleluia in solemn
octaves; the Sunday's Memoria (sunday_mem); Memoria from a feast's own Office (auto_mem_own); saints in Lent (lent_homily,
lent_feria_mem; blocked next by: no Scripture for the I Nocturn in Lent, transferred Blesseds, ranks). PASCHALTIDE: the Paschal
Common's core, pp. 126*-127*, is MISSING from the scan (pdf 2025 = 125*, 2026 = 128*); the 1909 Paschal Commons (labels_1909_v2_commune
*_tempore_paschali) are much longer and laid out differently, so they cannot simply stand in: JOSEPH'S RULING (17 Dec 2026, 07:40): use the 1909 Paschal Common
(labels_1909_v2_commune *_tempore_paschali) for pp. 126*-127*, marked "1924 pages 126*-127* missing from the scan: text of the 1909 Breviary";
keep every 1924 rule that survives (p. 125*, pdf 2025; p. 128*, pdf 2026). NEXT STEP: Paschaltide saints (28 days) with this ruling. Remaining INCOMPLETE days (30) each lack a different Memoria (octaves: their
antiphons are not stated in the general rubrics; plural Confessors; transferred Blesseds; names); see year/status.json.
Live 1954 (v503-v510): 17-30 Dec, 1 Jan, 4-31 Jan, and 31 days Feb-Oct 2027 = 77 days. Every live day passes check54 (English
deferred), PAGE-CITE, rule probes, browser check; rebuild rule: two passes from clean (English fills in on the 2nd; Latin identical).
Builders (all on main, tools/office/b24): assemble24, proper24, sancti24 (saints + Lent code), tempora24 (`build DATES --out DIR`),
season24 (Lent ferias; Triduum/Easter octave built but FAILING checks: ANT-REPEAT, COMPL-PSALMS, LAUDS/VESP-CAP, hymns: review on the
pages whether the checker or the builder is wrong).
Whole-year trial: tools/office/b24/year/rerun.py (--months 2027-02,... | --all-status INCOMPLETE | DATES) -> year/status.json
(17 Dec: ~61 CLEAN, ~26 INCOMPLETE (a Memoria "in præparatione"), ~9 FAILING, ~268 NOT BUILT; reasons in status.json "why").
Set up first (re-create on a new container): worktree from origin/main; /home/claude labels+b24pages+b1924 (tools/setup_session.sh);
engine dump for 2027: `node tools/office/orank_dump.js 2027 > /tmp/h2d/engine2027.json` (rerun.py reads it; check the format).
Order (largest blocks first): (1) Paschaltide Commons, pdf 2025-2027 (28 feasts; rules printed there: Apostles/TD I-II full Office
from the Paschal Common; others "tres Psalmi ... cum una sola Antiphona"; Memoria antiphons Fíliæ Jerúsalem / Lux perpétua /
In civitáte); (2) Lent saints: I Nocturn lessons in Lent ("no Scripture for DATE"), transferred Blesseds with no label (S0214, S0111b,
S0215, S0819b, S0303b), engine titles not matching labels (02-12, 02-19, 03-01), TD/TD1/TD2 in Lent, Ash week, Passiontide;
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
  (only lines with no English); Latin checked unchanged; check54 EN-LATIN 72 -> 32; orank 0.
- Joseph's answers (17 Dec): published/human English as printed (the Missal's "You" stays); AI uses thee/thy; Scripture
  references put into English; adapted Douay-Rheims marked "AI (from Douay-Rheims)".
- Done: site English (295 lines, 38 misaligned ones dropped) + the 159 commonest lines (v524); December, 17-31 Dec
  (729 lines first used then, 2,075 places; v526): check54 EN-LATIN 32 -> 9 (the 9 are reading headings used later).
  January 2027 (1,077 lines first used then, 2,527 places): check54 EN-LATIN 9 -> 1; orank 0; builds identical x3.
  From 17 Dec 07:54 (Joseph: "From now on put the English in a PR") each month goes in a pull request, not to main.
  January: branch english-1954-jan (pull request 10). February 2027 (91 lines first used then, 153 places): branch
  english-1954-feb, on top of January; EN-LATIN stays 1, orank 0, builds identical x3. 12 Feb lines held (e.g. 8 Feb
  "justíttiam", 26 Feb rubric "Infra I et II Hebdomadam:" run into the chapters). March 2027 (68 lines first used then,
  106 places): branch english-1954-mar, on top of February; check54 EN-LATIN 1 -> 0, orank 0, builds identical x3.
  9 Mar lines held (e.g. 14 Mar "defénson", 15 Mar "cultárum" for "culpárum"). Next: June, then on by month.
- January: 105 more lines left in preparation because the Latin looks wrong (each with its day in en24.json "wrong",
  e.g. 1 Jan "circircumsisiónem", 20 Jan "Sánuine", 31 Jan a lesson split in two with its first half marked as a label);
  1 more unsure (15 Jan cue "In.").
- December: 35 more lines left in preparation because the Latin looks wrong (each with its day in en24.json "wrong",
  e.g. 25 Dec "Multipicásti", "peccátsis", "Héróde"; 28 Dec "incipiénτis"); 3 more unsure. The Missal's S1228 collect
  reads "vite" (for vitiórum), kept as printed.
- Left in preparation (Latin looks wrong; for the eye check): p. 51 "T Si sit alius" (stray T); p. 52 O lumen "veritáti,
  castitáti, beáti"; pp. 48-49 "1 Quando autem Frater" (stray 1); p. 56 "Dó-- minus"; pp. 9-10 "herditáti". Unsure: p. 81*
  "Et impetrátam". All listed in en24.json under "wrong" and "unsure".
