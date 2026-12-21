# Brief: "Other Sacraments + Rites" (21 Dec 2026)

A new section of dominicanrite.com, asked for by the owner, Joseph, today. His words: "I would like you to also include celebrations such as the reception
of habit or the professions of friars and nuns, in the traditional rite, as well on the website I would like the full anointing of the sick of a friar, and
the dominican rite of penance ... the section should be called other sacraments + rites, there should be english for everything". And: "Make sure it is perfect."

**His decisions (21 Dec):**
- Editions: both, with a switch (the edition of 1909/1913, and the later form of 1924/1930/1949 where one exists), like the two Offices. Never mix them: each
  edition's text and rubrics come from its own book, and each line knows its book and page.
- Page features: fill in the name (typed name instead of N.); friar / sister and one / several (Latin and English endings change); chant notes (after the
  texts); a printable booklet.
- Place: its own page in the main menu.
- English for every line, the rubrics included.

**Work in** /tmp/wt-rites only (a worktree of the live site, v606). Do not push, do not commit, do not touch other worktrees. Read RULES.md and
tools/WORKING.md there first. The site's English is plain and reverent, "thee/thou" for God as in the rest of the site: see data/office and tools/caer/text.

**Sources in hand**
- Breviary 1909 vol. 1 (q.py book `1909.1`; /tmp/qc/t/q.py page/img): absolutions pdf 1517-1521; prayers in visiting the sick pdf 1542-1545; commendation of the
  soul pdf 1546-1549; prayers after death 1550-1552; carrying the body 1553-1555; blessings 1522-1526; table 1506-1508; travellers 1511-1516; elections 1509-1511.
- Breviary 1924 (`1924`): absolutions pdf 2078-2080; the sick 2099-2103; commendation 2104-2108; after death 2109-2112; blessings 2081-2086; table 2072-2075;
  travellers 2076-2077.
- /home/claude/rites/formularium_1913.pdf (Formularium benedictionum et absolutionum, Cormier 1913, 71 scans of double pages, no text layer).
- /home/claude/rites/unctio_1949.pdf: MISLABELLED, it is pp. 166 ff. of the Processionarium of 1913. Do not use as 1949.
- /home/claude/rites/absolutio_1949.pdf (one page, text layer).
- Cæremoniale 1869, tools/caer/text and tools/caer/toc.md (Pars IV cap. II art. V, nn. 1902-1937, on the sick is NOT among the texts yet).
- To come from Joseph: Processionarium 1913 and 1930, and the Cæremoniale's scan.
Render scans with pymupdf and read the images: the image is the authority. Nothing is invented, filled in or borrowed from the Roman Ritual. A word you cannot
read is marked and listed.

**Step 1, your job now: Penance and the Anointing of a sick friar.**
1. Data: data/rites/penance.json and data/rites/anointing.json. Suggested shape: {id, title:{la,en}, editions:{"1909":{book, parts:[...]}, "1949":{...}}}, each part a list
   of lines {k: rubric|versicle|response|prayer|psalm|heading|formula, la, en, src:"book p. (pdf)"}. Variable words are written as tokens, for example {fratrem|sororem|fratres|sorores},
   and {N}; only where the book's own rubric or plain grammar requires the change, and list every token in the report so that it can be checked.
   Rubrics that depend on a case (layman or cleric, danger of death, only one anointing) become switches, never deleted text.
2. Penance: the common form, the shorter form, the shortest in danger of death, the form in time of Jubilee, the notes; the general absolutions for friars and
   for sisters (1909 vol. 1 pdf 1518-1519); the papal blessing at the hour of death belongs with the dying, not here. The order in which priest and
   penitent speak only as far as our books give it: say plainly in the report what they do not give.
3. Anointing: the whole rite from the bell to the end, with its psalms (use the site's psalter by reference, data/office/psalter, checking the verses against the
   scan), the litany if it is there, every rubric.
4. English for each line, made fresh; scripture and psalms as elsewhere on the site.
5. The page: rites.html with js/rites.js, built like the site's other book pages (caeremoniale.html, breviary-rubrics.html, js/pages.js, js/ui.js, js/pagelang.js; styles
   where the site keeps them): title "Other Sacraments + Rites", a list of the rites, one rite at a time, the switch Latin / Both / English, the edition switch,
   the name, friar / sister, one / several, full or short rubrics, source line at the foot. Phone first (360-390 px), light and dark, no sideways scroll, large
   touch targets (at least 40 px). Add it to the main menu in js/ui.js (NAV) in the way that suits a phone; if the bar has no room for one more, say what you
   propose and put it in the menu that opens. Short note at the head: these are the texts of the books as they stood; a priest uses them within the
   faculties and permissions he has.
   Later steps (chant, booklet) need only be possible, not built.
6. Look for the nuns' own book in the traditional rite (clothing, simple and solemn profession, consecration or veiling of nuns O.P.; for example the Constitutions of the
   nuns of 1930, or a ceremonial for them) with WebSearch and WebFetch: report title, year, library and link. Do NOT download anything: Joseph decides first.

**Check** every Latin line twice against the image, the second time from the finished page. Test the page in the browser (playwright; `flock /tmp/browser.lock`;
serve /tmp/wt-rites on port 8796 and stop the server at the end).

**Final message:** at most 500 words: what is done, what the books do not give, unreadable words, the token list, what you found for the nuns, what is not checked.
