# join: one tree with all the rites (23 Dec 2026)

Tree: /tmp/wt-c (local commits only; live v636 = d79f66ac is taken in). Nothing pushed.

## What is joined
- 13 new rites on rites.html: #visit, #excom, #chapter, #refectory, #prior, #master, #gencap, #magister, #convent, #legate, #prelate, #prince, #rules; and the preparation and thanksgiving on prayers.html.
- Elections: #master and #prior, each with the books 1869, 1913, 1930. chap's #election is split between them; the old address #election (also #election-pos ...) opens #master. The two rubrics of the Cæremoniale are out of 1913 and 1930. Settings: "The Master elected is" present / not present, "The Prior elected is" a Provincial / a Conventual Prior.
- The book of 1869 is remembered for the elections alone: who chooses it there keeps his 1913 or 1930 everywhere else.
- #nuptial cannot be reached: not in the list, not in the data, not in what is loaded, not in the search. Its source stays in tools/rites/caer_text.txt; caer.py says why (HELD).
- First page, eight groups: Penance; The sick and the dying; The dead; Entering the Order; Chapter and house; Receiving a Prelate or a prince; Confraternities and benefactors; Blessings.
- One name was used twice: proc3's setting "vis" is now "pvis" (the Bishop's visitation); chap's "vis" is the form of the prayers with the sick.

## Changed by me in the joining (please know)
1. The site's remark at the head of #chapter, #gencap, #refectory, #excom and the elections of 1869 ("The Cæremoniale names most of the prayers by their first words only ...") is out of the rite. The same stands under "About this text" already.
2. #prior, 1913 and 1930, short rubric: "and the one who holds the first place says Pater noster" (it said "the Provincial", which is wrong at the election of a Conventual Prior). The full rubric is untouched.
3. #convent: the row "Wear: The book names no vestments" is out.
4. #rules: heading "The Arrival of the Visitator" (it said "Visitor", the text "Visitator").
5. "About this text" of the rites of the Cæremoniale gave its pages after the name of the Breviary (as if Breviary p. 553). They now stand after the Cæremoniale.
6. #visit and #magister: "Who leads it", not "Who may give it".
7. Print: where a page has rubrics only, the title stood alone on page 1 (#convent, #rules, #legate). A page may now break between two rubrics. This holds for the live rites too.

## What differs from live (v636) in what is live already
- Every text, rubric, note and score of the 17 live rite files and the rows "Wear / Have ready" are the same (script), but for one page number: 1924 "Ad cenam vitæ" p. 175* (was 174*; seen on the page).
- "About this text" of the seven rites of the Third Order and Confraternities named no Latin title (empty brackets): js/rites.js had the function laOf twice. Now the title stands.
- First page: the groups above. Print: page breaks (7).
- prayers.html: only additions, and three lines of the head (introduction, note, contents).
- burial.py: nothing to do. It says "familiars" already (since v634).

## Texts of the new rites against what the second reader read
- chap's rites and proc3's rites: line by line the same (text, English, rubrics, page, notes), but for 1-4 above and "Ad cenam" p. 175*. In #convent one "Orémus" of p. 76 no longer counts in the page range of the rite.
- Elections, each case and each book: the same lines in the same order as in chap's #election and proc3's #master / #prior, without the two rubrics of the Cæremoniale.
- All 62 corrections of revchap stand, but the two on n. 1844 that fall away by the verdict.

## What came with live v636
v636 set the Psalter of 1909 right from its pages; the rites and prayers.html are built from it. So four verses of the Creed in the exorcism against storms (#blessings-extem) now have the flexa sign that p. 30 prints (seen on the page), and Psalm 129 and the Canticle of the three Children on prayers.html have the commas and spelling of the corrected Psalter.

## Tested
- tools/rites/build.py and tools/prayers/build_prayers.py: pass, twice the same.
- Browser, port of my own, under the lock:
  - tools/check/rites_ui.js (now takes every rite of the first page by itself, and every blessing): 470 views light, 470 dark, 360 and 1300 px, Latin / Latin on top / English on top / English: nothing empty, no mark left, nothing wider than the page, all notes drawn. It names only the round play buttons beside the notes (32 px), which are so on the live site.
  - tools/check/rites_ui_sick.js walk (new): every combination of every setting of the 13 new rites, 558 at each width, 1116 in all: 0 faults.
  - the same, sick: Communion of the sick, commendation, burial: 154 views, 0 faults.
  - the same, print: each new rite with short and full rubrics: every score drawn; made into PDFs and looked at in part; all the rites together: 36 sheets, 411 of 411 scores.
- By eye: every new rite on a phone (390) and a computer (1300); the elections of 1869, the Chapter, the Legate, the sick and the refectory in the dark; the settings of six rites; nine printed pages; prayers.html on both.

## Files to push
push_files.txt (38 files; no file is removed from live). sw.js: 13 new files in the list kept for use without a connection; its version is that of v636, push_files.sh raises it.
Not touched, to do at the push: NOW.md, TODO.md, status.html, data/whatsnew.json ("Other Sacraments + Rites" does not name the new rites).

## Open
- #nuptial: pictures of the Missal of 1939, pp. 96*-97*, then a reading. Until then the first page says nothing of it.
- processions.html (live) and tools/proc/proc_data.py still have "kinsfolk" for "familiares" (weekly procession or All Souls): should be "familiars", as in the burial. Not changed: another's file.
- tools/hw39/gen_quad6h_prime.js still says that no Dominican book gives a tone for Psalm 116: untrue (1913 p. 388, 1930 p. 399).
- js/shell.js, search of the site: finds the page, not the single rites ("election", "refectory").
- proc3's processions (processions.html, proc_monthly.py) are not in this tree.
- Library: the scores of the new rites are not in it yet (tools/library/build_library.py; Joseph, 22 Dec, 10:05).
- Without notes, because no page seen has them: chap's report, "Chant".

## Not checked
- An iPhone or Safari; paper. The tap on "All the rites" was run only in the check. English-only view was looked at by the script, not by eye.

## Last state
- v637 (Mass page) went live meanwhile and is taken into /tmp/wt-c too; it touches none of these files but the version in sw.js.
- The last run after the last build: rites_ui.js 105 views of the new and the touched rites, print of all: 0 faults.
- prayers.html on a computer: an address with a place in it (#post, #praeparatio, and a click in the contents) stops 1,300 to 2,100 px too high; on a phone it is right. This is so for the old parts of the page too (the estimated heights of prayers not yet drawn). Not changed.
