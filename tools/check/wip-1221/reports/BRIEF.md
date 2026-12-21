# Brief for every checker (21 Dec 2026)

**Project.** dominicanrite.com, a pre-1955 Dominican Rite site: the Mass, and the Divine Office in two editions.
- "1954 Office" = text of the Breviarium S.O.P. 1924 (Theissling). Data: data/office/YYYY/MM-DD.json.
- "1909 Office" = text of the Breviarium O.P. 1909 (Cormier, 2 vols). Data: data/office1909/YYYY/MM-DD.json + common.json.
Both cover 2026-11-01 to 2027-12-31 (426 days), 8 Hours a day. Real people pray from it. The owner (Joseph) wants every text, rubric, option
and page checked. Your job is to FIND errors, not fix them.

**Read-only.** Look at the site in the worktree /tmp/wt-qc (live version v606). Never edit, commit, push, or change anything in
/tmp/wt-qc, /tmp/wt-push2, /home/claude or GitHub. For the laptop and Drive see /tmp/qc/RESOURCES.md. Do not start other agents. Write only under /tmp/qc/out/<your-area>/ .
The machine has 2 CPUs and 7 GB shared by 12 checkers: prefix heavy scripts with `nice`, one process at a time, stream files instead of
loading everything, keep each run under 10 minutes.

**Toolbox.** (Now fast: under 0.2 s a call. `rub` takes the edition first: `q.py rub 1909 REGEX` or `q.py rub 1924 REGEX`.) `python3 /tmp/qc/t/q.py` (no arguments prints its help): show a day, search/print/picture the books' pages, general rubrics, Ordos.
The page IMAGE is the authority; the machine text is only for finding the place. Crop to what you need, then Read the PNG.
Page numbers in q.py are pdf pages. 1924: general rubrics pdf 37-74 = p. [17]-[54]; the Common of Saints is near pdf 1970-2120.
The complete checked 1924 rubrics: /tmp/wt-qc/tools/office/rubrics/rubricae_generales_1924.md. The 1909 ones: tools/office/rubrics/text/1909-*.txt.

**Data format.** day["h"][Hour] = rows [latinId, englishId]; text = day["b"][id] or common.json[id]. Inside a text, lines are split by \n:
<h>heading</h>, <n>rubric</n>, <r>label</r>; "§23.ab12.." = a psalm by reference (data/office*/psalter). A line may start with flags ⟦..⟧:
c = in choir only, a = alone only, s = said by a priest, l = by one who is not a priest, n = when no other Hour follows, f = full rubrics only
(cf = both). ⟨642⟩ = paragraph of the Cæremoniale. In the 1909 data "in præparatione" marks a piece known to be missing.

**Rules of the project** (RULES.md, RULINGS.md in the worktree): Dominican books only; the text follows the printed page, spelling and accents
included; Joseph's dated rulings in RULINGS.md and tools/office/b24/questions.json, rulings24.json win over your own opinion. Before reporting
something as wrong, grep RULINGS.md, NOW.md § 5 and questions.json: it may have been decided.

**Already known, do not report:** 1954: 2026-11-08, 11-10, 11-22, 11-27, 11-28, 12-16 (past days on old text); 283 lines still without English;
1909: 153 pieces marked "in præparatione", 2,589 places without English, the four Anniversaries of the dead, 20 Feb Martyrology slip,
the Circumcision's lessons from the 1924 text; missing chant as such; days after 31 Dec 2027 not built.

**What counts as a finding.** Each one needs: date(s), Hour, what the site shows (exact words), what it should show, and the PROOF (book page
seen on the image, a rubric quoted with its §, or a reproducible command/steps). Check a suspicion before you list it; if a pattern repeats, find its
cause and count every place rather than listing them one by one. Dates from today (2026-12-21) on matter most; past dates least.
Mark each finding:
 - severity: A = someone praying would say the wrong thing, or a page is broken; B = wrong but minor; C = cosmetic
 - certainty: CONFIRMED (you saw the proof) or SUSPECTED (say what would settle it)
Do not pad: "nothing wrong in X" is a useful result. Say plainly what you did NOT get to check.

**Report.** Write everything to /tmp/qc/out/<your-area>/report.md. Your final message (what the coordinator reads) is at most 500 words:
the findings A first, each with place + site text + correct text + proof; then counts of what you checked; then what was left unchecked.
