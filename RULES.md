# RULES: the standing rules of the project (read before any work; never delete a rule, mark it superseded)

Other files: NOW.md (current state, resume point), TODO.md (the one master list), RULINGS.md (Joseph's dated decisions, the full
log), tools/WORKING.md (sources, laptop details, pushing), tools/office/b24/questions.json (1954 rulings with page and quote).
If two files disagree, the newer dated decision of Joseph wins; then this file.

## 1. Goal
- dominicanrite.com (repo UltraPheonix/dominican-liturgy; every push to main goes live). A complete, perfect Dominican Office
  (1909, from the Breviarium O.P. 1909; and 1954, from the Breviarium S.O.P. 1924, Theissling), then Mass, chant, booklets.
  Users must be able to pray and chant every Hour of every day. Real people depend on it.
- Order (Joseph): all texts first, then chant; the volunteer review system and logins come last.

## 2. Content
- Absolutely zero mistakes. Dominican books only (pre-1955 rite; nothing from Roman books). Never invent text; never infer or
  reconstruct chant.
- Every decision quotes the rubric and the page (§ and page, pdf number), checked on the page image, not on machine text.
  Settle everything from the book ("whatever the rubrics say"); ask Joseph only what the book does not settle.
- Wherever the books differ on a rite, offer each form as an option; never choose silently.
- Text follows the printed page (spelling, accents). An obvious misprint is corrected only with a note and the page that shows
  the right form; otherwise kept as printed and flagged to Joseph.
- Machine-read text is marked "machine reading, not yet checked against the book" until eye-checked. AI English is marked "AI".
  Published human translations wherever they exist (1959 St Dominic Missal; Douay-Rheims psalms). Where no English exists:
  "English in preparation". Never put Latin in the English column.
- 1954 Office: feasts added after 1924 take their texts from the 1962 Breviary, marked as such. Pages missing from the 1924
  scan (868-869, 928-929, 936-937, 1328-1329, 126*-127*, 132*-133*, last part 32-33) use the 1909 text, marked
  "1924 page missing from the scan".
- Chant: always typeset (GABC), never scans; GregoBase Dominican scores first, then the 1862 Antiphonarium via the chant reader.
- Machine text goes live now, marked (Joseph, 12-13 Dec); it is eye-checked afterwards.
- Joseph, 17 Dec: the Paschaltide Common's pages 126*-127*, missing from the 1924 scan, are taken from the 1909 Breviary's Paschal
  Common, marked as 1909 text; the 1924 rules that survive on pp. 125* and 128* still govern.
- Joseph, 16 Dec: "Things can go live then fully checked." Days go live once they pass the pre-push gate (§ 3), still
  marked "not yet checked". When the whole year is live (the 16 Dec plan, steps 1-4), a weekly scheduled task on Wednesday
  night runs all five steps of § 3 on the coming week's days (Sunday-Saturday), pushes the page-backed corrections, marks
  the days that pass as checked, and lists for Joseph only what the book does not settle. Zero accuracy is sacrificed.

## 3. When a day counts as checked (all five)
1. Every word matches the page image. 2. tools/check/check54.py passes (the independent rubric checker). 3. The day agrees with
the printed Ordo, or the difference is explained by a page. 4. A second reviewer who did not build it has checked it Hour by
Hour against the book. 5. Rebuilds are byte-identical and the browser check (tools/check/office_page.py) is clean.
- Before ANY push of Office days: check54, `node tools/check/orank_rules54.js` (0 failures), two byte-identical rebuilds (one
  with shuffled file order), office_page.py.
- The checker is written from the book alone. Builder work never edits it; a rule changes only with the page quoted.
- Word checks: Sonnet and Haiku read every doubtful word independently; Opus looks only where they disagree; a word found
  nowhere else in the book is never accepted on agreement alone. Corrections are appended, never overwritten.

## 4. Joseph's standing decisions for the 1954 Office (full log: RULINGS.md, questions.json)
- Build by kind of day, not by date. Holy Name: Totum Duplex II cl. (as the 1924 book). Our Lady's Lauds Memoria from the
  Officium parvum. "R. Deo grátias" after every chapter (p. 17). Blessings of three-lesson Offices by p. 390 (order of the
  Nocturns by weekday; a Homily takes the III Nocturn set). Vigils that have no text of their own in the book are left out.
- 16 Dec answers: § XXIX.9 (no Memoria of the Assumption octave day on the Immaculate Heart); the Advent feria commemorated on
  Our Lady's Saturday; her Memoria at Friday Vespers too unless Friday is Duplex or higher; Te Deum on the Vigil of Pentecost;
  whole I Vespers of the Lord's octave days; questionable Ordo lines: check the scan, then the rubrics.
- Downloads approved: the 1925 Martyrology and the 1962 Breviary.

## 5. How the work runs
- TODO.md is the one master list: tick done items `- [x]` with date and version in the same push; never delete; new work is
  added at once; questions for Joseph marked ASK.
- NOW.md is rewritten at every save: state, unpushed work, the exact resume point. On "save": helpers finish the edit they are
  in and write a handoff; unpushed work is backed up as patches to the laptop's ~/Desktop/overnight/wip/; NOW.md pushed.
- Work only in /tmp git worktrees. Push only with `flock /tmp/push.lock tools/push_files.sh MSGFILE file1 file2 ...` (files named
  one by one). Commit messages end with "Co-Authored-By: Claude ... <noreply@anthropic.com>". Every push updates the status page.
- Helpers: at most 3 at a time (Joseph). Each owns named files; shared files have one owner; every helper report is verified
  before anything is pushed.
- After every step: one quality run and one clarity run. Test everything; every push goes live.

## 6. Credits (accuracy first, then as cheap as possible)
- Heavy compute (reading, builds, checks, trial runs, comparisons) runs on the laptop: scripts or light AI only.
- Models: Opus only for rubric rulings, builder/engine changes, the checker and second review; Sonnet for routine code and
  running checks; Haiku for searches and lists. A cheaper model takes over a task only after a blind test shows no loss.
- Crop the one line needed instead of reading whole pages. Short replies, no recaps. Long chats cost more per message.
- Working habits for Claude and every helper (16 Dec 2026, Joseph: "reduce credit usage and make this faster without reducing
  ANY accuracy"). If one of these would cost accuracy, don't apply it:
  1. Never print big files or JSON into context: grep -n, sed ranges, or a script that prints only counts, diffs or needed lines.
  2. Builds and checks write to a log; print only the summary and failures.
  3. While iterating, rebuild and check only the touched days; the full rebuild + full check + byte-identical second build
     is the gate at the end, unchanged.
  4. Find a passage in the book text first (grep b24pages, b1924, labels), then render only that page to confirm the wording.
  5. Shared quote file /tmp/pagequotes.md (append under flock): grep it before rendering a page; append every rubric read on
     the image, verbatim with page and pdf page; read the image yourself if the decision hinges on a word not in the quote.
  6. Verify changes by diffing data/office files before/after; print only changed lines.
  7. Parallel independent tool calls; don't reread files; terse notes and reports.
  8. Claude does not poll helpers; it waits for their reports and reads only the result section of a handoff note.

## 7. The laptop (details: tools/WORKING.md)
- Joseph's Mac (M4 Max), ~/Desktop/overnight. Do the heavy work there yourself; Joseph says when to pause and resume.
- Never install packages there (pip refused); no deleting (move to _to_delete/); stop only processes you started (pkill with the
  bracket trick, e.g. "http.server 879[7]"); never bypass Screen Time. Control centre on :8765 (PIN in control_pin.txt).

## 8. Never
- Scans or page images on GitHub (tools and data only). Downloads without Joseph's OK. `git reset --hard` in the main clone;
  deleting remote branches; `rm -rf *` after cd. Sending .tgz files to Joseph. Working around a blocked action.

## 9. Talking to Joseph
- Plain, simple language; short updates; lead with the answer. Screenshots when he asks to see a change.
- He uses an iPhone and a Mac; time zone Europe/Rome.
- Site design: accessible, simple without losing function, calm, fewest clicks; the phone layout may differ from the laptop's
  (tablet like the laptop); phone users may be in the pews, a priest, or praying the Hours.
