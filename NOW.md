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
**The builders produce the whole year 17 Dec 2026 - 31 Dec 2027 except 13 days** (367 of 380 live; list: tools/office/b24/built_days.txt).
**The 13 days left:** 27 Apr (B. Hosanna); 3-11 June (Sacred Heart and its octave, Purissimi Cordis, B. Diana); 27 July (BB. Joseph and Melchior);
2 and 3 Sept (S. Pius X; 2 Sept waits for its Vespers). **Found 17 Dec:** the Antiphonarium 1933 on the laptop has the supplement of May 1948
(pdf 1209-1221): the whole Sacred Heart Office and its octave, the same as the 1962 text already in fix/t1962.json (SCJ). So 3 June builds
(sancti24, 0 missing) and 4 June lacks only the Memoria of Purissimi Cordis. Still for Joseph: § 5.
**Who builds what (tools/office/b24/):** sancti24 = saints, Our Lady, the Lord, the Angels, the Dedication, octaves, Corpus Christi, Trinity, 31 Dec, 2-3 Jan,
3 and 4 Feb; adventus24 = Advent before 17 Dec; tempora24 = Sundays and ferias after Pentecost; season24 = Lent, Holy Week, Easter octave;
paschal24 = Low Sunday to the Ascension; pent24 = Ascension octave, Vigil and octave of Pentecost; souls24 = 2 Nov (and the Vespers of the Dead on 1 Nov);
proper24, advent24 = 17 Dec - 1 Jan. Texts not in the 1924 scan: fix/t1909.json (1909 text of the missing pages), fix/t1962.json (1962 text), both marked in the citation.
**The reader's slips:** tools/office/b24/fix/reading.json (words, ctx, split) and slips24.py (SIGNS, TAILS, PHRASES ...), applied to every row and named in its citation.
Misprints of the book are corrected only in MISPRINTS (assemble24.py), each with its note and the page that shows the right form.
**Checks for every build:** check54 (0 but EN-LATIN), tools/check/rubric_in_text.py, orank_rules54.js, one clean build twice and one shuffled, all identical
(PYTHONPATH=<shuf> B24_GLOB_SEED=n), live Latin diff; a day built alone must come out the same as in the whole run (F_OWN in sancti24.py was the bug of v538);
tools/check/witness54.py = the text beside the 1909 and 1962 Breviaries and the Vulgate (finds wrong words that are words too);
tools/check/coverage54.py A B FILES = printed texts of pages A-B that no built day uses; tools/check/entry_used.py = the same for one feast.
**Chant (both Offices):** tools/chant/match_offices.py ties a score to the letters of its text (data/chant/office.json); run it with --write after every
change of the texts, --ties to see ties whose text changed. score_text.json = GregoBase's letter slips; variants.json = a word that differs in the Antiphonary
(a note is shown); "7239~Simon" = a score with "N.", the name set under it. The notes of the GregoBase scores are NOT compared with the printed books yet.
**1909:** the laptop's reading of both volumes (breviarium_1909_v1/v2, labels_1909_*) has the missing pieces; tools/b09/read09/ + fill09.py (started) fill the gaps
in the day files after build.py.
**NEXT:** 3-4 June; the 1909 gaps (fill09.py); the notes of the 1933 scores against the scan; Matins chant; Joseph's answers; the nightly laptop run
(tools/build_all.sh, built_days.txt) and the weekly full check (TODO § 6).
Helper notes and page quotes: tools/office/b24/notes/.

## 5. Open questions for Joseph
- **The 13 days left (asked 17 Dec, 14:40):**
  1. Sacred Heart and octave (3-11 June): the Ordo 1944 names antiphons ("Factum est cor meum", "Discite a me"), Compline "Salva nos" and lessons ("At certe",
     "Quodsi ad utramque") of a supplement that we do not have; the 1962 Office is another text. May the Antiphonarium 1933 and the Matutinum 1936 be fetched from his Drive to look there?
  2. Purissimi Cordis B.M.V. (Saturday after, 5 June): in the same supplement; was it still kept in 1954 beside 22 August?
  3. B. Diana (9 June): pp. 1328-1329 missing; the 1909 legend has two lessons, the 1924 book three.
  4. B. Hosanna (27 Apr) and BB. Joseph and Melchior (27 July): no lessons in our books.
  5. S. Pius X (3 Sept; 2 Sept waits for its Vespers): the 1962 Breviary has one lesson; the 1954 Office needs three in the II Nocturn.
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
  (only lines with no English); Latin checked unchanged; check54 EN-LATIN 72 -> 32; orank 0.
- Joseph's answers (17 Dec): published/human English as printed (the Missal's "You" stays); AI uses thee/thy; Scripture
  references put into English; adapted Douay-Rheims marked "AI (from Douay-Rheims)".
- Done: site English (295 lines, 38 misaligned ones dropped) + the 159 commonest lines (v524); December, 17-31 Dec
  (729 lines first used then, 2,075 places; v526): check54 EN-LATIN 32 -> 9 (the 9 are reading headings used later).
  Next: January 2027, then on by month.
- December: 35 more lines left in preparation because the Latin looks wrong (each with its day in en24.json "wrong",
  e.g. 25 Dec "Multipicásti", "peccátsis", "Héróde"; 28 Dec "incipiénτis"); 3 more unsure. The Missal's S1228 collect
  reads "vite" (for vitiórum), kept as printed.
- Left in preparation (Latin looks wrong; for the eye check): p. 51 "T Si sit alius" (stray T); p. 52 O lumen "veritáti,
  castitáti, beáti"; pp. 48-49 "1 Quando autem Frater" (stray 1); p. 56 "Dó-- minus"; pp. 9-10 "herditáti". Unsure: p. 81*
  "Et impetrátam". All listed in en24.json under "wrong" and "unsure".
