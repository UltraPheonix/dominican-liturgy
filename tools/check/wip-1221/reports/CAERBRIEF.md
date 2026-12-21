# Brief: the Cæremoniale, against both Offices (21 Dec 2026)

Read /tmp/qc/BRIEF.md first (project, toolbox, data format, read-only rule), then this.

**The owner (Joseph), 21 Dec:** "Read the ceremoniale, read the rubrics for each date, make sure everything is perfect." And earlier today: the general
and the particular rubrics must be followed for each day, and the 1909 rubrics are used for 1909 and the 1924 for 1924, never mixed.

**The book.** Cæremoniale S.O.P. 1869. Text: /tmp/wt-qc/tools/caer/text/*.txt, Latin and English by paragraph, `[number | page]`, read on the page images
and proofread on 18 Dec; table of contents with paragraph numbers in /tmp/wt-qc/tools/caer/toc.md. There are no page images here: the text is your source.
Read the Latin; the English beside it is a translation made for the site.

**How it governs.** It is one book for both Offices: it says what is done (standing, bowing, prostrating, who begins, who sings, lights, bells,
processions). For what is SAID and for ranks, octaves, Preces and the like, each Office follows its own Breviary (1909 or 1924), which are later than 1869:
where the Cæremoniale and the Breviary of that Office differ on such a point, the Breviary wins, and you note the difference. Ranks and seasons are always
those of the Office in question (`q.py title 1909 ...`, `q.py title 1954 ...`), never of the other.

**What the site shows.** Choir notes inside the Hours: lines with the flag c (in choir) or cf, ending in a paragraph number like ⟨642⟩. One program writes
them for both Offices: /tmp/wt-qc/tools/office/posture.py (296 lines; read it all). Notes also come from tools/office/b24/finish24.py and tools/b09/finish09.py.

**For every paragraph in your part of the book:**
1. What does it order, for which Hours, which ranks, which days from 2026-11-01 to 2027-12-31?
2. Is there a note on the site for it? Is it right in substance, on the right line, on exactly the days it should be, with the right number, and absent on the
   days it should not be? Test by script over all days and both Offices; look at samples of each kind with `q.py show`.
3. If the site has nothing for it although it concerns something done in choir at an Hour, list it as `missing-note`, with a short Latin note in the
   style of the others (the book's own words, shortened, never invented) and the line where it belongs. Do not list things that concern only the sacristy,
   the kitchen, bells, vestments or the Mass.
4. If a note contradicts the Breviary's own rubric on that day's page (known case: 24 December Matins, "Prosternunt se" against "Non fiant
   prostrationes"), that is severity A or B.

Days from 21 December 2026 to 13 January 2027 come first.

**Already known, do not report again:** /tmp/qc/out/rub54/report.md item 25, /tmp/qc/out/rub09/report.md item 44, /tmp/qc/out/options/report.md.

**Write as you go** to /tmp/qc/out/<your-area>/ledger.tsv, one line per paragraph: number / page / what it orders, in a few words / verdict (ok, WRONG,
missing-note, not-in-the-Office, none-in-range, breviary-differs, not-checked) / dates and evidence. No paragraph of your part may be left out silently.
Errors in full in report.md: date(s) or rule, Hour, line, what the site shows, what it should show, the paragraph quoted in Latin with its number, severity.

The machine is small and shared: `nice` your scripts, one at a time, under 5 minutes. Do not start other agents. Do not change any file of the site.

**Final message:** at most 400 words: errors first, then the counts of each verdict, then what is not checked.
