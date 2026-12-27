# HANDOFF, 26 December 2026, 10:35 Lisbon

For the next Claude (Claude Code). Joseph is moving to a new chat; the work goes on exactly here, without starting anything over.
Site: https://dominicanrite.com. Repo: UltraPheonix/dominican-liturgy, public. **Every push to `main` goes live.**

## 0. Read first, in this order
1. `RULES.md` (all of it: it binds). 2. `RULINGS.md`, the two sections of 26 Dec 2026 and that of 22-24 Dec (Joseph's words). 3. This file.
4. `NOW.md`, entries v753 to v759. 5. `tools/passion/TONES.md` and the head of `tools/passion/en_point.py`. 6. `TODO.md` when a task below is done.
Then run `bash tools/handoff/setup.sh`. It puts the working tools back into /tmp/qc, makes /tmp/wt-push2 a link to this repo (all tools use that
name), starts the test site at http://127.0.0.1:8791 and says what is missing on this machine.

## 1. Where the site stands
- Published: **v759** (see `git log origin/main`). Order of work Joseph was given in the prompt: § 3a (design review), § 2 (Passions), § 3 (Holy Week). The working tree was clean after it, except data/hashes.json and data/status.json, which always show as
  changed: leave them.
- Passions: all four in Latin, checked against the Missal of 1939 word by word; all four in English with notes, in both forms of Holy Week. PDF of the four
  in English: made by `node /tmp/qc/hw/four.js` (-> /tmp/qc/hw/four.pdf; the page needs the test site).
- 1939 form of Holy Week (the default): all days there. 1959 (restored) form: whole from Palm Sunday to Maundy Thursday. Good Friday and Holy Saturday there
  still show the OLD, incomplete data (data/holyweek.js): no Passion on Good Friday.

## 2. The English Passions (new ruling 27 Dec: the old plan "like Matthew" is DROPPED)
Joseph, 27 Dec 22:49: "they don't all need Matthew's endings, keep their distinctive stuff, but fix clefs" (RULINGS.md, 27 Dec). So:
- **Never join tools/passion/en_point.py.** Mark, Luke 22,14 ff. and John keep Fr Innocent Smith's endings; Matthew and Luke 22,1-13 are Joseph's own.
- Clefs, in all four (`clefs()` in tools/passion/en_import.py): narrator c3; Christ cb3 (cb2 for Eloi, "It is finished", "Father, into your hands"); the others and the
  crowd c2; the ending c4. The flat of Christ stands at the clef, never before a note. `narrator_flat()` writes the B flat of the narrator's endings where Fr Smith left it out.
- After a change: `python3 tools/passion/en_import.py && python3 tools/chant/flats_cadence.py --write`, twice, with the same result; compare every pitch and flat with the version
  before; `python3 /tmp/qc/hw/scan.py`; `python3 /tmp/qc/hw/turns.py mc marcus`; `node tools/check/passions.js 390,1300 1` ("empty" must be 0); look at every page of the PDF.
- Not decided, left as the settings have them (§ 4, 4 and 6).

## 3. TASK TWO: finish Holy Week ("Can you finish Holy Week please, the entire thing", 26 Dec 10:07)
**A. Good Friday, restored form (1959).** Write /tmp/qc/hw/src59/Quad6f.in in the manner of Quad6h.in, make tools/hw39/Quad6f_59.src from it
(`python3 /tmp/qc/hw/src59/mk.py Quad6f`), build with `python3 tools/hw39/build.py`. Directives (FROM, DROP, SUB, BEFORE, P7 ...): head of build.py's readsrc.
- Source of the rubrics and texts: Missale O.P. 1965, book pp. 125-138 = pdf 96-103; machine text tools/hw39/src65/m65_p096..103.txt (check on the page image).
  English: St Dominic Missal 1959, pdf 375-401 of dm.pdf. Lessons (Osee 6, Exodus 12), tracts, John's Passion: take from Quad6f.src with FROM.
- **Trap: the solemn prayers.** The Missal of 1965 has the NEW wording of 1965 for no. 4 (Pro res publicas moderantibus), 7 (Pro unitate christianorum),
  8 (Pro Iudaeis: "faciem suam super eos illuminare dignetur") and 9 (Pro nondum in Christum credentibus). The restored form on the site is that of **1959**.
  So these are NOT to be taken from the 1965 book. The St Dominic Missal of 1959 (pdf 392-393) has the older ones: for heretics and schismatics, "for the unbelieving
  Jews, that our Lord God would withdraw the veil from their hearts", for the pagans. The Latin of 1959 is that of 1939 (Quad6f.src), but whether "pérfidis" stood in
  the Order's book of 1959 must be found in a Dominican book of 1959, not guessed. If none shows it, ask Joseph. Nothing is softened or left out
  (his words of 22 Dec: "you do not know better than the authors of that book"; "keep the English as harsh").
- Adoration of the Cross, Communion: chants in Cantus Gregoriani ... 1959 (gabc/op59-*). Then add '1959 Quad6f' pages to PAGES59 in build.py; passEn already gives John.
**B. Holy Saturday, restored form.** Missale 1965 pdf 104-117 (book 139-165), English dm.pdf 402-434: fire, candle, Exsultet (the reformed words need their own
  notes, printed in that Missal), four lessons with their prayers, litany, blessing of the water, promises, Mass, Lauds. Same way of working.
  The Exsultet of 1965 may also differ from 1959: compare with Cantus Gregoriani ... 1959.
**C. 1939 form:** Thursday after the Mass (washing of the altars, Mandatum, Compline), Good Friday and Holy Saturday still to be read against the Missal of 1939
  (`python3 /tmp/qc/hw/proof39.py KEY A B`; M39.pdf, book page p = pdf p/2+34; two book pages on each pdf page).
**D. After each day:** `python3 /tmp/qc/hw/cmp59.py KEY A B` (our text against the 1965 text both ways; explain every difference), noen.py (chants without English),
  dbl.py (Latin printed twice), `node tools/check/holyweek_all.js 390,1300 1959 KEY` ("bad 0"), the four booklets (`node /tmp/qc/hw/bk59.js KEY`), and look at the
  page on a phone and on a computer (`node /tmp/qc/site/hs.js 390|1300 1959 KEY out.png "heading" 1500`). Publish each day when it is done.

## 3a. DESIGN REVIEW, asked for on 26 Dec 10:30, only begun ("Can you see the new emil skill I installed, and can you review the website design using that skill?")
His own copy could not be seen from the old chat (it is on his Mac; Claude Code there should list it: emil-design-eng). The published text was read instead:
https://github.com/emilkowalski/skills (skills/emil-design-eng/SKILL.md, also review-animations). It wants the findings as ONE table, Before | After | Why.
Only the CSS was counted so far (style.css, shell.css, play.css, hwset.css and the style blocks of the pages). **No page was looked at with it yet, nothing was changed.**
- Good already: no `transition: all`; most buttons shrink a little when pressed (.97); reduced motion is respected in many places; menus open in .18s.
- To look at: `ease-in` in three places, where the skill wants ease-out (style.css:979 .wel.out .wel-card; shell.css:1550 view-transition-old; shell.css:1610 .srch-away).
- 54 transitions longer than 300 ms: most belong to the tour, the welcome and the sky, which are seen rarely or are meant to be slow. Judge the others one by one
  (.o-tip .4s, .rt-cov min-height .5s, .lbx-card background-size 1.6s, the pictures of Today .6s, a.pc .45s).
- 26 transitions of top, left, width or height instead of transform: tour, welcome dots, .top, .jump, .hours, .ph-cap, .pr-steps, .rt-jump, .pc-jump, .app-bar.
- About 16 different cubic-bezier curves: two or three named ones would do. `scale(0)` twice in style.css.
- About 117 lines with :hover, only 8 lines with `@media (hover: hover)`: see which hovers move something or stay stuck after a tap on the phone.
- gPop always grows from "30px 0": should grow from the button that opened it.
- Not looked at: swipe and drag of sheets, animation on keyboard actions (search, arrows between days).
Remember what he asked for himself: moving skies, "absolutely stunning", "I want people to feel relaxed". The skill's rules are for menus and buttons, not a reason to take the skies away.

## 4. Questions open for Joseph (do not decide them; do not ask again before they matter)
1. Restored Matthew: the last verses (27, 57-60) are set in the tone of the Lamentations by the rule of the Processionarium 1913, p. 440; no book prints them so.
2. Restored Thursday: Benedicamus Domino is said (Missal 1965, p. 123), no book gives its notes; the tone of the Sundays before Easter is used.
3. Printed English of the Passions: Matthew in the St Dominic Missal of 1959, the others in the Douay-Rheims: one version for all?
4. In Mark, Fr Smith gives three lines to another voice than the Missal (14, 69; 14, 71; 15, 18 "Hail, King of the Jews").
5. Older: Roman melodies for 53 texts without notes (none used)?; the Sunday after the octave of Epiphany 2027 on 20 or 14 January; an iPhone app in Swift;
   the clean-up of the repo; does the moving sky run smoothly; go on with the Lent of the 1962 Office (PAUSED: only on his yes; the work files are on his Mac,
   ~/Desktop/overnight/qc1221/w62_work.zip, and tools/office/o62/README.md).
6. The loud cries and the death ("cried out in a loud voice", "breathed his last"): B natural in the English settings (Fr Smith writes the natural himself at Mark 15, 34), B flat in
   our Latin (ruling of 2 Dec, Q8). The last cadence of all, in the tone of the Lamentations: B flat in the English (so Fr Smith and Joseph himself), natural in the Latin (Q6).

## 5. How Joseph wants the work done
- Absolute accuracy. "Following the rubrics is the most important thing, the rubrics that are followed need to be from the correct text and year." Dominican
  books only, pre-1955 rite (the restored Holy Week and the 1962 Office are options). Never invent text or melody. 1909 rubrics for 1909, 1924 for 1954, 1962 for 1962.
- "Do not leave anything out at all." English as harsh as the Latin. All rubrics in English. No square brackets. Rules and proofs in the closed list at the foot.
- Look at every changed page on phone AND computer before publishing: "UI, UI, UI"; pretty, not cluttered.
- Push small and often. With every push: NOW.md, data/whatsnew.json (first item), js/status.js (text), TODO.md, and RULINGS.md when he has said something new.
- At most 2 helpers at a time; keep credit use low; heavy reading on his Mac. Never report a check that was not run. Own mistakes plainly.
- Short plain answers, the answer first. When he sends a message during the work, answer it, then go on. "Keep working until I tell you to stop."
- He asked: when explaining code, simply, with examples.

## 6. Publishing
`bash tools/handoff/push.sh /tmp/msg.txt` with the commit message in that file (last line: `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`, or the model
in use). Read the printed list of files for strays. It runs the sweep of the Mass page (4-8 minutes) and ends with "pushed vN". Then
`git fetch -q` and `bash /tmp/qc/r/livecheck.sh origin/main sw.js <files>` until every line says "same" (up to 4 minutes): only then say it is live.
- Edit js/ and *.css, never min/ (made by `node tools/speed/min.js`). Do not edit while a push runs.
- **Never:** `git checkout -f --detach origin/main` or `git reset --hard` in this tree; scans or page images on GitHub; deleting remote branches; `rm -rf *`.
  On his Mac: install nothing, delete nothing (move to _to_delete/), write only in ~/Desktop/overnight/qc1221/ and ~/Desktop/overnight/chant/v2_1222/ and in the repo.
- One browser check at a time (`flock /tmp/browser.lock` on Linux). Long checks (holyweek_all, passions on two widths) take 5-10 minutes: run them in the background.

## 7. Sources for Holy Week (Joseph's Google Drive; none of them goes on GitHub)
| Book | Drive id | Here |
|---|---|---|
| Missale O.P. 1965 (58 MB) | 1hd2W-jxS7sdwsxZzwooBKZvSMzsg9QkM | text of pdf 86-117: tools/hw39/src65/m65_p*.txt |
| Officium Hebdomadae Sanctae O.P. 1965 | 1Ra9C4ir8Ps8fAFTFQqjo93M2o-bxgHl_ | first 80 pages: tools/hw39/src65/ohs65_first80pages.txt |
| Cantus Gregoriani ... Hebdomadae Sanctae O.P. 1959 | 1crq8jRLODZTiACfHuaCS0id0h8CP2nvN | notes: gabc/op59-* |
| St Dominic Missal 1959 (dm.pdf, with text; 77 MB) | 1ktGeacrO6Iwys7-MPMF3-_OFVWjuvrCT | also https://media.musicasacra.com/dominican/dm.pdf |
| Missale O.P. 1939 (M39.pdf, 50 MB) | 1oowwnWoHvX46HV82VFg2pN58gaEa67QW | tools/hw39/*.src |
| Triduum 1927, Processionarium 1913 and 1930, Graduale 1950 | | Mac: ~/Desktop/overnight/pdfs/ |
Big files: `curl -sL -o X "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"` (works when the file is shared by link), or the Mac.
The tools expect them at /mnt/user-data/uploads/overnight/pdfs/, /tmp/en_sources/dm.pdf and /home/claude/dl/missal/M39.pdf.

## 8. What went wrong before, so that it does not again
- A page script with one missing `var` broke the whole Holy Week page in a test: always run a browser check, `node --check` is not enough.
- A staff that held only "c." passed the check "empty 0": look at the printed pages with your own eyes.
- A test that finds nothing must be shown to find a planted fault. A booklet test once opened the wrong day (`#Quad6h&hw=1959` is the right address).
- Regrouping the blocks of Holy Week (hwBlocks in js/app.js) made the English lessons stay in Latin: after such a change try the page in English too.
