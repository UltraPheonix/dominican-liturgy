# The Office of 1962 (data/office1962)
Joseph, 25 Dec 2026: "implement the 1962 office as an option"; "Yes, let's get this done"; "Find a way to work faster". A third Breviary beside 1909 and 1954: Breviarium juxta ritum O.P., Rome 1962, by its own rubrics (1960). Its text and rubrics come only from that book; nothing from 1909 or 1924 is put into it, except the psalms (the same Vulgate, compared verse by verse) and the English.

**A day goes online only when it has been compared with the pages** (done62.txt). Days not there show a plain message with two buttons (js/office.js draw).

## Files
- ordo62.py the Ordinary (pp. 549-568), our Lady's blessings, Te Deum in English; calendar62.py the calendar (pp. LXII-LXXVI); memoria62.py; titles62.py titles of lessons and places of Scripture.
- build62.py -> /tmp/w62/draft (env O62): a draft of 426 days (1 Nov 2026-31 Dec 2027), 40 s. BASE (env BASE62, /tmp/w62/data/office/) = data/office as it was in commit 9d7325d6 (Divinum Officium, Ordo Praedicatorum 1962): `git archive 9d7325d6 data/office | tar x -C /tmp/w62`.
- hand62.py what was settled on the page: DAYS (slots by day), WORDS and SPELL (words of the older text that 1962 has otherwise), ENF (English that must stand beside its Latin), PLACES62, MEMO, TITLES62. apply62.py puts the slots in place. props62.json slots taken by program, psalt62.json the versicles of the Psalter by season, fit62.json lines with the words and stops of the page, en62.json English already on the site.
- publish62.py: done62.txt -> data/office1962 (only the finished days, their common texts and psalms, range.json).

- sabbato62.py our Lady on Saturday and which first lessons a day has; feriae62.json the weekday lessons and responsories (read/feriae.py, settled by read/ferfix.py); communia62.py the Commons read from the pages; en54.py the English of a Latin line from the Offices of 1954 and 1909; printed62.json which pieces each saint's day prints itself (read/printed.py).

## How a stretch is done (read/; books in /mnt/user-data/uploads/overnight/pdfs/breviarium_1962_pars_prior|altera.pdf)
1. Three machine readings of the pages: /tmp/o62 (two), /tmp/w62/c (read/cols.py). read/book.py joins them.
2. `slots.py VOLUME RANGE NAME|. DATE`: what the book has for that day beside the draft; take the good ones into props62.json, settle the rest in hand62.py.
3. Build; `fill_en.py` (English of the site), build.
4. `fit.py VOLUME RANGES DATE1 DATE2`: every Latin line against the page. Look at every note and every line "nowhere" on the page image; put the answer in hand62.WORDS. Then rm fit62.json, build, fit.py, `take_fit.py show`, build (the order matters: fit62.json is keyed by the lines before it).
   Then the other way: `coverr.py VOLUME RANGES DATE1 DATE2` shows what the pages print that stands in none of those days. Read it to the end: it found the Gospel of the generations and the blessings of our Lady that every other check had passed.
   To look: read/see_wcrop.py (a word cut out of the page), see_half.py (whole pages), see_gp.py (a phrase in the pages), see_ctx.py (ours beside the page for each note), see_v.py and see_ls.py (a day of the draft).
   **The fourth reading** (25 Dec 2026): Joseph's Mac read both volumes with its own text recogniser (qc1221/vision_62.py; unpacked in /tmp/w62/lap). It is much better than the other three. `lapctx.py draft D1 D2` shows real words that differ; `lapday.py D1 D2` words that the book has only on another saint's day (so the wrong prayer of S. Ignatius was found, which had passed every other check because it stands on 24 January); `lapfit.py find D1 D2` lists every stop, capital and accent that differs, `lapfit.py sheet 0 0 OUT.png 1,2,3` cuts those places out of the page, what is not to be taken goes into lapno.txt, what is no single stop into lapown.json, then `lapfit.py take D1 D2` writes ../lap62.json and the build uses it. `find` again must show nothing.
5. `check62.py DATES` must say problems: 0 (order of rows, antiphons before and after, responsories, English beside its Latin, Latin in the English, stray stops); `words62.py DATES`: every word that no other Office nor the Vulgate has is looked at.
6. Build twice, same md5; add the dates to done62.txt; publish62.py; every Hour opened in the browser with chant (/tmp/qc/r/t62.js: copy in tools/check/open62.js).

Pages: prior: rubrics 9-28, calendar 34-41, Advent 61-83, Christmastide 84-128, to Pentecost 129-317, Ordinary 318-328, Psalter 329-443, saints 29 Nov-31 May 444-580, Commons 614-681, our Lady on Saturday 682-687. Altera: Trinity-Advent 30-192, saints 24 May-Nov 299-514. (Openings of the pdf; the printed page is about 2 x opening - 88 in the proper of the Time.)

## The Triduum (triduum62.py)
Matins and Lauds of Maundy Thursday, Good Friday and Holy Saturday, for the Holy Week page (form of 1959): data/office1962/tri/03-25..27.json, from pp. 351-371, 374-393, 395-410 of the pars prior.
The words stand in triduum62_words.py, stops in triduum62_stops.json. Compared word by word with two machine readings of the pages. A misprint of the book: Ps. 87, 4 on Good Friday (p. 383) has
"appropinquábit"; the Breviaries of 1909 and 1924 have "appropinquávit", which stands here.
