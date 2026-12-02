# >>> "CONTINUE" STARTS HERE (state at 2 Dec 2026, ~21:05 Rome; pushed as the version after v287) <<<
Joseph's rules for this phase: up to 4 helpers; **push only when Joseph says "push"**; give him an update on request.
Read RULINGS.md (new section "2 Dec 2026, night"). Each helper's exact state and resume steps are in tools/handoff/state/:
- **KYRIALE IN PROGRESS** (2 Dec 21:45): ~32 of ~59 pieces read from the 1928 scan; see graduale.md, last sections, and
  tools/g28/kyriale/{A,B,C}.json. Kyrie XII default and "Mix parts" are built (local).
- **graduale.md**: the 1928 Graduale (Joseph sent it 2 Dec): page index and Kyriale map are built, no chant transcribed yet.
  Next: Kyriale (~59 pieces), then check the G28 Masses, EpiDom1/PentDom1, the Ember Saturday Alleluias, C104s, S0609b,
  S1119, the text-only votive chants, the Paschal Alleluias, the votive Tract and the Seven Sorrows Alleluia.
  Joseph answered the Kyriale questions (RULINGS.md, "2 Dec 2026, night"). The fix "p. 155*" → "p. 160*" (app.js, 2 places) is still to do.
  The books are NOT in the repo: /home/claude/books/grad (Graduale 1928, djvu) and /home/claude/books/ohs (OHS 1965, djvu).
  If they are gone, ask Joseph to upload the two zips again. To render: apt-get install djvulibre-bin; ddjvu -format=png -page=N.
- **passion.md**: presentation pass half done (sung titles, ✠, rubric in place, new layout). Next: screenshots and fixes for
  Mark, John, Matthew (Luke shots are taken but not looked at); the double bar before a rubric; overlap and console checks;
  the v4 PDFs. Joseph approved the new layout.
- **hw_qc.md**: Holy Week QC, Palm Sunday to Wednesday done. Next: Maundy Thursday, Good Friday (Vexilla text), Holy Saturday,
  the phone pass, the overlap checks. Run one browser at a time (2 CPUs).
- **r1.md**: the text fixes are done. Next: the proper last Gospels of Rubr. gen. XVI.2 (M39 p. 54), 1939 only; for 1960,
  1960: always In principio (Joseph). C44cor stays in 1960; the Ite citations are approved (RULINGS.md).
- Processions: done (O lumen, the tone check, Paschal Alleluia on both V. and R., the links from the Mass page on Candlemas, the
  Ascension and the Rogation days). Still open: re-read the litany chants (lit_*, lor_*) against the scan (README item 9).
- Also open: the 1965 Holy Week from the OHS 1965 (now available); the Office (see the to-do in older sections below).

# >>> 1960 CALENDAR (29 Nov 2026, Joseph: "add a switcher in to the 1960 calendar ... Use the ordo I send") <<<
- Built: tools/cal60 (Ordos C11, C18-C27 -> years/*.json -> kal60.json -> data/kalendar60.js), js/mrank60.js (engine, R. = M65
  Rubricae generales O.P. numbers), app.js hooks (cal60(), prescribed60, rubrics60, preface60, drawCal60Notes), Options ->
  Calendar. Rulings in RULINGS.md (1960 section). Test: node tools/cal60/test60.js (matches the Ordos but ~20 test artefacts).
- Raw sources outside the repo: /home/claude/dl/cal/C*.pdf/.txt (pdftotext -layout), /home/claude/dl/m65/M65.pdf (815 MB scan).
- Done 29 Nov 13:30: R. 423 votive prayer; Pro Papa/Episcopo and Pro Fidei Propagatione (sub unica conclusione); diocese selector
  (SFAS dioceses from the 2027 Ordo; convent-only and movable days left out).
- Open: Masses EpiDom1 / PentDom1 (M65 pp. 27, 199), Commons M39 1* and 36*; Cabrini common question; Corpus Christi preface
  (kept the Missal's, Nativity); the convent feasts and movable diocesan days; the 'under one conclusion' prayer is shown as a
  separate prayer with a note (not yet merged into the Collect's conclusion).

# >>> START HERE (state at 27 Nov 2026, ~23:10, Joseph out of credits; coordinator session of 21:36) <<<

Live: v242+ (see git log). Read tools/handoff/RULINGS.md first: Joseph gave ~25 new rulings tonight (top sections).


## 28 Nov 2026, ~09:45: state (Joseph short of credits; all agents stopped)
**Texts:** all 496 Masses audited once against the M39 scan (A1-A6). Paused with their work saved: A7 (tools/audit/A7.md:
checker findings + the Commune readings copied into other Masses, e.g. Os justi Lesson p. 23* in ~40 Masses), E1 (prayer
English vs the 1959 Missal), R1 (rubrics inside readings: the app shows ⟦…⟧ in red; the data is not yet in), checker round 3.
`apply_fixes.py --dry` shows a few CONFLICTs (auditor entries edited after being applied): resolve before the next apply.
**2nd/3rd prayers (step 2, ordo44_diff.md A-H): DONE for 1944**, in js/app.js prescribed0()/prescribed() and js/mrank.js day(),
each rule commented with its rubric and the Ordo's words. Test: `python3 tools/check/prayers44.py 1944-01-01 1944-12-31`
(page hook window.OPTest) and compare day by day; every day the diff names now gives what the Ordo prints.
Not done / open:
- CLOSED 2 Dec (Joseph: follow the rubric): the weekly "Omnipotens" (Rubr. VI.2, added in weeks without a free day for the Requiem, js/mrank.js
  omnipotensDay) is added on ~30 weekdays of 1944, but the Ordo 1944 never prints it on any weekday. Keep (rubric) or drop (Ordo)?
- December compared with the Ordo on 28 Nov and fixed (Advent I no Memoria; 7, 10, 11, 13, 17 Dec.; 26-28 Dec. m. Nativ.; 30 Dec.).
  29-31 Dec. follow the Ordo's "Orat. ut in Laud." by the rule it shows on 3 Jan. (octaves of SS. Stephen, John, Innocents).
- The weekly Requiem day differs from the Ordo in July (Ordo 17 Jul.) and October (Ordo 17 Oct.; app 12 and 16 Oct.).
- Not modelled: the year-dependent "pro Papa" on the Pope's anniversaries (2 and 12 Mar. 1944), Mission Sunday; D 07-05 (doubtful).
- Step 2 remainder: Gloria/Credo (I), Prefaces (J), colours (K), weekly votives (L), Kyriale (M) in ordo44_diff.md.

## Where Phase 1 stands
**Step 1, text audit (tools/audit/):** brief = tools/audit/BRIEF.md (every auditor reads it). Fixes = tools/audit/fixes/A1-A6.json,
applied by `python3 tools/audit/apply_fixes.py` (idempotent; handles chained entries, "op":"add" for missing items, and canon():
the Missal's printed pointing of every expanded conclusion, "Iesum Christum Fílium tuum; qui tecum … cum Deo Patre; in unitáte
Spíritus Sancti Deus: per ómnia"). ~1,300 fixes live, each seen on the M39 scan. mass_sweep 224/0 at every push.
Resume points (each group's report has a "Where I stopped" line):
- A1 Temporale Adv1-Quad5f: see A1.md (was continuing from Quad2m: English from bible/en, missing Epistles Adv3s/Epi2, Ember "inter" collects).
- A2 Temporale Quad5s-end: see A2.md (was doing Pasc6s readings, Ember "inter" collects, then from Pent2).
- A3 Sanctorale Nov-May: see A3.md (was continuing from S0317).
- A4 Sanctorale May-Oct: see A4.md (was continuing from S0901).
- A5 + A6 (Commune, Votives, Beati, Requiem, memoriae.js): DONE (A5.md, A6.md).
- addiv.js (2nd/3rd prayer texts): DONE 28 Nov 07:45, every set compared with M39 pp. 100*-124*, 32-33 and 636-638; the
  differences were read on the scan; 3 fixes (d6.or, d15.pc, defPM.or) in fixes/C0.json. Crop helper: tools/audit/scripts/C0/crop.py.
- 28 Nov coordinator (fixes/C0.json): the checker's 11 disagreements fixed; 197 Gospel English openings (scripts/C0/incipits.py);
  41 Eccli 31 "Blessed is the man" (AI-labelled); canon() also drops accents on capitals and the dead la_fixed field.
- Final resume points (all stopped 23:10): A1 next Quad2m (Quad2m-Quad5f not audited; Quad4w inter collect; English for the restored
  formula endings of 5aw/5ah/Quad1m/t/h). A2 next EmbWedSept chants, then EmbFriSept to Dedicatio (inter for EmbSatSept/S).
  A3 next S0327 (partial: see its line), then G446 + 27 more. A4 next S0918.
- Independent checker: tools/audit/CHECK.md. 69 of 119 sampled entries checked: 58 agree, **11 DISAGREE, to fix first**
  (Nat1 se "obtíneat"; Quad2 or "mente : Per"; Adv3f/7a Secret English = the 1959 text in tools/orat39/dm_prayers.json, not AI;
  Quad5s pc no comma after Dómine; SCJ Epistle two commas not printed; S1220 Lesson/Gospel English openings; S0611 English
  "at Antioch"; S0809v English "O Lord" once; S0228b/S0904b Gospel English incipits). Then check the remaining 50 sampled entries
  (mostly A4 #183 on, A5, A6) and the leads at the end of CHECK.md (accented capitals: the Missal prints none; S1106 extras 5648).
- More coordinator to-dos from the last reports: "inter" items also carry "chant" (after a Tract/Alleluia) and "rubric"; on
  Ember days the 2nd/3rd prayers move after the between-lessons collect (Adv3w pp. 6-7, Adv3s pp. 10-13, Quad1w pp. 68-70,
  Quad1s pp. 74-77, Quad6w, EmbWedSept). "Blessed is the rich man" (Eccli 31) → "Blessed is the man", AI-labelled, in ~40 Masses
  of other groups. S0319 pc as memoria ends at "méruit adoráre" (p. 399). Calendar: S0910 is 1 June in the Missal; G555 is 22 Aug.

**Coordinator to-do (js/, nobody else touches it):**
1. Wire `ORATIONS[key].inter` (collects between the lessons: {after, pre, la, en, src}) into the Mass page (Ember days, Quad6w, Pent0w/s).
2. Show the "AI translation"/"St Dominic Missal" label (`en_src`) for a Mass's own or/se/pc and for readings (m33Readings pick() drops en_src).
3. seasonalReadings(): use masses.js `season.pasch.readings` in Paschaltide (S0529b, S0602b; code in A6.md).
4. Named Introits: where `parts.in[0].m39text` exists, show that text unnotated instead of the gabc (ruling: melody only if a Dominican book prints it with the name).
5. Votive "per annum" selector (S0709, S0722, S0830, S0812, S0821, S0822: Introit Dilexisti, excepto Credo, Tract/Alleluias).
6. C39s "Aliud Evangelium" Luke 12:32-34 (p. 23*) as an alternative Gospel.
7. Gospel English: add "At that time Jesus said to his disciples:" etc. by script wherever the Latin has the incipit and the English lacks it (~192).
8. C76s Communion: stop before the alleluias (ruling). C104s Gradual: read from G28/G50 pp. 104*-105*.
9. G28 is on Joseph's Drive ("351_Graduale…zip"): Joseph approved fetching it with the Google Drive connector (for the Pent0s Alleluias pp. 261-262, C104s, S0609b plural Introit, S1119).
**Step 2 (calendar/selection, tools/handoff/ordo44_diff.md sections A-M + December):** Joseph approved starting it NOW, in parallel,
by the coordinator in js/ (app.js prescribed0/dayRank, mrank.js), rule by rule quoting the rubric (Rubr. gen. tit. VIII, X, XI on
M39 @@PAGE 26-27 were read tonight). Not started. Also: Irenaeus back to 28 June (p. 476); S1113 dated 10 Nov by the Kalendarium;
S0811b/S1012b dated 9 Aug/3 Oct in the Missal.

## Environment (this session)
M39 downloads fine from media.musicasacra.com (to /home/claude/dl/missal/M39.pdf). Servers: python3 -m http.server 8765 and 8768.
Push with tools/push_files.sh MSGFILE files… (runs mass_sweep in a clean worktree).

----
# (older start, 17:35)

Live: v228 (v226 plus the "everything finished" push of 17:35 (sung prayers in the Proc. 1913 tones on the Mass page + booklets incl. Asperges;
Holy Week tone engine js/mtones.js, Good Friday prayers/lessons in chant, Holy Week QC fixes, Passion text corrections (55);
site fixes from Lead F/W-F2; litanies & processions (v225); G28 saints' Masses (v226)).
Read tools/handoff/RULINGS.md (all of Joseph's decisions) before anything else.



## THE ORDER OF WORK (Joseph, 27 Nov 18:14). This overrides every older ordering below.
**Agents:** up to 5 at once (Joseph). Send a status message after each substep. Push finished work in small batches with tools/push_files.sh, after mass_sweep.

**RUBRICS FIRST (Joseph, 27 Nov 18:22). They are complicated, and we must follow them perfectly.**
- **Before any agent works on calendar, prayers, Prefaces, Gloria/Credo, commemorations, chant forms or Holy Week, it must READ the relevant rubrics in full and cite them with their page.**
  - Missale O.P. 1939: the Rubricae generales and the Ritus servandus at the front of the Missal, M39.pdf; the text layer is tools/orat39/m39lin.txt, and rubrics.html shows them on the site.
  - The rubrics printed in each Mass and in Holy Week.
  - The Processionarium 1913, Art. II-III (pp. 395-440), for tones and the Passion.
  - The Graduale O.P. 1928 Kyriale headings (pp. 117*-155*).
  - For the Office: the 1909 Rubricae generales (v1 pdf 40-70).
- **Every agent prompt must say so,** and every agent must quote the rubric and page for each decision. Where the rubrics are silent or unclear, ask Joseph; don't guess.
- **The coordinator checks each agent's rubric citations** before applying its work.

### PHASE 1: MASS (do this first)
1. **Text audit of all 496 Masses** against the Missale O.P. 1939. Only 31 are done.
   - Reports: tools/audit/A1-A5.md. Scripts: tools/audit/scripts/A*/. Groups: tools/audit/groups.json. Restart brief: "Auditor brief" below.
   - Fixes go in tools/audit/fixes/*.json and are applied with tools/audit/apply_fixes.py.
   - Then:
     - ~~convert consonantal i→j~~: CANCELLED by Joseph, 27 Nov 21:46;
     - C1s dropped from the Commons menu (Joseph, 27 Nov 21:40: the 1939 Missal has no Commune Apostolorum);
     - re-punctuate the orations that came from Divinum Officium;
     - fix the cut readings (W-E3.md, plus about 30 more found by A1);
     - fix the wrong prayers, readings and chants the auditors listed: C1s, C39s, C51s, C55s, S0603 and S0524 readings, S0531 (1956), All Souls II/III Gradual, the Beati using C7s chants, etc.
   - Easy chant follows straight away (standing instruction).
2. **Calendar fixes** from tools/handoff/ordo44_diff.md; also check December.
3. **The Commons' Paschal second Alleluias** (D.md), and the remaining site fixes (W-F2.md, F.md).
4. **Holy Week chant:** Palm Sunday–Wednesday (W-B2.md), Holy Saturday (W-B5.md), Maundy Thursday (W-B3.md).
5. **The Passions:** tools/passion/TONES.md and tools/handoff/C.md (5 questions for Joseph).
6. **The 1959 English** (E.md); then a final whole-Mass QC; then the offline download.

### PHASE 2: PROCESSIONS
7. **Clean up processions.html:** Joseph says it "looks really messy". Tidy the layout of the chant blocks, rubrics and texts (tools/proc/build_proc.py, proc_data.py) and check it at phone width.
8. **Add the missing chants,** e.g. "O lumen" (O lumen Ecclesiae, St Dominic).
   - Take them from GregoBase (tools/gregobase/gb.sqlite, Dominican sources 11, 12, 13, 14, 20, 21, 35, 36) and check each against the Processionarium 1913 scan.
   - List every procession item that has text but no chant, and fill each one.
9. **QC of the processional chant:** some responses have wrong notes (e.g. an ending that doesn't go down).
   - Check every tone file (tools/proc/gabc/tone_*, ex_*, lit_*, lor_*) against the Processionarium rules: pp. 395-396 for versicles and their final drop, p. 402 for the flexa and proparoxytones, pp. 407-408 for prayers.
   - Check every chant that was read against the scan.
   - Fix it in the generators (gen_tones.js, gen_lit.js, gen_ex.js), then rebuild.

### PHASE 3: OFFICE (the Office chat is closed; we own the whole site; the old "don't touch the Office files" rule is void)
10. **Publish the Office branch at the START of this phase** (Joseph). The branch is origin/commons1909-v2; ignore the branches commons1909 and commons-1909-and-orations.
    - First read, in this order:
      1. tools/OFFICE_HANDOFF.md;
      2. tools/HANDOFF.md from "B5 IN PROGRESS";
      3. tools/TODO.md;
      4. tools/b09/fix/REPORTS.md;
      5. tools/b09/EYEPASS.md;
      6. the LOG in tools/ENGINE.md.
    - Log in ENGINE.md that the Office chat's engine steps 4-5 are now ours.
    - Then follow OFFICE_HANDOFF §3 step 1:
      1. normalise propers_fix.json and fix/a00.json to the page spelling;
      2. rebuild;
      3. run the audits and scratch/chk.py;
      4. run the browser test on sample days of every month, in both rites;
      5. merge into main;
      6. push.
    - Rules (§1):
      - The page image is the only authority for the 1909 texts.
      - Show eye-checked text as the page prints it; show only eye-verified saints' text.
      - Publish checked days as they're done, with a status message after each day.
      - No subagents in the Office work unless Joseph asks.
    - Scans: fetch Breviarium-1909-1/2-optimized.pdf from the CMAA Dominican page to /tmp/b09/b1.pdf and b2.pdf, or ask Joseph to attach them.
11. **Office to-do, in OFFICE_HANDOFF §3 order:**
    1. Saints: the eye check.
    2. Saints: place the texts that are transcribed but not yet placed.
    3. Commons.
    4. Proper of the Season.
    5. Psalter and Ordinary.
    6. Other Offices.
    7. The 1909 ranking engine (steps 4-5).
    8. Clean-up.
    9. Office chant.

### LATER
- The complete 1959 Holy Week; an App Store app (needs a Mac).

## (older, superseded by THE ORDER OF WORK above) Joseph's priority order (27 Nov 17:16)
1. **Mass TEXTS exactly as the Missale O.P. 1939 prints them. Nothing else until this is done.**
   - **Audit of all 496 Masses:** five auditors started 17:19 and were stopped 17:33.
     - State: tools/audit/A1..A5.md, fixes in tools/audit/fixes/A*.json, their scripts in tools/audit/scripts/A*/.
     - The groups are in tools/audit/groups.json. Instructions for restarting them: /tmp/audit_prompt.txt is gone, so see "Auditor brief" below.
   - **Applying fixes:** `python3 tools/audit/apply_fixes.py` (idempotent; re-run after any data rebuild), then sweep and push.
   - **Then:**
     - consonantal i → j in data/orations.js / addiv / memoriae, taking each word from the Missal (script);
     - re-punctuate the 163 Masses whose orations still have Divinum Officium punctuation (part of the audit);
     - the calendar fixes in tools/handoff/ordo44_diff.md (2nd/3rd prayers, A cunctis, commemorations, Gloria/Credo, Prefaces, colours, weekly votives, Kyriale by G28 ranks, resumed Sundays; December not checked);
     - the cut readings (tools/handoff/W-E3.md);
     - the remaining site fixes (tools/handoff/W-F2.md, F.md).
   - **Easy chant follows automatically** (Joseph's standing instruction). Orations and readings take their tone from the text; for wrong chants, switch to the right id or read the chant from the Graduale.
2. **Finish the chants:**
   - Holy Week: Palm Sunday–Wednesday (W-B2.md: 26 gabc to regenerate, check and wire in), Holy Saturday (W-B5.md), Maundy Thursday (W-B3.md: first retranscribe the Sermo Domini from the Triduum, pp. 122-130).
   - The Commons' Paschal second Alleluias (D.md).
3. **The Passions:**
   - tools/passion/TONES.md (pp. 435-439 done; p. 440 to finish) and tools/handoff/C.md (5 questions).
   - The texts are already corrected (C0_passion_texts.md).
4. **Later:** the 1959 English (E.md), the final QC, the offline download, the 1959 Holy Week.

## Auditor brief (for restarting the text audit)
Each auditor takes one group in groups.json. For every Mass, check against the M39 scan (/home/claude/dl/missal/M39.pdf; text layer tools/orat39/m39lin.txt, scan page = @@PAGE+1):
- the title: only wrong words, keeping the calendar style;
- the orations: word by word and with the Missal's punctuation; keep the expanded conclusions, but check their type; fold i/j;
- the readings: full text and reference;
- the chants: the right chant for the Mass;
- the English: only that it matches its Latin.

Fixes go only as entries in tools/audit/fixes/<G>.json (format in the apply_fixes.py docstring), each with a page. The report goes in tools/audit/<G>.md, one line per Mass.

----
# Handoff: Mass chat, paused 27 Nov 2026 (site v218)

Start here. Then read tools/RESUME.md (history) and the note for whichever item you pick up.
Every paused job has its own note in this folder:

| Note | Job | State |
|---|---|---|
| litanies.md | Every litany invocation in chant (Processionarium) | Rules read; generator `tools/proc/gen_lit.js` drafted, never run; nothing wired in |
| hw_tones.md | Holy Week priest/deacon tones (orations, lessons, Epistles, Gospels) | Rules transcribed note by note; no gabc written |
| english_1959.md | Prayer English from the St Dominic Missal 1959, verbatim | Extractor in `tools/orat39/dm1959/`; 935/1452 matched; no data changed |
| g28_four_masses.md | Guardian Angels, St Teresa, St Raphael, St Albert (G28) | 7 chants read, 1 partial (`tools/g28/angeli_*`, `teresia_*`); not wired |
| readings_cut.md | 25 readings cut at a page break | Continuations located; 0 fixed |
| proc_tones.md | Processions: versicles and prayers in tone | **Done and live** (reference only) |
| qc_mass.md, qc_ui.md, qc_hw.md | The three QC reports | Partly fixed (see the to-do list below) |

## (SUPERSEDED: max 5 agents now; leads cannot spawn agents) old swarm plan
Joseph asked (27 Nov) that "continue" launches a swarm of agents to finish the Mass work, organised hierarchically. Each
larger task has one **lead agent** that reports to the coordinator (the main chat). The lead spawns and directs **worker
agents** beneath it and gives regular status reports.

### Structure
| Lead (reports to coordinator) | Workers under it |
|---|---|
| **A. Chant: Processions & litanies** (items 1, 9) | Loreto litany; Litany of the Saints and Rogations; extraordinary processions (texts pp. 132-134 + chant); processions punctuation |
| **B. Holy Week** (items 2, 6) | tones engine in js/mtones.js (new functions only); orations per day (Palm Sunday-Wednesday, Thursday, Friday, Saturday); lessons/prophecies; QC text and layout; QC app logic |
| **C. The Passions** (item 11) | transcribe the Passion tones (Proc. pp. 435-440) first; then Matthew, Mark, Luke, John in parallel |
| **D. Graduale and saints' Masses** (items 4, 8) | Teresa; Raphael; Albert (1933 supplement); S1002; S1015; S1024; S1115; DOUBTFUL items; one second-pass checker who reads every new file against the scan |
| **E. Texts** (items 3, 5) | 1959 English: extraction/OCR; 1959 English: matching and labelling; the cut readings |
| **F. Site QC** (items 7, 10) | Requiem and prayers; remaining qc_ui items; Ordo 1944 cross-check |
| **G. Final QC** (after A-F) | re-walk the site against the 1939 Missal; one worker per page type |

### Rules for leads
- **Before starting:** give every worker the standing rules below, its handoff note, and the exact files it may touch. Workers in the same file get separate, non-overlapping regions (e.g. separate `_at` blocks in proc_data.py, separate .src files).
- **Checking workers' chant:** the lead checks each worker's chant against the scan, or has the D-checker do it, before handing anything up.
- **Status:** the lead sends the coordinator a short status report:
  - after each chant / Mass / day is finished;
  - at least every ~15 minutes;
  - the format is done / in progress / next / blockers.
  The coordinator relays these to Joseph, grouped by lead.
- **Committing:** leads and workers never commit or push. The lead hands up finished, compiled and tested work with a list of the files it touched.
- **Coordinator's job:** integrate, run mass_sweep (port 8768), check in headless Chrome, and push in small batches, sending Joseph a one-line message per push.
- **If stopped:** each lead writes its own tools/handoff/<lead>.md before ending.

## Standing rules (Joseph)
- **Pre-1955 Dominican rite only.**
  - Use Dominican books only: Missale O.P. 1939/1933, Graduale O.P. 1928/1950, Processionarium O.P. 1913, Triduum O.P. 1927, Ordo 1944.
  - Never the Roman Missal. No Lumen Christi. Nothing from 1955/1959 in the 1939 forms.
- **Chant:**
  - Read GABC note by note from the scan, with a second checking pass. Never infer.
  - Where the book prints only a tone or formula, the text may be set to that printed Dominican tone. The gabc header must then say "set to the … tone, <book> p. N".
- **Communication:** be terse. Send a short status message after each substep, and per-chant / per-Mass updates when agents typeset.
- **After every step:** one quality run and one clarity run before moving on.
- **Push procedure:**
  1. `git pull --rebase`.
  2. Commit as `UltraPheonix <UltraPheonix@users.noreply.github.com>`.
  3. Run `bash tools/push.sh`. It needs a clean tree; it rebases, sets sw.js VERSION to origin's + 1 and pushes.
  4. Send a one-line message to Joseph.
- **Before every push:**
  - `timeout 590 python3 tools/check/mass_sweep.py` must print `cases 224 flagged 0`. It needs a server on port **8768**.
  - Check the changed pages in headless Chrome: playwright, `/usr/bin/google-chrome`, server on port 8765, no console errors.
- **Never touch (the Office chat owns them):** data/office*, tools/b09/, js/office.js, js/tones.js, data/chant/office.json, office.html.
- **Agents:**
  - Tell every agent the rules above.
  - Verify each agent's chant against the scan before wiring it in.
  - Agents don't commit; the coordinator does.

## Environment (recreate if the machine was reset)
```
cd /home/claude/dominican-liturgy
nohup python3 -m http.server 8765 >/dev/null 2>&1 &   # for checks by hand
nohup python3 -m http.server 8768 >/dev/null 2>&1 &   # mass_sweep.py needs this one
```
- **gregorio:** must run from /tmp with a relative output: `cd /tmp && gregorio -o x.gtex /abs/path/file.gabc` (or `gregorio -S`).
- **Mass page URL:** `index.html#KEY&d=YYYY-MM-DD` plus options such as `&ordo=low|sung|solemn|conv`. Open a new page per URL; changing only the hash doesn't reload.
- **Holy Week 1939 form:** localStorage `hwRite=1939`.

### Source books (local path ← download)
| Book | Local | URL |
|---|---|---|
| Missale O.P. 1939 | /home/claude/dl/missal/M39.pdf; text tools/orat39/m39lin.txt | https://media.musicasacra.com/dominican/M39.pdf |
| Processionarium O.P. 1913 (**pdf = printed + 16**) | /home/claude/dl/proc/p.pdf | https://media.musicasacra.com/dominican/processionarium-1913-Cormier.pdf |
| Triduum O.P. 1927 | /tmp/dl/tri.pdf | https://media.musicasacra.com/dominican/officium-hedomadae-sanctae-1927-paredes.pdf |
| St Dominic Missal 1959 | /tmp/en_sources/dl/musicasacra/dm.pdf | https://media.musicasacra.com/dominican/dm.pdf |
| Graduale O.P. 1928 (djvu, 1 page = 2 printed) | /home/claude/dl/grad351/x/graduale_juxta_ritum_1928_paredes.djvu | Joseph's Drive, "351_Graduale…zip" |
| Graduale O.P. 1950 GABC | /home/claude/dl/g50gabc/x (index copy: scratch/g50gabc_index.csv) | GregoBase source 14 |
| Ordo 1944 | /home/claude/dl/ordo44/o44.pdf, o44.txt | Joseph's Drive |
| Harrison, How to Sing Plain Chant 1920 | (js/mtones.js implements it) | https://media.musicasacra.com/dominican/howtosing.pdf |
| GregoBase DB | tools/gregobase/gb.sqlite (Dominican sources 11, 12, 13, 14, 20, 21, 35, 36) | |

- **Not usable:**
  - /home/claude/dl/cpass: Roman Vatican Cantus Passionis.
  - /home/claude/dl/passio: a 15th-century Passion sermon, no chant.
  - /home/claude/dl/hs247: Officium Hebd. Sanctae O.P. 1890, text only.
- **Scratch files saved from /tmp:** `tools/handoff/scratch/`:
  - g28pages.json and g50all.txt (G28/G50 text layers)
  - hs1890.txt
  - the g28w/ crop scripts
  - omr/notes.py
  The agents' notes still name the /tmp paths; use the copies here. The processions tone generator is `tools/proc/gen_tones.js`, not /tmp/gen.
- **Files Joseph uploaded in chat** (not in the repo; ask him to re-upload if a new session lacks /mnt/user-data/uploads):
  - **Fr Innocent Smith OP, *The Passion of our Lord Jesus Christ according to Mark* (v2, English, chant).** This is the model for the Passion.
  - Two one-page scans of a Dominican Ember-day lesson (Feria IV Quatuor Temporum Adventus, Lectio II).
  - "content.pdf" = *Officium hebdomadae sanctae juxta ritum S.O.P.* (Google Books, 133 pp.).

## Done 27 Nov (all live)
- **Saints' Masses:** all 120 inferred chants settled. 38 Masses corrected from qc_mass.md (tools/g28/corrections.json, applied by tools/g28/apply.py, then tools/requiem/build.py).
  - New correction keys: `season_set` and `name_en`.
  - St Louis Bertrand's full proper Mass.
- **Requiem:** the weekly conventual Requiem (C114s) with Rubr. XII.6 prayers; the day of death (C114o); the anniversary (S1113).
- **Mass page:**
  - Proper Communicantes / Hanc igitur (`properCanon()` in js/app.js).
  - Epiphany Gloria. No Gloria on a violet Sunday Mass said on Our Lady's Saturday.
  - The Requiem Introit repeat is shown once.
  - 1939 calendar titles on dated feasts (Patrocinium, Translatio, "B."). The 4 Feb "transfer" reported in qc_ui is correct: the Missal puts the Translatio S. Catharinae on the Thursday after Sexagesima.
  - Palm Sunday stub; duplicate #ordinary fixed.
  - gabc fetch retries (the host gives a 503 while a push is being published).
  - Asperges cleaned up, with its prayers.
- **Holy Week 1939:**
  - Palm Sunday dialogues. Flectamus and Humiliate on Monday–Wednesday.
  - Good Friday: Oremus, Flectamus, Pater, Per omnia.
  - Holy Saturday Vespers: Ps 116, Magnificat. The Alleluia now draws. The Tract Sicut cervus is in the printed order.
  - 14 Latin words corrected.
- **Processions:**
  - Candlemas.
  - Versicles and prayers in the Processionarium tones (pp. 395–396, 407–408).
  - Processions back in the menu.
- **About page and site:**
  - The private-devotion disclaimer and non-affiliation note, on the About page, in the page footer and in the booklets.
  - The bookstore: Dominican Liturgy Publications on Lulu, with links to 10 books.
  - The donation link: Dominican Friars Foundation (Province of St Joseph).
  - Footer buttons "Support the Dominican Friars" and "Buy the Order's books".
  - Cloudflare Web Analytics, token in js/ui.js, dominicanrite.com only.

## (older, superseded) To-do, in order
1. **Litanies fully in chant** (litanies.md).
   - Run `tools/proc/gen_lit.js`, gregorio-check the output, do the second pass against Proc. pp. 91–95 and 124–134, then wire it in with `_at()`.
   - Add the pp. 132–134 texts (with English) to 'extraordinariae'.
2. **Holy Week tones** (hw_tones.md).
   - Add new functions to js/mtones.js and leave the existing ones alone, because the Mass pages use them. Then generate `gabc/op-hw-*.gabc` and add G: lines to tools/hw39/*.src, then run `python3 tools/hw39/build.py`.
   - Use two oration tones (Proc. pp. 404–406 and 407–408) and the lesson/prophecy tone (pp. 408–413).
   - Stays text: the fire blessing ("legendo sine nota"), the Secrets and Canon, and the Mandatum prayers ("humili voce").
   - Sung: the Thursday Sermo Domini, in the Gospel tone.
2b. **Holy Week: every prayer and blessing in chant (Joseph, 27 Nov, explicit).** Lead B must cover all of them, day by day:
    - **Palm Sunday:** the blessing of palms and all its prayers; the prayers of the procession; the Collect, Postcommunion, Gospel of the blessing.
    - **Monday–Wednesday:** Collects; the Oratio super populum after "Humiliate capita"; Postcommunions.
    - **Maundy Thursday:** the Mass prayers; the absolution prayers (if a Dominican tone is found); the prayer at the altar of repose (2nd oration tone, Proc. p. 407); the Mandatum's concluding prayer.
    - **Good Friday:** the lessons and their prayers; all nine Solemn Prayers with their "Oremus, dilectissimi" biddings; the prayers of the Mass of the Presanctified.
    - **Holy Saturday:** the blessings of the new fire, the incense grains and the candle; the prayers after each prophecy; the blessing of the font, including its Preface-tone "Vere dignum" (Missal Appendix pp. 147*-150*), set to the Dominican Preface tone of the 1939 Missal appendix; the Mass prayers.
    - **Where the 1939 Missal says a text is read "sine nota" or said "humili voce"** (e.g. the fire blessing "legendo sine nota"): still give the chant in the proper tone, as Joseph asked. Keep the Missal's rubric quoted above it, so the user sees that the Missal has it read.
3. **1959 English** (english_1959.md).
   - Use the DM text wherever a match exists, replacing the Divinum Officium English too. Keep the DO English only where there is no DM match, labelled; label anything still AI as "AI translation".
   - Needs the one-line `prayerOf` change in js/app.js for commemoration labels.
4. **Four G28 Masses** (g28_four_masses.md).
   - Finish teresia_al/of/co, raphael_gr, and albertus_gr/al from the 1933 S.R.C. supplement leaf; second pass on all.
   - Then add `set` entries in corrections.json (`'g28:file|incipit|page'`) and run apply.py + requiem/build.py.
5. **25 cut readings** (readings_cut.md).
   - Fix in tools/m33/run.sh after the overrides, so a rebuild keeps the fix.
   - Epi Isaias 60 is not cut: drop the stray "Omne", ref 60:1-6.
   - Quad2h must be retaken; Quad1f has "moriétur in moriétur".
   - About 40 English endings need a full stop or a trim.
6. **qc_hw.md leftovers:**
   - Split the Palm Sunday rubric "fiat Processio: qua finita…".
   - Label Maundy Thursday's two endings as the Missal's either/or (p. 165).
   - Notes for Improperia verses 2–3 and Agios. They are notated in the single block above them; split it or place it once per verse.
   - Holy Saturday Litany on separate lines.
   - Gate drawOrdo's 1959 HOLYWEEK data on `state.hwr !== '1939'`.
   - Proper Communicantes and Hanc igitur print twice on Thursday and Saturday when the Order of Mass is on; hide the .src copy in that case.
   - Holy Saturday header says "Missa I", but the page sings Kyrie IV and Gloria II.
   - Holy Saturday ordo: the Pax/no-Agnus rubric comes after the priest's communion, and it mentions an Offertory the Missal omits.
   - John Passion English adds "When Jesus had said these things".
   - "POST hæc autem" should start a new paragraph (p. 170).
   - Confirm Tuesday's chants against G28 (masses.js says matched "by incipits in the Roman Graduale").
7. **qc_ui.md leftovers:**
   - W3/W4 Requiem ceremonial.
   - W5 anniversary prayers (Rubr. XII.7).
   - W6 Omnipotens when there's no Requiem day.
   - W7 Requiem naming.
   - W2/C1/C3 prayer labels.
   - W9 Paschal ferias Gloria (verify).
   - W10 Easter Kyrie.
   - W11 Dec 30 chips.
   - W12 five translation refs.
   - W13/W14 reading mismatches, "Amen dico" twice.
   - W15 "ministers" at Low Mass.
   - W16 Roman refs on S1127b and S0524.
   - W17 tono feriali at Low Mass.
   - W18 About-page claims.
   - K1/K2 titles.
8. **qc_mass.md leftovers:**
   - Typeset S1002, S1015, S1024 and S1115.
   - Go through the DOUBTFUL items.
   - S1228 Laus tua is app logic.
   - Masses with English names cut at a comma are fixed; check for more.
9. **Processions text:**
   - Punctuate proc_data.py by the book's flexa signs and colons; the chant already follows the book.
   - Ascension prayer: put the colon after "nobis" (p. 50).
10. **Ordo 1944 cross-check:** the Kyriale by 1939 rank, and the resumed Sunday as a commemoration.
11. **The Latin Passions** (Palm Sunday Matthew; Tuesday Mark; Wednesday Luke; Good Friday John).
    - **Found 27 Nov: the Processionarium 1913 prints the Dominican Passion tones, pp. 435–440 (pdf 451–456), "VII. Modus cantandi Passiones".**
      - 1° Vox textus C. (the Chronicler).
      - 2° Vox Christi ✠, including the special settings of "Eli, Eli", "Pater, in manus tuas" and "Consummatum est".
      - 3° Vox turbae S.
      - 4° The ending in the Lamentation tone ("Altera autem die…", p. 440).
      - Sung Gospel endings: p. 436.
    - **Plan:** transcribe these tones note by note, then set the Latin Passion texts (tools/hw39/{passio,marcus,lucas,joannes}_parts.txt) to them.
      - Use Fr Innocent Smith's English OP Passion (Mark) as the model for how the tones are applied.
      - Label each one: "set to the Dominican Passion tones, Processionarium O.P. 1913, pp. 435–440".
      - Then add them to the Holy Week pages.
    - The earlier note in tools/hw39/PROGRESS.md ("no Dominican source") is out of date.
11b. **Every sung prayer in chant, in its proper tone (Joseph, 27 Nov), everywhere on the site.**
    - **Mass page, Sung/Solemn/Conventual:** Dominus vobiscum; Oremus; the Collects (with the 2nd and 3rd prayers) and Postcommunions in the Mass oration tone (Proc. 1913 pp. 404-406, which differs from Harrison/mtones in places: see hw_tones.md); the Secret's ending "Per omnia saecula" and the Preface dialogue; the Pater and Pax; Ite / Benedicamus / Requiescant; the Epistle and Gospel tones with their intonations.
    - **Also:** processions and Holy Week (items 1, 2, 11), the Asperges prayers, and the booklets (choir and priest).
    - **Quiet parts stay text:** prayers said secreto or "humili voce" by rubric.
    - Each tone file or function cites its book and page.
12. **Offline download** (agreed with Joseph, not started).
    - Generate a manifest of all site files on each push.
    - Add an Options button "Download for offline use" with a progress bar, offering Mass only (about 15 MB stored) or everything (about 65 MB).
    - After a push, update only the files that changed.
    - Call `navigator.storage.persist()`.
13. **Later, if wanted:** an App Store app via Capacitor. Needs a Mac, Xcode, a $99 developer account, and native features (for example a today's-feast widget).
14. **The reformed (1959) Holy Week, complete in the same way (Joseph: "can wait until way after").** Every rite of the 1959 Dominican Holy Week (Hebdomada Sancta O.P. 1959; Officium Hebdomadae Sanctae 1965) with all its chant and tones, as complete as the 1939 form. It stays behind the 1939/1959 switch. Do this only after everything above.

## 2 Dec 2026, 16:20: saved state (Joseph out of credits; all helpers stopped)
Pushed in one batch (see git log). Rulings of 2 Dec are in RULINGS.md. Open work:
- 1939 (helper 3, stopped): done steps 1-3 (1944 Ordo I-M; Requiem days explained; inter collects, en_src labels, Paschal readings,
  named Introits, per annum selector, C39s alt Gospel, C76s). To do: answers given — drop C76s inner alleluia (p. 54*); enable
  those text features in 1960 too; per annum forms for every saint whose M39 page prints the rubric; then the full Kyriale
  ("transcribe everything": all of Missa IV etc.), step 4 (English fixes), step 5 (missing texts; Tuesday St Dominic 64* and
  Holy Cross 51* votives).
- Holy Week (helper 1, stopped): Palm Sun–Wed, Holy Saturday (with font blessing, Preface "adapted", see
  tools/hw39/font_preface_adapted.md), Maundy Thursday Sermo and rites wired. Altar-washing batch (gabc op-hw-quad6h-ao*/av*)
  and Tenebrae lessons (ten-l*) were in progress: generated but check whether wired. Joseph: the preces "Et ne nos" (Triduum
  p. 64) are to be SUNG in versicle tone 3. Then: chant everything sung in its proper tone (Holy Week, Mass, Processions); the
  four Passions on the site (tools/passion/tones.js, 76 tests).
- Texts (helper 2): E1, M1 (C114a/C114a2, C1bvm, C33s, C36s), M2 (Eccli 51 English, Veni sponsa, Paschal second Alleluias)
  all applied. Left: C64s/C93s Paschal Alleluias (no Dominican gabc); C104s vs p. 90*; js should take the LAST item of
  season.asc.al (M2 note).
- 1960 (me): R. 429 shorter Ember Saturday lessons (now possible: inter collects are wired); the 1st Sundays after Epiphany
  and Pentecost (Joseph's chant source); the true 1965 Holy Week (only the 1959 form is offered).
- iPhone overlap: fixed (exsurge hidden ℣. copy at MAX_SAFE_INTEGER broke the fit; js/app.js renderInto + js/chant.js).
- STANDING RULE (2 Dec 16:31): every feature must work in both calendars; first job next session: the three items in RULINGS.md "Both calendars, same features".
- 2 Dec 16:48: St Luke's Passion is on the Holy Wednesday page: tools/passion/gen_passion.js lucas --write makes
  gabc/op-passio-lc-01..25 (one per paragraph of lucas_parts.txt); build.py puts each above its text. The last section
  (the burial, "Et ecce vir") is in the Lamentation tone ADAPTED from p. 440 (rules in gen_passion.js) for Joseph to
  check. Next: marcus, joannes (same command), passio (Matthew: its printed ending is T.lamentation; Mt 27:63-65 in the
  normal tones by ruling Q7).

## NEXT SESSION, FIRST: fix the Passion settings (Joseph, 2 Dec 16:50: "we need to fix a lot of errors with this passion stuff")
St Luke (v281, gabc/op-passio-lc-*, Holy Wednesday) is a DRAFT. Go through it with Joseph, section by section, against the
Processionarium pp. 435-440 (TONES.md) and Fr Smith's English Luke (GradualeOP, luke_op), then fix gen_passion.js / tones.js:
1. Where the cadences fall: members are cut only at the Missal's ":" ";" "." "?"; long narrator sentences recite for whole
   lines; commas never get a mediation. Decide with Joseph when a comma (or a long member) takes the mediation/flexio.
2. Cadences before another voice ("Et misit Petrum, et Joánnem, dicens:" gets the before-Christ cadence on "Joánnem, dicens"):
   check each turn-end against p. 436 (which words the cadence spans; short "dicens:" / "ait:" alone?).
3. Paragraph breaks inside a sentence (lucas_parts.txt para 2/3 "…in quam intrat, | et dicétis…") are forced into a
   mediation: join such paragraphs for singing, or follow the Missal's own sentence.
4. Christus: the full incipit at EVERY sentence (ruling Q2) — confirm it sounds right in long speeches; check the
   mediation/final on short sentences and questions (interr).
5. "S" (all other speakers: Peter, the maid, Pilate, Herod, the thieves, the centurion) all take the turba tone: confirm
   the book means one Synagoga voice for all of them (p. 439).
6. The "*" in lucas_parts.txt para 15 ("…de ore ejus. * C Et surgens") is dropped: find what the Missal means by it.
7. The burial section in the Lamentation tone is ADAPTED (p. 440 prints only Matthew's): Joseph to check the rules
   (re-intonation f g, half bar = Parascéven pattern, sentence end = Pilátum-dicéntes, last = custódibus; B flat inside,
   natural at the end). The second printed half-bar shape (sepúlcrum) disagrees with the first; commas ignored.
8. Flats: Chronista finals and before-Christ with B flat (Q3), clamor/end cadences flat (Q8), "lápidem" natural (Q6):
   spot-check in the output.
9. Display: each paragraph's chant above its text; consider a "show the chant" toggle and voice labels (C / ✠ / S) in red;
   check phone layout (overlap check: python3 /tmp/ovl/check.py, copy it into tools/check/ first).
10. Then generate Mark (Tue), John (Good Friday), Matthew (Palm Sunday; printed Lamentation ending T.lamentation, Mt
    27:63-65 in the normal tones) with the fixed generator, and a PDF of each for Joseph (render via the site's
    OPChant + Chrome page.pdf, as done for Luke).
Also still open from today (see above): both calendars with the same features; the 1939 items; Holy Week preces
"Et ne nos" in tone 3; the altar-washing chants check; chant everything sung.
