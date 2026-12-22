# The rest of the rites and processions (Joseph, 22 Dec 2026, 17:41-17:51: "Are there any other rites in the books on my Google Drive that need to be added in?" ... "Can you start work on the rest of those rites that you mentioned"; "Every bit of text needs its proper chant, and the propers do as well")

First read /tmp/qc/SWARM.md whole (common rules; its last sections are Joseph's newest words: nothing left out; the English as harsh as the Latin; chant for every sung text). Then RULES.md in /tmp/wt-push2.

**Books** (page images are the authority; the machine text only finds the place):
- Processionarium 1913: /home/claude/rites/ (PDFs) and /home/claude/rites/vision/vision_1913_Processionarium_Cormier/pNNNN.json; pdf page = book page + 16.
- Processionarium 1930: .../vision_1930_Processionarium/; one pdf page holds two book pages; pdf = (even book page + 26)/2.
- Cæremoniale 1869: .../vision_1869_Caeremoniale_juxta_ritum_OP_IA_Google_copy2/; pdf = book page + 27.
- Formularium 1913 (blessings and absolutions): images /tmp/qc/r/form/t/, pdf = (p - p%2 + 6)/2.
- Breviaries' appendices 1909 vol. 1 (starred page n* = pdf 1306 + n), 1924 (n* = pdf 1898 + n): python3 /tmp/qc/t/q.py page|img|find (see its head).
- Antiphonarium 1933 (chant), Graduale 1950: see tools/chant/NOTES.md. Page pictures of the Processionaries: /tmp/qc/out/rites/pg.py 1913|1930 PAGE...
- Nothing Roman, nothing after 1962, nothing from the modern books of the Order (1999 rite of profession etc.).

**How the site keeps them**
- A rite (rites.html): one Python file in tools/rites like habit.py, veil.py, viaticum.py (short, model: habit.py + veil.py), registered in tools/rites/build.py; JSON in data/rites; js/rites.js reads it. Both editions (1913, 1930) where both have the text. Marks and keys are explained at the top of tools/rites/*.py. Each rubric has a short form (it must say EVERYTHING that is to be done, said or known, and the reason the book gives) and the full Latin + English; each line has its page (src). "Who may give it / wear / have ready" stands in need.py, only from the book. Names N., one or several, man or woman: the tokens as in habit.py.
- A procession (processions.html): built by tools/proc/build_proc.py from tools/proc/gabc and the text; follow what is there for the Ascension, St etc.
- Chant: GABC read from the page image staff by staff (clef, every note, bar), in the way of tools/chant/NOTES.md and /tmp/qc/out/chantbur/report.md: read it twice, the second time without looking at the first; compare with GregoBase or a chant already on the site (data/chant/op, data/chant/office.json, tools/proc/gabc) where it has the same piece; draw it with js/chant.js and look at it beside the page. Never infer or reconstruct a note: what cannot be read is listed.
- English: traditional (thee, thou), exact, line for line, marked AI like the other rites; Scripture from the Douay as elsewhere on the site.

**Work**: in a git worktree of your own (`cd /tmp/wt-push2 && git worktree add -q --detach /tmp/wt-NAME origin/main`), never write in /tmp/wt-push2, never push, no downloads, no `rm -rf`. Browser only under `flock -w 900 /tmp/browser.lock`, one short run at a time. 2 CPUs are shared by all: no long loops.
**Hand over** in /tmp/qc/out/NAME/: the new files, a patch for changed files (`git diff > NAME.patch`), report.md (what stands, pages, what is NOT done or not sure, what you want decided; plain and short). Say honestly what was not checked. A second reader reads every line on the pages afterwards.
