# pret54: the Gospel of the Pretiosa, 1954 Office (worktree /tmp/wt-pret, base v615 = 73c0446e, uncommitted)
## P1 (22 Dec 2026 - 13 Jan 2027): READY, 22 Dec 2026
Changed days (12): 2026-12-22, 23, 26, 27, 28, 29, 31; 2027-01-01, 02, 03, 06, 10. Kept (the Breviary's own page): 24, 25, 30 Dec, 5, 13 Jan. Kept (Rule): 4, 7, 8, 9, 11, 12 Jan.
New: tools/office/mart25/evangelia1925.json (11 Gospels, 12 entries, from the page images), tools/office/pretiosa54.py (DAYS limits it to P1), one line in tools/office/after.sh.
Two misprints of the Martyrology corrected with a note: p. 340 "circumcirerétur" -> circumciderétur (Brev. 1924 p. 319); p. 395 "et quidem prudéntes" -> quinque (struck by hand in the copy; Missale 1933 p. 669).
Left as printed: "nomen eius Jesus" (p. 340), "dixit illi. Beátus" and the like.
English: Douay-Rheims from data/r33 (Missal 1933) or the III Nocturn of the day, cut like the Latin; en_from in the json.
Checks: line diff against v615: 24 cells (12 Latin, 12 English), all the Pretiosa lesson; second run of pretiosa54.py and of after.sh 1954: nothing changes; en_in 1954: nothing; qc_office 1954 on the 23 days: the same 2 old faults as v615, none new;
check54's PRETIOSA rules: pass on all; office_page.py (1954, both widths) on the 12 days: 0 problems; the text of 22 Dec Prime read as the page shows it (the screenshot itself was half covered by the "What's new" window: the look not judged by eye); words compared with a second machine reading of the pages.
Not done: orank_rules54 (no engine change), 1909 pages in the browser (not touched).
Note: the bearing rubric "ad Evangelium stant" (665c) is missing on 31 Dec, 2, 3 Jan (heading "Evangelium", caerA's finding; posture.py, not mine).
