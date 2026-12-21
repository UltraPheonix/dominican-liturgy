# Brief: the particular rubrics, day by day (21 Dec 2026)

Read /tmp/qc/BRIEF.md first (project, toolbox, data format, read-only rule), then /tmp/qc/RESOURCES.md, then this.

**The owner's rule (Joseph, 21 Dec):** "The rubrics, both in the general instruction and the daily particular rubrics, need to be followed for each
perfectly." And: "Make sure that the 1909 rubrics are used for 1909 and 1924 for 1924, do not mix them up at all."

**One book only.** You are given one edition. Judge its days by that book alone.
- 1954 Office: Breviary of 1924 (q.py book `1924`), its general rubrics (tools/office/rubrics/text/1924-*.txt), Antiphonarium 1933, Ordo 1944.
- 1909 Office: Breviary of 1909 (q.py books `1909.1`, `1909.2`), its general rubrics (text/1909-*.txt), Completorium 1911, Ordos 1913 and 1916.
Never use the other edition as proof, not even when the wording looks the same. If the site's text on a day follows the other edition's rubric, that is a
finding: put it under "Mixed books".

**Your list.** A JSON list of rubrics cut from the machine text: p = pdf page, h = running head, s = last heading, t = text. It was cut by a script:
some items are not rubrics (skip them, verdict `not-a-rubric`), some lack their beginning, and the script missed some. When you open a page, look for
rubrics on it that the list lacks and add them.

**For every rubric on the list:**
1. Which days from 2026-11-01 to 2027-12-31, and which Hour(s), does it govern? Work it out from the rubric, its page and the calendar of that Office
   (`q.py title RITE FROM TO`). "None in this range" is a valid answer; say why in two or three words.
2. Does the site do what it orders on every one of those days? Compare the Hour as shown (`q.py show`), both the text said and the rubric lines shown.
   Many rubrics repeat a pattern (e.g. "Memoria de Octava", "Versus ... dicatur quotidie usque ad"): test those over all their days with a script.
3. Where the machine text is unclear, open the page image. Every finding of an error must be seen on the page image.
A particular rubric on a day's own page wins over the general rubric.

**Order.** Days from 21 December 2026 to 13 January 2027 first, then forward through 2027. Past days last.

**Already found, do not report again:** /tmp/qc/out/xmas54/report.md, /tmp/qc/out/xmas09/report.md, /tmp/qc/LEDGER.md. If your rubric is broken by one
of those known errors, give the verdict `known`.

**Write as you go** to /tmp/qc/out/<your-area>/ledger.tsv, one line per rubric, tab-separated:
page / first 8 words of the rubric / days governed (dates or a short description with the count) / verdict (ok, BROKEN, known, none-in-range,
not-a-rubric, not-checked) / how checked, or the evidence. No rubric may be left out silently. Errors in full in report.md: date(s), Hour, what the site
shows, what it should show, the rubric word for word with book page and pdf page, severity A/B/C.

The machine is small and shared: `nice` your scripts, one at a time, under 5 minutes each. Do not start other agents. Do not change any file of the site.

**Final message:** at most 400 words: errors first (A, then B), then the counts of each verdict (they must add up to your list), then what is not checked.
