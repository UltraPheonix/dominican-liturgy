# Common rules for every helper (22 Dec 2026, second swarm; Joseph 11:15: "Also feel free to swarm it now")

**Project.** dominicanrite.com: the pre-1955 Dominican Rite. Real people pray from it. Three words from the owner, Joseph: (1) the site lets people pray in the
Dominican rite; (2) following the rubrics of the right book and year is the most important thing; (3) everything must be absolutely accurate. He has been upset by
work that slipped through the cracks: do less, but right, and say plainly what you did not check.

**Books.** "1909 Office" = Breviarium O.P. 1909 (Cormier, 2 vols) and nothing from the book of 1924. "1954 Office" = Breviarium S.O.P. 1924, nothing from 1909. Rites =
Processionarium O.P. 1913 and 1930, each edition by itself. Dominican books only, nothing Roman, nothing after 1962. The page IMAGE is the authority; machine text only
finds the place. Never invent, infer or reconstruct a text or a melody. What you cannot read or find is written down as open, not filled.
A misprint of the book is corrected only with a note. The spelling, accents and punctuation are those of the page.

**English.** Scripture: Douay-Rheims (Challoner). Other texts: an English already on the site for the same Latin if there is one; else your own faithful translation, in the
register of the texts around it (thee/thou), marked as AI. Never Latin in the English column.

**Toolbox.** `python3 /tmp/qc/t/q.py` (no arguments = help): show a day, search, print and picture the books. pdf pages: 1909 vol. 1 = page + 86 (n* = 1306 + n);
1924 = page + 78 (n* = 1898 + n); general rubrics of 1924 [n] = pdf 20 + n. Processionarium 1913 pdf = page + 16; 1930 pdf = (even page + 26) / 2 (double pages);
PDFs in /mnt/user-data/uploads/overnight/pdfs/ (1913_Processionarium_Cormier.pdf, 1930_Processionarium.pdf, antiphonarium_1933.pdf). Machine text of the two
Processionaries: /home/claude/rites/vision/. Picture of a page: pymupdf, crop, save a PNG, look at it with Read (crop to what you need; about 700 px per page is legible).
Data format: /tmp/qc/BRIEF.md, section "Data format". The rules of the project: RULES.md, RULINGS.md, NOW.md, tools/WORKING.md in /tmp/wt-push2 (read what touches your work;
Joseph's dated rulings win).

**Where you may write.** Only /tmp/qc/out/<your name>/ and, if your brief gives you one, your own worktree. NEVER edit /tmp/wt-push2, never commit, never push, never touch GitHub.
Start no other agents. Stop only processes you started. No `rm -rf`, no `git reset --hard`. No installs, no downloads. Do not use Joseph's laptop.
**The machine** has 2 CPUs and 8 GB shared by eight: `nice` every script, one process at a time, stream big files, never print big files to yourself.
The browser only under `flock -w 600 /tmp/browser.lock`, for at most 2-3 minutes at a time.

**Save as you go** (your files are copied to a safe place every 15 minutes) and keep /tmp/qc/out/<your name>/report.md up to date: what is done, page by page, what is open.
**Final message:** at most 250 words: what is ready and in which file, how you checked it, what is open or doubtful, what you did not check.

## NOTHING IS LEFT OUT (Joseph, 22 Dec 2026, 17:24-17:25)
"Yes, stop doing that it's offensive to me that you removed that stuff." "Do not leave anything out at all, you do not know better than the authors of that book."
So: every text and every rubric of the book is given, whole, in the book's words, however harsh, long, old or restricted it is. No helper and no lead leaves out, shortens, softens or hides anything, and none
translates it milder than the Latin is. What the book reserves (to Prelates, to those with faculty, to the Ordinary's leave) is said with the book's own rule beside it. What cannot be read or is not done yet
is LISTED in the report as missing, never passed over.

## THE ENGLISH AS HARSH AS THE LATIN (Joseph, 22 Dec 2026, 17:34)
"If the prayer intended something as harsh, keep the English as harsh, it's not offensive, in Catholic theology it's ok." The English says exactly what the Latin says: not milder, and not harsher either. pérfidus / perfídia = perfidious, faithless / perfidy; hell is hell. Where a published English is milder than the Latin, it is corrected and no longer called the published one.

## CHANT FOR EVERY SUNG TEXT (Joseph, 22 Dec 2026, 17:45)
"Every bit of text needs its proper chant, and the propers do as well." Office, Mass propers, rites, processions. Only from the Order's books; never inferred; what no book has is listed as missing.
